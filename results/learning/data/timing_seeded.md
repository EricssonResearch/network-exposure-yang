| Tier | Solver start | n | Solved within 20 s | Cost at 20 s | Solved within 120 s | Cost at 120 s | First verified solution: median / 95th percentile / maximum |
|---|---|---|---|---|---|---|---|
| base | cold | 40 | 1.00 | ×1.00 | — | — | 116 ms / 364 ms / 1.0 s |
| base | seeded by the Rule table + capacity rule + authored fixes | 40 | 1.00 | ×1.00 | 1.00 | ×1.00 | 0.37 ms / 0.71 ms / 1.1 ms |
| base | seeded by the RL agent | 40 | 1.00 | ×1.00 | 1.00 | ×1.00 | 34 ms / 58 ms / 80 ms |
| medium | cold | 40 | 1.00 | ×1.00 | 1.00 | ×1.00 | 919 ms / 2.0 s / 2.6 s |
| medium | seeded by the Rule table + capacity rule | 40 | 1.00 | ×1.00 | 1.00 | ×1.00 | 1.1 ms / 2.2 ms / 2.7 ms |
| medium | seeded by the RL agent | 40 | 1.00 | ×1.00 | 1.00 | ×1.00 | 101 ms / 376 ms / 613 ms |
| large | cold | 40 | 1.00 | ×1.00 | 1.00 | ×1.00 | 3.2 s / 5.3 s / 6.6 s |
| large | seeded by the Rule table + capacity rule | 40 | 1.00 | ×1.00 | 1.00 | ×1.00 | 6.3 ms / 14 ms / 15 ms |
| large | seeded by the RL agent | 40 | 1.00 | ×1.00 | 1.00 | ×1.00 | 280 ms / 2.3 s / 6.3 s |
| x-large | cold | 20 | 0.95 | ×2.87 | — | — | 8.4 s / 18.5 s / 20.6 s |
| x-large | seeded by the Rule table + capacity rule | 20 | 1.00 | ×1.20 | — | — | 66 ms / 91 ms / 123 ms |
| x-large | seeded by the RL agent | 20 | 0.95 | ×1.98 | — | — | 5.5 s / 17.9 s / 28.8 s |
