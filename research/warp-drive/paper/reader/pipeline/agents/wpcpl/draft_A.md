## 1. Inventory

Every quantity is a function of the point p ∈ D̄. The enclosures are taken over a store cell, which is a (t, σ, x) box of WP-D's grid times the whole torus T² of phases.

| quantity | text (87) | consumer | end | precision the consumer needs | jets and order used | norm |
|---|---|---|---|---|---|---|
| 𝔅 entries B_k_l (10 per case) | def:tl5-hf-blocks 3837, rem:tl5-hf-blocks | WPE (R2 rates; WPE-K Lemma 8) | upper | 0.199 % uniform at V0x's tightest cell (R-WPE-K m7). Cell by cell the budget is 1.000 % in 𝔐̄, and over 2 % at half the cells | the 2-jet of ĝ (Riemann), the 1-jet of z and z̲; jets of order N = 4, TMK order 3 | diagonal: largest eigenvalue of the symmetric block ℬ_ϰϰ on 𝒮_p (15 dimensions; 45 for ∥). Off-diagonal: operator norm of ℬ_ϰλ (Euclidean frame norm on 𝒮_p) |
| √cΩ̂³ | 4268 | WPE | upper | 0.199 % | 0-jet | — |
| ℳ_(m,ϰ), ϰ ∈ {+, −, ∥}, m ≤ 3; ℳ_m (full map) | def:tl5-hfxi-terms 10052; lem:tl5-hfxi-couplings (c) | WPE (C^Ξ through eq:tl5-hfxi-recursion) | upper | 0.199 % uniform. WPE §5.3: the rates feel m = 0 most, and m ≥ 1 can be looser | π^Z and its Lie derivatives along words of length m + 1, which need m + 1 derivatives of ĝ and of the fields: N = 4 covers m ≤ 3 | operator norm of v ↦ (𝔭²_K·ℛ^V v)_K into the family over the 5·7^m real words K of length m + 1, with the Euclidean family norm, on families v with only a ϰ-component |
| ℋ_m, m ≤ 3 | same | WPE; WPP (H0–H3) | upper | 0.199 % (WPE); WPP states no per-cell budget | as for ℳ | (Σ_K (π_K^11)²)^(1/2), the norm of L ↦ (𝔭²_K·ℛ^L L)_K |
| Ē_o diag (cΩ̂², 0, cΩ̂², 2Ω̂²z̲), Ē_i diag (0, Ω̂², Ω̂², 2Ω̂²z): 6 nonzero | def:tl5-hf-blocks | WPE | lower | 0.990 % at the tightest cell (ε), or 0 if the 𝔐̄ budget is spent | 0-jet; z and z̲ from final3_s<seed>.json | — |
| \|T\| (T_lo), λ_M (lamM_lo) | 4219, eq:tl5-hf-lambda | WPF (k₁^D, K_rec^r), ℵ rows | lower | no per-cell budget stated; every formula is monotone in them | 0-jet | — |
| K_rec^r at 𝔥 = 0 (Krec0) | 8443–8444 (closed form) | WPF, W-L2 (per query cell) | upper | none stated | from T_lo and lamM_lo | K² = a + 2b + (a² − ab + 4b²)^(1/2), a = \|T\|⁻², b = λ_M⁻¹ |
| ℱ_(m,ϰ) (16) or ℱ^D_m, ℱ^Y_m | def:tl5-hfxi-terms | WPE (tightest input: ℱ_(0,ϰ)) | upper | 0.199 % | needs 𝔭¹_K, 𝔭⁰_K (Γ′[π], D̂Γ′, D𝓡̂[π]), ℛ^D and ℛ^Y (D̂Z, D̂²Z, 𝒞_(A1), 𝓡̂); for m = 3, order 6 jets | **not built** (§9) |
| ℳ′_m, ℋ′_m, ℱ′_m, 𝒜^Ξ_(ij′) (6), ℳ^ℵ, a_C^ℵ, max_Z\|D̂Z\|, max_Z\|D̂²Z\|, 𝔯₀ | 10052, 11884–11901, 5645, 6661 | WPF, PORT-B, SCOPE-R ℵ1/ℵ3 | upper | no per-cell budget stated | — | **not built** (§9) |

R-WPE confirms that ℳ′, ℱ′, ℋ′ and 𝒜^Ξ are not WPE inputs. They are WPF's: 𝒜^Ξ comes from ℳ′, ℱ′, ℋ′ through the recursion, and ℳ^ℵ ≤ ℳ′₀.

## 2. The enclosures and why they hold at every point of the cell

The code is cpl.py (the enclosures), cplmod.py (the addq functions) and WP-D's engine, used byte for byte (che.py chart and words, letters.py, tmk.py, ball.py, bjet.py, cells3.py). Arithmetic is Taylor models: TMK of order K = 3 in the cell's normalised variables, with outward Ball remainders and outward rounding throughout. Every float that enters a bound, such as an eigenvector matrix Q, enters as an exact constant; its error is accounted for separately.

**P1. Phase reduction (PROVED; inputs: def:tl5-hfxi-terms, lem:tl5-hf-fields (a), lem:tl5-hf-recovery, def:tl5-hf-blocks).**

For (α, β) ∈ T², let σ be the rotation φ1 ↦ φ1 + α, φ2 ↦ φ2 + β.

- σ is an isometry of ĝ (the metric depends on (u, v, x) only) and fixes T, E₀ and E₁.
- σ_* fixes K₁₂ = ∂_φ1 and K₃₄ = ∂_φ2. It acts on span(K₁₃, K₁₄, K₂₃, K₂₄) by an orthogonal matrix O(α, β), the tensor product of the rotations by α and β.
- Hence π^(σ_*Z) = σ_*π^Z. For a word K, 𝔭_(σ_*K) = σ_*𝔭_K, the letters being transformed letter by letter.
- The words of length m + 1, as a family, are carried by the orthogonal map O^(⊗(m+1)) on the letter space, with K₁₂ and K₃₄ fixed. The Euclidean family norm is invariant under an orthogonal change of the family's index basis.
- ℛ_p is built naturally from ĝ, Γ and the frame (proof of lem:tl5-hf-recovery). Its input family v transforms by the same letter action. Its ξ-decomposition is preserved, since σ fixes E₀ and E₁ and maps span(f_j) isometrically onto itself. The ∥ norm (Σ_j |·|²)^(1/2) does not depend on the orthonormal basis of span(f_j).

So ℳ_(m,ϰ), ℳ_m, ℋ_m and the blocks of 𝔅 take the same value at p and at σ(p). The weights z and z̲ are T²-invariant: they are built from R, u and v. Every point of a cell lies on the T²-orbit of a point of phase (0, 0) in the same (t, σ, x) box, so the supremum over the cell is the supremum over the phase-0 slice. Chart B is the image of chart A under x ↦ −x with the roles of (z, φ1) and (z̄, φ2) exchanged, and the same argument applies there.

mexact.py takes the supremum over four phase samples. At the test point it agrees with the phase-0 value to 10⁻¹⁵ at phases (0, 0) and (0.3, 0.1) (FLOAT, diag1.py).

**P2. The axis (PROVED; inputs: che.py's chart, cpl.rho_plan).**

The chart's components are z^q F(t, σ, x) with z = ρe^(iφ1) in chart A and ρ² = (1 + x)/2, so at phase 0 a component has the value ρ^|q| F. That value is polynomial in ρ but not analytic in x at the axis x = −1, so a Taylor model in x alone cannot carry it. cpl.py therefore works as follows:

- It takes the jets on the box padded by 2⁻³⁰ in x. The pad is not applied at the axis end, where the box ends at x = −1 or 1.
- It composes every TMK in (δt, δσ, δx) with δx = (x(ρ) − x_c)/h, where x(ρ) = 2ρ² − 1 (chart B: 1 − 2ρ²), and ρ = ρ_c + kδρ.
- rho_plan checks two things in exact rational arithmetic. First, [ρ_c − k, ρ_c + k] ⊂ [0, ∞) covers ρ over the cell: Lo² ≤ X_lo and Hi² ≥ X_hi. Second, x(ρ) stays inside the padded jet box over that interval.

The jets' Taylor remainder holds for every δx ∈ [−1, 1], so the composed models enclose each component at every phase-0 point of the cell, the axis included. The pilots' cells at x ∈ [−1, −0.875] are axis cells.

**P3. Reality and parity (PROVED; inputs: che.py's frame tags).**

In the complex chart, the frame vectors E₀, E₁ and f₁ are real combinations of the chart's vectors, while f₂ and f₃ are i times real ones (i-parities (0, 0, 0, 1, 1)). Each word letter K₁₄ or K₂₃ (and each K₁₂ or K₃₄ on a mode) carries one factor i. A real tensor component that collects an odd total power of i is the real part of i times a real number, so it is exactly 0. A power ≡ 2 (mod 4) gives a sign. cpl.to_frame and real_words_frame apply this rule exactly; no rounding is involved.

**P4. The families reduce to at most 20 columns (PROVED; inputs: lem:tl5-hf-fields (a), proof of lem:tl5-hf-recovery).**

ℛ^V enters only through D̂²Ψ(A, 0) = |T|⁻¹(·) and D̂²Ψ(A, j) = Σ_ab c^ab_j(·), so the Gram matrix of each family over its input index (Z, a) involves the c^ab_j only through Σ_ab c^ab_j c^ab_k = (M⁻¹)_jk.

At phase 0 the fields are K₂₄ = 0, K₁₃ = −r₂X₁, K₂₃ = −r₂X₂, K₁₂ = ρX₂, K₃₄ = X₃ and K₁₄ = (ρ/r₂)X₃, with r₂² = 1 − ρ² and X₁, X₂, X₃ ĝ-orthogonal. So M = diag(r₂²|X₁|², |X₂|², |X₃|²/r₂²) is diagonal. Each family is then the matrix whose rows are the words and whose columns are:

- full: the five |T|⁻¹ columns and the fifteen W[a, j]/√M_jj;
- ±: four columns;
- ∥: twelve columns;

with W[0, j] = π^0j, W[1, j] = 2π^1j and W[a ≥ 2, j] = π^aj − δ_aj π^11, all taken in the frame at phase 0.

At the test point, M from mexact's own Mjl is diag(6.50489, 6.48811, 8.39504), equal to cpl's to all printed digits. The four family norms equal mexact's to 10⁻¹² (FLOAT).

**P5. The eigenvalue bounds (PROVED; inputs: the TMK entries enclose each entry at every point of the cell).**

Let G = AᵀA, where A is the TMK family matrix, or let A be a symmetric TMK matrix.

1. Take Q, the eigenvector matrix of the float centre value, as an exact constant. Bound ε ≥ ‖QᵀQ − I‖₂ outward.
2. For x = Qy, (1 − ε)|y|² ≤ |x|² ≤ (1 + ε)|y|². So λ_max(G) ≤ λ′/(1 − ε) when λ′ ≥ 0, and ≤ λ′/(1 + ε) when λ′ < 0, for any λ′ ≥ λ_max(QᵀGQ). If ε ≥ 1/2 the bound is +∞.
3. Write QᵀGQ = [[a, cᵀ], [c, D]], where a = |Aq₁|² is formed as a TMK, so its first order is exact. Bound |c| by β, and λ_max(D) by Gershgorin with Ball entries.
4. Then λ′ ≤ top2(a, β, γ), the larger eigenvalue of [[a, β], [β, γ]]. For a unit (y₁, y′): yᵀG′y ≤ a y₁² + 2β|y₁||y′| + γ|y′|².

Each ingredient is an upper end over the whole cell. Off-diagonal blocks use the dilation [[0, B], [Bᵀ, 0]], whose largest eigenvalue is ‖B‖₂.

**P6. The bulk matrix (PROVED as an identity of forms; input: rem:tl5-hf-blocks; checked FLOAT).**

The quadratic form ℬ_p is assembled in the variables (D̂₀Ψ, …, D̂₄Ψ, Ψ) from the four lines of rem:tl5-hf-blocks:

- S^MN⟨D̂_MΨ, D̂_NΨ⟩;
- |T|(2⟨D̂₀Ψ, 𝓡̂Ψ⟩ − ⟨D̂₁Ψ, 𝒞₁₀Ψ⟩ − Σ_j⟨D̂_(f_j)Ψ, 𝒞_(j0)Ψ⟩);
- |T|(−Σ_M η^MM 𝔇_M(D̂_MΨ, D̂₀Ψ) + ½Σ_M η^MM 𝔇₀(D̂_MΨ, D̂_MΨ));
- the 𝒵 terms 2z√cΩ̂⟨Ψ, w₊⟩ + 2z̲(Ω̂/√c)⟨Ψ, w₋⟩ and 𝔇_𝒵(Ψ, Ψ) + |Ψ|² div 𝒵.

It is then moved to (w₊, w₋, ξ_∥, Ψ) by D̂₀ = (w₊ + w₋)/2 and D̂₁ = (w₊ − w₋)/2. The blocks of the symmetric 90 × 90 matrix give 𝔟 as in def:tl5-hf-blocks, each through P5.

div 𝒵 is the divergence of the field 𝒵 = z ê₄ + z̲ ê₃ that the evaluator's weights define, computed by the chart's covariant derivative. The weights are built from R, and R depends on x at the 10⁻³ level in the approximant (∂_xR = 3.4 × 10⁻³ at the test point). So z̲ is not a function of (u, v) alone, and the true divergence carries b̂∂_x z̲, which the remark's formula omits. The difference is 1.5 × 10⁻⁶ relative in B₃₃ at the test point (FLOAT). It is recorded in §8 as a finding about the weights.

**P7. Child ∩ parent (PROVED).**

q = min(q_raw, q_parent) for upper ends and max for lower ends. The parent's q is an end on the parent cell, which contains the child, so q is an end on the child. By induction q is the intersection over the cell's ancestry. q ≤ q_parent holds by construction, which is the isotony R-WPE-K m4 asks for. A failed cell takes +∞ or 0, which the intersection then replaces by the parent's value.

**P8. K_rec^r at 𝔥 = 0 (PROVED).**

K² = a + 2b + (a² − ab + 4b²)^(1/2) is nondecreasing in a and b:

- ∂_a = 1 + (2a − b)/(2s) ≥ 0, since (2a − b)² ≤ 4s²;
- ∂_b = 2 + (8b − a)/(2s) ≥ 0, since a² ≤ 4s² ⟺ 3a² − 4ab + 16b² ≥ 0.

So the upper end is formed from a = 1/T_lo² and b = 1/lamM_lo, rounded up.
