### The zeroth-order step through the leaves, and the products of level four against their energies {#sec:tl5-hfomega}

This section sharpens, at level four and at the levels N ≥ 6, the zeroth-order steps of the words B, 1 ≤ |B| ≤ N − 2,
and of the word h, and, at level four, the products with no factor at a point. In the zeroth-order step of
[[lem:tl5-hff-zero]], in the form of [[lem:tl5-hfj-face]] (b) with 𝔨_γ of [[lem:tl5-hfpi-dir]], the part with |Ψ_(JB)|²
of a word JB of the face is bounded either through the density of JB itself or, the word being ZC with Z its first
letter, through |Ψ_(ZC)|² ≤ 𝔷² (|D̂Ψ_C|² + |Ψ_C|²) and the density of the shorter word C. The second way loses in four
places. It takes the whole gradient of Ψ_C where ℒ_ZΨ_C needs only the derivative along Z; it counts the six rotations,
where their derivatives, all along the leaf, need together only the largest eigenvalue λ̄_M of the matrix M of
[[lem:tl5-hf-fields]] (a) times the derivatives along the leaf; it applies the Cauchy–Schwarz inequality with the
weights |Z|² and 4|D̂Z|² of 𝔷 rather than with a parameter chosen at the point; and it adds the coefficient of the part
with D̂_(∂_γ)Ψ_C of the word C itself to that of the parts it receives, where the density allows the largest eigenvalue
of the quadratic form they make, which lies between the larger and the sum. A third way keeps the derivatives along the
fields and the leaf ([[lem:tl5-hfomega-rot]]), and at each point the step takes the best of the three ways
([[lem:tl5-hfomega-zero]]). In the products of level four the four factors of [[lem:tl5-hfu-mixed]] are bounded through
𝒥_g and then through 𝔍_g ≤ [𝔨₂]_t^(1/2) Y_s, which takes all the first derivatives and values against 𝔨₂, a supremum
over the face taken apart from the factor; and μ^(3/2) Y₁ is bounded through the whole second derivative of the words of
length two. We bound each factor against the energy of the face, with 𝔨₂′ for the first derivatives and 𝔨₂^j for the
rest under one supremum ([[lem:tl5-hfomega-fam]]), keep the coefficients of the transport along the curves under the
integral ([[lem:tl5-hfomega-transport]]), and in μ^(3/2) Y₁ and μ^(3/2) Y₂ transport only the derivative along ∂_γ,
which for μ^(3/2) Y₁ is the column of the second derivative of [[lem:tl5-hfpi-column]], with a weight of the transport
chosen face by face ([[lem:tl5-hfomega-mixed]]). The changes enter C_P⁰ and every constant formed from the zeroth-order
constants, and at level four S_M and 𝔯_M ([[def:tl5-hfomega-constants]], [[thm:tl5-hfomega4]], [[thm:tl5-hfomega]]). The
closing conditions are [[eq:tl5-hfomega-closing4]] and [[eq:tl5-hfomega-closing]]; every new constant is at most the one
of [[sec:tl5-hfpi]] it replaces, at level four for an admissible choice of the weights of the transport, and the earlier
closing conditions remain valid. The notation is that of [[sec:tl5-hfpi]].

**Lemma {#lem:tl5-hfomega-rot}** (The derivatives along the fields and along the leaf.) Let M be as in
[[lem:tl5-hf-fields]] (a), 𝔨₀^j as in [[lem:tl5-hfj-face]], 𝔨_γ, 𝔨̃_γ and 𝔨_∥ as in [[eq:tl5-hfpi-dir]], and, for a C¹
symmetric 2-tensor field Ψ, P₁ as in [[lem:tl5-hfpi-dir]] and P₀ := 2Ω̂² (z̲ + κ′ z) |Ψ|², as in the proof of
[[lem:tl5-hfj-face]] (a). Put

    λ̄_M := R² max(e^(−2(P + Q)), e^(2P), e^(2Q)),      d_K² := Σ_(a<b) |D̂K_ab|²,
    𝔨_(γ∥)(β, λ) := (β 𝔨_γ + λ 𝔨_∥ + ((β 𝔨_γ − λ 𝔨_∥)² + 4βλ (𝔨_γ − 𝔨̃_γ) 𝔨_∥)^(1/2))/2          {#eq:tl5-hfomega-kgp}

for numbers β, λ ≥ 0. Then λ̄_M is the largest eigenvalue of M, and for every C¹ symmetric 2-tensor field Ψ, at every
point, for every θ ∈ (0, 1) and all numbers β, λ ≥ 0:

(a) Σ_(a<b) |D̂_(K_ab)Ψ|² ≤ λ̄_M |∇̸Ψ|² and Σ_(a<b) |ℒ_(K_ab)Ψ|² ≤ θ⁻¹ λ̄_M |∇̸Ψ|² + 4(1 − θ)⁻¹ d_K² |Ψ|²;

(b) Σ_(Z∈Γ) |ℒ_ZΨ|² ≤ θ⁻¹ max(λ̄_M 𝔨_∥, 1 + c/κ′) P₁ + 4(1 − θ)⁻¹ (d_K² + |D̂T|²) 𝔨₀^j P₀;

(c) β |D̂_(∂_γ)Ψ|² + λ |∇̸Ψ|² ≤ 𝔨_(γ∥)(β, λ) P₁, and max(β 𝔨_γ, λ 𝔨_∥) ≤ 𝔨_(γ∥)(β, λ) ≤ β 𝔨_γ + λ 𝔨_∥, with equality on
the left when b̂ = 0.

*Proof.* By the proof of [[lem:tl5-hf-fields]] (a) the eigenvalues of M are R² e^(−2(P+Q)), R² e^(2P) and R² e^(2Q), so
λ̄_M is the largest. (a) As K_ab is tangent to the leaves and (f_j) is an orthonormal frame of the leaf, K_ab = Σ_j
ĝ(K_ab, f_j) f_j, so D̂_(K_ab)Ψ = Σ_j ĝ(K_ab, f_j) D̂_(f_j)Ψ and Σ_(a<b) |D̂_(K_ab)Ψ|² = Σ_(j,l) M_jl ⟨D̂_(f_j)Ψ,
D̂_(f_l)Ψ⟩. As M is symmetric with largest eigenvalue λ̄_M, this is at most λ̄_M Σ_j |D̂_(f_j)Ψ|² = λ̄_M |∇̸Ψ|². By
[[eq:tl5-hf-lie]], |ℒ_ZΨ| ≤ |D̂_ZΨ| + 2|D̂Z| |Ψ| for every vector field Z, as in the proof of [[lem:tl5-hff-zero]], and
(x + y)² ≤ θ⁻¹ x² + (1 − θ)⁻¹ y²; adding over a < b gives the second bound. (b) By the proof of
[[lem:tl5-hf-densities]], D̂_(ê₄)Ψ = √c Ω̂ w₊ and D̂_(ê₃)Ψ = (Ω̂/√c) w₋, so D̂_TΨ = √c Ω̂ (w₊ + w₋), as T = ê₄ + c ê₃,
and (x + y)² ≤ (1 + s)(x² + y²/s) with s = c/κ′ gives |D̂_TΨ|² ≤ (1 + c/κ′)(c Ω̂² |w₊|² + κ′ Ω̂² |w₋|²). Bound |ℒ_TΨ|²
as in (a) and add the second bound of (a); with λ̄_M |∇̸Ψ|² = λ̄_M 𝔨_∥ (c + κ′) Ω̂² |∇̸Ψ|², as 𝔨_∥ (c + κ′) Ω̂² = 1,
and |Ψ|² = 𝔨₀^j P₀ this gives (b). (c) Put x := (√c Ω̂ |w₊|, √κ′ Ω̂ |w₋|, (c + κ′)^(1/2) Ω̂ |∇̸Ψ|), so that |x|² = P₁,
and v := (1, (κ′/c)^(1/2), (𝔨_γ − 𝔨̃_γ)^(1/2)), so that |v|² = 𝔨_γ. By the proof of [[lem:tl5-hfpi-dir]]
(b), |D̂_(∂_γ)Ψ| ≤ v · x, the components of v and x being nonnegative, and |∇̸Ψ|² = 𝔨_∥ x₃². So the left side is at most
xᵀ A x with A := β v vᵀ + λ 𝔨_∥ e₃ e₃ᵀ, e₃ the third unit vector, which is at most the largest eigenvalue of A times P₁.
As A = U Uᵀ, with the two columns β^(1/2) v and (λ 𝔨_∥)^(1/2) e₃ of U, its nonzero eigenvalues are those of the 2 × 2
matrix Uᵀ U, which has the diagonal entries β 𝔨_γ and λ 𝔨_∥, the off-diagonal entry (βλ 𝔨_∥ (𝔨_γ − 𝔨̃_γ))^(1/2), the
trace β 𝔨_γ + λ 𝔨_∥ and the determinant βλ 𝔨_∥ 𝔨̃_γ ≥ 0. Its larger eigenvalue is 𝔨_(γ∥)(β, λ), which lies between the
larger diagonal entry and the trace, and is the larger diagonal entry when the off-diagonal entry vanishes, as it does
when b̂ = 0, 𝔨_γ − 𝔨̃_γ being κ′² b̂² e^(2ζ)/((c + κ′) Ω̂²). ∎

**Lemma {#lem:tl5-hfomega-zero}** (The zeroth-order steps with a third way.) In the setting of [[lem:tl5-hfj-face]] (b),
with 𝔨_γ in place of 𝔨₁ as in [[lem:tl5-hfpi-dir]] (c), let 𝔳₀, 𝔴₀ and ℓ_γ be those of the family of the zeroth-order
steps, put α := 𝔲₀^a + 4ℓ_γ and β := 𝔲₀⁻¹, let λ̄_M, d_K and 𝔨_(γ∥) be as in [[lem:tl5-hfomega-rot]], and let Θ_Ω be a
finite subset of (0, 1). For θ ∈ Θ_Ω put λ_θ := μ α λ̄_M/θ, z_θ := 4μ α d_K² 𝔨₀^j/(1 − θ),

    𝔨_(1,θ) := max(𝔨_(γ∥)(β, λ_θ), z_θ),
    𝔨_(f,θ) := μ α max(θ⁻¹ max(λ̄_M 𝔨_∥, 1 + c/κ′), 4(1 − θ)⁻¹ (d_K² + |D̂T|²) 𝔨₀^j),
    𝔨_(h,θ) := max(𝔨_(γ∥)(𝔶₀^h μ² β, λ_θ), 𝔶₀^h μ² α 𝔨₀^j + z_θ),

and, with the suprema over Σ₁(a, b),

    C_S^(f,Ω)(p)² := C_(E,0)(𝔶)² 𝔴₀(p)⁴ sup 𝔳₀⁴ R⁻³ min(max(α 𝔨₀^j, β 𝔨_γ),
                     max(β 𝔨_γ + 6μ 𝔷² 𝔨₂′ α, 7μ 𝔷² 𝔨₂^j α), min_(θ∈Θ_Ω) max(𝔨_(1,θ), 𝔨_(f,θ))),
    C_S^(h,Ω)(p)² := C_(E,0)(𝔶^h)² 𝔴₀(p)⁴ sup 𝔳₀⁴ R⁻³ min(max(α 𝔨₀^j, β 𝔨_γ),
                     max(β 𝔨_γ + 6μ 𝔷² 𝔨₂′ α, 6μ 𝔷² 𝔨₂^j α + 𝔶₀^h μ² max(α 𝔨₀^j, β 𝔨_γ)),
                     min_(θ∈Θ_Ω) max(𝔨_(1,θ), 𝔨_(h,θ))),                                          {#eq:tl5-hfomega-cs}

the last entry of each minimum omitted when Θ_Ω is empty. Then the conclusions of [[lem:tl5-hff-zero]] hold with
C_S^(f,Ω) and C_S^(h,Ω) in place of C_S^f and C_S^h, with the same parts with η₀ and the same C_(0,0)^h. Moreover
C_S^(f,Ω) ≤ C_S^(f,j) and C_S^(h,Ω) ≤ C_S^(h,j), these formed with 𝔨_γ, with equality when Θ_Ω is empty.

*Proof.* In the proof of [[lem:tl5-hfa-zero]], in the form that [[lem:tl5-hfj-face]] (b) gives it, with 𝔨_γ, the step
for a word B, 1 ≤ |B| ≤ N − 2, multiplies by μ^(|B|+2) an inequality whose face term is Σ_(|J|≤2) 𝔶_(|J|) ∫_Σ 𝔳₀⁴ R⁻³
(α |Ψ_(JB)|² + β |D̂_(∂_γ)Ψ_(JB)|²) dμ dτ₂/(1 − κκ′), Σ := Σ₁(a, b), and for a family 𝔚 adds these over B ∈ 𝔚; its first
and second ways of bounding the parts with |Ψ_(JB)|² give the first two entries of the minimum in C_S^(f,Ω)(p)². A third
way, for θ ∈ Θ_Ω: as in the second, write each word JB as ZC with Z its first letter, but bound the parts with |Ψ_(ZC)|²
together for each C. If C = J′B with |J′| ≤ 1, the words ZC with Z a rotation are the six words K_ab C, each a word JB
with |J| = |J′| + 1, with 𝔶_(|J|) μ^(|B|+2) ≤ μ μ^(|C|) as there; by [[lem:tl5-hfomega-rot]] (a) their parts are at most
μ μ^(|C|) α (θ⁻¹ λ̄_M |∇̸Ψ_C|² + 4(1 − θ)⁻¹ d_K² |Ψ_C|²), that is μ^(|C|) (λ_θ |∇̸Ψ_C|² + z_θ P₀[Ψ_C]). If C = B′ with
B = ZB′ ∈ 𝔚, the words ZB′ in 𝔚 are at most one for each Z ∈ Γ, each with 𝔶₀ μ^(|B|+2) ≤ μ μ^(|B′|), and by
[[lem:tl5-hfomega-rot]] (b) their parts are at most 𝔨_(f,θ) μ^(|B′|) (P₁ + P₀)[Ψ_(B′)]. Keep the parts with D̂_(∂_γ) as
they are, and collect for each word W its coefficients, each times 𝔳₀⁴ R⁻³ μ^(|W|). The word JB with |J| = 2 has only
β |D̂_(∂_γ)Ψ_W|², at most β 𝔨_γ P₁[Ψ_W] by [[lem:tl5-hfpi-dir]] (b). The word W = J′B with |J′| ≤ 1 has its own part
β |D̂_(∂_γ)Ψ_W|², with the weight 𝔶_(|J′|) μ^(|B|+2) ≤ μ^(|W|), and the part received from the six words K_ab W;
together they are at most β |D̂_(∂_γ)Ψ_W|² + λ_θ |∇̸Ψ_W|² + z_θ P₀[Ψ_W] ≤ 𝔨_(γ∥)(β, λ_θ) P₁[Ψ_W] + z_θ P₀[Ψ_W], by
[[lem:tl5-hfomega-rot]] (c), so at most 𝔨_(1,θ) (P₁ + P₀)[Ψ_W]. The word B′ has only the part received, at most 𝔨_(f,θ)
(P₁ + P₀)[Ψ_(B′)]. As β 𝔨_γ ≤ 𝔨_(γ∥)(β, λ_θ) ≤ 𝔨_(1,θ) and P₁ + P₀ = e_o + κ′ e_i, by the proof of [[lem:tl5-hfa-face]]
(c), every word carries at most max(𝔨_(1,θ), 𝔨_(f,θ)) times 𝔳₀⁴ R⁻³ μ^(|W|) (e_o + κ′ e_i)[Ψ_W]. The three classes have
the lengths |B| + 2, |B| + 1 or |B|, and |B| − 1, so they are disjoint, and in each the words are distinct, as there. At
each point of the face use, for all the pairs at once, the way and, for the third, the θ ∈ Θ_Ω for which the largest of
the coefficients is the smallest, the first in a fixed order of the ways and of Θ_Ω among those that attain it; the set
of the points where each is used is a Borel set, as all the functions are continuous. Every word then carries at most
𝔳₀⁴ R⁻³ times the minimum in C_S^(f,Ω)(p)², and the rest of the step gives its bounds with C_S^(f,Ω), as in the proof of
[[lem:tl5-hff-zero]].

For the word h, B = ∅, with the weights 𝔶^h as there, the words of the step are the J with |J| ≤ 2, and the first and
second ways give the first two entries of the minimum in C_S^(h,Ω)(p)². In the third way the word J with |J| = 2 carries
at most β 𝔨_γ; the word J with |J| = 1 receives from the six words K_ab J, each with the weight μ² = μ μ^(|J|), and has
its own part β |D̂_(∂_γ)Ψ_J|² with the weight 𝔶₁ μ² ≤ μ^(|J|), so it carries at most 𝔨_(1,θ); and h receives from the
six words K_ab, each with the weight 𝔶₁ μ² ≤ μ, and has its own parts α |h|² + β |D̂_(∂_γ)h|² with the weight 𝔶₀^h μ²,
so by [[lem:tl5-hfomega-rot]] (a) and (c) it carries at most 𝔨_(γ∥)(𝔶₀^h μ² β, λ_θ) P₁[h] + (𝔶₀^h μ² α 𝔨₀^j + z_θ) P₀[h]
≤ 𝔨_(h,θ) (P₁ + P₀)[h]. Choosing at each point as above gives C_S^(h,Ω), and the terms on S_a give C_(0,0)^h as in that
proof.

Finally, the first two entries of the minima in [[eq:tl5-hfomega-cs]] are the functions whose suprema give C_S^(f,j)(p)²
and C_S^(h,j)(p)², formed with 𝔨_γ, and the minima are at most them, with equality when Θ_Ω is empty. ∎

**Lemma {#lem:tl5-hfomega-transport}** (The transport along the curves at level four with the derivative along them.) In
the setting of [[lem:tl5-hfu-face]], let 𝔲 be a positive continuous function on D̄, r an integer with 1 ≤ r ≤ 4, and
(c₀, c₁) one of the two pairs (𝔲 + 2r² 𝔲⁻¹ |D̂∂_γ|², 2𝔲⁻¹) and (𝔲 + 2r |D̂∂_γ|, 𝔲⁻¹). Then for every smooth covariant
tensor field A of rank r on Q(t, b)

    ⟦A⟧_(∞,2)² ≤ [𝔳₀^(2r)]_t ∫_(S_t) |A|² dω
                 + ‖(𝔳₀^(2r) R⁻³ (c₀ |A|² + c₁ |D̂_(∂_γ)A|²))^(1/2)‖_Σ².                   {#eq:tl5-hfomega-transport}

For the first pair the right side is at most that of the second inequality of [[eq:tl5-hfu-face]] in the form of
[[lem:tl5-hfe-face]] (c).

*Proof.* In the proof of the second inequality of [[eq:tl5-hfu-face]], in the form of [[lem:tl5-hfe-face]] (c), the
derivative along a curve is (d/dv) |A|₀² = 2⟨A, ℒ_(∂_γ)A⟩₀, the forms being constant along the curves. As in the proof
of [[lem:tl5-hfpi-transport]], |ℒ_(∂_γ)A| ≤ |D̂_(∂_γ)A| + r |D̂∂_γ| |A|. For the first pair, 2⟨A, ℒ_(∂_γ)A⟩₀ ≤ 𝔲 |A|₀² +
𝔲⁻¹ |ℒ_(∂_γ)A|₀², which with |·|₀ ≤ 𝔳₀^r |·| and (x + y)² ≤ 2x² + 2y² is at most 𝔳₀^(2r) (c₀ |A|² + c₁ |D̂_(∂_γ)A|²).
For the second, 2⟨A, ℒ_(∂_γ)A⟩₀ ≤ 2𝔳₀^(2r) |A| |ℒ_(∂_γ)A|, by the Cauchy–Schwarz inequality for the forms, and with
2|A| |D̂_(∂_γ)A| ≤ 𝔲 |A|² + 𝔲⁻¹ |D̂_(∂_γ)A|² this is at most 𝔳₀^(2r) (c₀ |A|² + c₁ |D̂_(∂_γ)A|²). Integrating over ω ∈
S³ and in v with the factors e^(−φ), as in the proof of [[lem:tl5-hf4-face]] (a), with dω dv′ = R⁻³ dμ dτ₂/(1 − κκ′) on
the face, the integral over the part of Σ with v′ ≤ v is at most the last term of [[eq:tl5-hfomega-transport]], the
coefficients being kept under the integral, and the term on S_t is as there. As |D̂_(∂_γ)A| ≤ |∂_γ| |D̂A|, for the first
pair the function under that integral is at most 𝔱_(r,0)(t; 𝔲) |A|² + 𝔱_(r,1)(t; 𝔲) |D̂A|² at each point of Σ ⊂ Σ₁(t,
v*), which gives the last claim. ∎

**Lemma {#lem:tl5-hfomega-fam}** (The second derivatives over a weighted family, against the energies.) In the setting
of [[lem:tl5-hfu-fam]], with 𝔰 ≤ 𝔰₁ on Q(a, b), 𝔰₁ as in [[eq:tl5-hftheta-s1]] and every constant formed with 𝔰₁ as in
[[def:tl5-hftheta-constants]], let 𝔙, n, j, the numbers 𝔬_C, 𝔞_𝔄(𝔙) and w_C be as there, 𝒟_g and 𝔨₂′ as in
[[def:tl5-hfp-constants]], 𝔨₂^j as in [[lem:tl5-hfj-face]], 𝒳_γ, 𝔨_𝒳 and 𝔨_dir as in [[lem:tl5-hfpi-column]], ε_g as in
[[lem:tl5-hfpi-words]], 𝔵^Π := 𝔵^ψ + 𝔰₁ (1 − 𝔵^ψ), and put

    𝔩_D^Ω(𝔙) := k₁^D (1 + n^(1/2) 𝔵^ψ/(1 − 𝔵^ψ)),
    𝔩_J^Ω(𝔙) := μ^(1/2) (k₁^D 𝔷′ + (1 − 𝔰₁)⁻¹ 𝔯_♯) + (1 − 𝔰₁)⁻¹ 𝔞_𝔄(𝔙)
                + n^(1/2) 𝔵^ψ (k₁^(j,μ,p) − k₁^D + 2)/(1 − 𝔵^ψ),
    𝔩_D^(Ω,∂)(𝔙) := ∂_γ^1 n^(1/2) 𝔵^Π k₁^D/(1 − 𝔵^ψ),
    𝔩_J^(Ω,∂)(𝔙) := μ^(1/2) (𝔨_𝒳 𝔷′ + |∂_γ| 𝔯_♯) + ∂_γ^1 𝔞_𝔄(𝔙)
                    + ∂_γ^1 n^(1/2) (𝔵^Π (k₁^(j,μ,p) − k₁^D) + 2𝔵^ψ)/(1 − 𝔵^ψ),
    𝒟_γ(𝔙) := (Σ_(C∈𝔙) 𝔬_C² |𝒳_γ (D̂Ψ_(ZC))_(Z∈Γ)|²)^(1/2),
    P_𝔙 := (Σ_(C∈𝔙) 𝔬_C² w_C²)^(1/2) k₂^z ϱ(p)/(1 − 𝔵^z),                                        {#eq:tl5-hfomega-fam}

so that 𝔩_D^Ω(𝔙) + 𝔩_J^Ω(𝔙) is 𝔩(𝔙) of [[lem:tl5-hfu-fam]] in its form with index Θ. Then at every point of Q(a, b):

(a) (Σ_(C∈𝔙) 𝔬_C² |D̂²Ψ_C|²)^(1/2) ≤ 𝔩_D^Ω(𝔙) 𝒟_g + 𝔩_J^Ω(𝔙) 𝒥_g + P_𝔙, whose right side is at most that of
[[eq:tl5-hfu-fam]] in its form with index Θ;

(b) (Σ_(C∈𝔙) 𝔬_C² |D̂²Ψ_C(∂_γ, ·)|²)^(1/2) ≤ 𝒟_γ(𝔙) + 𝔩_D^(Ω,∂)(𝔙) 𝒟_g + 𝔩_J^(Ω,∂)(𝔙) 𝒥_g + ∂_γ^1 P_𝔙;

(c) 𝒟_g² ≤ 𝔨₂′ (1 − κκ′) ε_g, 𝒥_g² ≤ 𝔨₂^j (1 − κκ′) ε_g and 𝒟_γ(𝔙)² ≤ 𝔨_dir (1 − κκ′) ε_g.

*Proof.* (a) In the proof of [[lem:tl5-hfu-fam]], with 𝔰₁ in place of 𝔰₁^v as in [[def:tl5-hftheta-constants]], the
leading term of [[eq:tl5-hfz-rec]] for Ψ_C is k₁^D (Σ_Z |D̂Ψ_(ZC)|²)^(1/2); as the words ZC are distinct and 𝔬_C² ≤
μ^(|ZC|), its Euclidean norm over 𝔙 is at most k₁^D 𝒟_g, 𝒟_g counting the first derivatives alone. The terms with 𝔷_Z,
with 𝔯_♯ |Ψ_C| and with 𝔄 are bounded as there. By [[lem:tl5-hftheta-rec]] the bound of the second derivatives of the
shorter words holds with X^Θ of [[eq:tl5-hftheta-rec]], so, as in the proof of that lemma, (1 − 𝔰₁)⁻¹ |𝔑′_C| ≤ 𝔵^ψ
μ^(−(|C|+1)/2) (2𝒥_g + X^Θ) + 𝔵^z w_C P with P := k₂^z ϱ(p)/(1 − 𝔵^z), and (1 − 𝔰₁)⁻¹ |Σ_K 𝔔_CK ℒ^K(2R̂ic)| ≤ k₂^z ϱ(p)
≤ (1 − 𝔵^z) w_C P, as w_C ≥ 1; the parts with P add up to w_C P. As 2𝒥_g + X^Θ = (k₁^D 𝒟_g + (k₁^(j,μ,p) − k₁^D + 2)
𝒥_g)/(1 − 𝔵^ψ) and 𝔬_C μ^(−(|C|+1)/2) ≤ 1, 𝔬_C times the part with 𝔵^ψ is at most 𝔵^ψ (k₁^D 𝒟_g + (k₁^(j,μ,p) −
k₁^D + 2) 𝒥_g)/(1 − 𝔵^ψ), and the Euclidean norm over 𝔙 of this part is n^(1/2) times it. Adding the parts by
Minkowski's inequality gives the bound; with 𝒟_g ≤ 𝒥_g its right side is at most 𝔩(𝔙) 𝒥_g + P_𝔙, with 𝔩(𝔙) in its form
with index Θ.

(b) Let q be a point of Q(a, b) and C ∈ 𝔙. As |H(q)| ≤ 𝔰(q) ≤ 𝔰₁, [[lem:tl5-hfpi-column]] (b) applies to Ψ_C at q, with
u_Z = D̂Ψ_(ZC), with 𝔣 as in the proof of [[lem:tl5-hfz-words]] (b) and with (Σ_Z 𝔷_Z²)^(1/2) ≤ 𝔷′
(|D̂Ψ_C|² + |Ψ_C|²)^(1/2). By [[lem:tl5-hftheta-rec]], |D̂²Ψ_C| ≤ μ^(−(|C|+1)/2) X^Θ + w_C P at q, and, as in
(a), |𝔑′_C| ≤ (1 − 𝔰₁) (𝔵^ψ μ^(−(|C|+1)/2) (2𝒥_g + X^Θ) + 𝔵^z w_C P) and |Σ_K 𝔔_CK ℒ^K(2R̂ic)| ≤ (1 − 𝔰₁)(1 − 𝔵^z) w_C
P. So, as in the proof of [[lem:tl5-hfpi-words]], the last term of [[lem:tl5-hfpi-column]] (b) is at most ∂_γ^1
times |Σ_K 𝔄_CK(D̂Ψ_K, Ψ_K)| + μ^(−(|C|+1)/2) ((1 − 𝔰₁) 𝔵^ψ (2𝒥_g + X^Θ) + 𝔰₁ X^Θ) + w_C P, the parts with P adding up
to ((1 − 𝔰₁)(1 − 𝔵^z) + (1 − 𝔰₁) 𝔵^z + 𝔰₁) w_C P = w_C P, and the middle term is μ^(−(|C|+1)/2) (𝔵^Π k₁^D 𝒟_g + (𝔵^Π
(k₁^(j,μ,p) − k₁^D) + 2𝔵^ψ) 𝒥_g)/(1 − 𝔵^ψ). Multiply the bound of [[lem:tl5-hfpi-column]] (b) by 𝔬_C, take the Euclidean
norm over 𝔙 and apply Minkowski's inequality to each kind of term. The leading terms give 𝒟_γ(𝔙); as the words C are
distinct and 𝔬_C² ≤ μ μ^(|C|), the terms with 𝔷_Z and with |Ψ_C| give at most μ^(1/2) (𝔨_𝒳 𝔷′ + |∂_γ| 𝔯_♯) 𝒥_g; the
terms with 𝔄 give at most ∂_γ^1 𝔞_𝔄(𝔙) 𝒥_g, by the definition of 𝔞_𝔄(𝔙); the middle term, with 𝔬_C μ^(−(|C|+1)/2) ≤ 1,
gives n^(1/2) times its bound; and the terms with P give ∂_γ^1 P_𝔙. This is (b).

(c) By [[lem:tl5-hfj-face]] (a) with (α, β, β′) = (0, 1, 0) and (1, 1, 0), |D̂Ψ_C|² ≤ 𝔨₂′ (e_o + κ′ e_i)[Ψ_C]
and |Ψ_C|² + |D̂Ψ_C|² ≤ 𝔨₂^j (e_o + κ′ e_i)[Ψ_C]; multiplying by μ^(|C|), adding over |C| ≤ N and using (e_o + κ′
e_i)/(1 − κκ′) = ε₁ gives the first two bounds. By [[lem:tl5-hfpi-column]] (c) with Φ_Z := Ψ_(ZC), 𝒟_γ(𝔙)² ≤ 𝔨_dir Σ_C
𝔬_C² Σ_Z P₁[Ψ_(ZC)]; the words ZC are distinct, of length at most j + 1 ≤ N, with 𝔬_C² ≤ μ^(|ZC|), and P₁ ≤ e_o + κ′ e_i
by [[lem:tl5-hfpi-dir]] (b), which gives the third. ∎

**Lemma {#lem:tl5-hfomega-mixed}** (The products with no factor at a point, against the energies of the faces.) Let N =
4, and let t, b, Σ, ϱ and η₀ be as in [[lem:tl5-hfu-mixed]], with 𝔰 ≤ 𝔰₁ on Q(t, b), 𝔰₁ as in [[eq:tl5-hftheta-s1]], the
constants of [[def:tl5-hfu-constants]] and [[def:tl5-hfe-constants]] in their forms with index Π, 𝔩_D^Ω, 𝔩_J^Ω,
𝔩_D^(Ω,∂) and 𝔩_J^(Ω,∂) as in [[eq:tl5-hfomega-fam]], [·]_t the supremum over Σ₁(t, v*), and Y a number with Σ_(|I|≤4)
μ^|I| ∫_Σ e^(−φ) ε₁[Ψ_I] dμ dτ₂ ≤ Y². Let U_Ω be a finite set of positive continuous functions on D̄. Call an option a
pair o = (𝔲, (c₀, c₁)) with 𝔲 ∈ U_Ω and (c₀, c₁) one of the pairs of [[lem:tl5-hfomega-transport]] with r = 3 and this
𝔲, and let ∘ be one more option. Put

    𝔛^Ω_(1,t) := C_(E,3)(𝔶) 𝔵₃(t)^(1/2) [𝔨₂′^(1/2) + ϖ₁^(1/2) (𝔨₂^j)^(1/2)]_t,
    𝔛^Ω_(2,t) := C_(E,4)(𝔶) 𝔵₄(t)^(1/2) [𝔩_D^Ω(𝔙_Γ) 𝔨₂′^(1/2) + (𝔩_J^Ω(𝔙_Γ) + μ^(1/2) ϖ₂^(1/2)) (𝔨₂^j)^(1/2)]_t,
    𝔜_(o,t) := [𝔳₀⁶ R⁻³ (μ c₀ 𝔨₂′ + c₁ (𝔨_dir^(1/2) + 𝔩_D^(Ω,∂)(𝔙₂) 𝔨₂′^(1/2) + 𝔩_J^(Ω,∂)(𝔙₂) (𝔨₂^j)^(1/2))²)]_t^(1/2),
    𝔜′_(o,t) := 7 (μ/ν)^(3/2) [𝔳₀⁶ R⁻³ c₁ (∂_γ^1)²]_t^(1/2) ς_t,
    𝔜^Ω_(2,t) := min(𝔜_(2,t) [𝔨₂]_t^(1/2), min [𝔳₀⁴ R⁻³ max(c₀ 𝔨₀^j, c₁ 𝔨_γ)]_t^(1/2)),      {#eq:tl5-hfomega-factors}

the inner minimum over the 𝔲 ∈ U_Ω and the pairs (c₀, c₁) of [[lem:tl5-hfomega-transport]] with r = 2 and this 𝔲,
omitted when U_Ω is empty, and 𝔜_(∘,t) := 𝔜^l_(1,t) [𝔨₂]_t^(1/2), 𝔜′_(∘,t) := 𝔜′^l_(1,t). A choice of options assigns an
option o_t to each t ∈ [−10, u*], each option being assigned on a Borel set; it is admissible if 𝔜_(o_t,t) ≤ 𝔜_(∘,t) and
𝔜′_(o_t,t) ≤ 𝔜′_(∘,t) for every t. For a choice put 𝔜^Ω_(1,t) := 𝔜_(o_t,t) and 𝔜′^Ω_(1,t) := 𝔜′_(o_t,t), and, with w_t,
𝔠^Mq₁, 𝔠^Mq₂, 𝔛′^u_(2,t), 𝔜″^u_(1,t) and 𝔜″^u_(2,t) as in [[def:tl5-hfu-constants]],

    S_M^Ω := μ^(−3/2) ∫_(−10)^(u*) w_t (𝔠^Mq₁ 𝔛^Ω_(1,t) 𝔜^Ω_(1,t) + 𝔠^Mq₂ 𝔛^Ω_(2,t) 𝔜^Ω_(2,t)) dt,
    𝔯_M^Ω := μ^(−3/2) ∫_(−10)^(u*) w_t (𝔠^Mq₁ 𝔛^Ω_(1,t) (𝔜′^Ω_(1,t) ϱ + 𝔜″^u_(1,t) η₀)
             + 𝔠^Mq₂ (𝔛^Ω_(2,t) 𝔜″^u_(2,t) η₀ + 𝔛′^u_(2,t) 𝔜^Ω_(2,t) ϱ)) dt.

(a) With X₁, X₂, Y₁ and Y₂ as in [[lem:tl5-hfu-mixed]] on the face Σ, μ² X₁ ≤ 𝔛^Ω_(1,t) Y, μ² X₂ ≤ 𝔛^Ω_(2,t) Y +
𝔛′^u_(2,t) ϱ and μ^(3/2) Y₂ ≤ 𝔜^Ω_(2,t) Y + 𝔜″^u_(2,t) η₀, and for every option o, μ^(3/2) Y₁ ≤ 𝔜_(o,t) Y + 𝔜′_(o,t) ϱ +
𝔜″^u_(1,t) η₀.

(b) 𝔛^Ω_(1,t) ≤ 𝔛^u_(1,t) [𝔨₂]_t^(1/2), 𝔛^Ω_(2,t) ≤ 𝔛^u_(2,t) [𝔨₂]_t^(1/2) and 𝔜^Ω_(2,t) ≤ 𝔜_(2,t) [𝔨₂]_t^(1/2), with
the constants with index Π. For an admissible choice, S_M^Ω ≤ S_M^Π and 𝔯_M^Ω ≤ 𝔯_M^Π, with equality when U_Ω is empty,
∘ is chosen at every t and 𝔛^u_(1,t) [𝔨₂]_t^(1/2) and 𝔛^u_(2,t) [𝔨₂]_t^(1/2) are taken for 𝔛^Ω_(1,t) and 𝔛^Ω_(2,t).

*Proof.* (a) The steps are those of the proof of [[lem:tl5-hfu-mixed]], in which [[lem:tl5-hfu-fam]] is applied on Q(t,
b) with ϱ in place of ϱ(p) and w_C = ν^(−(|C|+1)/2); [[lem:tl5-hfomega-fam]] is applied in its place in the same way.
Put ε_Σ := (1 − κκ′) ε_g. For a continuous function g ≥ 0 on Σ, ‖g ε_Σ^(1/2)‖_Σ² = ∫_Σ e^(−φ) g² ε_g dμ dτ₂ ≤ [g]_t² Y²,
by the hypothesis on Y.

*μ² X₁.* The words JB of that step are distinct, with 𝔶_(|J|) μ⁴ ≤ μ^(|JB|), so (Σ_(J,B) 𝔶_(|J|) μ⁴ |D̂Ψ_(JB)|²)^(1/2) ≤
𝒟_g, and the remainders R′_(J,B) give at most ϖ₁^(1/2) 𝒥_g as there. By Minkowski's inequality over the pairs and
[[lem:tl5-hfomega-fam]] (c), (Σ_(J,B) 𝔶_(|J|) μ⁴ |ℒ^J D̂Ψ_B|²)^(1/2) ≤ (𝔨₂′^(1/2) + ϖ₁^(1/2) (𝔨₂^j)^(1/2)) ε_Σ^(1/2) at
each point, and so μ² X₁ ≤ 𝔛^Ω_(1,t) Y.

*μ² X₂.* [[lem:tl5-hfomega-fam]] (a) for 𝔙_Γ bounds the part with the D̂²Ψ_(JZ) by 𝔩_D^Ω(𝔙_Γ) 𝒟_g + 𝔩_J^Ω(𝔙_Γ) 𝒥_g +
P_(𝔙_Γ), where P_(𝔙_Γ) = 301^(1/2) 𝔗(𝔶) (μ/ν)² k₂^z ϱ/(1 − 𝔵^z) as there, and the remainders give at most μ^(1/2)
ϖ₂^(1/2) 𝒥_g. With (c), Minkowski's inequality over the pairs and in L² of the face, and the part with ϱ as there, μ² X₂
≤ 𝔛^Ω_(2,t) Y + 𝔛′^u_(2,t) ϱ.

*μ^(3/2) Y₁.* For an option o, apply [[eq:tl5-hfomega-transport]] with r = 3 and the pair of o to A := D̂Ψ_B in place of
[[eq:tl5-hfu-face]], and add over the 49 words B of length two; here D̂_(∂_γ)D̂Ψ_B = D̂²Ψ_B(∂_γ, ·), the first slot of
D̂² being the outer derivative. The term on S_t is at most (𝔜″^u_(1,t) η₀)², as there. At each point μ³ Σ_B |D̂Ψ_B|² ≤ μ
𝒟_g² ≤ μ 𝔨₂′ ε_Σ, as μ³ = μ μ^(|B|), and by [[lem:tl5-hfomega-fam]] (b) for 𝔙₂, whose sum of the 𝔬_C² w_C² is 49 (μ/ν)³,
and (c), (μ³ Σ_B |D̂²Ψ_B(∂_γ, ·)|²)^(1/2) ≤ L ε_Σ^(1/2) + 7 (μ/ν)^(3/2) ∂_γ^1 k₂^z ϱ/(1 − 𝔵^z), with L := 𝔨_dir^(1/2) +
𝔩_D^(Ω,∂)(𝔙₂) 𝔨₂′^(1/2) + 𝔩_J^(Ω,∂)(𝔙₂) (𝔨₂^j)^(1/2). As (x² + (y + z)²)^(1/2) ≤ (x² + y²)^(1/2) + z for x, y, z ≥ 0,
the function under the norm in [[eq:tl5-hfomega-transport]] is at most (𝔳₀⁶ R⁻³ (μ c₀ 𝔨₂′ + c₁ L²))^(1/2) ε_Σ^(1/2) + 7
(μ/ν)^(3/2) (𝔳₀⁶ R⁻³ c₁ (∂_γ^1)²)^(1/2) k₂^z ϱ/(1 − 𝔵^z), and Minkowski's inequality in L² of the face, with e^(−φ) ≤ 1
and Σ ⊂ Σ₁(t, v*) in the part with ϱ, bounds its norm by 𝔜_(o,t) Y + 𝔜′_(o,t) ϱ. With (x + y)^(1/2) ≤ x^(1/2) + y^(1/2)
this gives the bound for o. For ∘ it is the bound μ^(3/2) Y₁ ≤ 𝔜^l_(1,t) 𝔍_g + 𝔜′^l_(1,t) ϱ + 𝔜″^u_(1,t) η₀ of the
constants with index Π, which the proof of [[thm:tl5-hfpi4]] takes, with 𝔍_g ≤ [𝔨₂]_t^(1/2) Y by the second inequality
of [[eq:tl5-hfg-mixed]].

*μ^(3/2) Y₂.* For 𝔲 ∈ U_Ω and a pair (c₀, c₁) with r = 2, apply [[eq:tl5-hfomega-transport]] to A := Ψ_B in place of
[[eq:tl5-hfu-face]], added over the 343 words B of length three; the term on S_t is as there. By [[lem:tl5-hfj-face]]
(a) with (α, β, β′) = (c₀, 0, c₁) and 𝔨_γ in place of 𝔨₁ ([[lem:tl5-hfpi-dir]] (c)), and as μ³ = μ^(|B|), μ³ Σ_B
(c₀ |Ψ_B|² + c₁ |D̂_(∂_γ)Ψ_B|²) ≤ max(c₀ 𝔨₀^j, c₁ 𝔨_γ) ε_Σ, which gives the bound with that entry of the inner minimum
in 𝔜^Ω_(2,t); the bound with 𝔜_(2,t) [𝔨₂]_t^(1/2) is that of [[lem:tl5-hfu-mixed]] with 𝔍_g ≤ [𝔨₂]_t^(1/2) Y. All the
bounds hold, so the least of them does.

(b) By the proof of [[lem:tl5-hfa-zero]] and [[lem:tl5-hfj-face]] (a), 𝔨₂′ ≤ 𝔨₂^j ≤ 𝔨₂^a ≤ 𝔨₂, and 𝔩_D^Ω(𝔙_Γ) +
𝔩_J^Ω(𝔙_Γ) is 𝔩(𝔙_Γ) in its form with index Θ, which is its form with index Π. As the supremum of a sum is at most the
sum of the suprema, 𝔛^Ω_(1,t) ≤ C_(E,3)(𝔶) 𝔵₃(t)^(1/2) (1 + [ϖ₁]_t^(1/2)) [𝔨₂]_t^(1/2) = 𝔛^u_(1,t) [𝔨₂]_t^(1/2), and
likewise 𝔛^Ω_(2,t) ≤ 𝔛^u_(2,t) [𝔨₂]_t^(1/2); 𝔜^Ω_(2,t) ≤ 𝔜_(2,t) [𝔨₂]_t^(1/2) by its definition. S_M^Π and 𝔯_M^Π are
S_M^u and 𝔯_M^u of [[eq:tl5-hfu-constants]] with 𝔜^l_(1,t) and 𝔜′^l_(1,t) in place of 𝔜^u_(1,t) and 𝔜′^u_(1,t), in their
forms with index Π. For an admissible choice 𝔜^Ω_(1,t) ≤ 𝔜^l_(1,t) [𝔨₂]_t^(1/2) and 𝔜′^Ω_(1,t) ≤ 𝔜′^l_(1,t), and
comparing the integrands term by term, w_t, 𝔠^Mq₁ and 𝔠^Mq₂ being nonnegative, gives S_M^Ω ≤ S_M^Π and 𝔯_M^Ω ≤ 𝔯_M^Π;
with the choices stated the integrands are equal. ∎

**Definition {#def:tl5-hfomega-constants}** (The constants with index Ω.) Let N = 4 or N ≥ 6, let υ, 𝔲₀, 𝔲₁, the
families of forms, 𝔫, the setting, ϑ₁, ϑ₂, 𝔰₁ and the constants with index Π be as in [[def:tl5-hfpi-constants]], let
Θ_Ω be a finite subset of (0, 1), and, for N = 4, let U_Ω and a choice of options be as in [[lem:tl5-hfomega-mixed]].
The constants with index Ω are the constants with index Π formed with C_S^(f,Ω) and C_S^(h,Ω) of
[[lem:tl5-hfomega-zero]] in place of C_S^(f,j) and C_S^(h,j), in their forms with 𝔨_γ, wherever these enter: in C_P⁰ =
max(𝔤₁ C_S^(h,·), C_S^(f,·)), in 𝔨_rec^p and in 𝔐_p^(m) at the sites of [[def:tl5-hff-constants]], and in every constant
formed from these, for N = 4 among them C_P^v, 𝔎, 𝔎^D, S_F, 𝔯 and 𝔰_*, and for N ≥ 6 the 𝔨_rec(B), 𝔐^(m), C_(∞,μ)^(m),
C_P^♮, 𝔎, 𝔎^D, S_F, 𝔯 and 𝔰_*; and, for N = 4, with 𝔯_M^Ω of [[lem:tl5-hfomega-mixed]] in place of 𝔯_M^Π. Let S_F^Ω, 𝔯^Ω
and ε^Ω be S_F^Π, 𝔯^Π and ε^Π so formed, let S_M^Ω be as in [[lem:tl5-hfomega-mixed]] and ε_M^Ω := ε_M^Π for N = 4, and
S_M^Ω = ε_M^Ω := 0 for N ≥ 6, and put

    η_Ω := 1 − max(ϑ₁, ϑ₂) − 𝔯^Ω,      A_Ω := η_Ω^(−1/2) δ_w + η_Ω⁻¹ (ε^Ω + ε_M^Ω),      B_Ω := η_Ω⁻¹ (S_F^Ω + S_M^Ω).

For a number 𝔜 ≥ 0 let 𝔰_*^Ω[𝔜] be 𝔰_*^Π[𝔜] formed with the constants with index Ω, and, when 4A_Ω B_Ω < 1, put

    Y_Ω := 2A_Ω/(1 + (1 − 4A_Ω B_Ω)^(1/2)),      𝔰_*^Ω := 𝔰_*^Ω[Y_Ω].                      {#eq:tl5-hfomega-constants}

**Theorem {#thm:tl5-hfomega4}** (Level four, with the zeroth-order step through the leaves and the products against the
energies.) Let N = 4. In the setting of [[thm:tl5-hfpi4]], with the data named there (route (𝔰), υ, 𝔲₀, 𝔲₁, the two
families of forms for each face, 𝔫, ϑ₁, ϑ₂ and 𝔰₁ as in [[eq:tl5-hftheta-s1]]), a finite set Θ_Ω ⊂ (0, 1), a finite set
U_Ω of positive continuous functions on D̄, a choice of options as in [[lem:tl5-hfomega-mixed]] and the constants with
index Ω of [[def:tl5-hfomega-constants]], suppose: (a) η₀ < 𝔰₁; (b) the rates (1 − ϑ₁) a_o, (1 − ϑ₂) a_i are admissible
for (𝔅_N, E_o^N, E_i^N); (c) η_Ω > 0, the closing condition

    4 A_Ω B_Ω = 4 η_Ω^(−3/2) (δ_w + η_Ω^(−1/2) (ε^Ω + ε_M^Ω)) (S_F^Ω + S_M^Ω) < 1,          {#eq:tl5-hfomega-closing4}

and 𝔰_*^Ω < 𝔰₁. Then there is a solution g of the reduced problem on D^κ with Y_σ(g) ≤ Y_Ω for every σ ∈ [1/2, v*], and
the other conclusions of [[thm:tl5-hf4]] hold with 𝔰_*^Ω in place of 𝔰_*. If the choice of options is admissible, each
constant with index Ω is at most the one with index Π it replaces, η_Ω ≥ η_Π, A_Ω ≤ A_Π, B_Ω ≤ B_Π, Y_Ω ≤ Y_Π and 𝔰_*^Ω
≤ 𝔰_*^Π, with equality when Θ_Ω and U_Ω are empty, ∘ is chosen at every t and 𝔛^u_(1,t) [𝔨₂]_t^(1/2) and 𝔛^u_(2,t)
[𝔨₂]_t^(1/2) are taken for 𝔛^Ω_(1,t) and 𝔛^Ω_(2,t); so the hypotheses of [[thm:tl5-hfpi4]] imply these for such a
choice, the choice of ∘ at every t among them.

*Proof.* The proof of [[thm:tl5-hfpi4]] applies with the constants with index Ω, ε^Ω, 𝔯^Ω, η_Ω, A_Ω, B_Ω, Y_Ω, 𝔰_*^Ω[𝔜]
and [[eq:tl5-hfomega-closing4]] in place of those with index Π, with two changes.

*The zeroth-order steps.* Wherever that proof, through those it repeats, takes the conclusions of [[lem:tl5-hff-zero]]
with C_S^(f,j) and C_S^(h,j) of [[lem:tl5-hfj-face]] (b), in their forms with 𝔨_γ ([[lem:tl5-hfpi-dir]] (c)),
[[lem:tl5-hfomega-zero]] gives them with C_S^(f,Ω) and C_S^(h,Ω), with the same parts with η₀ and the same C_(0,0)^h.
The constants formed from these bounds are formed in the same way for all values of the zeroth-order constants.

*The products.* In Step 2, as in the proof of [[thm:tl5-hfu]], the terms 𝔑^M_I are bounded through the bounds of μ² X₁,
μ^(3/2) Y₁, μ² X₂ and μ^(3/2) Y₂ on the faces Σ := Σ₁(t, b′), b′ ≤ s, expanded with 𝔍_g ≤ [𝔨₂]_t^(1/2) Y_s. On these
faces Σ_(|I|≤4) μ^|I| ∫_Σ e^(−φ) ε₁[Ψ_I] dμ dτ₂ ≤ Y_s², by the definition of Y_s, and 𝔰 ≤ 𝔰₁ there, by Step 1; so
[[lem:tl5-hfomega-mixed]] (a) applies with Y := Y_s and the option o_t on the face Σ₁(t, b′), and the same expansion
gives S_M^Ω Y_s³ + 𝔯_M^Ω Y_s² + ε_M^Ω Y_s in place of S_M^Π Y_s³ + 𝔯_M^Π Y_s² + ε_M^Π Y_s. No other step uses S_M, 𝔯_M
or ε_M, and with these two changes the proof of [[thm:tl5-hfpi4]] gives the conclusions.

For the last claims let the choice be admissible. By [[lem:tl5-hfomega-zero]], C_S^(f,Ω) ≤ C_S^(f,j) and C_S^(h,Ω) ≤
C_S^(h,j), formed with 𝔨_γ, and by [[lem:tl5-hfomega-mixed]] (b), S_M^Ω ≤ S_M^Π and 𝔯_M^Ω ≤ 𝔯_M^Π, with equality as
stated. Every constant with index Π is nondecreasing in the zeroth-order constants, through maxima, minima, sums,
products, integrals and suprema with nonnegative coefficients, as in the proofs of the last claims of [[thm:tl5-hfpi4]]
and of the theorems it extends; 𝔯^Π is nondecreasing in 𝔯_M^Π, η_Π is nonincreasing in 𝔯^Π, and A_Π and B_Π are
nonincreasing in η_Π and nondecreasing in ε^Π, ε_M^Π, S_F^Π and S_M^Π. So each constant with index Ω is at most the one
it replaces, η_Ω ≥ η_Π, A_Ω ≤ A_Π, B_Ω ≤ B_Π, Y_Ω ≤ Y_Π as Y = 2A/(1 + (1 − 4AB)^(1/2)) is nondecreasing in A and B, and
𝔰_*^Ω ≤ 𝔰_*^Π as 𝔰_*^Π[𝔜] is nondecreasing in 𝔜 and in the constants. So (a)–(c) of [[thm:tl5-hfpi4]] give (a)–(c) here.
∎

**Theorem {#thm:tl5-hfomega}** (The levels N ≥ 6, with the zeroth-order step through the leaves.) Let N ≥ 6. In the
setting of [[thm:tl5-hfpi]], with the data named there (either route of [[eq:tl5-hff-routes]], υ with values in [1/7,
7], 𝔲₀, 𝔲₁, the two families of forms for each face, 𝔫, ϑ₁, ϑ₂ and 𝔰₁ as in [[eq:tl5-hftheta-s1]]), a finite set Θ_Ω ⊂
(0, 1) and the constants with index Ω of [[def:tl5-hfomega-constants]], suppose: (a) η₀ < 𝔰₁; (b) the rates (1 − ϑ₁)
a_o, (1 − ϑ₂) a_i are admissible for (𝔅_N, E_o^N, E_i^N); (c) η_Ω > 0, the closing condition

    4 A_Ω B_Ω = 4 η_Ω^(−3/2) (δ_w + η_Ω^(−1/2) ε^Ω) S_F^Ω < 1,                               {#eq:tl5-hfomega-closing}

and 𝔰_*^Ω < 𝔰₁. Then there is a solution g of the reduced problem on D^κ with Y_σ(g) ≤ Y_Ω for every σ ∈ [1/2, v*], and
the other conclusions of [[thm:tl5-hf]] hold with 𝔰_*^Ω in place of 𝔰_*. Each constant with index Ω is at most the one
with index Π it replaces, η_Ω ≥ η_Π, A_Ω ≤ A_Π, B_Ω ≤ B_Π, Y_Ω ≤ Y_Π and 𝔰_*^Ω ≤ 𝔰_*^Π, with equality when Θ_Ω is empty;
so the hypotheses of [[thm:tl5-hfpi]] imply these.

*Proof.* The proof of [[thm:tl5-hfpi]] with the chosen route applies with the constants with index Ω, ε^Ω, 𝔯^Ω, η_Ω,
A_Ω, B_Ω, Y_Ω, 𝔰_*^Ω[𝔜] and [[eq:tl5-hfomega-closing]] in place of those with index Π, S_M and ε_M being 0 at N ≥ 6,
with the change of the zeroth-order steps of the proof of [[thm:tl5-hfomega4]], at every level and for each option of
[[def:tl5-hft-constants]]. The last claims follow as in the proof of [[thm:tl5-hfomega4]], with no products. ∎

**Remark {#rem:tl5-hfomega-what}** (What changes.) In the zeroth-order step a word ZC hands the part α |Ψ_(ZC)|² of its
density to the shorter word C. The second way bounds |Ψ_(ZC)|² by 𝔷² (|D̂Ψ_C|² + |Ψ_C|²), and so by 𝔷² 𝔨₂′ and 𝔷² 𝔨₂^j
times the density of C, word by word. The third way bounds |Ψ_(ZC)| by |D̂_ZΨ_C| + 2|D̂Z| |Ψ_C| and keeps D̂_ZΨ_C as a
derivative along Z: for the six rotations, which are tangent to the leaves, these derivatives together are at most
λ̄_M |∇̸Ψ_C|², the count six and the |K_ab|² of 𝔷² giving way to one eigenvalue; for T, D̂_TΨ_C = √c Ω̂ (w₊ + w₋), which
the parts of the density with w₊ and w₋ bound with the factor 1 + c/κ′; and θ, chosen at each point from Θ_Ω, splits the
derivative from the term with D̂Z in place of the weights of 𝔷. A word C that receives from the six rotations has its
own part β |D̂_(∂_γ)Ψ_C|², and the two parts together, both bounded through P₁, are at most 𝔨_(γ∥) times P₁, the largest
eigenvalue of the quadratic form they make in the weighted components of D̂Ψ_C, at least the larger of β 𝔨_γ and λ_θ 𝔨_∥
and at most their sum, which the second way takes; it is the larger when b̂ = 0, as ∂_γ then has no component along the
leaf. The parts with |Ψ_C|² carry 𝔨₀^j, the parts with P₁ and P₀ being kept apart until the largest coefficient is
taken. The word h adds its own weight 𝔶₀^h μ² to both. At each point the step takes the best of the three ways, so the
third costs nothing where it does not gain; the classes of words are those of [[lem:tl5-hff-zero]], and one way serves
all of them at a point. The sites of C_S^j outside the families and the word h, and the parts with η₀, are unchanged. In
the products of level four, the four factors were bounded through 𝒥_g, which takes the values and the first derivatives
together against 𝔨₂, and through 𝔍_g ≤ [𝔨₂]_t^(1/2) Y_s, which takes the supremum of 𝔨₂ over the face apart from the
factor. They now carry the energy of the face under the supremum of each factor, with 𝔨₂′ for the first derivatives,
which are all that the words JB of X₁ and the leading terms of the recovery in X₂ need, and 𝔨₂^j for the rest; in X₁ the
remainders R′_(J,B) are contracted with the Ψ_(σB) alone, so 𝔨₀^j could replace 𝔨₂^j in their part, which is not done
here. In Y₁ the transport of the first derivatives of the 49 words of length two needs only their derivatives along ∂_γ,
the columns D̂²Ψ_B(∂_γ, ·) of [[lem:tl5-hfpi-column]], which [[lem:tl5-hfomega-fam]] (b) bounds as
[[lem:tl5-hfpi-words]] does in the first-order step; in Y₂ the 343 words of length three need their values and their
derivatives along ∂_γ, which [[lem:tl5-hfj-face]] (a) bounds with 𝔨₀^j and 𝔨_γ. The coefficients of the transport stay
under the integral ([[lem:tl5-hfomega-transport]]), and the weight 𝔲 is chosen face by face from U_Ω. For each face the
bound of μ^(3/2) Y₁ holds with every option, so [[thm:tl5-hfomega4]] holds for every choice; an option fixes 𝔜_(o,t) and
𝔜′_(o,t) together, the second with ϱ, and the containment needs both at most those of ∘, which is the admissibility; the
choice may differ from face to face. The parts with η₀ of the four bounds, the part with ϱ of μ² X₂, the coefficients
𝔠^Mq₁ and 𝔠^Mq₂, the factors w_t, the recovery at p, the counts, the thresholds, the weights, the forms and the rates
are unchanged. [[lem:tl5-hfxi-theta]] holds for [[thm:tl5-hfomega4]] and [[thm:tl5-hfomega]] with the constants with
index Ω in place of those with index Π, Θ_Ω, U_Ω and the choice of options being fixed with the other choices: the
zeroth-order constants with index Ω do not involve 𝔰₁, 𝔵^z, 𝔵^ψ or 𝔵^ψ_q; in the products these enter only through
𝔩_D^Ω, 𝔩_J^Ω, 𝔩_D^(Ω,∂), 𝔩_J^(Ω,∂) and ς_t, in the forms in which they enter 𝔩(𝔙), 𝔩_D^Π(𝔚) and 𝔩_J^Π(𝔚), which are
nondecreasing in 𝔰₁, and through minima of such numbers; in [[lem:tl5-hfxi-theta]] (a), 𝔵^Π is formed with 𝔵^(ψ,Ξ), and
the proof of [[lem:tl5-hfomega-fam]] holds with 𝔵^(ψ,Ξ), 𝔵^(z,Ξ) and X^(Θ,Ξ) in place of 𝔵^ψ, 𝔵^z and X^Θ, as that of
[[lem:tl5-hfpi-words]] does; (c) holds with s_Π replaced as in [[rem:tl5-hfpi-what]]; and at level four (d) holds for a
choice of options that is admissible with 𝔜_(o,t), 𝔜′_(o,t) and those of ∘ formed as in (a), ∘ at every t among them,
its comparison with index ψ passing through the constants with index Π. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the
hypotheses of [[thm:tl5-hfomega4]] and [[thm:tl5-hfomega]] are established in this paper for no background at 10 l5.

### Placement

This part, the comparison and the crosswalk rows below are instructions and notes for merging; they are not chapter
text. Old texts are quoted exactly from chapters/87-ten-l5.md at HEAD 3cd5e417 (the chapter 11,019 lines, md5 35af5ea3,
the same file as at 96871520; 3cd5e417 adds notes/reviews/R-RIG-AUD1.md only), where sec:tl5-hfphi is merged as Section
57.39 at 87:10469–10615 and sec:tl5-hfpi (P-GRD24) as Section 57.40 at 87:10617–11019, which ends the chapter. Line
numbers serve only to find the place. HEAD is now 71fce03d, which adds three notes (RIG-FAST, RIG-S3, R-RIG-AUD2) and no
chapter; chapter 87 is the same file, and item 3's numbers and checks were taken again on a fresh tree there; for the
fixed copy, on a fresh tree of 59f4c703, which adds this file and its report to 71fce03d.

*1. Where the section goes.* The section above, from its heading (label sec:tl5-hfomega) through the last line of
[[rem:tl5-hfomega-what]], is inserted at the end of [[ch:ten-l5]], after the last line of [[rem:tl5-hfpi-what]], the
closing remark of sec:tl5-hfpi (line 11020 once item 2 is applied), with one blank line before it, as a sibling "###"
section. No number already printed changes. It is the only place the dependences allow (item 4).

*2. The last sentence of [[rem:tl5-hfpi-what]] (87:11018–11019).* Old:

∂_γ^1 on a set on which 𝔟_Π ≤ 𝔟_o for all of these and |∂_γ| elsewhere. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the
hypotheses of [[thm:tl5-hfpi4]] and [[thm:tl5-hfpi]] are established in this paper for no background at 10 l5.

New (one line added, of 112 characters, 95 resolved; the two old lines are unchanged):

∂_γ^1 on a set on which 𝔟_Π ≤ 𝔟_o for all of these and |∂_γ| elsewhere. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the
hypotheses of [[thm:tl5-hfpi4]] and [[thm:tl5-hfpi]] are established in this paper for no background at 10 l5.
[[sec:tl5-hfomega]] sharpens the zeroth-order step and the products ([[thm:tl5-hfomega4]], [[thm:tl5-hfomega]]).

The longer "and the products of level four" would be 126 characters; the section's heading and thm:tl5-hfomega4 say
"level four".

*3. Nothing else changes.* No earlier text is edited: the sites listed in the Comparison keep their texts, and the new
constants are defined in lem:tl5-hfomega-zero, lem:tl5-hfomega-mixed and def:tl5-hfomega-constants by reference to them.
Merged at HEAD 3cd5e417 the section is Section 57.41, with Lemmas 57.319–57.323 (rot, zero, transport, fam, mixed),
Definition 57.324, Theorems 57.325 (thm:tl5-hfomega4) and 57.326 (thm:tl5-hfomega), Remark 57.327 and the displays
(57.229)–(57.236), after (57.221)–(57.228) of sec:tl5-hfpi; the chapter has 11,410 lines, the pointer line at 87:11020,
a blank line at 87:11021 and the section, 389 lines, at 87:11022–11410 (merged chapter md5 b6e4459e, the same at both
heads; these are the counts with the fixes of R-P-GRD25). Checks on a tree from git archive of 59f4c703 (71fce03d with
this file and its report) so merged: lint.py --chapters 62 files, 5,482 labels, 0 hits; assemble.py --check 0 problems;
the in-memory check of the assembled text [] 0; the longest resolved line of the paper 121 characters, the section's new
lines at most 120, the pointer line 95 once resolved.

*4. The place.* The section extends thm:tl5-hfpi4 and thm:tl5-hfpi and uses lem:tl5-hfpi-dir, eq:tl5-hfpi-dir,
lem:tl5-hfpi-column, lem:tl5-hfpi-words, lem:tl5-hfpi-transport and def:tl5-hfpi-constants by label, and its remark
cites lem:tl5-hfxi-theta and rem:tl5-hfpi-what; all of these are in Sections 57.38 and 57.40, so after sec:tl5-hfpi is
the earliest place, and it is the end of the chapter. There is no other place to weigh: before sec:tl5-hfpi every one of
these citations would point forward. sec:tl5-hfphi (Section 57.39) is not used.

*5. Order and re-basing.* The section is built on round 24's theorems as merged at 37494e35, thm:tl5-hfpi4 and
thm:tl5-hfpi: its constants are those with index Π with C_S^(f,j) and C_S^(h,j), in their forms with 𝔨_γ, replaced and,
at level four, S_M^Π and 𝔯_M^Π replaced; ε_M is kept. Besides the labels of sec:tl5-hfpi in item 4 it uses by label
lem:tl5-hf-fields (a), eq:tl5-hf-lie, lem:tl5-hf-densities, lem:tl5-hf4-face (a), lem:tl5-hfa-face (c),
lem:tl5-hfa-zero, lem:tl5-hff-zero, def:tl5-hff-constants, eq:tl5-hff-routes, def:tl5-hft-constants, lem:tl5-hfj-face
(a) and (b), def:tl5-hfp-constants, eq:tl5-hfz-rec, lem:tl5-hfz-words (b), lem:tl5-hfu-face, eq:tl5-hfu-face,
lem:tl5-hfu-fam, eq:tl5-hfu-fam, lem:tl5-hfu-mixed, def:tl5-hfu-constants, eq:tl5-hfu-constants, lem:tl5-hfe-face (c),
def:tl5-hfe-constants, eq:tl5-hfg-mixed, lem:tl5-hftheta-rec, eq:tl5-hftheta-rec, eq:tl5-hftheta-s1,
def:tl5-hftheta-constants, thm:tl5-hf, thm:tl5-hf4 and thm:tl5-hfu. If another section is merged after sec:tl5-hfpi
first, this section goes after that one instead, the pointer line of item 2, unchanged, is appended to that section's
closing remark in place of rem:tl5-hfpi-what, and the numbers of item 3 rise by its counts. If such a section changes a
statement this one uses by label, the section is re-based on it. The last sentences of [[rem:tl5-hfomega-what]] cite
lem:tl5-hfxi-theta, its parts (a), (c) and (d), and the replacement of s_Π stated in rem:tl5-hfpi-what (87:11015–11018);
if these change, so do those sentences.

### Comparison and the factors for the evaluation

Not chapter text. thm:tl5-hfomega4 acts at N = 4 on thm:tl5-hfpi4 (route (𝔰)); thm:tl5-hfomega acts at N ≥ 6 on
thm:tl5-hfpi (either route of eq:tl5-hff-routes, either option of def:tl5-hft-constants). Both keep every choice of
sec:tl5-hfpi (υ, 𝔲₀, 𝔲₁, the two families of forms per face, 𝔫, ϑ₁, ϑ₂ and 𝔰₁) and add a finite set Θ_Ω ⊂ (0, 1); at N =
4 they add a finite set U_Ω of positive continuous functions and a choice of options, one option per face parameter t on
Borel sets. The change is a sharper bound of fixed terms: in the zeroth-order step of the families and of the word h,
the parts |Ψ_(JB)|² handed to the shorter words (a third way, chosen at each point beside the two of lem:tl5-hfa-zero in
the form of lem:tl5-hfj-face (b)); and at level four the four factors of the products with no factor at a point, each
bounded against the energy of the face, with the column of the second derivative in μ^(3/2) Y₁ and the derivative along
∂_γ alone in μ^(3/2) Y₂.

**Containment.** With the same choices, each new theorem contains the one it extends, and through it every earlier
theorem at its levels in the range where that one contains it; at N = 4 this holds for an admissible choice of options
(lem:tl5-hfomega-mixed), the choice of ∘ at every t among them. Exactly where:
- C_S^(f,Ω) ≤ C_S^(f,j) and C_S^(h,Ω) ≤ C_S^(h,j), these in their forms with 𝔨_γ (lem:tl5-hfomega-zero): the integrands
  are the minima of the two old entries and the new one, so the comparison is pointwise, with equality for Θ_Ω empty.
  C_S^(f,j) and C_S^(h,j) enter the constants with index Π (def:tl5-hfpi-constants, 87:10914–10926, on lem:tl5-hfj-face
  (b), 87:9161–9162, and lem:tl5-hfa-zero, eq:tl5-hfa-cs, 87:8913–8917) at the sites of def:tl5-hff-constants
  (87:7924–7930): C_P⁰ = max(𝔤₁ C_S^(h,·), C_S^(f,·)) at the sites of lem:tl5-hfc-h and in 𝔎 and 𝔎₀, C_S^h in 𝔨_rec^p,
  and C_S^h for b = 0 and C_S^f for b ≥ 1 in 𝔐_p^(m), each with a nonnegative coefficient and through maxima, minima,
  sums, products, integrals and suprema, and directly, with nonnegative coefficients, in 𝔨_rec^r at N = 4 and in
  𝔨_rec^n(B) and 𝔨_rec^r(B) at N ≥ 6 (87:8640, 8281, 8593), which replace forms of 𝔨_rec^p and which the definition
  reaches by "wherever these enter" (it names the 𝔨_rec(B)); C_S^j at the one word (C_S^a of eq:tl5-hfa-cs in its forms)
  and the parts with η₀, C_(0,0)^h among them, keep their texts;
- at N = 4, 𝔛^Ω_(1,t) ≤ 𝔛^u_(1,t) [𝔨₂]_t^(1/2), 𝔛^Ω_(2,t) ≤ 𝔛^u_(2,t) [𝔨₂]_t^(1/2) and 𝔜^Ω_(2,t) ≤ 𝔜_(2,t) [𝔨₂]_t^(1/2)
  for every t, as 𝔨₂′ ≤ 𝔨₂^j ≤ 𝔨₂ and the supremum of a sum is at most the sum of the suprema (lem:tl5-hfomega-mixed
  (b)); for an admissible choice also 𝔜^Ω_(1,t) ≤ 𝔜^l_(1,t) [𝔨₂]_t^(1/2) and 𝔜′^Ω_(1,t) ≤ 𝔜′^l_(1,t), so S_M^Ω ≤ S_M^Π
  and 𝔯_M^Ω ≤ 𝔯_M^Π, the integrands compared term by term against eq:tl5-hfu-constants (87:7153–7156) with
  eq:tl5-hfe-constants (87:7581–7588) in their forms with index Π; ε_M^Ω := ε_M^Π;
- every constant with index Π is nondecreasing in the zeroth-order constants, and 𝔯^Π in 𝔯_M^Π (the last claims of
  thm:tl5-hfpi4 and thm:tl5-hfpi and of the theorems they extend); Y_Ω ≤ Y_Π, the smaller root being nondecreasing in A
  and B; 𝔰_*^Ω ≤ 𝔰_*^Π.

The reduction is by inequality, with equality when Θ_Ω and U_Ω are empty, ∘ is chosen at every t, and the old factors
𝔛^u_(1,t) [𝔨₂]_t^(1/2) and 𝔛^u_(2,t) [𝔨₂]_t^(1/2) are taken for 𝔛^Ω_(1,t) and 𝔛^Ω_(2,t), which lem:tl5-hfomega-mixed (a)
allows as upper bounds (the last claims of thm:tl5-hfomega4 and thm:tl5-hfomega); the closing conditions of sec:tl5-hfpi
stay valid beside the new ones, as no earlier theorem is changed, and the hypotheses of thm:tl5-hfpi4 (N = 4) and
thm:tl5-hfpi (N ≥ 6) imply those of thm:tl5-hfomega4, for an admissible choice, and of thm:tl5-hfomega. Both levels are
kept, with the routes, the options, the υ ranges and the free 𝔰₁ of sec:tl5-hfpi.

**The obstruction claim, checked.** Every new constant is a pointwise minimum with the old one, except one:
- Z1 (C_S^(f,Ω), C_S^(h,Ω)), 𝔛^Ω_(1,t), 𝔛^Ω_(2,t) and 𝔜^Ω_(2,t) are at most the old ones at every point or face, for
  every choice of Θ_Ω and U_Ω (𝔜^Ω_(2,t) carries the old 𝔜_(2,t) [𝔨₂]_t^(1/2) as an entry of its minimum);
- 𝔜₁ is not of this kind. An option fixes 𝔜_(o,t) and 𝔜′_(o,t) together, from one weight 𝔲 and one pair, and 𝔜′_(o,t),
  the part with ϱ, enters 𝔯_M and through it 𝔯, η, A and B. A weight below 𝔲_M can lower 𝔜_(o,t) under 𝔜^l_(1,t)
  [𝔨₂]_t^(1/2) and raise 𝔜′_(o,t) over 𝔜′^l_(1,t), so the option with the smaller 𝔜 does not give a smaller 𝔯_M, and a
  minimum taken over 𝔜 alone (the scope's "each a min with the old constant") does not give containment.
The draft therefore makes the choice of options a datum of the theorem and states containment for admissible choices (𝔜
and 𝔜′ both at most those of ∘), which include ∘ at every t. The theorem itself holds for every choice, as the bound of
μ^(3/2) Y₁ holds option by option (lem:tl5-hfomega-mixed (a)). This is not a mathematical obstruction: no earlier text
is edited, and the earlier theorems are contained as stated. The evaluator was given a switch for it (§3).

**The index Ω.** Section letters taken are none, 4, g, s, t, q, v, w, x, y, z, p, u, d, e, c, f, k, n, r, a, j, ψ, Θ, Ξ
and Π (P-GRD24's note); χ is reserved; l, h, ♯, ♭ and ♮ are taken as constant indices, and b, i, m and o are not free.
Ω, the letter suggested, is taken. In chapter 87 the plain Ω occurs on 50 lines and never on a constant: Ω² := e^(2W) in
the residual's frame (87:791–932, 1087–1089, 1446, 4042–4089), a proof-local Ω at 87:1725–1737, and the Casimir operator
Ω := −Σ_(a<b) ℒ_(K_ab)² of 87:5969–7039. No 𝔛^Ω, 𝔜^Ω, S_M^Ω, 𝔯_M^Ω, C_S^(f,Ω), C_S^(h,Ω), 𝔩_D^Ω, 𝔩_J^Ω, 𝔩_D^(Ω,∂),
𝔩_J^(Ω,∂), η_Ω, A_Ω, B_Ω, Y_Ω, S_F^Ω, 𝔯^Ω, ε^Ω, 𝔰_*^Ω, Θ_Ω, U_Ω, λ̄_M, d_K, 𝔨_(γ∥), λ_θ, z_θ, 𝔨_(1,θ), 𝔨_(f,θ), 𝔨_(h,θ),
𝒟_γ(𝔙), P_𝔙, ε_Σ, 𝔜_(o,t) or 𝔜′_(o,t) occurs in chapter 87 at HEAD 3cd5e417, and no label has the prefix tl5-hfomega
(checked by grep). The labels are ASCII, prefix tl5-hfomega. Near-clashes a reader may flag: the index Ω beside Ω̂,
which the section's formulas carry (P₀, 𝔨_∥, D̂_TΨ = √c Ω̂ (w₊ + w₋)), and beside the Casimir operator Ω; the pair (c₀,
c₁) beside the constant c of the frame and the proof-local c₀ of 87:1688, 2336 and 2861; z_θ beside z of P₀ = 2Ω̂² (z̲ +
κ′ z); λ_θ and the arguments β, λ of 𝔨_(γ∥) beside the wavelength λ of the seeds; α, β of lem:tl5-hfomega-zero beside
(α, β, β′) of lem:tl5-hfj-face (a), with the same roles (the coefficients of |Ψ|² and of |D̂_(∂_γ)Ψ|²); P_𝔙 and the
proof-local P (as in the proof of lem:tl5-hftheta-rec, 87:9762) beside the metric functions P and Q of λ̄_M; 𝒟_γ(𝔙)
beside 𝒟_γ(𝔚) of lem:tl5-hfpi-words, the same functional on another family; the option ∘.

**Both constraints.** Level four: C_S^(f,Ω) and C_S^(h,Ω) enter C_P⁰, 𝔨_rec and C_P^v, and through them the entries of
𝔰_* and 𝔎, 𝔎^D and S_F (the closing); S_M^Ω enters the closing (B_Ω) beside S_F^Ω; 𝔯_M^Ω enters 𝔯^Ω, so η_Ω, A_Ω and
B_Ω. Levels N ≥ 6: C_S^(f,Ω) and C_S^(h,Ω) enter C_P⁰, the 𝔨_rec(B) and 𝔐^(m), so C_(∞,μ)^(m), C_P^♮ and 𝔰_*, and 𝔎, 𝔎^D
and S_F; there are no products. Unchanged: the first-order constants with index Π, C_S^j at the one word, the parts with
η₀, the part with ϱ of μ² X₂ (𝔛′^u_(2,t)), ε_M, 𝔜″^u_(1,t) and 𝔜″^u_(2,t), the coefficients 𝔠^Mq₁ and 𝔠^Mq₂, w_t, the
recovery at p, the counts, the thresholds and 𝔰₁, the forms and the rates.

1. Scoped first (notes/reports/SCOPE-H.md, §1, §3 and §6 recommendations 1 and 2, as one section at both levels; sites
   in chapter 87 at HEAD 3cd5e417). The draft follows SCOPE-H §3's plan (one lemma and a corollary for Z1, three lemmas
   for the S_M levers, a definition and the theorems with a new index), with these differences.
   - The containment of 𝔜₁ (above, the obstruction claim). SCOPE-H §3 has every candidate take "the smaller of the new
     bound and the one it replaces", and keeps the part with ϱ "in its old form at the new weight". For 𝔜₁ the two parts
     of an option go together: the draft states the theorem for every choice of options and the containment for
     admissible ones, and the evaluator was given SH_YCON (§3) to run the admissible choice beside the free one.
   - Z1 is one lemma, lem:tl5-hfomega-rot, with SCOPE-H's corollary of lem:tl5-hfpi-dir as its part (c). SCOPE-H's
     λ_top(β, λ) = T/2 + (T²/4 − βλ 𝔨̃_γ 𝔨_∥)^(1/2), T = β 𝔨_γ + λ 𝔨_∥, is 𝔨_(γ∥)(β, λ) of eq:tl5-hfomega-kgp, as T² −
     4βλ 𝔨̃_γ 𝔨_∥ = (β 𝔨_γ − λ 𝔨_∥)² + 4βλ (𝔨_γ − 𝔨̃_γ) 𝔨_∥; the form with the square of a difference shows it real and
     equal to the larger diagonal entry when b̂ = 0. Its proof is the 2 × 2 Gram matrix of the two columns β^(1/2) v and
     (λ 𝔨_∥)^(1/2) e₃, with determinant βλ 𝔨_∥ 𝔨̃_γ.
   - The leaf eigenvalue. SCOPE-H §3 item 1 reads Σ_(a<b) K_ab ⊗ K_ab = γ₀⁻¹ for the largest eigenvalue of M; the draft
     writes K_ab = Σ_j ĝ(K_ab, f_j) f_j in the orthonormal frame of the leaf, so that Σ_(a<b) |D̂_(K_ab)Ψ|² is the
     quadratic form of M_jl = Σ_(a<b) ĝ(K_ab, f_j) ĝ(K_ab, f_l) in the D̂_(f_j)Ψ, whose eigenvalues the proof of
     lem:tl5-hf-fields (a) gives as R² e^(−2(P+Q)), R² e^(2P) and R² e^(2Q).
   - T. SCOPE-H's constant 1 + c/κ′ of |D̂_TΨ|² is proved through D̂_TΨ = √c Ω̂ (w₊ + w₋) (the frame of
     lem:tl5-hf-densities, T = ê₄ + c ê₃), which uses only the parts of P₁ with w₊ and w₋; that is why the leaf part
     λ̄_M |∇̸Ψ|², on the third part of P₁, enters by a maximum, max(λ̄_M 𝔨_∥, 1 + c/κ′), and not by a sum.
   - d_K² := Σ_(a<b) |D̂K_ab|² pointwise in the text, with |D̂T|² for T apart; SCOPE-H's d² ≤ 6 max_Z |D̂Z|² is the
     evaluator's global bound (DZ1, SH_DDF = 1), which bounds the text's from above.
   - The weights of the classes. The text has α = 𝔲₀^a + 4ℓ_γ, 𝔲₀^a = 𝔲₀ + 4|D̂∂_γ| (lem:tl5-hfa-zero in the form of
     lem:tl5-hfj-face (b)), and β = 𝔲₀⁻¹; SCOPE-H's α with L₀ is the evaluator's form of the same. The class of h has
     the weight 𝔶₀^h μ² (SCOPE-H's t) on its own parts, on both the P₁ and the P₀ side.
   - The way is chosen at each point for all the classes at once ("for all the pairs at once" in the proof), as in
     lem:tl5-hff-zero, with a Borel choice; this is SCOPE-H's form, each integrand being one minimum over the ways of
     the largest coefficient of the classes.
   - The transport at level four. SCOPE-H §3 item 1 takes lem:tl5-hfpi-transport, whose second form carries 4ℓ_γ (6ℓ_γ
     for r = 3) from the forms of lem:tl5-hfj-forms. The products live in the setting of lem:tl5-hfu-face, whose forms
     (lem:tl5-hft-face (c)) have constant coefficients, so ℒ_(∂_γ) h₀ = 0 and lem:tl5-hfomega-transport has no ℓ_γ: the
     pairs are (𝔲 + 2r² 𝔲⁻¹ |D̂∂_γ|², 2𝔲⁻¹) and (𝔲 + 2r |D̂∂_γ|, 𝔲⁻¹). The evaluator's ℓ_γ = P21LG = 0 (SCOPE-H §4), so
     its forms are the text's here. The lemma keeps the two coefficients under the integral, which SCOPE-H §1.2 item 3
     asks for ("the face supremum is of the product").
   - The column of 𝔙₂ (SCOPE-H §3 item 3, "the count") is lem:tl5-hfomega-fam (b): lem:tl5-hfpi-words' proof for a
     family 𝔙 of lem:tl5-hfu-fam, the weights 𝔬_C and w_C, with n^(1/2) for the nonlinear part and 𝔞_𝔄(𝔙) for the
     couplings, and the parts with ϱ adding up to w_C P exactly. For 𝔙₂ the sum of the 𝔬_C² w_C² is 49 (μ/ν)³, which
     gives the 7 (μ/ν)^(3/2) of 𝔜′_(o,t). Its hypothesis |H| ≤ 𝔰₁ pointwise comes from 𝔰 ≤ 𝔰₁ on Q(t, b), which the
     proof of thm:tl5-hfpi4 has from its Step 1 on the faces Σ₁(t, b′), b′ ≤ s.
   - The part with ϱ of 𝔜₁ is written out: 𝔜′_(o,t) = 7 (μ/ν)^(3/2) [𝔳₀⁶ R⁻³ c₁ (∂_γ^1)²]_t^(1/2) ς_t, the column's part
     with ϱ being ∂_γ^1 P_𝔙 (SCOPE-H: "deduced, not written out").
   - Route B in 𝔛₁: SCOPE-H takes the remainders R′_(J,B) against 𝔨_μ = 𝔨₂^j, as the draft does; they are contracted
     with the Ψ_(σB) alone, so 𝔨₀^j would serve there (item 4).
   - 𝔜₂ (SCOPE-H §3 item 1) is written as a minimum of the old factor and the new ones, over U_Ω and the two pairs with
     r = 2, the coefficient max(c₀ 𝔨₀^j, c₁ 𝔨_γ) from lem:tl5-hfj-face (a) with 𝔨_γ in place of 𝔨₁.
   - SCOPE-H's weights 𝔲₀ "per face by G0u's rule re-formed on the new integrand" are not part of the text: 𝔲₀ is a
     datum of the theorem, as in sec:tl5-hfpi, and the evaluator's rule chooses it.
2. What is drafted.
   - lem:tl5-hfomega-rot: λ̄_M the largest eigenvalue of M; (a) the rotations' derivatives through the leaf gradient,
     and their Lie derivatives with a parameter θ; (b) all seven fields of Γ against P₁ and P₀; (c) the joint constant
     𝔨_(γ∥) of β |D̂_(∂_γ)Ψ|² + λ |∇̸Ψ|², between the larger diagonal entry and the trace, the larger when b̂ = 0.
   - lem:tl5-hfomega-zero: the third way in the zeroth-order step of the families and of h, the three classes of words
     (|J| = 2; J′B with |J′| ≤ 1, which receive from the six words K_ab W; B′, which receive from at most one Z ∈ Γ per
     field), the way and θ chosen at each point; C_S^(f,Ω) ≤ C_S^(f,j), C_S^(h,Ω) ≤ C_S^(h,j), with equality for Θ_Ω
     empty.
   - lem:tl5-hfomega-transport: the transport of lem:tl5-hfe-face (c) for rank r with D̂_(∂_γ) and the coefficients
     under the integral; the first pair at most that lemma's form.
   - lem:tl5-hfomega-fam: route B in the second derivatives over a weighted family (𝔩_D^Ω with 𝒟_g, 𝔩_J^Ω with 𝒥_g), the
     column over the family with the third energy 𝒟_γ(𝔙), and the three energies against ε_g with 𝔨₂′, 𝔨₂^j and 𝔨_dir.
   - lem:tl5-hfomega-mixed: the four products against the energy of the face, the options, admissibility, S_M^Ω and
     𝔯_M^Ω; (b) the comparisons with the constants with index Π.
   - def:tl5-hfomega-constants, thm:tl5-hfomega4 (N = 4, route (𝔰)) and thm:tl5-hfomega (N ≥ 6, either route and
     option), on round 24's thm:tl5-hfpi4 and thm:tl5-hfpi with 𝔰₁ free as there.
   - rem:tl5-hfomega-what, with how lem:tl5-hfxi-theta carries over to thm:tl5-hfomega4 and thm:tl5-hfomega: with index
     Ω in place of index Π, Θ_Ω, U_Ω and the choice fixed; the zeroth-order constants with index Ω do not involve 𝔰₁,
     𝔵^z, 𝔵^ψ or 𝔵^ψ_q; in the products these enter through 𝔩_D^Ω, 𝔩_J^Ω, 𝔩_D^(Ω,∂), 𝔩_J^(Ω,∂) and ς_t in the forms in
     which they enter 𝔩(𝔙), 𝔩_D^Π(𝔚) and 𝔩_J^Π(𝔚), nondecreasing in 𝔰₁, and through minima of such numbers; 𝔵^Π formed
     with 𝔵^(ψ,Ξ) in (a), the proof of lem:tl5-hfomega-fam closing with 𝔵^(ψ,Ξ), 𝔵^(z,Ξ) and X^(Θ,Ξ); (c) with s_Π
     replaced as in rem:tl5-hfpi-what; and, at level four, (d) for a choice admissible with the numbers of (a).
   - Not drafted, as directed: recommendation 3 (SH_EX1, the exact count of E₁'s column, already in the text) is an
     evaluator matter and is not used in the runs below; recommendation 4 (the joint 𝔨_dir) is to be measured at the
     points of D̄ before it is drafted, and is neither drafted nor measured here (item 4).
3. What it gives (computed). Assumptions:
   - every supremum at one point: each constant is the evaluator's supremum over its grid points, at one of them, and
     each gain is that of a run at the parameters named; with other choices the supremum, the leading entry or the
     optimum may move, so the gains are figures of these runs and not bounds of the theorems at other choices; the upper
     figures below are bounds for this section's changes at these parameters only;
   - one μ: every run is at round 24's optimum μ for its case (10⁻⁵ / 3 × 10⁻⁵ / 10⁻⁶ / 3 × 10⁻⁶ at both levels), the
     rest of the optimum chosen again by the rule; the other values of round 24's μ grids were not rerun, and with μ
     free the figure can only rise, so in this respect each gain is a lower figure;
   - the runs are mine, one at a time at nice 19: SCOPE-H's evaluator (scratchpad/scopeh/levelJ.py, md5 54f24f8c, with
     c_* at u*, run with SH_CSTAR = 0.375 as directed; kept as scratchpad/pgrd25/levelJ_54f24f8c.py), copied to
     scratchpad/pgrd25/levelJ.py (md5 f8fc0999) with one switch added, SH_YCON (below), inside the level-four products
     only; on round 24's headline settings and grids (records _vq_dDK_w5s), 𝔨_μ = 𝔨₂^j; records
     scratchpad/pgrd25/levelV_s*_6_*_vq_dDK_ZC.json (level six), levelV_s*_4_*_vq_dDK_ZSY.json (level four, admissible)
     and levelV_s*_4_-2.0_vq_dDK_ZSC.json (level four, free, D_A), logged in scratchpad/pgrd25/runs.done;
   - Z1 is SCOPE-H's SH_ROT (the third way: λ̄_M, the evaluator's global d² = 6 max |D̂Z|² with SH_DDF = 1, θ on the
     grid 0.3, 0.5, 0.7, 0.8, 0.9, 0.95, 0.98, 0.995, 𝔨_(γ∥) with 𝔨_∥ = 𝔨_dir, SD_LEAD = 1); the S_M levers are SH_SM,
     SH_SMR (𝔛₁, 𝔛₂ and 𝔜₂ by route B against the energy of the face, 𝔜₂ with the weight and the energies apart) and
     SH_YCOL (the column of 𝔙₂ in 𝔜₁); SH_EX1 (recommendation 3) is off in every run;
   - the evaluator's forms bound the text's from above (deduced from levelJ.py): it takes the suprema of the parts of 𝔜₁
     (p1, p2) and of 𝔛^Ω_(1,t) and 𝔛^Ω_(2,t) separately, which bounds the supremum of each sum; dgam, with |∂_γ| ≤ dgam
     ≤ √2 |∂_γ| and √2 ∂_γ^1 ≤ dgam, for |∂_γ| and ∂_γ^1; d² global for d_K² pointwise; its bound HMAX of 𝔰₁ for |H| in
     the column of 𝔙₂ (HMAX ≥ every 𝔰₁ the runs take); the part with ϱ of 𝔜₁ as 2 dgam²/𝔲, at least the text's c₁
     (∂_γ^1)²; the forms of lem:tl5-hfomega-transport with 6ℓ_γ and ℓ_γ = 0, which are the text's;
   - SH_YCON = 1 admits an option of 𝔜₁ at a face only where its part with ϱ is at most the old one's in the evaluator's
     forms, which holds exactly where 𝔲 ≥ 𝔲_M there; 𝔲 ≥ 𝔲_M gives the text's 𝔜′_(o,t) ≤ 𝔜′^l_(1,t) there, as c₁ ≤ 2𝔲⁻¹
     ≤ 2𝔲_M⁻¹ and ∂_γ^1 ≤ |∂_γ|, and the evaluator keeps the new option only where its 𝔜 is below the old one in its own
     forms, so the text's 𝔜_(o,t) ≤ 𝔜^l_(1,t) [𝔨₂]_t^(1/2) is not certified there (item 4); with SH_YCON = 0 the option
     is chosen on 𝔜 alone (SCOPE-H's ZS and ZSC, the free choice of the theorem); so "admissible" below, for these runs,
     means admissible in the evaluator's forms, which certifies the text's condition on the part with ϱ and not that on
     𝔜;
   - order: seed 1 D_A / seed 2 D_A / seed 1 D* / seed 2 D*; baselines round 24's headline at c_* at u*: level six
     −26.710 / −24.520 / −35.744 / −30.986 (seed 1 D_A −26.70968, SCOPE-H's record with c_* at u*; the others are
     unmoved by c_*, 𝔰₁ below the cap or c_* exact), level four −20.544 / −19.475 / −27.150 / −23.952 (seed 1 D_A
     −20.54440, the same).

   - Level six, thm:tl5-hfomega (route (𝔯), as in round 24's optima; Z1 only, as there are no products): −26.501 /
     −24.386 / −35.679 / −30.957, gains **+0.209 / +0.134 / +0.065 / +0.029** (+0.2091 / +0.1337 / +0.0648 / +0.0290;
     seed 1 D_A +0.206 on the −26.706 printed without c_*). These are SCOPE-H's Z figures to the printed digits (its
     §2.1, record), and the seed 1 D_A figure −26.50056 is its ZC record to every digit. The gain is about round 24's
     lead of C_P⁰ over the entry 𝔐^(2) (0.207 / 0.132 / 0.060 / 0.028, P-GRD24), and 0.005 more in seed 1 D* at a moved
     optimum: there the grid level x of 𝔵^z 0.95 → 0.4, 𝔰₁ 1.31 × 10⁻⁴ → 5.21 × 10⁻⁵, ϑ₁ 0.0043 → 0.00129, ϑ₂ 0.1 →
     0.03; in the other three the optimum is round 24's. 𝔰_* binds in all four, the closing 2.85 / 2.17 / 5.26 / 4.52
     decades away (round 24: 2.89 / 2.25 / 4.88 / 4.53). At the optimum C_P⁰ falls by 0.350 / 0.381 / (moved) / 0.454
     (log₁₀ 20.535 → 20.185, 17.891 → 17.510, 23.606 → 23.152), and the supremum of C_S^(h,·) by 0.380 / 0.428 / 0.474 /
     0.558 (the records' a_CSh_sup, against a fixed older form: −0.044 → −0.424, −0.027 → −0.455, −0.066 → −0.540,
     −0.045 → −0.603); where the optimum does not move, C₁ does not, and the entry, which carries C_S^h and C_S^f
     through 𝔐_p^(m), falls by 0.0013–0.0018. Afterwards the entry 𝔐^(2) leads 𝔰_*'s θ-weighted supremum, by 0.140 /
     0.247 over C_P⁰ in D_A and 0.307 / 0.358 over C₁ in D* (C_P⁰ 0.058 / 0.067 below C₁ there).
   - Level four, thm:tl5-hfomega4 (route (𝔰)), Z1 and the S_M levers, the admissible choice (SH_YCON = 1; records _ZSY):
     −20.297 / −19.305 / −27.033 / −23.916, gains **+0.248 / +0.170 / +0.117 / +0.036** (+0.2478 / +0.1702 / +0.1166 /
     +0.0357). In D_A the closing binds, as in round 24, with 𝔰_* 0.049 / 0.058 decades away (round 24: 0.010 / 0.015),
     at round 24's optimum; log₁₀ S_F falls 14.466 → 14.272 and 13.377 → 13.317, log₁₀ S_M 14.671 → 14.385 and 13.640 →
     13.395, still the larger part, by 0.113 / 0.078 (0.205 / 0.262 in round 24), and the gain is the fall of the sum,
     0.248 / 0.170 (log₁₀ 14.882 → 14.634 and 13.829 → 13.659); with the old S_M at the new parameters the figure would
     be −20.480 / −19.455, so at these parameters Z1 accounts for 0.065 / 0.020 and the S_M levers for the rest
     (SCOPE-H's run of Z alone, re-optimised, gave +0.069 in seed 1 D_A, record). In D* 𝔰_* binds, the closing 0.119 /
     0.239 decades away; log₁₀ S_M falls 20.637 → 20.053 and 17.355 → 16.950 and S_F stays near 20.48–20.50 and
     17.34–17.36, so S_F is now the larger part by 0.444 / 0.389; the optimum moves (seed 1: the grid level x of 𝔵^z 0.6
     → 0.65, 𝔰₁ 1.71 × 10⁻⁴ → 1.74 × 10⁻⁴, 𝔰_♭ 3 × 10⁻⁴ → 10⁻³; seed 2: x 0.85 → 0.8, 𝔰₁ 5.21 × 10⁻⁵ → 4.92 × 10⁻⁵, 𝔰_♭
     3 × 10⁻⁴ → 10⁻⁴, the split 0.9 → 0.95), μ, the pair and θ being round 24's in all four cases. In seed 2 D* the old
     S_M gives the same figure at the new parameters, so its gain is Z1's alone, through 𝔰_*; in seed 1 D* the old S_M
     gives −27.158 there, so the levers allow the moved optimum (𝔰_♭ raised) and Z1 pays through 𝔰_*. C_P⁰ falls by
     0.349 / 0.381 / 0.377 / 0.579, in D* at the moved optimum (log₁₀ 13.357 → 13.008, 11.579 → 11.198, 20.446 → 20.069,
     17.087 → 16.508), and afterwards 𝔨_rec leads 𝔰_*'s supremum, by 0.062 / 0.167 over C_P⁰ in D_A and by 0.297 / 0.347
     over C₁ in D* (C_P⁰ 0.045 / 0.071 below C₁ there).
   - The free choice (SH_YCON = 0, the option on 𝔜 alone; thm:tl5-hfomega4 holds for it, without containment): −20.161 /
     −19.171 / −27.033 / −23.916, gains **+0.384 / +0.304 / +0.117 / +0.036** (+0.3837 / +0.3038 / +0.1166 / +0.0357).
     In D_A these are runs of my copy with SH_YCON off (records _ZSC): seed 1 is SCOPE-H's ZSC record to every one of
     its 4,958 common numeric leaves, the copy adding only the five of its new record; seed 2 is SCOPE-H's ZS figure
     −19.17136 up to 3 × 10⁻⁵, its run having been made before c_* = 3/8 was exact (the differing leaves carry c_* κ/2 =
     0.001875 against 0.001889). In D* the admissible runs already give SCOPE-H's ZS figures to every printed digit, f
     and ϱ alike, so the free choice was not run there. In D_A the free choice gains 0.136 / 0.134 more than the
     admissible one: its weights 𝔲 are 87–121 and 52–87, and its new part with ϱ of 𝔜₁ is up to 10^0.49 / 10^0.52 times
     the old one in the evaluator's form (10^0.19 / 10^0.21 in the text's form against the evaluator's old part), so
     this choice is not admissible and its 𝔯_M exceeds 𝔯_M^Π; the figure is still one of thm:tl5-hfomega4, which holds
     for every choice, and its hypotheses are met there, only not implied by those of thm:tl5-hfpi4. The closing binds,
     𝔰_* 0.015 / 0.027 decades away, with ϱ 0.373 / 0.033 above f, and the optimum moves (seed 1: θ 0.75 → 0.6875, x
     0.08 → 0.14, 𝔰₁ 5.86 × 10⁻⁵ → 7.50 × 10⁻⁵; seed 2: θ 0.6875 → 0.8125, x 0.12 → 0.06, 𝔰₁ 1.42 × 10⁻⁵ → 1.78 × 10⁻⁵,
     the split 0.999 → 0.99); log₁₀ S_M is 14.098 and 13.106, now below S_F (14.277 and 13.310), and with the old S_M at
     those parameters the figure would be −20.482 / −19.456.
   - The targets at level four (the evaluator's convention, one tenth is the figure minus 1), in the order (1, D_A), (2,
     D*), (1, D*), (2, D_A), at the optimum of each run:
     - admissible choice: f/10 −21.297 / −24.916 / −28.033 / −20.305, ϱ/10 −21.288 / −24.877 / −27.864 / −20.057; f is
       the stricter in all four (by 0.009 / 0.039 / 0.169 / 0.248), bound by the closing in D_A and by 𝔰_* in D*, ϱ by
       its entry ε in all four;
     - free choice: f/10 −21.161 / −24.916 / −28.033 / −20.171, ϱ/10 −20.788 / −24.877 / −27.864 / −20.138 (SCOPE-H's
       §2.4 targets with ZS, reproduced: in D_A by the runs above, in D* by the admissible runs); f is the stricter in
       all four;
     - round 24 (thm:tl5-hfpi4, records _w5s): f/10 −21.544 / −24.952 / −28.150 / −20.475, ϱ/10 −21.536 / −24.740 /
       −27.912 / −20.227.
   - The factors (computed, at x = 0.05 and the optimum μ, log₁₀ new/old over the faces, min / median / max): 𝔛₁ −0.296
     / −0.177 / −0.028, −0.268 / −0.175 / −0.018, −0.356 / −0.029 / −0.004, −0.345 / −0.020 / −0.004; 𝔜₁ (admissible)
     −0.462 / −0.343 / −0.187, −0.462 / −0.272 / −0.178, −0.497 / −0.326 / −0.182, −0.491 / −0.324 / −0.185 (free,
     SCOPE-H §1.2, record: medians −0.67 / −0.64 / −0.71 / −0.63); 𝔛₂ −0.293 / −0.178 / −0.035, −0.287 / −0.177 /
     −0.042, −0.355 / −0.038 / −0.004, −0.353 / −0.034 / −0.004; 𝔜₂ −0.575 / −0.429 / −0.402, −0.542 / −0.433 / −0.402,
     −1.246 / −0.563 / −0.413, −1.052 / −0.534 / −0.407. The new 𝔜₁ is taken on every face (share 1.0); the admissible
     weights 𝔲 are 768–1075, 464–649, 2488–5760 and 1503–3481, against 52–121 and 102–649 for the free choice (SCOPE-H
     §1.2). The largest ratio, over the faces, of the evaluator's new part with ϱ of 𝔜₁ to its old one is 10^(−0.005) /
     10^(−0.021) / 10^(−0.005) / 1 (at most 1 by the constraint, met with equality at a face in seed 2 D*); in the
     text's form c₁ (∂_γ^1)² of the new part the ratio is 10^(−0.31) / 10^(−0.32) / 10^(−0.31) / 10^(−0.30) of the
     evaluator's old part (a diagnostic only, the old part being in the evaluator's form). In D_A S_M is led by its
     first term, 𝔛₁𝔜₁ (log₁₀ 14.350 against 13.279 for 𝔛₂𝔜₂ in seed 1; 13.381 against 11.878 in seed 2).
   - What would pay next (deduced, upper figures at these parameters): at level six a lower C_P⁰ pays nothing now; the
     entry 𝔐^(2) leads by 0.140 / 0.247 / 0.307 / 0.358, the closing being 2–5 decades away, so the next lever is the
     entry, which is formed with 𝔨_dir (SCOPE-H §6 item 5). At level four in D_A the closing binds with 𝔰_* 0.049 /
     0.058 decades away, so a smaller S_F + S_M pays at most that much at these parameters before 𝔰_*, led by 𝔨_rec,
     binds; there S_M is the larger part, by 0.113 / 0.078, and its first term leads it. In D* 𝔰_* binds, led by 𝔨_rec.
     The recovery's constants (𝔨_rec and the entry, both formed with 𝔨_dir) are where the joint 𝔨_dir would act (item
     4).
4. Found on the way, not drafted (what would be needed).
   - The remainders of 𝔛₁. In the proof of lem:tl5-hfomega-mixed (a), the remainders R′_(J,B) of μ² X₁ are contracted
     with the Ψ_(σB) alone (their bound is ϖ₁^(1/2) 𝒥_g as in lem:tl5-hfu-mixed), so their part could carry 𝔨₀^j in
     place of 𝔨₂^j once that bound is split into values and first derivatives; rem:tl5-hfomega-what says so. Not priced.
   - A pointwise d_K². The text has d_K² = Σ_(a<b) |D̂K_ab|² at each point; the evaluator takes the global 6 max |D̂Z|²
     (DZ1). The z_θ terms then are domain constants; a pointwise d_K² would lower them further (SCOPE-H §4). Not priced.
   - Ways per class. The text chooses one way and one θ at a point for all the classes, as lem:tl5-hff-zero does. A
     choice per class would need the classes to be bounded apart and then joined, which the proof does not do; it can
     only lower the integrand, and is not priced.
   - The text's admissibility of 𝔜₁ is not certified by the runs (§3, the admissible choice): the evaluator's forms of
     the new and the old 𝔜₁ both bound the text's from above, so a face on which the evaluator keeps the new option may
     in the text have 𝔜_(o,t) > 𝔜^l_(1,t) [𝔨₂]_t^(1/2). The theorem and the figures are unaffected (every choice is
     allowed, and the evaluator's 𝔜 bounds the text's for the option it takes); only the containment statement for that
     particular choice is not shown. An evaluator that forms the text's two 𝔜₁ at each face would settle it.
   - The joint 𝔨_dir (SCOPE-H §6 recommendation 4) acts on the recovery's constants (𝔨_rec and the entry 𝔐^(2), both
     formed with 𝔨_dir) and on the column of 𝔜₁ through 𝔨_dir^(1/2). It needs the frame coefficients c^ab_j and the
     joint eigenvalue at each point of D̄; not measured, not drafted.
   - Between the two choices. In D_A the free choice gains 0.136 / 0.134 decade more than the admissible one (§3), at
     weights 𝔲 about an order below 𝔲_M; a choice admissible on most faces and free on a few, or a weight between, is
     allowed by the theorem and was not explored; not priced.
   - What binds after this section is in §3.

### Crosswalk rows

    sec:tl5-hfomega	paper/reader/proofs/P-GRD25.md@PENDING:1	P-GRD25, section	new; at the end of ch:ten-l5, after rem:tl5-hfpi-what (after sec:tl5-hfphi and sec:tl5-hfpi); the zeroth-order step of the families and of h with a third way (the rotation words through the leaf gradient and the largest eigenvalue of M, T through w+ and w-, a parameter theta at each point, the own part along dg and the received leaf part joined by the larger eigenvalue k_(g par)), chosen at each point beside the two old ways, at N = 4 and N >= 6; at N = 4 the four factors of the products with no factor at a point against the energy of the face (route B: k_2' for first derivatives, k_2^j for the rest; the column D^2 Psi_B(dg, .) in Y_1 with k_dir; Y_2 against k_0^j and k_gamma; a weight u per face; the coefficients of the transport under the integral), with a choice of options and containment for admissible choices
    lem:tl5-hfomega-rot	paper/reader/proofs/P-GRD25.md@PENDING:28	P-GRD25, Lemma	lambda_M = R^2 max(e^(-2(P+Q)), e^(2P), e^(2Q)) the largest eigenvalue of M; (a) sum |D_(K_ab) Psi|^2 <= lambda_M |nabla Psi|^2, sum |L_(K_ab) Psi|^2 <= theta^-1 lambda_M |nabla Psi|^2 + 4 (1 - theta)^-1 d_K^2 |Psi|^2; (b) sum over Gamma of |L_Z Psi|^2 <= theta^-1 max(lambda_M k_par, 1 + c/k') P_1 + 4 (1 - theta)^-1 (d_K^2 + |DT|^2) k_0^j P_0; (c) beta |D_dg Psi|^2 + lambda |nabla Psi|^2 <= k_(g par)(beta, lambda) P_1, between max(beta k_gamma, lambda k_par) and the sum, the max when b = 0
    eq:tl5-hfomega-kgp	paper/reader/proofs/P-GRD25.md@PENDING:34	P-GRD25, display	lambda_M, d_K^2 = sum |D K_ab|^2; k_(g par)(beta, lambda) = (beta k_gamma + lambda k_par + ((beta k_gamma - lambda k_par)^2 + 4 beta lambda (k_gamma - k~_gamma) k_par)^(1/2))/2
    lem:tl5-hfomega-zero	paper/reader/proofs/P-GRD25.md@PENDING:65	P-GRD25, Lemma	the zeroth-order steps with a third way: alpha = u_0^a + 4 l_gamma, beta = u_0^-1, theta in a finite set Theta_Omega; classes |J| = 2 (beta k_gamma), J'B with |J'| <= 1 (k_(1,theta)), B' (k_(f,theta)), h (k_(h,theta)); the way and theta chosen at each point; the conclusions of lem:tl5-hff-zero with C_S^(f,Omega), C_S^(h,Omega); C_S^(f,Omega) <= C_S^(f,j), C_S^(h,Omega) <= C_S^(h,j) (forms with k_gamma), equal for Theta_Omega empty
    eq:tl5-hfomega-cs	paper/reader/proofs/P-GRD25.md@PENDING:80	P-GRD25, display	k_(1,theta) = max(k_(g par)(beta, lambda_theta), z_theta), k_(f,theta) = mu alpha max(theta^-1 max(lambda_M k_par, 1 + c/k'), 4 (1 - theta)^-1 (d_K^2 + |DT|^2) k_0^j), k_(h,theta) = max(k_(g par)(y_0^h mu^2 beta, lambda_theta), y_0^h mu^2 alpha k_0^j + z_theta); C_S^(f,Omega)(p)^2, C_S^(h,Omega)(p)^2 = C_(E,0)^2 w_0^4 sup v_0^4 R^-3 min(first way, second way, min over theta of max(k_(1,theta), k_(f,theta) or k_(h,theta)))
    lem:tl5-hfomega-transport	paper/reader/proofs/P-GRD25.md@PENDING:122	P-GRD25, Lemma	in the setting of lem:tl5-hfu-face, rank r, a weight u: N_(inf,2)(A)^2 <= [v_0^(2r)]_t int_(S_t) |A|^2 + ||(v_0^(2r) R^-3 (c_0 |A|^2 + c_1 |D_dg A|^2))^(1/2)||^2 with (c_0, c_1) = (u + 2r^2 u^-1 |D dg|^2, 2u^-1) or (u + 2r |D dg|, u^-1); the first pair at most lem:tl5-hfe-face (c)
    eq:tl5-hfomega-transport	paper/reader/proofs/P-GRD25.md@PENDING:128	P-GRD25, display	the transport with the coefficients under the integral
    lem:tl5-hfomega-fam	paper/reader/proofs/P-GRD25.md@PENDING:145	P-GRD25, Lemma	in the setting of lem:tl5-hfu-fam with s <= s_1: (a) (sum o_C^2 |D^2 Psi_C|^2)^(1/2) <= l_D^Omega D_g + l_J^Omega J_g + P_V, at most eq:tl5-hfu-fam (index Theta); (b) the column (sum o_C^2 |D^2 Psi_C(dg, .)|^2)^(1/2) <= D_gamma(V) + l_D^(Omega,d) D_g + l_J^(Omega,d) J_g + dg^1 P_V; (c) D_g^2 <= k_2' (1 - k k') eps_g, J_g^2 <= k_2^j (1 - k k') eps_g, D_gamma(V)^2 <= k_dir (1 - k k') eps_g
    eq:tl5-hfomega-fam	paper/reader/proofs/P-GRD25.md@PENDING:158	P-GRD25, display	l_D^Omega = k_1^D (1 + n^(1/2) x^psi/(1 - x^psi)); l_J^Omega = mu^(1/2)(k_1^D z' + (1 - s_1)^-1 r_sharp) + (1 - s_1)^-1 a_A(V) + n^(1/2) x^psi (k_1^(j,mu,p) - k_1^D + 2)/(1 - x^psi); l_D^(Omega,d) = dg^1 n^(1/2) x^Pi k_1^D/(1 - x^psi); l_J^(Omega,d) = mu^(1/2)(k_X z' + |dg| r_sharp) + dg^1 a_A(V) + dg^1 n^(1/2)(x^Pi (k_1^(j,mu,p) - k_1^D) + 2 x^psi)/(1 - x^psi); D_gamma(V); P_V = (sum o_C^2 w_C^2)^(1/2) k_2^z rho(p)/(1 - x^z)
    lem:tl5-hfomega-mixed	paper/reader/proofs/P-GRD25.md@PENDING:200	P-GRD25, Lemma	N = 4: options o = (u, (c_0, c_1)) with u in U_Omega, r = 3, and the option o-circle (the old Y^l_1); a Borel choice of options in t, admissible if Y_(o,t) <= Y_(circ,t) and Y'_(o,t) <= Y'_(circ,t); (a) mu^2 X_1 <= X^Omega_1 Y, mu^2 X_2 <= X^Omega_2 Y + X'^u_2 rho, mu^(3/2) Y_2 <= Y^Omega_2 Y + Y''^u_2 eta_0, mu^(3/2) Y_1 <= Y_(o,t) Y + Y'_(o,t) rho + Y''^u_1 eta_0 for every option; (b) X^Omega_i <= X^u_i [k_2]^(1/2), Y^Omega_2 <= Y_2 [k_2]^(1/2); S_M^Omega <= S_M^Pi, r_M^Omega <= r_M^Pi for an admissible choice
    eq:tl5-hfomega-factors	paper/reader/proofs/P-GRD25.md@PENDING:212	P-GRD25, display	X^Omega_1 = C_(E,3) x_3^(1/2) [k_2'^(1/2) + w_1^(1/2) (k_2^j)^(1/2)]_t; X^Omega_2 = C_(E,4) x_4^(1/2) [l_D^Omega(V_Gamma) k_2'^(1/2) + (l_J^Omega(V_Gamma) + mu^(1/2) w_2^(1/2)) (k_2^j)^(1/2)]_t; Y_(o,t) = [v_0^6 R^-3 (mu c_0 k_2' + c_1 (k_dir^(1/2) + l_D^(Omega,d)(V_2) k_2'^(1/2) + l_J^(Omega,d)(V_2) (k_2^j)^(1/2))^2)]_t^(1/2); Y'_(o,t) = 7 (mu/nu)^(3/2) [v_0^6 R^-3 c_1 (dg^1)^2]_t^(1/2) sigma_t; Y^Omega_2 = min(Y_2 [k_2]^(1/2), min [v_0^4 R^-3 max(c_0 k_0^j, c_1 k_gamma)]_t^(1/2)) over U_Omega and both pairs with r = 2
    def:tl5-hfomega-constants	paper/reader/proofs/P-GRD25.md@PENDING:276	P-GRD25, Definition	constants with index Omega: those with index Pi formed with C_S^(f,Omega), C_S^(h,Omega) in place of C_S^(f,j), C_S^(h,j) (C_P^0, k_rec^p, M_p^(m) and every constant formed from them) and, for N = 4, r_M^Omega in place of r_M^Pi; S_M^Omega of lem:tl5-hfomega-mixed, eps_M^Omega = eps_M^Pi; S_M^Omega = eps_M^Omega = 0 for N >= 6; eta_Omega, A_Omega, B_Omega, Y_Omega, s_*^Omega
    eq:tl5-hfomega-constants	paper/reader/proofs/P-GRD25.md@PENDING:291	P-GRD25, display	new
    thm:tl5-hfomega4	paper/reader/proofs/P-GRD25.md@PENDING:293	P-GRD25, Theorem	N = 4: thm:tl5-hfpi4 (route s) with Theta_Omega, U_Omega, a choice of options and the constants with index Omega; Y_sigma <= Y_Omega; for an admissible choice each constant at most its index-Pi counterpart, equal for Theta_Omega, U_Omega empty, the option o-circle at every t and the old X; the hypotheses of thm:tl5-hfpi4 imply these for such a choice
    eq:tl5-hfomega-closing4	paper/reader/proofs/P-GRD25.md@PENDING:300	P-GRD25, display	closing condition at N = 4: 4 eta_Omega^(-3/2)(delta_w + eta_Omega^(-1/2)(eps^Omega + eps_M^Omega))(S_F^Omega + S_M^Omega) < 1
    thm:tl5-hfomega	paper/reader/proofs/P-GRD25.md@PENDING:334	P-GRD25, Theorem	N >= 6: thm:tl5-hfpi (either route, either option) with Theta_Omega and the constants with index Omega; Y_sigma <= Y_Omega; each constant at most its index-Pi counterpart, equal for Theta_Omega empty; the hypotheses of thm:tl5-hfpi imply these
    eq:tl5-hfomega-closing	paper/reader/proofs/P-GRD25.md@PENDING:340	P-GRD25, display	closing condition at N >= 6: 4 eta_Omega^(-3/2)(delta_w + eta_Omega^(-1/2) eps^Omega) S_F^Omega < 1
    rem:tl5-hfomega-what	paper/reader/proofs/P-GRD25.md@PENDING:352	P-GRD25, Remark	what changes; the theorem holds for every choice of options, containment needs both parts of an option at most those of o-circle; lem:tl5-hfxi-theta holds for thm:tl5-hfomega4 and thm:tl5-hfomega with index Omega, Theta_Omega, U_Omega and the choice fixed, x^Pi formed with x^(psi,Xi), and in its (c) s_Pi replaced as in rem:tl5-hfpi-what; at N = 4 its (d) for a choice admissible with the constants of its (a)
