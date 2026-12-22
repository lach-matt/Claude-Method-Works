qm_ = 0.0229471794410136 (log10 -1.6392706883), read from the dump; record lsupW (rule 1|-) = 17.989240466287.

| W, record normalisation (log10) | value | minus the stub's text W (U) | minus the record |
|---|---|---|---|
| record lsupW (nodes, all) | 17.989240 | +0.0602 | 0 |
| stub, text φ, `bnbw` tau 10⁻⁴: [L, U] | [17.928970, 17.929005] | 0 | -0.0602 |
| proved letter-free parts, text factor (1 − 𝔵^ψ_q)⁻¹ | 18.624869 | +0.6959 | +0.6356 |
| proved letter-free parts, PORT-B's factor (1 − 𝔵^Π_q)⁻¹ | 18.624944 | +0.6959 | +0.6357 |

- proved-parts query: 7 levels, 512 → 4365 cells; decrease of the upper bound per level (decades): level 0 unbounded (512 of 512 cells infinite), level 1 unbounded (1 of 4096 cells infinite), 0.1075, 0.0403, 0.0178, 0.0184.
- at the proved W: CSf3 0.003204, CSh3_g1 0.004155, C1L2 0.004088, C1G_Pi1L2 0.007703, krec_Pi1L2 0.007782, entry_txtPi1L2 0.007958; lead fractions over the query cells: g1CSh 0.415, CSf 0.000, C1 0.000, krec 0.585.

| cell (proved upper end) / (evaluator node max in the cell × qm_) | cells | min | median | max | below 1 |
|---|---|---|---|---|---|
| krec_Pi1L2/x_krec | 3402 | 2.119 | 3.488 | 15.36 | 0 |
| C1L2/x_C1 | 3402 | 2.059 | 3.404 | 14.48 | 0 |
| CP0_txt/x_CP0v | 3402 | 3.053 | 4.61 | 14.5 | 0 |
| entry_txtPi1L2/x_CP | 3402 | 2.166 | 4 | 15.36 | 0 |

Node stage (`wpfrun`): 1000 evaluator nodes of 21720 provably inside D^κ, each a degenerate chart box; the stub letters read the node's own values, so the ratio is the letter-free parts, the leaf 𝔰₁ and the choice of υ alone.

| quantity / evaluator array | nodes | log10 shift min | median | max | nodes above the evaluator |
|---|---|---|---|---|---|
| CSf3/x_CSfm | 1000 | +0.2157 | +0.4633 | +0.7948 | all |
| CSh3/x_CShm | 1000 | +0.3095 | +0.4983 | +0.7959 | all |
| CP0_txt/x_CP0v | 1000 | +0.3012 | +0.4900 | +0.7876 | all |
| C1L2/x_C1 | 1000 | +0.0825 | +0.2408 | +0.7037 | all |
| krec_Pi1L2/x_krec | 1000 | +0.0924 | +0.2464 | +0.7063 | all |
| entry_txtPi1L2/x_CP | 1000 | +0.1164 | +0.4201 | +0.7063 | all |
| entry_Pi1L2/x_CP | 1000 | +0.1165 | +0.4202 | +0.7064 | all |

- the evaluator's C_P⁰ is T_CP0S·max(G1X·C_S^h, C_S^f) at every sampled node (log10 0.0e+00 … 0.0e+00), G1X = 1.02; the text's 𝔤₁ = 1.0006.

- 𝔰₁: leaf 0.000173554 in the proved run, evaluator HMAX 0.000173554; 𝔵^ψ 0.000727572, 𝔵^ψ_q 0.0221195; cover 16206 cells; stub map check True.
