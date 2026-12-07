# ns3_eval — cached simulator-evaluation service

`work/ns3_runs/ns3_eval.py` turns a scenario description (`spec`) and a `seed` into the KPIs of one ns-3.45 / 5G-LENA (or Wi-Fi)
simulation. Results are cached on disk, so a (spec, seed) pair is simulated at most once. Standard library only (any venv).

```python
import sys; sys.path.insert(0, "work/ns3_runs")
from ns3_eval import evaluate, evaluate_batch, cached, cache_key
kpis = evaluate(spec, seed)                      # blocks; runs through capped.sh (pool ns3-data, 2 × 1300M) if not cached
res  = evaluate_batch([(spec, s) for s in range(10)])   # ≤ 2 simulations at a time; failed items come back as {"error": ...}
hit  = cached(spec, seed)                        # None if not in the cache (never starts a simulation)
```
```bash
python3 work/ns3_runs/ns3_eval.py --spec spec.json --seed 3 --out kpis.json
python3 work/ns3_runs/ns3_eval.py --batch specs.jsonl --out results.jsonl     # lines: {"spec": {...}, "seed": k}; idempotent, restartable
python3 work/ns3_runs/ns3_eval.py --prepopulate                               # import the static campaign runs (grid, request-vs-delivered)
python3 work/ns3_runs/ns3_eval.py --spec spec.json --print-config             # show the generated driver config
```
Environment overrides: `NS3_POOL` (default `ns3-data`; the RL stream sets `ns3-rl`), `NS3_MAX` (default 2), `NS3_MEM` (1300M), `NS3_EVAL_CACHE`, `NS3_EVAL_RUNS`, `NS3_DIR`, `NS3_VENV`, `CAPPED_SH`.
Cache: `work/ns3_runs/cache/<sha1(normalised spec, seed, schema)>.json` (committed); raw run directories `work/ns3_runs/eval_runs/<key>/` (not committed). The normalised spec contains the simulated duration and the geometry, so a record is never reused for another duration or placement. Records of the earlier geometry are in `work/ns3_runs/cache_all_around/` and are returned only for `"geometry": "all_around"`.

## Spec
```json
{"access": "5g",                 // "5g" | "wifi"
 "band_hz": 3.5e9,               // 5g only: carrier, e.g. 0.7e9 | 2.1e9 | 3.5e9 (100 MHz bandwidth)       default 3.5e9
 "numerology": 2,                // 5g only: 1 | 2 | 3                                                        default 2
 "sim_time": 20,                 // seconds of simulated time; traffic runs from t = 3 s to the end           default 20
 "ues": [                        // one sending UE (camera) per entry; all streams go to one observer UE
   {"rate_mbps": 30, "kind": "xr-video", "mobility": "static"},
   {"rate_mbps": 10, "kind": "cbr",      "mobility": "cv5"}],
 "observer_mobility": "static",  // optional, 5g only                                                         default "static"
 "geometry": "sector",           // 5g only: "sector" | "all_around" (see Geometry)                           default "sector"
 "direction": "tangential",      // only with "geometry": "all_around": "tangential" | "radial" straight-line motion   default "tangential"
 "bandwidth_hz": 100e6,          // optional, 5g only: channel bandwidth                                        default: 100 MHz
 "cbr_packet_bytes": 1500,       // optional: UDP payload of the cbr datagrams (1500 = two IP fragments; <= 1472 unfragmented)   default 1500
 "scheduler": "TdmaPF",          // 5g only: MAC scheduler TdmaPF | OfdmaPF | TdmaRR | OfdmaRR | TdmaQos | OfdmaQos   default "TdmaPF"
 "tdd_pattern": "DL|S|UL|UL|DL|DL|S|UL|UL|DL|",   // optional, 5g only: slot pattern of the carrier              default: every slot flexible
 "gnb_qos_streams": [0, 1],      // optional, 5g only: indices into "ues" of the video streams with the guaranteed treatment in the gNB   default: none
 "beamforming": "DirectPath",    // optional, 5g only: DirectPath | QuasiOmniDirectPath | DirectPathQuasiOmni | CellScan   default: DirectPath
 "sector_deg": 120,              // optional, 5g only: opening angle of the sector in front of the panel       default 120
 "sym_per_beam": "LOAD_BASED"}   // optional, 5g only: OFDMA symbols per beam LOAD_BASED|ROUND_ROBIN|PROPORTIONAL_FAIR   default: ns-3 default
```
Optional keys enter the cache key only when given, so specs without them keep their cached results.
- `scheduler` is part of the spec and of the cache key; the default is the TDMA proportional-fair scheduler (`NrMacSchedulerTdmaPF`), the radio setting of all reported experiments. Results simulated with the OFDMA proportional-fair scheduler (the driver's original default) are returned only for an explicit `"scheduler": "OfdmaPF"`; their cache entries carry no scheduler field.
- `kind`: `xr-video` = 3GPP generic video source (60 frames/s, one UDP datagram per frame, i.e. `rate/60/8` bytes per frame — 62.5 kB at 30 Mbit/s, fragmented into 1480-byte IP fragments); `cbr` = constant bit rate, 1500-byte UDP datagrams.
- `mobility`: `static` or `cv<speed>` (constant speed in m/s, e.g. `cv5`, `cv10`, `cv15`). With the default geometry a moving UE travels at that speed between random waypoints inside the sector (no pause). When any UE moves, the 3GPP channel is regenerated every 100 ms (the beam-update period); static specs keep one channel realisation per seed.
- Topology: node 0 = server behind the gNB (5g) or the access point (wifi), node 1 = observer UE/station, nodes 2… = `ues[i]`. Radio parameters are those of the driver (`artifacts/ns3/ns3_params.md`).
- `seed` → ns-3 `RngSeedManager::SetRun(seed)` (`SetSeed(1)`).
- Rates may be any positive number; `access = "wifi"` supports only `mobility = "static"`.

- `tdd_pattern` and `gnb_qos_streams` enter the cache key only when given (an empty list counts as not given), so every specification without them keeps its key and its record. `TdmaQos` / `OfdmaQos` are the QoS-aware schedulers of the NR module (proportional fair weighted with the priority level of each flow's 5QI); with them the configuration also selects the module's QoS logical-channel algorithm. `gnb_qos_streams` requires such a scheduler and `xr-video` streams: each listed stream gets a dedicated bearer of class 5QI 2 on both legs (sending and receiving UE) with its rate as guaranteed bit rate; the other streams stay on the default bearer. This gives the listed streams a priority weight, not a guaranteed rate; on a carrier with flexible slots it does not protect their downlink leg (`artifacts/ns3/qos_in_gnb_check.md`).

## Geometry (5G)
The gNB has one antenna panel that faces one direction. A UE beside or behind the panel has a weak uplink, and its transport blocks then take the symbols that the downlink of all streams needs (`artifacts/ns3/METHOD.md`, 'Mobility and simulated duration'). The service therefore places every UE where the panel serves it:
- `"geometry": "sector"` (default): all UEs (cameras and observer) are dropped inside the sector of `sector_deg` = 120° in front of the panel, 10–50 m from the gNB (uniform in bearing and in distance, seeded). A moving UE (`cv<speed>`) starts at its drop position and travels at constant speed between random waypoints drawn in the same region, without pause; the sector is convex, so the UE stays inside it for any `sim_time`. Acceptance test (`artifacts/ns3/sector_acceptance.csv`): the goodput deficit does not drift between 8, 20 and 30 s.
- `"geometry": "all_around"` (only when asked for): the earlier placement — UEs dropped 10–50 m all around the gNB; a moving UE follows a straight line (`direction`), so its result depends on `sim_time`. All records simulated before the change belong to it (`work/ns3_runs/cache_all_around/`, 1462 records, moved unchanged apart from the added label `"geometry": "all_around"` in their `spec`); the campaigns that keep this placement ask for it explicitly.
- What changed for callers: a spec without `geometry` now means the sector geometry and has a new cache key; nothing simulated before is returned for it. Wi-Fi specs and records are unchanged. `sim_time` (default 20) is part of the key as before.

## Return value
```json
{"schema": 2, "key": "<sha1>", "spec": {…normalised…}, "seed": 3, "source": "ns3_eval" | "campaign C1/3.5GHz_num3",
 "wall_s": 123.4, "rss_mb": 910,
 "flows": [{"ue": 0, "node": 2, "kind": "xr-video", "mobility": "static", "rate_mbps": 30.0,
            "goodput_mbps": 21.3,      // payload of completely received frames / active time (sim_time − 3 s)  ← use this
            "deficit": 0.29,           // max(0, 1 − goodput/rate)                                              ← use this
            "frame_loss": 0.29,        // 1 − received frames / sent frames (a frame is lost if any fragment is lost)
            "delay_ms": 34.4, "jitter_ms": 4.5,          // means over received frames; null if nothing was received
            "thr_mbps": 29.4, "deficit_thr": 0.02,       // the driver's original definition: rxBytes·8/(t_lastRx − t_firstTx); it
                                                         //   overstates the rate of a flow that stalls and is kept for comparison only
            "tx_frames": 1623, "rx_frames": 1152, "fragments_per_frame": 43, "found": true}, …],
 "agg": {"n_flows": 10, "deficit_mean": 0.30, "goodput_sum_mbps": 87.6, "req_sum_mbps": 140.0, "frame_loss_mean": 0.30,
         "delay_ms_mean": 60.6, "jitter_ms_mean": 8.6, "deficit_thr_mean": 0.19, "thr_sum_mbps": 107.5, "all_flows_found": true}}
```
`agg.*_mean` are means over the flows (delay/jitter over flows that received at least one frame).

## Cost and behaviour
- Wall-clock ≈ 25–40 s for 4 UEs / 8 s, ≈ 2–4 min for 10 UEs / 20–30 s; peak RSS ≈ 0.9 GB per simulation.
- Concurrent callers are safe: one runner per key (file lock), others wait and read the cache; the pool admits two simulations.
- A failed simulation raises `RuntimeError` (API) or yields `{"error": …}` (batch); nothing is written to the cache.
- Pre-populated entries (source `campaign …`, `ns3_eval.py --prepopulate`): the 30 s static runs of the grid (2×30 + 8×10 Mbit/s, 3 carriers × 3 numerologies) and of the request-versus-delivered campaign (2×30 + 8×20, 2×30 + 8×11), seeds 0–9, with TDMA-PF (110 entries); the corresponding runs with the OFDMA scheduler, plus 9×20 Mbit/s, are returned for `"scheduler": "OfdmaPF"` (130 entries).

## Capacity calibration of the radio variants (`artifacts/ns3/capacity_calibration.csv`)
- `python3 work/ns3_runs/capacity_calibration.py --run` searches, per variant, the largest per-UE video rate on the ladder 5–30 Mbit/s (then 2.5 and 1) that is carried with a mean deficit ≤ 0.05; every simulated point is a row (`sum_goodput_mbps`, `mean_deficit`, `carried`), `largest_carried_sum_mbps` is the result per variant. Variants: the cells n78-100-30, n78-100-60, n41-50-30, n257-200-120 with 6 or 3 camera UEs, static or at 10 m/s, and the Wi-Fi access point with 6 or 3 stations.
- Geometry and duration: sector geometry (column `placement`), **20 s of simulated time** (`sim_time_s`), seed 0 — the duration of the training and held-out simulations of the learning study, so calibration and use are the same condition.
- Offering more than a cell carries lowers its sum goodput sharply, so the goodput under overload is not a capacity: use `largest_carried_sum_mbps` for capacity-model values and keep demand levels at or below it.
- Values (`largest_carried_sum_mbps`, video; * = the top of the ladder, 30 Mbit/s per UE, is carried):

| cell | 6 UEs, static | 6 UEs, 10 m/s | 3 UEs, static | 3 UEs, 10 m/s |
|---|---|---|---|---|
| n78-100-30 (3.5 GHz, 100 MHz, 30 kHz) | 90 | 90 | 75 | 75 |
| n78-100-60 (3.5 GHz, 100 MHz, 60 kHz) | 120 | 120 | 90* | 90* |
| n41-50-30 (2.6 GHz, 50 MHz, 30 kHz) | 60 | 60 | 60 | 60 |
| n257-200-120 (28 GHz, 200 MHz, 120 kHz) | 180* | 180* | 90* | 90* |
| wifi-ap | 15 | – | 15 | – |

- Against the archived calibration (UEs all around the gNB, 8 s): every static value is the same, and the only change is n257-200-120 with six UEs at 10 m/s, 180* instead of 150. Inside the sector a moving UE is served like a static one (same value in every cell), so the operating points of the capacity model do not change.
- Cost of a 20 s run on the sector geometry: median 74 s wall, 90th percentile 141 s, maximum 180 s (six 30 Mbit/s UEs); 44 simulations for the 16 5G variants.
- Archived: `capacity_calibration_all_around_8s_archived.csv` (the same variants with UEs all around the gNB, straight-line motion, 8 s; its `cv10` rows hold for 8 s only) and `capacity_calibration_100MHz_grid_archived.csv` (100 MHz grid, numerology 1–3 at 0.7 / 2.1 / 3.5 GHz).
