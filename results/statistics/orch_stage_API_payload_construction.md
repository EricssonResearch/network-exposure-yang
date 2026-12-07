### API payload construction (artifacts/orchestration/stages_stats_input.csv)

| variant | n_seeds | n_obs | mean | 95% CI | median | IQR | p (Holm) vs loopback-http/single | Cliff's δ |
|---|---|---|---|---|---|---|---|---|
| in-process/multi | 30 | 30 | 0.011 | [0.01, 0.012] | 0.01 | 0 | 0.166 | 0.10 |
| in-process/single | 30 | 30 | 0.01 | [0.01, 0.01] | 0.01 | 0 | 1 | 0.00 |
| loopback-http/multi | 30 | 30 | 0.012 | [0.01067, 0.014] | 0.01 | 0 | 0.0941 | 0.17 |
| loopback-http/single | 30 | 30 | 0.01 | [0.01, 0.01] | 0.01 | 0 |  |  |
