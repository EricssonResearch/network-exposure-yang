# Multi-layer YANG models of network exposure — models, corpus and evaluation data

Companion material of the article *AI-Driven Orchestration of Industrial 5G/6G Networks with Closed-loop Control
Modeling of Network Exposure* (submitted to *Computer Communications*).

## Contents

| Directory | Content |
|---|---|
| `yang/` | YANG modules: IETF network topology (RFC 8345) with the device-, network- and application-layer augmentations, port and radio modules, the control-loop module and the connectivity-requirements module |
| `corpus/` | 290 XML instances in eight classes (assets, exposure procedures of 3GPP / CAMARA / TM Forum, 5G-ACIA concepts, IoT devices, access types, use cases, platforms, implementation-specific examples); every instance validates against `yang/` |
| `tools/` | corpus validation with yanglint, control-loop link audit, statistics (bootstrap confidence intervals, tests), plot style |
| `emulation-server/` | SEAL emulation server: SEAL network resource adaptation and monitoring, NEF AF session with QoS, analytics and switch-counter endpoints, session lifecycle, emulated rate enforcement, fault injection; unit tests |
| `simulation/` | simulator-evaluation service (specification → cached KPI record) with the cached KPI records of the simulations behind the article: `cache/` (devices placed inside the sector of the antenna panel, and Wi-Fi) and `cache_all_around/` (devices placed all around the mast; this directory also holds records of further configurations that the article does not report) |
| `benchmark/` | instance sets of the learning comparison (training, validation and test sets per split and size, capability-gap set, simulator-study classes), the asset catalogues they refer to, and the best-known solution per test instance with cost and provenance; data only |
| `results/` | tables, per-run data and figures behind the article: learning, closed loop (series and safeguard ablation), end-to-end experiment, simulation, orchestration, scalability, NETCONF transactions, corpus validation, statistics, and the four pilot analyses of the appendices (scaling with protocol heterogeneity, sequences of exposure requests, cyclic control over the simulated link, tenant isolation on the simulated cell); `experiment_overview.md` lists cell, traffic and capacities per experiment |

## Use

    python tools/yang_validate_full.py --moddir yang --corpus corpus        # needs yanglint (libyang)
    python tools/loop_link_audit.py --corpus corpus --out loop_link_audit.csv
    cd emulation-server && pip install -r requirements.txt && PYTHONPATH=../simulation pytest -q
    python tools/stats_ci.py --csv results/<topic>/<file>.csv --metric <name> --group <column>

`simulation/ns3_eval.py` returns cached records without running a simulator. New simulations need ns-3 with the
5G-LENA module and the configuration-driven simulation driver, which is published separately under the GNU GPL
(https://github.com/ggombos/xmlToNS3); the service starts the driver as a separate process.

## Not part of this package

The implementation of the recommender (environment, policies, exact model, rule and search baselines) and of the
orchestration pipeline and closed-loop controller are not included; the results directory contains their outputs.
The ns-3 simulation driver is not in this package either: it is published in a separate repository under the
GNU GPL (https://github.com/ggombos/xmlToNS3).

## Licence

MIT License, see `LICENSE`. The four IETF modules in `yang/` (`ietf-network`, `ietf-network-topology`, `ietf-inet-types`,
`ietf-yang-types`) are unmodified copies and keep the licence of the IETF Trust stated in their headers. Third-party
material is listed in `THIRD_PARTY.md`.
