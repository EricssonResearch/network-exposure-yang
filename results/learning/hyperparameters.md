# Learning component — hyper-parameters

All values are those of the runs behind `RESULTS.md`; they are recorded per run in `config.json` of the run directory. "Base"
= base scale (2–12 end devices, 20 device slots); "scale-up" = medium, large and x-large tiers (40 / 80 / 160 slots). Where a
study is not listed in a column, it uses the base-scale value.

## Policy network (masked attention policy; the same weights run on every size and catalogue)

| Item | Value |
|---|---|
| Slot token input | template descriptor (54 values), dynamic state, zone → MLP (2 × 64, 64), tanh |
| Encoder | 2 Transformer encoder layers, model width 64, 4 heads, feed-forward width 128, no dropout |
| Global embedding | mean- and max-pooled slot embeddings + step counter → 64 |
| Add head | (template embedding, zone embedding, global embedding) → 128 → 1 |
| Remove head | (slot embedding, global embedding) → 64 → 1 |
| Connect / disconnect heads | (two slot embeddings, global embedding ×2, pair features) → 128 → 1 / → 64 → 1 |
| Need-feature branch (scale-up tiers) | (10 need features, zone embedding) → 64 → 64 → 1, output layer initialised to zero |
| Load-feature branch (scale-up tiers) | (2 load features, pair features) → 64 → 1, output layer initialised to zero |
| Critic | pooled embeddings → 256 → 256 → 1 |
| Flat policy (ablation) | perceptron 256 – 256 over the flattened observation, separate actor and critic |

## Solver-guided pre-training (behaviour cloning on the masked action distribution)

| Item | Base | Scale-up | Simulator study | Capability gap |
|---|---|---|---|---|
| Optimiser, learning rate | Adam, 1e-3 | Adam, 1e-3 | Adam, 1e-3 | Adam, 1e-3 |
| Epochs (best epoch on validation kept) | 20 | 20 | 60 | 20 |
| Batch size | 256 | 128 | 256 | 256 |
| State–action pairs | 60 000 sampled | 60 111 (all) | all (29 classes) | 60 000 sampled |
| Demonstration orders per instance | 4 (reference order with links deferred / interleaved, 2 random) | 1 (zone by zone) | 22 | 4 |
| Training instances with a reference | 2 095 (pool: 1 135) | 2 695 (small 1 495, medium 600, many-zone 600) | 29 classes | 800 (857 of 900 with a reference) |
| Validation instances for the epoch choice | 120 | 80 | 29 (training classes) | 100 |

## RL fine-tuning (Maskable PPO, sb3-contrib; value-function warm-up with a frozen actor)

| Item | Base | Scale-up | Simulator study | Capability gap |
|---|---|---|---|---|
| Learning rate | 1e-4 | 1e-4 | 1e-4 | 1e-4 |
| Environment steps | 300 000 | 300 000 | 150 000 (450 000 with catalogue dropout, long run) | 300 000 |
| Warm-up steps (value function only) | 30 000 | 30 000 | 10 000 | 30 000 |
| Parallel environments | 8 | 4 | 8 | 8 |
| Rollout length per environment | 2 048 | 768 | 2 048 | 2 048 |
| Minibatch size | 256 | 128 | 256 | 256 |
| Epochs per update | 10 | 10 | 10 | 10 |
| Entropy coefficient | 0 | 0.005 | 0.02 | 0 |
| Discount γ | 0.99 | 0.99 | 0.99 | 0.99 |
| GAE λ, clip range, value coefficient, gradient-norm clip | 0.95, 0.2, 0.5, 0.5 (library defaults) | same | same | same |
| Reward normalisation | yes | yes | yes | yes |
| Size curriculum | none | ≤ 20 end devices for the first 30 % of the steps, ≤ 30 until 60 %, then all | none | none |
| Training instances | 2 095 (pool: 1 135) | 1 200 (600 medium labelled, 600 large unlabelled) | 29 classes | 800 |
| Step limit per episode | 100 | 160 / 320 / 640 (40 / 80 / 160 slots) | 60 | 100 |
| Mask | ontology mask | ontology mask (ablation: + four construction rules) | ontology mask | ontology mask |
| Catalogue dropout | — | — | 0.5 (variants with dropout: two random compatible radio variants offered) | — |
| Seeds | 0–4 | 0–2 | 0–2 | 0–2 |

Selection at base scale (validation set, seed 0) among learning rate ∈ {3e-5, 1e-4}, entropy coefficient ∈ {0, 0.005}, warm-up
∈ {0, 30 000} and steps ∈ {100 000, 300 000}; the selected configuration is the one in the table. The scale-up configuration
was selected on validation data with the variant that has the construction rules in its mask and reused unchanged for the
agent with the ontology mask only.

## Reward (per step)

| Term | Base | Scale-up |
|---|---|---|
| Step | −0.5 | −0.5 |
| Added asset | −cost × 1.5^k (k-th added asset) | −2 × cost |
| Newly fulfilled / broken intent | +10 / −15 | +10 / −15 |
| End device attached, asset operational, link added, link removed | +2, +3, +0.2, −0.4 | same |
| Invalid action (only without the mask) | −1 | −1 |
| Completion | +50 | +50 |
| Simulator study: terminal KPI reward | 50 × Eq. (1) (weights 1.0, 0.3, 0.5, 0.1, 0.05; delay bound 100 ms, jitter bound 30 ms) | — |

## Ablation rows at base scale (5 seeds each)

| Row | Difference to the RL agent |
|---|---|
| w/o pre-training | PPO from random weights, 350 000 steps, learning rate 3e-4, entropy coefficient 0.05, size curriculum (≤ 4 end devices for 30 % of the steps, ≤ 8 until 60 %) |
| w/o RL fine-tuning | the pre-trained policy |
| w/o dense reward | fine-tuning with the terminal reward only (completion bonus minus cost) |
| w/o capacity post-processing | success check and reward by connectivity only, in pre-training and fine-tuning |
| w/o action mask | pre-training and fine-tuning without the mask |
| w/o ontology | compatibility and mobility axioms neither enforced nor masked |
| flat policy | perceptron 256 – 256 instead of the attention policy |

## Exact solver and evaluation

| Item | Value |
|---|---|
| Solver | CP-SAT (OR-Tools 9.15), 4 workers (hinted full program on x-large layouts: 2), random seed 0 |
| Budgets | 20 s and 120 s; at most 40 verification rounds |
| Candidate copies | at most 3 per access template and zone, 1 per switch size and zone (multi-zone catalogue); up to 4 switches at base scale |
| RL agent at evaluation | deterministic rollout (arg-max of the masked policy); "up to three rollouts": then up to two sampled rollouts |
| Decision-time measurement | CPU, 2 threads for the policy; Intel Core i7-9750H (6 cores / 12 threads), 16 GB RAM |
| Bootstrap | 5 000 resamples, seed 0; seeds first, then instances, for multi-seed rows |
