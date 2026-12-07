### (a) Isolation and latency classes: cost of the cheapest topology relative to the same instance without isolation (S0L)

| family | scenario | n | solved | of these verified under shortest-path routing / only with per-intent routing | no topology exists | proven optimal | cost / cost(S0L): mean [95 % CI] | median | max | instances with higher cost | with more 5G cells | with more Wi-Fi access points | with other assets than S0L |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| interleaved | S0 | 60 | 60 | 60 / 0 | 0 | 60 | 0.988 [0.977, 0.997] | 1.000 | 1.000 | 0 | 1 | 2 | 5 |
| interleaved | S0L | 60 | 60 | 60 / 0 | 0 | 60 | 1.000 [1.000, 1.000] | 1.000 | 1.000 | 0 | 0 | 0 | 0 |
| interleaved | S1c | 60 | 60 | 60 / 0 | 0 | 60 | 1.017 [1.005, 1.031] | 1.000 | 1.247 | 9 | 4 | 1 | 9 |
| interleaved | S1 | 60 | 60 | 60 / 0 | 0 | 60 | 1.097 [1.073, 1.125] | 1.062 | 1.422 | 43 | 6 | 41 | 47 |
| interleaved | S2 | 60 | 57 | 54 / 3 | 3 | 57 | 1.239 [1.194, 1.285] | 1.222 | 1.630 | 49 | 29 | 34 | 49 |
| interleaved | S3 | 60 | 57 | 54 / 3 | 3 | 57 | 1.322 [1.266, 1.382] | 1.322 | 2.000 | 53 | 34 | 38 | 53 |
| zoned | S0 | 60 | 60 | 60 / 0 | 0 | 60 | 0.991 [0.980, 0.999] | 1.000 | 1.000 | 0 | 1 | 2 | 4 |
| zoned | S0L | 60 | 60 | 60 / 0 | 0 | 60 | 1.000 [1.000, 1.000] | 1.000 | 1.000 | 0 | 0 | 0 | 0 |
| zoned | S1c | 60 | 60 | 60 / 0 | 0 | 60 | 1.004 [1.000, 1.011] | 1.000 | 1.176 | 3 | 2 | 1 | 3 |
| zoned | S1 | 60 | 60 | 60 / 0 | 0 | 60 | 1.028 [1.013, 1.046] | 1.000 | 1.344 | 13 | 5 | 7 | 13 |
| zoned | S2 | 60 | 59 | 56 / 3 | 1 | 59 | 1.073 [1.048, 1.101] | 1.000 | 1.407 | 29 | 16 | 11 | 29 |
| zoned | S3 | 60 | 59 | 56 / 3 | 1 | 59 | 1.081 [1.052, 1.113] | 1.014 | 1.618 | 30 | 17 | 12 | 30 |

Latency classes alone (S0L against S0, n = 120 instances): cost ratio mean 1.013, max 1.253; higher cost in 9 instances; S0L without a topology: 0.
Solve time of the extended program [s], median / maximum per scenario: S0 2.9 / 10.8; S0L 2.6 / 10.5; S1 2.8 / 12.0; S1c 2.7 / 10.4; S2 2.7 / 16.2; S3 2.9 / 14.1.

### (b) Single-tenant methods as they are, judged under the multi-tenant criterion

Share of instances on which the method's topology is a valid answer (every intent fulfilled, no latency-class, isolation or reserved-share violation); in brackets: of the instances for which a valid topology exists in that scenario.

| method | family | runs (instances x seeds) | fulfils all intents (single-tenant criterion) | S0L | S1c | S1 | S2 | S3 | cost / optimum of the scenario where valid (S0L; S3) |
|---|---|---|---|---|---|---|---|---|---|
| Exact solver (single-tenant program as is) | interleaved | 60 | 1.00 | 0.92 (55/60) [0.92 of 60] | 0.77 (46/60) [0.77 of 60] | 0.18 (11/60) [0.18 of 60] | 0.10 (6/60) [0.11 of 57] | 0.05 (3/60) [0.05 of 57] | 1.00 (n=55); 1.00 (n=3) |
| Exact solver (single-tenant program as is) | zoned | 60 | 1.00 | 0.93 (56/60) [0.93 of 60] | 0.88 (53/60) [0.88 of 60] | 0.70 (42/60) [0.70 of 60] | 0.48 (29/60) [0.49 of 59] | 0.47 (28/60) [0.47 of 59] | 1.00 (n=56); 1.00 (n=28) |
| Rule table | interleaved | 60 | 0.63 | 0.60 (36/60) [0.60 of 60] | 0.53 (32/60) [0.53 of 60] | 0.13 (8/60) [0.13 of 60] | 0.12 (7/60) [0.12 of 57] | 0.07 (4/60) [0.07 of 57] | 1.06 (n=36); 0.94 (n=4) |
| Rule table | zoned | 60 | 0.63 | 0.60 (36/60) [0.60 of 60] | 0.60 (36/60) [0.60 of 60] | 0.47 (28/60) [0.47 of 60] | 0.45 (27/60) [0.46 of 59] | 0.43 (26/60) [0.44 of 59] | 1.06 (n=36); 1.01 (n=26) |
| Rule table + capacity rule | interleaved | 60 | 1.00 | 0.88 (53/60) [0.88 of 60] | 0.77 (46/60) [0.77 of 60] | 0.22 (13/60) [0.22 of 60] | 0.13 (8/60) [0.14 of 57] | 0.08 (5/60) [0.09 of 57] | 1.10 (n=53); 0.95 (n=5) |
| Rule table + capacity rule | zoned | 60 | 1.00 | 0.88 (53/60) [0.88 of 60] | 0.88 (53/60) [0.88 of 60] | 0.70 (42/60) [0.70 of 60] | 0.67 (40/60) [0.68 of 59] | 0.65 (39/60) [0.66 of 59] | 1.10 (n=53); 1.05 (n=39) |
| RL agent (as trained, one rollout) | interleaved | 180 | 0.87 | 0.81 (145/180) [0.81 of 180] | 0.77 (139/180) [0.77 of 180] | 0.24 (43/180) [0.24 of 180] | 0.13 (23/180) [0.13 of 171] | 0.06 (11/180) [0.06 of 171] | 1.23 (n=145); 1.17 (n=11) |
| RL agent (as trained, one rollout) | zoned | 180 | 0.87 | 0.82 (147/180) [0.82 of 180] | 0.82 (147/180) [0.82 of 180] | 0.66 (119/180) [0.66 of 180] | 0.58 (104/180) [0.59 of 177] | 0.56 (101/180) [0.57 of 177] | 1.22 (n=147); 1.18 (n=101) |

Violations per topology that fulfils all intents (mean over runs; interleaved / zoned):

| method | scenario | shared radio ports used by more than one tenant | isolation violations (ports) | reserved-share violations (cells) | intents with a forbidden hop (latency class) |
|---|---|---|---|---|---|
| Exact solver (single-tenant program as is) | S0L | 2.00 / 0.55 | 0.00 / 0.00 | 0.00 / 0.00 | 0.10 / 0.08 |
| Exact solver (single-tenant program as is) | S1 | 2.00 / 0.55 | 1.15 / 0.25 | 0.20 / 0.05 | 0.10 / 0.08 |
| Exact solver (single-tenant program as is) | S3 | 2.00 / 0.55 | 2.00 / 0.55 | 0.00 / 0.00 | 0.10 / 0.08 |
| Rule table + capacity rule | S0L | 2.10 / 0.28 | 0.00 / 0.00 | 0.00 / 0.00 | 0.15 / 0.15 |
| Rule table + capacity rule | S1 | 2.10 / 0.28 | 1.12 / 0.23 | 0.15 / 0.00 | 0.15 / 0.15 |
| Rule table + capacity rule | S3 | 2.10 / 0.28 | 2.10 / 0.28 | 0.00 / 0.00 | 0.15 / 0.15 |
| RL agent (as trained, one rollout) | S0L | 2.03 / 0.32 | 0.00 / 0.00 | 0.00 / 0.00 | 0.11 / 0.10 |
| RL agent (as trained, one rollout) | S1 | 2.03 / 0.32 | 1.16 / 0.20 | 0.04 / 0.00 | 0.11 / 0.10 |
| RL agent (as trained, one rollout) | S3 | 2.03 / 0.32 | 2.03 / 0.32 | 0.00 / 0.00 | 0.11 / 0.10 |

### (c) Capacity short: asset budget = beta x cost of the cheapest complete topology; tenant-blind objective against max-min between tenants

| family | beta | n (both solved) | all stages proven optimal (blind / max-min) | smallest tenant share: blind | max-min | difference [95 % CI] | served share of all rate: blind | max-min | price of fairness (blind − max-min) | instances where the blind optimum starves a tenant (share 0) | of these, max-min serves every tenant | instances where max-min raises the smallest share | cost / budget: blind | max-min |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| interleaved | 0.5 | 33 | 33 / 33 | 0.591 | 0.606 | +0.015 [+0.004, +0.027] | 0.739 | 0.734 | 0.005 | 2 | 0 | 7 | 0.803 | 0.791 |
| interleaved | 0.7 | 33 | 33 / 33 | 0.720 | 0.759 | +0.039 [+0.010, +0.075] | 0.864 | 0.858 | 0.006 | 2 | 2 | 7 | 0.826 | 0.844 |
| interleaved | 0.9 | 33 | 33 / 33 | 0.892 | 0.899 | +0.007 [+0.000, +0.016] | 0.952 | 0.949 | 0.003 | 0 | 0 | 4 | 0.837 | 0.845 |
| zoned | 0.5 | 33 | 33 / 33 | 0.486 | 0.518 | +0.032 [+0.009, +0.064] | 0.732 | 0.687 | 0.045 | 8 | 4 | 8 | 0.787 | 0.831 |
| zoned | 0.7 | 32 | 32 / 32 | 0.659 | 0.726 | +0.067 [+0.015, +0.135] | 0.863 | 0.840 | 0.023 | 4 | 3 | 8 | 0.819 | 0.836 |
| zoned | 0.9 | 32 | 32 / 32 | 0.854 | 0.888 | +0.035 [+0.004, +0.083] | 0.950 | 0.943 | 0.007 | 1 | 1 | 5 | 0.829 | 0.829 |
| both | 0.5 | 66 | 66 / 66 | 0.538 | 0.562 | +0.024 [+0.010, +0.040] | 0.735 | 0.710 | 0.025 | 10 | 4 | 15 | 0.795 | 0.811 |
| both | 0.7 | 65 | 65 / 65 | 0.690 | 0.743 | +0.053 [+0.022, +0.089] | 0.863 | 0.849 | 0.014 | 6 | 5 | 15 | 0.823 | 0.840 |
| both | 0.9 | 65 | 65 / 65 | 0.873 | 0.894 | +0.021 [+0.005, +0.046] | 0.951 | 0.946 | 0.005 | 1 | 1 | 9 | 0.833 | 0.837 |

Runs without a solution: 0 of 394; solutions verified only on the program's routes: 0 of 394; solve time median 9.8 s, maximum 39.0 s.

### Budget sweep on the first base instance (cost and shares of the optimum per budget)

| labeling | budget / complete cost | tenant-blind: cost, shares of the tenants, served share | max-min: cost, shares, served share |
|---|---|---|---|
| interleaved | 0.30 | 2.9, 0.615/0.500, 0.55 | 2.9, 0.615/0.500, 0.55 |
| interleaved | 0.40 | 2.9, 0.615/0.500, 0.55 | 2.9, 0.615/0.500, 0.55 |
| interleaved | 0.50 | 2.9, 0.615/0.500, 0.55 | 2.9, 0.615/0.500, 0.55 |
| interleaved | 0.60 | 5.6, 0.769/1.000, 0.91 | 5.6, 0.769/1.000, 0.91 |
| interleaved | 0.70 | 5.6, 0.769/1.000, 0.91 | 5.6, 0.769/1.000, 0.91 |
| interleaved | 0.80 | 7.1, 0.808/1.000, 0.92 | 7.1, 0.808/1.000, 0.92 |
| interleaved | 0.90 | 8.4, 0.962/1.000, 0.98 | 8.4, 0.962/1.000, 0.98 |
| zoned | 0.30 | 2.9, 1.000/0.000, 0.55 | 2.9, 1.000/0.000, 0.55 |
| zoned | 0.40 | 2.9, 1.000/0.000, 0.55 | 2.9, 1.000/0.000, 0.55 |
| zoned | 0.50 | 2.9, 1.000/0.000, 0.55 | 4.6, 0.278/0.833, 0.53 |
| zoned | 0.60 | 5.6, 0.972/0.833, 0.91 | 5.6, 0.972/0.833, 0.91 |
| zoned | 0.70 | 5.6, 0.972/0.833, 0.91 | 5.6, 0.972/0.833, 0.91 |
| zoned | 0.80 | 7.1, 1.000/0.833, 0.92 | 7.1, 1.000/0.833, 0.92 |
| zoned | 0.90 | 8.4, 0.972/1.000, 0.98 | 8.4, 0.972/1.000, 0.98 |
