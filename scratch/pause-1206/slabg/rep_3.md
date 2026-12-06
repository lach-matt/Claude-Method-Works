## 3. Selftests (`selftest.py`)

51 checks, all PASS: 49 in the full run (463 s, log `selftest_leaf.log`) and the 2 leaf checks added after it
(`python3 selftest.py leaf`, 14 s, log `selftest_leafonly.log`; the full run now includes them).

The closed-form cases use a PROVED `FuncProvider`, which takes monotone functions and gives exact enclosures. The rates
are constant, a_o = 0.9 and a_i = 0.7, so φ = 0.9(τ₁ + 10) + 0.7(τ₂ − ½). The faces are cut by u = −10 for
t < −10 + κ′(v* − ½) = −9.97 on Σ₁, and by v = ½ for t < ½ + κ(u* + 10) on Σ₂.

The S_F tests and their controls use the integrand e^(γu). On a face, γu + φ/2 is linear in the face's parameter, so
the face supremum sits at one of the face's two ends. That end is computed per t; the outer integral uses Simpson's
rule on 400,001 points (`exact_SF_num`). The S-norm tests use the density 1, with the inner integral in closed form.
Every case is run at u* = −2 and at u* = −11/10.

| test | what it checks | result |
|---|---|---|
| geometry | 3,631 random points of the faces Σ₁(t, v*), with t in each of 37 slabs, on a random 11 × 9 grid: every point must lie in a cell of its slab's incidence | 0 missed |
| **negative control**, geometry | the incidence computed with κ′ of the wrong sign | 15 points missed: rejected |
| interval arithmetic | outward rounding on 1,000 random products, sums and square roots; slab widths must sum exactly to u* + 10 (= 89/10) and round up | pass |
| S_F | both face integrals of e^(0.3u) e^(φ/2) at n = 8, 32, 128 and 512 slabs, refined: every value at or above the exact one, with the slack falling at least 10× | Σ₁ slack 0.146 → 0.0033, Σ₂ 0.018 → 0.0015 (u* = −2); 0.160 → 0.0027 and 0.020 → 0.0016 (u* = −11/10). 4,200–4,600 refinements per face at n = 512 |
| **negative control** S_F | τ₁ = u − κ′(v − ½) for every cell, base and refined, at 512 slabs, refined | e^(−u): −4.1 %, −4.3 %, rejected. Its positive twin (the same run with the correct τ₁) gives +1.2 % and +1.6 % |
| **negative control** S_F | e^(−φ/2) in place of e^(φ/2) in the bracket | −62 %: rejected |
| **negative control** S_F | incidence shifted by one slab (cells meeting I_k credited to I_(k+1)); 8 slabs, so the shift moves whole cells | e^(u): −42 %, −46 %: rejected. The correct incidence on the same 8 slabs, unrefined, is a bound (+57 % to +111 %) |
| S_M, constant brackets | all brackets constant, U_Ω = {1, 4}: the sum must lie at or above √2 ∫ e^(φ(t,v*)/2) dt | slack 7.6·10⁻¹⁵ (256 slabs): the factored weight integral is exact for constant rates |
| S_M tie | ∘ and the option (𝔲 = 1, form 2) both give 𝔜 = √2, so ∘ must be taken | ∘ taken in 256 of 256 slabs |
| S_M least bound | 𝔲_M = 2 breaks the tie (∘ → √2.5), so the option (1, form 2) must be taken | taken in every slab |
| Ball provider | S_F of e^(0.3u) with the point functions written in Ball arithmetic (`BallProvider`, the RIG-FAST layer), 128 slabs: a bound, labelled PROVED, and equal to the `FuncProvider` run | slack 0.0104 (Σ₁) and 0.0034 (Σ₂) at u* = −2, 0.0105 and 0.0039 at −11/10; relative difference to `FuncProvider` 1.1·10⁻¹⁵; label PROVED |
| leaf reading | a(x) = (1, 0), b(x) = (0, 1) at the two x nodes of a `GridFloatProvider`: the bracket [a b] per x node must be 0; per whole leaf and per x interval it is 1 (valid bounds of the interpolant, whose a b = x(1 − x) peaks between the nodes) | 1.5·10⁻³²³ (nodes), 1.000 (intervals, whole) |
| control, leaf reading | [a] [b] as two brackets must be ≥ 1 in every reading | 1.000 in all three |
| S-norm with e^(−φ) | ∫ ‖1‖_(1,t) dt and ∫ ‖1‖_(2,t) dt at (n, line depth) = (16, 0), (64, 1), (256, 3): an upper bound, with the slack falling at least 3× | Σ₁ slack 0.049 → 0.0086, Σ₂ 0.081 → 0.011 (u* = −2); 0.049 → 0.0086 and 0.090 → 0.012 (u* = −11/10) |
| S-norm, weight 1 | the same without e^(−φ), which is the evaluator's form, at (16, 0), (64, 1), (1024, 3) | 1.7·10⁻³ → 4.0·10⁻⁴ (Σ₁) and 9.0·10⁻³ → 4.5·10⁻⁴ (Σ₂); the same at u* = −11/10 |
| **negative control** S-norm | every line height halved | −26 %: rejected |

The selftests taught six things, and each is now in the code.

- **Ties need a tolerance.** The outward-rounded bounds of ∘ and of an option follow different rounding paths, so an
  exact tie was decided by an ulp in the option's favour: the first run took the option in 256 of 256 slabs. A tie is
  now a relative difference below 10⁻¹² (`TIE`), and ∘ wins it.
- **Flat brackets must stop refining.** With nothing to gain, the branch and bound refined the arg-max to depth 6 in
  every slab, and the S_M test ran for over ten minutes. It now stops after 12 refinements in a row that each lowered the
  slab's maximum by less than rtol (`patience`). Stopping early can only leave the bound larger.
- **Factoring the weight blinds a constant integrand.** Once e^(Φ_o(τ₁)/2) is integrated exactly per slab (§2.3), a
  constant integrand makes the Σ₁ bracket depend on τ₂ alone, so the earlier controls on the integrand 1 no longer see
  τ₁. The controls now use e^(±γu). A wrong incidence is wrong if some admissible input exposes it, and which sign of γ
  does so depends on the direction of the error.
- **A wrong incidence must be kept through refinement and not hidden in the cell slack.** With e^(±0.3u) on unrefined
  base cells, the wrong κ′ still passed as a bound (+3.4 % to +6.4 %): a base cell's supremum covers more than the face.
  Refining does not help on its own, because refined children recompute their τ-ranges correctly and heal the error.
  The control therefore patches `slabg.tau1` while the cells are built and refined, uses γ = ±1, and is set beside its
  correct twin.

- **A bracket must be maximised over the leaf after it is formed.** The stub first took each point function's range
  over all 15 x nodes, so a bracket of several factors multiplied maxima attained at different x. On real data this left
  the S_M option brackets 3 % above their sampled maxima at the top slabs of (1, D_A), and the B&B, finding those cells
  loose, refined them to depth 6 without gain. The provider now returns per-leaf-piece enclosures, the bracket is formed
  per piece, and `t_leaf` pins it.
- **The S_M test now costs more.** The nine decomposed brackets (§2.5) are refined in all 256 slabs of the
  constant-bracket test, where nothing can be gained, until `patience` stops them; the full run went from 139 s to 463 s.

There is also a geometric fact. On Σ₁ the faces for t ∈ [−10, −9.97] are cut by u = −10 and are short. With weight 1,
the first slab's supremum of the face length therefore exceeds its mean until the slabs are narrower than
κ′(v* − ½) = 0.03, which is why the weight-1 S-norm test runs at n = 1,024.
