### 4.2 (2, D_A): μ = 3·10⁻⁵, θ = 0.75, s_b = 10⁻⁴, x = 0.25, t₂ = 0.01, 𝔰₁ (leaf) = 4.87235·10⁻⁵

The record: the dump run (`ev/levelV_s2_4_-2.0_vq_dDK_WPF.json`, md5 6d301ab3) equals COMB27's record (78a135c4) in all 18
lsupW leaves, with a difference of exactly 0.

**Leaf by leaf** (`out/val_s2_A.json`):

Dump: `wpfdump_s2_-2.0_mu3e-05_t0.00187086_0.01_sb0.0001_th0.75_x0.25_s1.npz`, 13320 nodes, μ = 3e-05, x = 0.25.

| quantity | nodes | text/evaluator − 1 (min … max) | outside the interval | attribution |
|---|---|---|---|---|
| ϖ₁ (5794) | 13320 | to 3e-15 | 0 | none (rounding) |
| ϖ′ (6523–6524) | 13320 | to 4e-15 | 0 | none (rounding) |
| α^(N−1,μ) (5644) | 13320 | to 2e-15 | 0 | none (rounding) |
| α^ℵ (11891), a_∅ = 0, against the evaluator's row-0 formula | 13320 | to 1e-16 | — | none (rounding) |
| α^ℵ against alk_ev (derived by subtraction) | 13320 | -1.132e-08 … +9.534e-09 | 13270 | evaluator: alk_ev is K1M minus the rest; the column is the cancellation |
| 𝔞_𝔄(B), |B| = 1 (11912–11916) | 13320 | to 2e-15 | — | none (rounding) |
| 𝔞_𝔄(𝔚), n = 7 (11912–11916) | 13320 | to 2e-15 | — | none (rounding) |
| 𝔞_𝔄(𝔙), j = 2 (11912–11916) | 13320 | to 2e-15 | — | none (rounding) |
| 𝔨_♯ (6627) | 1 | to 9e-16 | 0 | none (rounding) |
| 𝔨_tr² (8473) | 1 | to 1e-15 | 0 | none (rounding) |
| K_rec^r (8486–8487) | 13320 | to 5e-15 | 0 | none (rounding) |
| 𝔯_♯ (6627) | 13320 | to 4e-16 | 0 | none (rounding) |
| k₁^(N−1,μ,p) (6865) | 13320 | to 2e-15 | 0 | none (rounding) |
| k₁^(N−1,μ,p) with the text's α^ℵ | 13320 | to 3e-15 | 0 | none (rounding) |
| k₁^(N−1,ν,p) | 13320 | to 3e-15 | 0 | none (rounding) |
| k₁^(N−1,μ,r) (8544) | 13320 | to 9e-16 | 0 | none (rounding) |
| 𝔩_D^Θ, n = 1 (10890) | 13320 | to 4e-16 | 0 | none (rounding) |
| 𝔩_J^Θ, n = 1 (10891–10892) | 13320 | to 2e-15 | 0 | none (rounding) |
| 𝔩_D^Θ, n = 7 | 13320 | to 4e-16 | 0 | none (rounding) |
| 𝔩_J^Θ, n = 7 | 13320 | to 2e-15 | 0 | none (rounding) |
| 𝔩_D^Π, n = 1 (10834) | 13320 | -5.044e-04 … -5.044e-04 | — | evaluator: its 𝔵^Π is 𝔵^ψ + HMAX, the text's 𝔵^ψ + 𝔰₁(1 − 𝔵^ψ); valid, larger |
| 𝔩_D^Π, n = 7 | 13320 | -5.044e-04 … -5.044e-04 | — | as n = 1 |
| 𝔩_J^(∂′), n = 1 (10835, 10875) | 13320 | -2.108e-04 … -1.009e-04 | — | evaluator: the same 𝔵^Π, through the 𝔵^Π(k₁^r − k₁^(D,r)) term |
| 𝔩_J^(∂′), n = 7 | 13320 | -3.592e-04 … -2.011e-04 | — | as n = 1 |
| 𝔩^Ω(𝔙) (11227–11229) | 13320 | to 1e-15 | 0 | none (rounding) |
| C₁^Π bracket, n = 1 (10882–10884) | 13320 | to 4e-15 | — | none (rounding) |
| C₁^Π bracket, n = 7 | 13320 | to 4e-15 | — | none (rounding) |
| 𝔨_rec^r (8683) against r18_obj | 13320 | to 1e-15 | 0 | none (rounding) |
| 𝔨_rec^r against x_krec | 13320 | to 1e-15 | 0 | none (rounding) |
| entry (6415, 9566–9568) | 13320 | to 1e-15 | 0 | none (rounding) |
| 𝔞_o (5832 → 11966) | 13320 | to 2e-15 | 0 | none (rounding) |
| 𝔞_i | 13320 | to 2e-15 | 0 | none (rounding) |
| 𝔣₀·C_P^v term of 𝔞_o | 13320 | to 1e-15 | 0 | none (rounding) |
| 𝔎 read back from 𝔞_i equals 𝔞_o's | 13320 | to 7e-16 | — | none (rounding) |

- υ at the nodes (least over UGR): median 0.04591, range 0.02603 … 0.112.
- 𝔟_Π ≤ 𝔟_o at the fraction 1 (n = 1) and 1 (n = 7) of the nodes.
- 𝔵^ψ = 0.00154019, 𝔵^ψ_q = 0.0191948, 𝔰₁ in the comparison = HMAX = 0.000749989.
- max over the nodes of ln(μ⁻²e^(φ/2)E): text 25.5962611106309, evaluator 25.5962611106309, difference 3.55e-15; log10 W at the nodes 11.1163149577018.
- lead fractions at the nodes: C_P⁰ 0.601, C₁ 0.000, 𝔨_rec 0.399; at the node of W the lead is krec (C_P⁰ 0.03757, C₁ 0.04425, 𝔨_rec 0.07679).
- G6_f2o_text_over_ev: 2.223 … 15.86 (median 8.725); text ≤ 𝔣₂ everywhere: True.
- G6_f2i_text_over_ev: 4.405 … 7.113 (median 5.591); text ≤ 𝔣₂ everywhere: True.
- validate CPU 0.85 s.

**What the leaf table shows.** The same two differences as at (1, D_A), both the evaluator's and both valid:
1. **𝔩_D^Π and 𝔩_J^(∂′): the text is below the evaluator by 5.0·10⁻⁴ and 1.0–3.6·10⁻⁴ (relative).** The evaluator's
   𝔵^Π = 𝔵^ψ + HMAX (HMAX = 7.5·10⁻⁴) against the text's 𝔵^ψ + 𝔰₁(1 − 𝔵^ψ) (10830), fed the same HMAX. The ratio is larger
   than at (1, D_A) because 𝔵^ψ is larger (1.54·10⁻³ against 6.6·10⁻⁴).
2. **α^ℵ against alk_ev: up to 1.1·10⁻⁸, with 13,270 nodes outside the interval.** alk_ev is recovered from K1M by
   subtraction and the subtraction cancels; formula against the evaluator's own formula the ratio is exactly 1, and through
   k₁^p, where nothing is subtracted, the text's α^ℵ reproduces K1M to 3·10⁻¹⁵ with no node outside.

**𝔨_rec and W reproduce the record to float precision with the stub.**
- 𝔨_rec^r equals r18_obj and x_krec to 10⁻¹⁵; the entry equals x_CP to 10⁻¹⁵.
- The largest node value of ln(μ⁻²e^(φ/2)E) differs from the evaluator's w_LSUP by 3.6·10⁻¹⁵ (one or two units in the last
  place of a number near 25.6); log10 W at the nodes is 11.116314957701794 in the evaluator's normalisation.
- The record's lsupW = 9.846328691925 is that value plus log10 qm_ = −1.2699862658 (qm_ = 0.0537048779848882 =
  (C2(0, μ⁻², μ⁻¹)/C2(0, 1, 1))^(1/2) at μ = 3·10⁻⁵, recomputed with `ceq.py`), to the last printed digit.

**The text's W against the record** (`bnbw.py`, same stub; the evaluator's normalisation, add log10 qm_ for the record's):
- **log10 W ∈ [11.183277, 11.183309]**, **+0.0670 decades above** the record's node maximum (11.116315).
- The record's maximising node lies inside D^κ here (its maximum over all nodes equals its maximum over the nodes inside,
  11.116315), so the split has no third term:

  | source | decades | how it was measured |
  |---|---|---|
  | the text's φ(τ₁, τ₂) against the evaluator's φ(u, v) | +0.0649 | `bnbw` tau U − `bnbw` uv U |
  | the continuous uv supremum over D^κ against the record's nodes | +0.0021 | `bnbw` uv U − the record's node max |

- **Caution: both suprema sit in the band the evaluator's grid does not reach.** The sup is at the vertex (u, v) =
  (−2.02135, 2.63393); the grid stops at u = −2.0228, and on (−2.0228, −2] the stub holds the last node's values while φ
  keeps rising (185 clamped cells in the tau run, 106 in the uv run). The +0.0021 and the location are readings of the
  clamped stub; what the letters do in the band is WP-D's to say (§6, item 7).
- Attribution, all to the text: text − record = +0.0670 = +0.0649 + 0.0021, to 10⁻⁴ (the slack).

**Lead.** C_P⁰ leads at 60.1 % of the nodes and 𝔨_rec at 39.9 %; C₁ never leads. At the node of W 𝔨_rec leads (0.0768 against
C_P⁰ 0.0376 and C₁ 0.0442). υ at the nodes: median 0.0459, range 0.0260–0.112; 19 of the 145 grid values are in use.

**G6.** 𝔞_o and 𝔞_i reproduce e_ao and e_ai to 2·10⁻¹⁵ with no node outside; 𝔣₂^o, 𝔣₂^i ≤ 𝔣₂ everywhere (the ratios to the
evaluator's post-n-rule arrays, 2.223–15.86 and 4.405–7.113, equal (1, D_A)'s to four digits; the evaluator's c array is
identical in the two seeds (checked) while λ_M, R and Ω̂² differ, which is consistent with Ω̂ entering the ratio only as a
common factor; that was not checked further).

| bnbw | mode | tol, max levels | log10 [L, U] | slack (decades) | cells (level 0) | stop | lower bound at | CPU loop / total (s) | RSS MB |
|---|---|---|---|---|---|---|---|---|---|
| bnbw_s2_A_tau_tol0.0001_L18_argmin.json | tau | 0.0001, 18 | [11.183277, 11.183309] | 7.34e-05 | 1057 (846) | tol | vertex (-2.02135, 2.63393) | 0.61 / 1.52 | 189 |
| bnbw_s2_A_tau_tol0.001_L14_argmin.json | tau | 0.001, 14 | [11.183238, 11.183647] | 0.000944 | 961 (846) | tol | vertex (-2.02138, 2.63393) | 0.53 / 1.43 | 189 |
| bnbw_s2_A_uv_tol0.001_L14_argmin.json | uv | 0.001, 14 | [11.117985, 11.118368] | 0.000882 | 981 (846) | tol | vertex (-2.02138, 2.63393) | 0.52 / 1.41 | 189 |

T7 at this case (U in units of the reference run's L*):

| stop | cells | U / L* | U ≥ L* | U ≥ U_ref |
|---|---|---|---|---|
| ref (tol 1e-4) | 1057 | 1.000073 | — | — |
| levels0 (levels) | 846 | 1.108771 | True | True |
| levels2 (levels) | 875 | 1.028313 | True | True |
| cells900 (cells) | 875 | 1.028313 | True | True |
| cpu0 (cpu) | 846 | 1.108771 | True | True |
| tol1e2 (tol) | 894 | 1.007310 | True | True |
| control: φ at the lowest corner | — | 0.996203 | caught: True | — |

Selftest T1–T5: all true; T6 10 of 10 mutants caught (log10 deviations varpip 0.012, K_rec^r 0.0084, k1^p 4.9e-06, l_J^Theta 0.0021, k_rec 0.028, entry 0.0083, a_C^aleph 3.6e-05, a_A 0.15, C_1 1, a_o 0.00095).

#### 4.2a (2, D_A) with the proved letter-free parts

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

**What changes (signed and sized).** W rises by **+0.7977 decades** over the stub's text W (+0.8647 over the record). At the
nodes every quantity rises and none falls: C_S^f +0.21 to +0.61, C_S^h +0.36 to +0.57, C_P⁰ +0.35 to +0.56, C₁ +0.12 to +0.80,
𝔨_rec +0.14 to +0.81, the entry +0.15 to +0.81 decades. Every query cell's proved upper end is 3.0 to 9.7 times the
evaluator's largest node value in it. The attribution is that of §4.1a: PORT-B's enclosures at PORT-B's choices against the
evaluator's point floats at its own; neither is in error; not decomposed further. The proved W's cell touches u* = −2
(u ∈ [−2.147, −2], v ∈ [3.125, 3.3125]), so the clamped band enters it through the stub letters. The query's upper bound
fell by 0.0395, 0.0974 and 0.0094 decades over its three refinements; no lower bound was computed.

Costs: wpfrun with the node stage 256.3 s CPU, 1,452 s wall, VmHWM 428 MB (47,313 cover cells; the node stage 0.6 s).
