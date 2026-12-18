qm_ = 0.0408066760365846 (log10 -1.3892687798), read from the dump; record lsupW (rule 1|-) = 11.297089470268.

| W, record normalisation (log10) | value | minus the stub's text W (U) | minus the record |
|---|---|---|---|
| record lsupW (nodes, all) | 11.297089 | -0.0499 | 0 |
| stub, text φ, `bnbw` tau 10⁻⁴: [L, U] | [11.346979, 11.347022] | 0 | +0.0499 |
| proved letter-free parts, text factor (1 − 𝔵^ψ_q)⁻¹ | 11.928498 | +0.5815 | +0.6314 |
| proved letter-free parts, PORT-B's factor (1 − 𝔵^Π_q)⁻¹ | 11.928549 | +0.5815 | +0.6315 |

- proved-parts query: 4 levels, 512 → 848 cells; decrease of the upper bound per level (decades): 0.1413, 0.0429, 0.0240.
- at the proved W: CSf3 0.003045, CSh3_g1 0.003831, C1L2 0.003268, C1G_Pi1L2 0.005283, krec_Pi1L2 0.0055, entry_txtPi1L2 0.005565; lead fractions over the query cells: g1CSh 0.355, CSf 0.000, C1 0.000, krec 0.645.

| cell (proved upper end) / (evaluator node max in the cell × qm_) | cells | min | median | max | below 1 |
|---|---|---|---|---|---|
| krec_Pi1L2/x_krec | 645 | 2.211 | 3.48 | 5.085 | 0 |
| C1L2/x_C1 | 645 | 2.224 | 3.433 | 5.002 | 0 |
| CP0_txt/x_CP0v | 645 | 2.659 | 3.971 | 5.806 | 0 |
| entry_txtPi1L2/x_CP | 645 | 2.211 | 3.802 | 5.806 | 0 |

Node stage (`wpfnodes`): 1000 evaluator nodes of 12150 provably inside D^κ, each a degenerate chart box; the stub letters read the node's own values, so the ratio is the letter-free parts, the leaf 𝔰₁ and the choice of υ alone.

| quantity / evaluator array | nodes | log10 shift min | median | max | nodes above the evaluator |
|---|---|---|---|---|---|
| CSf3/x_CSfm | 1000 | +0.2044 | +0.3183 | +0.5856 | all |
| CSh3/x_CShm | 1000 | +0.2795 | +0.4505 | +0.5619 | all |
| CP0_txt/x_CP0v | 1000 | +0.2711 | +0.4422 | +0.5536 | all |
| C1L2/x_C1 | 1000 | +0.0833 | +0.2118 | +0.5659 | all |
| krec_Pi1L2/x_krec | 1000 | +0.0937 | +0.2161 | +0.5692 | all |
| entry_txtPi1L2/x_CP | 1000 | +0.1230 | +0.4351 | +0.5692 | all |
| entry_Pi1L2/x_CP | 1000 | +0.1230 | +0.4351 | +0.5692 | all |

- the evaluator's C_P⁰ is T_CP0S·max(G1X·C_S^h, C_S^f) at every sampled node (log10 0.0e+00 … 0.0e+00), G1X = 1.02; the text's 𝔤₁ = 1.0006.

- 𝔰₁: leaf 0.000116365 in the proved run, evaluator HMAX 0.000749989; 𝔵^ψ 0.000660442, 𝔵^ψ_q 0.0115641; cover 24921 cells; stub map check True.
