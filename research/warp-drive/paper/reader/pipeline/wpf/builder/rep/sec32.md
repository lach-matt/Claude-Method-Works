
### 3.2 All four cases (`out/selftest_s{1,2}_{A,S}.json`)

The same suite was run on each case's own dump. Every check passed and every control was caught in all four.

| case | T1–T5 | T6 mutants caught | smallest T6 deviation (decades; the k₁^p mutant) | T7: U ≥ L* and U ≥ U_ref under every stop | T7 control U/L* | CPU s | peak RSS MB |
|---|---|---|---|---|---|---|---|
| (1, D_A) | all true | 10 of 10 | 3.4·10⁻⁶ | yes (5 stops) | 0.854, caught | 27.0 | 199 |
| (2, D_A) | all true | 10 of 10 | 4.9·10⁻⁶ | yes (5 stops) | 0.996, caught | 16.7 | 196 |
| (1, D*) | all true | 10 of 10 | 9.3·10⁻⁷ | yes (5 stops) | 0.924, caught | 36.7 | 423 |
| (2, D*) | all true | 10 of 10 | 1.4·10⁻⁶ | yes (5 stops) | 0.824, caught | 33.0 | 387 |

The smallest deviation is still nine orders of magnitude above the tolerance (about 10⁻¹⁵). The (2, D_A) control is the
closest call: φ at a cell's lowest corner gives U/L* = 0.996, below 1 by 0.4 %, so it is caught, but by less than elsewhere;
the T7 tables in §4.2–4.4 give every stop.
