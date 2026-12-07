| Method | base (2-12 end devices): success · total cost / best known · decision time | medium (10-20 end devices): success · total cost / best known · decision time | large (21-40 end devices): success · total cost / best known · decision time | x-large (50-80 end devices): success · total cost / best known · decision time |
|---|---|---|---|---|
| Rule table | 0.59 · 1.29 · 1.9 ms | 0.73 · 1.06 · 1.2 ms | 0.54 · 1.23 · 6.8 ms | 0.17 · 1.34 · 50 ms |
| Rule table + capacity rule | 0.65 · 1.66 · 0.35 ms | 1.00 · 1.09 · 1.3 ms | 1.00 · 1.22 · 7.0 ms | 1.00 · 1.27 · 51 ms |
| Rule table + capacity rule + authored fixes | 0.99 · 1.45 · 0.36 ms | 1.00 · 1.09 · 1.2 ms | 1.00 · 1.22 · 7.0 ms | 1.00 · 1.27 · 53 ms |
| Catalogue search | 0.69 · 1.51 · 4.1 ms | 0.54 · 1.17 · 108 ms | 0.08 · 1.19 · 1.1 s | 0.00 · — · 16.0 s |
| Exact solver (20 s) | 1.00 · 1.00 · 142 ms | 1.00 · 1.00 · 1.4 s | 1.00 · 1.01 · 7.4 s | 0.98 · 2.78 · 20.7 s |
| Exact solver (120 s) | 1.00 · 1.00 · 145 ms | 1.00 · 1.00 · 1.4 s | 1.00 · 1.00 · 7.4 s | 1.00 · 1.01 · 120.7 s |
| Exact solver seeded by the Rule table + capacity rule (20 s) | 1.00 · 1.00 · 126 ms | 1.00 · 1.00 · 1.2 s | 1.00 · 1.00 · 6.5 s | 1.00 · 1.17 · 20.0 s |
| Exact solver seeded by the Rule table + capacity rule (120 s) | 1.00 · 1.00 · 126 ms | 1.00 · 1.00 · 1.2 s | 1.00 · 1.00 · 6.5 s | 1.00 · 1.06 · 121.0 s |
| Agent-guided exact solver (20 s) | 1.00 · 1.00 · 139 ms | — | — | — |
| Agent-guided exact solver (120 s) | 1.00 · 1.00 · 139 ms | — | — | — |
| Exact solver seeded by the RL agent with construction rules (20 s) | — | 1.00 · 1.00 · 2.5 s | 1.00 · 1.02 · 12.6 s | 0.97 · 1.16 · 20.0 s |
| Exact solver seeded by the RL agent with construction rules (120 s) | — | 1.00 · 1.00 · 2.5 s | 1.00 · 1.00 · 12.6 s | 1.00 · 1.06 · 121.4 s |
| Exact solver seeded by the Rule table (20 s) | — | 1.00 · 1.00 · 3.0 s | 1.00 · 1.22 · 17.1 s | 0.47 · 3.46 · 20.0 s |
| Exact solver seeded by the Catalogue search (20 s) | — | 1.00 · 1.00 · 3.9 s | 0.91 · 1.36 · 20.0 s | 0.02 · 1.25 · 20.0 s |
| RL agent | 0.99 · 1.46 · 33 ms | 0.93 · 1.25 · 113 ms | 0.84 · 1.42 · 305 ms | 0.61 · 1.47 · 2.6 s |
| RL agent, up to three rollouts | 1.00 · 1.46 · 33 ms | 1.00 · 1.26 · 249 ms | 0.96 · 1.45 · 750 ms | 0.91 · 1.58 · 5.3 s |
| w/o RL fine-tuning | 0.89 · 1.46 · 137 ms | 0.79 · 1.11 · 237 ms | 0.37 · 1.35 · 3.6 s | 0.08 · 1.47 · 17.4 s |
| RL agent + construction rules in the mask | — | 0.97 · 1.20 · 190 ms | 0.90 · 1.28 · 491 ms | 0.64 · 1.40 · 2.1 s |
| RL agent + construction rules in the mask, up to three rollouts | — | 0.98 · 1.20 · 264 ms | 0.97 · 1.30 · 523 ms | 0.79 · 1.41 · 2.2 s |
| w/o RL fine-tuning, + construction rules in the mask | — | 0.86 · 1.15 · 202 ms | 0.57 · 1.46 · 681 ms | 0.35 · 1.38 · 4.3 s |
| RL agent + construction rules in the mask, rules removed at evaluation | — | 0.00 · — · 1.3 s | 0.00 · — · 3.5 s | 0.00 · — · 9.6 s |
| RL agent trained at base scale only | — | 0.00 · — · 329 ms | 0.00 · — · 757 ms | 0.00 · — · 2.2 s |
| Random valid actions under the construction rules | — | 0.02 · 12.23 · 137 ms | 0.00 · — · 441 ms | 0.00 · — · 1.7 s |
| First valid action under the construction rules | — | 0.00 · — · 100 ms | 0.00 · — · 262 ms | 0.00 · — · 1.0 s |
| Cheapest valid action under the construction rules | — | 0.00 · — · 103 ms | 0.00 · — · 322 ms | 0.00 · — · 1.3 s |
| Largest need per cost under the construction rules | — | 0.01 · 1.00 · 131 ms | 0.00 · — · 379 ms | 0.00 · — · 1.5 s |
