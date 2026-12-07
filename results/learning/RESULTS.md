# Learning component — results

Compact, paper-ready results of the learning component. Method names, test sets and tiers as in `METHOD.md`; every number is
measured (test sets evaluated once per method, all choices made on validation data); details, checks and limitations are in
`METHOD.md`.

*Cost* is one metric throughout: the total cost of a method's solutions divided by the total cost of the best known solutions
of the same instances, taken over the instances that every row of the comparison with a success of at least 0.9 solves (in
every seed); the size of this common subset is given in each note, and rows below 0.9 have no cost entry. *Best known* is the
cheapest verified solution of any method (at base scale the Exact solver may remove pre-existing infrastructure, as every
method may). The Exact solver *proves* a solution only *within its candidate set*: it searches a bounded set of candidate
assets and enforces the rate condition by cuts derived from the environment's check, and such a cut can exclude a valid
topology; for 8 of the 266 scale-up test instances with such a proof another method found a solution that is up to 5 %
cheaper (none at base scale). *Times and results within a wall-clock budget* were measured on an idle workstation (Intel Core i7-9750H, 6 cores / 12 threads, 16 GB RAM), one job at a time. "Within
20 s" means: a verified solution is available within 20 s of wall-clock from the request, with model construction (at most
1.3 s) and seed included.

## Table 1 — Main comparison at base scale (2–12 end devices, 20 device slots)

<!-- table:base_main -->
| Method | Seeds | Success, in-distribution | Success, unseen procedure family | Success, unseen layouts | Success, real scenarios | Total cost / best known |
|---|---|---|---|---|---|---|
| Rule table | 1 | 0.59 [0.51, 0.67] | 0.50 [0.42, 0.58] | 0.33 [0.25, 0.40] | 1.00 [1.00, 1.00] | — |
| Catalogue search | 1 | 0.69 [0.62, 0.77] | 0.53 [0.45, 0.61] | 0.50 [0.42, 0.58] | 1.00 [1.00, 1.00] | — |
| Rule table + capacity rule + authored fixes | 1 | 0.99 [0.97, 1.00] | 0.99 [0.98, 1.00] | 0.97 [0.95, 0.99] | 1.00 [1.00, 1.00] | ×1.46 |
| Exact solver (20 s) | 1 | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | ×1.00 |
| RL agent | 5 | 0.99 [0.98, 1.00] | (0.99 [0.98, 1.00])† | (0.98 [0.97, 0.99])† | 1.00 [1.00, 1.00] | ×1.47 |
| RL agent (pool-trained) | 5 | 0.91 [0.88, 0.94] | 0.80 [0.75, 0.85] | 0.82 [0.76, 0.87] | 0.95 [0.80, 1.00] | ×1.47 |
| RL agent, up to three rollouts | 5 | 1.00 [0.99, 1.00] | (1.00 [0.99, 1.00])† | (1.00 [1.00, 1.00])† | 1.00 [1.00, 1.00] | ×1.47 |
| RL agent (pool-trained), up to three rollouts | 5 | 0.98 [0.96, 0.99] | 0.96 [0.94, 0.98] | 0.96 [0.94, 0.97] | 1.00 [1.00, 1.00] | ×1.47 |
<!-- /table -->

**Takeaway.** At base scale the RL agent solves 0.99 of the in-distribution instances with one rollout — as many as the Exact
solver (1.00) and as the Rule table after the capacity rule and four authored lines (0.99) — whereas on the two unseen test
sets the pool-trained agent reaches 0.80–0.82 with one rollout and 0.96 with up to three, below the authored Rule table
(0.97–0.99) and the solver (1.00); in total cost the agent (×1.47) has no advantage over the authored Rule table (×1.46).

*n = 150 instances per generated test set, 4 real scenarios; RL agent rows 5 seeds, other rows one run; brackets = 95 %
bootstrap CI. † The agent trained on the in-distribution training set shares instances with the two unseen test sets
(not held out); the pool-trained agent shares none. "Up to three rollouts": the deterministic rollout and, if the
environment's check fails, up to two sampled rollouts; decision time = all rollouts made. "Rule table + capacity rule +
authored fixes": Table 5. Paired exact McNemar tests on per-instance success (one test per agent seed, largest p, Holm per
test set): RL agent vs Rule table and vs Catalogue search p < 0.001 on every generated set; vs the authored Rule table p = 1.00
in-distribution, p < 0.001 and p = 0.012 on the unseen sets (pool-trained agent, in the Rule table's favour); vs Exact solver
p = 1.00 in-distribution and p < 0.001 on the unseen sets; one rollout vs up to three (pool-trained) p ≤ 0.002. Cost on
the in-distribution set, over the 145 instances that the authored Rule table, the Exact solver and all five seeds of the RL
agent solve (pool-trained rows: the 121 instances that all five pool-trained seeds solve as well); decision times: the
decision-time table. Test sets: *unseen procedure family* = the instances whose reference solution needs an on-demand QoS
procedure (demand above what is delivered without one), a property flagged by post-processing of the reference solution; the
pool contains none of them, and the agent does not select the procedure. *Unseen layouts* = the instances with 9–12 end
devices; the pool has at most 8. Real scenarios: the pool-trained agent fails one scenario in one of five seeds.*

## Table 2 — Ablation at base scale (one component removed)

<!-- table:base_ablation -->
| Configuration | Seeds | Success, in-distribution | Change vs RL agent | Success, real scenarios | Total cost / best known |
|---|---|---|---|---|---|
| RL agent | 5 | 0.99 [0.98, 1.00] | — | 1.00 | ×1.44 |
| w/o pre-training | 5 | 0.43 [0.30, 0.56] | -0.56 (p = 0.0036) | 0.55 | — |
| w/o RL fine-tuning | 5 | 0.89 [0.86, 0.92] | -0.09 (p = 0.0018) | 1.00 | — |
| w/o dense reward | 5 | 0.97 [0.96, 0.99] | -0.01 (p = 0.13) | 1.00 | ×1.45 |
| w/o capacity post-processing | 5 | 0.84 [0.81, 0.86] | -0.15 (p = 2.6e-08) | 1.00 | — |
| w/o action mask | 5 | 0.95 [0.93, 0.97] | -0.04 (p = 0.0088) | 1.00 | ×1.44 |
| w/o ontology | 5 | 0.12 [0.09, 0.16] | -0.87 (p = 4.2e-07) | 0.00 | — |
| flat policy | 5 | 0.85 [0.83, 0.88] | -0.13 (p = 2.6e-08) | 1.00 | — |
<!-- /table -->

**Takeaway.** Without the solver-guided pre-training the agent solves 0.43 instead of 0.99 of the in-distribution instances and
without the ontology constraints only 0.12 of its topologies are valid; the capacity post-processing (0.84 without), the
attention policy (0.85 with a flat policy) and the RL fine-tuning (0.89 without) add 15, 13 and 9 points and the action mask
4 points (0.95 without), while the dense reward terms make no significant difference once the policy is pre-trained (0.97
with the terminal reward only, p = 0.13).

*In-distribution test set, n = 150; 5 seeds for every row; brackets = 95 % bootstrap CI; Welch test on per-seed means against
the RL agent, Holm over the seven comparisons (p ≤ 0.009 for every row except "w/o dense reward"); success always under the
full criterion; cost over the 134 instances that every seed of the three rows with a success of at least 0.9 solves. "w/o dense reward": RL
fine-tuning with the terminal reward only (completion bonus minus cost). "w/o capacity post-processing": success check and
reward during training use connectivity only; its topologies connect every intent (0.99–1.00) but 15–17 % of them miss a
required rate. "w/o ontology": the topologies fulfil the intents when the axioms are ignored (0.99–1.00) but violate 3.7–6.2
axioms each. "w/o action mask": 2.8–5.7 invalid actions per episode on average, concentrated in the failed episodes (none in
93 % of the episodes). "w/o pre-training": per seed 0.42, 0.23, 0.49, 0.64, 0.36. "w/o RL fine-tuning" on the unseen test
sets: 0.58 / 0.58 instead of 0.80 / 0.82; on the full validation set (460 instances, 5 seeds) 0.909 ± 0.018 → 0.986 ± 0.006,
paired over seeds p = 0.0005.*

## Table 3 — Scale-up: success, cost and time to a verified solution per tier

<!-- table:scale_table -->
| Method | Seeds (base / other tiers) | base (2-12 end devices) | medium (10-20 end devices) | large (21-40 end devices) | x-large (50-80 end devices) |
|---|---|---|---|---|---|
| Rule table | 1 / 1 | 0.59 · — | 0.73 · — | 0.54 · — | 0.17 · — |
| Rule table + capacity rule | 1 / 1 | 0.65 · — | 1.00 · ×1.10 | 1.00 · ×1.23 | 1.00 · ×1.27 |
| Rule table + capacity rule + authored fixes | 1 / 1 | 0.99 · ×1.46 | 1.00 · ×1.10 | 1.00 · ×1.23 | 1.00 · ×1.27 |
| Catalogue search | 1 / 1 | 0.69 · — | 0.54 · — | 0.08 · — | 0.00 · — |
| Exact solver (20 s) | 1 / 1 | 1.00 · ×1.00 | 1.00 · ×1.00 | 1.00 · ×1.00 | 0.98 · ×2.66 |
| Exact solver seeded by the Rule table + capacity rule (20 s) | 1 / 1 | 1.00 · ×1.00 | 1.00 · ×1.00 | 1.00 · ×1.00 | 1.00 · ×1.17 |
| RL agent | 5 / 3 | 0.99 · ×1.47 | 0.93 · ×1.24 | 0.84 · — | 0.61 · — |
| RL agent, up to three rollouts | 5 / 3 | 1.00 · ×1.47 | 1.00 · ×1.24 | 0.96 · ×1.44 | 0.91 · ×1.56 |
| RL agent + construction rules in the mask | — / 3 | — | 0.97 · ×1.19 | 0.90 · ×1.28 | 0.64 · — |
| w/o RL fine-tuning | 5 / 3 | 0.89 · — | 0.79 · — | 0.37 · — | 0.08 · — |
| RL agent trained at base scale only | — / 3 | — | 0.00 · — | 0.00 · — | 0.00 · — |
<!-- /table -->

**Takeaway.** At the medium, large and x-large tiers the RL agent — pre-trained on solver solutions, fine-tuned by RL and
acting under the ontology mask only, as at base scale — solves 0.93 / 0.84 / 0.61 of the test instances with one rollout and
1.00 / 0.96 / 0.91 with up to three (×1.24 / ×1.44 / ×1.56 of the best known cost); a Rule table with one capacity rule
solves every instance at ×1.10 / ×1.23 / ×1.27 within 1–61 ms (median); the Exact solver solves 1.00 / 1.00 / 0.98 within
20 s and needs 0.9–8.4 s (median) for a first solution unless it is seeded by that Rule table (1.00 on every tier at ×1.00 /
×1.00 / ×1.17 within 20 s).

*Cells: success · total cost / best known on the common subset (145 / 92 / 96 / 48 instances at base / medium / large /
x-large: those solved by every row with a success of at least 0.9 at that tier, in every seed); "—" = no cost entry (success
below 0.9). Decision times are in the decision-time table. n = 150 / 120 / 120 / 60 test instances (base = in-distribution
test set of Table 1), evaluated once; x-large never used in training. Solver rows: a verified solution within 20 s of
wall-clock from the request, model construction and seed included, on the idle workstation. The RL agent uses the ontology
mask only at every size; the need and load features of its observation at these tiers are derived inputs (computed from
capacities and demands), not rules. "RL agent + construction rules in the mask" is an ablation (Table 4). The Exact solver
seeded by the RL agent's rollout is in Table 6. "Rule table + capacity rule": the Rule table with one capacity rule (Table 5);
the authored fixes change nothing at these tiers. Paired exact McNemar tests (largest p over the agent seeds, Holm per tier;
`data/scale_tests.csv`), medium / large / x-large: RL agent vs Rule table p = 0.08 / < 0.001 / < 0.001; vs Catalogue search
p < 0.001; vs Rule table + capacity rule and vs Exact solver (20 s) p = 0.63 / < 0.001 / < 0.001 (in their favour); one
rollout vs up to three p = 0.63 / 0.003 / 0.001. Solver seeded by the Rule table + capacity rule vs Exact solver on x-large:
1.00 vs 0.98, p = 1.00. RL fine-tuning vs pre-training only: +0.48 [0.40, 0.54] on large and +0.53 [0.44, 0.62] on x-large
paired over instances; Welch on the three per-seed means p = 0.001 on both. Two expectations stated before the evaluation
were not supported: the RL agent's success falls more than the Exact solver's from medium to large layouts (−0.09 against
0.00), and its median decision time does not stay below one second on every tier (5.4 s on x-large layouts).*

## Table 4 — What contributes at the scale-up tiers

<!-- table:scale_contributes -->
| Configuration | medium | large | x-large |
|---|---|---|---|
| *RL agent (ontology mask only)* | | | |
| w/o RL fine-tuning (pre-training only) (3 seeds) | 0.79 · — | 0.37 · — | 0.08 · — |
| RL agent (3 seeds) | 0.93 · ×1.24 | 0.84 · — | 0.61 · — |
| RL agent, up to three rollouts (3 seeds) | 1.00 · ×1.24 | 0.96 · ×1.44 | 0.91 · ×1.56 |
| *+ construction rules in the mask* | | | |
| w/o RL fine-tuning (3 seeds) | 0.86 · — | 0.57 · — | 0.35 · — |
| RL agent + construction rules in the mask (3 seeds) | 0.97 · ×1.19 | 0.90 · ×1.28 | 0.64 · — |
| ... up to three rollouts (3 seeds) | 0.98 · ×1.19 | 0.97 · ×1.28 | 0.79 · — |
| ... rules removed at evaluation only (3 seeds) | 0.00 · — | 0.00 · — | 0.00 · — |
| *Construction rules in the mask without a learned policy* | | | |
| Random valid actions | 0.02 · — | 0.00 · — | 0.00 · — |
| First valid action | 0.00 · — | 0.00 · — | 0.00 · — |
| Cheapest valid action | 0.00 · — | 0.00 · — | 0.00 · — |
| Largest need per cost | 0.01 · — | 0.00 · — | 0.00 · — |
| *Hand-written rule table* | | | |
| Rule table | 0.73 · — | 0.54 · — | 0.17 · — |
| Rule table + capacity rule | 1.00 · ×1.10 | 1.00 · ×1.23 | 1.00 · ×1.27 |
| *Exact solver (20 s), cold and seeded* | | | |
| Exact solver | 1.00 · ×1.00 | 1.00 · ×1.00 | 0.98 · ×2.66 |
| seeded by the Rule table + capacity rule | 1.00 · ×1.00 | 1.00 · ×1.00 | 1.00 · ×1.17 |
<!-- /table -->

**Takeaway.** RL fine-tuning carries the agent at scale (pre-training alone 0.79 / 0.37 / 0.08, with fine-tuning 0.93 / 0.84 /
0.61); four construction rules in its mask lower cost (×1.19 against ×1.24 on medium layouts) and decision time and add 3–6 points
of single-rollout success (not significant at the seed level), but make the policy depend on the rules (0.00 when they are
removed at evaluation) and cost success with up to three rollouts on x-large layouts (0.79 against 0.91); the same rules
without a learned policy solve at most 0.02, while one capacity rule lifts the hand-written Rule table from 0.73 / 0.54 /
0.17 to 1.00.

*Same test sets, cell format and common subsets as Table 3; 3 seeds for every policy row. RL agent vs RL agent + construction rules, one
rollout: −0.04 [−0.07, −0.01] / −0.06 [−0.11, −0.02] / −0.03 [−0.13, +0.06] paired over instances; Welch on the three seed
means p = 0.28 / 0.10 / 0.59. RL fine-tuning vs pre-training only with construction rules: +0.34 [0.28, 0.39] on large and
+0.29 [0.21, 0.38] on x-large paired over instances; three seeds, not significant at the seed level (Welch p = 0.08 and 0.14).
"Construction rules in the mask without a learned policy": deterministic policies in that environment (random: 3 seeds).
Seeded solver: the three-phase procedure (seed, solver restricted to the seed's assets, full program); other seeds: Table 6.*

**The four construction rules of the ablation "+ construction rules in the mask".** (i) *constructive episodes* — assets and
links are only added, never removed; (ii) *link before the next asset* — no new asset while a previously added asset that can
be linked is still unlinked; (iii) *load shield* — an end device is not attached to a radio asset if the demand of the
devices already attached plus its own would exceed the asset's shared capacity; (iv) *tree shield* — no link between two
infrastructure assets that are already connected through infrastructure. An episode with no remaining action ends. The RL
agent of the tables does not use these rules; its mask contains only what the ontology forbids (incompatible port classes,
occupied ports, links between two end devices, wired links of mobile devices).

## Table 5 — Rule-authoring ladder: what bounded hand-written effort buys

<!-- table:ladder -->
| Method | Seeds (base / scale-up) | in-distribution | unseen procedure family | unseen layouts | real scenarios | medium | large | x-large | Lines of rule code | Authoring effort |
|---|---|---|---|---|---|---|---|---|---|---|
| Rule table (zone-aware, one code base for all sets) | 1 / 1 | 0.61 · — | 0.48 · — | 0.49 · — | 1.00 · ×1.20 | 0.73 · — | 0.54 · — | 0.17 · — | 130 | — |
| + capacity rule | 1 / 1 | 0.65 · — | 0.61 · — | 0.53 · — | 1.00 · ×1.20 | 1.00 · ×1.10 | 1.00 · ×1.23 | 1.00 · ×1.27 | 146 (+16) | one rule (the mask's load shield) |
| + authored fixes | 1 / 1 | 0.99 · ×1.46 | 0.99 · ×1.62 | 0.97 · ×1.55 | 1.00 · ×1.51 | 1.00 · ×1.10 | 1.00 · ×1.23 | 1.00 · ×1.27 | 160 (+4; +10 to read the base catalogue) | 170 validation failures classified, 3 read; 3 min |
| Rule table of the base scale (Table 1) | 1 / — | 0.59 · — | 0.50 · — | 0.33 · — | 1.00 · ×1.02 | — | — | — | — | — |
| Catalogue search | 1 / 1 | 0.69 · — | 0.53 · — | 0.50 · — | 1.00 · ×1.00 | 0.54 · — | 0.08 · — | 0.00 · — | — | — |
| RL agent, one rollout | 5 / 3 | 0.99 · ×1.47 | 0.80 · — | 0.82 · — | 1.00 · ×1.61 | 0.93 · ×1.24 | 0.84 · — | 0.61 · — | — | — |
| RL agent, up to three rollouts | 5 / 3 | 1.00 · ×1.47 | 0.96 · ×1.46 | 0.96 · ×1.73 | 1.00 · ×1.61 | 1.00 · ×1.24 | 0.96 · ×1.44 | 0.91 · ×1.56 | — | — |
| Exact solver (20 s) | 1 / 1 | 1.00 · ×1.00 | 1.00 · ×1.00 | 1.00 · ×1.00 | 1.00 · ×1.00 | 1.00 · ×1.00 | 1.00 · ×1.00 | 0.98 · ×2.66 | — | — |
<!-- /table -->

**Takeaway.** Sixteen lines for the capacity rule and four further lines, found in three minutes from validation failures,
lift one Rule table from 0.48–0.61 on the generated base-scale sets and 0.17–0.73 at the scale-up tiers to 0.97–1.00 on all
seven test sets, at median decision times of at most 61 ms and at a total cost equal to or below the RL agent's (with up to
three rollouts where one rollout is below 0.9) on six of the seven sets.

*Cells: success · total cost / best known on the common subset of the test set (145 / 128 / 130 / 4 instances on the four
base-scale sets, 92 / 96 / 48 at the tiers); "—" = no cost entry (success below 0.9). Same test sets as Tables 1 and 3, each
rule-table variant evaluated once. One code
base (the zone-aware Rule table of the scale-up tiers) is used for all seven sets; "Rule table of the base scale" is the
separate, simpler table of Table 1. Capacity rule = the load shield (rule (iii) under Table 4) written as a rule of the table (a radio
access group opens another asset when the next device's demand does not fit). Authored fixes (validation data only, one
round): existing infrastructure is discarded before the rules are applied; the demand of a device is the sum of its desired
rates. Lines = code lines of the rule table and its helpers. RL agent: one rollout / up to three rollouts; in-distribution and
real scenarios from the agent trained on the in-distribution set, unseen sets from the pool-trained agent; the agent acts under
the ontology mask at every size. Direct comparison of the two on the instances both solve (agent's total cost divided by
the rule table's; `data/base_strata_agent_vs_rule.csv`): at base scale the agent is cheaper than the authored Rule table on
instances without pre-existing infrastructure (×0.94, 267 instances) and more expensive where infrastructure exists (×1.08,
167 instances), because it keeps it; at the scale-up tiers its total cost with one rollout is 1.14 / 1.16 / 1.15 times the
rule table's (96–115 / 96–105 / 31–40 instances per seed). Started from the authored Rule table's topology, the agent
never lowers its cost (validation set, 448 instances solved by both: 0 cheaper, 206 more expensive after the agent's action),
because an episode ends as soon as all intents are fulfilled.*

## Table 6 — Exact solver: cold, seeded by the Rule table, seeded by the RL agent

Full test sets:

<!-- table:seeded -->
| Test set or tier | Solver start | Solved within 20 s | Cost at 20 s | Solved within 120 s | Cost at 120 s | Proven within the candidate set (120 s) |
|---|---|---|---|---|---|---|
| in-distribution | cold | 1.00 | ×1.00 | 1.00 | ×1.00 | 0.97 |
| in-distribution | seeded by the Rule table + capacity rule + authored fixes | 1.00 | ×1.00 | 1.00 | ×1.00 | 0.97 |
| in-distribution | seeded by the RL agent | 1.00 | ×1.00 | 1.00 | ×1.00 | 0.97 |
| unseen procedure family | cold | 1.00 | ×1.00 | 1.00 | ×1.00 | 0.96 |
| unseen procedure family | seeded by the Rule table + capacity rule + authored fixes | 1.00 | ×1.01 | 1.00 | ×1.01 | 0.96 |
| unseen procedure family | seeded by the RL agent | 1.00 | ×1.00 | 1.00 | ×1.00 | 0.96 |
| unseen layouts | cold | 1.00 | ×1.01 | 1.00 | ×1.01 | 0.95 |
| unseen layouts | seeded by the Rule table + capacity rule + authored fixes | 1.00 | ×1.01 | 1.00 | ×1.01 | 0.95 |
| unseen layouts | seeded by the RL agent | 1.00 | ×1.01 | 1.00 | ×1.01 | 0.95 |
| real scenarios | cold | 1.00 | ×1.00 | 1.00 | ×1.00 | 1.00 |
| real scenarios | seeded by the Rule table + capacity rule + authored fixes | 1.00 | ×1.00 | 1.00 | ×1.00 | 1.00 |
| real scenarios | seeded by the RL agent | 1.00 | ×1.00 | 1.00 | ×1.00 | 1.00 |
| medium | cold | 1.00 | ×1.00 | 1.00 | ×1.00 | 1.00 |
| medium | seeded by the Rule table + capacity rule | 1.00 | ×1.00 | 1.00 | ×1.00 | 1.00 |
| large | cold | 1.00 | ×1.01 | 1.00 | ×1.00 | 1.00 |
| large | seeded by the Rule table + capacity rule | 1.00 | ×1.00 | 1.00 | ×1.00 | 1.00 |
| x-large | cold | 0.98 | ×2.78 | 1.00 | ×1.01 | 0.43 |
| x-large | seeded by the Rule table + capacity rule | 1.00 | ×1.17 | 1.00 | ×1.06 | 0.02 |
<!-- /table -->

Timing subsample, all three starts on the same instances:

<!-- table:timing_seeded -->
| Tier | Solver start | n | Solved within 20 s | Cost at 20 s | Solved within 120 s | Cost at 120 s | First verified solution: median / 95th percentile / maximum |
|---|---|---|---|---|---|---|---|
| base | cold | 40 | 1.00 | ×1.00 | — | — | 116 ms / 364 ms / 1.0 s |
| base | seeded by the Rule table + capacity rule + authored fixes | 40 | 1.00 | ×1.00 | 1.00 | ×1.00 | 0.37 ms / 0.71 ms / 1.1 ms |
| base | seeded by the RL agent | 40 | 1.00 | ×1.00 | 1.00 | ×1.00 | 34 ms / 58 ms / 80 ms |
| medium | cold | 40 | 1.00 | ×1.00 | 1.00 | ×1.00 | 919 ms / 2.0 s / 2.6 s |
| medium | seeded by the Rule table + capacity rule | 40 | 1.00 | ×1.00 | 1.00 | ×1.00 | 1.1 ms / 2.2 ms / 2.7 ms |
| medium | seeded by the RL agent | 40 | 1.00 | ×1.00 | 1.00 | ×1.00 | 101 ms / 376 ms / 613 ms |
| large | cold | 40 | 1.00 | ×1.00 | 1.00 | ×1.00 | 3.2 s / 5.3 s / 6.6 s |
| large | seeded by the Rule table + capacity rule | 40 | 1.00 | ×1.00 | 1.00 | ×1.00 | 6.3 ms / 14 ms / 15 ms |
| large | seeded by the RL agent | 40 | 1.00 | ×1.00 | 1.00 | ×1.00 | 280 ms / 2.3 s / 6.3 s |
| x-large | cold | 20 | 0.95 | ×2.87 | — | — | 8.4 s / 18.5 s / 20.6 s |
| x-large | seeded by the Rule table + capacity rule | 20 | 1.00 | ×1.20 | — | — | 66 ms / 91 ms / 123 ms |
| x-large | seeded by the RL agent | 20 | 0.95 | ×1.98 | — | — | 5.5 s / 17.9 s / 28.8 s |
<!-- /table -->

**Takeaway.** Up to the large tier every start solves every instance at the cold solver's cost within 20 s, and the seed only
decides when the first verified solution is available: after 0.4–6 ms (median) with the Rule table + capacity rule, 0.03–0.3 s
with the RL agent's rollout and 0.1–3.2 s cold. On x-large layouts the Rule-table seed gives a verified solution for every
instance within 0.13 s and ×1.17 after 20 s, where the cold solver solves 0.98 at ×2.78 and the solver seeded by the RL agent
0.95 at ×1.98 (timing subsample); after 120 s the cold solver is cheaper than the rule-seeded one (×1.01 against ×1.06).

*Upper table: full test sets on the idle workstation, one run per row with the 120 s budget; the 20 s columns are the same
run cut at 20 s of wall-clock from the request (cold solver at base scale: separate 20 s and 120 s runs). Lower table: the
fixed subsample of the timing run (n per tier in the table), all three starts on the same instances; 120 s budget up to the
large tier, 40 s on x-large layouts (no 120 s columns there); cold solver at base scale with the 20 s budget. Cost = total
cost / best known over the instances that every start of the same test set solved within the respective time (all instances
except on x-large layouts: 59 of 60 at 20 s; 19 of 20 in the subsample). "Proven within the candidate set": the solver has
shown that no cheaper solution exists among its candidate assets, given the verification cuts. First verified solution =
seed included. Seeds: the Rule table + capacity rule (+ authored fixes at base scale) or the deterministic rollout of the RL
agent (seed 0; pool-trained agent on the unseen base-scale sets). At the x-large tier the hinted full program of the seeded
variants runs with 2 workers (memory cap), the cold solver with 4.*

## Figure — Scale-up: success within the allowed decision time

`fig_scaling_success.pdf`: share of test instances for which a verified solution is available within the allowed decision time
(1 ms – 120 s, logarithmic), one panel per tier; markers with 95 % CI at 10 ms, 30 ms, …, 120 s.

**Takeaway.** With 0.1 s of decision time the capacity-aware Rule table has a verified solution for every medium and large
layout and 0.97 of the x-large layouts; with one second the RL agent has 0.93 of the medium and 0.82 of the large layouts
where the Exact solver has 0.47 and none; with ten seconds the Exact solver has every medium and large layout and 0.82 of the
x-large ones, the agent 0.61.

*Full test sets (same runs as Tables 3 and 6), idle workstation; Exact solver = model construction plus time to its first
verified solution (120 s run); the seeded solver follows its seed's curve and continues with the solver.*

## Figure and table — Decision time per tier

`fig_scaling_time.pdf`: decision time (median, quartiles) of every method per tier, logarithmic; for the solver variants the
time to the first verified solution.

<!-- table:timing -->
| Decision time: median / 95th percentile / maximum | base (n = 40) | medium (n = 40) | large (n = 40) | x-large (n = 20) |
|---|---|---|---|---|
| Rule table | 2.0 ms / 4.8 ms / 6.2 ms | 0.97 ms / 1.9 ms / 2.5 ms | 5.8 ms / 13 ms / 15 ms | 59 ms / 84 ms / 101 ms |
| Rule table + capacity rule (+ authored fixes at base scale) | 0.36 ms / 0.70 ms / 1.1 ms | 0.99 ms / 2.1 ms / 2.4 ms | 6.0 ms / 14 ms / 15 ms | 61 ms / 86 ms / 109 ms |
| Catalogue search | 4.1 ms / 13 ms / 25 ms | 88 ms / 294 ms / 369 ms | 849 ms / 2.3 s / 2.8 s | 15.5 s / 31.0 s / 34.9 s |
| RL agent, one rollout | 35 ms / 57 ms / 82 ms | 108 ms / 538 ms / 599 ms | 276 ms / 1.6 s / 1.8 s | 5.4 s / 7.4 s / 8.6 s |
| RL agent, up to three rollouts | 35 ms / 57 ms / 82 ms | 107 ms / 630 ms / 1.7 s | 274 ms / 2.5 s / 5.9 s | 6.1 s / 21.8 s / 28.1 s |
| RL agent + construction rules in the mask | — | 102 ms / 147 ms / 252 ms | 256 ms / 716 ms / 753 ms | 1.1 s / 3.6 s / 4.0 s |
| Exact solver, first verified solution | 116 ms / 364 ms / 1.0 s | 919 ms / 2.0 s / 2.6 s | 3.2 s / 5.3 s / 6.6 s | 8.4 s / 18.5 s / 20.6 s |
| Exact solver seeded by the Rule table + capacity rule, first verified solution | 0.37 ms / 0.71 ms / 1.1 ms | 1.1 ms / 2.2 ms / 2.7 ms | 6.3 ms / 14 ms / 15 ms | 66 ms / 91 ms / 123 ms |
| Exact solver seeded by the RL agent, first verified solution | 34 ms / 58 ms / 80 ms | 101 ms / 376 ms / 613 ms | 280 ms / 2.3 s / 6.3 s | 5.5 s / 17.9 s / 28.8 s |
<!-- /table -->

**Takeaway.** On the idle workstation the Rule table variants decide within 0.4–61 ms (median) on every tier; the RL agent
needs 35 ms, 0.11 s, 0.28 s and 5.4 s with one rollout (95th percentiles 57 ms, 0.54 s, 1.6 s and 7.4 s), which is below the
Exact solver's time to a first verified solution on every tier (0.12 s, 0.92 s, 3.2 s and 8.4 s) but only by a factor of
1.6 on x-large layouts; the solver seeded by the Rule table has its first verified solution after 0.4–66 ms.

*Timing run on the idle workstation: a fixed random subsample of every test set (n in the table header; base
= in-distribution test set), every method on the same instances, one job at a time; RL agent on the CPU with 2 threads, all
seeds; Exact solver with 4 workers. Policies and rule tables: complete decision on every instance, solved or not; solver
rows: time to the first verified solution, seed included, over the instances with a solution (budget 20 s for the cold solver
at base scale, 120 s on medium and large, 40 s on x-large layouts). The maximum is the maximum
over the subsample. 99th percentiles and the reading against the control-loop time scales are in `TIMESCALES.md`.*

## Table 7 — Capability gap (instances whose catalogue lacks a needed capability)

<!-- table:gap_table -->
| Method | Feasible recommendation | Minimal gap found exactly | Capability F1 | Decision time |
|---|---|---|---|---|
| Rule table | 0.88 [0.85, 0.92] | 0.67 [0.61, 0.72] | 0.77 [0.73, 0.81] | 0.03 ms |
| Exact solver (20 s) | 1.00 [1.00, 1.00] | 0.99 [0.98, 1.00] | 0.99 [0.99, 1.00] | 569 ms |
| RL agent | 0.97 [0.96, 0.98] | 0.72 [0.69, 0.75] | 0.83 [0.80, 0.85] | 39 ms |
<!-- /table -->

**Takeaway.** When the catalogue lacks a needed capability, the RL agent recommends a feasible set of missing capabilities for
97 % of the instances in 39 ms — more often than the Rule table (88 %) and close to the Exact solver (100 % in 0.57 s) — and
names the minimal set exactly about as often as the Rule table (0.72 against 0.67), far less often than the solver (0.99).

*n = 300 test instances; RL agent 3 seeds, other methods one run; brackets = 95 % bootstrap CI; ground truth = minimal capability
set of the Exact solver with 120 s, so the reference of the row "Exact solver (20 s)" is the same solver with a longer budget;
RL agent vs Rule table: feasible p = 0.008, exact match p = 0.54, F1 p = 0.65; RL agent vs Exact solver: p < 0.001 on all
three (Mann–Whitney, Holm); decision time = median on the idle workstation (maximum: Rule table 21 ms, RL agent 0.39 s, Exact
solver 20.2 s).*

## Figure — Generalization at base scale

`fig_generalization.pdf`: success rate on the four test sets for Rule table, Catalogue search, the authored Rule table, Exact
solver and the pool-trained RL agent with one rollout (bars: mean, whiskers: 95 % CI).

**Takeaway.** The Rule table and the Catalogue search lose success on the unseen test sets (down to 0.33–0.53) and the
pool-trained RL agent keeps 0.80–0.82, while the authored Rule table (0.97–0.99) and the Exact solver (1.00) are unaffected.

*Same data as Table 1.*

## Table 8 — Simulator-in-the-loop study (radio choice for held-out intent classes)

<!-- table:sim_table -->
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
<!-- /table -->

**Takeaway (capacity values from simulations).** With capacity values calibrated by 16 simulations, or estimated from the 134
training simulations of the agent, the Rule table with the capacity rule, the Catalogue search and the Exact solver satisfy
0.94 of the held-out intent classes; the RL agent trained with the calibrated capacity model reaches 0.99 and with the
simulator in the loop 0.97; the fixed rule "always the most capable cell" satisfies every class at one and a half times the
cost (9.00 against 5.93).

**Takeaway (capacity model not calibrated).** With the uncalibrated catalogue values every capacity-model method satisfies
0.21 of the held-out classes. Given the same 134 training simulations, a lookup rule without any capacity model satisfies
every class (cost 6.31–6.43), and the RL agent that learns from them reaches 0.98 (cost 6.61) with catalogue dropout and
450 k steps and 0.27–0.29 without that recipe; from random weights it learns nothing. The agent does nothing here that a
non-learning method with the same simulations cannot do; what holds for it is that it gets from a wrong capacity model to
this level end to end, without a separate calibration or estimation step, using all 134 training simulations.

*n = 34 held-out intent classes (2, 4, 5 or 7 video sources, static or at 10 m/s; training classes have 3, 6 or 8). Radio
variants: four 5G cells (n41 / 50 MHz / 30 kHz, n78 / 100 MHz / 30 kHz, n78 / 100 MHz / 60 kHz, n257 / 200 MHz / 120 kHz, each
with a core; cost 5, 6, 6.5, 9) or a Wi-Fi access point (cost 1, static devices only). Devices are placed inside the sector
of the cell's antenna panel, mobile devices move on a bounded path inside it; every simulation covers 20 s, and each class ×
variant pair is one simulation (one seed). Every held-out pair is simulated (161 simulations) and every class is satisfied
by at least one variant; a class is satisfied if every flow has a goodput of at least 90 % of its rate and a mean delay of
at most 100 ms. Capacity values — catalogue (not calibrated): 150 Mbit/s for every cell, 300 Mbit/s for Wi-Fi; calibrated:
60 / 90 / 120 / 180 Mbit/s for the four cells and 15 Mbit/s for Wi-Fi; estimated from the training simulations: 60 / 80 /
120 / 150 and 15 Mbit/s (the largest sum rate up to which a variant satisfied every training class). Lookup rules: a
training class dominates a held-out class if it has at least as many sources, source by source at least the same rate, and
is mobile if the held-out class is; the rule recommends the cheapest variant that satisfied the closest dominating class
(by sum rate), or any dominating class. 16 training simulations: designed = six static sources at four rates on each cell;
random = 16 of the 134 drawn at random, mean of 20 draws (capacity rule 0.79–1.00 over the draws, lookup 1.00 in every
draw). Unique simulations = calibration simulations behind the capacity values (16) or training simulations used; for the
agent, distinct training simulations queried (mean and range over seeds; 134 = every training pair). RL agent rows 3 seeds,
other rows one run; brackets = 95 % bootstrap CI; cost = asset cost of the recommended option. Exact McNemar tests against
the RL agent of the last agent row (per seed, largest p): p < 0.001 for every method with the catalogue values and for the
agent rows with 150 k steps and without pre-training; p = 1.00 for every method with calibrated or estimated values, for
the lookup rules and for the fixed rule. With calibrated or estimated values the capacity-model methods miss two classes
(two sources of 30 Mbit/s each, for which they choose the cell with a capacity value of 60 Mbit/s). How the agent's recipe
was found: catalogue dropout and the three times longer training were added one after the other in an earlier run of this
study with other radio variants and the same held-out class definitions, each after the held-out result of the preceding
variant was known; the recipe was fixed in advance only for the repetition reported here.*

## Figure — Simulator in the loop: held-out score along the training

`fig_simulator_in_the_loop.pdf`: share of held-out classes with all flows satisfied after 0–450 k training steps with the
simulator in the loop, for the calibrated start, the uncalibrated start and the uncalibrated start with catalogue dropout
(lines: mean of 3 seeds, bands: range), with the Exact solver under both capacity models as horizontal references.

**Takeaway.** Starting from the wrong capacity model, the agent with catalogue dropout reaches the level of the calibrated
solver after about 300 k training steps and stays at the level of the wrong model without it.

*Same held-out classes as Table 8; the reported models are those at the end of training; no checkpoint was selected with the
held-out classes.*
