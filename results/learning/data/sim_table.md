| Method | Held-out classes with all flows satisfied | Cost of the recommendation | Unique simulations used |
|---|---|---|---|
| *Capacity model calibrated with the simulator* | | | |
| Rule table (cheapest compatible variant) | 0.21 [0.09, 0.35] | 2.06 | 0 |
| Fixed rule: always the most capable cell | 1.00 [1.00, 1.00] | 9.00 | 0 |
| Rule table + capacity rule | 0.94 [0.85, 1.00] | 5.93 | 16 |
| Catalogue search | 0.94 [0.85, 1.00] | 5.93 | 16 |
| Exact solver | 0.94 [0.85, 1.00] | 5.93 | 16 |
| RL agent, capacity model only | 0.99 [0.96, 1.00] | 6.28 | 16 |
| RL agent, simulator in the loop | 0.97 [0.90, 1.00] | 5.67 | 16 + 99 (95–104) |
| *Capacity model not calibrated (catalogue values)* | | | |
| Rule table + capacity rule | 0.21 [0.09, 0.35] | 2.06 | 0 |
| Catalogue search | 0.21 [0.09, 0.35] | 2.06 | 0 |
| Exact solver | 0.21 [0.09, 0.35] | 2.06 | 0 |
| RL agent, capacity model only | 0.21 [0.13, 0.28] | 2.06 | 0 |
| RL agent, simulator in the loop | 0.29 [0.21, 0.39] | 2.20 | 63 (62–64) |
| RL agent, simulator in the loop with catalogue dropout | 0.27 [0.16, 0.39] | 2.47 | 134 |
| RL agent, simulator in the loop with catalogue dropout (450 k steps) | 0.98 [0.93, 1.00] | 6.61 | 134 |
| RL agent, simulator in the loop, w/o pre-training | 0.00 [0.00, 0.00] | — | 3 (0–10) |
| *Non-learning methods given the 134 training simulations of the agent* | | | |
| Rule table + capacity rule, values estimated per variant | 0.94 [0.85, 1.00] | 5.93 | 134 |
| Catalogue search, values estimated per variant | 0.94 [0.85, 1.00] | 5.93 | 134 |
| Exact solver, values estimated per variant | 0.94 [0.85, 1.00] | 5.93 | 134 |
| Rule table + capacity rule, values estimated per variant and mobility | 0.94 [0.85, 1.00] | 5.93 | 134 |
| Exact solver, values estimated per variant and mobility | 0.94 [0.85, 1.00] | 5.93 | 134 |
| Lookup rule: cheapest variant that satisfied the closest dominating training class | 1.00 [1.00, 1.00] | 6.43 | 134 |
| Lookup rule: cheapest variant that satisfied any dominating training class | 1.00 [1.00, 1.00] | 6.31 | 134 |
| *Non-learning methods given 16 training simulations* | | | |
| Rule table + capacity rule, values estimated (designed 16) | 0.94 [0.85, 1.00] | 6.04 | 16 |
| Exact solver, values estimated (designed 16) | 0.94 [0.85, 1.00] | 6.04 | 16 |
| Lookup rule, closest dominating class (designed 16) | 1.00 [1.00, 1.00] | 7.81 | 16 |
| Lookup rule, any dominating class (designed 16) | 1.00 [1.00, 1.00] | 7.81 | 16 |
| Rule table + capacity rule, values estimated (random 16, 20 draws) | 0.94 [0.91, 0.97] | 6.36 | 16 |
| Exact solver, values estimated (random 16, 20 draws) | 0.94 [0.91, 0.97] | 6.36 | 16 |
| Lookup rule, closest dominating class (random 16, 20 draws) | 1.00 [1.00, 1.00] | 7.87 | 16 |
| Lookup rule, any dominating class (random 16, 20 draws) | 1.00 [1.00, 1.00] | 7.57 | 16 |
| *Reference* | | | |
| Best option by exhaustive simulation | 1.00 [1.00, 1.00] | 5.65 | 161 (all held-out pairs) |
