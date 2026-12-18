## 1. The gate (record: S-H123 §7) and what was done

**The gate.**
- Write Lemma F at levels 0 and 3 as explicit rate formulas in ĝ's jets.
- Evaluate F₀², F₃² and G on the seed over D\*, on the Π approximant, and on a provisional double-precision approximant
  on D\*.
- **GO for D\*** if F₃²G ≤ 10^{25}; **STOP at D_A** if F₃²G > 10^{35}; in between, say what it would take.

**Here.**
- Lemma F is written out at both levels (§§2–3) with every constant explicit or a named supremum of ĝ's jets.
- The lower-order coupling is analysed term by term (§4), and G is given explicitly (§5).
- Everything is evaluated in floating point on the three backgrounds and on five values of u\* (§§6–7).
- The coordinator's two additions (chains, the weighted norm, geometric partitions) have their own section (§8).
- The L2/L9 requirements are in §9.

**The numerical machinery (computed).**
- Exact truncated-Taylor jets of the five fields give ĝ, its Christoffels and Riemann tensor, the X-adapted frame, π^X,
  the frame connection and the operators on Sym² at every node.
- The bulk form of Lemma F0.3 is sampled pointwise. The rates come from an LP; the zeroth-order weights from an outer
  search.
- Seed controls (all to rounding): |Riem| = √72/R⁴, Ric = 0, π^T = 0, |a| = 1/(R³√f), K = 0, λ_𝒜 = 2|a|; π^{E_ab} = 0
  for all six rotations; λ_M = R².

## 7. The u\* sweep (computed; the seed over [−10, u\*] × [½, 7/2], and the D\* approximant restricted to u ≤ u\*)

{{SWEEP}}

Reading the table:
- On the seed the gate is passed by 17–20 decades at every u\*.
- On the approximant the wave's surcharge grows quickly toward u\*: level 0 goes from 6.75 at u\* = −2 to 12.66 at
  −1.1, and level 3 (same level) from 9.35 to 20.06. This follows the curvature of the wave at the envelope's peak near
  the horizon.
- The conservative F₃²G crosses 10^{25} at u\* ≈ {{ULINE}} and stays below 10^{35} up to −1.1.
- The same-level floor stays below 10^{25} throughout.
- M_w is 6.6–12.3 decades below M₁, the factor F of §8.

## 8.4 Chains on the measured rates (computed)

All multipliers are per unit of the local quadratic constant g (closing iff M·(δ + ε)·g < 1). The chains are strips in
u, [u_{k−1}, u_k] × [½, v\*], each with its own LP rates (zeroth-order weights fixed), flux constant 1, and the face
factor (1 + θ).

**The seed over D\*, level 0.**

| scheme | M | pieces |
|---|---|---|
| single rectangle (M₁ = 4F²S) | 2.3 × 10⁶ | 1 |
| weighted norm (M_w = 4√2 S_F) | 1.9 × 10³ | — |
| optimal tight chain, θ = 1 | 7.8 × 10⁵ | 2: [−10, −1.129], [−1.129, −1.1] |
| optimal chain, θ = ½ and ¼ | 1.4 × 10⁶, 2.3 × 10⁶ | 2 |
| dyadic (ratio ½ in ln F), 2 / 3 / 4 pieces | 1.4 × 10⁶ / 7.8 × 10⁶ / 7.9 × 10⁷ | piece 2 needs 5.5× piece 1's threshold |
| golden (ratio 1/φ), 2 / 3 / 4 / 5 pieces | 1.6 × 10⁶ / 1.2 × 10⁷ / 1.1 × 10⁸ / 1.0 × 10⁹ | piece 2 needs 7.9× piece 1's |

**The D\* approximant, level 3 (μ = 10⁻⁴).**

| scheme | M | pieces |
|---|---|---|
| single rectangle (M₁ = 4F₃²S) | 2.8 × 10²⁶ | 1 |
| weighted norm (M_w = 4√2 S_F) | 3.7 × 10¹² | — |
| best 2-piece tight chain | 4.1 × 10²³ | [−10, −1.139] (log₁₀F_k² = 21.9), [−1.139, −1.1] (10.8) |
| best 3-piece chain extending it | 8.5 × 10²⁵ | 3 |
| dyadic, 2 / 3 / 4 pieces | 2.0 × 10²⁴ / 3.0 × 10²⁶ / 4.9 × 10²⁹ | piece 2 needs 5 × 10⁴× piece 1's threshold |
| golden, 2 / 3 / 4 pieces | 3.6 × 10²⁴ / 3.4 × 10²⁶ / 3.2 × 10²⁹ | piece 2 needs 1.2 × 10⁶× piece 1's |

Answers to the coordinator's four questions:
1. **Checked** (§8.3): the dyadic halving, the factor 2, and the flux constant 1.
2. **The optimal partition on the measured rates** is a 2-piece tight chain whose second piece is only ≈ 0.03–0.04
   wide in u at u\* (cut at −1.129 on the seed, −1.139 on the approximant).
   - It improves on the single rectangle by a factor of ≈ 3 (seed) and ≈ 700 (approximant).
   - It cannot do more, because each u-strip re-incurs the full ingoing amplification e^{B_k}: B_k = 18.5 and 18.1 on
     the approximant, against B = 21.1.
   - A third piece makes it worse (8.5 × 10²⁵).
3. **The golden partition (ratio 1/φ) fails piece by piece.** With the first piece tight, piece 2 exceeds its threshold
   by 7.9 (seed), and later pieces by 10²–10⁴. The dyadic chain fails too on these rates, since B_k cannot halve.
4. **The weighted norm gives the better explicit constants**: 3 orders below the single rectangle on the seed, and
   ≈ 14 (11 below the best chain) orders on the D\* approximant. It needs no partition and keeps lem:tl5-continuation's statement unchanged.
   Use it in the paper.

## 12. Files (all under `scratchpad/g0/`)

| file | what |
|---|---|
| `jets.py` | truncated multivariate Taylor jets (u, v, x), exact arithmetic on series |
| `geom.py` | the metric of the class from field jets; Christoffels, Riemann, frame, Sym² operators 𝓡, 𝓒_{A0}, D_i |
| `lemmaF.py` | Lemma F0.3–F0.4: pointwise geometry, the bulk form 𝔅, flux forms, ray sampling of K, the LP |
| `killing.py` | the six rotations E_ab of S³ and their deformation tensors π^E (verified Killing on the seed) |
| `lvl3.py` | level 3: π^T, ∇π^T, π^E, K_rec, λ_M, and the same-level commutator coupling |
| `gconst.py` | G: C_{S³}(R), C_S, c_NL, S^{NL}, S_F^{NL} |
| `sources.py` | field jets: the exact seed (Newton in jet arithmetic), the Π approximant, chart maps |
| `drive0.py` | zeroth-order weight family, LP driver, outer optimisation |
| `run_dstar.py`, `runs/*.log`, `runs/*.npz` | L6a: the record's solver on D\* (M = 16 at 132/264/528 rows, M = 24 at 264) |
| `fitD.py`, `fitD2.py`, `appC_*.npz` | the provisional approximant (Richardson + Chebyshev interpolation); `appD_*` are the discarded least-squares fits |
| `diagD.py` | residual maps of a fitted approximant |
| `final.py`, `final_*.out`, `final_*.json` | the main evaluation: levels 0 and 3, G, M₁, M_w per region and u\* |
| `mu_scan.py`, `mu_*.out`, `mu_*.json` | the cross-level μ trade-off; best μ for F₃²G, M₁, M_w |
| `surcharge.py`, `surcharge.out` | the wave's surcharge on sub-rectangles (seed weights fixed) |
| `diag_terms.py` | which bulk terms carry the surcharge |
| `symcheck.py` | k-symmetric and antisymmetric parts of 𝓡 |
| `t_cadd.py` | non-degenerate (redshift-type) multipliers on the seed |
| `closing.py`, `chain.py`, `chain2.py`, `chain_seed.out`, `chain_appD.out` | single, weighted and chained closing multipliers; greedy, dyadic and golden partitions |
| `epsconv.py` | residual to source-norm conversion ε_r/f |
| `t_seed.py`, `t_kill.py` | seed and Killing-field controls |
| `part_*.md`, `filled_*.md`, `assemble_report.py`, `report_numbers.json` | the report's parts and the numbers it quotes |
