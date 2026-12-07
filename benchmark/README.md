# Benchmark data of the learning component

Data only: instance sets, the asset catalogues they refer to, and the best known solution per test instance. No environment,
action mask, rule table, solver or training code is part of this directory.

## Layout

| Path | Content |
|---|---|
| `instances/base/` | base scale (2–12 end devices, 20 device slots): `train_in_distribution`, `validation_in_distribution`, `train_pool`, `validation_pool`, and the four test sets `test_in_distribution`, `test_unseen_procedure_family`, `test_unseen_layouts` (150 instances each, as evaluated) and `test_real_scenarios` (4) |
| `instances/scale_up/` | multi-zone tiers: `small_train`, `medium_train`, `many_zone_train`, `large_train`, `medium_validation`, `large_validation`, `xlarge_validation`, `medium_test`, `large_test`, `xlarge_test`; `*.reference_solutions.jsonl.gz` = solver solutions of the three labelled training sets used for pre-training |
| `instances/capability_gap/` | `train`, `validation`, `test` (instances whose catalogue lacks a needed capability) and `ground_truth_stats.json` |
| `instances/simulator_study/` | `train`, `heldout` (one instance per intent class) and `simulated_kpis_*.csv` (one simulation per class and radio variant) |
| `catalogues/` | port types and their compatibility, port types a mobile device may not use, and the asset templates (ports with type, capacity and shared flag; cost; role) for each instance family; for the simulator study both the calibrated capacities and the catalogue values |
| `best_known/` | per test instance the best known cost, the methods that found it and, where stored, the topology; `summary.csv` lists all |
| `counts.json` | number of instances per file |

All instance files are gzip-compressed JSON Lines, one instance per line.

## Instance fields

| Field | Meaning |
|---|---|
| `id` | instance identifier |
| `end_devices` | list of `{template, mobile, name}`; a device occupies slot k = its position in the list; `template` refers to the catalogue |
| `intents` | list of `{src, dst, required_mbps, desired_mbps, weight}`; `src`, `dst` are end-device slots |
| `pre_infra`, `pre_links` | pre-existing infrastructure (templates, in the slots after the end devices) and links `{a, pa, b, pb}` = slot, port name, slot, port name (non-empty at base scale only) |
| `labels` | generator metadata. Base scale: theme, size, access mix, layout, procedure family, cost and status of the reference solution. Scale-up: `zones` (zone per end device; 0 = site level), `n_zones`, `tier`, themes, demand. Capability gap: the offered `catalogue`, the kind of gap, and the ground truth (`gap_truth` = minimal set of missing capabilities, with its status, size and cost). Simulator study: `sim_class` (`rates` per source in Mbit/s, `mobile`) |
| `reference` | stored reference solution where one exists: `infra` (templates; `template@zone` in the multi-zone tiers), `links`, `cost`, `source` |
| `api_access`, `track_location`, `split` | exposure metadata and split membership of the base-scale generator |

Reference solutions of the labelled scale-up training sets (`*.reference_solutions.jsonl.gz`): `id`, `sol` (assets and links),
`status` of the solver, and its times (`t_first`, `solve_s`, `build_s`, in seconds).

## Best known solutions (`best_known/*.jsonl.gz`)

| Field | Meaning |
|---|---|
| `test_set` or `tier`, `instance` | which test instance |
| `best_known_cost` | lowest asset cost of any verified solution found by any evaluated method |
| `found_by` | names of the methods whose solution has this cost |
| `solution` | `infrastructure`: list of `{slot, template, zone}`; `links`: list of `[slot, port, slot, port]`; `null` where the topology of the best known solution was not stored (then `solution_note` says so) |

A topology is stored for 150 / 150 / 148 / 4 instances of the four base-scale test sets and for 116 / 118 / 54 of the
120 / 120 / 60 medium / large / x-large test instances; for the others cost and provenance are given. "Best known" is not
"optimal": the exact solver proves a solution only within its candidate set.
