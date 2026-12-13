## G0b.2 Lever 1: better angular commutation fields

**What dominates π^E (computed, `piblocks.py`, D\* approximant, seed 1).**
- The maximum of (Σ_E|π^E|²)^{1/2} is 3.04, at (u\*, v = 2.39, x = −0.993), near the axis x = −1 at the envelope's peak.
  - Orbit–leaf block: 2.53. Leaf–leaf: 1.59. Orbit–orbit: 0.54.
  - Medians: 0.11 in total; 90 % quantile 1.10.
- π^T (the seed's static field) peaks at 2.15 at the same place, dominated by the leaf–leaf block (1.89): the wave's
  strain of the leaves.
- The shift is large there (computed): |s| reaches 6.1 and |b|e^ζ 2.1, against max |s| = 0.57 on Π. At seed 2 the shift
  is much smaller (max |s| = 0.74).

**The orbit–leaf block is the commutator with the null pair (deduced).**
- For a field Z tangent to the leaves, π^Z(L, e_A) = ĝ([L, Z], e_A) and π^Z(L̲, e_A) = ĝ([L̲, Z], e_A). The null second
  fundamental forms are symmetric, so their contributions cancel.
- With the double-null angle (x constant along L = ∂_v), [L, E_ab] = 0 and [L̲, E_ab] = b[∂_x, E] − E(b)∂_x.
  The whole orbit–leaf block sits in the L̲-row and is proportional to the shift b and its x-derivative.

**Co-moving with L̲ is worse, not better (deduced; computed estimate).**
- Take an angle y transported along L̲ from N₁ (L̲y = 0, y = x on N₁). Then [L̲, Ẽ] = 0, but [L, Ẽ] ∝ β̃ := ∂_vy/∂_xy,
  the integrated twist, ≈ ∫_{−10}^u ∂_vb du′ along the generators. The deformation moves to the L-row.
- In the X-adapted frame, L = √cΩ(e₀ + e₁) and L̲ = (Ω/√c)(e₀ − e₁). So the L̲-row is weighted by √c/Ω and the L-row by
  1/(√cΩ): moving the deformation costs |β̃|/(c|b|), with c = f(1.1)/2 = 0.087 at u\*.
- On the approximant (`comoving.py`), the frame-weighted orbit–leaf size is 0.445 (current) against 1.354 (co-moving
  with L̲) at the maximum, and 0.30 against 0.78 on u ≤ −1.3. That is 3× worse.
- **The double-null angle is the better co-moving choice near u\*.** Transport the angle along L + θ(L̲ − L)-type
  combinations, so a fraction θ of the twist moves to the L-row. The two rows then scale as (1 − θ)·0.445 and θ·1.354,
  and their Frobenius combination is least at θ ≈ 0.10, where it is 0.42: **a 5 % gain** (computed from the two
  endpoint estimates, assuming the linear dependence on θ that holds to first order).

**Conformal-Killing approximants of the leaf metric (examined; not constructed).**
- The leaf–leaf block, where such fields would help, is not the dominant block at the maxima of π^E (1.59 of 3.04).
- Making E_ab approximately conformal Killing for each leaf's metric means a correction δE = Σ_k c_k(u, v)W_k, fitted
  leaf by leaf. Its (u, v)-derivatives feed back into the orbit–leaf block.
- An upper bound on what any change of the angular fields could buy in the same-level term is the computed
  "orbit–leaf block removed" row of §G0b.3 (diagnostic only, not a construction).

**Conclusion.** Keep E_ab in the double-null angle. No better rigorous choice was found, and the obvious alternative is
worse by a factor of 3 where it matters.

## G0b.3 Lever 2: careful commutator counts (rigorous replacements, computed)

The crude level-3 coupling of G0 is replaced as follows; each item says why it is rigorous.

1. **Exact first-order commutator map.** P₁^Z : ∇Ψ ↦ −ĝ^{αβ}Γ′^ρ_{αβ}∇_ρΨ − 2ĝ^{αβ}(Γ′^ρ_{αμ}∇_βΨ_{ρν} + Γ′^ρ_{αν}∇_βΨ_{μρ}),
   with Γ′ = ½ĝ⁻¹(∇π^Z + ∇π^Z − ∇π^Z). This is the first-order part of −DL_ĝ[π^Z] (§3.2 of G0), written as a 15 × 75
   matrix in the frame; its exact spectral norm is used.
   *Rigorous:* |P₁∇Ψ| ≤ ‖P₁‖|∇Ψ| is the definition of the norm. L7 certifies an upper bound.
2. **Exact zeroth-order commutator map.** P₀^Z : Ψ ↦ −ĝ^{αβ}(∇_αΓ′^ρ_{βμ}Ψ_{ρν} + ∇_αΓ′^ρ_{βν}Ψ_{μρ}) + 2(D𝓡[π^Z])Ψ,
   with D𝓡[δ] the exact variation of 𝓡 = Riem·Ψ − ½(Ric∘Ψ + Ψ∘Ric). It includes the variation of the index raising,
   δRiem = ∇Γ′ − ∇Γ′, and δRic = ∇Γ′ − ∇(tr Γ′). It is a 15 × 15 matrix with exact spectral norm.
   - It pairs |Ψ_{j−1}| with ∇₀Ψ_j, so it is paid by the zeroth-order fluxes and not by gradients, as G0's isotropic
     bound assumed.
3. **∇π^E and ∇²π^E computed, not estimated (G0 used 3|π^E|).**
   - In coordinates, the components of E_ab and of π^E lie in span{cos φ1, sin φ1} ⊗ span{cos φ2, sin φ2}. Hence
     ∂_{φ1}π^E(φ) = π^E(φ1 + π/2, φ2), ∂²_{φ1}π^E = −π^E and ∂_{φ1}∂_{φ2}π^E = π^E(φ1 + π/2, φ2 + π/2), exactly.
   - The (u, v, x)-derivatives come from exact jets of order 3.
   - Controls (computed, `t_l3b.py`):
     - on the seed every π, ∇π, ∇²π, P₁ and P₀ vanishes to 10⁻¹²;
     - on the approximant, |π^T|, |∇π^T| and Σ|π^E|² agree to rounding with G0's independent code.
4. **Second-commutator principal terms.** At level j ≥ 2, ℒ_{Z₁}(DL[π^{Z₂}]Ψ) contains −(ℒ_{Z₁}π^{Z₂})·∇²Ψ, an
   adjacent-level coupling after recovery.
   - Bound: |ℒ_Zπ| ≤ |Z||∇π| + 2|∇Z||π|, since ℒ_Zπ = ∇_Zπ + π(∇·Z, ·) + π(·, ∇·Z).
   - |∇Z|_k is measured: ≤ 1.41 (T) and ≤ 2.19 (E_ab) at seed 1; 0.93 and 1.78 at seed 2 (computed, `gradZ.py`).
     The global maximum is used, with multiplicity 2 (at most two such terms per field at level 3).
5. **Direction-resolved recovery for the same-level term.** Replace K_rec π_tot by
   c^Z := |X|^{−1}(|π_{·0}| + |π_{01}| + |π_{11}|) + λ_M^{−1/2}(|π_{·J}| + |π_{J1}| + √3|π_{11}|),
   summed in quadrature over Γ.
   *Rigorous:* this is Lemma F3.1 applied direction by direction to Σ_{AB}π^{AB}∇_A∇_BΨ with Cauchy–Schwarz on each
   column. Column 0 is recovered from ℒ_T; columns 2–4 from the E's; column 1 by commutation (A ≠ 1) or by the
   equation (11).
6. **Two items are not computed.**
   - (a) The terms coupling non-adjacent levels: two derivatives on π, ∇R̂iem·π. They come with a factor μ (not √μ) in
     the level-weighted Young inequality, and are covered by a 50 % margin on ‖P₀‖ (deduced, not computed).
   - (b) The sup over φ of the non-T²-invariant operator norms is taken over two phases. The quadratic sums
     Σ_E|π^E|² and Σ_E|∇π^E|² are T²-invariant exactly. L7 must take the sup on φ-boxes, or use the T²-invariant
     Frobenius sums, which lose ≤ √15.

**What the careful count changes (computed, small test grid, seed 1 D\*).**
- Same-level coefficient: median 0.06, max 5.4, against 0.24 and 6.7 (K_rec π_tot).
- First-order cross coefficient ‖P₁‖: median 1.0, max 29.
- Zeroth-order ‖P₀‖: median 2.7, max 79.
- G0's isotropic cross coefficient was 9.4·2·(|∇π^T| + 3|π^E|): median 13, max 268.
- The computed |∇π^E| reaches 12.1, larger than G0's estimate 3|π^E| at the maximum, but smaller in the median.
