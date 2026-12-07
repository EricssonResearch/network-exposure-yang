"""SEAL emulation server.

Re-implementation of the NRM emulation server of the reference set-up (EricssonResearch/opcua-3gppSA6-mapper,
"A_7 3GPP NRM emulation": Connexion server on the TS 29.549 SS_NetworkResourceAdaptation API, bearer-token
authentication, subscription store, and a network emulator that enforces each admitted request as an HTB class with
rate = ceil = requested bit rate per 5-tuple), extended with the parts of the exposure surface the closed loop needs:

  exposure APIs (served at / and, for the procedure library of the pipeline, under the alias /mock)
    SEAL NRA   POST|GET|PUT|PATCH|DELETE /ss-nra/v1/unicast-subscriptions[/{id}]                 (TS 29.549)
    SEAL NRM   POST|GET|DELETE           /ss-nrm/v1/subscriptions[/{id}], GET /ss-nrm/v1/measurements (unicast QoS monitoring)
    NEF        POST|GET|PUT|PATCH|DELETE /3gpp-as-session-with-qos/v1/{af}/subscriptions[/{id}]  (TS 29.122 / 29.522)
    SEAL LM    POST /ss-lr/v1/subscriptions
    ADAE       POST|DELETE /ss-adae/v1/app-performance-subscriptions[/{id}], GET /ss-adae/v1/app-performance (TS 23.436)
    switch     POST|DELETE /p4/v1/rules[/{id}], GET /p4/v1/counters        (camera-shaping function: rules and per-flow counters)
  session lifecycle: duration and expiry, renewal (PUT / PATCH), explicit release (DELETE), termination notifications
  QoS monitoring: periodic NRM measurement reports and NEF user-plane event notifications (QOS_MONITORING,
    QOS_NOT_GUARANTEED / QOS_GUARANTEED, USAGE_REPORT, SESSION_TERMINATION) sent to the notification URI, carrying the
    DELIVERED rate / delay / loss of each flow
  emulated network (/emu/...): the flows of the scenario, the rate enforcement (admitted GBR flows get rate = ceil = granted
    rate, the others share the remaining capacity max-min fair, switch rules cap a flow), and a pluggable source of delivered
    KPIs: "ns3" (one ns-3/5G-LENA run of the enforced rates through ns3_eval), "trace" (drawn from the stored ns-3 runs)
    or "static" (delivered = offered x factor; unit tests)
  fault injection for the closed-loop experiments (/emu/faults): stale / silent / implausible telemetry, rejected requests

Message bodies follow the structure of the cited specifications (attribute names as in the OpenAPI files where we know
them); the server is an emulator for closed-loop experiments, not a conformance implementation.
Run:  python emulation_server.py            (uvicorn on 127.0.0.1:8765)
"""
from __future__ import annotations

import asyncio
import itertools
import json
import math
import os
import random
import re
import sys
import time
import uuid
from typing import Callable

import httpx
from fastapi import APIRouter, FastAPI, Request
from fastapi.responses import JSONResponse, Response

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "ns3_runs"))

TOKEN = os.environ.get("EMU_TOKEN", "comcom-demo-token")
CONFIG = {
    "require_auth": True,
    "cell_capacity_mbps": 150.0,      # admission capacity of the cell (sum of admitted GBR)
    "default_class_mbps": 100.0,      # HTB default class of the reference emulator
    "delay_model": "lognormal",       # server processing time: "none" | "lognormal" (median, sigma below)
    "delay_median_ms": 5.0,
    "delay_sigma": 0.5,
    "reject_above": {},               # failure injection: procedure -> Mbit/s above which a request is refused
    "seed": 0,
    "kpi_source": "static",           # "static" | "trace" | "ns3"
    "static_delivery_factor": 1.0,    # static source: delivered = offered * factor
    "static_capacity_mbps": 0.0,      # static source: if > 0, a cell that carries at most this total; above it every flow delivers its
    "static_overload_factor": 1.0,    #   proportional share of capacity * overload factor (factor < 1: goodput drops under overload)
    "static_overload_on_largest": False,  # static source: above the capacity the excess is lost by the flows with the largest rate only
    "static_delay_ms": 10.0,
    "qos_not_guaranteed_ratio": 0.9,  # NEF QOS_NOT_GUARANTEED when delivered < ratio * guaranteed rate
    "default_duration_s": 3600.0,
    "deliver_notifications": True,    # POST notifications to http(s) notification URIs
    "ns3_rate_step_mbps": 0.5,        # enforced rates are rounded to this step before a simulation (cache reuse)
    "gnb_qos": False,                 # True: a stream whose active session grants at least its full demand is also given the guaranteed
                                      #   treatment inside the simulated gNB (prioritised bearers; ns3_eval field gnb_qos_streams); a session
                                      #   below the stream's demand is a rate limit at the source and leaves the stream on the default bearer
}
_rng = random.Random(CONFIG["seed"])


# ---------------------------------------------------------------------------------------------------------- clock
class Clock:
    """Wall clock, or a manual clock that only advances through POST /emu/tick (deterministic experiments)."""
    def __init__(self): self.manual = False; self.t = 0.0
    def now(self) -> float: return self.t if self.manual else time.time()
    def set_manual(self, t0: float = 0.0): self.manual = True; self.t = float(t0)
    def set_real(self): self.manual = False
    def advance(self, dt: float):
        if self.manual: self.t += float(dt)


CLOCK = Clock()


def new_state() -> dict:
    return {"sessions": {}, "monitors": {}, "adae": {}, "rules": {}, "others": {}, "log": [], "outbox": [], "history": [],
            "counters": {}, "scenario": {"cell": {"access": "5g", "band_hz": 3.5e9, "numerology": 2, "sim_time": 20.0}, "flows": {}, "seed": 0},
            "faults": {"telemetry": "ok", "reject_next": 0, "reject_status": 503, "reject_ue": None, "reject_ue_next": 0, "frozen": None}, "epoch": 0, "last_kpis": {},
            "stats": {"requests": 0, "admitted": 0, "rejected_admission": 0, "rejected_auth": 0, "rejected_inject": 0, "expired": 0, "released": 0, "renewed": 0, "notifications": 0}}


STATE = new_state()
_ids = itertools.count(1)
NOTIFY_HOOKS: list[Callable] = []          # in-process subscribers: hook(uri, body) -> None (may be async)

# TS 23.501 Table 5.7.4-1 (standardised 5QI -> resource type, priority, packet delay budget [ms], packet error rate)
FIVEQI = {
    1: ("GBR", 20, 100, 1e-2), 2: ("GBR", 40, 150, 1e-3), 3: ("GBR", 30, 50, 1e-3), 4: ("GBR", 50, 300, 1e-6),
    65: ("GBR", 7, 75, 1e-2), 66: ("GBR", 20, 100, 1e-2), 67: ("GBR", 15, 100, 1e-3),
    71: ("GBR", 56, 150, 1e-6), 72: ("GBR", 56, 300, 1e-4), 73: ("GBR", 56, 300, 1e-8), 74: ("GBR", 56, 500, 1e-8), 76: ("GBR", 56, 500, 1e-4),
    5: ("Non-GBR", 10, 100, 1e-6), 6: ("Non-GBR", 60, 300, 1e-6), 7: ("Non-GBR", 70, 100, 1e-3), 8: ("Non-GBR", 80, 300, 1e-6),
    9: ("Non-GBR", 90, 300, 1e-6), 69: ("Non-GBR", 5, 60, 1e-6), 70: ("Non-GBR", 55, 200, 1e-6), 79: ("Non-GBR", 65, 50, 1e-2), 80: ("Non-GBR", 68, 10, 1e-6),
    82: ("Delay-critical GBR", 19, 10, 1e-4), 83: ("Delay-critical GBR", 22, 10, 1e-4), 84: ("Delay-critical GBR", 24, 30, 1e-5), 85: ("Delay-critical GBR", 21, 5, 1e-5),
}
QCI_EQUIV = {q: q for q in (1, 2, 3, 4, 5, 6, 7, 8, 9, 65, 66, 67, 69, 70, 75, 79, 80)}
_BITRATE = re.compile(r"([0-9]+(?:\.[0-9]+)?)\s*([kMG]?)bps", re.I)
_FIVEQI = re.compile(r"5qi[=\-:\s]*([0-9]+)", re.I)


def mbps_of(text) -> float:
    best = 0.0
    for value, unit in _BITRATE.findall(str(text or "")):
        best = max(best, float(value) * {"k": 1e-3, "": 1e-6, "m": 1.0, "g": 1e3}[unit.lower()])
    return best


def bitrate(mbps: float) -> str:
    return f"{mbps:.3f} Mbps"


def qos_mapping(body: dict) -> dict:
    """Request -> 5QI / QCI and the QoS-flow characteristics."""
    m = _FIVEQI.search(" ".join(str(v) for v in body.values()))
    five_qi = int(m.group(1)) if m else 9
    rt, prio, pdb, per = FIVEQI.get(five_qi, ("Non-GBR", 90, 300, 1e-6))
    return {"5qi": five_qi, "qci": QCI_EQUIV.get(five_qi), "resourceType": rt, "priorityLevel": prio, "packetDelayBudgetMs": pdb, "packetErrorRate": per}


def problem(status: int, title: str, detail: str, cause: str) -> JSONResponse:
    return JSONResponse(status_code=status, media_type="application/problem+json",
                        content={"type": "about:blank", "title": title, "status": status, "detail": detail, "cause": cause})


# ---------------------------------------------------------------------------------------------- emulated network
def active_sessions() -> dict:
    return {k: s for k, s in STATE["sessions"].items() if s["state"] == "ACTIVE"}


def admitted_gbr(exclude: str | None = None) -> float:
    return sum(s["gbr_mbps"] for k, s in active_sessions().items() if k != exclude and s["resourceType"] != "Non-GBR")


def grant_of(flow: dict):
    """The active GBR session covering a flow (matched on the UE address)."""
    for s in active_sessions().values():
        if s["resourceType"] != "Non-GBR" and s.get("ue") and s["ue"] == flow.get("ue_ip"):
            return s
    return None


def enforced_rates() -> dict:
    """Sending rate of every active flow under the rate enforcement: admitted GBR flows get rate = ceil = granted rate,
    the other flows share the remaining capacity max-min fair (at most the default class); a switch rule caps its flow."""
    flows = {fid: f for fid, f in STATE["scenario"]["flows"].items() if f.get("active", True)}
    cap = {fid: min([f["demand_mbps"]] + [r["max_rate_mbps"] for r in STATE["rules"].values() if r.get("flow") in (fid, f.get("ue_ip")) and r.get("max_rate_mbps") is not None])
           for fid, f in flows.items()}
    rate = {}; be = []
    for fid, f in flows.items():
        g = grant_of(f)
        if g is not None: rate[fid] = min(cap[fid], g["gbr_mbps"])
        else: be.append(fid)
    remaining = max(0.0, min(CONFIG["default_class_mbps"], CONFIG["cell_capacity_mbps"] - admitted_gbr()))
    todo = sorted(be, key=lambda k: cap[k])                       # max-min fair water filling
    while todo:
        share = remaining / len(todo); fid = todo[0]
        if cap[fid] <= share + 1e-12: rate[fid] = cap[fid]; remaining -= cap[fid]; todo.pop(0)
        else:
            for k in todo: rate[k] = share
            break
    return rate


def guaranteed_in_gnb(fid: str) -> bool:
    """With CONFIG['gnb_qos']: the flow has an active session that grants at least its full demand."""
    f = STATE["scenario"]["flows"].get(fid)
    if not CONFIG.get("gnb_qos") or f is None: return False
    g = grant_of(f)
    return g is not None and g["gbr_mbps"] >= f["demand_mbps"] - 1e-9


class StaticSource:
    name = "static"
    def kpis(self, cell, flows, seed, epoch):
        f = CONFIG["static_delivery_factor"]; cap = CONFIG.get("static_capacity_mbps") or 0.0; total = sum(r for _f, r, _k, _m in flows)
        prio = {fid for fid, _r, _k, _m in flows if guaranteed_in_gnb(fid)}
        if cap > 0 and total > cap + 1e-9 and prio:             # priority in the gNB: the marked flows are served first, the others share what is left
            first = sum(r for fid, r, _k, _m in flows if fid in prio); rest = total - first
            fp = min(1.0, cap / first) if first > 0 else 1.0; fo = max(0.0, cap - first) * CONFIG.get("static_overload_factor", 1.0) / rest if rest > 0 else 1.0
            return {fid: {"goodput_mbps": r * f * (fp if fid in prio else min(1.0, fo)), "delay_ms": CONFIG["static_delay_ms"], "loss_frac": max(0.0, 1 - f * (fp if fid in prio else min(1.0, fo)))} for fid, r, _k, _m in flows}
        if cap > 0 and total > cap + 1e-9 and CONFIG.get("static_overload_on_largest"):     # the excess is lost by the flows with the largest rate (as frame-sized video does)
            top = max(r for _f, r, _k, _m in flows); big = [fid for fid, r, _k, _m in flows if r >= top - 1e-9]; cut = (total - cap) / len(big)
            return {fid: {"goodput_mbps": (r - cut if fid in big else r) * f, "delay_ms": CONFIG["static_delay_ms"], "loss_frac": max(0.0, 1 - f * ((r - cut) / r if fid in big else 1.0))} for fid, r, _k, _m in flows}
        if cap > 0 and total > cap + 1e-9: f *= cap * CONFIG.get("static_overload_factor", 1.0) / total
        return {fid: {"goodput_mbps": r * f, "delay_ms": CONFIG["static_delay_ms"], "loss_frac": max(0.0, 1 - f)} for fid, r, _k, _m in flows}


def _spec(cell, flows):
    step = CONFIG["ns3_rate_step_mbps"]
    ues = [{"rate_mbps": max(step, round(r / step) * step), "kind": k, "mobility": m} for _f, r, k, m in flows]
    spec = {"access": cell.get("access", "5g"), "sim_time": cell.get("sim_time", 20.0), "ues": ues}
    if spec["access"] == "5g":
        spec.update(band_hz=cell.get("band_hz", 3.5e9), numerology=cell.get("numerology", 2))
        for key in ("scheduler", "beamforming", "sym_per_beam", "sector_deg", "bandwidth_hz", "geometry", "tdd_pattern"):   # optional radio settings and UE placement of the cell
            if cell.get(key) is not None: spec[key] = cell[key]
        marked = [i for i, (fid, _r, k, _m) in enumerate(flows) if k == "xr-video" and guaranteed_in_gnb(fid)]     # treatment in the gNB follows the sessions
        if marked: spec["gnb_qos_streams"] = marked
    return spec


class Ns3Source:
    """Delivered KPIs from one ns-3 run of the enforced rates (cached by ns3_eval; a cache miss runs the simulation)."""
    name = "ns3"
    def kpis(self, cell, flows, seed, epoch):
        import ns3_eval
        res = ns3_eval.evaluate(_spec(cell, flows), seed)
        return {fid: {"goodput_mbps": min(fl["goodput_mbps"], r), "delay_ms": fl["delay_ms"], "loss_frac": fl["frame_loss"] if fl["frame_loss"] is not None else 1.0}
                for (fid, r, _k, _m), fl in zip(flows, res["flows"])}


class TraceSource:
    """Delivered KPIs drawn from the stored ns-3 runs: the stored run whose rate vector is closest (same access, band,
    numerology, number and kinds of flows) gives each flow its delivered fraction, delay and loss; no simulation is started."""
    name = "trace"
    def __init__(self): self.index = None
    def _load(self):
        import ns3_eval, glob
        self.index = [json.load(open(p)) for d in (ns3_eval.CACHE, ns3_eval.CACHE_ALL_AROUND) for p in glob.glob(os.path.join(d, "*.json"))]
        self.default_geometry = ns3_eval.DEFAULT_GEOMETRY
    def kpis(self, cell, flows, seed, epoch):
        if self.index is None: self._load()
        spec = _spec(cell, flows); want = sorted(u["rate_mbps"] for u in spec["ues"]); kinds = sorted(u["kind"] for u in spec["ues"])
        geometry = spec.get("geometry") or self.default_geometry
        def ok(r):
            s = r["spec"]
            return (s["access"] == spec["access"] and len(s["ues"]) == len(want) and sorted(u["kind"] for u in s["ues"]) == kinds
                    and s.get("scheduler") == spec.get("scheduler") and s.get("beamforming") == spec.get("beamforming") and s.get("bandwidth_hz") == spec.get("bandwidth_hz")
                    and s.get("tdd_pattern") == spec.get("tdd_pattern") and s.get("gnb_qos_streams") == spec.get("gnb_qos_streams")
                    and all(u["mobility"] == "static" for u in s["ues"]) == all(u["mobility"] == "static" for u in spec["ues"])
                    and (spec["access"] != "5g" or (abs(s["band_hz"] - spec["band_hz"]) < 1 and s["numerology"] == spec["numerology"] and s.get("geometry", "all_around") == geometry)))
        cands = [r for r in self.index if ok(r)]
        if not cands: raise LookupError("no stored simulation matches the scenario (trace source)")
        dist = lambda r: sum(abs(a - b) for a, b in zip(sorted(u["rate_mbps"] for u in r["spec"]["ues"]), want))
        best = min(dist(r) for r in cands); pool = sorted((r for r in cands if dist(r) <= best + 1e-9), key=lambda r: r["seed"])
        run = pool[(seed + epoch) % len(pool)]
        order_run = sorted(range(len(want)), key=lambda i: run["flows"][i]["rate_mbps"]); order_me = sorted(range(len(flows)), key=lambda i: flows[i][1])
        out = {}
        for i_me, i_run in zip(order_me, order_run):
            fid, r, _k, _m = flows[i_me]; fl = run["flows"][i_run]
            frac = fl["goodput_mbps"] / fl["rate_mbps"] if fl["rate_mbps"] else 0.0
            out[fid] = {"goodput_mbps": min(r, r * frac), "delay_ms": fl["delay_ms"], "loss_frac": fl["frame_loss"] if fl["frame_loss"] is not None else 1.0}
        return out


SOURCES = {"static": StaticSource(), "ns3": Ns3Source(), "trace": TraceSource()}


def compute_kpis() -> dict:
    """Delivered KPIs of all active flows for the current enforcement (one source call per distinct state)."""
    sc = STATE["scenario"]; rates = enforced_rates()
    flows = [(fid, rates[fid], sc["flows"][fid].get("kind", "cbr"), sc["flows"][fid].get("mobility", "static")) for fid in sc["flows"] if fid in rates and rates[fid] > 1e-9]
    if not flows: STATE["last_kpis"] = {}; return {}
    try:
        res = SOURCES[CONFIG["kpi_source"]].kpis(sc["cell"], flows, int(sc.get("seed", 0)), STATE["epoch"])
    except (RuntimeError, LookupError) as exc:          # the KPI source has no answer for this state: no measurement this period
        STATE["log"].append({"t": CLOCK.now(), "kpi_error": str(exc)[:300]}); STATE["last_kpis"] = {}; return {}
    out = {}
    for fid, r, _k, _m in flows:
        f = sc["flows"][fid]; g = grant_of(f); k = res[fid]
        out[fid] = {"flow": fid, "ue_ip": f.get("ue_ip"), "demand_mbps": f["demand_mbps"], "offered_mbps": r, "granted_mbps": g["gbr_mbps"] if g else None,
                    "goodput_mbps": k["goodput_mbps"], "delay_ms": k["delay_ms"], "loss_frac": k["loss_frac"], "t": CLOCK.now(), "epoch": STATE["epoch"]}
    STATE["last_kpis"] = out
    return out


# ----------------------------------------------------------------------------------------------- notifications
async def notify(uri: str | None, body: dict, kind: str):
    rec = {"t": CLOCK.now(), "uri": uri, "kind": kind, "body": body, "delivered": False}
    STATE["outbox"].append(rec); STATE["stats"]["notifications"] += 1
    for hook in list(NOTIFY_HOOKS):
        r = hook(uri, body)
        if asyncio.iscoroutine(r): await r
        rec["delivered"] = True
    if uri and uri.startswith("http") and CONFIG["deliver_notifications"] and not NOTIFY_HOOKS:
        try:
            async with httpx.AsyncClient(timeout=2.0) as c:
                r = await c.post(uri, json=body); rec["delivered"] = r.status_code < 300
        except httpx.HTTPError:
            rec["delivered"] = False


def _measurement(k: dict) -> dict:
    """One flow's delivered KPIs in the attribute set of the NRM measurement data (rate, one-way delays, loss rate)."""
    d = k["delay_ms"]
    return {"valUeId": k["ue_ip"], "flowId": k["flow"], "avgDataRate": bitrate(k["goodput_mbps"]),
            "ulDelay": None if d is None else round(d / 2, 3), "dlDelay": None if d is None else round(d / 2, 3), "rtDelay": None if d is None else round(2 * d, 3),
            "avgPlr": round(1000 * k["loss_frac"]), "timeStamp": k["t"]}


def _apply_telemetry_fault(reports: list) -> list | None:
    """Fault injection on the monitoring path: 'silent' drops the reports, 'stale' repeats the last reports sent before the
    fault (old time stamps), 'implausible' reports a delivered rate far above what the cell can carry."""
    mode = STATE["faults"]["telemetry"]
    if mode == "ok": STATE["faults"]["frozen"] = [dict(r) for r in reports]; return reports
    if mode == "silent": return None
    if mode == "stale": return STATE["faults"]["frozen"] or reports
    if mode == "implausible":
        out = []
        for r in reports:
            r = dict(r); r["avgDataRate"] = bitrate(10.0 * CONFIG["cell_capacity_mbps"]); out.append(r)
        return out
    return reports


async def expire_sessions():
    now = CLOCK.now()
    for sid, s in list(STATE["sessions"].items()):
        if s["state"] == "ACTIVE" and now >= s["expires_at"] - 1e-9:
            s["state"] = "EXPIRED"; s["ended_at"] = now; STATE["stats"]["expired"] += 1
            await _termination(s, "DURATION_EXPIRED")
    for store in ("monitors", "adae"):
        for mid, m in list(STATE[store].items()):
            if now >= m["expires_at"] - 1e-9: del STATE[store][mid]


async def _termination(s: dict, cause: str):
    if s["procedure"] == "nef-as-session-with-qos":
        await notify(s.get("notif"), {"transaction": s["self"], "eventReports": [{"event": "SESSION_TERMINATION", "cause": cause}]}, "nef-termination")
    else:
        await notify(s.get("notif"), {"subscriptionId": s["id"], "resourceUri": s["self"], "eventNotifs": [{"event": "UNICAST_SESSION_TERMINATED", "cause": cause}]}, "nra-termination")


async def tick(dt: float) -> dict:
    """Advance the emulated network by dt seconds: delivered KPIs for the period, counters, expiry, monitoring reports."""
    STATE["epoch"] += 1
    kpis = await asyncio.to_thread(compute_kpis)
    CLOCK.advance(dt)
    now = CLOCK.now()
    for fid, k in kpis.items():
        k["t"] = now
        c = STATE["counters"].setdefault(fid, {"flow": fid, "ue_ip": k["ue_ip"], "rx_bytes": 0, "rx_packets": 0, "dropped_bytes": 0})
        c["rx_bytes"] += int(k["goodput_mbps"] * 1e6 / 8 * dt); c["rx_packets"] += int(k["goodput_mbps"] * 1e6 / 8 * dt / 1500)
        c["dropped_bytes"] += int(max(0.0, k["offered_mbps"] - k["goodput_mbps"]) * 1e6 / 8 * dt)
        STATE["history"].append(dict(k))
    await expire_sessions()
    by_ue = {k["ue_ip"]: k for k in kpis.values()}
    # SEAL NRM unicast QoS monitoring reports
    for mid, m in STATE["monitors"].items():
        if now - m["last_report"] + 1e-9 < m["period_s"]: continue
        m["last_report"] = now
        reports = [_measurement(by_ue[u]) for u in m["ues"] if u in by_ue] if m["ues"] else [_measurement(k) for k in kpis.values()]
        reports = _apply_telemetry_fault(reports)
        if reports is not None:
            await notify(m["notif"], {"subscriptionId": mid, "measData": reports}, "nrm-report")
    # NEF user-plane event notifications of sessions that subscribed to QoS monitoring / usage reports
    for sid, s in active_sessions().items():
        if s["procedure"] != "nef-as-session-with-qos" or s["ue"] not in by_ue: continue
        k = by_ue[s["ue"]]; ev = []
        if s.get("qos_mon") and now - s["last_report"] + 1e-9 >= s["qos_mon"]["period_s"]:
            s["last_report"] = now; meas = _apply_telemetry_fault([_measurement(k)])
            if meas is not None:
                mm = meas[0]; ev.append({"event": "QOS_MONITORING", "qosMonReports": [{"ulDelays": [mm["ulDelay"]], "dlDelays": [mm["dlDelay"]], "rtDelays": [mm["rtDelay"]],
                                                                                  "ulDataRate": mm["avgDataRate"], "plr": mm["avgPlr"], "timeStamp": mm["timeStamp"]}]})
                ev.append({"event": "USAGE_REPORT", "accumulatedUsage": {"duration": round(now - s["created"]), "totalVolume": STATE["counters"].get(k["flow"], {}).get("rx_bytes", 0),
                                                                        "uplinkVolume": STATE["counters"].get(k["flow"], {}).get("rx_bytes", 0), "downlinkVolume": 0}})
        if STATE["faults"]["telemetry"] == "ok":
            ok = k["goodput_mbps"] >= CONFIG["qos_not_guaranteed_ratio"] * min(s["gbr_mbps"], k["demand_mbps"])
            if ok != s.get("guaranteed", True):
                s["guaranteed"] = ok; ev.append({"event": "QOS_GUARANTEED" if ok else "QOS_NOT_GUARANTEED"})
        if ev: await notify(s.get("notif"), {"transaction": s["self"], "eventReports": ev}, "nef-events")
    # ADAE application-performance analytics notifications
    for aid, a in STATE["adae"].items():
        if now - a["last_report"] + 1e-9 < a["period_s"]: continue
        a["last_report"] = now
        if STATE["faults"]["telemetry"] in ("ok",):
            await notify(a["notif"], {"subscriptionId": aid, "analytics": [app_performance(u, a["window_s"]) for u in (a["ues"] or sorted(by_ue))]}, "adae-report")
    return {"t": now, "epoch": STATE["epoch"], "kpis": kpis}


def app_performance(ue: str, window_s: float) -> dict:
    """ADAE VAL application-performance analytics of one UE: statistics over the window and a one-step prediction
    (linear trend of the delivered rate) with a confidence that decreases with the variability in the window."""
    now = CLOCK.now(); h = [k for k in STATE["history"] if k["ue_ip"] == ue and k["t"] > now - window_s + 1e-9]
    if not h: return {"valUeId": ue, "samples": 0}
    g = [k["goodput_mbps"] for k in h]; d = [k["delay_ms"] for k in h if k["delay_ms"] is not None]; mean = sum(g) / len(g)
    var = sum((x - mean) ** 2 for x in g) / len(g); slope = (g[-1] - g[0]) / max(len(g) - 1, 1)
    return {"valUeId": ue, "flowId": h[-1]["flow"], "samples": len(h), "windowS": window_s,
            "statistics": {"avgDataRate": bitrate(mean), "minDataRate": bitrate(min(g)), "avgDelayMs": round(sum(d) / len(d), 3) if d else None,
                           "avgPlr": round(1000 * sum(k["loss_frac"] for k in h) / len(h)), "demandSatisfaction": round(mean / max(h[-1]["demand_mbps"], 1e-9), 4)},
            "prediction": {"avgDataRate": bitrate(max(0.0, g[-1] + slope)), "confidence": round(1.0 / (1.0 + math.sqrt(var) / max(mean, 1e-9)), 3)},
            "timeStamp": now}


# ------------------------------------------------------------------------------------------------------ API
api = APIRouter()


def _ue_of(body: dict):
    tgt = body.get("valTgtUe") or {}
    return tgt.get("valUeId") or body.get("ueIpv4Addr") or tgt.get("valUserId")


def _rate_of(procedure: str, body: dict) -> float:
    if procedure == "seal-nra": return mbps_of(body.get("uniQosReq", ""))
    return mbps_of(" ".join(str(v) for v in (body.get("tscQosReq") or {}).values()))


def _inject_reject(ue=None):
    """Fault injection: refuse the next `reject_next` requests, or the next `reject_ue_next` session requests for `reject_ue`."""
    f = STATE["faults"]
    if ue is not None and f.get("reject_ue") == ue and f.get("reject_ue_next", 0) > 0: f["reject_ue_next"] -= 1
    elif f["reject_next"] > 0: f["reject_next"] -= 1
    else: return None
    STATE["stats"]["rejected_inject"] += 1
    return problem(int(f.get("reject_status", 503)), "Service Unavailable", "injected request failure", "INJECTED_FAILURE")


async def _create_session(request: Request, procedure: str, collection: str):
    body = await request.json(); await expire_sessions()
    rej = _inject_reject(_ue_of(body))
    if rej is not None: return rej
    mbps = _rate_of(procedure, body); q = qos_mapping(body)
    lim = CONFIG["reject_above"].get(procedure)
    if lim is not None and mbps > float(lim):
        STATE["stats"]["rejected_inject"] += 1
        return problem(400, "Insufficient resources", f"requested {mbps:g} Mbit/s exceeds the {float(lim):g} Mbit/s the server accepts", "INSUFFICIENT_RESOURCES")
    ue = _ue_of(body)
    if any(s["ue"] == ue and s["procedure"] == procedure for s in active_sessions().values()):
        return problem(409, "Conflict", f"an active subscription for UE '{ue}' already exists", "DUPLICATE_FLOW")
    gbr = mbps if q["resourceType"] != "Non-GBR" else 0.0
    if gbr and admitted_gbr() + gbr > CONFIG["cell_capacity_mbps"] + 1e-9:
        STATE["stats"]["rejected_admission"] += 1
        return problem(403, "Forbidden", f"admission control: {admitted_gbr():g} + {gbr:g} Mbit/s GBR exceeds the cell capacity of {CONFIG['cell_capacity_mbps']:g} Mbit/s", "INSUFFICIENT_RESOURCES")
    sid = f"{procedure}-{next(_ids)}-{uuid.uuid4().hex[:6]}"; now = CLOCK.now()
    duration = float(body.get("duration") or CONFIG["default_duration_s"])
    path = request.url.path.rstrip("/"); self_uri = f"{path}/{sid}"
    qm = body.get("qosMonInfo")
    s = {"id": sid, "procedure": procedure, "collection": collection, "body": body, "ue": ue, "gbr_mbps": gbr, "resourceType": q["resourceType"], "qosFlow": q,
         "created": now, "duration": duration, "expires_at": now + duration, "state": "ACTIVE", "self": self_uri, "last_report": now, "guaranteed": True,
         "notif": body.get("notifUri") or body.get("notificationDestination"),
         "qos_mon": {"period_s": float(qm.get("repPeriod", 1))} if qm else None}
    STATE["sessions"][sid] = s; STATE["stats"]["admitted"] += 1
    STATE["log"].append({"t": now, "procedure": procedure, "mbps": mbps, "result": 201, "id": sid})
    return JSONResponse(status_code=201, headers={"Location": self_uri}, content=_session_view(s))


def _session_view(s: dict) -> dict:
    g = s["gbr_mbps"]
    return {**s["body"], "self": s["self"], "subscriptionId": s["id"], "qosFlow": s["qosFlow"], "state": s["state"], "expiresAt": s["expires_at"],
            "shaping": {"rate_mbps": g, "ceil_mbps": g, "class": f"htb rate {g:g}mbit ceil {g:g}mbit prio 1"} if g else None}


def _find(sid: str, procedure: str):
    s = STATE["sessions"].get(sid)
    return s if s is not None and s["procedure"] == procedure else None


async def _get_session(sid: str, procedure: str):
    await expire_sessions(); s = _find(sid, procedure)
    if s is None or s["state"] != "ACTIVE": return problem(404, "Not Found", sid, "SUBSCRIPTION_NOT_FOUND")
    return JSONResponse(status_code=200, content=_session_view(s))


async def _update_session(request: Request, sid: str, procedure: str, replace: bool):
    """Renewal / modification: PUT replaces the subscription, PATCH changes the given attributes (duration, QoS).
    The validity restarts at the time of the request; a QoS increase is subject to admission control."""
    body = await request.json(); await expire_sessions(); s = _find(sid, procedure)
    if s is None or s["state"] != "ACTIVE": return problem(404, "Not Found", sid, "SUBSCRIPTION_NOT_FOUND")
    rej = _inject_reject()
    if rej is not None: return rej
    new_body = body if replace else {**s["body"], **body}
    mbps = _rate_of(procedure, new_body); q = qos_mapping(new_body); gbr = mbps if q["resourceType"] != "Non-GBR" else 0.0
    if gbr > s["gbr_mbps"] and admitted_gbr(exclude=sid) + gbr > CONFIG["cell_capacity_mbps"] + 1e-9:
        STATE["stats"]["rejected_admission"] += 1
        return problem(403, "Forbidden", "admission control: the modified request exceeds the cell capacity", "INSUFFICIENT_RESOURCES")
    now = CLOCK.now(); duration = float(new_body.get("duration") or s["duration"])
    s.update(body=new_body, gbr_mbps=gbr, resourceType=q["resourceType"], qosFlow=q, duration=duration, expires_at=now + duration,
             notif=new_body.get("notifUri") or new_body.get("notificationDestination") or s["notif"])
    if "qosMonInfo" in new_body: s["qos_mon"] = {"period_s": float(new_body["qosMonInfo"].get("repPeriod", 1))} if new_body["qosMonInfo"] else None
    STATE["stats"]["renewed"] += 1
    return JSONResponse(status_code=200, content=_session_view(s))


async def _delete_session(sid: str, procedure: str):
    await expire_sessions(); s = _find(sid, procedure)
    if s is None or s["state"] != "ACTIVE": return problem(404, "Not Found", sid, "SUBSCRIPTION_NOT_FOUND")
    s["state"] = "RELEASED"; s["ended_at"] = CLOCK.now(); STATE["stats"]["released"] += 1
    return Response(status_code=204)


# SEAL network resource adaptation (unicast)
@api.post("/ss-nra/v1/unicast-subscriptions")
async def nra_create(request: Request): return await _create_session(request, "seal-nra", "ss-nra/v1/unicast-subscriptions")
@api.get("/ss-nra/v1/unicast-subscriptions/{sid}")
async def nra_get(sid: str): return await _get_session(sid, "seal-nra")
@api.put("/ss-nra/v1/unicast-subscriptions/{sid}")
async def nra_put(sid: str, request: Request): return await _update_session(request, sid, "seal-nra", True)
@api.patch("/ss-nra/v1/unicast-subscriptions/{sid}")
async def nra_patch(sid: str, request: Request): return await _update_session(request, sid, "seal-nra", False)
@api.delete("/ss-nra/v1/unicast-subscriptions/{sid}")
async def nra_delete(sid: str): return await _delete_session(sid, "seal-nra")


# NEF AsSessionWithQoS
@api.post("/3gpp-as-session-with-qos/v1/{af}/subscriptions")
async def nef_create(af: str, request: Request): return await _create_session(request, "nef-as-session-with-qos", f"3gpp-as-session-with-qos/v1/{af}/subscriptions")
@api.get("/3gpp-as-session-with-qos/v1/{af}/subscriptions/{sid}")
async def nef_get(af: str, sid: str): return await _get_session(sid, "nef-as-session-with-qos")
@api.put("/3gpp-as-session-with-qos/v1/{af}/subscriptions/{sid}")
async def nef_put(af: str, sid: str, request: Request): return await _update_session(request, sid, "nef-as-session-with-qos", True)
@api.patch("/3gpp-as-session-with-qos/v1/{af}/subscriptions/{sid}")
async def nef_patch(af: str, sid: str, request: Request): return await _update_session(request, sid, "nef-as-session-with-qos", False)
@api.delete("/3gpp-as-session-with-qos/v1/{af}/subscriptions/{sid}")
async def nef_delete(af: str, sid: str): return await _delete_session(sid, "nef-as-session-with-qos")


# SEAL NRM unicast QoS monitoring
@api.post("/ss-nrm/v1/subscriptions")
async def nrm_subscribe(request: Request):
    body = await request.json(); rej = _inject_reject()
    if rej is not None: return rej
    mid = f"nrm-mon-{next(_ids)}"; now = CLOCK.now()
    ues = body.get("valUeIds") or ([_ue_of(body)] if _ue_of(body) else [])
    STATE["monitors"][mid] = {"id": mid, "ues": ues, "notif": body.get("notifUri"), "period_s": float((body.get("monRep") or {}).get("repPeriod", body.get("repPeriod", 1))),
                              "created": now, "expires_at": now + float(body.get("duration") or CONFIG["default_duration_s"]), "last_report": now, "body": body}
    loc = f"{request.url.path.rstrip('/')}/{mid}"
    return JSONResponse(status_code=201, headers={"Location": loc}, content={**body, "self": loc, "subscriptionId": mid})


@api.get("/ss-nrm/v1/subscriptions/{mid}")
async def nrm_get(mid: str):
    m = STATE["monitors"].get(mid)
    return JSONResponse(status_code=200, content={**m["body"], "subscriptionId": mid}) if m else problem(404, "Not Found", mid, "SUBSCRIPTION_NOT_FOUND")


@api.delete("/ss-nrm/v1/subscriptions/{mid}")
async def nrm_delete(mid: str):
    return Response(status_code=204) if STATE["monitors"].pop(mid, None) else problem(404, "Not Found", mid, "SUBSCRIPTION_NOT_FOUND")


@api.get("/ss-nrm/v1/measurements")
async def nrm_measurements(valUeId: str | None = None):
    """Obtain the current unicast QoS monitoring data (request / response form of the monitoring procedure)."""
    reps = [_measurement(k) for k in STATE["last_kpis"].values() if valUeId in (None, k["ue_ip"])]
    reps = _apply_telemetry_fault(reps)
    return JSONResponse(status_code=200, content={"measData": reps or []})


# ADAE application performance analytics
@api.post("/ss-adae/v1/app-performance-subscriptions")
async def adae_subscribe(request: Request):
    body = await request.json(); aid = f"adae-{next(_ids)}"; now = CLOCK.now()
    STATE["adae"][aid] = {"id": aid, "ues": body.get("valUeIds") or [], "notif": body.get("notifUri"), "period_s": float(body.get("repPeriod", 5)), "window_s": float(body.get("window", 30)),
                          "created": now, "expires_at": now + float(body.get("duration") or CONFIG["default_duration_s"]), "last_report": now}
    loc = f"{request.url.path.rstrip('/')}/{aid}"
    return JSONResponse(status_code=201, headers={"Location": loc}, content={**body, "self": loc, "subscriptionId": aid})


@api.delete("/ss-adae/v1/app-performance-subscriptions/{aid}")
async def adae_delete(aid: str):
    return Response(status_code=204) if STATE["adae"].pop(aid, None) else problem(404, "Not Found", aid, "SUBSCRIPTION_NOT_FOUND")


@api.get("/ss-adae/v1/app-performance")
async def adae_get(valUeId: str | None = None, window: float = 30.0):
    ues = [valUeId] if valUeId else sorted({k["ue_ip"] for k in STATE["history"]})
    return {"analytics": [app_performance(u, window) for u in ues]}


# location reporting (observability only)
@api.post("/ss-lr/v1/subscriptions")
async def lr_subscribe(request: Request):
    body = await request.json(); rej = _inject_reject()
    if rej is not None: return rej
    oid = f"seal-location-reporting-{next(_ids)}"; STATE["others"][oid] = body; loc = f"{request.url.path.rstrip('/')}/{oid}"
    return JSONResponse(status_code=201, headers={"Location": loc}, content={**body, "self": loc, "subscriptionId": oid})


# programmable switch: camera-shaping function
@api.post("/p4/v1/rules")
async def p4_rule(request: Request):
    body = await request.json(); rid = f"rule-{next(_ids)}"
    STATE["rules"][rid] = {"id": rid, "flow": body.get("flow") or (body.get("binding") or {}).get("flow"), "max_rate_mbps": body.get("max_rate_mbps"), "body": body}
    loc = f"{request.url.path.rstrip('/')}/{rid}"
    return JSONResponse(status_code=201, headers={"Location": loc}, content={**body, "self": loc, "ruleId": rid})


@api.delete("/p4/v1/rules/{rid}")
async def p4_rule_delete(rid: str):
    return Response(status_code=204) if STATE["rules"].pop(rid, None) else problem(404, "Not Found", rid, "RULE_NOT_FOUND")


@api.get("/p4/v1/counters")
async def p4_counters(flow: str | None = None):
    """Per-flow byte / packet counters of the shaping function (monotonic; the reader differentiates them)."""
    return {"timeStamp": CLOCK.now(), "counters": [c for c in STATE["counters"].values() if flow in (None, c["flow"], c["ue_ip"])]}


# ------------------------------------------------------------------------------------------- emulation control
emu = APIRouter()


@emu.get("/config")
async def get_config(): return CONFIG


@emu.put("/config")
async def put_config(request: Request):
    body = await request.json()
    for k, v in body.items():
        if k == "reject_above": CONFIG[k] = {kk: float(vv) for kk, vv in (v or {}).items() if vv not in (None, "")}
        elif k in CONFIG: CONFIG[k] = bool(v) if isinstance(CONFIG[k], bool) else type(CONFIG[k])(v)
    if "seed" in body: _rng.seed(int(body["seed"]))
    return CONFIG


@emu.put("/settings")                       # form used by the pipeline's command line (--reject)
async def put_settings(request: Request):
    body = await request.json(); CONFIG["reject_above"] = {k: float(v) for k, v in (body.get("reject_above") or {}).items() if v not in (None, "")}
    return CONFIG


@emu.put("/scenario")
async def put_scenario(request: Request):
    """Emulated network: {"cell": {access, band_hz, numerology, sim_time}, "seed": k, "flows": [{id, ue_ip, demand_mbps, kind, mobility, active}]}"""
    body = await request.json(); sc = STATE["scenario"]
    if "cell" in body: sc["cell"].update(body["cell"])
    if "seed" in body: sc["seed"] = int(body["seed"])
    if "flows" in body: sc["flows"] = {f["id"]: {"kind": "cbr", "mobility": "static", "active": True, **f} for f in body["flows"]}
    return sc


@emu.patch("/scenario/flows/{fid}")
async def patch_flow(fid: str, request: Request):
    f = STATE["scenario"]["flows"].get(fid)
    if f is None: return problem(404, "Not Found", fid, "FLOW_NOT_FOUND")
    f.update(await request.json()); return f


@emu.put("/faults")
async def put_faults(request: Request):
    STATE["faults"].update(await request.json()); return {k: v for k, v in STATE["faults"].items() if k != "frozen"}


@emu.post("/expire")
async def force_expire(request: Request):
    """Network-initiated termination of the active sessions of a UE (e.g. loss of the bearer): {"ue": "<address>"}"""
    body = await request.json(); n = 0
    for s in list(active_sessions().values()):
        if s["ue"] == body.get("ue"):
            s["state"] = "EXPIRED"; s["ended_at"] = CLOCK.now(); STATE["stats"]["expired"] += 1; n += 1
            await _termination(s, body.get("cause", "NETWORK_RELEASE"))
    return {"terminated": n}


@emu.put("/clock")
async def put_clock(request: Request):
    body = await request.json()
    if body.get("mode") == "manual": CLOCK.set_manual(float(body.get("now", 0.0)))
    else: CLOCK.set_real()
    return {"manual": CLOCK.manual, "now": CLOCK.now()}


@emu.post("/tick")
async def post_tick(request: Request):
    body = await request.json() if (await request.body()) else {}
    return await tick(float(body.get("dt", 1.0)))


@emu.get("/link")
async def link():
    classes = {sid: {"flow": s["ue"], "rate_mbps": s["gbr_mbps"], "ceil_mbps": s["gbr_mbps"], "prio": 1} for sid, s in active_sessions().items() if s["resourceType"] != "Non-GBR"}
    used = sum(c["rate_mbps"] for c in classes.values())
    return {"capacity_mbps": CONFIG["cell_capacity_mbps"], "classes": classes, "gbr_sum_mbps": used,
            "best_effort_mbps": max(0.0, min(CONFIG["default_class_mbps"], CONFIG["cell_capacity_mbps"] - used)), "enforced_rates_mbps": enforced_rates()}


@emu.get("/state")
async def state():
    return {"config": CONFIG, "stats": STATE["stats"], "now": CLOCK.now(), "epoch": STATE["epoch"],
            "sessions": {k: {kk: vv for kk, vv in v.items() if kk != "body"} for k, v in STATE["sessions"].items()},
            "monitors": list(STATE["monitors"]), "rules": STATE["rules"], "scenario": STATE["scenario"], "last_kpis": STATE["last_kpis"], "log": STATE["log"][-200:]}


@emu.get("/notifications")
async def notifications(since: int = 0):
    return {"count": len(STATE["outbox"]), "notifications": STATE["outbox"][since:]}


@emu.post("/reset")
async def reset():
    cfg_keep = dict(CONFIG)
    STATE.clear(); STATE.update(new_state()); CLOCK.set_real(); CONFIG.update(cfg_keep)
    return {"ok": True}


app = FastAPI(title="SEAL emulation server")


@app.middleware("http")
async def auth_and_delay(request: Request, call_next):
    p = request.url.path
    if not (p.startswith("/emu/") or p.startswith("/mock/emu/") or p in ("/mock/config", "/mock/reset", "/mock/link", "/mock/state", "/mock/settings", "/docs", "/openapi.json")):
        STATE["stats"]["requests"] += 1
        if CONFIG["require_auth"]:
            auth = request.headers.get("authorization", "")
            if not auth.startswith("Bearer ") or auth.split(" ", 1)[1] != TOKEN:
                STATE["stats"]["rejected_auth"] += 1
                return problem(401, "Unauthorized", "missing or invalid bearer token", "UNAUTHORIZED")
        if CONFIG["delay_model"] == "lognormal":
            await asyncio.sleep(math.exp(math.log(CONFIG["delay_median_ms"]) + CONFIG["delay_sigma"] * _rng.gauss(0, 1)) / 1000.0)
    return await call_next(request)


app.include_router(api)
app.include_router(api, prefix="/mock")          # path prefix used by the procedure library of the pipeline
app.include_router(emu, prefix="/emu")
app.include_router(emu, prefix="/mock")          # /mock/config, /mock/reset, /mock/link, /mock/state, /mock/settings


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=int(os.environ.get("EMU_PORT", "8765")), log_level="warning")
