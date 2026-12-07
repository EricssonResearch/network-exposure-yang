### Plan space (item 4)

| use case | units | devices | requests | depth | valid orders | alternative plans | runbook requests | single wave: rejected | waves until done | rejected over all waves | random order: rejected (mean of 1000) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| drone | 1 | 1 | 8 | 5 | 24 | 2 | 8 | 7 | 5 | 22 | 6.26 |
| drone | 4 | 4 | 17 | 5 | 6.23e9 | 16 | 17 | 16 | 5 | 58 | 15.21 |
| drone | 16 | 16 | 53 | 5 | 6.08e62 | 65536 | 53 | 52 | 5 | 202 | 50.97 |
| camera | 1 | 1 | 8 | 5 | 24 | 2 | 8 | 7 | 5 | 22 | 6.24 |
| camera | 4 | 4 | 14 | 5 | 3628800 | 16 | 14 | 13 | 5 | 46 | 12.22 |
| camera | 16 | 16 | 38 | 5 | 2.95e38 | 65536 | 38 | 37 | 5 | 142 | 35.98 |
| remote | 1 | 2 | 3 | 2 | 2 | 4 | 5 | 2 | 2 | 2 | 1.02 |
| remote | 4 | 8 | 9 | 2 | 40320 | 256 | 17 | 8 | 2 | 8 | 4.09 |
| remote | 16 | 32 | 33 | 2 | 2.63e35 | 4.29e9 | 65 | 32 | 2 | 32 | 15.68 |
| alternatives-k1 | 1 | 1 | 8 | 5 | 24 | 1 | 8 | 7 | 5 | 22 | 6.24 |
| alternatives-k1 | 4 | 4 | 17 | 5 | 6.23e9 | 1 | 17 | 16 | 5 | 58 | 15.22 |
| alternatives-k1 | 16 | 16 | 53 | 5 | 6.08e62 | 1 | 53 | 52 | 5 | 202 | 50.84 |
| alternatives-k2 | 1 | 1 | 6 | 5 | 2 | 8 | 8 | 5 | 5 | 14 | 4.29 |
| alternatives-k2 | 4 | 4 | 12 | 5 | 40320 | 4096 | 17 | 11 | 5 | 38 | 10.23 |
| alternatives-k2 | 16 | 16 | 36 | 5 | 2.63e35 | 2.81e14 | 53 | 35 | 5 | 134 | 33.91 |
| alternatives-k3 | 1 | 1 | 6 | 5 | 2 | 15 | 8 | 5 | 5 | 14 | 4.26 |
| alternatives-k3 | 4 | 4 | 12 | 5 | 40320 | 50625 | 17 | 11 | 5 | 38 | 10.21 |
| alternatives-k3 | 16 | 16 | 36 | 5 | 2.63e35 | 6.57e18 | 53 | 35 | 5 | 134 | 34.09 |
| drone (no identity dependency) | 1 | 1 | 7 | 5 | 6 | 2 |  |  |  |  |  |
| drone (no identity dependency) | 4 | 4 | 16 | 5 | 4.79e8 | 16 |  |  |  |  |  |
| drone (no identity dependency) | 16 | 16 | 52 | 5 | 1.24e61 | 65536 |  |  |  |  |  |
| drone (authorised) | 1 | 1 | 3 | 1 | 6 | 2 |  | 0 | 1 |  |  |
| drone (authorised) | 4 | 4 | 12 | 1 | 4.79e8 | 16 |  | 0 | 1 |  |  |
| drone (authorised) | 16 | 16 | 48 | 1 | 1.24e61 | 65536 |  | 0 | 1 |  |  |

Plans found (one unit):

- drone: capif-onboard capif-discover capif-security capif-token seal-im seal-lm:d1 seal-nra:d1 seal-nrm:d1
- camera: capif-onboard capif-discover capif-security capif-token seal-im seal-lm:c1 seal-nra:c1 seal-nrm:c1
- remote: oauth-token nef-qosmon:air1 nef-qosmon:hmd1
- alternatives-k1: capif-onboard capif-discover capif-security capif-token seal-im seal-lm:d1 seal-nra:d1 seal-nrm:d1
- alternatives-k2: capif-onboard capif-discover capif-security capif-token nef-loc:d1 nef-qosmon:d1
- alternatives-k3: capif-onboard capif-discover capif-security capif-token nef-loc:d1 nef-qosmon:d1

### Alternative plans per unit

| use case | irredundant plans, one unit | two units | = square | fewest requests | most requests | plans with fewest requests |
|---|---|---|---|---|---|---|
| drone | 2 | 4 | True | 8 | 8 | 2 |
| camera | 2 | 4 | True | 8 | 8 | 2 |
| remote | 4 | 16 | True | 3 | 5 | 1 |
| alternatives-k1 | 1 | 1 | True | 8 | 8 | 1 |
| alternatives-k2 | 8 | 64 | True | 6 | 8 | 1 |
| alternatives-k3 | 15 | 225 | True | 6 | 9 | 1 |

### Search effort (expanded states; caps: 50 000 expansions, 300 MB of stored states)

| use case | units | uniform-cost | A* | one-unit quotient |
|---|---|---|---|---|
| drone | 1 | 31 | 16 | 31 |
| drone | 4 | 50001 (expansion cap, 76322 states stored) | 20740 | 31 |
| drone | 16 | 8451 (memory cap, 177523 states stored) | 3927 (memory cap, 63677 states stored) | 31 |
| camera | 1 | 31 | 16 | 31 |
| camera | 4 | 15169 | 2596 | 30 |
| camera | 16 | 12450 (memory cap, 177530 states stored) | 4192 (memory cap, 63438 states stored) | 30 |
| remote | 1 | 9 | 3 | 9 |
| remote | 4 | 6561 | 9 | 9 |
| remote | 16 | 5387 (memory cap, 110558 states stored) | 33 | 9 |
| alternatives-k1 | 1 | 19 | 12 | 19 |
| alternatives-k1 | 4 | 8195 | 4100 | 19 |
| alternatives-k1 | 16 | 12864 (memory cap, 177525 states stored) | 31212 (memory cap, 63475 states stored) | 19 |
| alternatives-k2 | 1 | 26 | 8 | 26 |
| alternatives-k2 | 4 | 49197 (memory cap, 179823 states stored) | 1652 | 26 |
| alternatives-k2 | 16 | 5313 (memory cap, 177163 states stored) | 1333 (memory cap, 63745 states stored) | 26 |
| alternatives-k3 | 1 | 51 | 22 | 51 |
| alternatives-k3 | 4 | 36060 (memory cap, 182509 states stored) | 2419 | 59 |
| alternatives-k3 | 16 | 23941 (memory cap, 177518 states stored) | 8778 (memory cap, 110630 states stored) | 59 |

### Runbook, planner, unordered dispatch (executed in process)

| use case | devices | scenario | method | requests | rejected | of these: precondition | rounds in series | goal reached | state |
|---|---|---|---|---|---|---|---|---|---|
| drone | 4 | cold | runbook | 17 | 0 | 0 | 17 | True | desired |
| drone | 4 | cold | planner-sequential | 17 | 0 | 0 | 17 | True | desired |
| drone | 4 | cold | planner-partial-order | 17 | 0 | 0 | 5 | True | desired |
| drone | 4 | cold | unordered-concurrent | 61 | 44 | 44 | 4 | True | desired |
| drone | 4 | authorised | runbook | 17 | 0 | 0 | 17 | True | inconsistent (orphaned authorisation) |
| drone | 4 | authorised | planner-sequential | 12 | 0 | 0 | 12 | True | desired |
| drone | 4 | authorised | planner-partial-order | 12 | 0 | 0 | 1 | True | desired |
| drone | 4 | authorised | unordered-concurrent | 12 | 0 | 0 | 1 | True | desired |
| drone | 4 | refused | runbook | 7 | 1 | 0 | 7 | False | degraded-safe |
| drone | 4 | refused | planner-sequential | 21 | 4 | 0 | 21 | True | desired |
| drone | 4 | refused | planner-partial-order | 21 | 4 | 0 | 6 | True | desired |
| drone | 4 | refused | unordered-concurrent | 65 | 48 | 44 | 5 | True | desired |
| camera | 4 | cold | runbook | 14 | 0 | 0 | 14 | True | desired |
| camera | 4 | cold | planner-sequential | 14 | 0 | 0 | 14 | True | desired |
| camera | 4 | cold | planner-partial-order | 14 | 0 | 0 | 5 | True | desired |
| camera | 4 | cold | unordered-concurrent | 49 | 35 | 35 | 4 | True | desired |
| camera | 4 | authorised | runbook | 14 | 0 | 0 | 14 | True | inconsistent (orphaned authorisation) |
| camera | 4 | authorised | planner-sequential | 9 | 0 | 0 | 9 | True | desired |
| camera | 4 | authorised | planner-partial-order | 9 | 0 | 0 | 1 | True | desired |
| camera | 4 | authorised | unordered-concurrent | 9 | 0 | 0 | 1 | True | desired |
| camera | 4 | refused | runbook | 7 | 1 | 0 | 7 | False | degraded-safe |
| camera | 4 | refused | planner-sequential | 18 | 4 | 0 | 18 | True | desired |
| camera | 4 | refused | planner-partial-order | 18 | 4 | 0 | 6 | True | desired |
| camera | 4 | refused | unordered-concurrent | 53 | 39 | 35 | 5 | True | desired |
| remote | 4 | cold | runbook | 9 | 0 | 0 | 9 | True | desired |
| remote | 4 | cold | planner-sequential | 5 | 0 | 0 | 5 | True | desired |
| remote | 4 | cold | planner-partial-order | 5 | 0 | 0 | 2 | True | desired |
| remote | 4 | cold | unordered-concurrent | 9 | 4 | 4 | 2 | True | desired |
| remote | 4 | authorised | runbook | 9 | 0 | 0 | 9 | True | desired |
| remote | 4 | authorised | planner-sequential | 4 | 0 | 0 | 4 | True | desired |
| remote | 4 | authorised | planner-partial-order | 4 | 0 | 0 | 1 | True | desired |
| remote | 4 | authorised | unordered-concurrent | 4 | 0 | 0 | 1 | True | desired |
| remote | 4 | refused | runbook | 2 | 1 | 0 | 2 | False | consistent-earlier |
| remote | 4 | refused | planner-sequential | 6 | 5 | 0 | 6 | False | consistent-earlier |
| remote | 4 | refused | planner-partial-order | 9 | 8 | 0 | 4 | False | consistent-earlier |
| remote | 4 | refused | unordered-concurrent | 9 | 8 | 4 | 2 | False | consistent-earlier |
| alternatives-k3 | 4 | cold | runbook | 17 | 0 | 0 | 17 | True | desired |
| alternatives-k3 | 4 | cold | planner-sequential | 12 | 0 | 0 | 12 | True | desired |
| alternatives-k3 | 4 | cold | planner-partial-order | 12 | 0 | 0 | 5 | True | desired |
| alternatives-k3 | 4 | cold | unordered-concurrent | 41 | 29 | 29 | 4 | True | desired |
| alternatives-k3 | 4 | authorised | runbook | 17 | 0 | 0 | 17 | True | inconsistent (orphaned authorisation) |
| alternatives-k3 | 4 | authorised | planner-sequential | 8 | 0 | 0 | 8 | True | desired |
| alternatives-k3 | 4 | authorised | planner-partial-order | 8 | 0 | 0 | 1 | True | desired |
| alternatives-k3 | 4 | authorised | unordered-concurrent | 8 | 0 | 0 | 1 | True | desired |
| alternatives-k3 | 4 | refused | runbook | 17 | 0 | 0 | 17 | True | desired |
| alternatives-k3 | 4 | refused | planner-sequential | 20 | 4 | 0 | 20 | True | desired |
| alternatives-k3 | 4 | refused | planner-partial-order | 20 | 4 | 0 | 6 | True | desired |
| alternatives-k3 | 4 | refused | unordered-concurrent | 45 | 37 | 29 | 5 | False | degraded-safe |

### Time to the desired state (item 5)

| use case | devices | execution | runs | median [ms] | 95 % CI of the median | mean [ms] | requests (median) | rejected (median) | runs reaching the desired state (time statistics over these) | 1-min load before / after | attempt kept |
|---|---|---|---|---|---|---|---|---|---|---|---|
| alternatives-k3 | 1 | sequential | 30 | 74.4 | 68.6-78.4 | 75.1 | 6 | 0 | 30 | 1.15 / 1.30 | 1 |
| alternatives-k3 | 1 | partial order | 30 | 54.2 | 49.8-60.5 | 57.5 | 6 | 0 | 30 | 1.30 / 1.30 | 1 |
| alternatives-k3 | 1 | unordered waves | 30 | 53.4 | 50.2-59.2 | 55.3 | 17 | 11 | 30 | 1.30 / 1.35 | 1 |
| alternatives-k3 | 4 | sequential | 30 | 157.7 | 145.6-170.3 | 156.7 | 12 | 0 | 30 | 1.35 / 1.49 | 1 |
| alternatives-k3 | 4 | partial order | 30 | 58.0 | 55.3-63.8 | 62.1 | 12 | 0 | 30 | 1.49 / 1.49 | 1 |
| alternatives-k3 | 4 | unordered waves | 30 | 95.2 | 87.5-99.7 | 94.4 | 41 | 29 | 30 | 1.49 / 1.37 | 1 |
| alternatives-k3 | 16 | sequential | 30 | 485.4 | 473.0-514.1 | 489.4 | 36 | 0 | 30 | 1.37 / 1.36 | 1 |
| alternatives-k3 | 16 | partial order | 30 | 119.9 | 118.5-122.6 | 124.8 | 36 | 0 | 30 | 1.36 / 1.41 | 1 |
| alternatives-k3 | 16 | unordered waves | 30 | 346.2 | 337.5-362.3 | 346.5 | 137 | 101 | 30 | 1.41 / 1.39 | 1 |
| camera | 1 | sequential | 30 | 68.0 | 64.4-71.3 | 69.8 | 8 | 0 | 30 | 1.35 / 1.35 | 1 |
| camera | 1 | partial order | 30 | 50.6 | 47.4-56.7 | 54.0 | 8 | 0 | 30 | 1.35 / 1.41 | 1 |
| camera | 1 | unordered waves | 30 | 61.9 | 57.4-66.9 | 63.3 | 25 | 17 | 30 | 1.41 / 1.41 | 1 |
| camera | 4 | sequential | 30 | 208.1 | 187.6-212.2 | 196.7 | 14 | 0 | 30 | 1.41 / 1.26 | 1 |
| camera | 4 | partial order | 30 | 59.0 | 57.9-63.1 | 63.3 | 14 | 0 | 30 | 1.26 / 1.26 | 1 |
| camera | 4 | unordered waves | 30 | 124.3 | 113.1-132.3 | 123.3 | 49 | 35 | 30 | 1.26 / 1.32 | 1 |
| camera | 16 | sequential | 30 | 317.3 | 309.1-329.2 | 318.4 | 38 | 0 | 30 | 1.32 / 1.35 | 1 |
| camera | 16 | partial order | 30 | 129.6 | 127.3-134.9 | 133.9 | 38 | 0 | 30 | 1.35 / 1.32 | 1 |
| camera | 16 | unordered waves | 30 | 325.3 | 315.4-376.8 | 345.6 | 145 | 107 | 30 | 1.32 / 1.33 | 1 |
| drone | 1 | sequential | 30 | 102.5 | 99.6-109.0 | 99.1 | 8 | 0 | 30 | 1.13 / 1.12 | 1 |
| drone | 1 | partial order | 30 | 47.0 | 43.9-48.9 | 48.2 | 8 | 0 | 30 | 1.12 / 1.12 | 1 |
| drone | 1 | unordered waves | 30 | 68.5 | 61.3-71.8 | 67.5 | 25 | 17 | 30 | 1.12 / 1.19 | 1 |
| drone | 4 | sequential | 30 | 141.2 | 137.0-147.4 | 143.4 | 17 | 0 | 30 | 1.19 / 1.18 | 1 |
| drone | 4 | partial order | 30 | 67.3 | 64.7-71.5 | 69.1 | 17 | 0 | 30 | 1.18 / 1.18 | 1 |
| drone | 4 | unordered waves | 30 | 151.2 | 143.6-166.3 | 155.6 | 61 | 44 | 30 | 1.18 / 1.46 | 1 |
| drone | 16 | sequential | 30 | 662.3 | 455.6-724.1 | 595.0 | 53 | 0 | 30 | 1.46 / 1.48 | 1 |
| drone | 16 | partial order | 30 | 172.6 | 165.3-178.2 | 172.5 | 53 | 0 | 30 | 1.20 / 1.25 | 4 |
| drone | 16 | unordered waves | 30 | 477.1 | 462.7-529.1 | 505.7 | 205 | 152 | 30 | 1.25 / 1.35 | 1 |
| drone (calibration: no server delay) | 16 | sequential | 30 | 95.8 | 95.3-96.4 | 96.1 | 53 | 0 | 30 | 1.39 / 1.39 | 1 |
| drone (calibration: no server delay) | 16 | partial order | 30 | 101.0 | 100.5-137.2 | 120.9 | 53 | 0 | 30 | 1.39 / 1.36 | 1 |
| remote | 2 | sequential | 30 | 35.5 | 31.9-39.1 | 35.6 | 3 | 0 | 30 | 1.33 / 1.33 | 1 |
| remote | 2 | partial order | 30 | 18.5 | 17.3-21.3 | 20.6 | 3 | 0 | 30 | 1.33 / 1.33 | 1 |
| remote | 2 | unordered waves | 30 | 21.5 | 19.5-23.7 | 23.0 | 5 | 2 | 30 | 1.33 / 1.33 | 1 |
| remote | 8 | sequential | 30 | 122.1 | 109.0-132.3 | 119.1 | 9 | 0 | 30 | 1.33 / 1.22 | 1 |
| remote | 8 | partial order | 30 | 27.9 | 27.2-30.5 | 30.0 | 9 | 0 | 30 | 1.22 / 1.20 | 1 |
| remote | 8 | unordered waves | 30 | 36.0 | 34.8-37.2 | 37.1 | 17 | 8 | 30 | 1.20 / 1.20 | 1 |
| remote | 32 | sequential | 30 | 484.1 | 459.2-503.4 | 478.3 | 33 | 0 | 30 | 1.20 / 1.08 | 1 |
| remote | 32 | partial order | 30 | 97.0 | 94.0-99.6 | 97.3 | 33 | 0 | 30 | 1.08 / 1.08 | 1 |
| remote | 32 | unordered waves | 30 | 145.1 | 142.9-148.7 | 148.6 | 65 | 32 | 30 | 1.08 / 1.15 | 1 |

Timing batches: 41 run, 38 kept, 3 repeated because the 1-minute load average was above 1.5 immediately before or after; kept batches: load before 1.08-1.49 (median 1.32), after 1.08-1.49 (median 1.33); kept although above the threshold: 0.

### State reached per strategy, six requested failure types (item 6)

| strategy | failure points | desired | consistent earlier state | degraded, safe | inconsistent | inconsistent share |
|---|---|---|---|---|---|---|
| stop at the failure | 118 | 0 | 55 | 40 | 23 | 19 % |
| compensate (saga) | 118 | 0 | 87 | 1 | 30 | 25 % |
| compensate, renew token | 118 | 0 | 98 | 0 | 20 | 17 % |
| re-plan, procedure feedback | 118 | 69 | 19 | 10 | 20 | 17 % |
| re-plan, + effect feedback | 118 | 76 | 19 | 10 | 13 | 11 % |

### State reached per strategy, addition: accepted, no effect (item 6)

| strategy | failure points | desired | consistent earlier state | degraded, safe | inconsistent | inconsistent share |
|---|---|---|---|---|---|---|
| stop at the failure | 11 | 0 | 0 | 0 | 11 | 100 % |
| compensate (saga) | 11 | 0 | 0 | 0 | 11 | 100 % |
| compensate, renew token | 11 | 0 | 0 | 0 | 11 | 100 % |
| re-plan, procedure feedback | 11 | 0 | 0 | 0 | 11 | 100 % |
| re-plan, + effect feedback | 11 | 6 | 0 | 5 | 0 | 0 % |

### Failure points ending inconsistent, by failure type

| failure type | failure points | stop at the failure | compensate (saga) | compensate, renew token | re-plan, procedure feedback | re-plan, + effect feedback |
|---|---|---|---|---|---|---|
| authz-denied | 30 | 0 | 0 | 0 | 0 | 0 |
| token-expired | 17 | 0 | 10 | 0 | 0 | 0 |
| qos-capacity | 7 | 0 | 0 | 0 | 0 | 0 |
| loc-rejected | 4 | 0 | 0 | 0 | 0 | 0 |
| timeout-not-applied | 30 | 0 | 0 | 0 | 0 | 0 |
| lost-response-applied | 30 | 23 | 20 | 20 | 20 | 13 |
| accepted-no-effect | 11 | 11 | 11 | 11 | 11 | 0 |

### Failure points ending in the desired state, by failure type

| failure type | stop at the failure | compensate (saga) | compensate, renew token | re-plan, procedure feedback | re-plan, + effect feedback |
|---|---|---|---|---|---|
| authz-denied | 0 | 0 | 0 | 6 | 6 |
| token-expired | 0 | 0 | 0 | 17 | 17 |
| qos-capacity | 0 | 0 | 0 | 5 | 5 |
| loc-rejected | 0 | 0 | 0 | 1 | 1 |
| timeout-not-applied | 0 | 0 | 0 | 30 | 30 |
| lost-response-applied | 0 | 0 | 0 | 10 | 17 |
| accepted-no-effect | 0 | 0 | 0 | 0 | 6 |

### Failure points ending inconsistent, by sequence (six requested types)

| sequence | failure points | stop at the failure | compensate (saga) | compensate, renew token | re-plan, procedure feedback | re-plan, + effect feedback |
|---|---|---|---|---|---|---|
| alternatives-k3 | 22 | 4 | 4 | 3 | 3 | 1 |
| camera | 39 | 8 | 11 | 7 | 7 | 6 |
| drone | 44 | 9 | 13 | 8 | 8 | 6 |
| remote | 13 | 2 | 2 | 2 | 2 | 0 |

### Kind of inconsistency (six requested types)

| strategy | orphaned authorisation | orphaned reservation | orphaned subscription | reservation without authorisation |
|---|---|---|---|---|
| stop at the failure | 6 | 7 | 10 | 0 |
| compensate (saga) | 3 | 7 | 10 | 10 |
| compensate, renew token | 3 | 7 | 10 | 0 |
| re-plan, procedure feedback | 3 | 7 | 10 | 0 |
| re-plan, + effect feedback | 3 | 4 | 6 | 0 |

### No response: request applied or not (per procedure kind)

| procedure | failure points | same procedure feedback in both cases | told apart by effect feedback | identifier recovered (report or list operation) |
|---|---|---|---|---|
| capif-discover | 3 | 3 | 0 | 0 |
| capif-onboard | 3 | 3 | 0 | 0 |
| capif-security | 3 | 3 | 0 | 0 |
| capif-token | 3 | 3 | 0 | 0 |
| nef-loc | 1 | 1 | 1 | 1 |
| nef-qosmon | 3 | 3 | 3 | 3 |
| oauth-token | 1 | 1 | 0 | 0 |
| seal-im | 2 | 2 | 0 | 0 |
| seal-lm | 3 | 3 | 3 | 3 |
| seal-nra | 4 | 4 | 4 | 0 |
| seal-nrm | 4 | 4 | 4 | 0 |

Accepted without effect: 11 failure points; procedure feedback 2xx in 11; effect observable in 11, effect seen in 0.

### Cost of the strategies (six requested types, mean per failure point)

| strategy | requests | rejected | release requests | feedback reads | reporting periods waited |
|---|---|---|---|---|---|
| stop at the failure | 5.3 | 0.5 | 0.0 | 0.0 | 0.0 |
| compensate (saga) | 8.3 | 0.8 | 3.0 | 0.0 | 0.0 |
| compensate, renew token | 8.6 | 0.6 | 3.1 | 0.0 | 0.0 |
| re-plan, procedure feedback | 8.8 | 0.6 | 0.0 | 0.0 | 0.0 |
| re-plan, + effect feedback | 8.7 | 0.5 | 0.0 | 2.7 | 2.8 |

### Same requests, two valid orders (six requested types)

Base order: identity provisioning before the location subscriptions (the order of the example); planner order: identity provisioning last.

| sequence | strategy | failure points | desired | consistent earlier state | degraded, safe | inconsistent |
|---|---|---|---|---|---|---|
| drone | stop at the failure | 44 | 0 | 17 | 18 | 9 |
| drone | compensate (saga) | 44 | 0 | 31 | 0 | 13 |
| drone | compensate, renew token | 44 | 0 | 36 | 0 | 8 |
| drone | re-plan, procedure feedback | 44 | 25 | 7 | 4 | 8 |
| drone | re-plan, + effect feedback | 44 | 27 | 7 | 4 | 6 |
| drone (planner order) | stop at the failure | 44 | 0 | 14 | 21 | 9 |
| drone (planner order) | compensate (saga) | 44 | 0 | 30 | 0 | 14 |
| drone (planner order) | compensate, renew token | 44 | 0 | 36 | 0 | 8 |
| drone (planner order) | re-plan, procedure feedback | 44 | 25 | 6 | 5 | 8 |
| drone (planner order) | re-plan, + effect feedback | 44 | 25 | 6 | 5 | 8 |
| camera | stop at the failure | 39 | 0 | 17 | 14 | 8 |
| camera | compensate (saga) | 39 | 0 | 28 | 0 | 11 |
| camera | compensate, renew token | 39 | 0 | 32 | 0 | 7 |
| camera | re-plan, procedure feedback | 39 | 23 | 7 | 2 | 7 |
| camera | re-plan, + effect feedback | 39 | 24 | 7 | 2 | 6 |
| camera (planner order) | stop at the failure | 39 | 0 | 14 | 17 | 8 |
| camera (planner order) | compensate (saga) | 39 | 0 | 27 | 0 | 12 |
| camera (planner order) | compensate, renew token | 39 | 0 | 32 | 0 | 7 |
| camera (planner order) | re-plan, procedure feedback | 39 | 23 | 6 | 3 | 7 |
| camera (planner order) | re-plan, + effect feedback | 39 | 23 | 6 | 3 | 7 |

### State pairs of the corpus against the transitions (item 3)

| pair | elements added | removed | stated by the transition | not stated | stated, not in the difference |
|---|---|---|---|---|---|
| capif-discover | 6 | 5 | 6 | 5 | 0 |
| seal-identity | 5 | 4 | 0 | 9 | 0 |
| nwdaf-events-subscription | 12 | 0 | 0 | 12 | 2 |
