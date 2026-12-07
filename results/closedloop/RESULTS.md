# Closed-loop control with the radio simulator in the loop — paper-ready summary

Set-up: the camera-swarm scenario (ten drones streaming to one observer through one cell — 3GPP band n78 at 3.5 GHz, 100 MHz channel, 30 kHz subcarrier spacing; two streams need 30 Mbit/s, eight camera streams ask for 20 and accept 10 Mbit/s) on the SEAL emulation server. After every control action the delivered rate, delay and loss of each stream come from one ns-3 / 5G-LENA simulation of the rates the server enforces. One loop period is one monitoring report period (5 s). The loop acts when a stream stays more than 10 % below its required rate for two periods, at most once per 15 s; without safeguards it acts on every report. Two levels: *feasible* — the model assumes a cell capacity of 150 Mbit/s, below what the simulated cell carries, so the pipeline's allocation (2 × 30 + 8 × 10 = 140 Mbit/s) fits; *congested* — the model assumes 250 Mbit/s, so the desired demand (2 × 30 + 8 × 20 = 220 Mbit/s) looks feasible to the pipeline but exceeds what the cell carries (in an offered-load sweep with ten equal streams, 3 seeds per level, it carries about 180 Mbit/s in full and delivers less when more is offered).

## Table 1 — Convergence and reaction to disturbances

| case | intents met, before → after (of 10) | goodput deficit, before → after | periods until all intents are met | QoS requests | outcome (runs) |
|---|---|---|---|---|---|
| feasible level, with safeguards | 8.0 → 10.0 | 0.10 → 0.00 | 1 | 2.0 | all intents met 10/10 |
| feasible level, without safeguards | 8.0 → 7.7 | 0.10 → 0.13 | not reached | 29.7 | intents left violated, no alarm 9/10; alarm, operator needed 1/10 |
| congested level, with safeguards | 8.0 → 10.0 | 0.08 → 0.00 | 3 | 10.0 | all intents met 10/10 |
| congested level, without safeguards | 8.0 → 7.6 | 0.08 → 0.04 | 3 in 7/10 runs | 23.2 | all intents met 7/10; intents left violated, no alarm 2/10; alarm, operator needed 1/10 |
| load step: an unmanaged 60 Mbit/s stream appears | 0.0 → 2.0 | 0.32 → 0.32 | not reached | 56.0 | alarm, operator needed 10/10 |
| mobility onset: all drones start moving at 5 m/s | 10.0 → 10.0 | 0.00 → 0.00 | 0 | 0.0 | all intents met 10/10 |

Takeaway: with the safeguards the loop only confirms the pipeline's allocation where the model under-estimates the cell, and where the model over-estimates it (the pipeline requests nothing and the cell delivers 146 of the 220 Mbit/s offered) it restores all ten intents by period 3 with a single re-allocation (10 requests); without the dead band the loop reacts to a residual shortfall of 0.1 % in the reported rates, over-reserves, and ends with violated intents in 10/10 runs at the feasible and 3/10 at the congested level. Under the load step the remaining capacity is below the accepted minima: the loop restores the two guaranteed streams at the expense of the cameras and raises a capacity alarm (10/10 runs); drones moving at 5 m/s change nothing.

Note: n = 10 seeds per row unless marked; 'before' is the state without any session (convergence rows) or the first period with the disturbance (disturbance rows); periods and QoS requests are counted from the actuation or from the disturbance, median (range) and mean over seeds; goodput deficit = mean over the ten streams of max(0, 1 − delivered / required).

## Table 2 — Fault injection: unsafe control actions and the mitigation observed

| injected fault | unsafe control action (STPA) | mitigation in the loop | with safeguards | without safeguards |
|---|---|---|---|---|
| the network terminates a guaranteed session during streaming | stopped too soon | termination notification consumed; session requested again, rate-limited; hold-off before any rate change | 10/10 [72, 100] %; 3 requests | 0/10 [0, 28] %; 27 requests; alarm 1/10 |
| session terminated and the monitoring reports freeze | stopped too soon, feedback outdated | reports cross-checked against switch counters: degraded mode holds rate changes, the session is still restored | 10/10 [72, 100] %; 3 requests; degraded mode 10/10, alarm 10/10 | 0/10 [0, 28] %; 25 requests |
| a stream ends and nobody releases its session | applied too long | idle detection at the switch counters; compensating release | 10/10 [72, 100] %; 2 requests | 0/10 [0, 28] %; 30 requests; reservation left behind 10/10 |
| the first request of the actuation is refused | not provided when needed | fallback to the next matched procedure | 10/10 [72, 100] %; 2 requests | 0/10 [0, 28] %; 30 requests; alarm 1/10 |
| both matched procedures of one stream are refused | provided too late | alarm at actuation; request repeated by the loop after the hold-off | 10/10 [72, 100] %; 2 requests; alarm 10/10 | 0/10 [0, 28] %; 31 requests; alarm 10/10 |
| monitoring reports freeze while the loop resolves congestion | provided when not needed (outdated feedback) | staleness and counter cross-check: degraded mode, configuration held, alarm | 10/10 [72, 100] %; 10 requests; degraded mode 10/10, alarm 10/10 | 7/10 [40, 89] %; 32 requests; alarm 1/10 |
| reports show impossible rates while the cell is congested | not provided when needed (deficit hidden) | plausibility bound: degraded mode and alarm; re-allocation after the reports recover | 10/10 [72, 100] %; 10 requests; degraded mode 10/10, alarm 10/10 | 7/10 [40, 89] %; 23 requests; alarm 1/10 |

Takeaway: with the safeguards every injected fault ends with all ten intents met (70/70 runs) with at most one request more than in the fault-free run; without them no run at the feasible level ends resolved (0/50) — the loop over-reserves already without a fault (Table 1) and, in addition, leaves the reservation of an ended stream behind (10/10 runs) — and at the congested level 7/10 runs per fault end resolved, with 23–32 requests instead of 10.

Note: n = 10 seeds per cell; first value = runs ending with all intents met and no reservation left behind (95 % Wilson interval); 'requests' = QoS requests of the whole run (mean). For comparison, the fault-free runs of Table 1 use 2 (feasible) and 10 (congested) requests with safeguards and 30 and 23 without. The first five faults are injected at the feasible level, the last two at the congested level while the loop is still converging.

**Figure 1** (`fig_closedloop_convergence.pdf`) — Delivered rate relative to the required rate per loop period for the loop with all safeguards at the feasible level, at the congested level and at the congested level with a load step (period 0 = before actuation; dotted line = dead band; vertical line = an unmanaged 60 Mbit/s stream appears), mean over the ten device drops (lines only; two drops differ by at most 0.07 % of the required rate once the streams are delivered in full and by up to 4.2 % while the cell is overloaded before the loop has acted, and by up to 3.4 % after the load step). Takeaway: at the feasible level the two 30 Mbit/s streams get half of their rate before the actuation and every stream is delivered in full from the first period on; at the congested level they receive 61 % of their rate with about 110 ms delay for two periods, until the loop has guaranteed them and shaped the cameras to their accepted 10 Mbit/s, after which every stream is delivered in full with 6 ms delay; after the load step the guaranteed streams are back at their rate two periods later, the cameras settle at about 60 % of theirs, and three probing steps (the dips at periods 14, 18 and 22, each undone in the next period) confirm that the cell carries no more.

Note: `fig_closedloop_convergence_two_levels.pdf` shows the first two panels only.

**Figure 2** (`fig_closedloop_faults.pdf`) — Fault injection with and without the safeguards: share of runs that are resolved (all intents met at the end and no reservation left behind), and QoS requests per run (mean, 95 % confidence interval). Graphical alternative to Table 2 — use one of the two.
