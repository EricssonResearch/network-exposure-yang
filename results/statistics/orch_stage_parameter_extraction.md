### parameter extraction (artifacts/orchestration/stages_stats_input.csv)

| variant | n_seeds | n_obs | mean | 95% CI | median | IQR | p (Holm) vs loopback-http/single | Cliff's δ |
|---|---|---|---|---|---|---|---|---|
| in-process/multi | 30 | 30 | 0.04167 | [0.04, 0.04367] | 0.04 | 0 | 5.59e-11 | 0.85 |
| in-process/single | 30 | 30 | 0.03467 | [0.03133, 0.03933] | 0.03 | 0.0075 | 0.189 | 0.11 |
| loopback-http/multi | 30 | 30 | 0.04267 | [0.04067, 0.045] | 0.04 | 0 | 4.99e-11 | 0.87 |
| loopback-http/single | 30 | 30 | 0.03167 | [0.03033, 0.033] | 0.03 | 0 |  |  |
