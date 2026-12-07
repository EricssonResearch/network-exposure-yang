# Decision time of the learning component next to the control-loop time scales

Measured wall-clock per instance in the timing run: an otherwise idle workstation (Intel Core i7-9750H, 6 cores / 12 threads, 16 GB RAM), one job at a time, RL agent on the CPU with 2 threads (all seeds), Exact solver with 4 workers; a fixed random subsample of every test set (40 in-distribution base-scale, 40 medium, 40 large and 20 x-large instances), every method on the same instances. "First verified solution" = time until a solution that fulfils every intent is available (model construction and seed included), over the instances with a solution; solver budgets: 20 s (cold, base scale), 120 s (medium, large), 40 s (x-large). "Proof within the candidate set" (no cheaper solution among the candidate assets, given the verification cuts) is given for the instances proven within the budget, with their share. The maximum is the maximum over the subsample.

| Method | Tier | Median | 95th percentile | 99th percentile | Maximum | Instances |
|---|---|---|---|---|---|---|
| Rule table | base (2–12 end devices) | 2.0 ms | 4.8 ms | 6.2 ms | 6.2 ms | 40 |
| Rule table | medium (10–20) | 0.97 ms | 1.9 ms | 2.3 ms | 2.5 ms | 40 |
| Rule table | large (21–40) | 5.8 ms | 13 ms | 15 ms | 15 ms | 40 |
| Rule table | x-large (50–80) | 59 ms | 84 ms | 97 ms | 101 ms | 20 |
| Catalogue search | base (2–12 end devices) | 4.1 ms | 13 ms | 22 ms | 25 ms | 40 |
| Catalogue search | medium (10–20) | 88 ms | 294 ms | 352 ms | 369 ms | 40 |
| Catalogue search | large (21–40) | 849 ms | 2.3 s | 2.7 s | 2.8 s | 40 |
| Catalogue search | x-large (50–80) | 15.5 s | 31.0 s | 34.1 s | 34.9 s | 20 |
| RL agent | base (2–12 end devices) | 35 ms | 57 ms | 75 ms | 82 ms | 200 |
| RL agent | medium (10–20) | 108 ms | 538 ms | 588 ms | 599 ms | 120 |
| RL agent | large (21–40) | 276 ms | 1.6 s | 1.8 s | 1.8 s | 120 |
| RL agent | x-large (50–80) | 5.4 s | 7.4 s | 8.3 s | 8.6 s | 60 |
| RL agent, up to three rollouts | base (2–12 end devices) | 35 ms | 57 ms | 75 ms | 82 ms | 200 |
| RL agent, up to three rollouts | medium (10–20) | 107 ms | 630 ms | 1.4 s | 1.7 s | 120 |
| RL agent, up to three rollouts | large (21–40) | 274 ms | 2.5 s | 5.6 s | 5.9 s | 120 |
| RL agent, up to three rollouts | x-large (50–80) | 6.1 s | 21.8 s | 25.4 s | 28.1 s | 60 |
| RL agent + construction rules in the mask | medium (10–20) | 102 ms | 147 ms | 235 ms | 252 ms | 120 |
| RL agent + construction rules in the mask | large (21–40) | 256 ms | 716 ms | 745 ms | 753 ms | 120 |
| RL agent + construction rules in the mask | x-large (50–80) | 1.1 s | 3.6 s | 4.0 s | 4.0 s | 60 |
| Rule table + capacity rule (+ authored fixes at base scale) | base (2–12 end devices) | 0.36 ms | 0.70 ms | 1.0 ms | 1.1 ms | 40 |
| Rule table + capacity rule (+ authored fixes at base scale) | medium (10–20) | 0.99 ms | 2.1 ms | 2.4 ms | 2.4 ms | 40 |
| Rule table + capacity rule (+ authored fixes at base scale) | large (21–40) | 6.0 ms | 14 ms | 15 ms | 15 ms | 40 |
| Rule table + capacity rule (+ authored fixes at base scale) | x-large (50–80) | 61 ms | 86 ms | 104 ms | 109 ms | 20 |
| Exact solver seeded by the Rule table + capacity rule: first verified solution | base (2–12 end devices) | 0.37 ms | 0.71 ms | 1.1 ms | 1.1 ms | 40 (100 % solved) |
| Exact solver seeded by the Rule table + capacity rule: first verified solution | medium (10–20) | 1.1 ms | 2.2 ms | 2.6 ms | 2.7 ms | 40 (100 % solved) |
| Exact solver seeded by the Rule table + capacity rule: first verified solution | large (21–40) | 6.3 ms | 14 ms | 15 ms | 15 ms | 40 (100 % solved) |
| Exact solver seeded by the Rule table + capacity rule: first verified solution | x-large (50–80) | 66 ms | 91 ms | 117 ms | 123 ms | 20 (100 % solved) |
| Exact solver seeded by the RL agent: first verified solution | base (2–12 end devices) | 34 ms | 58 ms | 78 ms | 80 ms | 40 (100 % solved) |
| Exact solver seeded by the RL agent: first verified solution | medium (10–20) | 101 ms | 376 ms | 550 ms | 613 ms | 40 (100 % solved) |
| Exact solver seeded by the RL agent: first verified solution | large (21–40) | 280 ms | 2.3 s | 6.0 s | 6.3 s | 40 (100 % solved) |
| Exact solver seeded by the RL agent: first verified solution | x-large (50–80) | 5.5 s | 17.9 s | 26.6 s | 28.8 s | 20 (100 % solved) |
| Exact solver: first verified solution | base (2–12 end devices) | 116 ms | 364 ms | 792 ms | 1.0 s | 40 (100 % solved) |
| Exact solver: first verified solution | medium (10–20) | 919 ms | 2.0 s | 2.5 s | 2.6 s | 40 (100 % solved) |
| Exact solver: first verified solution | large (21–40) | 3.2 s | 5.3 s | 6.6 s | 6.6 s | 40 (100 % solved) |
| Exact solver: first verified solution | x-large (50–80) | 8.4 s | 18.5 s | 20.1 s | 20.6 s | 20 (100 % solved) |
| Exact solver seeded by the Rule table + capacity rule: proof within the candidate set | base (2–12 end devices) | 124 ms | 3.5 s | 7.6 s | 8.0 s | 40 (100 % proven) |
| Exact solver seeded by the Rule table + capacity rule: proof within the candidate set | medium (10–20) | 1.1 s | 2.6 s | 2.7 s | 2.7 s | 40 (100 % proven) |
| Exact solver seeded by the Rule table + capacity rule: proof within the candidate set | large (21–40) | 5.3 s | 15.3 s | 24.6 s | 25.8 s | 40 (100 % proven) |
| Exact solver seeded by the Rule table + capacity rule: proof within the candidate set | x-large (50–80) | — | — | — | — | 0 (0 % proven) |
| Exact solver: proof within the candidate set | base (2–12 end devices) | 139 ms | 4.0 s | 8.5 s | 9.1 s | 40 (100 % proven) |
| Exact solver: proof within the candidate set | medium (10–20) | 1.2 s | 2.8 s | 3.2 s | 3.4 s | 40 (100 % proven) |
| Exact solver: proof within the candidate set | large (21–40) | 6.0 s | 14.6 s | 27.5 s | 31.8 s | 40 (100 % proven) |
| Exact solver: proof within the candidate set | x-large (50–80) | — | — | — | — | 0 (0 % proven) |

## Reading against the control-loop time scales

A method is listed for a time scale on the tiers where the 95th percentile of its time stays below the scale (10 s for "seconds", 1 s for "sub-second"); success rates are in `RESULTS.md`.

| Control loop | Time scale | What fits (measured) |
|---|---|---|
| Network planning and re-planning | hours to months | every method; the Exact solver with its proof within the candidate set belongs here (tables above) |
| Session admission, QoS adaptation | seconds | RL agent: base (35 ms median, 57 ms 95th percentile, 82 ms maximum), medium (108 ms median, 538 ms 95th percentile, 599 ms maximum), large (276 ms median, 1.6 s 95th percentile, 1.8 s maximum), x-large (5.4 s median, 7.4 s 95th percentile, 8.6 s maximum); Exact solver seeded by the Rule table + capacity rule, first verified solution: base (0.37 ms median, 0.71 ms 95th percentile, 1.1 ms maximum), medium (1.1 ms median, 2.2 ms 95th percentile, 2.7 ms maximum), large (6.3 ms median, 14 ms 95th percentile, 15 ms maximum), x-large (66 ms median, 91 ms 95th percentile, 123 ms maximum); Exact solver, first verified solution: base (116 ms median, 364 ms 95th percentile, 1.0 s maximum), medium (919 ms median, 2.0 s 95th percentile, 2.6 s maximum), large (3.2 s median, 5.3 s 95th percentile, 6.6 s maximum) |
| Mobility events | sub-second | Rule table: every tier (maximum 101 ms); RL agent: base (35 ms median, 57 ms 95th percentile, 82 ms maximum), medium (108 ms median, 538 ms 95th percentile, 599 ms maximum); Catalogue search: base (4.1 ms median, 13 ms 95th percentile, 25 ms maximum), medium (88 ms median, 294 ms 95th percentile, 369 ms maximum); Exact solver seeded by the Rule table + capacity rule, first verified solution: base (0.37 ms median, 0.71 ms 95th percentile, 1.1 ms maximum), medium (1.1 ms median, 2.2 ms 95th percentile, 2.7 ms maximum), large (6.3 ms median, 14 ms 95th percentile, 15 ms maximum), x-large (66 ms median, 91 ms 95th percentile, 123 ms maximum); Exact solver, first verified solution: base (116 ms median, 364 ms 95th percentile, 1.0 s maximum) |

An RL agent's rollout ends at the step limit of its tier (100 / 160 / 320 / 640 steps), so its decision time has a ceiling that grows with the tier; the measured maxima are in the tables above. The Exact solver's time to a first solution has no such ceiling and is reported as measured.
