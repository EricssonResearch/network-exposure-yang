#!/usr/bin/env python3
"""Cached simulator-evaluation service: one ns-3 / 5G-LENA (or Wi-Fi) run per (spec, seed), KPIs as a dict.

Python API
    from ns3_eval import evaluate, evaluate_batch
    kpis = evaluate(spec, seed)                      # blocks until the run is finished (or returns the cached result)
    results = evaluate_batch([(spec, seed), ...])    # runs all missing ones, at most NS3_MAX at a time

CLI
    ns3_eval.py --spec spec.json --seed 3 --out kpis.json
    ns3_eval.py --batch specs.jsonl [--out results.jsonl]     # one JSON object per line: {"spec": {...}, "seed": k}
    ns3_eval.py --prepopulate                                   # import matching runs of the C1-C4 campaigns into the cache
    ns3_eval.py --key --spec spec.json --seed 3                 # print the cache key only

Every simulation is launched through work/tools/capped.sh (pool NS3_POOL=`ns3-data`, NS3_MAX=2 concurrent, NS3_MEM=1300M each);
results are cached in work/ns3_runs/cache/<sha1>.json, so repeated calls cost nothing and interrupted batches can be
restarted. Only the Python standard library is needed (any venv). Spec and return schema: README_ns3_eval.md.

Optional cell settings beyond carrier, bandwidth and numerology: "scheduler" (TdmaPF by default; TdmaQos / OfdmaQos are the QoS-aware
schedulers of the NR module), "tdd_pattern" (slot pattern, e.g. "DL|S|UL|UL|DL|DL|S|UL|UL|DL|"; default: every slot flexible) and
"gnb_qos_streams" (indices of the video streams that get dedicated bearers of a prioritised 5QI on both legs; needs a QoS-aware
scheduler). Each enters the cache key only when given, so specifications without them keep their keys and records.

Geometry (5G): by default ("geometry": "sector") all UEs are dropped inside the 120-degree sector in front of the gNB's antenna
panel, 10-50 m from the gNB, and a moving UE ("mobility": "cv<speed>") travels at that constant speed between random waypoints
inside the same sector, so it stays in the sector for any simulated duration. Geometry and simulated duration are part of the
cache key. Runs with the earlier geometry (UEs dropped all around the gNB, moving UEs on straight lines) are addressed only by
asking for "geometry": "all_around" explicitly; their records are kept in work/ns3_runs/cache_all_around/.
"""
from __future__ import annotations

import argparse, fcntl, hashlib, json, math, os, re, subprocess, sys, time
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.abspath(os.path.join(HERE, "..", "..", ".."))                       # .../work
NS3 = os.environ.get("NS3_DIR", os.path.join(WORK, "ns3", "ns-allinone-3.45", "ns-3.45"))
VENV = os.environ.get("NS3_VENV", os.path.join(WORK, "venvs", "venv_ns3", "bin", "activate"))
CAPPED = os.environ.get("CAPPED_SH", os.path.join(WORK, "tools", "capped.sh"))
CACHE = os.environ.get("NS3_EVAL_CACHE", os.path.join(HERE, "cache"))
CACHE_ALL_AROUND = os.environ.get("NS3_EVAL_CACHE_ALL_AROUND", os.path.join(HERE, "cache_all_around"))   # records of the earlier geometry
RUNS = os.environ.get("NS3_EVAL_RUNS", os.path.join(HERE, "eval_runs"))
LOG = os.path.join(WORK, "logs", "ns3_eval.log")
NS3_POOL = os.environ.get("NS3_POOL", "ns3-data")     # pool name and limits of the job wrapper
NS3_MAX = int(os.environ.get("NS3_MAX", "2")); NS3_MEM = os.environ.get("NS3_MEM", "1300M")
SCHEMA = 2
TRAFFIC_START_S = 3.0          # XR and CBR sources start at t = 3 s (driver convention)
MOBILE_CHANNEL_UPDATE_MS = 100  # 3GPP channel coherence time used when any UE moves (= beamforming update period)
BANDS = {0.7e9, 2.1e9, 3.5e9}
SCHEDULERS = ("TdmaPF", "OfdmaPF", "TdmaRR", "OfdmaRR", "TdmaQos", "OfdmaQos"); DEFAULT_SCHEDULER = "TdmaPF"
QOS_SCHEDULERS = ("TdmaQos", "OfdmaQos")      # QoS-aware schedulers of the NR module (priority level of the 5QI as a weight); run with the QoS logical-channel algorithm
GNB_QOS_BEARER = "GBR_CONV_VIDEO"             # class of the dedicated bearers of the streams with the guaranteed treatment in the gNB (5QI 2, priority level 40)
TDD_PATTERN = re.compile(r"((DL|UL|S|F)\|)+")
BEAMFORMING = ("DirectPath", "QuasiOmniDirectPath", "DirectPathQuasiOmni", "CellScan")
GEOMETRIES = ("sector", "all_around"); DEFAULT_GEOMETRY = "sector"; SECTOR_DEG = 120.0


# ------------------------------------------------------------------ spec
def normalise(spec: dict) -> dict:
    """Fill defaults and validate; the normalised spec (with the seed) defines the cache key."""
    s = {"access": spec.get("access", "5g"), "sim_time": float(spec.get("sim_time", 20))}
    if s["access"] not in ("5g", "wifi"): raise ValueError("access must be '5g' or 'wifi'")
    if s["access"] == "5g":
        s["band_hz"] = float(spec.get("band_hz", 3.5e9)); s["numerology"] = int(spec.get("numerology", 2))
        if s["numerology"] not in (0, 1, 2, 3, 4): raise ValueError("numerology must be 0..4")
        geometry = spec.get("geometry") or DEFAULT_GEOMETRY
        if geometry not in GEOMETRIES: raise ValueError(f"geometry must be one of {GEOMETRIES}")
        if geometry == "sector":                                  # UEs inside the sector in front of the panel; moving UEs on waypoints inside it
            s["geometry"] = "sector"; s["sector_deg"] = float(spec.get("sector_deg", SECTOR_DEG))
            if not 0 < s["sector_deg"] <= 180: raise ValueError("sector_deg must be in (0, 180] for geometry 'sector' (a convex region)")
        else:                                                     # earlier geometry: drop all around the gNB, straight-line motion
            s["geometry"] = "all_around"; s["direction"] = spec.get("direction", "tangential")
            if s["direction"] not in ("tangential", "radial"): raise ValueError("direction must be tangential|radial")
        s["observer_mobility"] = spec.get("observer_mobility", "static")
        _speed(s["observer_mobility"])
        if spec.get("sym_per_beam") is not None:                  # optional: OFDMA symbol distribution among beams (default: driver / ns-3 default LOAD_BASED)
            s["sym_per_beam"] = str(spec["sym_per_beam"]).upper()
            if s["sym_per_beam"] not in ("LOAD_BASED", "ROUND_ROBIN", "PROPORTIONAL_FAIR"): raise ValueError("sym_per_beam must be LOAD_BASED|ROUND_ROBIN|PROPORTIONAL_FAIR")
        s["scheduler"] = spec.get("scheduler") or DEFAULT_SCHEDULER    # MAC scheduler; part of the spec and of the cache key
        if s["scheduler"] not in SCHEDULERS: raise ValueError(f"scheduler must be one of {SCHEDULERS}")
        if spec.get("beamforming") is not None:                   # optional beamforming method (default: the driver's direct-path beams)
            if spec["beamforming"] not in BEAMFORMING: raise ValueError(f"beamforming must be one of {BEAMFORMING}")
            s["beamforming"] = spec["beamforming"]
        if spec.get("bandwidth_hz") is not None:                  # optional: channel bandwidth (default: the driver's 100 MHz); enters the key only when given
            s["bandwidth_hz"] = float(spec["bandwidth_hz"])
            if not 1e6 <= s["bandwidth_hz"] <= 400e6: raise ValueError("bandwidth_hz must be between 1 MHz and 400 MHz")
        if spec.get("tdd_pattern"):                               # optional: slot pattern of the carrier (default: every slot flexible); enters the key only when given
            s["tdd_pattern"] = str(spec["tdd_pattern"])
            if not TDD_PATTERN.fullmatch(s["tdd_pattern"]): raise ValueError("tdd_pattern must be a sequence of DL| UL| S| F| (e.g. 'DL|S|UL|UL|DL|DL|S|UL|UL|DL|')")
        if geometry == "all_around" and spec.get("sector_deg") is not None:   # earlier geometry with the drop restricted to a sector (straight-line motion as before)
            s["sector_deg"] = float(spec["sector_deg"])
            if not 0 < s["sector_deg"] <= 360: raise ValueError("sector_deg must be in (0, 360]")
    if spec.get("cbr_packet_bytes") is not None:                  # optional: UDP payload of the constant-bit-rate datagrams (default 1500 bytes,
        s["cbr_packet_bytes"] = int(spec["cbr_packet_bytes"])     # i.e. two IP fragments at the 1500-byte MTU; <= 1472 is unfragmented)
        if not 64 <= s["cbr_packet_bytes"] <= 65000: raise ValueError("cbr_packet_bytes must be 64..65000")
    ues = spec.get("ues") or []
    if not ues: raise ValueError("spec needs at least one entry in 'ues'")
    s["ues"] = []
    for u in ues:
        kind = u.get("kind", "xr-video"); mob = u.get("mobility", "static"); rate = float(u["rate_mbps"])
        if kind not in ("xr-video", "cbr"): raise ValueError("ue.kind must be 'xr-video' or 'cbr'")
        if rate <= 0: raise ValueError("ue.rate_mbps must be positive")
        if s["access"] == "wifi" and mob != "static": raise ValueError("mobility is only modelled for access='5g'")
        _speed(mob); s["ues"].append({"rate_mbps": rate, "kind": kind, "mobility": mob})
    if spec.get("gnb_qos_streams"):                               # optional: indices (into 'ues') of the streams with the guaranteed treatment in the gNB:
        q = sorted({int(i) for i in spec["gnb_qos_streams"]})     # dedicated bearers of a prioritised 5QI on both legs; enters the key only when not empty
        if s["access"] != "5g": raise ValueError("gnb_qos_streams needs access='5g'")
        if any(i < 0 or i >= len(s["ues"]) or s["ues"][i]["kind"] != "xr-video" for i in q): raise ValueError("gnb_qos_streams must name xr-video entries of 'ues'")
        if s["scheduler"] not in QOS_SCHEDULERS: raise ValueError(f"gnb_qos_streams has an effect only with a QoS-aware scheduler {QOS_SCHEDULERS}")
        s["gnb_qos_streams"] = q
    return s


def _speed(mob: str) -> float:
    if mob == "static": return 0.0
    m = re.fullmatch(r"cv(\d+(?:\.\d+)?)", mob)
    if not m: raise ValueError("mobility must be 'static' or 'cv<speed m/s>' (e.g. cv5, cv15)")
    return float(m.group(1))


def cache_key(spec: dict, seed: int) -> str:
    """sha1 of (normalised spec, seed, schema). The normalised spec contains the simulated duration and, for the default
    geometry, "geometry": "sector" and the sector angle. Records of the earlier geometry carry no geometry field in their key
    and are addressed only by asking for "geometry": "all_around"; entries simulated with the OFDMA-PF scheduler carry no
    scheduler field (they predate the field) and are addressed only by asking for "scheduler": "OfdmaPF" explicitly."""
    k = normalise(spec)
    if k.get("scheduler") == "OfdmaPF": del k["scheduler"]
    if k.get("geometry") == "all_around": del k["geometry"]
    return hashlib.sha1(json.dumps({"spec": k, "seed": int(seed), "schema": SCHEMA}, sort_keys=True).encode()).hexdigest()


# ------------------------------------------------------------------ config
def make_config(spec: dict, seed: int, rundir: str) -> str:
    s = normalise(spec); n = len(s["ues"]); nodes = n + 2            # node 0 = server/AP, node 1 = observer, nodes 2.. = cameras
    xr = [(i + 2, u["rate_mbps"]) for i, u in enumerate(s["ues"]) if u["kind"] == "xr-video"]
    cbr = [(i + 2, u["rate_mbps"]) for i, u in enumerate(s["ues"]) if u["kind"] == "cbr"]
    cfg = [f"[DEFAULT]\nrndSeed=1\nrndRun={int(seed)}\nsimTime={s['sim_time']}\ntcpBufferMultiplicator=3\nbaseBW=100Mbps\nnTCP=1\n"
           f"schedQueueDiscSize=190KB\nPacketSize=1400\nflownum=1\nnumNodes={nodes}\nflowmonOut={os.path.join(rundir, 'flowmon-results.xml')}\n"]
    if s["access"] == "5g":
        speeds = [_speed(s["observer_mobility"])] + [_speed(u["mobility"]) for u in s["ues"]]
        upd = f"channelUpdatePeriod_ms={MOBILE_CHANNEL_UPDATE_MS}\n" if any(v > 0 for v in speeds) else ""
        sect = f"ueSectorDeg={s['sector_deg']:g}\n" if "sector_deg" in s else ""; sector = s.get("geometry") == "sector"
        spb = f"symPerBeam={s['sym_per_beam']}\n" if "sym_per_beam" in s else ""
        spb += f"scheduler={s['scheduler']}\n"
        spb += f"bandwidth_hz={s['bandwidth_hz']:g}\n" if "bandwidth_hz" in s else ""
        spb += f"beamforming={s['beamforming']}\n" if "beamforming" in s else ""
        spb += "lcAlgorithm=Qos\n" if s["scheduler"] in QOS_SCHEDULERS else ""
        spb += f"tddPattern={s['tdd_pattern']}\n" if "tdd_pattern" in s else ""
        cfg.append(f"[5GNR]\nserverNodes=0\nUEs={','.join(str(i) for i in range(1, nodes))}\ncentralFrequency={s['band_hz']:g}\nnumerology={s['numerology']}\n{upd}{sect}{spb}")
        if xr:
            qos = ""
            if s.get("gnb_qos_streams"):                          # indices among the video streams (the driver counts the entries of VRtraffic)
                order = [k for k, _ in xr]; qos = f"qosStreams={','.join(str(order.index(i + 2)) for i in s['gnb_qos_streams'])}\nqosBearer={GNB_QOS_BEARER}\nqosGbr=1\n"
            cfg.append(f"[5Gtraffic]\nARtraffic=\nVRtraffic={','.join(f'{k}-1' for k, _ in xr)}\nCGtraffic=\n{qos}VRDataRate={','.join(f'{r:g}' for _, r in xr)}\n")
        if any(v > 0 for v in speeds):
            if sector: cfg.append(f"[Mobility]\nmodel=sector_waypoint\nspeeds_mps={','.join(f'{v:g}' for v in speeds)}\n")
            else: cfg.append(f"[Mobility]\nmodel=velocity\nspeeds_mps={','.join(f'{v:g}' for v in speeds)}\ndirection={s['direction']}\n")
    else:
        cfg.append(f"[WiFi]\nAP=0\nclients={','.join(str(i) for i in range(1, nodes))}\n")
        if xr:
            cfg.append(f"[XRtraffic]\ntraffic={','.join(f'{k}-1' for k, _ in xr)}\nrates_mbps={','.join(f'{r:g}' for _, r in xr)}\nfps=60\nstart_s=3.0\n")
    pkt = s.get("cbr_packet_bytes", 1500)
    for rate in sorted({r for _, r in cbr}):
        links = ",".join(f"{k}-1" for k, r in cbr if r == rate)
        cfg.append(f"[Camera-to-UE.{rate:g}]\ntraffic={links}\ninterval_ms={pkt * 8 / (rate * 1e6) * 1e3:.6f}\nmax_packet=0\npacketsize_byte={pkt}\nstart_s=3.0\n")
    return "\n".join(cfg)


# ------------------------------------------------------------------ parsing
_FLOW = re.compile(r"Flow (\d+) \(([\d.]+):(\d+) \. ([\d.]+):(\d+)")


def parse_run(rundir: str, spec: dict, seed: int, source: str = "ns3_eval") -> dict:
    """KPIs of one finished run directory (stdout.log + flowmon-results.xml)."""
    s = normalise(spec); flows = {}; cur = None
    for line in open(os.path.join(rundir, "stdout.log"), errors="ignore"):
        m = _FLOW.match(line.strip())
        if m:
            cur = {"sport": int(m.group(3)), "dport": int(m.group(5)), "src": m.group(2), "dst": m.group(4)}; flows[m.group(1)] = cur; continue
        if cur is None: continue
        for key, pat in (("tx", r"Tx Packets:\s*(\d+)"), ("thr_mbps", r"Throughput:\s*([\d.eE+-]+)"), ("delay_ms", r"Mean delay:\s*([\d.eE+-]+)"), ("jitter_ms", r"Mean jitter:\s*([\d.eE+-]+)")):
            mm = re.search(pat, line)
            if mm: cur[key] = float(mm.group(1))
    for fs in ET.parse(os.path.join(rundir, "flowmon-results.xml")).getroot().iter("Flow"):
        f = flows.get(fs.get("flowId"))
        if f is not None and fs.get("rxPackets") is not None:
            f["rx"] = float(fs.get("rxPackets")); f["tx_bytes"] = float(fs.get("txBytes", 0)); f["rx_bytes"] = float(fs.get("rxBytes", 0))
    by_port = {f["dport"]: f for f in flows.values()}
    out = []; xi = 0
    for i, u in enumerate(s["ues"]):
        node = i + 2
        if u["kind"] == "xr-video": port = 2001 + xi; xi += 1
        else: port = 20000 + node
        f = by_port.get(port, {})
        tx = f.get("tx", 0.0); rx = f.get("rx", 0.0); thr = f.get("thr_mbps", 0.0) if rx > 0 else 0.0
        frag = max(1, math.ceil((f.get("tx_bytes", 0.0) / tx) / 1480)) if tx else None
        active = max(s["sim_time"] - TRAFFIC_START_S, 1e-9)
        good = max(0.0, (f.get("rx_bytes", 0.0) - 28.0 * rx)) * 8 / 1e6 / active        # payload of completely received frames over the active time
        out.append({"ue": i, "node": node, "kind": u["kind"], "mobility": u["mobility"], "rate_mbps": u["rate_mbps"],
                    "goodput_mbps": round(good, 4), "thr_mbps": round(thr, 4), "delay_ms": round(f.get("delay_ms", 0.0), 4) if rx > 0 else None,
                    "jitter_ms": round(f.get("jitter_ms", 0.0), 4) if rx > 0 else None,
                    "frame_loss": round((tx - rx) / tx, 5) if tx else None, "tx_frames": int(tx), "rx_frames": int(rx),
                    "fragments_per_frame": frag, "deficit": round(max(0.0, (u["rate_mbps"] - good) / u["rate_mbps"]), 5),
                    "deficit_thr": round(max(0.0, (u["rate_mbps"] - thr) / u["rate_mbps"]), 5), "found": bool(f)})
    def mean(key):
        v = [o[key] for o in out if o[key] is not None]; return round(sum(v) / len(v), 5) if v else None
    wall = rss = None
    tp = os.path.join(rundir, "time.txt")
    if os.path.exists(tp):
        t = open(tp, errors="ignore").read()
        m = re.search(r"Elapsed \(wall clock\) time.*?: (?:(\d+):)?(\d+):([\d.]+)", t)
        if m: wall = int(m.group(1) or 0) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
        m = re.search(r"Maximum resident set size \(kbytes\): (\d+)", t)
        if m: rss = round(int(m.group(1)) / 1024)
    return {"schema": SCHEMA, "key": cache_key(spec, seed), "spec": s, "seed": int(seed), "flows": out,
            "agg": {"n_flows": len(out), "deficit_mean": mean("deficit"), "deficit_thr_mean": mean("deficit_thr"), "goodput_sum_mbps": round(sum(o["goodput_mbps"] for o in out), 4), "delay_ms_mean": mean("delay_ms"), "jitter_ms_mean": mean("jitter_ms"),
                    "frame_loss_mean": mean("frame_loss"), "thr_sum_mbps": round(sum(o["thr_mbps"] for o in out), 4),
                    "req_sum_mbps": round(sum(o["rate_mbps"] for o in out), 4), "all_flows_found": all(o["found"] for o in out)},
            "wall_s": wall, "rss_mb": rss, "source": source}


# ------------------------------------------------------------------ run / cache
def _cache_dir(norm: dict) -> str:
    """Directory of a record, from its normalised spec: records of the earlier 5G geometry live in their own directory, so that
    the default cache holds the current geometry only."""
    return CACHE_ALL_AROUND if norm["access"] == "5g" and norm.get("geometry") != "sector" else CACHE


def _cache_path(key, spec): return os.path.join(_cache_dir(normalise(spec)), key + ".json")


def cached(spec: dict, seed: int):
    p = _cache_path(cache_key(spec, seed), spec)
    return json.load(open(p)) if os.path.exists(p) else None


def _store(res: dict):
    d = _cache_dir(res["spec"]); os.makedirs(d, exist_ok=True); p = os.path.join(d, res["key"] + ".json"); tmp = p + f".tmp{os.getpid()}"
    json.dump(res, open(tmp, "w"), indent=1); os.replace(tmp, p)


def evaluate(spec: dict, seed: int, force: bool = False) -> dict:
    """Return the KPIs of (spec, seed); runs the simulation through capped.sh if it is not cached."""
    key = cache_key(spec, seed)
    if not force:
        c = cached(spec, seed)
        if c is not None: return c
    rundir = os.path.join(RUNS, key); os.makedirs(rundir, exist_ok=True)
    with open(os.path.join(rundir, ".lock"), "w") as lock:               # one runner per key, others wait and read the cache
        fcntl.flock(lock, fcntl.LOCK_EX)
        if not force:
            c = cached(spec, seed)
            if c is not None: return c
        cfg = os.path.join(rundir, "config.txt"); open(cfg, "w").write(make_config(spec, seed, rundir))
        json.dump({"spec": normalise(spec), "seed": int(seed)}, open(os.path.join(rundir, "spec.json"), "w"), indent=1)
        for f in ("flowmon-results.xml", "stdout.log", "time.txt"):
            if os.path.exists(os.path.join(rundir, f)): os.remove(os.path.join(rundir, f))
        cmd = (f"cd {NS3} && source {VENV} && export OMP_NUM_THREADS=2 && /usr/bin/time -v ./ns3 run --no-build "
               f"'xmlToNs3/xmlToNs3.py {cfg}' > {rundir}/stdout.log 2> {rundir}/time.txt")
        rc = subprocess.call(["bash", CAPPED, NS3_POOL, str(NS3_MAX), NS3_MEM, LOG, "--", cmd])
        if rc != 0 or not os.path.exists(os.path.join(rundir, "flowmon-results.xml")):
            tail = open(os.path.join(rundir, "time.txt"), errors="ignore").read()[-1500:] if os.path.exists(os.path.join(rundir, "time.txt")) else ""
            raise RuntimeError(f"ns-3 run failed (rc={rc}) for key {key}; see {rundir}\n{tail}")
        res = parse_run(rundir, spec, seed); _store(res); return res


def evaluate_batch(items, workers: int | None = None) -> list:
    """items: iterable of (spec, seed). Missing runs are executed with at most NS3_MAX concurrent simulations."""
    items = list(items)
    def one(it):
        try: return evaluate(it[0], it[1])
        except Exception as e: return {"error": str(e), "spec": it[0], "seed": it[1]}
    with ThreadPoolExecutor(workers or NS3_MAX) as ex:
        return list(ex.map(one, items))


# ------------------------------------------------------------------ import of the campaign runs
def prepopulate() -> int:
    """Import the finished static runs of campaigns C1, C3 and C4 whose configuration is expressible as a spec. The scheduler
    of a run is read from its config (campaign directories without a scheduler line used the driver default, OFDMA-PF)."""
    FREQ = {"700MHz": 0.7e9, "2.1GHz": 2.1e9, "3.5GHz": 3.5e9}; n = 0
    def xr(rates, mob="static"): return [{"rate_mbps": r, "kind": "xr-video", "mobility": mob} for r in rates]
    table = []
    for fname, f in FREQ.items():
        for num in (1, 2, 3): table.append(("C1", f"{fname}_num{num}", {"access": "5g", "band_hz": f, "numerology": num, "sim_time": 30, "ues": xr([30, 30] + [10] * 8)}))
    for num in (2, 3):
        table.append(("C3", f"180Mbps_num{num}", {"access": "5g", "band_hz": 3.5e9, "numerology": num, "sim_time": 30, "ues": xr([20] * 9)}))
    table.append(("C4", "req220_before_num2", {"access": "5g", "band_hz": 3.5e9, "numerology": 2, "sim_time": 30, "ues": xr([30, 30] + [20] * 8)}))
    for name in ("req118_after_num2", "req148_after_num2"):     # the same configuration (2 x 30 + 8 x 11 = 148 Mbit/s) under its earlier and its current directory name
        table.append(("C4", name, {"access": "5g", "band_hz": 3.5e9, "numerology": 2, "sim_time": 30, "ues": xr([30, 30] + [11] * 8)}))
    # the constant-velocity runs of campaign C2 are NOT imported: they were simulated without channel updates (frozen channel)
    for root, camp, cfg, spec in [(r, *t) for r in (HERE, os.path.join(HERE, "ofdma_pf")) for t in table]:
        for seed in range(10):
            rd = os.path.join(root, camp, cfg, f"seed{seed}")
            if not (os.path.exists(os.path.join(rd, "DONE_0")) and os.path.exists(os.path.join(rd, "flowmon-results.xml"))): continue
            m = re.search(r"^scheduler=(\w+)", open(os.path.join(rd, "config.txt")).read(), re.M); spec = dict(spec, scheduler=m.group(1) if m else "OfdmaPF", geometry="all_around")   # campaigns with drops all around the gNB
            if os.path.exists(_cache_path(cache_key(spec, seed), spec)): continue
            res = parse_run(rd, spec, seed, source=f"campaign {camp}/{cfg}")
            if res["agg"]["all_flows_found"]: _store(res); n += 1
    return n


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--spec"); ap.add_argument("--seed", type=int, default=0); ap.add_argument("--out"); ap.add_argument("--batch")
    ap.add_argument("--prepopulate", action="store_true"); ap.add_argument("--key", action="store_true"); ap.add_argument("--force", action="store_true")
    ap.add_argument("--print-config", action="store_true"); ap.add_argument("--workers", type=int, default=None, help="concurrent simulations of a batch (default NS3_MAX)")
    a = ap.parse_args()
    if a.prepopulate: print(f"imported {prepopulate()} campaign runs into {CACHE_ALL_AROUND}"); return
    if a.batch:
        items = [json.loads(l) for l in open(a.batch) if l.strip()]
        res = evaluate_batch([(it["spec"], it.get("seed", 0)) for it in items], workers=a.workers)
        out = open(a.out, "w") if a.out else sys.stdout
        for r in res: out.write(json.dumps(r) + "\n")
        bad = sum(1 for r in res if "error" in r); print(f"batch: {len(res) - bad} ok, {bad} failed", file=sys.stderr); sys.exit(1 if bad else 0)
    spec = json.load(open(a.spec))
    if a.key: print(cache_key(spec, a.seed)); return
    if a.print_config: print(make_config(spec, a.seed, "<rundir>")); return
    res = evaluate(spec, a.seed, force=a.force)
    if a.out: json.dump(res, open(a.out, "w"), indent=1)
    else: print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
