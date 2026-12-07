### end-to-end (sum of stages) (artifacts/orchestration/stages_stats_input.csv)

| variant | n_seeds | n_obs | mean | 95% CI | median | IQR | p (Holm) vs loopback-http/single | Cliff's δ |
|---|---|---|---|---|---|---|---|---|
| in-process/multi | 30 | 30 | 21.6 | [19.93, 23.75] | 20.05 | 3.838 | 0.151 | 0.34 |
| in-process/single | 30 | 30 | 18.12 | [16.7, 19.74] | 16.95 | 3.787 | 0.257 | -0.26 |
| loopback-http/multi | 30 | 30 | 24.88 | [23.27, 26.94] | 23.29 | 3.262 | 8.65e-05 | 0.70 |
| loopback-http/single | 30 | 30 | 19.37 | [18.08, 20.87] | 18.35 | 5.2 |  |  |
