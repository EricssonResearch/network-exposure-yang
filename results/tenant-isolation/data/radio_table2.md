| condition | tenant: delivered Mbit/s (share of the reference rate) [mean delay ms] | predicted by weighted max–min | runs |
|---|---|---|---|
| both tenants send what is reserved | A 60.0 (1.00) [4]; B 60.0 (1.00) [4] | 60.0 / 60.0 | 2 |
| B offers 160 in 4 streams | A 53.9 (0.90) [400]; B 107.7 (1.80) [526] | 53.7 / 107.4 | 2 |
| B offers 160 in 8 streams | A 32.1 (0.53) [864]; B 128.4 (2.14) [711] | 32.2 / 128.8 | 2 |
| … both tenants on 5QI 2 | A 32.1 (0.53) [864]; B 128.4 (2.14) [711] | 32.2 / 128.8 | 2 |
| … A on 5QI 3, B on 5QI 4 | A 41.6 (0.69) [652]; B 118.8 (1.98) [817] | 41.8 / 119.3 | 2 |
| … A on 5QI 2, B default bearer | A 60.0 (1.00) [3]; B 100.7 (1.68) [1015] | 60.0 / 101.0 | 2 |
| … the same, 20 s simulated | A 60.0 (1.00) [3]; B 100.7 (1.68) [1124] | 60.0 / 101.0 | 1 |
| … no priority, B limited to 60 at its sources | A 60.0 (1.00) [4]; B 60.0 (1.00) [5] | 60.0 / 60.0 | 2 |
| A on 5QI 2 offers 120, B sends what is reserved | A 120.0 (2.00) [3]; B 41.7 (0.70) [1095] | 120.0 / 41.0 | 2 |
| video: B offers 160 in 8 streams, no priority | A 4.8 (0.08) [582]; B 80.5 (1.34) [740] | 32.2 / 128.8 (byte rate) | 2 |
| video: … A on 5QI 2 | A 59.9 (1.00) [24]; B 26.9 (0.45) [956] | 60.0 / 101.0 (byte rate) | 2 |
| A 5QI 2, L 5QI 83 (4 x 2 Mbit/s), C default; all within reservation | A 60.0 (1.00) [4]; L 8.0 (1.00) [5]; C 60.0 (1.00) [4] | 60.0 / 8.0 / 60.0 | 2 |
| … C offers 200 in 8 streams | A 60.0 (1.00) [4]; L 8.0 (1.00) [4]; C 86.8 (1.45) [1241] | 60.0 / 8.0 / 93.0 | 2 |
| … C offers 200, all on the default bearer | A 29.7 (0.49) [934]; L 8.0 (1.00) [4]; C 118.8 (1.98) [905] | 30.6 / 8.0 / 122.4 | 2 |
| required 60 + 90 + 60, no priority, nothing shaped | A 29.1 (0.48) [954]; B 87.3 (0.97) [138]; C 43.6 (0.73) [843] | 29.3 / 87.8 / 43.9 | 2 |
| … A 5QI 2, B 5QI 7, C 5QI 6 | A 60.0 (1.00) [4]; B 65.5 (0.73) [1020]; C 32.7 (0.55) [1186] | 60.0 / 67.4 / 33.7 | 2 |
| … A 5QI 1, B 5QI 4, C 5QI 2 | A 40.1 (0.67) [682]; B 75.0 (0.83) [734]; C 45.0 (0.75) [804] | 40.3 / 75.5 / 45.3 | 2 |
| … sources shaped to 71.4 % of the required rate | A 42.8 (0.71) [4]; B 64.3 (0.71) [4]; C 42.8 (0.71) [4] | 42.9 / 64.3 / 42.9 | 2 |
