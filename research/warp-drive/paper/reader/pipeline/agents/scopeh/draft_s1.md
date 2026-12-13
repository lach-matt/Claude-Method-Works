## 1. What each part becomes

### 1.1 Level six: the zeroth-order step of the word h (candidate Z1)

**Where it stands (record, computed).** C_P⁰ = 𝔤₁ C_S^(h,j) at every point (hlead_frac 1.0), and C_S^(h,j) takes the
second way at every point (w2_frac 1.0). In the evaluator's form (levelI.py, rfn_u, `mk_`), with α = 𝔲₀ + 4|D̂∂_γ| +
4ℓ_γ + L₀ and β = 𝔲₀⁻¹ (route A, lem:tl5-hfpi-transport with r = 2) and route B's weights:

    first way   FW = max(α 𝔨₀^j, β 𝔨_γ),
    second way  W2h = max(β 𝔨_γ + 6 μ 𝔷² 𝔨₂′ α,  6 μ 𝔷² 𝔨_μ α + t FW),

𝔷² = max over Γ of |Z|² + 4|D̂Z|². At the point where C_S^h is largest (seed 1 D_A, μ = 10⁻⁵, node 12779) the second
way's first class is 0.974 = 0.375 (β𝔨_γ) + 0.599 (6μ𝔷²𝔨₂′α), with 𝔨₂′ = 94.9, 𝔷² = 24.1, 𝔨_∥ = 4.89, λ_max(M) = 4.92,
𝔨₀^j = 7.8, 𝔨_γ = 1.026, 𝔲₀ = 2.74, t = 0.01 (computed, dump).

**What is wasted (deduced).** The rotation words enter the second way through |ℒ_ZΨ_C|² ≤ 𝔷² (|D̂Ψ_C|² + |Ψ_C|²),
summed over six rotations as 6 max, and |D̂Ψ_C|² ≤ 𝔨₂′ P₁. Four things are lost:
1. **A full gradient where a leaf gradient suffices.** ℒ_ZΨ = ∇_ZΨ + Ψ(D̂Z ·, ·) + Ψ(·, D̂Z ·) with Z tangent to the
   leaf, so only ∇̸Ψ enters, and |∇̸Ψ|² ≤ 𝔨_∥ P₁ (lem:tl5-hfpi-dir (b) with α = 0). 𝔨₂′ carries 1/κ′ from κ′Ω̂²|w₋|²;
   𝔨₂′/𝔨_∥ = 50(c + κ′) = 19–25 here (κ′ = 0.01, c = 0.38–0.50).
2. **A count where an eigenvalue suffices.** Σ_(a<b) K_ab ⊗ K_ab = γ₀⁻¹ (lem:tl5-hf-fields (a)), so Σ_(a<b) |∇_(K_ab)Ψ|²
   ≤ λ_max(M) |∇̸Ψ|², λ_max(M) = R² max(e^(−2(P+Q)), e^(2P), e^(2Q)), the largest eigenvalue of the M of that lemma, by
   its proof. In place of 6 max_Z |Z|².
3. **A Cauchy–Schwarz without the density's weights.** (|Z||∇Ψ| + 2|D̂Z||Ψ|)² ≤ 𝔷²(|∇Ψ|² + |Ψ|²) puts the zeroth-order
   part on the gradient's weight. With θ ∈ (0, 1): Σ_Z |ℒ_ZΨ|² ≤ θ⁻¹ λ_max(M) |∇̸Ψ|² + (1 − θ)⁻¹ 4 d² |Ψ|², d² := Σ_Z
   |D̂Z|² ≤ 6 max_Z |D̂Z|², and |Ψ|² ≤ 𝔨₀^j P₀.
4. **Sums where a maximum suffices.** β𝔨_γ + (rotation part) is a sum of two bounds of one quadratic form in P₁; its
   least constant is the larger eigenvalue of β v vᵀ + λ 𝔨_∥ e₃e₃ᵀ in the weighted coordinates (√c Ω̂|w₊|, √κ′ Ω̂|w₋|,
   √(c+κ′) Ω̂|∇̸Ψ|), v = (1, (κ′/c)^(1/2), s₃^(1/2)):

       λ_top(β, λ) = T/2 + (T²/4 − β λ 𝔨̃_γ 𝔨_∥)^(1/2),   T = β 𝔨_γ + λ 𝔨_∥.

   And the parts with P₀ and with P₁ are bounds against different energies, so the class is the larger of them, not their
   sum, also in the class of h.

**The third way (deduced).** Per point, with θ from a grid and λ := μ α λ_max(M)/θ, z₀ := μ α 4 d² 𝔨₀^j/(1 − θ):

    class of f:  max( max(λ_top(β, λ), z₀),  μα max(max(λ_max(M) 𝔨_∥, 1 + c/κ′)/θ, (4d² + 4|D̂T|²)/(1 − θ) 𝔨₀^j) ),
    class of h:  max( max(λ_top(β, λ), z₀),  max(λ_top(tβ, λ), t α 𝔨₀^j + z₀) ),

where 1 + c/κ′ is the constant of |D̂_TΨ|² ≤ (1 + c/κ′) P₁ for T = ê₄ + cê₃ (the same lemma's Cauchy–Schwarz), and each
integrand is the pointwise minimum of the first, the second and the third way, so every constant is at most the one it
replaces. **At the sup point** the leaf part λ𝔨_∥ is 1/570 of 6𝔷²𝔨₂′ and the new class is max(β𝔨_γ = 0.375, tα𝔨₀^j + z₀
= 0.338 + 0.056) = 0.394 against 0.974: −0.39 decade in the integrand. Over all nodes the integrand falls by 0.106–0.393
decade (median 0.144) at the old 𝔲₀, 0.123–0.395 at its own (computed).

**Where 𝔨_γ, 𝔨_dir or a direction-resolved recovery enter (deduced).** 𝔨_γ is already in both ways (round 24). The
zeroth-order step has no second derivative, so 𝔨_dir and the direction-resolved recovery do not enter it. What enters
in their place is the leaf eigenvalue λ_max(M) with 𝔨_∥, the leaf counterpart of the column.
