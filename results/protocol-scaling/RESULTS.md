# Heterogeneity pilot — results (stage 1, no learning agent)

Problem definition and methods: `METHOD.md`. Per-run data: `runs_long.csv` (numeric, long format), `runs_long_text.csv`
(solver status, failure causes), `flows_long.csv` (per flow), `results/*.jsonl` (raw). All tables: `tables/`.
Run on 2026-11-13/14 on the shared workstation, one capped job at a time; wall times include the load of the other
experiments.

## 1. What was generated

* Catalogue: 107 real protocols (27 link/radio, 7 network, 5 transport, 18 messaging, 42 application, 8 tunnel; 103
  occur in valid stacks), 81 asset classes (7 relays, 10 network-layer devices, 56 gateways, 8 tunnel endpoints), 291
  concrete rewrite rules, 539 tunnel-free stacks. 38 protocol entries have a matching entry in the IANA / IEEE registry
  files (`tables/registry_check.md`).
* 143 cells x 30 instances = 4 290 instances, 22 380 flows (69 % with different source and destination stack). Every
  instance is feasible by construction check (exact per-flow dynamic programme). Mean 1.46 draws per emitted instance
  (2.2 at x = 2, 1.3 to 1.5 at x >= 4; maximum 11).
* Of the 960 cells of the full grid, 143 were run (list and what was dropped: `METHOD.md`, Section 6). Delay-budget
  level "1.2 x minimum delay" was replaced by "1.0 x minimum delay" after 15 cells because it did not bind (4 of 3 150
  flows); 47 planned cells with the loose budget were not run.
* Realised sizes are far below x^y: at x = 16, y = 5 an instance has 45 protocols in play (14 / 5 / 2 / 8 / 16 per
  layer) and 189 valid stacks (mean); the network, transport and messaging layers have only 7, 3 and 16 usable real
  protocols.
* Consistency: DP optimum = explicit enumeration for all 17 080 flows with <= 10^6 variants; proven exact optimum = DP
  cost for all 1 579 single-flow instances solved to optimality; no heuristic is cheaper than a proven optimum.

## 2. Scaling table (no delay budget; 30 instances per row)

"Variants" = number of distinct end-to-end asset chains of one flow (up to 3 assets per hop), median of log10.
"Path DP" = time to build the product graph and find the cheapest chain of one flow. "Exact" = CP-SAT design model,
60 s limit, 2 workers; time = median time to proven optimum with unproven runs counted as 60 s. "No sol." = no feasible
solution within 60 s or model above the 1 GB guard. Rule table = automatic local rules (METHOD.md, Section 5).

Centre catalogue, x = 8, y = 4:

| enc | F | z | n | variants log10 | path DP ms/flow | arcs in exact model | exact proven opt % | exact no sol. % | exact time s | rule table, 1 asset/hop % | rule table + chain + capacity rules % | greedy search % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 1 | 30 | 0.5 | 0.07 | 5 | 100 | 0 | 0.00 | 77 | 100 | 87 |
| 0 | 1 | 2 | 30 | 1.3 | 0.14 | 17 | 100 | 0 | 0.01 | 50 | 100 | 60 |
| 0 | 1 | 4 | 30 | 3.1 | 0.23 | 36 | 100 | 0 | 0.01 | 57 | 100 | 63 |
| 0 | 1 | 8 | 30 | 5.9 | 0.42 | 86 | 100 | 0 | 0.01 | 50 | 100 | 57 |
| 0 | 1 | 12 | 30 | 8.6 | 0.54 | 123 | 100 | 0 | 0.02 | 47 | 97 | 53 |
| 0 | 4 | 1 | 30 | 0.3 | 0.04 | 16 | 100 | 0 | 0.00 | 0 | 100 | 80 |
| 0 | 4 | 2 | 30 | 1.3 | 0.09 | 54 | 100 | 0 | 0.01 | 3 | 100 | 63 |
| 0 | 4 | 4 | 30 | 3.2 | 0.21 | 212 | 100 | 0 | 0.03 | 0 | 93 | 30 |
| 0 | 4 | 8 | 30 | 6.8 | 0.37 | 422 | 100 | 0 | 0.07 | 3 | 100 | 43 |
| 0 | 4 | 12 | 30 | 9.9 | 0.46 | 595 | 100 | 0 | 0.10 | 3 | 97 | 47 |
| 0 | 16 | 1 | 30 | 0.5 | 0.04 | 80 | 100 | 0 | 0.01 | 0 | 100 | 67 |
| 0 | 16 | 2 | 30 | 1.3 | 0.09 | 234 | 100 | 0 | 0.03 | 0 | 90 | 50 |
| 0 | 16 | 4 | 30 | 2.2 | 0.13 | 438 | 100 | 0 | 0.05 | 0 | 83 | 50 |
| 0 | 16 | 8 | 30 | 7.5 | 0.43 | 2448 | 97 | 0 | 0.54 | 0 | 77 | 27 |
| 0 | 16 | 12 | 30 | 9.2 | 0.57 | 2995 | 90 | 0 | 1.40 | 0 | 80 | 37 |
| 1 | 1 | 1 | 30 | 0.3 | 0.18 | 4 | 100 | 0 | 0.00 | 63 | 100 | 77 |
| 1 | 1 | 2 | 30 | 1.7 | 0.31 | 66 | 100 | 0 | 0.01 | 63 | 97 | 80 |
| 1 | 1 | 4 | 30 | 5.9 | 3.69 | 796 | 100 | 0 | 0.17 | 53 | 100 | 63 |
| 1 | 1 | 8 | 30 | 13.9 | 12.07 | 2888 | 100 | 0 | 1.22 | 33 | 93 | 30 |
| 1 | 1 | 12 | 30 | 22.7 | 17.65 | 5224 | 97 | 0 | 4.87 | 27 | 100 | 27 |
| 1 | 4 | 1 | 30 | 0.5 | 0.25 | 28 | 100 | 0 | 0.01 | 3 | 100 | 60 |
| 1 | 4 | 2 | 30 | 2.0 | 0.50 | 400 | 100 | 0 | 0.05 | 0 | 97 | 60 |
| 1 | 4 | 4 | 30 | 5.1 | 2.16 | 2545 | 100 | 0 | 1.72 | 3 | 97 | 37 |
| 1 | 4 | 8 | 30 | 12.8 | 8.68 | 10081 | 53 | 0 | 50.45 | 0 | 83 | 27 |
| 1 | 4 | 12 | 30 | 21.7 | 18.15 | 19676 | 30 | 7 | 60.00 | 3 | 87 | 20 |
| 1 | 16 | 1 | 30 | 0.5 | 0.20 | 128 | 100 | 0 | 0.01 | 0 | 100 | 53 |
| 1 | 16 | 2 | 30 | 2.3 | 1.26 | 2432 | 100 | 0 | 0.66 | 0 | 87 | 43 |
| 1 | 16 | 4 | 30 | 4.3 | 1.57 | 5235 | 63 | 0 | 4.56 | 0 | 73 | 40 |

Largest catalogue, x = 16, y = 5:

| enc | F | z | n | variants log10 | path DP ms/flow | arcs in exact model | exact proven opt % | exact no sol. % | exact time s | rule table, 1 asset/hop % | rule table + chain + capacity rules % | greedy search % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 1 | 30 | 0.5 | 0.05 | 6 | 100 | 0 | 0.00 | 50 | 100 | 83 |
| 0 | 1 | 4 | 30 | 4.4 | 0.41 | 94 | 100 | 0 | 0.02 | 33 | 97 | 47 |
| 0 | 1 | 12 | 30 | 12.5 | 1.29 | 308 | 100 | 0 | 0.05 | 20 | 63 | 27 |
| 0 | 4 | 1 | 30 | 0.5 | 0.06 | 28 | 100 | 0 | 0.00 | 0 | 100 | 63 |
| 0 | 4 | 4 | 30 | 4.2 | 0.50 | 414 | 100 | 0 | 0.07 | 0 | 70 | 13 |
| 0 | 4 | 12 | 30 | 11.7 | 1.16 | 1434 | 97 | 0 | 0.28 | 7 | 53 | 27 |
| 0 | 16 | 1 | 30 | 0.3 | 0.07 | 89 | 100 | 0 | 0.01 | 0 | 100 | 40 |
| 0 | 16 | 4 | 30 | 3.4 | 0.41 | 1038 | 93 | 0 | 0.17 | 0 | 57 | 17 |
| 0 | 16 | 8 | 30 | 7.7 | 0.95 | 3550 | 90 | 0 | 1.61 | 0 | 53 | 27 |
| 0 | 16 | 12 | 30 | 13.2 | 1.78 | 7310 | 53 | 0 | 55.47 | 0 | 50 | 13 |
| 1 | 1 | 4 | 30 | 5.7 | 6.12 | 892 | 100 | 0 | 0.14 | 27 | 90 | 37 |
| 1 | 1 | 12 | 30 | 18.9 | 49.19 | 6884 | 90 | 0 | 8.82 | 17 | 63 | 17 |
| 1 | 4 | 4 | 30 | 6.2 | 7.63 | 4204 | 93 | 0 | 1.13 | 0 | 60 | 13 |

All rows (z = 2 and 8, budget levels, depth 2): `tables/compact_centre.md`, `tables/compact_large.md`,
`tables/scaling_centre.md`, `tables/scaling_large.md`.

## 3. Figures

* `figs/fig_time_success_vs_z.pdf|png` — x = 8, y = 4, no budget; columns 1, 4, 16 flows; top: median time (path DP
  per flow; exact solver to proven optimum, unproven = 60 s; rule table with chain and capacity rules; greedy search);
  bottom: success rate (exact solver: share proven optimal within 60 s); solid = no encapsulation, dashed =
  encapsulation depth 1.
* `figs/fig_rule_lines_vs_x.pdf|png` — z = 4, F = 4, no encapsulation; left: rule lines applicable in an instance
  (mean); right: distinct rule lines fired over the 30 instances of a cell; one curve per y.
* `figs/fig_variants_vs_dp_time.pdf|png` — all 22 380 flows: number of variants against path-DP time, and against
  explicit enumeration time for flows with <= 10^6 variants.

## 4. Findings per axis

**Hops z.**
* The number of variants grows exponentially in z: factor 5.8 per hop (x = 8, y = 4), 9.4 (x = 16, y = 5), 34 and 27
  with encapsulation (`tables/fits.md`); maximum 10^28.6 variants for one flow. With one asset per hop the factor is 1.1.
  Supports the counting part of H-count, with a base of 6 to 34 instead of x·y (32, 80) or x^y (4 096, 10^6).
* Path DP time grows as z^1.1 to z^1.2 (no encapsulation), z^1.7 to z^1.8 (encapsulation depth 1) and z^2.1 (depth 2); median 3.7 ms and maximum 1.7 s for the 656
  flows with >= 10^15 variants. Explicit enumeration takes 0.31 s (median) at 10^5 to 10^6 variants, where the DP takes
  0.4 ms. Supports H-local: counting is exponential, finding one cheapest chain is not.
* Exact design without encapsulation, centre catalogue: proven optimal in 100 / 100 / 100 / 98 / 97 % of the instances at
  z = 1 / 2 / 4 / 8 / 12 (n = 270 each, F and budget pooled; `tables/axis_z.md`). Largest catalogue, F = 16: 100 / 100 /
  93 / 90 / 53 %. With encapsulation, F = 4: 100 / 100 / 100 / 53 / 30 %. Hops degrade the exact solver only together
  with many flows on the largest catalogue or with encapsulation; the model size (arcs) grows about linearly in z.
* Rule table with chain and capacity rules: 100 / 93 / 97 / 80 / 63 % at z = 1 / 2 / 4 / 8 / 12 for one flow on the
  largest catalogue, 100 / 100 / 100 / 100 / 97 % on the centre catalogue. Local rules lose with hops when the protocol
  variety is large (dead ends: a local choice leads to a stack from which no chain of up to 3 assets continues).

**Protocols per layer x** (z = 4, F = 4, no budget, no encapsulation; n = 120 per x; `tables/axis_x.md`, `tables/xy_grid.md`).
* Path DP: 0.06–0.08 ms per flow at x = 2, 0.28–0.50 ms at x = 16. Variants per hop: 1.4–1.7 at x = 2, 3.9–4.9 at x = 16.
  Exact solver: 100 % proven optimal at every x, median <= 0.05 s. No exponential effect of x on DP or exact search.
* Rule lines applicable in an instance: 2.6–3.8 at x = 2, 6.3–9.2 at x = 4, 17–36 at x = 8, 52–121 at x = 16 (growth
  about x^1.4 to x^1.7). Distinct lines fired over 30 instances: 15–29 at x = 2, 72–124 at x = 16; distinct chain rules:
  3–17 at x = 2, 40–100 at x = 16. Success of the rule table with chain and capacity rules: 100 / 100 / 92 / 77 % at
  x = 2 / 4 / 8 / 16; greedy search 91 / 73 / 52 / 22 %. Supports H-count for rule tables (lines needed and failure
  rate grow with x), not for exact or DP methods.

**Layers y** (same cells; n = 120 per y; `tables/axis_y.md`).
* Valid stacks at x = 16: 68 / 123 / 153 / 189 for y = 2 / 3 / 4 / 5. Variants per hop 4.9 / 3.9 / 4.4 / 4.2; path DP 0.3–0.5 ms;
  exact solver 100 % proven optimal at every y. y does not act as an exponent in any measured quantity.
* Rule table with chain and capacity rules: 95 / 94 / 91 / 88 % (95 % intervals overlap). Rule lines applicable are
  highest at y = 2 (121 at x = 16 against 52–55 at y = 3 to 5), because a table that does not model the middle layers
  must list a relay per application protocol. Over all runs without encapsulation the distinct chain rules fired were
  52 / 200 / 350 / 765 at y = 2 / 3 / 4 / 5 (240 / 240 / 1 530 / 810 instances), not saturated. H-count is not supported
  for y, except for the number of chain rules a rule table accumulates.

**Flows F** (centre, no encapsulation, z and budget pooled; n = 450 per F; `tables/axis_F.md`).
* Exact solver proven optimal: 100 / 100 / 97 % at F = 1 / 4 / 16; median time 0.01 / 0.01 / 0.03 s.
* Cost of planning every flow alone by DP and pooling the copies: 1.015 x the proven optimum (mean over 2 573
  multi-flow instances with proven optimum; 76 % exactly optimal, 95th percentile 1.083, maximum 1.94); flow-by-flow DP
  with marginal costs: 1.011 (81 % optimal, 95th percentile 1.068, maximum 1.53). Sharing between flows changes the
  cost by about 1–2 % on average.
* Rule table with chain and capacity rules: 91 / 86 / 75 %; with chain rules but without the capacity rule 85 / 6 / 0 %
  (flow rates are 20–60 % of the flow's bottleneck capacity, so shared assets overload).
* Supports H-local's condition "design with shared assets" only for the proof effort of the exact solver at
  F = 16 and z >= 8; the cost effect of joint design is small.

**Delay budget** (`tables/axis_budget.md`, `tables/budget_binding.md`).
* Budget 1.2 x minimum delay: the cheapest chain violates it for 0.1 % of 3 150 flows; no measurable effect.
* Budget 1.0 x minimum delay: violated by the cheapest chain for 28.9 % of 7 980 flows (36 % of the instances have at
  least one such flow); those flows cost 2.16 x more.
* Budget-constrained DP: Pareto labels per node median 1, 95th percentile 7, maximum 20; time 1.5 x the unconstrained
  DP; exponent over z 1.4 to 1.5 without and 2.6 with encapsulation. Exact solver (centre, no encapsulation): 99 / 98 / 100 % proven optimal for budget none /
  1.2 / 1.0. H-local's condition "end-to-end budgets make hops matter exponentially" is not observed at these
  sizes.
* Rule table with chain and capacity rules: 94 / 93 / 64 % (centre, no encapsulation); with encapsulation and the tight
  budget, one flow: 93 / 67 / 47 / 33 / 20 % at z = 1 / 2 / 4 / 8 / 12. The rules do not reason about delay; budget
  violations account for 30 % of the instances in the tight-budget cells (`tables/failure_causes.md`).
* With encapsulation and the tight budget the exact solver returns no feasible solution within 60 s in 7 of 30
  instances at F = 4, z = 8, and in 3 of 30 at x = 16, y = 5, F = 16, z = 8 and z = 12 (no encapsulation).

**Encapsulation** (`tables/axis_enc_F1.md`, `tables/axis_enc_F4.md`).
* One flow, centre catalogue, z = 12, nesting depth 0 / 1 / 2: product-graph states 66 / 1 709 / 10 790; path DP
  0.54 / 17.7 / 235 ms; exact solver proven optimal 100 / 97 / 47 % (depth 2: 20 % feasible only, 33 % model above the
  memory guard) — on single-flow instances that the DP solves exactly.
* Four flows, depth 1: exact solver proven optimal 100 % up to z = 4, 53 % at z = 8, 30 % at z = 12; 16 flows: 63 % at
  z = 4.
* Rule table with chain and capacity rules: 98 % without and 93 % with encapsulation at F = 4.
* Supports H-local's condition "encapsulation nesting": the state space, the DP time and the exact model grow
  by a factor of 6 to 33 per nesting level; the DP stays polynomial in the number of states, the generic
  exact model does not finish.

**Summary.** H-local is supported for path finding on every axis (x, y, z, F, budget, encapsulation): DP cost is
polynomial in z, with fitted exponents between 1.1 and 2.6. H-count is supported for (i) the number of variants (exponential in z), (ii) explicit
enumeration, (iii) rule tables: rule lines grow with x, single-asset rules solve 20 % of all instances, and even with
chain and capacity rules the success falls with x, z, F and tight budgets (81 % over all 4 290 instances), (iv) the
generic exact model under encapsulation or with 16 flows on the largest catalogue. H-count is not supported for y, and
not for the claim that exact methods break down in general: without encapsulation the exact solver proved the optimum
in 2 779 of 2 820 instances. Of H-local's four conditions, encapsulation nesting (d) is confirmed, shared design
and several flows (b, c) only at F = 16 with z >= 8, the budget condition (a) is not.

## 5. Regime where exact search and local rules both break

* Exact solver not proven optimal within 60 s: 138 of 4 290 instances (97 of them with encapsulation). Rule table with
  chain and capacity rules fails on 66 of these 138. Cells (`tables/hard_regime.md`; n = 30 each): x = 16, y = 5, F = 16,
  z = 12 without encapsulation (14 not proven, 11 with rule-table failure); encapsulation, F = 16, z = 4 (11, 8);
  encapsulation, tight budget, F = 4, z = 8 (8, 8); x = 16, y = 5, F = 16, tight budget, z = 8 and 12 (3 and 5, all
  with rule-table failure); encapsulation, F = 4, z = 12 (21, 4); nesting depth 2, F = 1, z = 8 and 12 (15 and 16, 3 and 4).
* In all 138 instances the flow-by-flow DP returns a feasible design; it is at least as cheap as the exact incumbent
  in 85 and cheaper (or the only solution) in 53. Its distance to the optimum is unknown there: the solver's bound is
  29 % below the incumbent on average.
* A regime in which every method fails was not found. The regime in which the exact solver and the local rules fail
  and only DP-based planning remains is: many flows (16) with many hops (>= 8) on the largest catalogue, or
  encapsulation with >= 4 flows and >= 8 hops, or encapsulation with a tight delay budget.

Stage-2 sketch (not started):
1. Instances from that regime only (x = 16, y = 5 or encapsulation; F >= 16; z >= 8; tight budget), a few hundred, new seeds.
2. Reference first: tighter lower bounds and better incumbents (longer limits, warm start from the DP design, a
   path-based formulation with column generation), because the headroom over flow-by-flow DP is unknown there and is
   1.1 % on average where the optimum is known.
3. Baselines to beat: flow-by-flow DP with marginal costs and its order/restart variants, not the rule table.
4. Policy: chooses, per flow or per junction, among DP-generated candidate chains given the current loads (state =
   product graph with loads); evaluation on protocol samples and catalogues not seen in training, since rule lines do
   not transfer between samples.
5. Decision rule before any training: proceed only if step 2 shows a gap above a few percent.

## 6. Prior work on path computation with adaptation and encapsulation

Bibliographic data checked against Crossref on 2026-11-13; "abstract read" = abstract retrieved from OpenAlex; the
other content notes are from memory and were not re-read.

* Kuipers, Dijkstra. Path selection in multi-layer networks. Computer Communications 32(1), 2009, 78–85.
  doi:10.1016/j.comcom.2008.09.026. (Content not re-read.)
* Lamali, Pouyllau, Barth. Path computation in multi-layer multi-domain networks: a language theoretic approach.
  Computer Communications 36(5), 2013, 589–599. doi:10.1016/j.comcom.2012.11.009. (Content not re-read; conference
  version in LNCS 2012, pp. 421–433, doi:10.1007/978-3-642-30045-5_32.)
* Lamali, Fergani, Cohen, Pouyllau. Path computation in multi-layer networks: complexity and algorithms. IEEE INFOCOM
  2016. doi:10.1109/infocom.2016.7524550. (Abstract read.)
* Lamali, Fergani, Cohen. Algorithmic and complexity aspects of path computation in multi-layer networks. IEEE/ACM
  Transactions on Networking 26(6), 2018, 2787–2800. doi:10.1109/tnet.2018.2878103. (Abstract read: polynomial
  algorithm without bandwidth constraint; NP-hard with a bandwidth or other quality-of-service constraint, even with
  two protocols. This is the same split as observed here between the path DP and the capacitated design.)
* Lamali, Lassourreuille, Kunne, Cohen. A stack-vector routing protocol for automatic tunneling. IEEE INFOCOM 2019,
  1675–1683. doi:10.1109/infocom.2019.8737536. (Abstract read.)
* Mouhoub, Lamali, Magoni. A highly parallelizable algorithm for routing with automatic tunneling. IFIP Networking
  2022. doi:10.23919/ifipnetworking55013.2022.9829784. (Title and venue only.)
* Iqbal, van der Ham, Kuipers. Technology-aware multi-domain multi-layer routing. Computer Communications 62, 2015,
  85–96. doi:10.1016/j.comcom.2015.01.010. (Content not re-read.)
* Dijkstra, Andree, Koymans, van der Ham, Grosso, de Laat. A multi-layer network model based on ITU-T G.805. Computer
  Networks 52, 2008, 1927–1937. doi:10.1016/j.comnet.2008.02.013. (Content not re-read.)
* Dijkstra, van der Ham, Grosso, de Laat. A path finding implementation for multi-layer networks. Future Generation
  Computer Systems 25, 2009, 142–146. doi:10.1016/j.future.2008.07.002. (Content not re-read.)
* Bouajjani, Esparza, Maler. Reachability analysis of pushdown automata: application to model-checking. LNCS 1997,
  135–150. doi:10.1007/3-540-63141-0_10. (Background for stack rewriting systems; content not re-read.)
* Magnanti, Wong. Network design and transportation planning: models and algorithms. Transportation Science 18(1),
  1984, 1–55. doi:10.1287/trsc.18.1.1. (Background for fixed-charge design; content not re-read.)
* Not verified (look-up failed, from memory only): Irnich, Desaulniers, "Shortest path problems with resource
  constraints" (2005); Hassin, "Approximation schemes for the restricted shortest path problem" (1992).

## 7. Runtime and limits

* Capped jobs: 3.42 h wall time in total (23:06 to 03:10), of which 3.12 h inside CP-SAT; 17 gate checks found the
  slice above 6.6 GB and waited. No job was killed by the memory cap; 18 instances were not given to CP-SAT because
  the model exceeded the 50 000-arc guard.
* Times were measured while other experiments ran on the machine; they are not idle-machine timings.
* The rule table and the greedy search are automatic constructions (METHOD.md, Section 5), not tables written by an
  expert; their success rates depend on these definitions. The capacity failures of the rule table without capacity
  rule depend on the load setting (flow rate = 20–60 % of the flow's bottleneck capacity).
* Costs, capacities, delays and interface sets of the asset classes are assumptions; the delay-budget result depends
  on them (with these delays a 20 % slack never binds).
* Only x = 8, y = 4 and x = 16, y = 5 have hop sweeps; the x–y grid was run at z = 4 only.
* Not modelled: MTU / encapsulation overhead budgets, security layers, link data rates other than asset capacities,
  routing choice between zones, bin-packing of flows onto individual copies (capacity is pooled per class and junction).

## 8. Follow-up: headroom over the flow-by-flow DP design (2026-11-14, 03:22–09:03)

Method: `METHOD.md`, Section 9. Data: `results/headroom.jsonl`, `headroom_long.csv`; tables: `tables/headroom.md`,
`tables/headroom_cells_multiflow.md`. Instances: the 138 not proven optimal in the sweep.

**What was run (n).**
* Solver-free bounds LB1, LB2: all 138.
* Single-flow instances (41): closed by LB1 without any solver; the per-flow DP is exact there.
* Path-based formulation (column generation LP bound, integer programme over the generated columns): 95 of the 97
  multi-flow instances (all 56 of subset A, 39 of 41 of subset B; 2 not reached before the stop). Column generation
  priced out all columns in 65 of the 98 runs (3 single-flow runs included); otherwise the Lagrangian bound is used.
* CP-SAT arc model warm-started with the flow-by-flow DP design, 300 s: all 56 multi-flow instances of subset A
  (rule table also fails): 20 proven optimal, 34 feasible at the limit, 1 above the 50 000-arc guard, 1 killed by the
  1 GB memory cap. Subset B: no warm-started run (stop at 09:05).

**Closed instances.** 66 of 138: the 41 single-flow instances, and 25 of the 97 multi-flow instances (19 by the bound of
the warm-started CP-SAT run, 6 by the path LP bound). On the 25 closed multi-flow instances the flow-by-flow DP is
optimal in 9; DP / optimum: median 1.005, 95th percentile 1.064, maximum 1.087.

**Multi-flow instances per regime cell** (DP = flow-by-flow DP; three numbers = median / 95th percentile / maximum):

| x | y | enc | budget | F | z | n | path run | warm run | closed | DP / best incumbent | DP / best proven lower bound | DP > 1.03 x best incumbent |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 8 | 4 | 0 | 0 | 16 | 8 | 1 | 1 | 0 | 0 | 1.083 / 1.083 / 1.083 | 1.099 / 1.099 / 1.099 | 1 |
| 8 | 4 | 0 | 0 | 16 | 12 | 3 | 3 | 2 | 0 | 1.025 / 1.088 / 1.095 | 1.065 / 1.153 / 1.163 | 1 |
| 8 | 4 | 0 | 1 | 16 | 8 | 3 | 3 | 3 | 1 | 1.072 / 1.085 / 1.087 | 1.087 / 1.102 / 1.104 | 3 |
| 8 | 4 | 0 | 1 | 16 | 12 | 4 | 4 | 2 | 1 | 1.023 / 1.081 / 1.091 | 1.050 / 1.149 / 1.163 | 1 |
| 8 | 4 | 0 | 2 | 16 | 8 | 1 | 1 | 1 | 1 | 1.007 / 1.007 / 1.007 | 1.007 / 1.007 / 1.007 | 0 |
| 8 | 4 | 0 | 2 | 16 | 12 | 1 | 1 | 1 | 0 | 1.007 / 1.007 / 1.007 | 1.016 / 1.016 / 1.016 | 0 |
| 8 | 4 | 1 | 0 | 4 | 8 | 14 | 13 | 2 | 2 | 1.030 / 1.248 / 1.347 | 1.125 / 1.308 / 1.453 | 7 |
| 8 | 4 | 1 | 0 | 4 | 12 | 21 | 20 | 4 | 0 | 1.018 / 1.048 / 1.082 | 1.080 / 1.331 / 1.775 | 6 |
| 8 | 4 | 1 | 0 | 16 | 4 | 11 | 11 | 8 | 0 | 1.073 / 1.137 / 1.146 | 1.117 / 1.176 / 1.179 | 7 |
| 8 | 4 | 1 | 2 | 4 | 8 | 8 | 8 | 8 | 5 | 1.002 / 1.048 / 1.051 | 1.026 / 1.071 / 1.081 | 2 |
| 16 | 5 | 0 | 0 | 4 | 12 | 1 | 1 | 1 | 0 | 1.012 / 1.012 / 1.012 | 1.076 / 1.076 / 1.076 | 0 |
| 16 | 5 | 0 | 0 | 16 | 4 | 2 | 2 | 1 | 1 | 1.035 / 1.063 / 1.067 | 1.088 / 1.106 / 1.109 | 1 |
| 16 | 5 | 0 | 0 | 16 | 8 | 3 | 3 | 3 | 0 | 1.021 / 1.035 / 1.036 | 1.073 / 1.076 / 1.077 | 1 |
| 16 | 5 | 0 | 0 | 16 | 12 | 14 | 14 | 11 | 5 | 1.009 / 1.041 / 1.048 | 1.020 / 1.067 / 1.071 | 2 |
| 16 | 5 | 0 | 2 | 16 | 8 | 3 | 3 | 3 | 3 | 1.010 / 1.012 / 1.012 | 1.010 / 1.012 / 1.012 | 0 |
| 16 | 5 | 0 | 2 | 16 | 12 | 5 | 5 | 5 | 4 | 1.006 / 1.009 / 1.009 | 1.006 / 1.009 / 1.009 | 0 |
| 16 | 5 | 1 | 0 | 4 | 4 | 2 | 2 | 1 | 2 | 1.000 / 1.000 / 1.000 | 1.000 / 1.000 / 1.000 | 0 |
| all multi-flow | | | | | | 97 | 95 | 56 | 25 | 1.017 / 1.095 / 1.347 | 1.066 / 1.226 / 1.775 | 32 |

"DP / best incumbent" is a lower bound on the DP's true ratio to the optimum, "DP / best proven lower bound" an upper
bound. Subset A (56 multi-flow): 22 closed, DP / best incumbent 1.015 / 1.095 / 1.146, DP / best lower bound 1.049 /
1.190 / 1.331. Subset B (41 multi-flow, no warm-started run): 3 closed, 1.018 / 1.095 / 1.347 and 1.080 / 1.229 / 1.775.

**Bounds.** Ratio of each bound to the best incumbent (median): LB1 0.494 (n = 138), LB2 0.856 (138), path LP 0.961
(98), CP-SAT 60 s without hint 0.814 (103), CP-SAT 300 s warm-started 0.950 (54). The best lower bound comes from the
path LP in 65 instances, LB1 in 41, the warm-started run in 23, the 60 s run in 5, LB2 in 4. The best incumbent is the
flow-by-flow DP in 63 instances (41 of them single-flow), the 60 s exact run in 34, the path integer programme in
33, the warm-started run in 6, the independent DP in 2. The path integer programme is cheaper than the flow-by-flow DP
in 69 of 98 runs, the warm-started CP-SAT run in 45 of 56.

**Conclusion.** Yes. The observed gap of the flow-by-flow DP is above 3 % in 32 of the 97 multi-flow instances (above
5 % in 21, above 10 % in 4; maximum 34.7 %). Where: encapsulation with 16 flows at z = 4 (median 7.3 %, 7 of 11
instances above 3 %), encapsulation with 4 flows at z = 8 (median 3.0 %, maximum 34.7 %, 7 of 14) and z = 12 (median
1.8 %, 6 of 21), and 16 flows at z = 8 and 12 on the centre catalogue without or with the loose budget (2.3 to 8.3 %,
6 of 11). It is at most 1.2 % in the tight-budget cells of the largest catalogue (7 of 8 closed) and has median 0.9 %
(maximum 4.8 %) at x = 16, y = 5, F = 16, z = 12. Proven on closed instances: up to 8.7 %. The provable gap (against the
best lower bound) is at most 3 % for 31 of the 97 multi-flow instances and above 10 % for 27; for those the true
headroom lies between the two columns of the table. The stage-1 statement "flow-by-flow DP is 1.1 % above the optimum
on average" holds for the instances with a proven optimum in the sweep and does not carry over to this regime.

**Limits of the follow-up.** Subset B has no warm-started runs and 2 of its multi-flow instances have no path run
(stop at 09:05). The path LP bound is a relaxation; no branch-and-price was implemented, so 72 multi-flow instances
remain open. Incumbents of the first 51 path runs come from HiGHS, the others from CP-SAT (40 s). Job wall time
5.5 h (3.6 h in warm-started CP-SAT); 7 gate checks found the slice above 6.6 GB; one HiGHS run ignored its time limit and was stopped by hand after 20 minutes;
the pool `hetero` has been empty since 09:03.
