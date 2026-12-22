qm_ = 0.0537048779848882 (log10 -1.2699862658), read from the dump; record lsupW (rule 1|-) = 9.846328691925.

| W, record normalisation (log10) | value | minus the stub's text W (U) | minus the record |
|---|---|---|---|
| record lsupW (nodes, all) | 9.846329 | -0.0670 | 0 |
| stub, text φ, `bnbw` tau 10⁻⁴: [L, U] | [9.913291, 9.913322] | 0 | +0.0670 |
| proved letter-free parts, text factor (1 − 𝔵^ψ_q)⁻¹ | 10.711045 | +0.7977 | +0.8647 |
| proved letter-free parts, PORT-B's factor (1 − 𝔵^Π_q)⁻¹ | 10.711066 | +0.7977 | +0.8647 |

- proved-parts query: 4 levels, 512 → 848 cells; decrease of the upper bound per level (decades): 0.0395, 0.0974, 0.0094.
- at the proved W: CSf3 0.005165, CSh3_g1 0.006403, C1L2 0.009721, C1G_Pi1L2 0.01576, krec_Pi1L2 0.01691, entry_txtPi1L2 0.01724; lead fractions over the query cells: g1CSh 0.170, CSf 0.000, C1 0.000, krec 0.830.

| cell (proved upper end) / (evaluator node max in the cell × qm_) | cells | min | median | max | below 1 |
|---|---|---|---|---|---|
| krec_Pi1L2/x_krec | 663 | 3.174 | 5.275 | 9.708 | 0 |
| C1L2/x_C1 | 663 | 3.047 | 4.841 | 9.461 | 0 |
| CP0_txt/x_CP0v | 663 | 3.133 | 4.279 | 5.984 | 0 |
| entry_txtPi1L2/x_CP | 663 | 3.174 | 5.348 | 9.708 | 0 |

Node stage (`wpfrun`): 1000 evaluator nodes of 12150 provably inside D^κ, each a degenerate chart box; the stub letters read the node's own values, so the ratio is the letter-free parts, the leaf 𝔰₁ and the choice of υ alone.

| quantity / evaluator array | nodes | log10 shift min | median | max | nodes above the evaluator |
|---|---|---|---|---|---|
| CSf3/x_CSfm | 1000 | +0.2059 | +0.3128 | +0.6088 | all |
| CSh3/x_CShm | 1000 | +0.3593 | +0.4697 | +0.5681 | all |
| CP0_txt/x_CP0v | 1000 | +0.3509 | +0.4613 | +0.5597 | all |
| C1L2/x_C1 | 1000 | +0.1184 | +0.2930 | +0.8017 | all |
| krec_Pi1L2/x_krec | 1000 | +0.1358 | +0.3219 | +0.8105 | all |
| entry_txtPi1L2/x_CP | 1000 | +0.1452 | +0.4584 | +0.8105 | all |
| entry_Pi1L2/x_CP | 1000 | +0.1452 | +0.4584 | +0.8105 | all |

- the evaluator's C_P⁰ is T_CP0S·max(G1X·C_S^h, C_S^f) at every sampled node (log10 0.0e+00 … 0.0e+00), G1X = 1.02; the text's 𝔤₁ = 1.0006.

- 𝔰₁: leaf 4.87235e-05 in the proved run, evaluator HMAX 0.000749989; 𝔵^ψ 0.00154019, 𝔵^ψ_q 0.0191948; cover 47313 cells; stub map check True.
