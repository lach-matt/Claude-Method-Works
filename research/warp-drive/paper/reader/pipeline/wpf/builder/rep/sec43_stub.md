### 4.3 (1, D*): μ = 10⁻⁶, θ = 0.75, s_b = 10⁻³, x = 0.65, t₂ = 0.1, 𝔰₁ (leaf) = 1.73554·10⁻⁴

The record: the dump run (`ev/levelV_s1_4_-1.1_vq_dDK_WPF.json`, md5 2741e623) equals COMB27's record (cd280b4c) in all 18
lsupW leaves, with a difference of exactly 0. Here the evaluator's HMAX equals the leaf's 𝔰₁ (1.73554·10⁻⁴).

**Leaf by leaf** (`out/val_s1_S.json`):

Dump: `wpfdump_s1_-1.1_mu1e-06_t0.0042972_0.1_sb0.001_th0.75_x0.65_s1.npz`, 26640 nodes, μ = 1e-06, x = 0.65.

| quantity | nodes | text/evaluator − 1 (min … max) | outside the interval | attribution |
|---|---|---|---|---|
| ϖ₁ (5794) | 26640 | to 4e-15 | 0 | none (rounding) |
| ϖ′ (6523–6524) | 26640 | to 4e-15 | 0 | none (rounding) |
| α^(N−1,μ) (5644) | 26640 | to 2e-15 | 0 | none (rounding) |
| α^ℵ (11891), a_∅ = 0, against the evaluator's row-0 formula | 26640 | to 1e-16 | — | none (rounding) |
| α^ℵ against alk_ev (derived by subtraction) | 26640 | -1.376e-08 … +1.470e-08 | 26476 | evaluator: alk_ev is K1M minus the rest; the column is the cancellation |
| 𝔞_𝔄(B), |B| = 1 (11912–11916) | 26640 | to 2e-15 | — | none (rounding) |
| 𝔞_𝔄(𝔚), n = 7 (11912–11916) | 26640 | to 2e-15 | — | none (rounding) |
| 𝔞_𝔄(𝔙), j = 2 (11912–11916) | 26640 | to 2e-15 | — | none (rounding) |
| 𝔨_♯ (6627) | 1 | to 9e-16 | 0 | none (rounding) |
| 𝔨_tr² (8473) | 1 | to 1e-15 | 0 | none (rounding) |
| K_rec^r (8486–8487) | 26640 | to 5e-15 | 0 | none (rounding) |
| 𝔯_♯ (6627) | 26640 | to 4e-16 | 0 | none (rounding) |
| k₁^(N−1,μ,p) (6865) | 26640 | to 2e-15 | 0 | none (rounding) |
| k₁^(N−1,μ,p) with the text's α^ℵ | 26640 | to 3e-15 | 0 | none (rounding) |
| k₁^(N−1,ν,p) | 26640 | to 3e-15 | 0 | none (rounding) |
| k₁^(N−1,μ,r) (8544) | 26640 | to 1e-15 | 0 | none (rounding) |
| 𝔩_D^Θ, n = 1 (10890) | 26640 | to 7e-16 | 0 | none (rounding) |
| 𝔩_J^Θ, n = 1 (10891–10892) | 26640 | to 2e-15 | 0 | none (rounding) |
| 𝔩_D^Θ, n = 7 | 26640 | to 7e-16 | 0 | none (rounding) |
| 𝔩_J^Θ, n = 7 | 26640 | to 2e-15 | 0 | none (rounding) |
| 𝔩_D^Π, n = 1 (10834) | 26640 | -1.401e-04 … -1.401e-04 | — | evaluator: its 𝔵^Π is 𝔵^ψ + HMAX, the text's 𝔵^ψ + 𝔰₁(1 − 𝔵^ψ); valid, larger |
| 𝔩_D^Π, n = 7 | 26640 | -1.401e-04 … -1.401e-04 | — | as n = 1 |
| 𝔩_J^(∂′), n = 1 (10835, 10875) | 26640 | -7.557e-05 … -3.584e-05 | — | evaluator: the same 𝔵^Π, through the 𝔵^Π(k₁^r − k₁^(D,r)) term |
| 𝔩_J^(∂′), n = 7 | 26640 | -1.037e-04 … -4.984e-05 | — | as n = 1 |
| 𝔩^Ω(𝔙) (11227–11229) | 26640 | to 1e-15 | 0 | none (rounding) |
| C₁^Π bracket, n = 1 (10882–10884) | 26640 | to 4e-15 | — | none (rounding) |
| C₁^Π bracket, n = 7 | 26640 | to 4e-15 | — | none (rounding) |
| 𝔨_rec^r (8683) against r18_obj | 26640 | to 9e-16 | 0 | none (rounding) |
| 𝔨_rec^r against x_krec | 26640 | to 9e-16 | 0 | none (rounding) |
| entry (6415, 9566–9568) | 26640 | to 1e-15 | 0 | none (rounding) |
| 𝔞_o (5832 → 11966) | 26640 | to 2e-15 | 0 | none (rounding) |
| 𝔞_i | 26640 | to 2e-15 | 0 | none (rounding) |
| 𝔣₀·C_P^v term of 𝔞_o | 26640 | to 1e-15 | 0 | none (rounding) |
| 𝔎 read back from 𝔞_i equals 𝔞_o's | 26640 | to 7e-16 | — | none (rounding) |

- υ at the nodes (least over UGR): median 0.07468, range 0.016 … 0.6667.
- 𝔟_Π ≤ 𝔟_o at the fraction 1 (n = 1) and 1 (n = 7) of the nodes.
- 𝔵^ψ = 0.000727572, 𝔵^ψ_q = 0.0221195, 𝔰₁ in the comparison = HMAX = 0.000173554.
- max over the nodes of ln(μ⁻²e^(φ/2)E): text 45.1963171821596, evaluator 45.1963171821596, difference 0; log10 W at the nodes 19.6285111545611.
- lead fractions at the nodes: C_P⁰ 0.397, C₁ 0.000, 𝔨_rec 0.603; at the node of W the lead is krec (C_P⁰ 0.03266, C₁ 0.04093, 𝔨_rec 0.07847).
- G6_f2o_text_over_ev: 1.121 … 17.99 (median 2.918); text ≤ 𝔣₂ everywhere: True.
- G6_f2i_text_over_ev: 5.144 … 14.91 (median 8.609); text ≤ 𝔣₂ everywhere: True.
- validate CPU 1.78 s.

**What the leaf table shows.** The same two differences as in D_A, both the evaluator's:
1. **𝔩_D^Π and 𝔩_J^(∂′): the text is below by 1.4·10⁻⁴ and 0.4–1.0·10⁻⁴.** The evaluator's 𝔵^Π = 𝔵^ψ + HMAX against the
   text's 𝔵^ψ + 𝔰₁(1 − 𝔵^ψ) (10830), fed the same HMAX. 𝔩_D^Π is proportional to 𝔵^Π, so the relative difference is
   𝔰₁𝔵^ψ/(𝔵^ψ + 𝔰₁) = 1.736·10⁻⁴ × 7.276·10⁻⁴ / 9.011·10⁻⁴ = 1.401·10⁻⁴, which is the measured value. Valid, larger.
2. **α^ℵ against alk_ev: up to 1.5·10⁻⁸, 26,476 nodes outside.** The cancellation of the subtraction; through k₁^p the text's
   α^ℵ reproduces K1M to 3·10⁻¹⁵ with no node outside, and formula against formula the ratio is exactly 1.

**𝔨_rec and W reproduce the record to float precision with the stub.** 𝔨_rec^r equals r18_obj and x_krec to 9·10⁻¹⁶, the
entry x_CP to 1.3·10⁻¹⁵; the largest node value of ln(μ⁻²e^(φ/2)E) equals w_LSUP to the last bit (difference 0.0); log10 W
at the nodes is 19.628511154561053. The record's lsupW = 17.989240466287 is that value plus log10 qm_ (qm_ =
0.022947179441013585 at μ = 10⁻⁶).

**The text's W against the record** (`bnbw.py`, same stub, the evaluator's normalisation):
- **log10 W ∈ [19.568241, 19.568276]**, which is **0.0602 decades below** the record's node maximum (19.628511).
- The record's maximum is at a node outside D^κ: over the nodes inside D^κ it is 18.762336, 0.8662 decades lower.
- Split:

  | source | decades | how it was measured |
  |---|---|---|
  | the text's φ(τ₁, τ₂) against the evaluator's φ(u, v) | +0.7793 | `bnbw` tau U − `bnbw` uv U |
  | the continuous uv supremum over D^κ against the record's nodes inside D^κ | +0.0266 | `bnbw` uv U − inside-node max |
  | the record's nodes outside D^κ | −0.8662 | inside-node max − all-node max |

- **Attribution.** The +0.7793 and the +0.0266 are the text's: its weight is φ(τ₁, τ₂), and the sup sits on τ₁ = u* at the
  vertex (u, v) = (−1.12911, 3.41127), where τ₁ = u + κ′(v − ½) reaches u* = −1.1 while u is still 0.029 short of it and Φ_o
  is steep (SLAB-G measured the same effect on S_F, 0.29–0.73 decades in D*). The −0.8662 is the evaluator's: its supremum
  runs over grid nodes outside D^κ, which is valid (larger) for the record and is not the text's set.
- Signed and sized: text − record = −0.0602 = +0.7793 + 0.0266 − 0.8662, to 10⁻⁴ (the slack).
- In D* the evaluator's grid reaches u = −1.1 and v = 3.5, and D^κ lies inside that range (u ≤ −1.1 − κ′(v − ½) ≤ −1.1 and
  v ≤ 7/2 − κ(u + 10) ≤ 7/2 on it). The one cell counted as clamped is a boundary cell whose rectangle pokes past the grid
  outside D^κ; unlike D_A, no part of D^κ is read from the clamp.

**Lead.** C_P⁰ leads at 39.7 % of the nodes and 𝔨_rec at 60.3 %; C₁ never leads. At the node of W 𝔨_rec leads (0.0785
against C_P⁰ 0.0327 and C₁ 0.0409). υ at the nodes: median 0.0747, range 0.0160–0.667; 47 of the 145 grid values are in use.

**G6.** 𝔞_o, 𝔞_i reproduce e_ao, e_ai to 2·10⁻¹⁵ with no node outside; 𝔣₂^o, 𝔣₂^i ≤ 𝔣₂ everywhere; their ratios to the
evaluator's post-n-rule arrays are 1.12–18.0 and 5.1–14.9.

| bnbw | mode | tol, max levels | log10 [L, U] | slack (decades) | cells (level 0) | stop | lower bound at | CPU loop / total (s) | RSS MB |
|---|---|---|---|---|---|---|---|---|---|
| bnbw_s1_S_tau_tol0.0001_L18_argmin.json | tau | 0.0001, 18 | [19.568241, 19.568276] | 8.17e-05 | 1561 (1485) | tol | vertex (-1.12911, 3.41127) | 1.63 / 3.44 | 413 |
| bnbw_s1_S_tau_tol0.001_L14_argmin.json | tau | 0.001, 14 | [19.568112, 19.568400] | 0.000663 | 1539 (1485) | tol | vertex (-1.12911, 3.41077) | 1.55 / 3.35 | 413 |
| bnbw_s1_S_uv_tol0.001_L14_argmin.json | uv | 0.001, 14 | [18.788531, 18.788962] | 0.000994 | 1798 (1485) | tol | vertex (-1.12911, 3.41123) | 1.85 / 3.63 | 413 |

T7 at this case (U in units of the reference run's L*):

| stop | cells | U / L* | U ≥ L* | U ≥ U_ref |
|---|---|---|---|---|
| ref (tol 1e-4) | 1561 | 1.000082 | — | — |
| levels0 (levels) | 1485 | 1.067873 | True | True |
| levels2 (levels) | 1515 | 1.016532 | True | True |
| cells900 (cells) | 1485 | 1.067873 | True | True |
| cpu0 (cpu) | 1485 | 1.067873 | True | True |
| tol1e2 (tol) | 1514 | 1.004477 | True | True |
| control: φ at the lowest corner | — | 0.924286 | caught: True | — |

Selftest T1–T5: all true; T6 10 of 10 mutants caught (log10 deviations varpip 0.012, K_rec^r 0.016, k1^p 9.3e-07, l_J^Theta 0.0032, k_rec 0.0079, entry 0.0095, a_C^aleph 0.00012, a_A 0.15, C_1 1.3, a_o 0.00094).
