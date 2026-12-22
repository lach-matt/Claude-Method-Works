
#### 4.4a (2, D*) with the proved letter-free parts (six query levels)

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

The dump's qm_ equals (C2(0, μ⁻², μ⁻¹)/C2(0, 1, 1))^(1/2) from the evaluator's `ceq.py` with its J2MAX = 80,000
(0.030200255253411117) to every digit, and the record's lsupW is the node maximum plus log10 qm_ to 10⁻¹².

**What changes (signed and sized).** W rises by **+0.8550 decades** over the stub's text W (+0.8585 over the record). At the
nodes every quantity rises and none falls: C_S^f +0.24 to +0.81, C_S^h +0.37 to +0.81, C_P⁰ +0.36 to +0.80, C₁ +0.16 to +0.91,
𝔨_rec +0.18 to +0.91, the entry +0.18 to +0.91 decades. Every query cell's proved upper end is 2.6 to 11.8 times the
evaluator's largest node value in it (none below 1). The attribution is that of §4.1a; not decomposed further. The leaf's
𝔰₁ (5.012·10⁻⁵) is below the evaluator's HMAX (1.736·10⁻⁴) here, which lowers 𝔵^Π on the proved side; it does not show
as a fall anywhere.

**The query, run to six levels, still moves.** Level 0 is unbounded (all 512 start cells have a failed enclosure); after it
the upper bound fell by 0.0550, 0.0160, 0.0179, 0.0359 and 0.0246 decades. The fall does not shrink geometrically, because the
loop bisects only the 16 largest finite cells per level and the supremum sits on a face many cells wide. The value is a
valid upper bound; how far it is from the supremum over the chart is not known (no lower bound was computed; §6, item 6).

The proved W's cell is u ∈ [−1.1755, −1.1325], v ∈ [3.3125, 3.5], so τ₁ ∈ [−1.1474, −1.1025] and τ₂ ∈ [3.4007, 3.5887]: it
straddles τ₂ = v* = 7/2, not τ₁ = u*, where the stub's supremum sits. Since the query has not converged, the cell with the
largest upper bound need not hold the supremum; this is recorded, not read as a move of the maximiser.

Costs: wpfrun with the node stage and six query levels 194.2 s CPU, 1,098 s wall, VmHWM 625 MB (33,288 cover cells; the node
stage 0.7 s).
