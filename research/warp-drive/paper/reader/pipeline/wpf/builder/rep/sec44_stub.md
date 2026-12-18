### 4.4 (2, D*): μ = 3·10⁻⁶, θ = 0.875, s_b = 10⁻⁴, x = 0.45, t₂ = 0.03, 𝔰₁ (leaf) = 5.01231·10⁻⁵

The record: the dump run (`ev/levelV_s2_4_-1.1_vq_dDK_WPF.json`, md5 29d7223e) equals COMB27's record (69c73bb4) in all 18
lsupW leaves, with a difference of exactly 0. The evaluator's HMAX is 1.73554·10⁻⁴, as at (1, D*).

**Leaf by leaf** (`out/val_s2_S.json`):

Dump: `wpfdump_s2_-1.1_mu3e-06_t0.00128916_0.03_sb0.0001_th0.875_x0.45_s1.npz`, 26640 nodes, μ = 3e-06, x = 0.45.

| quantity | nodes | text/evaluator − 1 (min … max) | outside the interval | attribution |
|---|---|---|---|---|
| ϖ₁ (5794) | 26640 | to 3e-15 | 0 | none (rounding) |
| ϖ′ (6523–6524) | 26640 | to 3e-15 | 0 | none (rounding) |
| α^(N−1,μ) (5644) | 26640 | to 2e-15 | 0 | none (rounding) |
| α^ℵ (11891), a_∅ = 0, against the evaluator's row-0 formula | 26640 | to 1e-16 | — | none (rounding) |
| α^ℵ against alk_ev (derived by subtraction) | 26640 | -1.805e-07 … +1.310e-07 | 26523 | evaluator: alk_ev is K1M minus the rest; the column is the cancellation |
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
| 𝔩_D^Π, n = 1 (10834) | 26640 | -1.490e-04 … -1.490e-04 | — | evaluator: its 𝔵^Π is 𝔵^ψ + HMAX, the text's 𝔵^ψ + 𝔰₁(1 − 𝔵^ψ); valid, larger |
| 𝔩_D^Π, n = 7 | 26640 | -1.490e-04 … -1.490e-04 | — | as n = 1 |
| 𝔩_J^(∂′), n = 1 (10835, 10875) | 26640 | -6.930e-05 … -3.413e-05 | — | evaluator: the same 𝔵^Π, through the 𝔵^Π(k₁^r − k₁^(D,r)) term |
| 𝔩_J^(∂′), n = 7 | 26640 | -9.767e-05 … -4.849e-05 | — | as n = 1 |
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

- υ at the nodes (least over UGR): median 0.06886, range 0.02041 … 0.252.
- 𝔟_Π ≤ 𝔟_o at the fraction 1 (n = 1) and 1 (n = 7) of the nodes.
- 𝔵^ψ = 0.00105461, 𝔵^ψ_q = 0.0198805, 𝔰₁ in the comparison = HMAX = 0.000173554.
- max over the nodes of ln(μ⁻²e^(φ/2)E): text 36.8519198348912, evaluator 36.8519198348912, difference 0; log10 W at the nodes 16.0045854318342.
- lead fractions at the nodes: C_P⁰ 0.373, C₁ 0.000, 𝔨_rec 0.627; at the node of W the lead is krec (C_P⁰ 0.03891, C₁ 0.07916, 𝔨_rec 0.1714).
- G6_f2o_text_over_ev: 1.121 … 17.99 (median 2.918); text ≤ 𝔣₂ everywhere: True.
- G6_f2i_text_over_ev: 5.144 … 14.91 (median 8.609); text ≤ 𝔣₂ everywhere: True.
- validate CPU 1.68 s.

**What the leaf table shows.** The same two differences as in the other three cases, both the evaluator's and both valid:
1. **𝔩_D^Π and 𝔩_J^(∂′): the text is below by 1.49·10⁻⁴ and 0.3–1.0·10⁻⁴.** The relative difference in 𝔩_D^Π is
   HMAX·𝔵^ψ/(𝔵^ψ + HMAX) = 1.736·10⁻⁴ × 1.0546·10⁻³ / 1.2282·10⁻³ = 1.490·10⁻⁴, which is the measured value.
2. **α^ℵ against alk_ev: up to 1.8·10⁻⁷, 26,523 nodes outside.** The cancellation of the subtraction, larger here than in
   the other cases; through k₁^p the text's α^ℵ reproduces K1M to 3·10⁻¹⁵ with no node outside.

**𝔨_rec and W reproduce the record to float precision with the stub.** 𝔨_rec^r equals r18_obj and x_krec to 9·10⁻¹⁶, the
entry x_CP to 10⁻¹⁵; the largest node value of ln(μ⁻²e^(φ/2)E) equals w_LSUP to the last bit (difference 0.0); log10 W at
the nodes is 16.004585431834. The record's lsupW is that value plus log10 qm_ (§4.4a).

**The text's W against the record** (`bnbw.py`, same stub, the evaluator's normalisation):
- **log10 W ∈ [16.008123, 16.008166]**, which is **0.0036 decades above** the record's node maximum (16.004585).
- Over the nodes inside D^κ the record's maximum is 15.563651, 0.4409 decades lower than over all nodes.
- Split:

  | source | decades | how it was measured |
  |---|---|---|
  | the text's φ(τ₁, τ₂) against the evaluator's φ(u, v) | +0.3585 | `bnbw` tau U − `bnbw` uv U |
  | the continuous uv supremum over D^κ against the record's nodes inside D^κ | +0.0860 | `bnbw` uv U − inside-node max |
  | the record's nodes outside D^κ | −0.4409 | inside-node max − all-node max |

- **Attribution** as at (1, D*): the first two are the text's, the third the evaluator's (valid, larger for the record, not
  the text's set). The sup sits at the vertex (u, v) = (−1.12134, 2.63393), where τ₁ = u + κ′(v − ½) = −1.1000 = u*.
- Signed and sized: text − record = +0.0036 = +0.3585 + 0.0860 − 0.4409, to 10⁻⁴ (the slack). The near-cancellation is a
  coincidence of this case; the two large terms are of opposite origin.
- In D* the evaluator's grid reaches u = −1.1 and v = 3.5, and D^κ lies inside that range (u ≤ −1.1 − κ′(v − ½) ≤ −1.1 and
  v ≤ 7/2 − κ(u + 10) ≤ 7/2 on it). The one cell counted as clamped is a boundary cell whose rectangle pokes past the grid
  outside D^κ; unlike D_A, no part of D^κ is read from the clamp.

**Lead.** C_P⁰ leads at 37.3 % of the nodes and 𝔨_rec at 62.7 %; C₁ never leads. At the node of W 𝔨_rec leads (0.1714
against C_P⁰ 0.0389 and C₁ 0.0792). υ at the nodes: median 0.0689, range 0.0204–0.252; 32 grid values are in use.

**G6.** 𝔞_o, 𝔞_i reproduce e_ao, e_ai to 2·10⁻¹⁵ with no node outside; 𝔣₂^o, 𝔣₂^i ≤ 𝔣₂ everywhere. Their ratios to the
evaluator's post-n-rule arrays (1.12–18.0 and 5.1–14.9) are those of (1, D*) to four digits, as (2, D_A)'s are (1, D_A)'s;
consistent with Ω̂ entering the ratio only as a common factor; not checked further.

| bnbw | mode | tol, max levels | log10 [L, U] | slack (decades) | cells (level 0) | stop | lower bound at | CPU loop / total (s) | RSS MB |
|---|---|---|---|---|---|---|---|---|---|
| bnbw_s2_S_tau_tol0.0001_L18_argmin.json | tau | 0.0001, 18 | [16.008123, 16.008166] | 9.87e-05 | 1656 (1485) | tol | vertex (-1.12134, 2.63393) | 1.25 / 2.90 | 377 |
| bnbw_s2_S_tau_tol0.001_L14_argmin.json | tau | 0.001, 14 | [16.008123, 16.008548] | 0.000978 | 1587 (1485) | tol | vertex (-1.12134, 2.63393) | 1.12 / 2.73 | 377 |
| bnbw_s2_S_uv_tol0.001_L14_argmin.json | uv | 0.001, 14 | [15.649207, 15.649617] | 0.000945 | 1635 (1485) | tol | vertex (-1.12134, 2.63393) | 1.11 / 2.77 | 377 |

T7 at this case (U in units of the reference run's L*):

| stop | cells | U / L* | U ≥ L* | U ≥ U_ref |
|---|---|---|---|---|
| ref (tol 1e-4) | 1656 | 1.000099 | — | — |
| levels0 (levels) | 1485 | 1.189223 | True | True |
| levels2 (levels) | 1503 | 1.048717 | True | True |
| cells900 (cells) | 1485 | 1.189223 | True | True |
| cpu0 (cpu) | 1485 | 1.189223 | True | True |
| tol1e2 (tol) | 1526 | 1.007910 | True | True |
| control: φ at the lowest corner | — | 0.824437 | caught: True | — |

Selftest T1–T5: all true; T6 10 of 10 mutants caught (log10 deviations varpip 0.012, K_rec^r 0.014, k1^p 1.4e-06, l_J^Theta 0.003, k_rec 0.012, entry 0.0085, a_C^aleph 7.1e-05, a_A 0.15, C_1 1.2, a_o 0.0014).
