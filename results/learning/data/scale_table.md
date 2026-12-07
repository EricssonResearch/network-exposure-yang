| Method | Seeds (base / other tiers) | base (2-12 end devices) | medium (10-20 end devices) | large (21-40 end devices) | x-large (50-80 end devices) |
|---|---|---|---|---|---|
| Rule table | 1 / 1 | 0.59 · — | 0.73 · — | 0.54 · — | 0.17 · — |
| Rule table + capacity rule | 1 / 1 | 0.65 · — | 1.00 · ×1.10 | 1.00 · ×1.23 | 1.00 · ×1.27 |
| Rule table + capacity rule + authored fixes | 1 / 1 | 0.99 · ×1.46 | 1.00 · ×1.10 | 1.00 · ×1.23 | 1.00 · ×1.27 |
| Catalogue search | 1 / 1 | 0.69 · — | 0.54 · — | 0.08 · — | 0.00 · — |
| Exact solver (20 s) | 1 / 1 | 1.00 · ×1.00 | 1.00 · ×1.00 | 1.00 · ×1.00 | 0.98 · ×2.66 |
| Exact solver seeded by the Rule table + capacity rule (20 s) | 1 / 1 | 1.00 · ×1.00 | 1.00 · ×1.00 | 1.00 · ×1.00 | 1.00 · ×1.17 |
| RL agent | 5 / 3 | 0.99 · ×1.47 | 0.93 · ×1.24 | 0.84 · — | 0.61 · — |
| RL agent, up to three rollouts | 5 / 3 | 1.00 · ×1.47 | 1.00 · ×1.24 | 0.96 · ×1.44 | 0.91 · ×1.56 |
| RL agent + construction rules in the mask | — / 3 | — | 0.97 · ×1.19 | 0.90 · ×1.28 | 0.64 · — |
| w/o RL fine-tuning | 5 / 3 | 0.89 · — | 0.79 · — | 0.37 · — | 0.08 · — |
| RL agent trained at base scale only | — / 3 | — | 0.00 · — | 0.00 · — | 0.00 · — |
