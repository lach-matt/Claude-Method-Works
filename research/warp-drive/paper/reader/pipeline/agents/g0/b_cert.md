## G0b.6 What L1, L6 and L7 must certify, with target accuracies (deduced; targets from the computed multipliers)

**The closing structure fixes the targets.**
- Weighted: Ξ_w = M_w(δ_w + 2ε_w) < 1, with A_w = δ_w + 2ε_w and B_w = c_NL S_F^{NL}μ^{−3/2}.
- Single domain: Ξ₁ = M₁(δ + 2ε_r) < 1.
- Ask for **a margin of 10** (Ξ ≤ 0.1), and split the budget as δ ≤ ε, so δ + 2ε ≤ 3ε.
- Then **ε ≤ 1/(30M)**, where M is M_w (weighted) or M₁ (single), taken from §G0b.5 at the chosen μ.

**The residual conversion under the μ-weights.**
- The level-3 norms weight Γ^I-derivatives by μ^{|I|/2} in amplitude. At μ ≈ 10⁻⁴–10⁻⁵, the residual's derivatives,
  which vary on the wave's scale with |Γ| ≲ 10, contribute (10μ^{1/2})^j ≤ 0.1^j.
- So ε at level 3 is the level-0 norm within 10 %: **ε ≈ 2.5 × 10² f over D\*** (231 f at level 0, computed, plus 10 %),
  where f is the pointwise residual bound in units of the curvature scale (eq:tl5-residual).
- This replaces G0's factor 2 × 10³, which ignored the μ-weights; the μ^{−3/2} is already in G.
- **Hence f ≤ 1/(7.5 × 10³ M)**: log₁₀f_target = −log₁₀M − 3.9.

### L1: data on N₀ ∪ N₁ (certified ODE enclosures)

1. **N₀ (v = 1/2): the seed.**
   - The approximant must agree with the seed on N₀ together with its v-jets of order ≤ 3, which is possible since the
     solution is C³ across v = 1/2. Then every Ψ_I = Γ^I h vanishes on N₀.
   - This is a construction (the affine/polynomial correction of eq:cone-approximant extended to the 3-jet), not an
     enclosure.
   - Target: exact. Any mismatch is added to δ at the same budget as N₁.
2. **N₁ (u = −10).**
   - (a) The free data: W, P, Q of eq:cone-data and R of prop:cone-exact, as Chebyshev enclosures in r. The chapter's
     method gives 10⁻³⁰ at degree 80.
   - (b) The shift β from Ric_vx = 0 along each generator: a linear ODE with zero data at v = 1/2.
   - (c) The wave-gauge components g_{uu}, g_{uv}, g_{ux} on N₁ from Υ = 0 restricted to N₁ (transport ODEs along v).
   - (d) **The transversal derivatives ∂_u^k g_{μν} on N₁ for k ≤ 3.** These come from the reduced equation and its
     u-derivatives restricted to N₁ (a triangular hierarchy of linear transport ODEs along the generators), together
     with the x-derivatives they require (≤ 3 + 3).
   - (e) The T²×reflection symmetry of all of these, by construction.
3. **Output: δ_w** := the level-3, μ-weighted flux of ĝ − g on N₁, with weight e^{−B(v)}, enclosed.
   - **Target: δ_w ≤ 1/(30M)**:
     - D\* (weighted): ≈ 10^{−(log₁₀M_w + 1.5)};
     - D_A (weighted): ≈ 10^{−(log₁₀M_w(D_A) + 1.5)};
     - the numbers are in §G0b.5.
   - Since δ is built from transversal derivatives up to order 3, the Chebyshev degree in r for (d) must carry about
     three orders more accuracy than (a).
   - Cost: minutes of interval arithmetic per generator family (S-H123 §7).

### L6: the approximant's residual in the level-3 norm

1. **The approximant.**
   - A spectral-element approximant on D (D\* or D_A), equal to the seed's 3-jet on N₀ and to the L1 data (with
     transversal jets to order 3) on N₁ up to δ.
   - Precision as required below: double-double for D_A weighted; quad-double for D\* weighted.
   - Its coefficients are shipped by md5 (Appendix B prints the procedure, not the coefficients).
2. **The certified quantity.**
   - ε_w := ‖2Ric(ĝ)‖_{𝒩,φ}, i.e. ∫du ‖Ω²e^{−φ/2}·2Ric‖_{L²(C_u)} + ∫dv ‖√cΩ²e^{−φ/2}·2Ric‖_{L²(C̲_v)}, at level 3 with the
     μ-weights.
   - Equivalently, and more simply for the certificate, a pointwise bound f on |Γ^I Ric(ĝ)|·μ^{|I|/2}·R⁴/√72 over D,
     times the computed conversion 2.5 × 10².
   - Method (S-H123 §4.3): Chebyshev interpolation of the residual at (2n)³ nodes per element, ball arithmetic at the
     nodes, a polyellipse analyticity bound (the chapter's lem:cone-ellipse extended to three tensor factors), and
     coefficient sums for the Γ-derivatives (lem:tl5-chebyshev).
3. **Target: f ≤ 1/(7.5 × 10³ M)**. See §G0b.5 for the numbers; on G0b's figures this means double-double for D_A
   (weighted) and quad-double for D\* (weighted).
4. **The corner (u\*, 7/2) is the hardest place.**
   - It is where the provisional approximant's residual is largest (4 × 10⁻³ at seed 1, 5 × 10⁻⁵ at seed 2).
   - It is where the angular truncation dominates (seed 1).
   - The element map should refine there, and in x near x = −1 at seed 1, where the shift is large.

### L7: the rates, on boxes, with margin

1. **The objects.**
   - Piecewise-linear a_o(u), a_i(v) on a partition (the LP's output, inflated by the margin).
   - The zeroth-order weights z_L, z_L̲: explicit, 6 parameters, fixed at the LP's values.
   - The multiplier X = T.
   - The level weight μ.
2. **The inequality to certify on every box Q of a partition of D (sup over x ∈ [−1, 1], and over φ where the
   commutator norms are not T²-invariant):**
   a_o E_o + a_i E_i − (𝔅_{Sym²} + 𝔅_same + √μ 𝔅_cross) ⪰ 0, by an LDLᵀ test on interval enclosures of the entries.
   - The entries involve the 2-jet of ĝ (𝔅), the 3-jet (π^Z, ∇π^Z, Γ′, ∇Γ′, hence ‖P₁‖ and ‖P₀‖) and the 1-jet of the
     weights.
   - ‖P₁‖ and ‖P₀‖ need certified upper bounds for spectral norms: Frobenius norms are certified directly and lose at
     most √15. Gershgorin/LDLᵀ on PᵀP is the cheaper certified route.
3. **Margin and its cost.**
   - The rates enter F² as e^{A+B}, and the weighted closing as e^{(A+B)/2}.
   - A uniform slack of 5 % in the rates costs 0.05(A + B)/ln 10 decades: about 0.9 decades in F₃² at seed 1's D\*
     (A + B ≈ 42 at level 3, computed), and 0.45 in the weighted closing.
   - **Target: certify the rates to within 5 %.**
4. **Box count.** The rates vary on the wave's scale (λ = 1 at seed 1, 10^{−1/2} at seed 2) and on the near-horizon
   scale (≈ 0.03 in u near u\*: the 2-piece chain's second strip).
   - With order-1 Taylor models, about 10⁴–10⁵ boxes per seed for D\*, as S-H123 estimated. Hours of ball arithmetic.
   - The x-direction needs boxes down to the axes; the entries are smooth there.
5. **The other constants to certify.**
   - C_S (§5 of G0): the sup of an explicit product, including C_{S³}(R) as a convergent Legendre sum with an explicit
     tail.
   - S^{NL} and S_F^{NL}: integrals of explicit functions with the certified a_o, a_i.
   - The term counts c_Q, c₁, c₀, c_R: written out in L4–L5, no numerics.
   - Target 10 % each (they enter linearly).

### The targets in numbers (computed from §G0b.5; margin 10; ε ≈ 2.5 × 10² f; δ ≤ ε)

| target | weighted: δ_w ≤ | weighted: f ≤ | single domain: f ≤ |
|---|---|---|---|
| seed 1, D\* | 10^{−19.5} | **10^{−21.9}** (quad-double) | 10^{−32.5} |
| seed 1, D_A | 10^{−14.1} | **10^{−16.5}** (double-double) | 10^{−22.1} |
| seed 1, u\* = −1.2 | 10^{−17.3} | **10^{−19.7}** (double-double, upper end) | 10^{−27.9} |
| seed 2, D\* | 10^{−16.8} | **10^{−19.1}** (double-double, upper end) | 10^{−26.8} |
| seed 2, D_A | 10^{−13.2} | **10^{−15.6}** (double-double) | 10^{−20.6} |

The rates (L7) are to be certified to 5 %, and C_S, S^{NL} and S_F^{NL} to 10 %.
