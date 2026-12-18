qm_ = 0.0302002552534111 (log10 -1.5199893864), read from the dump; record lsupW (rule 1|-) = 14.484596045476.

| W, record normalisation (log10) | value | minus the stub's text W (U) | minus the record |
|---|---|---|---|
| record lsupW (nodes, all) | 14.484596 | -0.0036 | 0 |
| stub, text φ, `bnbw` tau 10⁻⁴: [L, U] | [14.488134, 14.488177] | 0 | +0.0036 |
| proved letter-free parts, text factor (1 − 𝔵^ψ_q)⁻¹ | 15.343142 | +0.8550 | +0.8585 |
| proved letter-free parts, PORT-B's factor (1 − 𝔵^Π_q)⁻¹ | 15.343164 | +0.8550 | +0.8586 |

- proved-parts query: 7 levels, 512 → 4356 cells; decrease of the upper bound per level (decades): level 0 unbounded (512 of 512 cells infinite), 0.0550, 0.0160, 0.0179, 0.0359, 0.0246.
- at the proved W: CSf3 0.004021, CSh3_g1 0.00516, C1L2 0.008495, C1G_Pi1L2 0.01527, krec_Pi1L2 0.0156, entry_txtPi1L2 0.01591; lead fractions over the query cells: g1CSh 0.242, CSf 0.000, C1 0.000, krec 0.758.

| cell (proved upper end) / (evaluator node max in the cell × qm_) | cells | min | median | max | below 1 |
|---|---|---|---|---|---|
| krec_Pi1L2/x_krec | 3402 | 2.702 | 4.835 | 11.76 | 0 |
| C1L2/x_C1 | 3402 | 2.616 | 4.649 | 11.63 | 0 |
| CP0_txt/x_CP0v | 3402 | 3.459 | 5.157 | 9.694 | 0 |
| entry_txtPi1L2/x_CP | 3402 | 2.702 | 4.905 | 11.76 | 0 |

Node stage (`wpfrun`): 1000 evaluator nodes of 21720 provably inside D^κ, each a degenerate chart box; the stub letters read the node's own values, so the ratio is the letter-free parts, the leaf 𝔰₁ and the choice of υ alone.

| quantity / evaluator array | nodes | log10 shift min | median | max | nodes above the evaluator |
|---|---|---|---|---|---|
| CSf3/x_CSfm | 1000 | +0.2431 | +0.4977 | +0.8091 | all |
| CSh3/x_CShm | 1000 | +0.3686 | +0.5304 | +0.8066 | all |
| CP0_txt/x_CP0v | 1000 | +0.3602 | +0.5220 | +0.7983 | all |
| C1L2/x_C1 | 1000 | +0.1604 | +0.3550 | +0.9113 | all |
| krec_Pi1L2/x_krec | 1000 | +0.1844 | +0.3729 | +0.9078 | all |
| entry_txtPi1L2/x_CP | 1000 | +0.1844 | +0.4595 | +0.9078 | all |
| entry_Pi1L2/x_CP | 1000 | +0.1844 | +0.4595 | +0.9078 | all |

- the evaluator's C_P⁰ is T_CP0S·max(G1X·C_S^h, C_S^f) at every sampled node (log10 0.0e+00 … 0.0e+00), G1X = 1.02; the text's 𝔤₁ = 1.0006.

- 𝔰₁: leaf 5.01231e-05 in the proved run, evaluator HMAX 0.000173554; 𝔵^ψ 0.00105461, 𝔵^ψ_q 0.0198805; cover 33288 cells; stub map check True.
