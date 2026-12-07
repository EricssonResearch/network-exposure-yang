# Multi-tenant pilot — results

Side track; nothing here is in the paper. Method, rules and the record of what was changed after results were seen:
`METHOD.md`. All numbers below are computed by `model/analyze_model.py` and `radio/analyze.py` from the files in `data/`.

## 1. Extended formulation

Notation of the paper's Section 4.1 (x_s, y_l, f^i_l, u^i_p, r_i, kappa_p, c). T: tenants; I_t: intents of tenant t; z_i: intent
i is served; lambda_i: class of intent i; sigma_t: isolation level of tenant t; B: asset budget.

    (E1)  sum_{l in delta+(s)} f^i_l − sum_{l in delta−(s)} f^i_l = z_i ([s = a_i] − [s = b_i])           for all i, s
    (E2)  f^i_l = 0   for every link l with a port of a class in F(lambda_i)                               latency-bounded class
          F(0) = {},  F(2) = {Wi-Fi, LoRa, 5G cell of numerology 1},  F(3) = F(2) ∪ {5G cell of numerology 2}
    (E3)  b_{t,p} >= u^i_p  (i in I_t);   b_{t,p} + b_{t',p} <= 1                                          dedicated: sigma_t = 2 or sigma_t' = 2,
                                                                                                         or level 1 on a Wi-Fi / LoRa port
    (E4)  100 · sum_{i in I_t} r_i u^i_p <= rho_{t,p} · kappa_p,   sum_t rho_{t,p} <= 100,  rho integer    reserved share on a 5G cell p: sigma_t = 1
    (E5)  sum_s c_{t(s)} x_s <= B                                                                          budget
    (E6)  s_t = sum_{i in I_t} r_i z_i / sum_{i in I_t} r_i                                                satisfied share of tenant t

    cost objective      z = 1;  min sum c x  (then fewest links)                 with sigma = 0, lambda = 0: the paper's program
    tenant-blind        lex  max sum_i r_i z_i;  min sum c x
    max–min             lex  max min_t s_t;  max sum_i r_i z_i;  min sum c x

All other constraints are those of the paper's program. The trade-off between asset cost and delivered share or fairness is
the set of optima over a sequence of budgets B (Section 3, part c, and Figure 1). Fairness notion: max–min of the satisfied
share between tenants, unweighted. Intents are served or not; no partial rates.

## 2. Instances

60 base instances of the study's multi-zone generator (tier medium, rich catalogue, new generator seed), each labelled in two
ways: tenants share zones (*interleaved*: producers are given a tenant at random) or tenants own zones (*zoned*). 2 or 3
tenants (alternating; 30 + 30 instances when tenants share zones, 38 + 22 when they own zones). 120 instances; 8–20 intents (mean 14.5), required rate 50–312 Mbit/s (mean 153). Latency-bounded
intents per instance: mean 4.5 (interleaved) and 4.9 (zoned), 0–17. Scenarios: S0 the single-tenant program; S0L with the
classes; S1c every tenant holds a reserved share on 5G cells; S1 the same and Wi-Fi / LoRa ports serve one tenant only;
S2 tenant 0 requires dedicated radio assets; S3 every tenant does.

## 3. Model level

**Table 1a — Isolation: cheapest topology of the extended program, relative to no isolation (S0L) on the same instance.**
n = 60 instances per family; every solved case is proven optimal within the candidate set.

| tenants | scenario | solved | no topology exists | valid only with per-intent routing | cost / cost without isolation: mean [95 % CI] | median | max | instances with higher cost | with more 5G cells | with more Wi-Fi access points |
|---|---|---|---|---|---|---|---|---|---|---|
| share zones | S1c reserved share, cells only | 60 | 0 | 0 | 1.017 [1.005, 1.031] | 1.000 | 1.247 | 9 | 4 | 1 |
| share zones | S1 reserved share | 60 | 0 | 0 | 1.097 [1.073, 1.125] | 1.062 | 1.422 | 43 | 6 | 41 |
| share zones | S2 one tenant dedicated | 57 | 3 | 3 | 1.239 [1.194, 1.285] | 1.222 | 1.630 | 49 | 29 | 34 |
| share zones | S3 all dedicated | 57 | 3 | 3 | 1.322 [1.266, 1.382] | 1.322 | 2.000 | 53 | 34 | 38 |
| own zones | S1c reserved share, cells only | 60 | 0 | 0 | 1.004 [1.000, 1.011] | 1.000 | 1.176 | 3 | 2 | 1 |
| own zones | S1 reserved share | 60 | 0 | 0 | 1.028 [1.013, 1.046] | 1.000 | 1.344 | 13 | 5 | 7 |
| own zones | S2 one tenant dedicated | 59 | 1 | 3 | 1.073 [1.048, 1.101] | 1.000 | 1.407 | 29 | 16 | 11 |
| own zones | S3 all dedicated | 59 | 1 | 3 | 1.081 [1.052, 1.113] | 1.014 | 1.618 | 30 | 17 | 12 |

Reading, with the numbers behind it:

- *Reserved shares on 5G cells cost nothing in the model* except by rounding: all 12 cases with a higher cost under S1c are
  topologies in which a shared cell is loaded to 99–100 % of its capacity value and the integer percentages of the tenants
  sum to 101 or more. With shares equal to the required rates, (E4) is the capacity constraint of the paper's program written
  per tenant. Whether a cell delivers such shares is the question of Section 4.
- *Reserved shares cost where the medium has no share mechanism*: under S1 the cost rises in 43 of 60 instances when tenants
  share zones (+9.7 % on average), by 61 additional Wi-Fi access points, 6 LoRa gateways and 5 cells in total. This follows
  from the modelling assumption that a Wi-Fi or LoRa port cannot be shared by tenants with a reservation.
- *Dedicated radio assets change the recommendation*: with all tenants dedicated and tenants sharing zones, 53 of the 57
  solvable instances get a different asset set, +32.2 % cost on average (maximum 2.0 times), 55 additional cells and 56
  additional Wi-Fi access points over the 57 instances; with one dedicated tenant +23.9 %. When tenants own zones the
  price is +8.1 % and half of the instances (29 of 59) keep their single-tenant optimum.
  Example (first base instance, tenants share zones): zone 3 holds an AGV and two robots of tenant 0 (20 Mbit/s) and an AGV
  and a drone of tenant 1 (40 Mbit/s); the single-tenant optimum is one 110 Mbit/s numerology-3 cell and a core (total cost
  9.9); with tenant 0 dedicated the optimum adds a numerology-2 small cell for tenant 1 (12.1, +22 %).
- *Infeasible and routing-dependent cases*: in 4 instance labelings (3 base instances) no topology satisfies S2 or S3: a
  viewer with a single radio (AR headset) watches streams of two tenants in three of them, and in the fourth a phone watches
  latency-bounded streams of two tenants, neither of which may use its Wi-Fi radio. In 6 labelings (3 base instances) the optimum is
  valid only if the streams of the two tenants are routed over the two radios of one viewer (a phone); the environment's
  shortest-path routing does not do that, and no topology passed its check within three rounds.
- *Latency classes alone* (S0L against S0, n = 120): cost +1.3 % on average, higher in 9 instances (maximum +25 %). Class 2
  costs nothing on the producer's own hop, because the cheapest cell of the catalogue already has numerology 2; in all 9 cases
  a phone received a latency-bounded stream over Wi-Fi in the single-tenant optimum and now needs a cell. This part of the
  extension is light.
- *Check of the program*: S0 gives the cost of the study's solver on all 60 base instances. The program inherits the
  study's candidate set: on 2 of the 60 base instances a topology of the Rule table is cheaper than the proven optimum
  (11.7 against 13.4 without isolation; 17.5 against 19.9 under S3), because the candidate set has no zone cell for a zone
  whose only 5G users are devices behind a modem.

**Table 1b — The single-tenant methods as they are, judged under the multi-tenant criterion.** Share of instances on which
the method's topology is a valid answer (all intents fulfilled, no class, isolation or reserved-share violation); 60 instances
per family, 180 runs for the RL agent (3 seeds). The methods do not read tenant labels.

| method | tenants | fulfils all intents (single-tenant criterion) | S0L classes | S1c | S1 | S2 | S3 |
|---|---|---|---|---|---|---|---|
| Exact solver (the paper's program) | share zones | 60/60 | 55/60 | 46/60 | 11/60 | 6/60 | 3/60 |
| Exact solver (the paper's program) | own zones | 60/60 | 56/60 | 53/60 | 42/60 | 29/60 | 28/60 |
| Rule table | share zones | 38/60 | 36/60 | 32/60 | 8/60 | 7/60 | 4/60 |
| Rule table | own zones | 38/60 | 36/60 | 36/60 | 28/60 | 27/60 | 26/60 |
| Rule table + capacity rule | share zones | 60/60 | 53/60 | 46/60 | 13/60 | 8/60 | 5/60 |
| Rule table + capacity rule | own zones | 60/60 | 53/60 | 53/60 | 42/60 | 40/60 | 39/60 |
| RL agent, one rollout (seeds: 56, 47, 54 of 60 solved) | share zones | 157/180 | 145/180 | 139/180 | 43/180 | 23/180 | 11/180 |
| RL agent, one rollout | own zones | 157/180 | 147/180 | 147/180 | 119/180 | 104/180 | 101/180 |
| *Rule table + capacity rule + one tenant rule (13 changed or added lines)* | share zones | 60/60 | – | – | 43/60 | 49/60 (of 57 solvable) | 48/60 (of 57) |
| *Rule table + capacity rule + one tenant rule* | own zones | 60/60 | – | – | 49/60 | 48/60 (of 59) | 48/60 (of 59) |

- A single-tenant optimum uses 2.0 shared radio ports per topology for more than one tenant when tenants share zones and
  0.55 when they own zones (Exact solver; Rule table + capacity rule 2.1 and 0.28; RL agent 2.0 and 0.32). Under dedicated
  isolation these are violations: the Exact solver's answer is valid in 3 of 60 instances (tenants share zones) and 28 of 60
  (tenants own zones), the agent's in 11 of 180 and 101 of 180 runs.
- All three single-tenant methods fail in the same way and to the same extent; the extension does not separate them.
- One authoring step repairs most of it for the rule table: with radio groups split by tenant its topology is valid under S3
  in 48 of the 57 solvable instances (tenants share zones) at 1.07 times the optimal cost of S3 (1.05 when tenants own
  zones; S1: 43 and 49 of 60 at 1.09–1.10). What remains are viewers that watch several tenants (7–9 instances), viewers on
  a hop that a latency-bounded stream may not use (7–8) and rounded shares (9, S1 only).

**Table 1c — Capacity short.** Asset budget = beta × cost of the cheapest complete topology (S0L); no isolation
constraint. *Tenant-blind*: maximum served rate (the single-tenant program with a budget). *Max–min*: maximum of the smallest
satisfied share of a tenant, then served rate. 66 of the 120 instances (the batch was stopped at a fixed time; the instances
are base instances 1–31 and 59–60 of the generation order, `METHOD.md` Section 7; 65 of them have all three budgets); every stage of every run is proven
optimal. The single-tenant program itself returns no topology for beta < 1.

| tenants | budget / complete cost | n | smallest satisfied share of a tenant: tenant-blind | max–min | difference: mean [95 % CI] | instances where max–min raises it | served share of all required rate: tenant-blind | max–min | tenant-blind leaves a tenant with nothing | of these, max–min serves every tenant |
|---|---|---|---|---|---|---|---|---|---|---|
| share zones | 0.5 | 33 | 0.591 | 0.606 | +0.015 [+0.004, +0.027] | 7 | 0.739 | 0.734 | 2 | 0 |
| share zones | 0.7 | 33 | 0.720 | 0.759 | +0.039 [+0.010, +0.075] | 7 | 0.864 | 0.858 | 2 | 2 |
| share zones | 0.9 | 33 | 0.892 | 0.899 | +0.007 [+0.000, +0.016] | 4 | 0.952 | 0.949 | 0 | 0 |
| own zones | 0.5 | 33 | 0.486 | 0.518 | +0.032 [+0.009, +0.064] | 8 | 0.732 | 0.687 | 8 | 4 |
| own zones | 0.7 | 32 | 0.659 | 0.726 | +0.067 [+0.015, +0.135] | 8 | 0.863 | 0.840 | 4 | 3 |
| own zones | 0.9 | 32 | 0.854 | 0.888 | +0.035 [+0.004, +0.083] | 5 | 0.950 | 0.943 | 1 | 1 |
| all | 0.5 | 66 | 0.538 | 0.562 | +0.024 [+0.010, +0.040] | 15 | 0.735 | 0.710 | 10 | 4 |
| all | 0.7 | 65 | 0.690 | 0.743 | +0.053 [+0.022, +0.089] | 15 | 0.863 | 0.849 | 6 | 5 |
| all | 0.9 | 65 | 0.873 | 0.894 | +0.021 [+0.005, +0.046] | 9 | 0.951 | 0.946 | 1 | 1 |

- *The tenant-blind answer is already fair in most instances*: it has the max–min-optimal smallest share in 51 of 66, 50 of
  65 and 56 of 65 instances. Where the objectives differ, max–min raises the smallest share by 0.02–0.05 on average over
  all instances and gives up 0.5–2.5 % of the required rate (price of fairness). The effect is larger when tenants own
  zones (their asset needs differ) than when they share zones.
- *Who is served changes in a minority of cases*: the tenant-blind optimum leaves one tenant with nothing in 10 of 66
  instances at half the budget (8 of them with tenants owning zones); max–min serves every tenant in 4 of these, and in the
  other 6 no topology within the budget serves the tenant at all.
- *Front of one instance* (first base instance, tenants own zones; budget 0.3 to 0.9 of the complete cost of 9.9 in steps
  of 0.1): the two objectives give the same optimum at six of the seven budgets. At 0.5 the tenant-blind optimum spends 2.9
  and serves tenant 0 completely and tenant 1 not at all (shares 1.00 / 0.00, 55 % of the rate); max–min spends 4.6 for
  shares 0.28 / 0.83 (53 % of the rate). Below 0.5 tenant 1 cannot be served within the budget; from 0.6 on both tenants
  are served by both objectives (`data/model_front.csv`).
- A half budget still serves 74 % of the required rate: the last intents are the expensive ones (a cell and a core for few
  devices).

![Figure 1](figs/fig_tenants_model.png)

**Figure 1** (`figs/fig_tenants_model.pdf`) — Top: asset cost of the cheapest topology under four isolation requirements,
relative to the same instance without isolation (mean and 95 % bootstrap interval over the solvable instances, 57–60 per
bar). Bottom: smallest satisfied share of a tenant against the asset budget, for the tenant-blind and the max–min objective
(mean and 95 % interval, 32–33 instances per point; the point at 1.0 is the complete topology). Takeaway: dedicated radio
assets cost a quarter to a third more when tenants share zones and under a tenth when they own zones; reserved shares on
cells cost nothing beyond rounding; fairness between tenants moves the smallest share by a few points.

## 4. Radio level

One simulated cell — the cell of the paper's experiment on QoS in the gNB (n78, 100 MHz, 60 kHz, fixed TDD pattern, QoS-aware
scheduler) — with two or three tenants. Every tenant has its own observer UE; streams run source UE → gNB → observer.
Constant-rate streams, 12 s per simulation (9 s of traffic), device drops 0 and 1; two conditions with the paper's video
sources (20 s). Capacity value of the cell in the model: 150 Mbit/s; measured saturation rate for this traffic pattern:
161.0 Mbit/s (8 × 40 Mbit/s offered; 2 runs, both 161.0).

**Table 2 — What the simulated cell gives each tenant, against what the model assumes.** Two tenants: 60 Mbit/s reserved for
each (A: 2 × 30, B: 4 × 15). Three tenants: 60 for A (2 × 30), 15 for L (4 × 2, latency-bounded), 60 for C (4 × 15). Capacity
short: A 2 × 30, B 6 × 15, C 3 × 20 required (210 Mbit/s); the model's max–min share at the capacity value is 0.71 for every
tenant. In brackets after the rate: share of the reserved rate (two and three tenants; for L: of the offered rate) or of the
required rate (capacity short). Rates in Mbit/s; "…" continues the condition above.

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

Device drops are repetitions of one radio state: the largest difference between two runs of a condition is 0.23 Mbit/s
per tenant with constant-rate streams and 0.41 Mbit/s with video. 39 simulations in all (37 in the table, 2 first checks);
the 20 s repetition agrees with the 12 s runs to 0.1 Mbit/s. Weighted max–min prediction against the simulation: 310 constant-rate streams in 31 runs, mean absolute error 0.13 Mbit/s per stream, maximum 0.79 Mbit/s (1.0 % and 6.8 % of the predicted rate). For the two video conditions the prediction is a byte rate and the table counts complete frames.

All UEs are static at 10–50 m and are served at the same rate per symbol, so
the allocation is read here as one over rates; with unequal channels a proportional-fair metric weighs airtime, which was
not tested. The uplink is the bottleneck in every condition (four uplink slots against six with downlink data).

What the cell does, stated plainly:

1. **The scheduler divides the cell among streams, not among tenants.** The delivered rates are a weighted max–min
   allocation over the streams of the cell: every stream receives its offered rate or its weight's share of the saturation
   rate, whichever is smaller. A tenant's rate is the sum over its streams; nothing in the cell refers to a tenant or a
   slice.
2. **Without a priority there is no isolation.** A tenant that sends exactly what the model reserved for it receives 0.90 of
   it when the other tenant sends larger streams and 0.53 when the other tenant sends more streams (two against eight).
   With the paper's video sources the same condition leaves tenant A 0.08 of its reserved rate in complete frames (2.4
   Mbit/s per 30 Mbit/s stream).
3. **A priority weight protects a class, not a tenant, and it is a ratio, not a precedence.** With tenant A on 5QI 2 and
   tenant B on the default bearer (weights 60 against 10) A receives 1.00 of its reservation at 3 ms mean delay (video:
   29.9 of 30 Mbit/s per stream at 24 ms, the values of the paper's experiment), and B's excess is cut to what is left. With
   both tenants on 5QI 2 the result is that of no priority (0.53). With A on 5QI 3 and B on 5QI 4 (weights 70 against 50) A
   receives 0.69. From the validated rule, not simulated: A's two 30 Mbit/s streams on 5QI 2 stay whole against about 20
   backlogged default-bearer streams of other tenants, and against 3 further backlogged streams of its own class.
4. **Nothing limits a tenant to its reservation.** When the prioritised tenant doubles its rate, it receives all of it (2.00
   of its reservation) and the other tenant, which sends exactly what is reserved, receives 0.70 at 1.1 s mean delay. The
   module enforces no guaranteed and no maximum bit rate and has no admission control.
5. **In the uplink only GBR classes carry a weight.** A dedicated non-GBR bearer (5QI 6 or 7) is scheduled with the weight of
   the default bearer, because the module's uplink scheduler keeps one logical channel per group and all non-GBR bearers
   share a group with the default bearer. This is a property of the simulator.
6. **Latency-bounded class.** The four 2 Mbit/s streams of the delay-critical class (5QI 83) are delivered in full at 4–5 ms
   mean delay under a 200 Mbit/s overload — with their bearers and equally with every stream on the default bearer,
   because their rate is below an equal share. In this cell the delay of a stream follows from whether its rate fits its
   share: 3–5 ms when it does, 0.1–1.2 s when it does not. The run without priority costs the rate tenant (0.49), not the
   latency tenant.
7. **Fairness when capacity is short.** With all tenants offering their required rates the cell gives the tenants 0.48,
   0.97 and 0.73 of what they require (equal rate per stream: the tenant with many small streams is served, the tenant with
   few large streams is not); the model's max–min share is 0.71 each. GBR classes ordered like the rates give 0.67, 0.83,
   0.75 (predicted 0.67, 0.84, 0.75 before the run): the priority levels of 5QI 1–4 give weights 50–80, a ratio of 1.6, where
   the rates per stream differ by a factor of 2. With the sources shaped to the model's allocation every tenant receives 0.71 at 4 ms.

**Does the cell match the reserved shares of the model?** Only through the rate treatment at the sources. When every
tenant's sources are limited to its reserved rate and the reservations sum to at most the capacity value, every tenant
receives its reservation (three conditions, 1.00 and 0.71 as planned). The treatment inside the gNB gives no share: it is
a weight per stream of a GBR class. "Slice isolation" in the sense of the model — a tenant keeps its reserved rate whatever
the others send — is therefore not a property of the simulated cell; it is a property of admission and rate limiting at the
exposure interface, with the priority weight as a second line that protects a higher class against lower ones while the
higher class stays within its weighted share.

![Figure 2](figs/fig_tenants_radio.png)

**Figure 2** (`figs/fig_tenants_radio.pdf`) — Top: two tenants on one simulated cell, 60 Mbit/s reserved for each in the
model; delivered rate per tenant when tenant B exceeds its reservation (shaded: B offers 160 Mbit/s in eight streams) under
the bearer classes named below the bars. Bottom: capacity short (210 Mbit/s required on a cell that carries 161); delivered
share of each tenant's required rate. Means of two device drops. Takeaway: the cell follows the streams and their weights;
a tenant keeps its reservation only on a GBR class of its own or when the other tenant is limited at its sources, and the
model's fair shares are reached only by shaping the sources.

## 5. What the corpus and the model can express about slices

Read: the control-loop module (`network-control-loop@2026-11-11`), the extension modules, the 51 procedure models under
`Exposure/3GPP` and the 345 instance files of the corpus.

- *Present.* The control-loop module has optional leaves `snssai`, `sst`, `sd`, `requested-snssai`, `target-snssai`, `dnn`
  and `scope` on a loop segment, and `e2e-latency` and `service-bit-rate` on an intent link. S-NSSAI values occur in 7 of the
  51 procedure models (NSSF slice selection and NSSAI availability, NEF traffic influence and analytics exposure, SMF PDU
  session, NWDAF, EASDF), always the same value. The extension modules have placement leaves `tenant`, `slice`, `zone` and
  `trust-domain` on application, device and network nodes and ports, and the device layer a `tenant` leaf on a device; 3 of
  the 345 instance files use them (12 `tenant`, 9 `slice` values, in three LLM-drafted asset models).
- *Absent.* The two NSCE models of network slice adaptation carry no slice identifier; they describe the path VAL server →
  NSCE server → NEF and an effect segment core → RAN with generic link attributes. No instance states which tenant owns an
  intent (an intent link has no tenant or slice leaf; it could only be derived from the tenant leaf of its end points). No
  leaf holds a reserved share or an isolation level of a slice on a cell, a 5QI or priority of an intent, or a fairness
  policy; `e2e-latency` exists and is filled with one of two values (5 ms in 130 links, 0.5 ms in 2), which the pipeline
  reports and does not control. The radio-interface module has no slice attribute on a cell port.
- *Consequence.* The labels of this pilot (tenant of an intent, class, isolation level, reserved share) are inputs of the
  program and exist in no model instance; expressing them would need at least a tenant/slice reference and a class on the
  intent link and a share per slice on the cell port.

## 6. Boundary

Not modelled and not attempted: intents that arrive and depart; admission over time and the question whether to reserve
capacity for intents that have not arrived yet; re-allocation of shares between tenants when demand changes, and its cost;
partial rates and elastic demand (an intent is served at its required rate or not at all); a second max–min level
(ties are broken by served rate); weighted fairness; tenants with more than one class of isolation per asset; isolation
on wired assets and in the core; several cells with interference; a guaranteed bit rate or a reserved share enforced by
the cell (the simulator has neither, Section 4). The extension is, like the paper's program, one static instance per
decision: it answers "which assets, and who is served under a budget", not "how to allocate over time".
