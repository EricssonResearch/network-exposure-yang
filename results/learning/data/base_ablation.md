| Configuration | Seeds | Success, in-distribution | Change vs RL agent | Success, real scenarios | Total cost / best known |
|---|---|---|---|---|---|
| RL agent | 5 | 0.99 [0.98, 1.00] | — | 1.00 | ×1.44 |
| w/o pre-training | 5 | 0.43 [0.30, 0.56] | -0.56 (p = 0.0036) | 0.55 | — |
| w/o RL fine-tuning | 5 | 0.89 [0.86, 0.92] | -0.09 (p = 0.0018) | 1.00 | — |
| w/o dense reward | 5 | 0.97 [0.96, 0.99] | -0.01 (p = 0.13) | 1.00 | ×1.45 |
| w/o capacity post-processing | 5 | 0.84 [0.81, 0.86] | -0.15 (p = 2.6e-08) | 1.00 | — |
| w/o action mask | 5 | 0.95 [0.93, 0.97] | -0.04 (p = 0.0088) | 1.00 | ×1.44 |
| w/o ontology | 5 | 0.12 [0.09, 0.16] | -0.87 (p = 4.2e-07) | 0.00 | — |
| flat policy | 5 | 0.85 [0.83, 0.88] | -0.13 (p = 2.6e-08) | 1.00 | — |
