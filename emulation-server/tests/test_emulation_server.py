"""pytest for the SEAL emulation server (cd work/orch && pytest -q)."""
import asyncio, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import httpx
import emulation_server as m

H = {"Authorization": f"Bearer {m.TOKEN}"}
NRA = "/ss-nra/v1/unicast-subscriptions"; NEF = "/3gpp-as-session-with-qos/v1/af1/subscriptions"
FLOWS = [{"id": "pano-1", "ue_ip": "10.45.0.11", "demand_mbps": 30}, {"id": "cam-1", "ue_ip": "10.45.0.21", "demand_mbps": 20}, {"id": "cam-2", "ue_ip": "10.45.0.22", "demand_mbps": 20}]


def client(): return httpx.AsyncClient(transport=httpx.ASGITransport(app=m.app), base_url="http://emu", timeout=10)
def run(coro): return asyncio.run(coro)


async def setup(c, **cfg):
    m.NOTIFY_HOOKS.clear()
    await c.post("/emu/reset")
    await c.put("/emu/config", json={"delay_model": "none", "reject_above": {}, "cell_capacity_mbps": 150.0, "default_class_mbps": 100.0, "kpi_source": "static",
                                     "static_delivery_factor": 1.0, "deliver_notifications": False, **cfg})
    await c.put("/emu/clock", json={"mode": "manual", "now": 0})
    await c.put("/emu/scenario", json={"flows": FLOWS, "seed": 0})


def nra(ue, mbps, **kw): return {"valTgtUe": {"valUeId": ue}, "uniQosReq": f"5QI=2;GBR-UL={mbps} Mbps", "notifUri": "inproc://ctrl", **kw}


def test_auth_qos_mapping_and_alias_prefix():
    async def t():
        async with client() as c:
            await setup(c)
            assert (await c.post(NRA, json=nra("10.45.0.11", 35))).status_code == 401
            r = await c.post("/mock" + NRA, json=nra("10.45.0.11", 35), headers=H)            # path used by the procedure library
            assert r.status_code == 201 and r.json()["qosFlow"]["5qi"] == 2 and r.json()["shaping"]["rate_mbps"] == 35 and "Location" in r.headers
            assert (await c.get("/mock/link")).json()["gbr_sum_mbps"] == 35
    run(t())


def test_admission_duplicate_and_failure_injection():
    async def t():
        async with client() as c:
            await setup(c, cell_capacity_mbps=60.0)
            assert (await c.post(NRA, json=nra("10.45.0.11", 35), headers=H)).status_code == 201
            r = await c.post(NRA, json=nra("10.45.0.21", 35), headers=H); assert r.status_code == 403 and r.json()["cause"] == "INSUFFICIENT_RESOURCES"
            assert (await c.post(NRA, json=nra("10.45.0.11", 10), headers=H)).status_code == 409
            await c.put("/emu/config", json={"reject_above": {"seal-nra": 20}})
            assert (await c.post(NRA, json=nra("10.45.0.22", 25), headers=H)).status_code == 400
            await c.put("/emu/faults", json={"reject_next": 1, "reject_status": 503})
            assert (await c.post(NEF, json={"ueIpv4Addr": "10.45.0.22", "qosReference": "5qi-2", "tscQosReq": {"reqGbrUl": "10 Mbps"}}, headers=H)).status_code == 503
            assert (await c.post(NEF, json={"ueIpv4Addr": "10.45.0.22", "qosReference": "5qi-2", "tscQosReq": {"reqGbrUl": "10 Mbps"}}, headers=H)).status_code == 201
    run(t())


def test_rate_enforcement_gbr_and_max_min_best_effort():
    async def t():
        async with client() as c:
            await setup(c, cell_capacity_mbps=60.0, default_class_mbps=100.0)
            rates = (await c.get("/emu/link")).json()["enforced_rates_mbps"]                 # no grant: 60 shared max-min by 30, 20, 20
            assert abs(sum(rates.values()) - 60) < 1e-6 and abs(rates["pano-1"] - 20) < 1e-6 and abs(rates["cam-1"] - 20) < 1e-6
            await c.post(NRA, json=nra("10.45.0.11", 35), headers=H)
            rates = (await c.get("/emu/link")).json()["enforced_rates_mbps"]                 # granted flow: min(demand, grant); others share 25
            assert rates["pano-1"] == 30 and abs(rates["cam-1"] - 12.5) < 1e-6 and abs(rates["cam-2"] - 12.5) < 1e-6
            r = await c.post("/p4/v1/rules", json={"flow": "cam-1", "max_rate_mbps": 5}, headers=H); assert r.status_code == 201
            rates = (await c.get("/emu/link")).json()["enforced_rates_mbps"]
            assert rates["cam-1"] == 5 and abs(rates["cam-2"] - 20) < 1e-6                   # the capped camera frees capacity for the other
            assert (await c.delete("/p4/v1/rules/" + r.json()["ruleId"], headers=H)).status_code == 204
    run(t())


def test_session_lifecycle_expiry_renewal_release_and_termination_notification():
    async def t():
        async with client() as c:
            await setup(c); got = []; m.NOTIFY_HOOKS.append(lambda uri, body: got.append((uri, body)))
            r = await c.post(NRA, json=nra("10.45.0.11", 35, duration=10), headers=H); sid = r.json()["subscriptionId"]; loc = r.headers["Location"]
            await c.post("/emu/tick", json={"dt": 6})
            assert (await c.get(loc, headers=H)).status_code == 200
            r = await c.patch(loc, json={"duration": 10}, headers=H); assert r.status_code == 200 and abs(r.json()["expiresAt"] - 16) < 1e-6      # renewal restarts the validity
            await c.post("/emu/tick", json={"dt": 6}); assert (await c.get(loc, headers=H)).status_code == 200                                    # t = 12 < 16
            r = await c.put(loc, json=nra("10.45.0.11", 40, duration=5), headers=H); assert r.status_code == 200 and r.json()["shaping"]["rate_mbps"] == 40
            await c.post("/emu/tick", json={"dt": 6})                                                                                               # t = 18 >= 17 -> expired
            assert (await c.get(loc, headers=H)).status_code == 404 and (await c.get("/emu/link")).json()["gbr_sum_mbps"] == 0
            term = [b for u, b in got if "eventNotifs" in b]; assert term and term[0]["subscriptionId"] == sid and term[0]["eventNotifs"][0]["cause"] == "DURATION_EXPIRED"
            # NEF session: explicit release
            r = await c.post(NEF, json={"ueIpv4Addr": "10.45.0.21", "qosReference": "5qi-2", "tscQosReq": {"reqGbrUl": "12 Mbps"}, "notificationDestination": "inproc://ctrl"}, headers=H)
            assert (await c.delete(r.headers["Location"], headers=H)).status_code == 204 and (await c.delete(r.headers["Location"], headers=H)).status_code == 404
            st = (await c.get("/emu/state")).json()["stats"]; assert st["expired"] == 1 and st["released"] == 1 and st["renewed"] == 2
    run(t())


def test_nrm_monitoring_reports_delivered_rate_delay_loss():
    async def t():
        async with client() as c:
            await setup(c, static_delivery_factor=0.5, static_delay_ms=20.0); got = []; m.NOTIFY_HOOKS.append(lambda uri, body: got.append(body))
            await c.post(NRA, json=nra("10.45.0.11", 35), headers=H)
            r = await c.post("/ss-nrm/v1/subscriptions", json={"valUeIds": ["10.45.0.11"], "monRep": {"repPeriod": 2}, "notifUri": "inproc://ctrl"}, headers=H); assert r.status_code == 201
            await c.post("/emu/tick", json={"dt": 1}); assert not [b for b in got if "measData" in b]            # period not yet elapsed
            await c.post("/emu/tick", json={"dt": 1}); reps = [b for b in got if "measData" in b]; assert len(reps) == 1
            md = reps[0]["measData"][0]
            assert md["valUeId"] == "10.45.0.11" and m.mbps_of(md["avgDataRate"]) == 15.0 and md["avgPlr"] == 500 and md["ulDelay"] == 10.0 and md["timeStamp"] == 2.0
            pull = (await c.get("/ss-nrm/v1/measurements", params={"valUeId": "10.45.0.11"}, headers=H)).json()["measData"]; assert m.mbps_of(pull[0]["avgDataRate"]) == 15.0
            assert (await c.delete(r.headers["Location"], headers=H)).status_code == 204
    run(t())


def test_nef_qos_monitoring_usage_and_qos_not_guaranteed_events():
    async def t():
        async with client() as c:
            await setup(c, static_delivery_factor=0.6); got = []; m.NOTIFY_HOOKS.append(lambda uri, body: got.append(body))
            body = {"ueIpv4Addr": "10.45.0.11", "qosReference": "5qi-2", "tscQosReq": {"reqGbrUl": "35 Mbps"}, "notificationDestination": "inproc://ctrl",
                    "qosMonInfo": {"reqQosMonParams": ["UPLINK"], "repFreqs": ["PERIODIC"], "repPeriod": 1}}
            r = await c.post(NEF, json=body, headers=H); assert r.status_code == 201
            await c.post("/emu/tick", json={"dt": 1})
            ev = [e for b in got for e in b.get("eventReports", [])]; kinds = [e["event"] for e in ev]
            assert "QOS_MONITORING" in kinds and "USAGE_REPORT" in kinds and "QOS_NOT_GUARANTEED" in kinds
            qm = next(e for e in ev if e["event"] == "QOS_MONITORING")["qosMonReports"][0]; assert m.mbps_of(qm["ulDataRate"]) == 18.0
            usage = next(e for e in ev if e["event"] == "USAGE_REPORT")["accumulatedUsage"]; assert usage["totalVolume"] == int(18e6 / 8)
            await c.put("/emu/config", json={"static_delivery_factor": 1.0}); got.clear(); await c.post("/emu/tick", json={"dt": 1})
            assert "QOS_GUARANTEED" in [e["event"] for b in got for e in b.get("eventReports", [])]
    run(t())


def test_adae_analytics_and_switch_counters():
    async def t():
        async with client() as c:
            await setup(c, static_delivery_factor=0.8); got = []; m.NOTIFY_HOOKS.append(lambda uri, body: got.append(body))
            r = await c.post("/ss-adae/v1/app-performance-subscriptions", json={"valUeIds": ["10.45.0.21"], "repPeriod": 2, "window": 10, "notifUri": "inproc://ctrl"}, headers=H); assert r.status_code == 201
            for _ in range(4): await c.post("/emu/tick", json={"dt": 1})
            an = [b for b in got if "analytics" in b]; assert len(an) == 2
            a = an[-1]["analytics"][0]; assert a["valUeId"] == "10.45.0.21" and a["samples"] == 4 and m.mbps_of(a["statistics"]["avgDataRate"]) == 16.0 and a["statistics"]["demandSatisfaction"] == 0.8
            assert 0 < a["prediction"]["confidence"] <= 1
            pull = (await c.get("/ss-adae/v1/app-performance", params={"valUeId": "10.45.0.21", "window": 2}, headers=H)).json()["analytics"][0]; assert pull["samples"] == 2
            cnt = (await c.get("/p4/v1/counters", params={"flow": "cam-1"}, headers=H)).json()["counters"][0]
            assert cnt["rx_bytes"] == 4 * int(16e6 / 8) and cnt["dropped_bytes"] == 4 * int(4e6 / 8) and cnt["rx_packets"] > 0
    run(t())


def test_telemetry_fault_injection_stale_silent_implausible():
    async def t():
        async with client() as c:
            await setup(c); got = []; m.NOTIFY_HOOKS.append(lambda uri, body: got.append(body))
            await c.post("/ss-nrm/v1/subscriptions", json={"valUeIds": ["10.45.0.11"], "monRep": {"repPeriod": 1}, "notifUri": "inproc://ctrl"}, headers=H)
            await c.post("/emu/tick", json={"dt": 1}); assert got[-1]["measData"][0]["timeStamp"] == 1.0
            await c.put("/emu/faults", json={"telemetry": "stale"}); await c.post("/emu/tick", json={"dt": 1})
            assert got[-1]["measData"][0]["timeStamp"] == 1.0                                              # old report repeated
            await c.put("/emu/faults", json={"telemetry": "silent"}); n = len(got); await c.post("/emu/tick", json={"dt": 1}); assert len(got) == n
            await c.put("/emu/faults", json={"telemetry": "implausible"}); await c.post("/emu/tick", json={"dt": 1})
            assert m.mbps_of(got[-1]["measData"][0]["avgDataRate"]) == 1500.0
    run(t())


def test_trace_source_draws_from_stored_simulations():
    async def t():
        async with client() as c:
            await setup(c, kpi_source="trace")
            flows = [{"id": f"f{i}", "ue_ip": f"10.45.0.{i}", "demand_mbps": d, "kind": "xr-video"} for i, d in enumerate([30, 30] + [10] * 8)]
            await c.put("/emu/scenario", json={"cell": {"access": "5g", "band_hz": 3.5e9, "numerology": 3, "sim_time": 30, "geometry": "all_around"}, "flows": flows, "seed": 0})   # stored runs of this cell: UEs all around the gNB
            k = (await c.post("/emu/tick", json={"dt": 1})).json()["kpis"]
            assert len(k) == 10 and all(0 <= v["goodput_mbps"] <= v["offered_mbps"] + 1e-9 for v in k.values()) and sum(v["goodput_mbps"] for v in k.values()) > 20
    run(t())
