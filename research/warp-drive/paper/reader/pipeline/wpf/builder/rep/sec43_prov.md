
#### 4.3a (1, D*) with the proved letter-free parts (three query levels, then six)

The three-level tables (`out/q3_prov4_s1_S.md`, `out/q3_wpfrun_s1_S.json`):

qm_ = 0.0229471794410136 (log10 -1.6392706883), read from the dump; record lsupW (rule 1|-) = 17.989240466287.

| W, record normalisation (log10) | value | minus the stub's text W (U) | minus the record |
|---|---|---|---|
| record lsupW (nodes, all) | 17.989240 | +0.0602 | 0 |
| stub, text φ, `bnbw` tau 10⁻⁴: [L, U] | [17.928970, 17.929005] | 0 | -0.0602 |
| proved letter-free parts, text factor (1 − 𝔵^ψ_q)⁻¹ | 18.701343 | +0.7723 | +0.7121 |
| proved letter-free parts, PORT-B's factor (1 − 𝔵^Π_q)⁻¹ | 18.701418 | +0.7724 | +0.7122 |

- proved-parts query: 4 levels, 512 → 4201 cells; decrease of the upper bound per level (decades): level 0 unbounded (512 of 512 cells infinite), level 1 unbounded (1 of 4096 cells infinite), 0.1075.
- at the proved W: CSf3 0.003539, CSh3_g1 0.00459, C1L2 0.004747, C1G_Pi1L2 0.009241, krec_Pi1L2 0.009337, entry_txtPi1L2 0.009548; lead fractions over the query cells: g1CSh 0.431, CSf 0.000, C1 0.000, krec 0.569.

| cell (proved upper end) / (evaluator node max in the cell × qm_) | cells | min | median | max | below 1 |
|---|---|---|---|---|---|
| krec_Pi1L2/x_krec | 3357 | 2.119 | 3.485 | 15.36 | 0 |
| C1L2/x_C1 | 3357 | 2.059 | 3.399 | 14.48 | 0 |
| CP0_txt/x_CP0v | 3357 | 3.053 | 4.579 | 14.5 | 0 |
| entry_txtPi1L2/x_CP | 3357 | 2.166 | 4.006 | 15.36 | 0 |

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

**What changes (signed and sized).** W rises by **+0.7723 decades** over the stub's text W (+0.7121 over the record). At the
nodes every quantity rises and none falls: C_S^f +0.22 to +0.79, C_S^h +0.31 to +0.80, C_P⁰ +0.30 to +0.79, C₁ +0.08 to +0.70,
𝔨_rec +0.09 to +0.71, the entry +0.12 to +0.71 decades. Every query cell's proved upper end is 2.1 to 15.4 times the
evaluator's largest node value in it (none below 1). The attribution is that of §4.1a: PORT-B's enclosures at PORT-B's
choices against the evaluator's point floats at its own; neither is in error; not decomposed further.

**The query has not converged here, and that is part of the rise.** Levels 0 and 1 are unbounded: every one of the 512 start
cells, and one of the 4,096 at level 1, has a failed enclosure, which PORT-B's loop answers by bisecting. Only one finite step
follows, and it lowered the upper bound by 0.1075 decades (against 0.024 at (1, D_A) and 0.0094 at (2, D_A) on their last
step). The loop stops at its third level once no cell is infinite, so the value above is a valid upper bound but a loose one.
How much of the +0.77 is query slack is measured in the rerun below with six levels.

The proved W's cell is u ∈ [−1.1325, −1.1151], v ∈ [3.3125, 3.40625], so τ₁ ∈ [−1.1044, −1.0860]: it straddles τ₁ = u*, the
same face where the stub's supremum sits.

Costs: wpfrun with the node stage 124.2 s CPU, 748 s wall, VmHWM 592 MB (16,206 cover cells; the node stage 1.0 s).

**Rerun with six query levels** (`WPF_QMIN=6`; the three-level outputs are kept as `out/q3_*`). Same cover, same node stage
(the node table is identical), more refinement of the hottest cells:

| W, record normalisation (log10) | value | minus the stub's text W (U) | minus the record |
|---|---|---|---|
| proved letter-free parts, text factor, 6 levels | 18.624869 | +0.6959 | +0.6356 |
| proved letter-free parts, PORT-B's factor, 6 levels | 18.624944 | +0.6959 | +0.6357 |
| the same, 3 levels (above) | 18.701343 | +0.7723 | +0.7121 |

- query: 7 levels, 512 → 4,365 cells; levels 0 and 1 unbounded as before, then falls of 0.1075, 0.0403, 0.0178 and 0.0184
  decades. Three more levels took off 0.0765 decades, and the last step still moved 0.018: the bound is valid and still
  not converged.
- entry cell ratios 2.17 … 15.4 (none below 1); at the proved W 𝔨_rec leads (0.007782 against 𝔤₁C_S^h 0.004155, C₁ 0.004088).
- the cell of the six-level W is u ∈ [−1.1325, −1.1151], v ∈ [3.40625, 3.5]: τ₁ ∈ [−1.1034, −1.0851] and τ₂ ∈ [3.4949,
  3.5889], so it straddles both τ₁ = u* and τ₂ = v*, the corner of D^κ.
- Costs: 116.2 s CPU, 668 s wall, VmHWM 591 MB.

So at (1, D*) the rise over the stub is **+0.70 decades at six levels** (+0.77 at three); at least 0.08 decades of the
three-level figure was query slack.
