| Decision time: median / 95th percentile / maximum | base (n = 40) | medium (n = 40) | large (n = 40) | x-large (n = 20) |
|---|---|---|---|---|
| Rule table | 2.0 ms / 4.8 ms / 6.2 ms | 0.97 ms / 1.9 ms / 2.5 ms | 5.8 ms / 13 ms / 15 ms | 59 ms / 84 ms / 101 ms |
| Rule table + capacity rule (+ authored fixes at base scale) | 0.36 ms / 0.70 ms / 1.1 ms | 0.99 ms / 2.1 ms / 2.4 ms | 6.0 ms / 14 ms / 15 ms | 61 ms / 86 ms / 109 ms |
| Catalogue search | 4.1 ms / 13 ms / 25 ms | 88 ms / 294 ms / 369 ms | 849 ms / 2.3 s / 2.8 s | 15.5 s / 31.0 s / 34.9 s |
| RL agent, one rollout | 35 ms / 57 ms / 82 ms | 108 ms / 538 ms / 599 ms | 276 ms / 1.6 s / 1.8 s | 5.4 s / 7.4 s / 8.6 s |
| RL agent, up to three rollouts | 35 ms / 57 ms / 82 ms | 107 ms / 630 ms / 1.7 s | 274 ms / 2.5 s / 5.9 s | 6.1 s / 21.8 s / 28.1 s |
| RL agent + construction rules in the mask | — | 102 ms / 147 ms / 252 ms | 256 ms / 716 ms / 753 ms | 1.1 s / 3.6 s / 4.0 s |
| Exact solver, first verified solution | 116 ms / 364 ms / 1.0 s | 919 ms / 2.0 s / 2.6 s | 3.2 s / 5.3 s / 6.6 s | 8.4 s / 18.5 s / 20.6 s |
| Exact solver seeded by the Rule table + capacity rule, first verified solution | 0.37 ms / 0.71 ms / 1.1 ms | 1.1 ms / 2.2 ms / 2.7 ms | 6.3 ms / 14 ms / 15 ms | 66 ms / 91 ms / 123 ms |
| Exact solver seeded by the RL agent, first verified solution | 34 ms / 58 ms / 80 ms | 101 ms / 376 ms / 613 ms | 280 ms / 2.3 s / 6.3 s | 5.5 s / 17.9 s / 28.8 s |
