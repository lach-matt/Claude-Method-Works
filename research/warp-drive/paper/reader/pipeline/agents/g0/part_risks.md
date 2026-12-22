## 10. Risks

1. **The cross-level part of level 3 is the least accurate number in this report, and it moves the decision.**
   - The lower-level commutator terms (∇π, ∇²π, R̂iem·π) are priced with crude term counts (c₁ ≈ 9.4, a factor 2 for
     the zeroth-order part). |∇π^E| is an estimate (3|π^E|); |∇π^T| is computed.
   - Their cost after optimising μ is ≈ 3 log₁₀ R_x + O(1) decades, where R_x is the rate integral of the coupling. A
     factor 4 in R_x moves the result by 1.8 decades.
   - A careful count, and better-adapted angular commutation fields, would lower it. Commuting with angular fields
     co-moving with L̲ might remove the shift's part of π^E (untested).
   - The same-level rows are a floor that the cross-level estimate cannot go below.
2. **G is a conservative explicit product (±1 decade).** C_S is a chain of crude bounds (trace, Kato–Simon, recovery).
   It enters linearly in M₁ and M_w.
3. **The provisional approximant (L6a).**
   - It is a Richardson combination of two runs of the record's unconstrained scheme at M = 16, interpolated in
     Chebyshev series.
   - Second-order convergence holds over all of D\* (difference ratios 3.5–4.0, late v near u\* included). This answers
     S-H123's risk 3 for u\* = −1.1 at the level of the fields.
   - The angular truncation is the limiting error near (u\*, v ≥ 2): M = 24 differs from M = 16 by up to 5 × 10⁻³ in s.
   - The fit's Ricci residual is ≤ 4 × 10⁻³ (in units of √𝒦₀) there and ≤ 10⁻⁴ elsewhere. The curvature-driven
     constants are reliable to a few per cent; the residual is irrelevant to the constants.
   - It is not a certified object, and its coefficients are not pinned.
4. **Floating point and sampling.**
   - Rates are sampled at 64 × 49 × 21 nodes (t Chebyshev–Lobatto, σ Chebyshev–Lobatto, x Gauss up to |x| = 0.997)
     for the approximants, and at 72 × 49 for the seed. The axes themselves are not sampled; the formulas are smooth
     there, and S-H123 E2 found no growth toward them.
   - The LP's inner polygon is exact only at the sampled rays. L7 must certify the rates on boxes with margin.
5. **The tilt requirement (F\*), new here.** The bootstrap domains must have future boundaries that are not timelike for
   g. lem:tl5-continuation has to be restated with tilted D_s, and (F3_W) involves a spacelike–null corner. This is a
   technical cost, not a numerical one.
6. **Data (L1).** The wave-gauge data on N₁ and their transversal derivatives up to order 3 must be computed by
   transport along N₁, with certified enclosures. Since Γ ∋ T, δ is a level-3 norm that includes transversal derivatives.
7. **What precision is achievable.**
   - The decision uses projected residual levels: double precision 10⁻¹², double-double 10⁻¹⁶–10⁻²⁰, quad-double
     10⁻³⁰–10⁻³⁵ in units of the curvature scale, as S-H123 §4 gives them, and they are not measured here.
   - The level-3 conversion factor ε_r/f ≈ 2 × 10³ (level 0: 231, computed; level 3: an estimated factor ≈ 10).
   - If a quad-double D\* approximant stalls at 10⁻²⁵ (the corner near (u\*, 7/2), where even the double-precision runs
     converge most slowly), the weighted margin disappears.
8. **The decisive term is the wave's curvature near u\* at the envelope's peak.** None of the rigorous levers tried
   touches it by more than a fraction of a decade: redshift ≤ 0.33 decades; the k-symmetric trick is blocked by the
   67 % antisymmetric part. Lowering it substantially needs a different idea (§11).
9. **Seed 2 was not evaluated.** Its wave is shorter (λ = 10^{−1/2}), so its strain rates and π^Z are larger and its
   curvature-dominated region is similar. Expect larger constants.

## 11. Open levers, ranked by expected gain (deduced, untested)

1. **Better commutation fields.** Angular fields adapted to ĝ (co-moving with L̲, or the leaf metric's conformal Killing
   approximants) lower π^E and with it both the same-level surcharge and R_x. Expected 1–5 decades at level 3.
2. **Careful commutator counts** (c₁, c₀, c_R) and a computed |∇π^E|. Expected 1–2 decades.
3. **A richer weight family and non-separable φ.** Expected a fraction of a decade at level 0.
4. **The validated low-mode propagator of S-H123 §2.4.** It is the only lever aimed at the curvature coupling itself.
   It is research, not routine.
