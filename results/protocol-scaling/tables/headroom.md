### All instances processed

| all | n | with warm-started run | closed (best bound = best incumbent) | of which by warm-started CP-SAT | DP / best incumbent: median / 95th pct / max | DP / best proven lower bound: median / 95th pct / max | best incumbent / best lower bound: median / max | instances with DP > 1.03 x best incumbent |
|---|---|---|---|---|---|---|---|---|
| all | 138 | 56 | 66 | 20 | 1.006 / 1.094 / 1.347 | 1.025 / 1.218 / 1.775 | 1.005 / 1.640 | 32 |

### By subset (1 = rule table with chain and capacity rules also fails)

| rule_table_fails | n | with warm-started run | closed (best bound = best incumbent) | of which by warm-started CP-SAT | DP / best incumbent: median / 95th pct / max | DP / best proven lower bound: median / 95th pct / max | best incumbent / best lower bound: median / max | instances with DP > 1.03 x best incumbent |
|---|---|---|---|---|---|---|---|---|
| 0 | 72 | 0 | 34 | 0 | 1.000 / 1.086 / 1.347 | 1.023 / 1.218 / 1.775 | 1.012 / 1.640 | 15 |
| 1 | 66 | 56 | 32 | 20 | 1.012 / 1.094 / 1.146 | 1.026 / 1.178 / 1.331 | 1.003 / 1.301 | 17 |

### By regime cell

| x | y | enc | budget | F | z | n | with warm-started run | closed (best bound = best incumbent) | of which by warm-started CP-SAT | DP / best incumbent: median / 95th pct / max | DP / best proven lower bound: median / 95th pct / max | best incumbent / best lower bound: median / max | instances with DP > 1.03 x best incumbent |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 8 | 4 | 0 | 0 | 16 | 8 | 1 | 0 | 0 | 0 | 1.083 / 1.083 / 1.083 | 1.099 / 1.099 / 1.099 | 1.015 / 1.015 | 1 |
| 8 | 4 | 0 | 0 | 16 | 12 | 3 | 2 | 0 | 0 | 1.025 / 1.088 / 1.095 | 1.065 / 1.153 / 1.163 | 1.039 / 1.062 | 1 |
| 8 | 4 | 0 | 1 | 16 | 8 | 3 | 3 | 1 | 1 | 1.072 / 1.085 / 1.087 | 1.087 / 1.102 / 1.104 | 1.020 / 1.029 | 3 |
| 8 | 4 | 0 | 1 | 16 | 12 | 4 | 2 | 1 | 1 | 1.023 / 1.081 / 1.091 | 1.050 / 1.149 / 1.163 | 1.034 / 1.066 | 1 |
| 8 | 4 | 0 | 2 | 16 | 8 | 1 | 1 | 1 | 1 | 1.007 / 1.007 / 1.007 | 1.007 / 1.007 / 1.007 | 1.000 / 1.000 | 0 |
| 8 | 4 | 0 | 2 | 16 | 12 | 1 | 1 | 0 | 0 | 1.007 / 1.007 / 1.007 | 1.016 / 1.016 / 1.016 | 1.010 / 1.010 | 0 |
| 8 | 4 | 1 | 0 | 1 | 12 | 1 | 0 | 1 | 0 | 1.000 / 1.000 / 1.000 | 1.000 / 1.000 / 1.000 | 1.000 / 1.000 | 0 |
| 8 | 4 | 1 | 0 | 4 | 8 | 14 | 2 | 2 | 0 | 1.030 / 1.248 / 1.347 | 1.125 / 1.308 / 1.453 | 1.044 / 1.229 | 7 |
| 8 | 4 | 1 | 0 | 4 | 12 | 21 | 4 | 0 | 0 | 1.018 / 1.048 / 1.082 | 1.080 / 1.331 / 1.775 | 1.065 / 1.640 | 6 |
| 8 | 4 | 1 | 0 | 16 | 4 | 11 | 8 | 0 | 0 | 1.073 / 1.137 / 1.146 | 1.117 / 1.176 / 1.179 | 1.040 / 1.096 | 7 |
| 8 | 4 | 1 | 2 | 1 | 8 | 1 | 0 | 1 | 0 | 1.000 / 1.000 / 1.000 | 1.000 / 1.000 / 1.000 | 1.000 / 1.000 | 0 |
| 8 | 4 | 1 | 2 | 1 | 12 | 2 | 0 | 2 | 0 | 1.000 / 1.000 / 1.000 | 1.000 / 1.000 / 1.000 | 1.000 / 1.000 | 0 |
| 8 | 4 | 1 | 2 | 4 | 8 | 8 | 8 | 5 | 3 | 1.002 / 1.048 / 1.051 | 1.026 / 1.071 / 1.081 | 1.000 / 1.081 | 2 |
| 8 | 4 | 2 | 0 | 1 | 4 | 3 | 0 | 3 | 0 | 1.000 / 1.000 / 1.000 | 1.000 / 1.000 / 1.000 | 1.000 / 1.000 | 0 |
| 8 | 4 | 2 | 0 | 1 | 8 | 15 | 0 | 15 | 0 | 1.000 / 1.000 / 1.000 | 1.000 / 1.000 / 1.000 | 1.000 / 1.000 | 0 |
| 8 | 4 | 2 | 0 | 1 | 12 | 16 | 0 | 16 | 0 | 1.000 / 1.000 / 1.000 | 1.000 / 1.000 / 1.000 | 1.000 / 1.000 | 0 |
| 16 | 5 | 0 | 0 | 4 | 12 | 1 | 1 | 0 | 0 | 1.012 / 1.012 / 1.012 | 1.076 / 1.076 / 1.076 | 1.063 / 1.063 | 0 |
| 16 | 5 | 0 | 0 | 16 | 4 | 2 | 1 | 1 | 1 | 1.035 / 1.063 / 1.067 | 1.088 / 1.106 / 1.109 | 1.052 / 1.104 | 1 |
| 16 | 5 | 0 | 0 | 16 | 8 | 3 | 3 | 0 | 0 | 1.021 / 1.035 / 1.036 | 1.073 / 1.076 / 1.077 | 1.052 / 1.061 | 1 |
| 16 | 5 | 0 | 0 | 16 | 12 | 14 | 11 | 5 | 5 | 1.009 / 1.041 / 1.048 | 1.020 / 1.067 / 1.071 | 1.013 / 1.058 | 2 |
| 16 | 5 | 0 | 2 | 16 | 8 | 3 | 3 | 3 | 3 | 1.010 / 1.012 / 1.012 | 1.010 / 1.012 / 1.012 | 1.000 / 1.000 | 0 |
| 16 | 5 | 0 | 2 | 16 | 12 | 5 | 5 | 4 | 4 | 1.006 / 1.009 / 1.009 | 1.006 / 1.009 / 1.009 | 1.000 / 1.001 | 0 |
| 16 | 5 | 1 | 0 | 1 | 12 | 3 | 0 | 3 | 0 | 1.000 / 1.000 / 1.000 | 1.000 / 1.000 / 1.000 | 1.000 / 1.000 | 0 |
| 16 | 5 | 1 | 0 | 4 | 4 | 2 | 1 | 2 | 1 | 1.000 / 1.000 / 1.000 | 1.000 / 1.000 / 1.000 | 1.000 / 1.000 | 0 |

### By encapsulation depth

| enc | n | with warm-started run | closed (best bound = best incumbent) | of which by warm-started CP-SAT | DP / best incumbent: median / 95th pct / max | DP / best proven lower bound: median / 95th pct / max | best incumbent / best lower bound: median / max | instances with DP > 1.03 x best incumbent |
|---|---|---|---|---|---|---|---|---|
| 0 | 41 | 33 | 16 | 16 | 1.012 / 1.087 / 1.095 | 1.031 / 1.109 / 1.163 | 1.010 / 1.104 | 10 |
| 1 | 63 | 23 | 16 | 4 | 1.018 / 1.125 / 1.347 | 1.076 / 1.244 / 1.775 | 1.040 / 1.640 | 22 |
| 2 | 34 | 0 | 34 | 0 | 1.000 / 1.000 / 1.000 | 1.000 / 1.000 / 1.000 | 1.000 / 1.000 | 0 |

### By budget level

| budget | n | with warm-started run | closed (best bound = best incumbent) | of which by warm-started CP-SAT | DP / best incumbent: median / 95th pct / max | DP / best proven lower bound: median / 95th pct / max | best incumbent / best lower bound: median / max | instances with DP > 1.03 x best incumbent |
|---|---|---|---|---|---|---|---|---|
| 0 | 110 | 33 | 48 | 7 | 1.004 / 1.094 / 1.347 | 1.038 / 1.222 / 1.775 | 1.016 / 1.640 | 26 |
| 1 | 7 | 5 | 2 | 2 | 1.057 / 1.090 / 1.091 | 1.078 / 1.145 / 1.163 | 1.020 / 1.066 | 4 |
| 2 | 21 | 18 | 16 | 11 | 1.004 / 1.042 / 1.051 | 1.007 / 1.051 / 1.081 | 1.000 / 1.081 | 2 |

### By number of flows

| F | n | with warm-started run | closed (best bound = best incumbent) | of which by warm-started CP-SAT | DP / best incumbent: median / 95th pct / max | DP / best proven lower bound: median / 95th pct / max | best incumbent / best lower bound: median / max | instances with DP > 1.03 x best incumbent |
|---|---|---|---|---|---|---|---|---|
| 1 | 41 | 0 | 41 | 0 | 1.000 / 1.000 / 1.000 | 1.000 / 1.000 / 1.000 | 1.000 / 1.000 | 0 |
| 4 | 46 | 16 | 9 | 4 | 1.015 / 1.096 / 1.347 | 1.076 / 1.310 / 1.775 | 1.046 / 1.640 | 15 |
| 16 | 51 | 40 | 16 | 16 | 1.017 / 1.094 / 1.146 | 1.050 / 1.163 / 1.179 | 1.020 / 1.104 | 17 |

### Sources of the best incumbent and of the best lower bound

best incumbent from: {'dp_seq': 63, 'exact60': 34, 'path': 33, 'warm': 6, 'dp_indep': 2} (ties go to the first of: flow-by-flow DP, independent DP, 60 s exact run, path IP, warm-started CP-SAT)

best lower bound from: {'path': 65, 'lb1': 41, 'warm': 23, 'exact60': 5, 'lb2': 4} (ties go to the first of: LB1, LB2, path LP, 60 s exact run, warm-started CP-SAT)

| bound | n | bound / best incumbent: median | min |
|---|---|---|---|
| LB1 (largest stand-alone flow cost) | 138 | 0.494 | 0.124 |
| LB2 (sum over junctions of the largest local chain cost) | 138 | 0.856 | 0.305 |
| path-based LP (column generation) | 98 | 0.961 | 0.769 |
| CP-SAT arc model, 60 s, no hint | 103 | 0.814 | 0.058 |
| CP-SAT arc model, 300 s, warm start | 54 | 0.950 | 0.276 |

warm-started CP-SAT runs: 56; status {'FEASIBLE': 34, 'OPTIMAL': 20, 'CRASHED': 1, 'TOO_LARGE': 1}; incumbent better than the hint (flow-by-flow DP): 45; path IP incumbent better than flow-by-flow DP: 69 of 98; column generation converged: 65 of 98
