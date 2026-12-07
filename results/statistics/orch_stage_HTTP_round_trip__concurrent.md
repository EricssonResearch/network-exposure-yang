### HTTP round-trip (concurrent) (artifacts/orchestration/stages_stats_input.csv)

| variant | n_seeds | n_obs | mean | 95% CI | median | IQR | p (Holm) vs loopback-http/single | Cliff's δ |
|---|---|---|---|---|---|---|---|---|
| in-process/multi | 30 | 30 | 11.57 | [9.901, 13.74] | 10.07 | 3.845 | 0.208 | 0.29 |
| in-process/single | 30 | 30 | 7.978 | [6.751, 9.421] | 7.325 | 3.328 | 0.208 | -0.36 |
| loopback-http/multi | 30 | 30 | 14.86 | [13.24, 16.95] | 13.38 | 3.305 | 0.00013 | 0.73 |
| loopback-http/single | 30 | 30 | 9.565 | [8.363, 10.97] | 8.87 | 4.11 |  |  |
