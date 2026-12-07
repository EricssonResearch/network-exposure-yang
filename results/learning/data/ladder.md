| Method | Seeds (base / scale-up) | in-distribution | unseen procedure family | unseen layouts | real scenarios | medium | large | x-large | Lines of rule code | Authoring effort |
|---|---|---|---|---|---|---|---|---|---|---|
| Rule table (zone-aware, one code base for all sets) | 1 / 1 | 0.61 · — | 0.48 · — | 0.49 · — | 1.00 · ×1.20 | 0.73 · — | 0.54 · — | 0.17 · — | 130 | — |
| + capacity rule | 1 / 1 | 0.65 · — | 0.61 · — | 0.53 · — | 1.00 · ×1.20 | 1.00 · ×1.10 | 1.00 · ×1.23 | 1.00 · ×1.27 | 146 (+16) | one rule (the mask's load shield) |
| + authored fixes | 1 / 1 | 0.99 · ×1.46 | 0.99 · ×1.62 | 0.97 · ×1.55 | 1.00 · ×1.51 | 1.00 · ×1.10 | 1.00 · ×1.23 | 1.00 · ×1.27 | 160 (+4; +10 to read the base catalogue) | 170 validation failures classified, 3 read; 3 min |
| Rule table of the base scale (Table 1) | 1 / — | 0.59 · — | 0.50 · — | 0.33 · — | 1.00 · ×1.02 | — | — | — | — | — |
| Catalogue search | 1 / 1 | 0.69 · — | 0.53 · — | 0.50 · — | 1.00 · ×1.00 | 0.54 · — | 0.08 · — | 0.00 · — | — | — |
| RL agent, one rollout | 5 / 3 | 0.99 · ×1.47 | 0.80 · — | 0.82 · — | 1.00 · ×1.61 | 0.93 · ×1.24 | 0.84 · — | 0.61 · — | — | — |
| RL agent, up to three rollouts | 5 / 3 | 1.00 · ×1.47 | 0.96 · ×1.46 | 0.96 · ×1.73 | 1.00 · ×1.61 | 1.00 · ×1.24 | 0.96 · ×1.44 | 0.91 · ×1.56 | — | — |
| Exact solver (20 s) | 1 / 1 | 1.00 · ×1.00 | 1.00 · ×1.00 | 1.00 · ×1.00 | 1.00 · ×1.00 | 1.00 · ×1.00 | 1.00 · ×1.00 | 0.98 · ×2.66 | — | — |
