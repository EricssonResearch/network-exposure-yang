### Fits over the number of hops z

| group | quantity | fit | value | n |
|---|---|---|---|---|
| x=8, y=4, enc=0 | variants per flow (chains of up to 3 assets per hop) | log10(variants) = a + b z | b = 0.76 (factor 5.8 per hop) | 3150 |
| x=8, y=4, enc=0 | variants per flow (one asset per hop; flows for which such a chain exists) | log10(variants) = a + b z | b = 0.02 (factor 1.1 per hop) | 1734 |
| x=8, y=4, enc=0 | DP time per flow (median per z) | t ~ z^e | e = 1.09 | 3150 |
| x=8, y=4, enc=0 | budget-constrained DP time per flow, budget level 1 (median per z) | t ~ z^e | e = 1.36; labels per node: median 1, max 21 | 3150 |
| x=8, y=4, enc=0 | budget-constrained DP time per flow, budget level 2 (median per z) | t ~ z^e | e = 1.38; labels per node: median 1, max 17 | 3150 |
| x=8, y=4, enc=1 | variants per flow (chains of up to 3 assets per hop) | log10(variants) = a + b z | b = 1.53 (factor 34.0 per hop) | 2190 |
| x=8, y=4, enc=1 | variants per flow (one asset per hop; flows for which such a chain exists) | log10(variants) = a + b z | b = 0.06 (factor 1.2 per hop) | 1214 |
| x=8, y=4, enc=1 | DP time per flow (median per z) | t ~ z^e | e = 1.74 | 2190 |
| x=8, y=4, enc=1 | budget-constrained DP time per flow, budget level 2 (median per z) | t ~ z^e | e = 2.59; labels per node: median 1, max 20 | 630 |
| x=8, y=4, enc=2 | variants per flow (chains of up to 3 assets per hop) | log10(variants) = a + b z | b = 1.21 (factor 16.4 per hop) | 150 |
| x=8, y=4, enc=2 | variants per flow (one asset per hop; flows for which such a chain exists) | log10(variants) = a + b z | b = 0.02 (factor 1.0 per hop) | 73 |
| x=8, y=4, enc=2 | DP time per flow (median per z) | t ~ z^e | e = 2.11 | 150 |
| x=16, y=5, enc=0 | variants per flow (chains of up to 3 assets per hop) | log10(variants) = a + b z | b = 0.97 (factor 9.4 per hop) | 3150 |
| x=16, y=5, enc=0 | variants per flow (one asset per hop; flows for which such a chain exists) | log10(variants) = a + b z | b = 0.02 (factor 1.1 per hop) | 1240 |
| x=16, y=5, enc=0 | DP time per flow (median per z) | t ~ z^e | e = 1.24 | 3150 |
| x=16, y=5, enc=0 | budget-constrained DP time per flow, budget level 2 (median per z) | t ~ z^e | e = 1.53; labels per node: median 2, max 15 | 2520 |
| x=16, y=5, enc=1 | variants per flow (chains of up to 3 assets per hop) | log10(variants) = a + b z | b = 1.43 (factor 27.0 per hop) | 510 |
| x=16, y=5, enc=1 | variants per flow (one asset per hop; flows for which such a chain exists) | log10(variants) = a + b z | b = 0.02 (factor 1.0 per hop) | 208 |
| x=16, y=5, enc=1 | DP time per flow (median per z) | t ~ z^e | e = 1.80 | 510 |
