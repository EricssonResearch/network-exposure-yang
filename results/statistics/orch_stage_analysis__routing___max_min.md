### analysis (routing + max-min) (artifacts/orchestration/stages_stats_input.csv)

| variant | n_seeds | n_obs | mean | 95% CI | median | IQR | p (Holm) vs loopback-http/single | Cliff's δ |
|---|---|---|---|---|---|---|---|---|
| in-process/multi | 30 | 30 | 7.126 | [6.952, 7.321] | 6.94 | 0.585 | 1 | 0.16 |
| in-process/single | 30 | 30 | 7.446 | [6.834, 8.565] | 6.8 | 0.4675 | 1 | -0.05 |
| loopback-http/multi | 30 | 30 | 7.163 | [7.054, 7.279] | 7.13 | 0.435 | 1 | 0.44 |
| loopback-http/single | 30 | 30 | 7.129 | [6.863, 7.509] | 6.835 | 0.3775 |  |  |
