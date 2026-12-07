### wall-clock orchestrate() (artifacts/orchestration/stages_stats_input.csv)

| variant | n_seeds | n_obs | mean | 95% CI | median | IQR | p (Holm) vs loopback-http/single | Cliff's δ |
|---|---|---|---|---|---|---|---|---|
| in-process/multi | 30 | 30 | 43 | [40.69, 46.23] | 41.34 | 3.676 | 3.59e-14 | -0.93 |
| in-process/single | 30 | 30 | 39.69 | [37.73, 41.95] | 38.21 | 4.835 | 1.16e-20 | -0.97 |
| loopback-http/multi | 30 | 30 | 68.2 | [66.06, 70.79] | 66.17 | 5.434 | 9.25e-05 | 0.65 |
| loopback-http/single | 30 | 30 | 61.61 | [59.87, 63.56] | 60.12 | 5.789 |  |  |
