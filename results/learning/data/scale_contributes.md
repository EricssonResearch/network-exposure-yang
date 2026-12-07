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
