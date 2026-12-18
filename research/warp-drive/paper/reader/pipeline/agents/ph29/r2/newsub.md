#### Data in the wave gauge from a development {#sec:tl5-wg-first-stage}

We construct data in the wave gauge ([[def:tl5-wg-data]]) from a vacuum development of the data: a G-invariant vacuum
metric in double-null form on a one-sided neighbourhood of all of N⁺ ([[lem:tl5-wg-lchart]]), pushed forward by a map
that is the identity on N⁺ and, to infinite order on N⁺, a wave map to (𝒪̂, ĝ) ([[lem:tl5-wg-wavemap]]). Its first
transverse derivative on N⁺ solves an explicit linear transport equation ([[lem:tl5-wg-tension]]), which gives the
explicit conditions of [[thm:tl5-wg-data]] for the invertibility of the map and for (W4).

**Lemma {#lem:tl5-wg-dnform}** (Null coordinates give the double-null form and the data.) Let D ⊂ 𝒬 be a finite union
of boxes, and g a smooth time-oriented Lorentzian metric on D such that, in the coordinates (u, v, y),
g⁻¹(du, du) = g⁻¹(dv, dv) = 0, g(∂_v, ∂_v) = 0 and g(∂_v, ∂_A) = 0, ∂_v is future directed, and du(V) ≥ 0 for every
future directed g-causal V. Then g is in double-null form. If moreover g is vacuum, N′₀ := D ∩ {v = 1/2} and
N′₁ := D ∩ {u = −10} are pieces [−10, a] × {1/2} × S³ and {−10} × [1/2, b] × S³ of N₀⁺ and N₁, g_N is data in the gauge
on N′ := N′₀ ∪ N′₁ satisfying the constraints, and (a)–(c) of [[pending:def-tl5-cip-development]] hold for g with ι the
inclusion of N′, then g = g_N at every point of N′.

*Proof.* Z := g⁻¹(du) is null and nonzero, and g-orthogonal to ∂_v and to the ∂_A, on which du vanishes; ∂_v is also
orthogonal to these five vectors, which span a hyperplane. The orthogonal complement of a hyperplane is a line, so
Z = f ∂_v with f = dv(Z) = g⁻¹(du, dv) ≠ 0. Then g(∂_u, ∂_v) = g(∂_u, Z)/f = 1/f. For future directed causal V,
g(Z, V) = du(V) ≥ 0, so Z is past directed and f < 0. The tangent space of a leaf {u, v constant} is the orthogonal
complement of the plane spanned by g⁻¹(du) and g⁻¹(dv), which are null with g⁻¹(du, dv) ≠ 0, so the plane is
Lorentzian and the leaf is spacelike. With g⁻¹(dv, dv) = 0 this is [[pending:def-tl5-cip-null]].

For the data write W, b, γ for those of g and W_N, b_N, γ_N for those of g_N. By (a) and [[pending:eq-tl5-cip-form]],
the values of g on pairs of vectors tangent to N′₀ are γ, −γ(b, ·) and γ(b, b), so γ = γ_N and b = b_N on N′₀, and
γ = γ_N on N′₁. By [[pending:eq-tl5-cip-connection]], ∇_(∂_v)∂_v = 2∂_vW ∂_v and ∇_(e₃)e₃ = 2e₃(W) e₃, where e₃ is the
same field for g and g_N on N′₀; by (b) the same holds with W_N; so ∂_v(W − W_N) = 0 along the generators of N′₁ and
e₃(W − W_N) = 0 along the integral curves of e₃ in N′₀, all of which start on S; and at S, −2e^(2W) = g(∂_u, ∂_v) =
g_N(∂_u, ∂_v) = −2e^(2W_N) by (c). So W = W_N on N′. With ζ := e^(−2W) γ(∂_v b, ·)/4, [[pending:eq-tl5-cip-connection]]
gives g(∇_(∂_A) ∂_v, e₃) = −2e^(2W)(∂_AW + ζ_A) at S, and the right side of (c) is −2e^(2W_N)(∂_AW_N + ζ_(N,A)); so
ζ = ζ_N on S. As g is vacuum, Ric(e₄, ∂_A) = 0 on N′₁, as for g_N; by the uniqueness in [[pending:lem-tl5-cip-shift]],
with b in place of v* and the same γ and W on N′₁ and the same b and ζ on S, b = b_N on N′₁. W, b and γ determine all
components, so g = g_N on N′. ∎

**Lemma {#lem:tl5-wg-lchart}** (A double-null development near N⁺.) Let g_N be smooth data in the gauge on N⁺ satisfying
the constraints, and (M̃, g̃, M, ι) a development of them ([[pending:def-tl5-cip-development]], with u⁺ in place of u*);
one exists by [[pending:development-exists]]. By [[pending:lem-tl5-cip-chart-l]] there are δ > 0 and, with

    𝒩_δ := (([−10, u⁺] × [1/2, 1/2 + δ]) ∪ ([−10, −10 + δ] × [1/2, v*])) × S³,

a smooth map Φ: 𝒩_δ → M̃, a diffeomorphism onto its image, with Φ(𝒩_δ) ⊂ M and Φ = ι on N⁺, such that g′ := Φ*g̃ is a
vacuum metric in double-null form on 𝒩_δ with g′ = g_N at every point of N⁺. Then g′ is G-invariant.

*Proof.* For σ ∈ G, σ*g′ is a vacuum metric in double-null form on 𝒩_δ, as σ acts on S³ alone and preserves 𝒩_δ, ∂_v,
dv and the leaves, and σ*g′ = σ*g_N = g_N at the points of N⁺, the data and N⁺ being G-invariant.
[[pending:prop-tl5-cip-unique]], applied on the box [−10, u⁺] × [1/2, 1/2 + δ] × S³ (with u⁺ and 1/2 + δ in place of
u* and s) and on the box [−10, −10 + δ] × [1/2, v*] × S³ (with −10 + δ and v* in place of u* and s), gives
σ*g′ = g′ on both. ∎

**Lemma {#lem:tl5-wg-tension}** (The tension field and its transport.) Let g′ be a smooth metric in double-null form on
an open set 𝒰 ⊃ N⁺, with W, b, γ, χ and χ̲ as in [[pending:lem-tl5-cip-frame]], and Ψ: 𝒰 → 𝒪̂ a smooth map with
Ψ = id on N⁺. Its tension field relative to g′ and ĝ is the vector field τ(Ψ) := tr_(g′) ∇dΨ along Ψ, where
(∇dΨ)(X, Y) := ∇̂_X(dΨ(Y)) − dΨ(∇′_X Y), ∇′ the connection of g′; in coordinates

    τ(Ψ)^μ = g′^(ab) (∂_a ∂_b Ψ^μ − Γ′^c_ab ∂_c Ψ^μ + Γ̂^μ_αβ(Ψ) ∂_a Ψ^α ∂_b Ψ^β).                        {#eq:tl5-wg-tension}

(a) If Ψ is a diffeomorphism onto an open set and G := (Ψ⁻¹)*g′, then Υ(G) ∘ Ψ = −τ(Ψ).

(b) Let ξ := dΨ(∂_v) − ∂_v on N₀⁺ and ξ′ := dΨ(∂_u) − ∂_u on N₁, vectors at the same points, as Ψ = id there. Then
ξ = ξ′ = 0 on S, dΨ = id + ξ ⊗ dv on N₀⁺ and dΨ = id + ξ′ ⊗ du on N₁, and

    τ(Ψ) = −e^(−2W) (∇̂_(e₃) ξ + (1/2) trχ̲ ξ) − Υ(g′)   on N₀⁺,
    τ(Ψ) = −e^(−2W) (∇̂_(e₄) ξ′ + (1/2) trχ ξ′) − Υ(g′)   on N₁,                                          {#eq:tl5-wg-transport}

where ∇̂_(e₃) ξ is the ĝ-covariant derivative of ξ along the integral curves of e₃ in N₀⁺, likewise for ξ′.

*Proof.* (a) For a metric G and the identity map of (𝒰′, G) to (𝒰′, ĝ), [[eq:tl5-wg-tension]] gives
τ(id)^μ = G^(ab)(Γ̂^μ_ab − Γ(G)^μ_ab) = −Υ(G)^μ. Ψ is an isometry of (𝒰, g′) onto (Ψ(𝒰), G); in a chart x′ of Ψ(𝒰)
and the chart x′ ∘ Ψ of 𝒰 the components of g′ are those of G, and those of Ψ are those of the identity, so
[[eq:tl5-wg-tension]] for Ψ at p is that for the identity at Ψ(p); τ is a vector field along the map, independent of
the charts.

(b) At S, ∂_v is tangent to N₁ and ∂_u to N₀⁺, where Ψ = id, so ξ = ξ′ = 0 there; dΨ is the identity on the tangent
spaces of N₀⁺ and N₁, which gives the forms of dΨ. Let p ∈ N₀⁺. By [[pending:lem-tl5-cip-form]] (a),
g′⁻¹ = −(e^(−2W)/2)(e₃ ⊗ e₄ + e₄ ⊗ e₃) + γ^(AB) ∂_A ⊗ ∂_B, e₄ = ∂_v, so τ(Ψ) = −e^(−2W)(∇dΨ)(e₃, e₄) +
γ^(AB)(∇dΨ)(∂_A, ∂_B), ∇dΨ being symmetric. For X tangent to N₀⁺, ∇̂_X(dΨ(Y)) is the ĝ-derivative along N₀⁺ of the
field dΨ(Y) = Y + dv(Y) ξ. By [[pending:eq-tl5-cip-connection]], ∇′_(e₃) e₄ = 2e^(2W) a̲^A ∂_A is tangent to N₀⁺, and
∇′_A ∂_B = Γ̸^C_AB ∂_C + (e^(−2W)/2)(χ̲_AB e₄ + χ_AB e₃). So

    (∇dΨ)(e₃, e₄) = ∇̂_(e₃) ξ + (∇̂_(e₃) e₄ − ∇′_(e₃) e₄),   (∇dΨ)(∂_A, ∂_B) = (∇̂_A ∂_B − ∇′_A ∂_B) − (e^(−2W)/2) χ̲_AB ξ.

The terms ∇̂_X Y − ∇′_X Y = −C(X, Y), with C = Γ(g′) − Γ̂, traced with g′⁻¹, give −Υ(g′); the rest gives the first
line of [[eq:tl5-wg-transport]]. On N₁ the same calculation with e₃ and e₄ exchanged, dΨ(e₃) = e₃ + ξ′ (b being tangent
to N₁), ∇′_(e₄) e₃ = 2e^(2W) a^A ∂_A tangent to N₁ and the e₃-component (e^(−2W)/2) χ_AB of ∇′_A ∂_B gives the second
line. ∎

**Lemma {#lem:tl5-wg-wavemap}** (A wave map to infinite order on N⁺.) Let g′ be a smooth G-invariant metric in double-null
form on a G-invariant open set 𝒰 ⊃ N⁺. There are a G-invariant open neighbourhood 𝒰₁ ⊂ 𝒰 of N⁺ and a smooth map
Ψ: 𝒰₁ → 𝒪̂ that commutes with G, equals the identity on N⁺, and is such that every partial derivative of the components
of τ(Ψ) vanishes at every point of N⁺.

*Proof.* (i) *Transport.* Let Ψ be smooth near a point of N₁ with Ψ = id on N₁, and use the same chart (u, v, y) in the
domain and in the target. Apply ∂_u^(k−1), k ≥ 1, to [[eq:tl5-wg-tension]] and restrict to N₁, where g′^(uu) = 0 and
g′^(ua) ∂_a = g′^(uv) ∂_v ([[pending:lem-tl5-cip-form]] (a)). The derivative ∂_u^(k+1)Ψ occurs only with the coefficient
g′^(uu). The terms with ∂_u^kΨ are 2g′^(uv) ∂_v ∂_u^kΨ^μ, (k − 1) ∂_u g′^(uu) ∂_u^kΨ^μ, −g′^(ab) Γ′^u_ab ∂_u^kΨ^μ and
2g′^(au) Γ̂^μ_αβ(Ψ) ∂_aΨ^α ∂_u^kΨ^β over a ≠ u, the terms with a = b = u carrying the factor g′^(uu); all others
contain only the ∂_u^jΨ with j < k and their derivatives along N₁. So, with J_k := ∂_u^kΨ on N₁,

    ∂_u^(k−1) τ(Ψ) = 2g′^(uv) ∂_v J_k + M_k J_k + R_k   on N₁,

M_k and R_k depending only on the J_j with j < k, their derivatives along N₁, and g′, ĝ and their derivatives. The
equations ∂_u^(k−1) τ(Ψ) = 0 on N₁, k ≥ 1, are linear systems of ordinary differential equations for the J_k along the
generators of N₁, with continuous coefficients smooth in y and initial values at S equal to the derivatives of the
identity in u along N₀⁺; they have unique solutions on all of N₁, smooth in (v, y). The conditions do not depend on the
charts, τ(Ψ) being a vector field along Ψ, so the solutions in overlapping charts belong to the same jets. On N₀⁺ the
same holds with ∂_v, g′^(vv) = 0, g′^(va) ∂_a = g′^(uv) e₃ and the integral curves of e₃, which start on S and fill
N₀⁺, and with initial values at S the derivatives of the identity in v along N₁.

To sum these jets we use the inclusion S³ ⊂ ℂ² = ℝ⁴ and π(w) := w/|w| for w ∈ ℝ⁴ ∖ {0}: for a map Ψ into 𝒬 let
Ψ̃ := (u ∘ Ψ, v ∘ Ψ, z ∘ Ψ), an ℝ⁶-valued function, z ∈ S³ ⊂ ℝ⁴ the S³-component, and for an ℝ⁶-valued Φ̃ with
|Φ̃_z| > 0 let π(Φ̃) := (Φ̃_u, Φ̃_v, π(Φ̃_z)), so that π(Ψ̃) = Ψ. By the chain rule, the u-jets of Ψ̃ on N₁ and those of
Ψ in charts determine each other; let 𝔍¹_k be the ℝ⁶-valued functions on N₁ corresponding to the solutions J_k, and
𝔍⁰_k those on N₀⁺ (with ∂_v). Extend the 𝔍¹_k smoothly in v beyond [1/2, v*] by [[pending:lem-tl5-cip-extend]] (a)
(applied to functions constant in u), and the 𝔍⁰_k in u beyond [−10, u⁺] likewise.

(ii) *Summation along N₁.* Let ι̃ := (u, v, z) and χ₀ ∈ C_c^∞(ℝ) with χ₀ = 1 on [−1, 1] and support in [−2, 2]. Choose
ε_k ∈ (0, 1] so small that c_k := χ₀((u + 10)/ε_k) (u + 10)^k (𝔍¹_k − ∂_u^k ι̃)(v, y)/k! has all its derivatives of
order less than k bounded by 2^(−k) on [−12, −8] × [−1/2, v* + 1] × S³, in a fixed finite atlas; each such derivative is
a sum of terms bounded by a constant times ε_k. Then Ψ̃₁ := ι̃ + Σ_(k≥1) c_k converges with all its derivatives,
Ψ̃₁ = ι̃ on N₁ and where |u + 10| ≥ 2ε₁, and ∂_u^k Ψ̃₁ = 𝔍¹_k on N₁ (near u = −10 the term c_m is a polynomial of degree
m in u + 10). Let Ψ₁ := π(Ψ̃₁) where |(Ψ̃₁)_z| ≥ 1/2, a neighbourhood of N⁺. In a chart near a point of N₁, the same
formula with the chart jets J_k gives a map Ψ_c with those jets; Ψ̃₁ − Ψ̃_c and hence Ψ₁ − Ψ_c = π(Ψ̃₁) − π(Ψ̃_c) vanish
with all derivatives on N₁. So the u-jets of Ψ₁ on N₁ are the J_k, and every partial derivative of τ(Ψ₁) vanishes at
the points of N₁: its derivatives ∂_u^(k−1) do, by (i), and so do their derivatives along N₁.

(iii) *The corner.* Let J¹_k := ∂_v^k Ψ₁ and J⁰_k the solutions of (i) on N₀⁺, in a chart near a point of S. We show by
induction on k that J¹_k − J⁰_k vanishes with all its derivatives along N₀⁺ at the points of S; for k = 0 both are the
identity. By (ii), E_k := ∂_v^(k−1) τ(Ψ₁) on N₀⁺ vanishes with all its derivatives along N₀⁺ at S. By (i),
E_k = 2g′^(uv) e₃(J¹_k) + M_k(J¹_<k) J¹_k + R_k(J¹_<k) and 0 = 2g′^(uv) e₃(J⁰_k) + M_k(J⁰_<k) J⁰_k + R_k(J⁰_<k), so
δ_k := J¹_k − J⁰_k satisfies 2g′^(uv) e₃(δ_k) + M_k(J⁰_<k) δ_k = E′_k, where E′_k is E_k minus the differences of
M_k J¹_k and of R_k between the arguments J¹_<k and J⁰_<k, which agree to infinite order at S; so E′_k vanishes with all
its derivatives along N₀⁺ at S. At S, J¹_k is the k-th derivative in v along N₁ of Ψ₁ = id, so δ_k = 0 on S. Solving the
equation for ∂_u δ_k = e₃(δ_k) − b^A ∂_A δ_k and differentiating it in u and in y shows that all derivatives of δ_k
along N₀⁺ vanish at S.

(iv) *Summation along N₀⁺.* Let D_k := 𝔍⁰_k − ∂_v^k Ψ̃₁ on N₀⁺, for k ≥ 1. By (iii) and the chain rule, D_k vanishes
with all its derivatives at u = −10; extended by 0 to u < −10 it is smooth ([[pending:lem-tl5-cip-extend]] (b)). With
ε′_k chosen as in (ii), Ψ̃ := Ψ̃₁ + Σ_(k≥1) χ₀((v − 1/2)/ε′_k) (v − 1/2)^k D_k(u, y)/k! is smooth, ∂_v^k Ψ̃ = 𝔍⁰_k on N₀⁺,
and the correction vanishes on {u ≤ −10}, so the u-jets of Ψ̃ on N₁ are those of Ψ̃₁. Let 𝒰₁ be a G-invariant open
neighbourhood of N⁺ on which |Ψ̃_z| ≥ 1/2 and Ψ := π(Ψ̃) takes values in 𝒪̂. As in (ii), the jets of Ψ on N₀⁺ and on N₁
are the solutions of (i), so every partial derivative of τ(Ψ) vanishes at the points of N⁺, and Ψ = id on N⁺.

(v) *Symmetry.* For σ ∈ G, σ*g′ = g′ and σ*ĝ = ĝ, and σ preserves N₀⁺, N₁, S and the identity; so σ ∘ Ψ ∘ σ⁻¹ satisfies
the same transport equations with the same initial values, and by uniqueness the J_k are equivariant. G acts on
ℝ⁶ = ℝ² × ℂ² linearly, commuting with π, and the sums in (ii) and (iv) and the extensions act on u and v alone; so Ψ̃₁,
the D_k, Ψ̃ and Ψ commute with G. ∎

**Theorem {#thm:tl5-wg-data}** (Data in the wave gauge exist.) Let ĝ be a background with N⁺ ⊂ 𝒪̂, g_N smooth data in the
gauge on N⁺ satisfying the constraints, (M̃, g̃, M, ι) a development of them, g′ the metric of [[lem:tl5-wg-lchart]],
and
extend W, b and γ of g′ from the two boxes of 𝒩_δ by [[pending:lem-tl5-cip-extend]] (a), glued with a partition of
unity in (u, v), so that [[pending:eq-tl5-cip-form]] defines a G-invariant metric in double-null form, again called g′,
on a G-invariant open neighbourhood 𝒰 of N⁺. Let Ψ be the map of [[lem:tl5-wg-wavemap]], ξ and ξ′ as in
[[lem:tl5-wg-tension]], and, with W, χ and χ̲ those of g′ at the points of N⁺ and the norms those of k̂,

    Y₀ := max_(N₀⁺) e^(2W) |Υ(g′)|,   K₀ := max_(N₀⁺) ((1/2) |∇̂_(e₃) k̂| + (1/2) |trχ̲|),   ξ₀ := Y₀ (u⁺ + 10) e^(K₀(u⁺ + 10)),
    Y₁ := max_(N₁) e^(2W) |Υ(g′)|,    K₁ := max_(N₁) ((1/2) |∇̂_(e₄) k̂| + (1/2) |trχ|),    ξ₁ := Y₁ (v* − 1/2) e^(K₁(v* − 1/2)).

Then |ξ| ≤ ξ₀ on N₀⁺ and |ξ′| ≤ ξ₁ on N₁. Suppose

    (X)  ξ₀ < √2 min_(N₀⁺) Ω̂   and   ξ₁ < √2 min_(N₁) Ω̂.

Then there is a G-invariant open neighbourhood 𝒰^♯ ⊂ 𝒪̂ of N⁺ on which G^♯ := (Ψ⁻¹)*g′ is a smooth G-invariant Lorentzian
metric satisfying (W1), (W2) and (W3) of [[def:tl5-wg-data]]. At the points of N⁺,

    G^♯⁻¹ = g_N⁻¹ − (e^(−2W)/2)(ξ ⊗ e₃ + e₃ ⊗ ξ)  on N₀⁺,      G^♯⁻¹ = g_N⁻¹ − (e^(−2W)/2)(ξ′ ⊗ e₄ + e₄ ⊗ ξ′)  on N₁,

so G^♯ also satisfies (W4) if

    (T)  |g_N⁻¹ − ĝ⁻¹| + e^(−2W) |e₃| ξ₀ < κ_m  on N₀⁺   and   |g_N⁻¹ − ĝ⁻¹| + e^(−2W) |e₄| ξ₁ < κ_m  on N₁,

and is then data in the wave gauge for g_N. If g′ and ĝ have the same values and first derivatives at the points of
N₀⁺, then Y₀ = 0, ξ = 0 and G^♯ = g_N on N₀⁺.

*Proof.* *The bounds.* Along an integral curve of e₃ in N₀⁺, parametrised by u from S, (d/du) k̂(ξ, ξ) =
(∇̂_(e₃) k̂)(ξ, ξ) + 2k̂(∇̂_(e₃) ξ, ξ). As Ψ is the identity on N⁺ and every derivative of τ(Ψ) vanishes there,
τ(Ψ) = 0 on N⁺, so by [[eq:tl5-wg-transport]] ∇̂_(e₃) ξ = −(1/2) trχ̲ ξ − e^(2W) Υ(g′), and f := (|ξ|² + ϵ²)^(1/2),
ϵ > 0, satisfies f′ ≤ K₀ f + Y₀ with f(−10) = ϵ. Grönwall's inequality, as in the proof of [[lem:tl5-dn-gronwall]],
gives f(u) ≤ (ϵ + Y₀(u + 10)) e^(K₀(u + 10)); let ϵ → 0. On N₁ the same with e₄, v and K₁, Y₁.

*The map.* By [[lem:tl5-wg-tension]] (b), dΨ = id + ξ ⊗ dv on N₀⁺, with determinant 1 + dv(ξ), and |dv(ξ)| ≤
|dv| |ξ| = |ξ|/(√2 Ω̂) < 1 by [[eq:tl5-wg-khat]] and (X); likewise on N₁ with du and ξ′. So dΨ is invertible at the
points of N⁺; Ψ is the identity, hence injective, on the compact set N⁺; so Ψ is a diffeomorphism of a G-invariant open
neighbourhood 𝒰₂ ⊂ 𝒰₁ of N⁺ onto an open set 𝒰^♯ := Ψ(𝒰₂) ⊂ 𝒪̂, which is G-invariant as Ψ commutes with G, and G^♯ is
a smooth G-invariant Lorentzian metric on 𝒰^♯.

*(W1)–(W3).* dΨ is the identity on vectors tangent to N⁺, so G^♯ and g′ agree on pairs of such vectors, and g′ = g_N at
the points of N⁺ ([[lem:tl5-wg-lchart]]); this is (W1). g′ is vacuum on 𝒩_δ, which contains a neighbourhood of N⁺ in
{u ≥ −10, v ≥ 1/2}, so every partial derivative of Ric(g′) vanishes at the points of N⁺, and Ric(G^♯) = (Ψ⁻¹)*Ric(g′),
with Ψ = id on N⁺, vanishes with all its derivatives there. By [[lem:tl5-wg-tension]] (a), Υ(G^♯) = −τ(Ψ) ∘ Ψ⁻¹ vanishes
with all its derivatives at N⁺, and then so does Ric^W(G^♯), which differs from Ric(G^♯) by terms linear in Υ(G^♯) and
its first derivatives; this is (W2). Ψ is an isometry of g′ onto G^♯ that is the identity on N⁺, so it maps the field
∂_v along N₁ and the field e₃ along N₀⁺ to themselves, and ∇^♯_(∂_v) ∂_v = dΨ(∇′_(∂_v) ∂_v) = 2∂_vW ∂_v along N₁ and
∇^♯_(e₃) e₃ = 2e₃(W) e₃ along N₀⁺, by [[pending:eq-tl5-cip-connection]] for g′, whose W is that of g_N; at S,
G^♯(∂_u, ∂_v) = g′(∂_u, ∂_v) = g_N(∂_u, ∂_v), and G^♯(∇^♯_X ∂_v, e₃) = g′(∇′_X ∂_v, e₃), which by
[[pending:eq-tl5-cip-connection]] for g′ is the right side of (c) of [[pending:def-tl5-cip-development]]; this is (W3).

*(W4).* At p ∈ N₀⁺, G^♯⁻¹(ω, ω′) = g′⁻¹(ω ∘ dΨ, ω′ ∘ dΨ) with ω ∘ dΨ = ω + ω(ξ) dv, and g′⁻¹(dv, dv) = 0 and
g′⁻¹(dv) = −(e^(−2W)/2) e₃ by [[pending:lem-tl5-cip-form]] (a); this gives the formula on N₀⁺, and likewise on N₁ with
g′⁻¹(du) = −(e^(−2W)/2) e₄. As |ξ ⊗ e₃ + e₃ ⊗ ξ| ≤ 2|ξ| |e₃|, (T) gives |G^♯⁻¹ − ĝ⁻¹| < κ_m on N⁺.

If g′ and ĝ have the same 1-jet at the points of N₀⁺, then Υ(g′) = g′^(ab) C_ab = 0 there, so Y₀ = 0, ξ = 0 by the
bound, and G^♯⁻¹ = g_N⁻¹ on N₀⁺. ∎

**Corollary {#cor:tl5-wg-data-first-stage}** (The first stage.) Fix a seed, u* < u⁺ < u₀ with u₀ as in [[lem:tl5-seed]]
(a), and v* ∈ (1/2, 7/2], and let g_N be the data of the first stage of [[pending:cor-tl5-cip-staged]] (a), with u⁺ in
place of u*: the seed on N₀⁺ and the data of [[def:tl5-problem]] on N₁. They are smooth data in the gauge on N⁺
satisfying the constraints, so they have a development ([[pending:development-exists]]). For every background ĝ with
N⁺ ⊂ 𝒪̂ for which (X) and (T) of [[thm:tl5-wg-data]] hold, G^♯ of that theorem is data in the wave gauge for g_N, and
[[thm:tl5-wg]] applies.

*Proof.* [[pending:cor-tl5-cip-staged]] (a) with u⁺ ∈ (−10, u₀) in place of u* gives the first sentence, and
[[thm:tl5-wg-data]] the rest. ∎

