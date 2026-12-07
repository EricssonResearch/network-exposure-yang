| Time: median / 95th percentile / maximum | base | medium | large | x-large |
|---|---|---|---|---|
| RL agent, decision | 33 ms / 66 ms / 375 ms | 113 ms / 547 ms / 607 ms | 305 ms / 1.6 s / 2.3 s | 2.6 s / 7.0 s / 8.3 s |
| RL agent, up to three rollouts, decision | 33 ms / 66 ms / 1.0 s | 249 ms / 1.4 s / 3.7 s | 750 ms / 6.3 s / 16.3 s | 5.3 s / 39.9 s / 57.6 s |
| RL agent + construction rules in the mask, decision | — | 190 ms / 289 ms / 486 ms | 491 ms / 1.2 s / 2.3 s | 2.1 s / 6.2 s / 11.0 s |
| Rule table, decision | 1.9 ms / 4.8 ms / 5.8 ms | 1.2 ms / 2.3 ms / 3.3 ms | 6.8 ms / 15 ms / 17 ms | 50 ms / 87 ms / 103 ms |
| Rule table + capacity rule (+ authored fixes at base scale), decision | 0.36 ms / 0.93 ms / 1.1 ms | 1.2 ms / 2.4 ms / 3.3 ms | 7.0 ms / 15 ms / 19 ms | 53 ms / 91 ms / 106 ms |
| Catalogue search, decision | 4.1 ms / 14 ms / 24 ms | 108 ms / 342 ms / 484 ms | 1.1 s / 2.6 s / 4.1 s | 16.0 s / 29.2 s / 37.3 s |
| Exact solver, first verified solution | 118 ms / 390 ms / 2.2 s | 1.1 s / 2.0 s / 2.8 s | 3.3 s / 5.9 s / 6.7 s | 8.3 s / 14.1 s / 21.4 s |
| Exact solver seeded by the Rule table + capacity rule, first verified solution | 0.38 ms / 1.1 ms / 59 ms | 1.2 ms / 2.3 ms / 3.3 ms | 6.5 ms / 14 ms / 17 ms | 52 ms / 90 ms / 106 ms |
| Exact solver seeded by the RL agent, first verified solution | 33 ms / 67 ms / 279 ms | — | — | — |
