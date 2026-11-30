### The forms of the leaves along the curves, and the parts with |Ψ|² of both densities {#sec:tl5-hfj}

This section makes three changes, each at level four and at the levels N ≥ 6. First, in the Sobolev inequalities of the
faces through which the steps of zeroth and first order bound Ψ_B(p) and D̂Ψ_B(p), the form h₀ of [[lem:tl5-hft-face]]
has numbers α, β, ρ fixed for each face, and the factor 𝔴₀(p)^(2r) sup 𝔳₀^(2r) compares the metric at p with that at
every point of the face through one form. We let the numbers depend on v along the curves γ_ω, each leaf keeping a form
of [[lem:tl5-hft-leaf]]. The inequality on the leaf of p is that lemma with the form of that leaf, and along the curves
the derivative of |B|₀² gains the term of the derivative of the form, which is at most 2r ℓ_γ |B|₀², ℓ_γ := max(0,
−α′/α, −β′/β, −ρ′/ρ) being the rate at which the form decreases towards p; so 𝔴₀(p) is formed with the form of the leaf
of p, 𝔳₀ at each point of the face with the form of its own leaf, and the cost is 2r ℓ_γ in the coefficient of |B|²
([[lem:tl5-hfj-forms]]). In particular a fixed form times λ(v)², λ ≥ 1 decreasing to 1 at p, divides 𝔳₀^(2r) by λ^(2r),
a weight along the curves, at the cost −2r λ′/λ. Second, the density e_o + κ′ e_i of the faces Σ₁ holds the part 2Ω̂²
(z̲ + κ′ z) |Ψ|², and [[lem:tl5-hfa-face]] (c) bounds |Ψ|² through its part 2Ω̂² z̲ |Ψ|² alone; through the whole part,
𝔨₀ = 1/(2Ω̂² z̲) becomes 𝔨₀^j := 1/(2Ω̂² (z̲ + κ′ z)) and 𝔨₂^a becomes 𝔨₂^j := max(𝔨₀^j, 𝔨₂′), in the first-order
constants C₁^a[𝔩_D, 𝔩_J] and in both ways of the zeroth-order steps ([[lem:tl5-hfj-face]]). Third, in the bulk the terms
with 𝒥_g of the products are converted into the densities through 2Ω̂² 𝒥_g² ≤ (1/z̲ + 1/c) e_o + e_i
([[lem:tl5-hfv-conv]]), which bounds |Ψ|² through the part of e_o alone and adds its constant 1/z̲ to the constant 1/c
of the derivatives. The part 2Ω̂² z |Ψ|² of e_i bounds |Ψ|² as well, and the derivatives and |Ψ|² are bounded through
different parts of the densities; so for every continuous function 𝔫 with values in [0, 1], 2Ω̂² 𝒥_g² ≤ max(1/c, 𝔫/z̲)
e_o + max(1, (1 − 𝔫)/z) e_i, and the Cauchy–Schwarz inequality gives factors 𝔣₂^(o,j) of e_o and 𝔣₂^(i,j) of e_i, taken
at the points where both are at most those of [[lem:tl5-hfv-conv]] ([[lem:tl5-hfj-conv]]). They replace 𝔣₂^o and 𝔣₂^i in
the products of S_F and in their parts with ϱ and η₀ in 𝔯. The first two changes enter the first-order constants, among
them C₁^(υ,a)(ΓB) and the constant of one word, the parts with ϱ and η₀ of the steps and the zeroth-order constants, so
𝔨_rec^a at level four, 𝔐_a^(m) at the levels N ≥ 6 and C_P⁰ at both, and through them both 𝔰_* and the closing
condition; the third enters S_F and 𝔯, so the closing condition ([[def:tl5-hfj-constants]], [[thm:tl5-hfj4]],
[[thm:tl5-hfj]]). The closing conditions are [[eq:tl5-hfj-closing4]] and [[eq:tl5-hfj-closing]]; with the forms constant
along the curves and the weights of [[sec:tl5-hfa]] every new constant is at most the one it replaces, for every 𝔫, and
the earlier closing conditions remain valid. The notation is that of [[sec:tl5-hfa]].

**Lemma {#lem:tl5-hfj-forms}** (The transport along the curves with the forms of the leaves.) Let 𝔲, p, a, b, S_a, the
curves γ_ω, ∂_γ, the weights 𝔶 and C_(E,0)(𝔶) be as in [[lem:tl5-hfe-face]], let v_p be the value of v at p, and let α,
β and ρ be positive C¹ functions on [1/2, v_p]. At each point of Σ₁(a, b), with v its value of v, let h₀ := α(v)² du² +
β(v)² dv² + ρ(v)² γ₀, a form of [[lem:tl5-hft-leaf]] on each leaf, let |·|₀, 𝔳₀ and 𝔴₀ be the norm and the numbers of
[[lem:tl5-hft-face]] formed with it there, and put ℓ_γ := max(0, −α′/α, −β′/β, −ρ′/ρ), a continuous function of v.

(a) For every tensor field A of rank r on Q(a, b) of the regularity of [[lem:tl5-hf-sobolev]], [[eq:tl5-hfe-face]] holds
with these 𝔳₀ and 𝔴₀, 𝔴₀(p) and 𝔳₀ on S_a being those of the forms of the leaf of p and of S_a, and with (𝔲 +
2r |D̂∂_γ| + 2r ℓ_γ) |ℒ^J A|² + 𝔲⁻¹ |∂_γ|² |D̂ℒ^J A|² in place of (𝔲 + 2r² 𝔲⁻¹ |D̂∂_γ|²) |ℒ^J A|² + 2𝔲⁻¹ |∂_γ|² |D̂ℒ^J
A|².

(b) For every symmetric 2-tensor field A as in [[lem:tl5-hf-sobolev]], [[eq:tl5-hfa-face]] holds with these 𝔳₀ and 𝔴₀,
taken as in (a), and with 𝔲 + 4|D̂∂_γ| + 4ℓ_γ in place of 𝔲 + 4|D̂∂_γ|.

If α, β and ρ are constant, ℓ_γ = 0 and (a) and (b) are (a) and (b) of [[lem:tl5-hfa-face]].

*Proof.* (a) Let B := ℒ^J A and g_J(v) := ∫_(S³) |B|₀²(γ_ω(v)) dω, the norm at γ_ω(v) being that of the form of its
leaf. On the leaf of p the form has the numbers α(v_p), β(v_p) and ρ(v_p), so [[eq:tl5-hfd-leaf]] holds there with the
weights 𝔶_(|J|), and with |A| ≤ 𝔴₀^r |A|₀ at p ([[lem:tl5-hft-face]]) it gives |A(p)|² ≤ 𝔴₀(p)^(2r) C_(E,0)(𝔶)²
Σ_(|J|≤2) 𝔶_(|J|) g_J(v_p), as in the proof of [[lem:tl5-hfe-face]] (a). Let X₁, X₂, X₃ be a γ₀-orthonormal frame of S³,
which is parallelizable, taken as fields on the product that have no components along ∂_u and ∂_v and do not depend on
(u, v), and put V := (∂_u, ∂_v, X₁, X₂, X₃) and ξ := (α, β, ρ, ρ, ρ). Then the fields e_k := V_k/ξ_k are orthonormal for
h₀, and [∂_γ, V_k] = 0, as ∂_γ = ∂_v − κ′ ∂_u has constant coefficients. So along γ_ω the function B(V_(k₁), …, V_(k_r))
has the derivative (ℒ_(∂_γ)B)(V_(k₁), …, V_(k_r)), and as ∂_γ v = 1, with the sums over the multi-indices k = (k₁, …,
k_r) and the derivatives ξ′ in v,

    |B|₀² = Σ_k Π_(i=1)^r ξ_(k_i)⁻² B(V_(k₁), …, V_(k_r))²,
    (d/dv) |B|₀² = 2⟨B, ℒ_(∂_γ)B⟩₀ − 2 Σ_k (Σ_(i=1)^r ξ′_(k_i)/ξ_(k_i)) B(e_(k₁), …, e_(k_r))².

As −ξ′_k/ξ_k ≤ ℓ_γ for every k, the last term is at most 2r ℓ_γ |B|₀², and 2r ℓ_γ |B|₀² ≤ 2r ℓ_γ 𝔳₀^(2r) |B|², 𝔳₀ being
that of the point. The first term is at most 𝔳₀^(2r) ((𝔲 + 2r |D̂∂_γ|) |B|² + 𝔲⁻¹ |∂_γ|² |D̂B|²), as in the proof of
[[lem:tl5-hfa-face]] (a). The function g_J is C¹ on [1/2, v_p], B and α, β, ρ being C¹, with g_J′(v) = ∫_(S³)
(d/dv) |B|₀² dω. Integrating from 1/2 to v_p, with dω dv = R⁻³ dμ dτ₂/(1 − κκ′) on the face, and using g_J(1/2) ≤
sup_(S_a) 𝔳₀^(2r) ∫_(S_a) |ℒ^J A|² dω, with the form of S_a, and adding over J with the weights gives (a). (b) As in (a)
with r = 2, and with |ℒ_(∂_γ)B| ≤ |D̂_(∂_γ)B| + 2|D̂∂_γ| |B| in place of the bound through |D̂B|, as in the proof of
[[lem:tl5-hfa-face]] (b). If α, β and ρ are constant, ξ′ = 0 and ℓ_γ = 0, and the proofs are those of
[[lem:tl5-hfa-face]] (a) and (b). ∎

**Lemma {#lem:tl5-hfj-face}** (The steps with the forms along the curves and the whole part with |Ψ|² of the face
density.) Let 𝔨₀^j := 1/(2Ω̂² (z̲ + κ′ z)) and 𝔨₂^j := max(𝔨₀^j, 𝔨₂′), with 𝔨₂′ as in [[def:tl5-hfp-constants]] and 𝔨₁
as in [[lem:tl5-hf-sobolev]].

(a) For every C¹ symmetric 2-tensor field Ψ and all numbers α, β, β′ ≥ 0, at every point,

    α |Ψ|² + β |D̂Ψ|² + β′ |D̂_(∂_γ)Ψ|² ≤ max(α 𝔨₀^j, β 𝔨₂′ + β′ 𝔨₁) (e_o[Ψ] + κ′ e_i[Ψ]);

in particular |Ψ|² + |D̂Ψ|² ≤ 𝔨₂^j (e_o[Ψ] + κ′ e_i[Ψ]), and 𝔨₀^j ≤ 𝔨₀ and 𝔨₂′ ≤ 𝔨₂^j ≤ 𝔨₂^a, with 𝔨₀ and 𝔨₂^a as in
[[lem:tl5-hfa-face]] (c).

(b) In the settings of [[lem:tl5-hfa-c1]] and [[lem:tl5-hfa-zero]], let two families of forms as in
[[lem:tl5-hfj-forms]] be given for each face Σ₁(a, b), one for the steps of first order and one for those of zeroth
order, and let 𝔳₀, 𝔴₀ and ℓ_γ be formed with each. Let C₁^j[𝔩_D, 𝔩_J] and C_(1,ϱ)^j be C₁^a[𝔩_D, 𝔩_J] and C_(1,ϱ)^a of
[[eq:tl5-hfa-c1]] formed with the 𝔳₀ and 𝔴₀ of the first family, with 𝔲₁^a + 6ℓ_γ in place of 𝔲₁^a and with 𝔨₂^j in
place of 𝔨₂^a, and let C_S^j, C_S^(f,j) and C_S^(h,j) be C_S^a, C_S^(f,a) and C_S^(h,a) of [[eq:tl5-hfa-cs]] formed with
the 𝔳₀ and 𝔴₀ of the second family, with 𝔲₀^a + 4ℓ_γ in place of 𝔲₀^a and with 𝔨₀^j and 𝔨₂^j in place of 𝔨₀ and 𝔨₂^a.
Let C₁^j(𝔚), C₁^j, C₁^(Γ,j), C₁^(υ,j)(ΓB) and C₁^(υ,j) be formed from C₁^j[·] as C₁^a(𝔚), C₁^a, C₁^(Γ,a), C₁^(υ,a)(ΓB)
and C₁^(υ,a) are formed from C₁^a[·] in [[lem:tl5-hfa-c1]], and let V and S of [[lem:tl5-hfa-c1]] (a) and the parts with
η₀ of the steps, C_(0,0)^h among them, be formed as there with the 𝔳₀ and 𝔴₀ of the family of the step, on the face, on
S_a and at p. Then (a) and (b) of [[lem:tl5-hfa-c1]] and the conclusions of [[lem:tl5-hfa-zero]] hold with these
constants in place of those with index a. If the forms of both families are constant along the curves and the constants
with index a are formed with the same forms and the same weights 𝔲₀ and 𝔲₁, then C_(1,ϱ)^j = C_(1,ϱ)^a, the parts with
η₀ are those of [[lem:tl5-hfa-c1]] and [[lem:tl5-hfa-zero]], and each other constant of (b) is at most the one with
index a it replaces.

*Proof.* (a) In the proof of [[lem:tl5-hfa-face]] (c), P₀ = 2Ω̂² (z̲ + κ′ z) |Ψ|², so |Ψ|² = 𝔨₀^j P₀; with this in place
of |Ψ|² ≤ 𝔨₀ P₀ the rest of that proof holds as written, the left side being at most (β 𝔨₂′ + β′ 𝔨₁) P₁ + α 𝔨₀^j P₀, and
α = β = 1, β′ = 0 give the bound with 𝔨₂^j. As z > 0 and κ′ > 0, 𝔨₀^j ≤ 𝔨₀, so 𝔨₂^j ≤ 𝔨₂^a.

(b) The proof of [[lem:tl5-hfa-c1]] (a) applies [[lem:tl5-hfa-face]] (a) with r = 3 and 𝔲 = 𝔲₁ to each field. Apply
[[lem:tl5-hfj-forms]] (a) with the first family in its place: then f := 𝔳₀⁶ R⁻³ (𝔲₁^a + 6ℓ_γ) and W := 𝔳₀⁶ R⁻³
𝔲₁⁻¹ |∂_γ|², with the 𝔳₀ of the family, are nonnegative continuous functions on the face, which is all that proof uses
of them, and V and S are formed with the 𝔳₀ of the family on the face and on S_a; with (a) in place of
[[lem:tl5-hfa-face]] (c), which that proof uses only through the bounds of 𝒟_g² and 𝒥_g² by (1 − κκ′) 𝔨₂′ ε_g and (1 −
κκ′) 𝔨₂^a ε_g, the rest of it holds as written, with 𝔨₂^j, and gives (a) of [[lem:tl5-hfa-c1]] with C₁^j[𝔩_D, 𝔩_J] and
with the 𝔴₀(p) of the family. The proof of [[lem:tl5-hfa-c1]] (b) uses only (a) of that lemma and the bounds of V and S,
which give C_(1,ϱ)^j and the parts with η₀ formed with the family; so (b) holds with the constants with index j. The
proof of [[lem:tl5-hfa-zero]] applies [[eq:tl5-hfa-face]] with 𝔲 = 𝔲₀ to each Ψ_B; with [[lem:tl5-hfj-forms]] (b) and
the second family in its place its face term carries 𝔲₀^a + 4ℓ_γ in place of 𝔲₀^a and the 𝔳₀ of the family, and its
terms on S_a the 𝔳₀ of S_a; with (a) in place of [[lem:tl5-hfa-face]] (c), and the inequality 6𝔨₀^j ≤ 7𝔨₂^j in place of
6𝔨₀ ≤ 7𝔨₂^a, the rest of it holds as written, with 𝔨₀^j and 𝔨₂^j, which gives its conclusions with C_S^j, C_S^(f,j) and
C_S^(h,j). If the forms are constant along the curves, ℓ_γ = 0 and 𝔳₀ and 𝔴₀ are those of [[lem:tl5-hfa-face]], so
C_(1,ϱ)^j = C_(1,ϱ)^a, the parts with η₀ are unchanged, and the functions under the suprema of the other constants
differ from those of [[eq:tl5-hfa-c1]] and [[eq:tl5-hfa-cs]] only by 𝔨₀^j and 𝔨₂^j in place of 𝔨₀ and 𝔨₂^a, in which
they are nondecreasing, their coefficients being nonnegative; so each is at most its counterpart with index a for the
same weights and the same 𝔩_D, 𝔩_J, and C₁^(υ,j)(ΓB) = K_♯^υ(p) C₁^j[𝔩̃_D, 𝔩̃_J] and the largest of the C₁^j({B}) are at
most C₁^(υ,a)(ΓB) and C₁^a. ∎

**Lemma {#lem:tl5-hfj-conv}** (The conversion into the densities through their parts.) Let 𝔫 be a continuous function on
D̄ with values in [0, 1], put 𝔨_o := max(1/c, 𝔫/z̲) and 𝔨_i := max(1, (1 − 𝔫)/z), and

    𝔣^o := √2 Ω̂ 𝔨_o (1/𝔨_o + c/𝔨_i)^(1/2),      𝔣^i := √2 Ω̂ 𝔨_i (1/𝔨_o + c/𝔨_i)^(1/2).

At the points where 𝔣^o ≤ 𝔣₂^o and 𝔣^i ≤ 𝔣₂^i, with 𝔣₂^o and 𝔣₂^i as in [[lem:tl5-hfv-conv]], put 𝔣₂^(o,j) := 𝔣^o and
𝔣₂^(i,j) := 𝔣^i, and at the other points 𝔣₂^(o,j) := 𝔣₂^o and 𝔣₂^(i,j) := 𝔣₂^i. Then 𝔣₂^(o,j) ≤ 𝔣₂^o and 𝔣₂^(i,j) ≤ 𝔣₂^i
everywhere, and for every family of fields as in [[prop:tl5-hf-linear-n]], with 𝒥_g and the weighted sums e_o, e_i of
it,

    2Ω̂² 𝒥_g² ≤ 𝔨_o e_o + 𝔨_i e_i,      2Ω̂² 𝒥_g (√e_o + √c √e_i) ≤ 𝔣₂^(o,j) e_o + 𝔣₂^(i,j) e_i.      {#eq:tl5-hfj-conv}

*Proof.* For one field Ψ put P_o := c Ω̂² (|w₊|² + |∇̸Ψ|²) and P_i := Ω̂² (|w₋|² + |∇̸Ψ|²), with w_± and ∇̸Ψ as in
[[def:tl5-hf-current]]. By [[lem:tl5-hf-densities]], e_o[Ψ] = P_o + 2Ω̂² z̲ |Ψ|² and e_i[Ψ] = P_i + 2Ω̂² z |Ψ|², and by
[[eq:tl5-hf-coercive]], 2Ω̂² |D̂Ψ|² = Ω̂² (|w₊|² + |w₋|²) + 2Ω̂² |∇̸Ψ|² = P_o/c + P_i. Writing 2Ω̂² |Ψ|² = (𝔫/z̲) 2Ω̂²
z̲ |Ψ|² + ((1 − 𝔫)/z) 2Ω̂² z |Ψ|²,

    2Ω̂² (|Ψ|² + |D̂Ψ|²) = (1/c) P_o + (𝔫/z̲) 2Ω̂² z̲ |Ψ|² + P_i + ((1 − 𝔫)/z) 2Ω̂² z |Ψ|² ≤ 𝔨_o e_o[Ψ] + 𝔨_i e_i[Ψ],

each of the four terms being nonnegative and their coefficients at most 𝔨_o, 𝔨_o, 𝔨_i and 𝔨_i. Multiplying by the
weights μ^|C| and adding over the family gives the first inequality of [[eq:tl5-hfj-conv]]. By the Cauchy–Schwarz
inequality, √e_o + √c √e_i = 𝔨_o^(−1/2) (𝔨_o e_o)^(1/2) + (c/𝔨_i)^(1/2) (𝔨_i e_i)^(1/2) ≤ (1/𝔨_o + c/𝔨_i)^(1/2) (𝔨_o
e_o + 𝔨_i e_i)^(1/2), and 2Ω̂² 𝒥_g ≤ √2 Ω̂ (𝔨_o e_o + 𝔨_i e_i)^(1/2) by the first inequality; so 2Ω̂² 𝒥_g (√e_o + √c
√e_i) ≤ √2 Ω̂ (1/𝔨_o + c/𝔨_i)^(1/2) (𝔨_o e_o + 𝔨_i e_i) = 𝔣^o e_o + 𝔣^i e_i. This is the second inequality at the points
where 𝔣₂^(o,j) = 𝔣^o and 𝔣₂^(i,j) = 𝔣^i; at the other points it is that of [[lem:tl5-hfv-conv]]. The comparison holds by
the definition. ∎

**Definition {#def:tl5-hfj-constants}** (The constants with index j.) Let N = 4 or N ≥ 6, let υ, 𝔲₀, 𝔲₁, the setting and
the constants with index a be as in [[def:tl5-hfa-constants]], let two families of forms along the curves be given for
each face, as in [[lem:tl5-hfj-face]] (b), and let 𝔫 be a continuous function on D̄ with values in [0, 1]. The constants
with index j are the constants with index a formed with C₁^j(𝔚), C₁^j, C₁^(Γ,j), C_(1,ϱ)^j, C₁^(υ,j)(ΓB), C₁^(υ,j),
C_S^j, C_S^(f,j) and C_S^(h,j) of [[lem:tl5-hfj-face]] in place of C₁^a(𝔚), C₁^a, C₁^(Γ,a), C_(1,ϱ)^a, C₁^(υ,a)(ΓB),
C₁^(υ,a), C_S^a, C_S^(f,a) and C_S^(h,a), with the parts with η₀ of the steps formed with the families of forms, with
𝔣₂^(o,j) and 𝔣₂^(i,j) of [[lem:tl5-hfj-conv]] in place of 𝔣₂^o in 𝔞_(o,s) and 𝔟_(o,s) and of 𝔣₂^i in 𝔞_(i,s) and
𝔟_(i,s), in their forms with index a, wherever these enter, and in every constant formed from these: for N = 4 among
them 𝔨_rec^a, 𝔨_rec^(ϱ,a), 𝔨_rec^(0,r), C_P^(0,a), C_P^v, C_(P,ϱ)^v, 𝔎, 𝔎^D, S_F, 𝔯 and 𝔰_*, and for N ≥ 6 the
𝔨_rec^a(B) and 𝔐_a^(m) with their 𝔐_p^(m), C_P^(0,a), C_(∞,μ)^(m), C_P^♮, 𝔎, 𝔎^D, S_F, 𝔯 and 𝔰_*. Let 𝔨_rec^j,
𝔨_rec^(ϱ,j), 𝔨_rec^(0,j), 𝔨_rec^j(B), 𝔐_j^(m) and C_P^(0,j) = max(𝔤₁ C_S^(h,j), C_S^(f,j)) be 𝔨_rec^a, 𝔨_rec^(ϱ,a),
𝔨_rec^(0,r), 𝔨_rec^a(B), 𝔐_a^(m) and C_P^(0,a) so formed, let S_F^j, S_M^j, ε_M^j and 𝔯^j be S_F^a, S_M^a, ε_M^a and 𝔯^a
formed with them, let ε^j be ε^a so formed, and put

    η_j := 1 − max(ϑ₁, ϑ₂) − 𝔯^j,      A_j := η_j^(−1/2) δ_w + η_j⁻¹ (ε^j + ε_M^j),      B_j := η_j⁻¹ (S_F^j + S_M^j).

For a number 𝔜 ≥ 0 let 𝔰_*^j[𝔜] be 𝔰_*^a[𝔜] formed with the constants with index j, and, when 4A_j B_j < 1, put

    Y_j := 2A_j/(1 + (1 − 4A_j B_j)^(1/2)),      𝔰_*^j := 𝔰_*^j[Y_j].                            {#eq:tl5-hfj-constants}

**Theorem {#thm:tl5-hfj4}** (Level four, with the forms along the curves and the parts with |Ψ|² of both densities.) Let
N = 4. In the setting of [[thm:tl5-hfa4]], with route (𝔰), a continuous function υ > 0 on D̄, positive continuous
functions 𝔲₀ and 𝔲₁ on D̄, two families of forms along the curves for each face, a continuous function 𝔫 on D̄ with
values in [0, 1] and the constants with index j of [[def:tl5-hfj-constants]], suppose: (a) η₀ < 𝔰₁^v; (b) the rates (1 −
ϑ₁) a_o, (1 − ϑ₂) a_i are admissible for (𝔅_N, E_o^N, E_i^N); (c) η_j > 0, the closing condition

    4 A_j B_j = 4 η_j^(−3/2) (δ_w + η_j^(−1/2) (ε^j + ε_M^j)) (S_F^j + S_M^j) < 1,                {#eq:tl5-hfj-closing4}

and 𝔰_*^j < 𝔰₁^v. Then there is a solution g of the reduced problem on D^κ with Y_σ(g) ≤ Y_j for every σ ∈ [1/2, v*],
and the other conclusions of [[thm:tl5-hf4]] hold with 𝔰_*^j in place of 𝔰_*. If the forms of both families are constant
along the curves and the constants with index a are formed with them and with the same υ, 𝔲₀ and 𝔲₁, each constant with
index j is at most the one with index a it replaces, ε^j = ε^a, η_j ≥ η_a, A_j ≤ A_a, B_j ≤ B_a, Y_j ≤ Y_a and 𝔰_*^j ≤
𝔰_*^a; so the hypotheses of [[thm:tl5-hfa4]] imply these, for every 𝔫.

*Proof.* The proof of [[thm:tl5-hfa4]] applies with the constants with index j, ε^j, 𝔯^j, η_j, A_j, B_j, Y_j, 𝔰_*^j[𝔜]
and [[eq:tl5-hfj-closing4]] in place of those with index a, with two changes.

*The steps of zeroth and first order.* By [[lem:tl5-hfj-face]] (b) these steps give their bounds of Ψ_B(p), of h(p), of
D̂Ψ_B(p) and of the families with C_S^j, C_S^(f,j), C_S^(h,j), C₁^j, C₁^j(𝔚) and C_(1,ϱ)^j in place of C_S^a, C_S^(f,a),
C_S^(h,a), C₁^a, C₁^a(𝔚) and C_(1,ϱ)^a, with their parts with η₀ formed with the families of forms, and
[[eq:tl5-hfr-fam]] holds with C₁^(υ,j)(ΓB) and C_(1,ϱ)^j. The bounds at a point and on the faces that are formed from
these steps, the bound of 𝔰_P at a point among them, are formed in the same way for all values of their constants, as in
the proof of [[thm:tl5-hfa4]]; so they hold with the constants with index j, and 𝔰_P is bounded with 𝔨_rec^j,
𝔨_rec^(ϱ,j) and 𝔨_rec^(0,j).

*The conversion in the bulk.* In Step 2 of the proof of [[thm:tl5-hfv]], which the proofs of the later theorems apply,
the terms with 𝒥_g are converted into the densities by [[lem:tl5-hfv-conv]]. Use [[lem:tl5-hfj-conv]] in its place: then
𝔣₂^(o,j) multiplies the densities e_o and 𝔣₂^(i,j) the densities e_i, pointwise, in place of 𝔣₂^o and 𝔣₂^i. The products
in S_F and their parts with ϱ and η₀ in 𝔯 are formed from this bound in the same way for every pair of nonnegative
functions that satisfies the second inequality of [[eq:tl5-hfj-conv]], the factors of e_o entering 𝔞_(o,s) and 𝔟_(o,s)
and those of e_i entering 𝔞_(i,s) and 𝔟_(i,s); so Step 3 and the rest of the proof hold with S_F^j and 𝔯^j.

For the last claim let the forms be constant along the curves. By [[lem:tl5-hfj-face]] (b) and [[lem:tl5-hfj-conv]] each
replaced number is then at most the one it replaces, C_(1,ϱ)^j = C_(1,ϱ)^a and the parts with η₀ are unchanged. Every
constant with index a is nondecreasing in these numbers, through maxima, sums, products, integrals and suprema with
nonnegative coefficients; so each constant with index j is at most the one it replaces, and ε^j = ε^a, the only replaced
numbers in ε^a being parts with η₀, which are unchanged. Then η_j ≥ η_a, A_j ≤ A_a and B_j ≤ B_a; Y = 2A/(1 + (1 −
4AB)^(1/2)) is nondecreasing in A and in B, so Y_j ≤ Y_a; and 𝔰_*^j = 𝔰_*^j[Y_j] ≤ 𝔰_*^j[Y_a] ≤ 𝔰_*^a[Y_a] = 𝔰_*^a, as
𝔰_*^a[𝔜] is nondecreasing in 𝔜 and in the constants. ∎

**Theorem {#thm:tl5-hfj}** (The levels N ≥ 6, with the forms along the curves and the parts with |Ψ|² of both
densities.) Let N ≥ 6. In the setting of [[thm:tl5-hfa]], with either route of [[eq:tl5-hff-routes]], a continuous
function υ on D̄ with values in [1/7, 7], positive continuous functions 𝔲₀ and 𝔲₁ on D̄, two families of forms along the
curves for each face, a continuous function 𝔫 on D̄ with values in [0, 1] and the constants with index j of
[[def:tl5-hfj-constants]], suppose: (a) η₀ < 𝔰₁^v; (b) the rates (1 − ϑ₁) a_o, (1 − ϑ₂) a_i are admissible for (𝔅_N,
E_o^N, E_i^N); (c) η_j > 0, the closing condition

    4 A_j B_j = 4 η_j^(−3/2) (δ_w + η_j^(−1/2) ε^j) S_F^j < 1,                                     {#eq:tl5-hfj-closing}

and 𝔰_*^j < 𝔰₁^v. Then there is a solution g of the reduced problem on D^κ with Y_σ(g) ≤ Y_j for every σ ∈ [1/2, v*],
and the other conclusions of [[thm:tl5-hf]] hold with 𝔰_*^j in place of 𝔰_*. If the forms of both families are constant
along the curves and the constants with index a are formed with them and with the same υ, 𝔲₀ and 𝔲₁, each constant with
index j is at most the one with index a it replaces, ε^j = ε^a, η_j ≥ η_a, A_j ≤ A_a, B_j ≤ B_a, Y_j ≤ Y_a and 𝔰_*^j ≤
𝔰_*^a; so the hypotheses of [[thm:tl5-hfa]] imply these, for every 𝔫.

*Proof.* The proof of [[thm:tl5-hfa]] with the chosen route applies with the constants with index j, ε^j, 𝔯^j, η_j, A_j,
B_j, Y_j, 𝔰_*^j[𝔜] and [[eq:tl5-hfj-closing]] in place of those with index a, S_M and ε_M being 0 at N ≥ 6, with two
changes. First, the steps of zeroth and first order give their bounds with the constants with index j, by
[[lem:tl5-hfj-face]] (b), and the bounds formed from them hold with the constants with index j, as in the proof of
[[thm:tl5-hfj4]]; route (𝔯) takes C_P^(0,j) in 𝔯_ϱ^f, through the bound of 𝔰_P⁰. At each point p at which a bound of
𝔰_g^(m), 0 ≤ m ≤ N − 4, or of 𝔰 is formed, [[lem:tl5-hfr-low]] applies with υ = υ(p) as in the proof of [[thm:tl5-hfa]]:
its leading term by [[eq:tl5-hfr-fam]] with C₁^(υ,j)(ΓB) and C_(1,ϱ)^j, the jets μ^((|B|+4)/2) |D̂Ψ_B| and
μ^((|B|+4)/2) |Ψ_B| with C₁^j({B}), C_S^(f,j) and C_S^(h,j), and the couplings through L_g with 𝔐_p^(m) formed with
C_S^(h,j), C_S^(f,j) and the C₁^j(𝔚_b); so the step holds with 𝔐_j^(m) in place of 𝔐_a^(m), its parts with ϱ and η₀
being formed as in the proof of [[thm:tl5-hfa]], which shows that they are at most those of the step for every value of
the parts with ϱ and η₀ of the bounds of one jet. Second, the conversion of the terms with 𝒥_g in the bulk uses
[[lem:tl5-hfj-conv]], as in the proof of [[thm:tl5-hfj4]], so S_F and 𝔯 hold with S_F^j and 𝔯^j. The bounds at a point
of 𝔰_g^(m) and of 𝔰 are formed in the same way for all values of their constants; so the proof holds with the constants
with index j. The last claim follows from [[lem:tl5-hfj-face]] (b) and [[lem:tl5-hfj-conv]] as in the proof of
[[thm:tl5-hfj4]], with C₁^(υ,j)(ΓB) ≤ C₁^(υ,a)(ΓB) for every B. ∎

**Remark {#rem:tl5-hfj-what}** (What changes.) In [[lem:tl5-hfe-face]] and [[lem:tl5-hfa-face]] the form h₀ has constant
coefficients, so ℒ_(∂_γ) h₀ = 0 and the derivative of |B|₀² along the curves is 2⟨B, ℒ_(∂_γ)B⟩₀; the factor 𝔴₀(p)^(2r)
sup 𝔳₀^(2r) then compares, through one form, the metric at p with that at every point of the face. In
[[lem:tl5-hfj-forms]] only the inequality on the leaf of p needs the form of [[lem:tl5-hft-leaf]] there; the other
leaves enter through the comparison |·|₀ ≤ 𝔳₀^r |·| at their own points, and the form may change from leaf to leaf at
the cost 2r ℓ_γ |B|₀², where it decreases towards p. The supremum over the face still contains the leaf of p, so no
family gives a constant with a supremum over the face below the one formed with the supremum over that leaf alone, with
the form of that leaf and ℓ_γ = 0; and a fixed form times λ(v)², λ ≥ 1 decreasing to 1 at p, is a weight λ^(−2r) along
the curves under the supremum, which lowers the contributions of the earlier leaves at the cost −2r λ′/λ in 𝔲₁^a + 6ℓ_γ,
small where 𝔲₁ is large, and in 𝔲₀^a + 4ℓ_γ; the two steps may take different families, and constant forms give the
constants of [[lem:tl5-hfa-c1]] and [[lem:tl5-hfa-zero]] with 𝔨₀^j and 𝔨₂^j. The densities e_o and e_i each hold a part
with |Ψ|², 2Ω̂² z̲ |Ψ|² and 2Ω̂² z |Ψ|², beside their parts with the derivatives. On the faces Σ₁, [[lem:tl5-hfa-face]]
(c) bounds |Ψ|² through the part of e_o; the part of κ′ e_i adds κ′ z to z̲, so that 𝔨₀^j/𝔨₀ = z̲/(z̲ + κ′ z), and 𝔨₂^j
< 𝔨₂^a at the points where 𝔨₀ > 𝔨₂′. In the bulk, [[lem:tl5-hfv-conv]] bounds 2Ω̂² 𝒥_g² by (1/z̲ + 1/c) e_o + e_i, the
constant 1/z̲ of |Ψ|² and the constant 1/c of the derivatives added; [[lem:tl5-hfj-conv]] takes a share 𝔫 of |Ψ|² from
e_o and the rest from e_i, and combines each constant of |Ψ|² with that of the derivatives through the same density by
their maximum. With 𝔫 = 0, at a point where z ≤ 1, 𝔨_o = 1/c and 𝔨_i = 1/z, so 𝔣^o = √2 Ω̂ ((1 + z)/c)^(1/2) and 𝔣^i =
√2 Ω̂ (c (1 + z))^(1/2)/z; at a point where c/z̲² + 1/z̲ > 2, where 𝔣₂^o = 𝔣₂^i = 𝔣₂ = 2Ω̂ (1 + 1/z̲ + 1/c)^(1/2), the
ratios are 𝔣^o/𝔣₂ = ((1 + z)/(2c (1 + 1/z̲ + 1/c)))^(1/2) < ((1 + z) z̲/(2c))^(1/2) and 𝔣^i/𝔣₂ = (c (1 + z)/(2z² (1 +
1/z̲ + 1/c)))^(1/2) < (c (1 + z) z̲/2)^(1/2)/z. The new factors are taken only where both are at most the old ones, so
no factor rises, whatever 𝔫 is. The weights 𝔲₀, 𝔲₁, 𝔲_M, 𝔶₀, 𝔶₁ and 𝔶₀^h, the recovery with its constants, 𝔣₀ and 𝔣₁,
the products with no factor at a point at level four, where [[lem:tl5-hfe-face]] (c) is kept with its forms, the routes,
the thresholds 𝔰₀ and 𝔰₁^v and the rates are unchanged. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the hypotheses of
[[thm:tl5-hfj4]] and [[thm:tl5-hfj]] are established in this paper for no background at 10 l5.

### Placement

This part, the comparison and the crosswalk rows below are instructions and notes for merging; they are not chapter text.
Old texts are quoted exactly from chapters/87-ten-l5.md at HEAD 8d202f97, where sec:tl5-hfa is merged (Section 57.34,
the chapter 8,903 lines, md5 d3990676). Line numbers serve only to find the place.

*1. Where the section goes.* The section above, from its heading (label sec:tl5-hfj) through the last line of
[[rem:tl5-hfj-what]], is inserted at the end of [[ch:ten-l5]], after the last line of [[rem:tl5-hfa-what]] (line 8904,
as changed by item 2), with one blank line before it, as a sibling "###" section. No number already printed changes.

*2. The last sentence of [[rem:tl5-hfa-what]] (lines 8902–8903).* Old:

As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the hypotheses of [[thm:tl5-hfa4]] and [[thm:tl5-hfa]] are established in
this paper for no background at 10 l5.

New (one line added, of 118 characters; the two old lines are unchanged):

As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the hypotheses of [[thm:tl5-hfa4]] and [[thm:tl5-hfa]] are established in
this paper for no background at 10 l5.
[[sec:tl5-hfj]] varies the forms of the leaves and takes |Ψ|² from both densities ([[thm:tl5-hfj4]], [[thm:tl5-hfj]]).

*3. Nothing else changes.* No earlier text is edited: the sites listed in the Comparison keep their texts, and the new
constants are defined in lem:tl5-hfj-forms, lem:tl5-hfj-face, lem:tl5-hfj-conv and def:tl5-hfj-constants by reference
to them.

### Comparison and the factors for the evaluation

Not chapter text. thm:tl5-hfj4 acts at N = 4 on thm:tl5-hfa4 (route (𝔰)); thm:tl5-hfj acts at N ≥ 6 on thm:tl5-hfa
(either route of eq:tl5-hff-routes, either option of def:tl5-hft-constants). Both keep the weights 𝔲₀, 𝔲₁, 𝔲_M and 𝔶,
and take two new free choices: for each face two families of forms along the curves, one for the steps of first order
and one for those of zeroth order (constant forms are the old choice), and a share 𝔫 of |Ψ|² converted through e_o in
the bulk; and one change with no choice, the whole part with |Ψ|² of the face density.

**Containment.** With the forms constant along the curves, the same υ, 𝔲₀ and 𝔲₁, and every 𝔫, each new theorem contains
the one it extends, and through it every earlier theorem at its levels in the range where that one contains it. Exactly
where:
- the last claims of thm:tl5-hfj4 and thm:tl5-hfj and the last paragraphs of their proofs;
- the forms: constant α, β, ρ give ξ′ = 0 and ℓ_γ = 0, and lem:tl5-hfj-forms (a), (b) are lem:tl5-hfa-face (a), (b) (the
  last sentence of lem:tl5-hfj-forms); so C_(1,ϱ)^j = C_(1,ϱ)^a and the parts with η₀ are those of sec:tl5-hfa
  (lem:tl5-hfj-face (b));
- the face density: 𝔨₀^j = 1/(2Ω̂²(z̲ + κ′z)) ≤ 𝔨₀, as z > 0 and κ′ > 0, so 𝔨₂′ ≤ 𝔨₂^j ≤ 𝔨₂^a, and the functions under
  the suprema of eq:tl5-hfa-c1 and eq:tl5-hfa-cs are nondecreasing in 𝔨₀ and 𝔨₂^a (lem:tl5-hfj-face (a), (b)); so
  C₁^j(𝔚) ≤ C₁^a(𝔚), C₁^j ≤ C₁^a, C₁^(Γ,j) ≤ C₁^(Γ,a), C₁^(υ,j)(ΓB) ≤ C₁^(υ,a)(ΓB), C_S^j ≤ C_S^a, C_S^(f,j) ≤
  C_S^(f,a), C_S^(h,j) ≤ C_S^(h,a), and C_P^(0,j) ≤ C_P^(0,a);
- the conversion: 𝔣₂^(o,j) ≤ 𝔣₂^o and 𝔣₂^(i,j) ≤ 𝔣₂^i at every point and for every 𝔫, as the new pair is taken only
  where both its entries are at most the old ones, and elsewhere the factors are those of lem:tl5-hfv-conv
  (lem:tl5-hfj-conv);
- every constant with index a is nondecreasing in these numbers; ε^j = ε^a (route (𝔰) has 𝔤_ϱ^l, route (𝔯) C_(P,0)⁰,
  whose only replaced numbers are parts with η₀, unchanged at constant forms); Y_j ≤ Y_a, the smaller root being
  nondecreasing in A and in B; 𝔰_*^j ≤ 𝔰_*^a.

At the old choice the new constants are not all equal to the old ones: the face change takes no choice and lowers 𝔨₀
wherever κ′z > 0, which is everywhere, and the conversion is taken wherever it is lower. So the reduction is by
inequality, as the theorems state it; the present closing conditions stay valid beside the new ones, as no earlier
theorem is changed, and the hypotheses of thm:tl5-hfa4 (N = 4) and thm:tl5-hfa (N ≥ 6) imply those of thm:tl5-hfj4 and
thm:tl5-hfj. For forms that vary along the curves nothing is claimed smaller than before; the theorems hold for every
family with their own constants, and the old choice is inside.

**The letter j.** Section letters taken are none, 4, g, s, t, q, v, w, x, y, z, p, u, d, e, c, f, k, n, r and a, and l,
h and ♯ are constant indices, so of the Latin letters only b, i, j, m and o are free as section letters; b is the length
of the words of a family in lem:tl5-hfa-c1 (μ^(b+3)), i and o are the indices of e_i, e_o, 𝔣₂^i and 𝔣₂^o, which this
section uses, and m is the order in 𝔐^(m) (𝔐_m^(m) would follow). j occurs in 87 as no index of constants: it is a
running index (Σ_(j≤N), f_j, Λ_j, e_j(r), 𝔖_j(𝔶)), the order in k₁^(j,·,r), and A_j, B_j are sums in one proof
(87:5699), 3,200 lines before this section; no C₁^j, C_S^j, 𝔨₂^j, 𝔐_j^(m), η_j, Y_j, S_F^j or 𝔯^j occurs (checked by
grep). So j is free in both senses. Near-clashes a reader may flag: A_j, B_j at 87:5699; the order index of k₁^(j,·,r);
the spin j of the leaf lemmas. The share is 𝔫, which occurs in 87 only as 𝔫_Φ, in another section (87:6047–6056); θ is
avoided for it, being the number of ν = μ^θ at level four. 𝔨_o, 𝔨_i, P_o, P_i, 𝔣^o, 𝔣^i and ℓ_γ occur nowhere in 87;
A_o, A_i were avoided, A_i being the fields of lem:tl5-hfa-c1 (a), and P alone, being a metric function.

**Both constraints.** Level four: C₁^(υ,j), C₁^j and C_S^(h,j) enter 𝔨_rec^j, so C_P^v and 𝔰_*; C₁^j(𝔚), C₁^j and
C_P^(0,j) enter wherever their counterparts did, among them the entries of C_P^v, 𝔎, 𝔎^D and S_F; 𝔣₂^(o,j) and 𝔣₂^(i,j)
enter S_F, through its products 𝔣₂^o𝔎^D and 𝔣₂^i𝔎^D, and 𝔯, through their parts with ϱ and η₀, so the closing condition
and η. Levels N ≥ 6: 𝔐_j^(m) (through C₁^(υ,j)(ΓB), C₁^j({B}), C_S^(f,j), C_S^(h,j) and 𝔐_p^(m) with the C₁^j(𝔚_b))
enters C_(∞,μ)^(m), so C_P^♮, 𝔎, 𝔎^D, S_F and the term of 𝔰_* with A; C_P^(0,j) enters every C_(∞,μ)^(m) and, with route
(𝔯), 𝔯_ϱ^f; the new factors enter S_F and 𝔯 as at level four. The forms enter the parts with ϱ and η₀ of the steps as
well (C_(1,ϱ)^j and the terms on S_a); the face density and the conversion enter neither of these.

1. Scoped first as mathematics (sites at HEAD 8d202f97).
   - Lever 1, the per-leaf condition factor (P-GRD19's open route (a); its report §1 (a), the item on 𝔴₀(p)⁶ sup 𝔳₀⁶).
     Where the factor enters: the form h₀ = α²du² + β²dv² + ρ²γ₀ has numbers fixed for each face (lem:tl5-hft-face,
     87:5818–5820). In the proof of lem:tl5-hfe-face (a) it enters three times: |A(p)| ≤ 𝔴₀(p)^r|A(p)|₀ on the leaf of p
     (87:7312), the transported derivative bounded at the points of the face through |·|₀ ≤ 𝔳₀^r|·| (87:7323), and
     g_J(1/2) ≤ sup_(S_a)𝔳₀^(2r)∫_(S_a)|ℒ^JA|² on the initial leaf (87:7319–7320); its constancy is used once,
     ℒ_(∂_γ)h₀ = 0 (87:7316, as in 87:5834–5835). lem:tl5-hfa-face (a), (b) take the same three (87:8639–8649). In the
     constants: 𝔴₀(p)⁶ sup 𝔳₀⁶ in C₁^a[𝔩_D, 𝔩_J] and C_(1,ϱ)^a (eq:tl5-hfa-c1, 87:8664–8667), 𝔴₀(p)⁴ sup 𝔳₀⁴ in C_S^a,
     C_S^(f,a), C_S^(h,a) (eq:tl5-hfa-cs, 87:8740–8746), and 𝔴₀(p)^(2r) sup_(S_a)𝔳₀^(2r) in the parts with η₀ (E₀,
     C_(1,0)^p, C_(0,0)^p of def:tl5-hfp-constants, 87:6671, and C_(0,0)^h, 87:7707).
     - The route holds, with three changes from P-GRD19's sketch. (i) The cost: in an h₀-orthonormal frame e_k = V_k/ξ_k
       with V = (∂_u, ∂_v, X₁, X₂, X₃) commuting with ∂_γ, (d/dv)|B|₀² = 2⟨B, ℒ_(∂_γ)B⟩₀ − 2Σ_k(Σ_i
       ξ′_(k_i)/ξ_(k_i))B(e_k)², so the cost is 2rℓ_γ|B|₀² with ℓ_γ := max(0, −α′/α, −β′/β, −ρ′/ρ): only a form that
       decreases towards p costs, and P-GRD19's ℓ with absolute values is a bound for it. (ii) The Sobolev step on each
       leaf: none changes. The leaf inequality is applied once, on the leaf of p, with the numbers of its form
       (lem:tl5-hfd-leaf holds for every α, β, ρ > 0 with one C_(E,0)(𝔶)); the other leaves enter only through the
       pointwise comparisons. (iii) The regularity: α, β, ρ C¹ on [1/2, v_p] (one-sided at the ends), so that g_J is C¹;
       a jump of the form at a leaf would multiply g_J by the ratio of the forms there, which is a condition factor
       again, so continuity along the curves is what the route needs. Proved: lem:tl5-hfj-forms, with the constants in
       lem:tl5-hfj-face (b): every formula of eq:tl5-hfa-c1 and eq:tl5-hfa-cs is kept, with 𝔴₀(p) formed with the form
       of the leaf of p, 𝔳₀ at each point of the face with the form of its own leaf, 𝔲₁^a + 6ℓ_γ and 𝔲₀^a + 4ℓ_γ, so the
       factor is evaluated from the data and the chosen α, β, ρ as the face factor is now. Two families per face, one
       for each order of step, as each step is one application of the inequality, its parts with ϱ and η₀ included; at
       constant forms everything is that of sec:tl5-hfa.
     - What the route can reach (proved, rem:tl5-hfj-what): the face contains the leaf of p and ℓ_γ ≥ 0, so no family
       gives a constant with a supremum over the face below the one with the supremum over the leaf of p alone, with its
       form. The per-point record of G0t (1.008 median, 1.16 largest, seed 1 D_A) takes each point's own form, which
       varies over S³ along the leaf; that is not a form of lem:tl5-hft-leaf, whose proof needs SO(4) to preserve h₀
       (87:5785–5786). G0u's price of the factor (§G0u.4, +0.150 / +0.147 / +0.206 / +0.203 at level six and +0.133 /
       +0.125 / +0.206 / +0.196 at level four, medians) scales C₁ by (κ_leaf/κ_face)³ and C_S^f, C_S^h by its square
       with that record, so it is not a bound for this route, either way: the route cannot reach the per-point
       condition, and it also moves the other factors of the integrand (R⁻³, |∂_γ|, the 𝔩), which the price does not.
     - Measured (§3 below): the condition factor alone does not move, and the weight along the curves does. What would
       be needed for the per-point factor: a leaf inequality for forms that vary over S³, without ℒ_K h₀ = 0, whose
       constant would carry derivatives of the form along the rotations; not attempted.
   - Lever 2, S_F at level four. S_F's products are 𝔣₂^o𝔎^D and 𝔣₂^i𝔎^D in 𝔞_(o,s) and 𝔞_(i,s) (def:tl5-hfs-constants,
     87:5655–5658, in the forms with index d, 87:7193–7200, and v, 87:6216–6217).
     - P-GRD19's route A in lem:tl5-hfe-face (c) (87:7303–7305) acts in 𝔜^l_(1,t) (eq:tl5-hfe-constants, 87:7408), so in
       S_M^u and 𝔯_M^u (87:6980–6983); its route B in the other uses of 𝔨₂ acts in [𝔨₂]_t of the same S_M^u and 𝔯_M^u
       (ε_M^u has none) and in 𝔍_g ≤ [𝔨₂]_t^(1/2)Y_s (87:5709, 87:7053). Neither enters S_F, 𝔎 or 𝔎^D: what would be
       needed for them to pay is S_M to bind, and S_M lies 1.09–1.88 decades below S_F (G0q §G0q.0, as P-GRD19's
       Comparison cites it). So neither lowers S_F's products nor 𝔎's leader. Not taken.
     - What does lower S_F's products is route B's mechanism at the conversion 2Ω̂²𝒥_g(√e_o + √c√e_i) ≤ 𝔣₂^o e_o + 𝔣₂^i
       e_i (lem:tl5-hfv-conv, 87:6178–6191, from 2Ω̂²𝒥_g² ≤ (1/z̲ + 1/c)e_o + e_i, 87:5330 and 87:6187): there |Ψ|² is
       bounded through the part 2Ω̂²z̲|Ψ|² of e_o alone and its constant is added to that of the derivatives, while
       lem:tl5-hf-densities gives |Ψ|² ≤ e_i/(2Ω̂²z) as well (87:3707–3711), which no conversion uses: the first
       bootstrap also bounds |Ψ|² through e_o alone (87:4492–4493), and the part 2Ω̂²z|Ψ|² of e_i enters only the
       explicit rates (87:3849–3850). Proved: lem:tl5-hfj-conv, with a free share 𝔫 and the new pair taken only where it
       is at most the old one in both entries.
     - 𝔎's leader C_P^v𝔨_B. C_P^v = 2 max(2C_S, C₁, 𝔨_rec) (lem:tl5-hfv-rec, 87:6193 onward) is led by 𝔨_rec^a, which
       lever 1 and the face density lower. 𝔨_B = max(𝔷, 𝔤₁) (87:5594, 87:6217) bounds a factor of the energies by 𝒥_g
       (87:5606); it is not a density constant, and route B does not reach it. What would be needed: the monomials of
       𝔎^D split by whether their energy factor is differentiated, those with a first derivative bounded through 𝒟_g; at
       𝔫 = 0 that would take 𝔨_i = 1 in place of max(1, 1/z) for them (deduced; not attempted).
   - Lever 3, C_P⁰ = 𝔤₁C_S^(h,a) at level four (optional). The face density e_o + κ′e_i holds 2Ω̂²(z̲ + κ′z)|Ψ|², and
     the proof of lem:tl5-hfa-face (c) drops κ′z (87:8656). Proved, at no cost: lem:tl5-hfj-face (a), 𝔨₀^j =
     1/(2Ω̂²(z̲ + κ′z)), which lowers both ways of C_S^(f,a) and C_S^(h,a) and, through 𝔨₂^j, the terms of C₁^a with
     𝒥_g.
   - The other open items of P-GRD19 (the direction-resolved first-order step, an ℓ² bound of the nonlinear part over
     the words, the separation of the diagonal entries in the recovery) stay open; no route was found on the way.
2. What was proved (the chapter text above).
   - lem:tl5-hfj-forms: (a), (b) the transport with forms α(v), β(v), ρ(v) along the curves, for every rank and for
     symmetric 2-tensors, at the cost 2rℓ_γ.
   - lem:tl5-hfj-face: (a) the whole part with |Ψ|² of the face density; (b) the steps of first and zeroth order with
     two families of forms per face and with 𝔨₀^j, 𝔨₂^j, and their comparison at constant forms.
   - lem:tl5-hfj-conv: the conversion into the bulk densities through their parts, for every share 𝔫.
   - def:tl5-hfj-constants, thm:tl5-hfj4 (N = 4) and thm:tl5-hfj (N ≥ 6).
3. What it gives (computed). Assumptions:
   - every supremum at one point: each constant is the program's supremum over its grid points, at one of them, and each
     gain is that of a run at the parameters named; with other choices the supremum, the leading entry or the optimum
     may move, so the gains are figures of these runs and not bounds of the theorems at other choices (a re-optimisation
     of L, 𝔫, the weights and the forms may add to them); the one bound is that for the forms, an upper figure, below;
   - the runs are mine, with a patched copy of G0u's program (both P-GRD19 routes and G0u's rebalanced weights on,
     everything else of G0u kept, nice 19, one at a time), on three- or four-value μ grids around each G0u optimum; each
     change is a switch, and every switch off reproduces G0u's targets to the last digit printed (−28.203 / −26.186 /
     −36.972 / −32.735 at level six and −21.372 / −20.339 / −28.293 / −25.457 at level four, as §G0u.0 and §G0u.1 print
     them);
   - the forms: G0u's forms of the faces (chosen per constant, as there) times λ(v)², λ = exp(L(v_p − v)/6) for the
     first-order steps, so that the weight under the supremum is e^(−L(v_p − v)) and ℓ_γ = L/6, with L the same number
     on every face (L = 30 unless named); the zeroth-order steps keep constant forms (their weight 𝔲₀ is of order one,
     against which 4ℓ_γ is not small), and the terms on S_a are kept as before, which is conservative; the theorems take
     one family for all the steps of one order on a face, their parts with ϱ and η₀ included, while the program, as
     G0u's, takes for each constant the best of its candidate forms of the face, so that its constants may lie below
     those of any one family, by an amount not measured;
   - the share 𝔫 = 0 everywhere, the new pair of lem:tl5-hfj-conv being taken where it is at most the old one in both
     entries (at every point in all four cases; computed);
   - order: seed 1 D_A / seed 2 D_A / seed 1 D* / seed 2 D*.

   - The conversion (lem:tl5-hfj-conv at 𝔫 = 0; computed, over the grid points of each domain, the seeds sharing z, z̲
     and c): the case of lem:tl5-hfv-conv with c/z̲² + 1/z̲ ≤ 2 holds at no point, so 𝔣₂^o = 𝔣₂^i = 𝔣₂ everywhere; z
     lies in 0.22–0.60 in D_A and 0.31–0.94 in D*, z̲ in 0.0033–0.12 and 0.0024–0.51, c in 0.38–0.50 and 0.087–0.50. The
     new pair is at most the old one in both entries at every point in all four cases. 𝔣^o/𝔣₂ falls by 0.38–1.20 decades
     (median 0.94) in D_A and 0.06–1.26 (median 0.48) in D*; 𝔣^i/𝔣₂ by 0.58–0.85 (median 0.74) and 0.64–1.09 (median
     0.90).
   - The condition factor alone (computed; G0t's search of the forms, per face, with the face replaced by the leaf of p
     and the form searched again): (𝔴₀(p)⁶ sup 𝔳₀⁶)^(1/2), as it enters C₁, falls by 0.000 at the 5 / 25 / 50 / 75 %
     quantiles of the points in all four cases and at 95 % in three (0.012 at seed 1 D*), by at most 0.012 / 0.000 /
     0.041 / 0.013 and at least −0.004 / 0.000 / −0.019 / 0.000 at a point (the search of the forms being finite), and
     its supremum over the points by 0.000. So the condition of each face is that of its last leaf, and the forms along
     the curves gain nothing in that factor; the per-point record is out of their reach. C_S with its integrand, the
     same way: median 0.006 / 0.013 / 0.004 / 0.009, 95 % 0.051 / 0.087 / 0.099 / 0.086, largest 0.095 / 0.116 / 0.155 /
     0.103, least 0.000 / 0.000 / −0.007 / −0.038, the supremum over the points 0.000.
   - The bound for the forms (every face replaced by the leaf of p, its form searched again, ℓ_γ = 0, which no family
     passes, rem:tl5-hfj-what; the zeroth-order faces too; computed): seed 1 D_A, +0.197 at level six and +0.185 at
     level four, an upper figure to the resolution of the search of the forms (above). The family λ(v)² times G0u's
     forms reaches +0.196 at L = 30 and +0.192 at L = 100 at level six, the cost 6ℓ_γ = L being small against 𝔲₁ (at the
     operative μ, median 1,064 and least 708 at x_D, G0u's rule); so the gain of the forms comes from the integrand's
     other factors near the leaf of p (R⁻³, |∂_γ|, the 𝔩), not from the condition factor (deduced).
   - Through the theorems, all three changes (L = 30, 𝔫 = 0; computed), against G0u's targets of P-GRD19 at the same
     grids (§G0u.0, reproduced):
     - level six: −28.007 / −25.766 / −36.849 / −32.346, gains +0.196 / +0.421 / +0.122 / +0.390. 𝔰_* binds in all four,
       the closing 3.85 / 3.07 / 5.93 / 5.34 away; the entry still leads 𝔰_*'s θ-weighted supremum, now by 0.233 / 0.194
       / 0.358 / 0.386 over C_P⁰ (C₁ was next, 0.285 / 0.275 / 0.382 / 0.367 below, §G0u.2), as the zeroth-order
       constants keep constant forms. The optimum (μ, pair, x) is G0u's in all four. The forms alone give the whole gain
       at seed 1 D_A (+0.196) and at seed 2 D_A (+0.421); the conversion with the face density gives 0.000 at level six
       (seed 1 D_A, S_F falling by 0.66 while the closing is 3 decades away), and so does the face density alone.
     - level four: −20.967 / −19.768 / −28.165 / −25.012, gains +0.405 / +0.571 / +0.128 / +0.445. Afterwards 𝔰_* binds
       at seed 1 D_A (closing 0.07 away; the entry leads C_P⁰ by 0.027), the closing at seed 2 D_A (𝔰_* 0.14 away; C_P⁰
       leads 𝔰_*'s supremum by 0.035), 𝔰_* at seed 1 D* (closing 0.85 away; the entry leads C_P⁰ by 0.158), and 𝔰_* at
       seed 2 D* (closing 0.37 away; the entry leads C_P⁰ by 0.402), where the target is now the bound on ϱ, −25.012, f
       being −24.954. The optimum moves to μ = 10⁻⁵, x = 0.06 at seed 1 D_A, to 𝔰_♭ = 0.01 at seed 1 D* and to μ = 10⁻⁵,
       x = 0.10, θ = 1 and the split 0.7 at seed 2 D*; it is G0u's at seed 2 D_A. The μ = 10⁻⁵ of seed 2 D* and the
       𝔰_♭ = 0.01 of seed 1 D* are the ends of their grids (10⁻⁵ … 10⁻⁶ and 0.01 … 10⁻⁶), so the gains there may be
       larger on wider grids.
     - the parts at level four, seed 1 D_A / seed 2 D_A: the conversion alone +0.210 / +0.314 (𝔰_* binds afterwards, the
       closing 0.22 / 0.17 away; S_F 15.56 → 14.99 and 14.60 → 13.96); the forms alone +0.118 / +0.232 (C_P⁰ comes to
       lead 𝔰_*'s supremum, by 0.060 / 0.127, and the closing is 0.10 / 0.03 away; at L = 100, seed 1, +0.118 as well);
       the two together +0.405 at seed 1 (and +0.571 at seed 2 with the face density as well, the pair alone not run
       there), more than their sum, as each frees the other's ceiling (deduced); the face density adds 0.000 to the
       conversion and to the pair (seed 1 D_A, C_P⁰ binding nowhere).
     - For comparison: G0u §G0u.4 prices the per-leaf condition factor at the medians +0.150 / +0.147 / +0.206 / +0.203
       (level six) and +0.133 / +0.125 / +0.206 / +0.196 (level four), S_F ÷ 2 at +0.201 / +0.248 / 0.000 / +0.003 at
       level four, and C₁^(υ,a) ÷ 2 with S_F ÷ 2 at +0.361 / +0.436 / +0.286 / +0.297. Those prices are scalings; the
       gains above are formed with the theorems' constants at the parameters named, the forms chosen per constant as in
       G0u (above).
   - Unchanged: ε, the thresholds, the rates, the recovery and its factors, the weights; at level four the products with
     no factor at a point.

Not done.
- Families chosen per face or per point (one L for all faces here), forms for the zeroth-order steps (their weight is of
  order one, so 4ℓ_γ costs at once; and their face suprema sit at the leaf of p already, the median fall of C_S's
  integrand being 0.004–0.013), and the searches of the forms re-targeted to the weighted integrands.
- The share 𝔫 other than 0 (𝔫 = z̲/c keeps 𝔨_o = 1/c and lowers 𝔨_i, which moves weight from 𝔣^i to 𝔣^o; not run).
- A leaf inequality for forms varying over S³ (the per-point factor); the monomials of 𝔎^D split by the kind of their
  energy factor (for 𝔨_B); route A and route B in the products with no factor at a point (S_M, which leads nowhere); the
  other open items of P-GRD19.

For the evaluator to measure.
- The targets of thm:tl5-hfj4 and thm:tl5-hfj with the forms λ(v)² h₀ on the first-order faces, one family for all the
  first-order constants of a face, C_(1,ϱ)^j included, L per face or per point (the code's weight on the face suprema is
  e^(−L(v_p − v)) and the cost + L in the coefficient of the part with |B|² of every first-order integrand), and with 𝔲₁
  rebalanced for the cost; 𝔫 per point; what binds afterwards (at level four C_P⁰ is next to the entry in 𝔰_*'s
  supremum, or leads it, in all four cases, and the closing binds at seed 2 D_A).
- Check: with constant forms (L = 0) every new constant must be at most G0u's at the same weights (here the targets with
  L = 0 are no worse than G0u's in the cases run: seed 1 D_A at both levels and seed 2 D_A at level four).

### Crosswalk rows

Rows for the crosswalk of [[ch:ten-l5]], in its four columns, separated by tabs, in chapter order; the line numbers
are those of this file:
    sec:tl5-hfj	paper/reader/proofs/P-GRD20.md@PENDING:1	P-GRD20, section	new; at the end of ch:ten-l5, after rem:tl5-hfa-what; the forms of the leaves along the curves (alpha, beta, rho functions of v, the cost 2r l_g in the coefficient of |B|^2, a weight along the curves); the parts with |Psi|^2 of both densities: on the faces Sigma_1 the whole part 2 O^2 (zb + k' z)|Psi|^2 of e_o + k' e_i, k_0^j = 1/(2 O^2 (zb + k' z)), k_2^j = max(k_0^j, k_2'); in the bulk the conversion of the terms with J_g through 2 O^2 J_g^2 <= max(1/c, n/zb) e_o + max(1, (1 - n)/z) e_i, with new factors f_2^(o,j), f_2^(i,j) of e_o and e_i where both are at most f_2^o, f_2^i; in S_F and r
    lem:tl5-hfj-forms	paper/reader/proofs/P-GRD20.md@PENDING:30	P-GRD20, Lemma	h_0 = alpha(v)^2 du^2 + beta(v)^2 dv^2 + rho(v)^2 g_0 along the curves, alpha, beta, rho C^1; (a) eq:tl5-hfe-face with v_0, w_0 of the form of each leaf and (u + 2r|Ddg| + 2r l_g)|L^J A|^2 + u^-1 |dg|^2 |D L^J A|^2, l_g = max(0, -alpha'/alpha, -beta'/beta, -rho'/rho); (b) eq:tl5-hfa-face with u + 4|Ddg| + 4 l_g; constant forms give lem:tl5-hfa-face (a), (b)
    lem:tl5-hfj-face	paper/reader/proofs/P-GRD20.md@PENDING:68	P-GRD20, Lemma	(a) lem:tl5-hfa-face (c) with k_0^j = 1/(2 O^2 (zb + k' z)) and k_2^j = max(k_0^j, k_2'); (b) with two families of forms per face (first order, zeroth order): C_1^j, C_(1,rho)^j with the v_0, w_0 of the first family, u_1^a + 6 l_g and k_2^j; C_S^j, C_S^(f,j), C_S^(h,j) with the second family, u_0^a + 4 l_g, k_0^j, k_2^j; the parts with eta_0 with the families; lem:tl5-hfa-c1 (a), (b) and lem:tl5-hfa-zero hold with them; at constant forms each is at most its counterpart with index a
    lem:tl5-hfj-conv	paper/reader/proofs/P-GRD20.md@PENDING:117	P-GRD20, Lemma	for a continuous n in [0, 1], k_o = max(1/c, n/zb), k_i = max(1, (1 - n)/z): 2 O^2 J_g^2 <= k_o e_o + k_i e_i; f^o = sqrt2 O k_o (1/k_o + c/k_i)^(1/2), f^i = sqrt2 O k_i (1/k_o + c/k_i)^(1/2); f_2^(o,j), f_2^(i,j) = f^o, f^i where both are at most f_2^o, f_2^i of lem:tl5-hfv-conv, else those; 2 O^2 J_g (sqrt e_o + sqrt c sqrt e_i) <= f_2^(o,j) e_o + f_2^(i,j) e_i
    eq:tl5-hfj-conv	paper/reader/proofs/P-GRD20.md@PENDING:127	P-GRD20, display	new
    def:tl5-hfj-constants	paper/reader/proofs/P-GRD20.md@PENDING:144	P-GRD20, Definition	constants with index j: the constants with index a with C_1^j(W), C_1^j, C_1^(Gamma,j), C_(1,rho)^j, C_1^(u,j)(GammaB), C_1^(u,j), C_S^j, C_S^(f,j), C_S^(h,j) in place of those with index a and f_2^(o,j), f_2^(i,j) in place of f_2^o, f_2^i in a_(o,s), b_(o,s), a_(i,s), b_(i,s); the parts with eta_0 with the families; k_rec^j, k_rec^(rho,j), k_rec^(0,j), M_j^(m), C_P^(0,j), S_F^j, r^j, eps^j; eta_j, A_j, B_j, Y_j, s_*^j
    eq:tl5-hfj-constants	paper/reader/proofs/P-GRD20.md@PENDING:162	P-GRD20, display	new
    thm:tl5-hfj4	paper/reader/proofs/P-GRD20.md@PENDING:164	P-GRD20, Theorem	N = 4: thm:tl5-hfa4 (route s) with the constants with index j; Y_sigma <= Y_j; with forms constant along the curves and the same upsilon, u_0, u_1 its hypotheses are implied by those of thm:tl5-hfa4, for every n
    eq:tl5-hfj-closing4	paper/reader/proofs/P-GRD20.md@PENDING:170	P-GRD20, display	closing condition at N = 4: 4 eta_j^(-3/2)(delta_w + eta_j^(-1/2)(eps^j + eps_M^j))(S_F^j + S_M^j) < 1
    thm:tl5-hfj	paper/reader/proofs/P-GRD20.md@PENDING:204	P-GRD20, Theorem	N >= 6: thm:tl5-hfa (either route) with the constants with index j; Y_sigma <= Y_j; with forms constant along the curves and the same upsilon, u_0, u_1 its hypotheses are implied by those of thm:tl5-hfa, for every n
    eq:tl5-hfj-closing	paper/reader/proofs/P-GRD20.md@PENDING:211	P-GRD20, display	closing condition at N >= 6: 4 eta_j^(-3/2)(delta_w + eta_j^(-1/2) eps^j) S_F^j < 1
    rem:tl5-hfj-what	paper/reader/proofs/P-GRD20.md@PENDING:235	P-GRD20, Remark	what changes
