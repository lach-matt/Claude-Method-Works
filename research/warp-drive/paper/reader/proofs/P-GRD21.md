### The forms of the leaves over the sphere {#sec:tl5-hfchi}

This section makes one change, at level four and at the levels N ≥ 6, in the Sobolev inequalities of the faces through
which the steps of zeroth and first order bound Ψ_B(p) and D̂Ψ_B(p). In [[lem:tl5-hfj-forms]] the numbers α, β and ρ of
the form h₀ may depend on v along the curves γ_ω, but on each leaf they are constant, so that the form there is one of
[[lem:tl5-hft-leaf]], which the inequality of [[lem:tl5-hfd-leaf]] on the leaf of p needs; at the other points of the
face the form enters only through the comparison |·|₀ ≤ 𝔳₀^r |·| and through its derivative along the curves. We let α,
β and ρ be functions on the face, so that the form varies over the sphere of each leaf as well. On the leaf of p a fixed
form of [[lem:tl5-hft-leaf]] and the map M that multiplies the slots of a tensor along du, along dv and along S³ by the
ratios of its numbers to α, β and ρ give |MA|₀ = |A|_h, h being the varying form; the rotations act on MA through the
derivatives of log α, log β and log ρ along them, and these terms are bounded against the words of the next shorter
length, which carry the weights 𝔶₀ and 𝔶₁. So [[eq:tl5-hfd-leaf]] for MA gives the inequality for A in the varying form
with C_(E,r)^χ(𝔶) in place of C_(E,0)(𝔶), C_(E,r)^χ(𝔶)/C_(E,0)(𝔶) − 1 being the largest over the leaf of (r² ℓ_ω²
(𝔶₁/𝔶₀ + 4/𝔶₁) + (r ℓ_(ωω) + r² ℓ_ω²)²/𝔶₀)^(1/2), where ℓ_ω and ℓ_(ωω) measure the first and second derivatives of log
α, log β and log ρ along the rotations ([[lem:tl5-hfchi-leaf]]); with the weights 𝔶₀ = μ⁻² and 𝔶₁ = μ⁻¹, the largest
that [[def:tl5-hfp-constants]] allows, it is the largest over the leaf of (5μ r² ℓ_ω² + μ² (r ℓ_(ωω) + r² ℓ_ω²)²)^(1/2).
Along the curves the derivative of the form costs 2r ℓ_γ |B|₀², as in [[lem:tl5-hfj-forms]], ℓ_γ now being a function on
the face ([[lem:tl5-hfchi-face]]). So the factor 𝔴₀(p)^(2r) sup 𝔳₀^(2r) is formed with the form of each point, and
compares the metric at each point with the form of that point, which may be fitted to it, in place of one form on each
leaf; and a factor λ² of the form on the leaf of p, λ ≥ 1 with λ = 1 at p, is a weight λ^(−2r) over that leaf, at the
cost of the derivatives of log λ in C_(E,r)^χ(𝔶). The change enters every first-order constant, among them C₁^(υ,j)(ΓB)
and the constant of one word, the parts with ϱ and η₀ of the steps and the zeroth-order constants, so 𝔨_rec^j at level
four, 𝔐_j^(m) at the levels N ≥ 6 and C_P^(0,j) at both, and through them both 𝔰_* and the closing condition
([[lem:tl5-hfchi-steps]], [[def:tl5-hfchi-constants]], [[thm:tl5-hfchi4]], [[thm:tl5-hfchi]]). The closing conditions
are [[eq:tl5-hfchi-closing4]] and [[eq:tl5-hfchi-closing]]; with forms that are constant on each leaf every new constant
equals the one it replaces, and the earlier closing conditions remain valid. The notation is that of [[sec:tl5-hfj]].

**Lemma {#lem:tl5-hfchi-leaf}** (The Sobolev inequality on a leaf with a form that varies over the sphere.) Let 𝔶₀, 𝔶₁ >
0, 𝔶₂ := 1 and C_(E,0)(𝔶) be as in [[lem:tl5-hfd-leaf]], let α, β and ρ be positive C² functions on a leaf S_(u,v), and
let |·|_h be the norm that h := α² du² + β² dv² + ρ² γ₀, formed with the values of α, β and ρ at each point, induces on
the tensors there. With the sums over the six rotations K and over the 36 ordered pairs (K, K′) of rotations, put

    ℓ_ω := (Σ_K ((K log α)² + (K log β)² + (K log ρ)²))^(1/2),
    ℓ_(ωω) := (Σ_(K,K′) ((K K′ log α)² + (K K′ log β)² + (K K′ log ρ)²))^(1/2),

functions on the leaf, and for r ≥ 0

    C_(E,r)^χ(𝔶) := C_(E,0)(𝔶) (1 + sup_(S_(u,v)) (r² ℓ_ω² (𝔶₁/𝔶₀ + 4/𝔶₁) + (r ℓ_(ωω) + r² ℓ_ω²)²/𝔶₀)^(1/2)).

Then for every C² covariant tensor field A of rank r on S_(u,v) and every ω ∈ S³, with the sum over the words J of
length at most two in the six rotations,

    |A(ω)|_h² ≤ C_(E,r)^χ(𝔶)² Σ_(|J|≤2) 𝔶_(|J|) ∫_(S³) |ℒ^J A|_h² dω.                               {#eq:tl5-hfchi-leaf}

If α, β and ρ are constant, C_(E,r)^χ(𝔶) = C_(E,0)(𝔶) and [[eq:tl5-hfchi-leaf]] is [[eq:tl5-hfd-leaf]].

*Proof.* Fix numbers α₀, β₀, ρ₀ > 0, let h₀ := α₀² du² + β₀² dv² + ρ₀² γ₀, a form of [[lem:tl5-hft-leaf]], and let |·|₀
be its norm. At each point the covectors are the sum of the line of du, the line of dv and the covectors that vanish on
∂_u and ∂_v; these three spaces are orthogonal for h and for h₀, and on them |·|_h is α₀/α, β₀/β and ρ₀/ρ times |·|₀.
Write ξ_u := α, ξ_v := β, ξ_s := ρ, and ξ⁰_u, ξ⁰_v, ξ⁰_s for α₀, β₀, ρ₀. For t = (t₁, …, t_r) with entries in {u, v, s}
let E_t be the space spanned by the θ₁ ⊗ ⋯ ⊗ θ_r with θ_i in the first, the second or the third of these spaces as t_i
is u, v or s. The covariant r-tensors at the point are the sum of the E_t, which are orthogonal for both forms, and on
E_t, |·|_h = ψ_t |·|₀ with ψ_t := Π_(i=1)^r ξ⁰_(t_i)/ξ_(t_i). Let M multiply the component A_t of A in E_t by ψ_t;
then |MB|₀ = |B|_h for every tensor B at every point, and M is C², as α, β and ρ are. The rotations are tangent to S³
and commute with ∂_u and ∂_v, so ℒ_K du = ℒ_K dv = 0 and ℒ_K maps covectors that vanish on ∂_u and ∂_v to such
covectors; hence ℒ_K maps the sections of each E_t to sections of E_t, and (ℒ_K A)_t = ℒ_K(A_t). Let Ξ_K multiply A_t by
K log ψ_t = −Σ_i K log ξ_(t_i), and Ξ_(KK′) multiply A_t by K K′ log ψ_t + (K log ψ_t)(K′ log ψ_t). Then ℒ_K(MA) = M(ℒ_K
A + Ξ_K A); applied to ℒ_(K′) A + Ξ_(K′) A, as ℒ_K(Ξ_(K′) A) is Ξ_(K′) ℒ_K A plus the multiplication of each A_t by K K′
log ψ_t, and Ξ_K Ξ_(K′) multiplies A_t by (K log ψ_t)(K′ log ψ_t), it gives

    ℒ_K ℒ_(K′)(MA) = M (ℒ_K ℒ_(K′) A + Ξ_K ℒ_(K′) A + Ξ_(K′) ℒ_K A + Ξ_(KK′) A).

Let ℓ_K and ℓ_(KK′) be the largest of |K log ξ| and of |K K′ log ξ| over ξ ∈ {α, β, ρ}. Then |K log ψ_t| ≤ r ℓ_K and |K
K′ log ψ_t| ≤ r ℓ_(KK′), so, the E_t being orthogonal for h, |Ξ_K B|_h ≤ r ℓ_K |B|_h and |Ξ_(KK′) B|_h ≤ (r ℓ_(KK′) + r²
ℓ_K ℓ_(K′)) |B|_h for every tensor B at the point; and Σ_K ℓ_K² ≤ ℓ_ω², Σ_(K,K′) ℓ_(KK′)² ≤ ℓ_(ωω)² and Σ_(K,K′) ℓ_K²
ℓ_(K′)² = (Σ_K ℓ_K²)² ≤ ℓ_ω⁴. At a point put Θ₀ := |A|_h, Θ₁ := (Σ_K |ℒ_K A|_h²)^(1/2) and Θ₂ := (Σ_(K,K′) |ℒ_K ℒ_(K′)
A|_h²)^(1/2). As |ℒ_K(MA)|₀ = |ℒ_K A + Ξ_K A|_h, Minkowski's inequality over K and over the pairs gives
(Σ_K |ℒ_K(MA)|₀²)^(1/2) ≤ Θ₁ + r ℓ_ω Θ₀ and (Σ_(K,K′) |ℒ_K ℒ_(K′)(MA)|₀²)^(1/2) ≤ Θ₂ + 2r ℓ_ω Θ₁ + (r ℓ_(ωω) + r² ℓ_ω²)
Θ₀, as (Σ_(K,K′) ℓ_K² |ℒ_(K′) A|_h²)^(1/2) ≤ ℓ_ω Θ₁. So at the point the three parts of Σ_(|J|≤2) 𝔶_(|J|) |ℒ^J(MA)|₀²,
those of the words of lengths zero, one and two, are at most the squares of the entries of y + y′, and the sum is at
most |y + y′|², with the vectors y := (𝔶₀^(1/2) Θ₀, 𝔶₁^(1/2) Θ₁, Θ₂) and y′ := (0, r ℓ_ω (𝔶₁/𝔶₀)^(1/2) y₀, 2r ℓ_ω
𝔶₁^(−1/2) y₁ + (r ℓ_(ωω) + r² ℓ_ω²) 𝔶₀^(−1/2) y₀) of ℝ³, y₀, y₁, y₂ being the entries of y. By the Cauchy–Schwarz
inequality in the third entry, |y′|² ≤ (r² ℓ_ω² 𝔶₁/𝔶₀ + 4r² ℓ_ω²/𝔶₁ + (r ℓ_(ωω) + r² ℓ_ω²)²/𝔶₀) |y|², so |y + y′|
≤ |y| + |y′| ≤ (C_(E,r)^χ(𝔶)/C_(E,0)(𝔶)) |y|, and |y|² = Σ_(|J|≤2) 𝔶_(|J|) |ℒ^J A|_h². As MA is a C² covariant tensor
field of rank r on S_(u,v), [[eq:tl5-hfd-leaf]] for MA, with |MA(ω)|₀ = |A(ω)|_h, and the integral of the last bound
over S³ give [[eq:tl5-hfchi-leaf]]. If α, β and ρ are constant, ℓ_ω = ℓ_(ωω) = 0. ∎

**Lemma {#lem:tl5-hfchi-face}** (The transport along the curves with forms over the faces.) Let 𝔲, p, a, b, S_a, the
curves γ_ω, ∂_γ, v_p, the weights 𝔶 and C_(E,0)(𝔶) be as in [[lem:tl5-hfj-forms]], and let α, β and ρ be positive
continuous functions on Σ₁(a, b) whose derivatives ∂_v α, ∂_v β and ∂_v ρ along the curves, the derivatives in v at
fixed ω of their values at γ_ω(v), are continuous on Σ₁(a, b), and which are C² on the leaf of p. At each point of Σ₁(a,
b) let h₀ := α² du² + β² dv² + ρ² γ₀, formed with the values of α, β and ρ there, let |·|₀, 𝔳₀ and 𝔴₀ be the norm and
the numbers of [[lem:tl5-hft-face]] formed with it there, and put ℓ_γ := max(0, −∂_v log α, −∂_v log β, −∂_v log ρ), a
continuous function on Σ₁(a, b); let C_(E,r)^χ(𝔶)(p) be C_(E,r)^χ(𝔶) of [[lem:tl5-hfchi-leaf]] formed with α, β and ρ on
the leaf of p.

(a) For every tensor field A of rank r on Q(a, b) of the regularity of [[lem:tl5-hf-sobolev]], [[eq:tl5-hfe-face]] holds
with C_(E,r)^χ(𝔶)(p)² in place of C_(E,0)(𝔶)², with these 𝔳₀ and 𝔴₀, 𝔴₀(p) and 𝔳₀ on S_a being those of the forms at p
and at the points of S_a, and with (𝔲 + 2r |D̂∂_γ| + 2r ℓ_γ) |ℒ^J A|² + 𝔲⁻¹ |∂_γ|² |D̂ℒ^J A|² in place of (𝔲 + 2r²
𝔲⁻¹ |D̂∂_γ|²) |ℒ^J A|² + 2𝔲⁻¹ |∂_γ|² |D̂ℒ^J A|².

(b) For every symmetric 2-tensor field A as in [[lem:tl5-hf-sobolev]], [[eq:tl5-hfa-face]] holds with C_(E,2)^χ(𝔶)(p)²
in place of C_(E,0)(𝔶)², with these 𝔳₀ and 𝔴₀, taken as in (a), and with 𝔲 + 4|D̂∂_γ| + 4ℓ_γ in place of 𝔲 + 4|D̂∂_γ|.

If α, β and ρ depend on v alone, C_(E,r)^χ(𝔶)(p) = C_(E,0)(𝔶) and (a) and (b) are (a) and (b) of [[lem:tl5-hfj-forms]].

*Proof.* (a) Let B := ℒ^J A and g_J(v) := ∫_(S³) |B|₀²(γ_ω(v)) dω, the norm at each point being that of its form. On the
leaf of p, [[lem:tl5-hfchi-leaf]] with α, β and ρ of that leaf and with the weights 𝔶_(|J|), and |A| ≤ 𝔴₀^r |A|₀ at p
([[lem:tl5-hft-face]]), give |A(p)|² ≤ 𝔴₀(p)^(2r) C_(E,r)^χ(𝔶)(p)² Σ_(|J|≤2) 𝔶_(|J|) g_J(v_p), in place of the bound
through [[eq:tl5-hfd-leaf]] in the proof of [[lem:tl5-hfj-forms]] (a). With V and ξ := (α, β, ρ, ρ, ρ) as in that proof,
ξ now being a function of v and ω, the fields e_k := V_k/ξ_k are orthonormal for the form at each point, and along γ_ω,
on which ω is fixed and ∂_γ v = 1, the two displays of that proof hold with ∂_v ξ in place of ξ′. As −∂_v ξ_k/ξ_k ≤ ℓ_γ
for every k, the last term there is at most 2r ℓ_γ |B|₀² ≤ 2r ℓ_γ 𝔳₀^(2r) |B|², and the first is bounded as there. The
function g_J is C¹ on [1/2, v_p], with g_J′(v) = ∫_(S³) (d/dv) |B|₀² dω, as B is C¹ and α, β, ρ and their derivatives
along the curves are continuous on the compact face; the rest of that proof holds as written. (b) As in (a) with r = 2,
and with |ℒ_(∂_γ)B| ≤ |D̂_(∂_γ)B| + 2|D̂∂_γ| |B| in place of the bound through |D̂B|, as in the proof of
[[lem:tl5-hfj-forms]] (b). If α, β and ρ depend on v alone, ℓ_ω = ℓ_(ωω) = 0 on the leaf of p, so C_(E,r)^χ(𝔶)(p) =
C_(E,0)(𝔶), and the forms are those of [[lem:tl5-hfj-forms]]. ∎

**Lemma {#lem:tl5-hfchi-steps}** (The steps with the forms over the faces.) In the settings of [[lem:tl5-hfa-c1]] and
[[lem:tl5-hfa-zero]], let two families of forms as in [[lem:tl5-hfchi-face]] be given for each face Σ₁(a, b), one for
the steps of first order and one for those of zeroth order, and let 𝔳₀, 𝔴₀, ℓ_γ and the C_(E,r)^χ(·)(p) be formed with
each. Let C₁^χ[𝔩_D, 𝔩_J] and C_(1,ϱ)^χ be C₁^j[𝔩_D, 𝔩_J] and C_(1,ϱ)^j of [[lem:tl5-hfj-face]] (b) formed with the 𝔳₀,
𝔴₀ and ℓ_γ of the first family and with C_(E,3)^χ(𝔶)(p) in place of C_(E,0)(𝔶), and let C_S^χ, C_S^(f,χ) and C_S^(h,χ)
be C_S^j, C_S^(f,j) and C_S^(h,j) of that lemma formed with the 𝔳₀, 𝔴₀ and ℓ_γ of the second family and with
C_(E,2)^χ(𝔶)(p) and C_(E,2)^χ(𝔶^h)(p) in place of C_(E,0)(𝔶) and C_(E,0)(𝔶^h). Let C₁^χ(𝔚), C₁^χ, C₁^(Γ,χ), C₁^(υ,χ)(ΓB)
and C₁^(υ,χ) be formed from C₁^χ[·] as C₁^a(𝔚), C₁^a, C₁^(Γ,a), C₁^(υ,a)(ΓB) and C₁^(υ,a) are formed from C₁^a[·] in
[[lem:tl5-hfa-c1]], and let the parts with η₀ of the steps, C_(0,0)^h among them, be formed as in [[lem:tl5-hfj-face]]
(b), with the 𝔳₀ and 𝔴₀ of the family of the step and with C_(E,r)^χ(𝔶′)(p) in place of C_(E,0)(𝔶′), r and 𝔶′ being the
rank and the weights of the step. Then (a) of [[lem:tl5-hfa-c1]] holds with C₁^χ[𝔩_D, 𝔩_J] in place of C₁^a[𝔩_D, 𝔩_J],
with C_(E,3)^χ(𝔶)(p) in place of C_(E,0)(𝔶) in its last term and with the 𝔳₀ and 𝔴₀ of the first family in V and S, and
(b) of that lemma and the conclusions of [[lem:tl5-hfa-zero]] hold with the constants of this lemma in place of those
with index a. If the forms of both families depend on v alone along the curves, each of these constants is the one with
index j formed with the same families in [[lem:tl5-hfj-face]] (b).

*Proof.* The proof of [[lem:tl5-hfj-face]] (b) applies [[lem:tl5-hfj-forms]] (a) with the first family to each field in
the proof of [[lem:tl5-hfa-c1]] (a), and [[lem:tl5-hfj-forms]] (b) with the second family to each Ψ_B in the proof of
[[lem:tl5-hfa-zero]], and it uses of the forms only these inequalities and that 𝔳₀ and ℓ_γ are continuous on the face.
Use (a) and (b) of [[lem:tl5-hfchi-face]] in their place. They are the same inequalities, except that C_(E,r)^χ(𝔶′)(p)²
stands in place of C_(E,0)(𝔶′)², a factor of the whole of their right sides, and 𝔳₀ and ℓ_γ are again continuous on the
face. So those proofs hold as written with C_(E,3)^χ(𝔶)(p), C_(E,2)^χ(𝔶)(p) and, for the word h, C_(E,2)^χ(𝔶^h)(p) in
place of C_(E,0)(𝔶) and C_(E,0)(𝔶^h) wherever these stand, which gives the constants of this lemma and the parts with η₀
so formed. If the forms of both families depend on v alone, C_(E,r)^χ(𝔶′)(p) = C_(E,0)(𝔶′) for every rank and all
weights by [[lem:tl5-hfchi-face]], and the forms are those of [[lem:tl5-hfj-forms]]; so each constant is the one with
index j formed with the same families. ∎

**Definition {#def:tl5-hfchi-constants}** (The constants with index χ.) Let N = 4 or N ≥ 6, let υ, 𝔲₀, 𝔲₁, 𝔫, the
setting and the constants with index j be as in [[def:tl5-hfj-constants]], and let two families of forms over each face
be given, as in [[lem:tl5-hfchi-steps]]. The constants with index χ are the constants with index j formed with C₁^χ(𝔚),
C₁^χ, C₁^(Γ,χ), C_(1,ϱ)^χ, C₁^(υ,χ)(ΓB), C₁^(υ,χ), C_S^χ, C_S^(f,χ) and C_S^(h,χ) of [[lem:tl5-hfchi-steps]] in place of
C₁^j(𝔚), C₁^j, C₁^(Γ,j), C_(1,ϱ)^j, C₁^(υ,j)(ΓB), C₁^(υ,j), C_S^j, C_S^(f,j) and C_S^(h,j), with the parts with η₀ of
the steps formed as there, wherever these enter, and in every constant formed from these: for N = 4 among them 𝔨_rec^j,
𝔨_rec^(ϱ,j), 𝔨_rec^(0,j), C_P^(0,j), C_P^v, C_(P,ϱ)^v, 𝔎, 𝔎^D, S_F, 𝔯 and 𝔰_*, and for N ≥ 6 the 𝔨_rec^j(B) and 𝔐_j^(m)
with their 𝔐_p^(m), C_P^(0,j), C_(∞,μ)^(m), C_P^♮, 𝔎, 𝔎^D, S_F, 𝔯 and 𝔰_*. Let 𝔨_rec^χ, 𝔨_rec^(ϱ,χ), 𝔨_rec^(0,χ),
𝔨_rec^χ(B), 𝔐_χ^(m) and C_P^(0,χ) = max(𝔤₁ C_S^(h,χ), C_S^(f,χ)) be 𝔨_rec^j, 𝔨_rec^(ϱ,j), 𝔨_rec^(0,j), 𝔨_rec^j(B),
𝔐_j^(m) and C_P^(0,j) so formed, let S_F^χ, S_M^χ, ε_M^χ and 𝔯^χ be S_F^j, S_M^j, ε_M^j and 𝔯^j formed with them, let
ε^χ be ε^j so formed, and put

    η_χ := 1 − max(ϑ₁, ϑ₂) − 𝔯^χ,      A_χ := η_χ^(−1/2) δ_w + η_χ⁻¹ (ε^χ + ε_M^χ),      B_χ := η_χ⁻¹ (S_F^χ + S_M^χ).

For a number 𝔜 ≥ 0 let 𝔰_*^χ[𝔜] be 𝔰_*^j[𝔜] formed with the constants with index χ, and, when 4A_χ B_χ < 1, put

    Y_χ := 2A_χ/(1 + (1 − 4A_χ B_χ)^(1/2)),      𝔰_*^χ := 𝔰_*^χ[Y_χ].                          {#eq:tl5-hfchi-constants}

**Theorem {#thm:tl5-hfchi4}** (Level four, with the forms over the faces.) Let N = 4. In the setting of
[[thm:tl5-hfj4]], with route (𝔰), a continuous function υ > 0 on D̄, positive continuous functions 𝔲₀ and 𝔲₁ on D̄, two
families of forms over each face as in [[lem:tl5-hfchi-steps]], a continuous function 𝔫 on D̄ with values in [0, 1] and
the constants with index χ of [[def:tl5-hfchi-constants]], suppose: (a) η₀ < 𝔰₁^v; (b) the rates (1 − ϑ₁) a_o, (1 − ϑ₂)
a_i are admissible for (𝔅_N, E_o^N, E_i^N); (c) η_χ > 0, the closing condition

    4 A_χ B_χ = 4 η_χ^(−3/2) (δ_w + η_χ^(−1/2) (ε^χ + ε_M^χ)) (S_F^χ + S_M^χ) < 1,              {#eq:tl5-hfchi-closing4}

and 𝔰_*^χ < 𝔰₁^v. Then there is a solution g of the reduced problem on D^κ with Y_σ(g) ≤ Y_χ for every σ ∈ [1/2, v*],
and the other conclusions of [[thm:tl5-hf4]] hold with 𝔰_*^χ in place of 𝔰_*. If the forms of both families depend on v
alone along the curves and the constants with index j are formed with them and with the same υ, 𝔲₀, 𝔲₁ and 𝔫, each
constant with index χ equals the one with index j it replaces, ε^χ = ε^j, η_χ = η_j, A_χ = A_j, B_χ = B_j, Y_χ = Y_j and
𝔰_*^χ = 𝔰_*^j; so the hypotheses of [[thm:tl5-hfj4]] with those families are these.

*Proof.* The proof of [[thm:tl5-hfj4]] applies with the constants with index χ, ε^χ, 𝔯^χ, η_χ, A_χ, B_χ, Y_χ, 𝔰_*^χ[𝔜]
and [[eq:tl5-hfchi-closing4]] in place of those with index j, with one change, in the steps of zeroth and first order.
By [[lem:tl5-hfchi-steps]] these steps give their bounds of Ψ_B(p), of h(p), of D̂Ψ_B(p) and of the families with C_S^χ,
C_S^(f,χ), C_S^(h,χ), C₁^χ, C₁^χ(𝔚) and C_(1,ϱ)^χ in place of C_S^j, C_S^(f,j), C_S^(h,j), C₁^j, C₁^j(𝔚) and C_(1,ϱ)^j,
with their parts with η₀ formed as there, and [[eq:tl5-hfr-fam]] holds with C₁^(υ,χ)(ΓB) and C_(1,ϱ)^χ. The bounds at a
point and on the faces that are formed from these steps, the bound of 𝔰_P at a point among them, are formed in the same
way for all values of their constants, as in the proof of [[thm:tl5-hfj4]]; so they hold with the constants with index
χ, and 𝔰_P is bounded with 𝔨_rec^χ, 𝔨_rec^(ϱ,χ) and 𝔨_rec^(0,χ). The conversion in the bulk is that of the proof of
[[thm:tl5-hfj4]], through [[lem:tl5-hfj-conv]], and S_F^χ and 𝔯^χ are formed with it. For the last claim, the forms are
then families as in [[lem:tl5-hfj-face]] (b), so by [[lem:tl5-hfchi-steps]] each replaced constant equals the one with
index j it replaces, and every other constant with index χ is formed from these as its counterpart with index j is
formed from those. ∎

**Theorem {#thm:tl5-hfchi}** (The levels N ≥ 6, with the forms over the faces.) Let N ≥ 6. In the setting of
[[thm:tl5-hfj]], with either route of [[eq:tl5-hff-routes]], a continuous function υ on D̄ with values in [1/7, 7],
positive continuous functions 𝔲₀ and 𝔲₁ on D̄, two families of forms over each face as in [[lem:tl5-hfchi-steps]], a
continuous function 𝔫 on D̄ with values in [0, 1] and the constants with index χ of [[def:tl5-hfchi-constants]],
suppose: (a) η₀ < 𝔰₁^v; (b) the rates (1 − ϑ₁) a_o, (1 − ϑ₂) a_i are admissible for (𝔅_N, E_o^N, E_i^N); (c) η_χ > 0,
the closing condition

    4 A_χ B_χ = 4 η_χ^(−3/2) (δ_w + η_χ^(−1/2) ε^χ) S_F^χ < 1,                                   {#eq:tl5-hfchi-closing}

and 𝔰_*^χ < 𝔰₁^v. Then there is a solution g of the reduced problem on D^κ with Y_σ(g) ≤ Y_χ for every σ ∈ [1/2, v*],
and the other conclusions of [[thm:tl5-hf]] hold with 𝔰_*^χ in place of 𝔰_*. If the forms of both families depend on v
alone along the curves and the constants with index j are formed with them and with the same υ, 𝔲₀, 𝔲₁ and 𝔫, each
constant with index χ equals the one with index j it replaces, ε^χ = ε^j, η_χ = η_j, A_χ = A_j, B_χ = B_j, Y_χ = Y_j and
𝔰_*^χ = 𝔰_*^j; so the hypotheses of [[thm:tl5-hfj]] with those families are these.

*Proof.* The proof of [[thm:tl5-hfj]] with the chosen route applies with the constants with index χ, ε^χ, 𝔯^χ, η_χ, A_χ,
B_χ, Y_χ, 𝔰_*^χ[𝔜] and [[eq:tl5-hfchi-closing]] in place of those with index j, S_M and ε_M being 0 at N ≥ 6, with one
change: the steps of zeroth and first order give their bounds with the constants with index χ, by
[[lem:tl5-hfchi-steps]], and the bounds formed from them hold with the constants with index χ, as in the proof of
[[thm:tl5-hfchi4]]; route (𝔯) takes C_P^(0,χ) in 𝔯_ϱ^f, through the bound of 𝔰_P⁰. At each point p at which a bound of
𝔰_g^(m), 0 ≤ m ≤ N − 4, or of 𝔰 is formed, [[lem:tl5-hfr-low]] applies with υ = υ(p) as in the proof of [[thm:tl5-hfj]]:
its leading term by [[eq:tl5-hfr-fam]] with C₁^(υ,χ)(ΓB) and C_(1,ϱ)^χ, the jets μ^((|B|+4)/2) |D̂Ψ_B| and
μ^((|B|+4)/2) |Ψ_B| with C₁^χ({B}), C_S^(f,χ) and C_S^(h,χ), and the couplings through L_g with 𝔐_p^(m) formed with
C_S^(h,χ), C_S^(f,χ) and the C₁^χ(𝔚_b); so the step holds with 𝔐_χ^(m) in place of 𝔐_j^(m), its parts with ϱ and η₀
being formed as in the proof of [[thm:tl5-hfj]]. The conversion in the bulk is that of the proof of [[thm:tl5-hfj]],
through [[lem:tl5-hfj-conv]]. The bounds at a point of 𝔰_g^(m) and of 𝔰 are formed in the same way for all values of
their constants; so the proof holds with the constants with index χ. The last claim follows as in the proof of
[[thm:tl5-hfchi4]], with C₁^(υ,χ)(ΓB) = C₁^(υ,j)(ΓB) for every B. ∎

**Remark {#rem:tl5-hfchi-what}** (What changes.) In [[lem:tl5-hfj-forms]] the form of each leaf is one of
[[lem:tl5-hft-leaf]], its numbers constant on the leaf, and the factor 𝔴₀(p)^(2r) sup 𝔳₀^(2r) compares, through one form
on each leaf, the metric at p with that at every point of the face. Only the inequality on the leaf of p uses that the
form is preserved by the rotations; at the other points the form enters through the comparison |·|₀ ≤ 𝔳₀^r |·| and
through its derivative along the curves, which [[lem:tl5-hfj-forms]] and [[lem:tl5-hfchi-face]] bound at each point.
[[lem:tl5-hfchi-leaf]] removes that use: the inequality on the leaf of p holds for a form that varies over the leaf,
with C_(E,r)^χ(𝔶) in place of C_(E,0)(𝔶), so that the form may be fitted to the metric at each point of the face; then
𝔴₀(p) 𝔳₀(p) is the condition number at p of the metric against the form of p, and no form gives less at p than the least
condition number there against the forms α² du² + β² dv² + ρ² γ₀. The cost is small where 𝔶₀ and 𝔶₁ are large, as the
derivatives of the form along the rotations are bounded against the words of the next shorter length, whose weights are
𝔶₀ and 𝔶₁ against 𝔶₁ and 1: at the weights 𝔶₀ = μ⁻² and 𝔶₁ = μ⁻¹, the largest that [[def:tl5-hfp-constants]] allows,
C_(E,r)^χ(𝔶)/C_(E,0)(𝔶) − 1 is the largest over the leaf of p of (5μ r² ℓ_ω² + μ² (r ℓ_(ωω) + r² ℓ_ω²)²)^(1/2). A factor
λ² of the form on the leaf of p, λ ≥ 1 with λ = 1 at p, divides 𝔳₀^(2r) by λ^(2r) at the points of that leaf and leaves
𝔴₀(p) unchanged; with the weight along the curves of [[rem:tl5-hfj-what]] it weights the supremum over the face towards
p over the sphere as well as along the curves, at the cost of the derivatives of log λ in C_(E,r)^χ(𝔶) and in ℓ_γ. The
supremum over the face still contains p, so no family gives a constant with a supremum over the face below the one
formed with the value at p alone of the function under the supremum, with the form of p, ℓ_γ = 0 and C_(E,0)(𝔶) in place
of C_(E,r)^χ(𝔶)(p). Forms constant on each leaf give the constants with index j. The weights 𝔲₀, 𝔲₁, 𝔲_M, 𝔶₀, 𝔶₁ and
𝔶₀^h, the recovery with its constants, the conversion of [[lem:tl5-hfj-conv]] with 𝔫, 𝔣₀ and 𝔣₁, the products with no
factor at a point at level four, where [[lem:tl5-hfe-face]] (c) is kept with its forms, the routes, the thresholds 𝔰₀
and 𝔰₁^v and the rates are unchanged. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the hypotheses of [[thm:tl5-hfchi4]]
and [[thm:tl5-hfchi]] are established in this paper for no background at 10 l5.

### Placement

This part, the comparison and the crosswalk rows below are instructions and notes for merging; they are not chapter text.
Old texts are quoted exactly from chapters/87-ten-l5.md at HEAD cbceb504, where sec:tl5-hfj is merged (Section 57.35,
the chapter 9,163 lines, md5 431c1a7b). Line numbers serve only to find the place.

*1. Where the section goes.* The section above, from its heading (label sec:tl5-hfchi) through the last line of
[[rem:tl5-hfchi-what]], is inserted at the end of [[ch:ten-l5]], after the last line of [[rem:tl5-hfj-what]] (line 9164,
as changed by item 2), with one blank line before it, as a sibling "###" section. No number already printed changes.

*2. The last sentence of [[rem:tl5-hfj-what]] (lines 9162–9163).* Old:

the thresholds 𝔰₀ and 𝔰₁^v and the rates are unchanged. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the hypotheses of
[[thm:tl5-hfj4]] and [[thm:tl5-hfj]] are established in this paper for no background at 10 l5.

New (one line added, of 108 characters; the two old lines are unchanged):

the thresholds 𝔰₀ and 𝔰₁^v and the rates are unchanged. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the hypotheses of
[[thm:tl5-hfj4]] and [[thm:tl5-hfj]] are established in this paper for no background at 10 l5.
[[sec:tl5-hfchi]] lets the forms of the leaves vary over the sphere ([[thm:tl5-hfchi4]], [[thm:tl5-hfchi]]).

*3. Nothing else changes.* No earlier text is edited: the sites listed in the Comparison keep their texts, and the new
constants are defined in lem:tl5-hfchi-leaf, lem:tl5-hfchi-face, lem:tl5-hfchi-steps and def:tl5-hfchi-constants by
reference to them.

### Comparison and the factors for the evaluation

Not chapter text. thm:tl5-hfchi4 acts at N = 4 on thm:tl5-hfj4 (route (𝔰)); thm:tl5-hfchi acts at N ≥ 6 on thm:tl5-hfj
(either route of eq:tl5-hff-routes, either option of def:tl5-hft-constants). Both keep the weights 𝔲₀, 𝔲₁, 𝔲_M and 𝔶,
the share 𝔫 and the conversion of lem:tl5-hfj-conv, and take one new free choice: for each face two families of forms α²
du² + β² dv² + ρ² γ₀ with α, β, ρ functions on the face (positive, continuous, with continuous derivatives along the
curves, and C² on the leaf of p), one for the steps of first order and one for those of zeroth order; forms that depend
on v alone are the old choice.

**Containment.** With forms that depend on v alone along the curves, and the same υ, 𝔲₀, 𝔲₁ and 𝔫, each new theorem is
the one it extends, with equal constants, and through it contains every earlier theorem at its levels in the range where
that one contains it. Exactly where:
- the last claims of thm:tl5-hfchi4 and thm:tl5-hfchi and the last sentences of their proofs;
- the leaf: for α, β, ρ constant on the leaf of p, ℓ_ω = ℓ_(ωω) = 0, so C_(E,r)^χ(𝔶) = C_(E,0)(𝔶) and eq:tl5-hfchi-leaf
  is eq:tl5-hfd-leaf (the last sentence of lem:tl5-hfchi-leaf);
- the transport: for α, β, ρ functions of v alone the forms are those of lem:tl5-hfj-forms, ∂_v is the derivative there
  and ℓ_γ the same function, so lem:tl5-hfchi-face (a), (b) are lem:tl5-hfj-forms (a), (b) (the last sentence of
  lem:tl5-hfchi-face);
- the steps: lem:tl5-hfchi-steps then forms every constant as lem:tl5-hfj-face (b) does, with the same factor, so
  C₁^χ(𝔚) = C₁^j(𝔚), C₁^χ = C₁^j, C₁^(Γ,χ) = C₁^(Γ,j), C₁^(υ,χ)(ΓB) = C₁^(υ,j)(ΓB), C_(1,ϱ)^χ = C_(1,ϱ)^j, C_S^χ =
  C_S^j, C_S^(f,χ) = C_S^(f,j), C_S^(h,χ) = C_S^(h,j), and the parts with η₀ are those of sec:tl5-hfj;
- every other constant with index χ is formed from these as its counterpart with index j is formed from those, so ε^χ =
  ε^j, η_χ = η_j, A_χ = A_j, B_χ = B_j, Y_χ = Y_j and 𝔰_*^χ = 𝔰_*^j.

So at the old choice the reduction is by equality, and the hypotheses of thm:tl5-hfj4 (N = 4) and thm:tl5-hfj (N ≥ 6)
are those of the new theorems. The present closing conditions stay valid beside the new ones, as no earlier theorem is
changed. For forms that vary over the leaves nothing is claimed smaller than before: the theorems hold for every family
with their own constants, and the old choice is inside.

**The letter χ.** Section letters taken are none, 4, g, s, t, q, v, w, x, y, z, p, u, d, e, c, f, k, n, r, a and j, and
l, h and ♯ are constant indices; of the Latin letters, b, i, m and o are free as section letters but not as indices (b
is the length of the words of a family in lem:tl5-hfa-c1, i and o are the indices of e_i, e_o, 𝔣₂^i, 𝔣₂^o and of
𝔣₂^(o,j), 𝔣₂^(i,j), m is the order in 𝔐^(m)), as sec:tl5-hfj records. So a Greek index is taken. After the heading of
sec:tl5-hf (87:3596) χ occurs in 87 only as the number χ(k) of sec:tl5-hfd (87:7145–7147 and 87:7262), and before it in
the second fundamental forms of the null hypersurfaces (trχ, χ̂, χ̲); no C₁^χ, C_S^χ, 𝔐_χ^(m), η_χ, A_χ, B_χ, Y_χ,
S_F^χ, 𝔯^χ, ε^χ or 𝔨_rec^χ occurs (checked by grep), and no Greek letter is a section letter, the labels being ASCII;
the labels spell it, tl5-hfchi. So χ is free in both senses. Near-clashes a reader may flag: χ(k) at 87:7145, 2,000
lines before this section; A_χ, B_χ beside the metric functions A, B of the background (as A_j, B_j were). K′ for a
second rotation is the use of lem:tl5-hf-sobolev (ℒ_(K′)ℒ_K A). The new numbers ℓ_ω, ℓ_(ωω), ℓ_K, ℓ_(KK′), C_(E,r)^χ and
the proof-local ψ_t, E_t, Ξ_K, Ξ_(KK′), Θ₀, Θ₁, Θ₂, y, y′ occur nowhere in 87 after the heading of sec:tl5-hf (checked
by grep: ψ, Ξ and Θ do not occur there at all); ν and σ were avoided for the factor, being μ^θ at level four and the
parameter of Y_σ, and τ, being the coordinates τ₁, τ₂; 𝔡 and 𝔪 are taken (𝔡_n, 𝔪(t)).

**Both constraints.** The new constants enter where those with index j did. Level four: C₁^(υ,χ), C₁^χ and C_S^(h,χ)
enter 𝔨_rec^χ, so C_P^v and 𝔰_*; C₁^χ(𝔚), C₁^χ and C_P^(0,χ) enter the entries of C_P^v, 𝔎, 𝔎^D and S_F, so the closing
condition and η through 𝔯. Levels N ≥ 6: 𝔐_χ^(m) (through C₁^(υ,χ)(ΓB), C₁^χ({B}), C_S^(f,χ), C_S^(h,χ) and 𝔐_p^(m) with
the C₁^χ(𝔚_b)) enters C_(∞,μ)^(m), so C_P^♮, 𝔎, 𝔎^D, S_F and the term of 𝔰_* with A; C_P^(0,χ) enters every C_(∞,μ)^(m)
and, with route (𝔯), 𝔯_ϱ^f. The forms enter the parts with ϱ and η₀ of the steps as well (C_(1,ϱ)^χ and the terms on
S_a). The conversion (𝔣₂^(o,j), 𝔣₂^(i,j)) is unchanged.

1. Scoped first as mathematics (sites at HEAD cbceb504). Candidates (a)–(e) as the round's brief lists them, from
   P-GRD19's report (§1 (b)–(d), §4) and P-GRD20's report ("Left open").
   - (a) A leaf inequality for forms that vary over S³: holds, and is drafted. Where the constancy of the form on a leaf
     is used: the proof of lem:tl5-hft-leaf needs SO(4) to preserve h₀, so that its action is unitary on L²(S³, E)
     (87:5785–5786), and the proof of lem:tl5-hfd-leaf uses the same invariance for its kernels, K_π^U(g·ω) = g K_π^U(ω)
     g⁻¹ (87:7120); lem:tl5-hfj-forms applies eq:tl5-hfd-leaf once, on the leaf of p, "with the numbers α(v_p), β(v_p)
     and ρ(v_p)" (87:8952). Every other use of the form is pointwise: |A(p)| ≤ 𝔴₀(p)^r |A(p)|₀ at p, |·|₀ ≤ 𝔳₀^r |·| at
     the points of the face and of S_a, and the derivative of the form along the curves, which lem:tl5-hfj-forms already
     bounds at each point by 2rℓ_γ|B|₀².
     - The route. Of the three costs the brief names (derivatives of the coefficients, a comparison with the constant
       form at the point, a covering) only the first is needed. On the leaf of p, M rescales each slot of a tensor along
       du, dv and S³ by α₀/α, β₀/β, ρ₀/ρ against a fixed form h₀ of lem:tl5-hft-leaf, so that |MA|₀ = |A|_h; the
       rotations preserve the three slot types, so ℒ_K(MA) = M(ℒ_K A + Ξ_K A) with Ξ_K the multiplication by −Σ_i K log
       ξ_(t_i) on each type, and the second derivatives add Ξ_(KK′), with the second derivatives of log ξ and the
       products of the first. eq:tl5-hfd-leaf for MA, and the terms with Ξ bounded against the words of the next shorter
       length (weights 𝔶₀ against 𝔶₁, and 𝔶₁, 𝔶₀ against 1), give the inequality in the varying form at the factor
       C_(E,r)^χ(𝔶)/C_(E,0)(𝔶) = 1 + sup (r²ℓ_ω²(𝔶₁/𝔶₀ + 4/𝔶₁) + (rℓ_(ωω) + r²ℓ_ω²)²/𝔶₀)^(1/2) (lem:tl5-hfchi-leaf). No
       comparison with the constant form at the point and no covering enter: the inequality is applied once, on the leaf
       of p, as before. At 𝔶₀ = μ⁻², 𝔶₁ = μ⁻¹ (𝔶 at s = 1, as G0v evaluates) the square of the excess is 5μr²ℓ_ω² +
       μ²(rℓ_(ωω) + r²ℓ_ω²)² (deduced), of order μ^(1/2) r ℓ_ω.
     - The regularity. α, β, ρ C² on the leaf of p (M must be C² for eq:tl5-hfd-leaf), continuous on the face with
       continuous derivatives along the curves (as in lem:tl5-hfj-forms; the curves fix ω, so the derivative is ∂_v at
       fixed ω and ℓ_γ := max(0, −∂_v log α, −∂_v log β, −∂_v log ρ) is a function on the face). On the other leaves no
       smoothness over S³ is needed.
     - Whether the gain survives the cost (computed, §3 below): the cost is small, C_(E,3)^χ/C_(E,0) − 1 being at most
       0.0095 for forms fitted to the shape of the frame over the sphere of each leaf; but there is little gain for it
       to take. G0t's kappa records (seed 1 D_A, 1.008 median and 1.16 largest per point against 1.13 and 1.65 per face)
       are medians and extremes over all points; at the operative points the face constants of the one family are
       already within 0.000–0.025 decade of their values at p alone (the upper figure, §3).
     - What it can reach (proved, rem:tl5-hfchi-what): the supremum over the face still contains p, ℓ_γ ≥ 0 and
       C_(E,r)^χ ≥ C_(E,0), so no family gives a constant with a supremum over the face below the one formed with the
       value at p alone of the function under the supremum, with the form of p; and 𝔴₀(p)𝔳₀(p) is at least the least
       condition number at p of the frame against the forms α²du² + β²dv² + ρ²γ₀. This is the upper figure of §3.
   - (b) An ℓ² bound of the nonlinear part over the words: not drafted. The 43^(1/2) is the Euclidean norm over the 43n
     pairs (J, B) of a bound that does not depend on the pair (proof of lem:tl5-hfp-words, 87:6754). That bound is the
     one of lem:tl5-hfz-words (b): (1 − 𝔰₁^v)⁻¹|𝔑′_C| ≤ 𝔵^z(2μ^(−(|C|+1)/2)𝒥_g + 𝔐) (87:6522), each word's nonlinear
     part bounded through the whole 𝒥_g and through 𝔐, the bound of every second derivative of the words of length at
     most |C|, with 𝔵^z = 𝔰₁^v sup k₃^z (def:tl5-hfz-constants; 𝔵 of lem:tl5-hfy-abs, 87:6352) and k₃ the constant of
     the absorption in the products; behind it is the bound of one word at a point, |ℒ^I N(h) − H^(αβ)D̂_αD̂_βΨ_I| ≤
     𝔠_(|I|)𝔰𝔧 (eq:tl5-hf-g, 87:4259), with 𝔧 ≤ 2𝒥₁ + M₂ formed over all the words (its use at 87:4338), in its graded
     and sharpened forms (lem:tl5-hfg-products, 87:5197, and after). So it enters 𝔩_D(𝔚) and 𝔩_J(𝔚) as (43n)^(1/2)𝔵^z/(1
     − 𝔵^z) and (43n)^(1/2)𝔵^z(k₁^p − k₁^D + 2)/(1 − 𝔵^z) (eq:tl5-hfp-c1, 87:6659–6660), and, for ΓB, with
     43^(1/2)𝔨_Γ^υ/K_♯^υ(p) in place of (43·7)^(1/2) (lem:tl5-hfr-fam). What would be needed: a bound of (Σ_(J,B)
     𝔬_J²|𝔑′_(JB)|²)^(1/2) by a constant times 𝒥_g and the ℓ² norm of the second derivatives over the same pairs, the
     constant not growing with the count, i.e. the products of 𝔑′_C written over the family: each monomial a factor at
     the point times a subword of JB, counted by the number of pairs that share that subword, with the quasilinear term
     −H^(αβ)D̂_αD̂_βΨ_C absorbed in ℓ² directly (|H| ≤ 𝔰₁^v there). Its worth, on round 18's constants (record, G0t
     §G0t.3 item 1): the nonlinear parts (kind 2) carry 0.204 / 0.200 / 0.343 / 0.316 of C₁^υ(ΓB) at level six, as
     elasticities at the operative points; the level-six optimum takes 𝔵 = 0.17 / 0.17 / 0.10 / 0.14 (G0v §G0v.0). Not
     priced here.
   - (c) The diagonal entries in the recovery: does not hold as it stands (P-GRD19 §1 (b), confirmed). In the proof of
     lem:tl5-hfr-rec (b), G ≤ 2X − ξ₀² − ξ₁² + (1 − 𝔥)⁻²(ξ₀ + √3ξ₁ + √2𝔥X^(1/2))² (87:8308–8309) is nondecreasing in ξ₀,
     ξ₁ and maximal at ξ₀² = X_T, ξ₁² = X_R, so 𝔨_♯² = 5 at 𝔥 = 0 is attained given X_T and X_R. What would be needed:
     bounds of the diagonal entries D̂²Ψ(0, 0) = x_T(F₀, ·, ·) and D̂²Ψ(j, j) = x_j(F_j, ·, ·) (87:8295–8296) apart from
     the rest of X_T and X_R, that is face energies of D̂_(E₀)ℒ_TΨ and of D̂_(f_j)ℒ_KΨ apart from the other directions;
     the face density does split by direction (P₁ = cΩ̂²|w₊|² + κ′Ω̂²|w₋|² + (c + κ′)Ω̂²|∇̸Ψ|², 87:8651–8652), but no
     step of the first-order bracket keeps the directions apart, which is (d). Not attempted.
   - (d) A direction-resolved first-order face inequality and a recovery of D̂²Ψ(∂_γ, ·): not drafted. What would be
     needed: (i) in the transport, |D̂_(∂_γ)B| kept in place of |∂_γ||D̂B| (87:8597, from 87:7321); (ii) a recovery of
     D̂²Ψ(∂_γ, ·) alone at the points of the face: its columns 0 and j are x_T(∂_γ, ·, ·) and x_j(∂_γ, ·, ·)
     (87:8295–8296), that is |T|⁻¹D̂_(∂_γ)ℒ_TΨ and Σ_(a<b) c^ab_j D̂_(∂_γ)ℒ_(K_ab)Ψ up to the terms with 𝔷,
     which |D̂_(∂_γ)Φ|² ≤ 𝔨₁(e_o + κ′e_i)[Φ] bounds (87:8654–8656), 𝔨₁ = 3 max(1, κ′/c, κ′²b̂²e^(2ζ)/((c + κ′)Ω̂²))
     (87:4176–4177) in place of |∂_γ|²𝔨₂′ with 𝔨₂′ = max(1/c, 1/κ′)/(2Ω̂²) (87:6650); its column 1 is D̂²Ψ(E₁, ∂_γ) up
     to curvature, whose parts D̂²Ψ(1, 0) and D̂²Ψ(1, 1) carry the E₀ and E₁ derivatives (w₋, with the 1/κ′ of 𝔨₂′) and
     the trace; (iii) the families of lem:tl5-hfp-words, the couplings 𝔄 and the nonlinear part in the same form. Only
     the column 1 would keep 𝔨₂′. Not attempted and not priced.
   - (e) Found on the way: the localisation over the sphere, which the structure of sec:tl5-hfj suggests (the forms
     localise each face's suprema near the leaf of p, along the curves). It is part of (a): a factor λ² of the form over
     the leaf of p, λ ≥ 1 with λ = 1 at p, is a weight λ^(−2r) over that leaf at the cost of the derivatives of log λ in
     C_(E,r)^χ (rem:tl5-hfchi-what), and at the weights 𝔶 at s = 1 that cost is of order μ^(1/2) r ℓ_ω. Measured in its
     upper figure (§3), which contains it: the suprema already sit at p at the operative points. One more finding,
     computed (§3): fitting also the scale of the form to the frame at each point gives up a weight the constant forms
     take for nothing, the growth of the frame along the curves and over the sphere, and loses.
   - The level-four items (S_F or 𝔨_B at seed 2 D_A; the coefficient of ϱ in ε at seed 2 D*) were not attempted: no
     route was found that was cheap and fully provable in this round.
2. What was proved (the chapter text above).
   - lem:tl5-hfchi-leaf: the Sobolev inequality on a leaf for a form α²du² + β²dv² + ρ²γ₀ with α, β, ρ C² functions on
     the leaf, every rank, with the weights 𝔶, at the factor C_(E,r)^χ(𝔶)/C_(E,0)(𝔶).
   - lem:tl5-hfchi-face: (a), (b) the transport along the curves with forms over the face, for every rank and for
     symmetric 2-tensors, at the cost 2rℓ_γ, with C_(E,r)^χ(𝔶)(p).
   - lem:tl5-hfchi-steps: the steps of first and zeroth order with two families of forms over each face, and the
     equality with the constants with index j at forms of v alone.
   - def:tl5-hfchi-constants, thm:tl5-hfchi4 (N = 4) and thm:tl5-hfchi (N ≥ 6).
3. What it gives (computed). Assumptions:
   - every supremum at one point: each constant is the program's supremum over its grid points, at one of them, and each
     gain is that of a run at the parameters named; with other choices the supremum, the leading entry or the optimum
     may move, so the gains are figures of these runs and not bounds of the theorems at other choices; the one bound is
     that for the forms over the faces, an upper figure, below;
   - the runs are mine, with a patched copy of G0v's program (G0v §G0v.7: levelX.py, built by mkV.py), at nice 19, two
     at a time, on G0v's three-value μ grids around its headline optimum and with its headline settings (one family per
     face for each order of step, L per face from {0, 0.3, 1, 2, 3, 5, 10, 30}, the face density, 𝔫 by the rule w = ½,
     𝔲₁ and 𝔲₀ by G0u's rules, 𝔶 at s = 1); each change is a switch, and with every switch off the copy gives G0v's
     headline (§G0v.0) exactly in every key of the rule record (largest difference 0; seed 1 D_A at both levels, −20.963
     and −28.006);
   - the gains are against that headline: −28.006 / −25.762 / −36.850 / −32.345 at level six and −20.963 / −19.744 /
     −28.164 / −25.009 at level four (G0v §G0v.0), seed 1 D_A / seed 2 D_A / seed 1 D* / seed 2 D*.
   - The cost of the change at the operative weights. For forms fitted to the frame over the sphere of each leaf (the
     shape of the seed form α² = 2Ω̂²/c, β² = 2cΩ̂² against ρ² = R² at each point, ℓ_ω and ℓ_(ωω) from its
     x-derivatives, the background being invariant under the rotations of φ₁ and φ₂, with Σ_K (K f)² = 4(1 − x²) f′²,
     Σ_(K,K′) (K x)(K′ x)(K K′ x) = −16x(1 − x²) and Σ_(K,K′) (K K′ x)² = 16(1 + x²) for f = f(x), computed), ℓ_ω is at
     most 0.82 and ℓ_(ωω) at most 6.7 over the four cases, so C_(E,3)^χ/C_(E,0) − 1 is at most 0.0095 and
     C_(E,2)^χ/C_(E,0) − 1 at most 0.0064 at the largest μ of the grids, and 0.005–0.029 for the word h with its own
     𝔶₀^h = tμ⁻² at t = 0.01 (at most 0.09 at t = 0.001) (computed). The cost along the curves is the function ℓ_γ of
     the fitted shape, at most 0.40 (seed 1 D*; 0.015–0.09 in the other cases) (computed). Both are taken in full in the
     runs below: ℓ_γ at each point, in 𝔲₁^a + 6ℓ_γ and 𝔲₀^a + 4ℓ_γ (both ways of the zeroth-order steps and C_S^l), and
     C_(E,r)^χ/C_(E,0) at its largest value over the faces at the largest μ of the grid, for every face (conservative).
   - The per-point condition numbers of the frame against the seed shape (min / median / 90 % / largest over the points,
     computed): 1.000 / 1.007 / 1.059 / 1.161 (seed 1 D_A), 1.000 / 1.002 / 1.015 / 1.069 (seed 2 D_A), 1.000 / 1.021 /
     1.223 / 1.581 (seed 1 D*), 1.000 / 1.006 / 1.059 / 1.204 (seed 2 D*). The least condition number at a point against
     the forms α²du² + β²dv² + ρ²γ₀ is attained by the seed shape, to the resolution of the search (offsets of 0.1 in
     log α² and log β², computed); what remains is the squashing of the leaves (P, Q) and the shift b̂.

**The upper figure** (the bound of rem:tl5-hfchi-what, at the parameters named): every first-order constant of the one
family (the one word, the 𝔚_b, ΓB at every ω of the grid) and C_S^(f,j), C_S^(h,j) and C_S^l replaced by its value at p,
the function under the supremum at p alone, with the best form of p, ℓ_γ = 0 and C_(E,0)(𝔶); C_(1,ϱ)^j and the terms on
S_a are kept, as they reach no target here.

   - Level six, the upper figure: +0.024 / +0.000 / +0.001 / +0.000. At the headline's operative point the entry 𝔐_j^(2)
     falls by 0.024 / 0.000 / 0.001 / 0.000, C₁ by 0.012 / 0.000 / 0.000 / 0.000 and C_P⁰ by 0.168 / 0.192 / 0.017 /
     0.052.
   - Level four, the upper figure: +0.025 / +0.001 / +0.000 / +0.000. At the operative point 𝔨_rec^j falls by 0.025 /
     0.001 / 0.000 / 0.000, C₁ by 0.013 / 0.001 / 0.000 / 0.001 and C_P⁰ by 0.168 / 0.192 / 0.017 / 0.044.
   - **The family taken in the runs** (X2): the headline's per-face forms, chosen as there, times the shape of the seed
     over the sphere of each leaf, that is α² and β² multiplied by e^(δ₁) and e^(δ₂), with δ₁ and δ₂ the deviations of
     log(2Ω̂²/(cR²)) and log(2cΩ̂²/R²) from their means over the leaf, and ρ unchanged; for both orders of step; every
     cost in full. Level six: +0.010 / −0.001 / −0.003 / −0.002; level four: +0.009 / −0.001 / −0.004 / −0.003
     (computed). At the operative points the leading entry moves by −0.010 / +0.001 / +0.003 / +0.002 at level six and
     𝔨_rec^j by −0.009 / +0.001 / +0.004 / +0.003 at level four, and C_P⁰ by −0.008 / +0.002 / +0.022 / +0.005. The
     rises are the cost (the leaf factor at its largest value, and ℓ_γ) and the correction at points where the per-face
     form fitted better; the old family on every face gives the headline and this one the run, both being choices of the
     theorems, so they give at least the better of the two (deduced).
   - **With ρ fitted as well** (X1: ρ² multiplied by e^(δ₃) too, δ₃ the deviation of log R² from its mean over the leaf,
     which removes R's variation over the sphere from the comparison): level six +0.002 / −0.001 / −0.011 / −0.002,
     level four −0.001 / −0.001 / −0.013 / −0.004 (computed).
   - **With the whole seed form at each point, scale included** (S: α² = 2Ω̂²/c, β² = 2cΩ̂², ρ² = R²): level four −0.067
     / −0.003 / −0.062 / −0.002, C_P⁰ rising by 0.103 / 0.077 / 0.233 / 0.304 at the operative point (computed; level
     six not run). The constant forms take the growth of the frame towards p, along the curves and over the sphere, as a
     weight for nothing (𝔴₀(p)𝔳₀(q) carries the ratio of the frame at q to the frame at p), and a scale fitted at each
     point gives it up.

   - **The forms over the sphere pay at most +0.025.** At the operative points the first-order constants of the one
     family, formed with the per-face forms and the weight along the curves, are within 0.000–0.025 decade of their
     values at p alone: the suprema over the face already sit at p, and the per-face forms already fit the frame there.
     The leading entry falls by 0.024 / 0.000 / 0.001 / 0.000 at level six and 𝔨_rec^j by 0.025 / 0.001 / 0.000 / 0.000
     at level four, and that is the gain.
   - **So G0v's price of the per-point condition factor is not reached.** G0v §G0v.4 priced it at +0.150 / +0.147 /
     +0.206 / +0.202 (level six) and +0.137 / +0.064 / +0.206 / +0.203 (level four), scaling every C₁ by
     (κ_point/κ_face)³ = 0.708 / 0.712 / 0.623 / 0.627 and C_S^f, C_S^h by the square, with G0u's ratios of the medians
     of G0t's kappa records (record). The ratio of the medians is not the ratio at the operative point, where the one
     family's factor is already that of the point.
   - C_P⁰ falls by 0.17–0.19 in D_A in the upper figure, mostly through the localisation along the curves of the
     zeroth-order steps (deduced), which the zeroth-order forms of sec:tl5-hfj already give (G0v §G0v.2: L₀ = 0.3 lowers
     C_P⁰ at the operative point by 0.148 / 0.178 / 0.015 / 0.049 at level four, record); it does not reach the target
     while the entry leads.

**Not a lever of this section, priced for the author's decision (hypothetical, not proved): the nonlinear parts of the
𝔩, candidate (b).** The parts (43n)^(1/2)𝔵^z/(1 − 𝔵^z) of 𝔩_D(𝔚) and (43n)^(1/2)𝔵^z(k₁ − k₁^D + 2)/(1 − 𝔵^z) of 𝔩_J(𝔚),
in every first-order constant (for ΓB with 43^(1/2)𝔨_Γ^υ/K_♯^υ), scaled by ½ and by 0, on the same runs:

   - Level six, the parts × ½: +0.121 / +0.118 / +0.107 / +0.116; at the operative point the entry falls by 0.121 /
     0.118 / 0.107 / 0.116 and C₁ by 0.117 / 0.118 / 0.093 / 0.108; the optimum (μ, pair, x) does not move.
   - Level six, the parts × 0: +0.231 / +0.191 / +0.331 / +0.378; the entry falls by 0.408 / 0.396 / 0.331 / 0.378 and
     C₁ by 0.364 / 0.351 / 0.242 / 0.307; afterwards C_P⁰ leads 𝔰_*'s supremum in D_A, by 0.177 / 0.206, and the entry
     leads it in D*, by 0.026 / 0.008.
   - Level four, the parts × ½: +0.037 / +0.039 / +0.063 / +0.100; 𝔨_rec^j falls by 0.084 / 0.076 / 0.063 / 0.100 at the
     operative point, and C_P⁰ then leads in D_A.
   - Level four, the parts × 0: +0.037 / +0.088 / +0.289 / +0.315; 𝔨_rec^j falls by 0.236 / 0.198 / 0.153 / 0.292 at the
     operative point; afterwards C_P⁰ leads in D_A (the closing binds at seed 2 D_A), and in D* C_P⁰ and 𝔨_rec^j are
     within 0.004; the optimum moves (seed 2 D* to μ = 3 × 10⁻⁶, the end of its grid, so the figure there may be larger
     on a wider grid).

The level-six optimum takes 𝔵 = 0.17 / 0.17 / 0.10 / 0.14 (G0v §G0v.0), where (43·7)^(1/2)𝔵/(1 − 𝔵), the factor for the
seven words of one length, is 3.6 / 3.6 / 1.9 / 2.8 (deduced): the nonlinear parts are about 0.33–0.41 decade of the
entry at level six (computed, the parts × 0). These are scalings, not bounds of any route. What an ℓ² bound would give
is not known here; if the count (43n)^(1/2) became the square root of the largest number of pairs (J, B) that share one
subword, as item 1 (b) sketches, the figure would lie between the two rows (deduced, not proved).

4. What is left open.
   - The forms over the sphere beyond the diagonal type. The frame k is of the type α²du² + β²dv² + ρ²γ₀ at a point only
     up to the squashing of the leaves (P, Q) and the shift b̂, which no form of this type removes (the least condition
     number at a point is attained by the seed shape, computed); a form with a general positive definite leaf part, or
     with a du dx term, would remove them as well. The same proof would need M with |MA|₀ = |A|_h for a general field of
     forms, Ξ_K = M⁻¹ℒ_K M no longer a multiplication on the slot types, and a general ℓ_γ (the least eigenvalue of
     h⁻¹∂_v h); not attempted.
   - The scale of the forms. Fitting the forms to the frame at each point, scale included, gives up the decrease of the
     frame towards the initial leaf that constant forms take as a weight for nothing, and loses (computed, the run S);
     the family that pays keeps the per-face forms and corrects only their shape over the sphere. Families between the
     two (the per-face forms times a weight over the sphere of each leaf, λ² of rem:tl5-hfchi-what) were not run.
   - (b), (c) and (d) as stated in item 1: an ℓ² bound of the nonlinear part over the words (the products of 𝔑′_C over a
     family), the diagonal entries of the recovery apart, and the direction-resolved first-order step with the recovery
     of D̂²Ψ(∂_γ, ·).
   - The level-four items of the brief (S_F or 𝔨_B at seed 2 D_A; the coefficient of ϱ in ε at seed 2 D*).
   - For the evaluator and the author: at the parameters named, nothing in this section gives more than its upper
     figure, +0.024 / +0.000 / +0.001 / +0.000 at level six and +0.025 / +0.001 / +0.000 / +0.000 at level four; the
     family X2 gives +0.010 and +0.009 at seed 1 D_A and −0.004 to −0.001 elsewhere, and the old family remains a
     choice. The lever that the measurement points to is (b): the nonlinear parts of the 𝔩 halved are worth +0.107 to
     +0.121 at level six and +0.037 to +0.100 at level four, removed +0.191 to +0.378 and +0.037 to +0.315 (prices,
     computed). After the entry falls, the next ceiling at level six in D_A is C_P⁰, which the zeroth-order forms of
     sec:tl5-hfj lower (G0v §G0v.4).

### Crosswalk rows

    sec:tl5-hfchi	paper/reader/proofs/P-GRD21.md@PENDING:1	P-GRD21, section	new; at the end of ch:ten-l5, after rem:tl5-hfj-what; the forms of the leaves over the sphere: alpha, beta, rho functions on the face, C^1 along the curves and C^2 on the leaf of p; the Sobolev inequality on the leaf of p for a form that varies over the sphere, through the map M that rescales the slots, at the factor C_(E,r)^chi(y)/C_(E,0)(y) of the derivatives of log alpha, log beta, log rho along the rotations; the condition factor w_0(p)^(2r) sup v_0^(2r) formed with the form of each point
    lem:tl5-hfchi-leaf	paper/reader/proofs/P-GRD21.md@PENDING:28	P-GRD21, Lemma	h = alpha^2 du^2 + beta^2 dv^2 + rho^2 g_0 with alpha, beta, rho C^2 on a leaf; l_omega, l_(omega omega) the first and second derivatives of log alpha, log beta, log rho along the rotations; C_(E,r)^chi(y) = C_(E,0)(y) (1 + sup (r^2 l_omega^2 (y_1/y_0 + 4/y_1) + (r l_(omega omega) + r^2 l_omega^2)^2/y_0)^(1/2)); |A(omega)|_h^2 <= C_(E,r)^chi(y)^2 sum_J y_|J| int |L^J A|_h^2
    eq:tl5-hfchi-leaf	paper/reader/proofs/P-GRD21.md@PENDING:43	P-GRD21, display	new
    lem:tl5-hfchi-face	paper/reader/proofs/P-GRD21.md@PENDING:78	P-GRD21, Lemma	alpha, beta, rho continuous on the face, d_v continuous, C^2 on the leaf of p; (a) eq:tl5-hfe-face with C_(E,r)^chi(y)(p)^2, v_0, w_0 of the form of each point and (u + 2r|Ddg| + 2r l_g)|L^J A|^2 + u^-1 |dg|^2 |D L^J A|^2, l_g = max(0, -d_v log alpha, -d_v log beta, -d_v log rho); (b) eq:tl5-hfa-face with C_(E,2)^chi(y)(p)^2 and u + 4|Ddg| + 4 l_g; forms of v alone give lem:tl5-hfj-forms
    lem:tl5-hfchi-steps	paper/reader/proofs/P-GRD21.md@PENDING:110	P-GRD21, Lemma	two families of forms over each face (first order, zeroth order): C_1^chi, C_(1,rho)^chi, C_S^chi, C_S^(f,chi), C_S^(h,chi) are those with index j of lem:tl5-hfj-face (b) with the v_0, w_0, l_g of the families and C_(E,r)^chi(y)(p) in place of C_(E,0)(y); the parts with eta_0 likewise; lem:tl5-hfa-c1 (a), (b) and lem:tl5-hfa-zero hold with them; for forms of v alone they are those with index j
    def:tl5-hfchi-constants	paper/reader/proofs/P-GRD21.md@PENDING:137	P-GRD21, Definition	constants with index chi: the constants with index j with C_1^chi(W), C_1^chi, C_1^(Gamma,chi), C_(1,rho)^chi, C_1^(u,chi)(GammaB), C_1^(u,chi), C_S^chi, C_S^(f,chi), C_S^(h,chi) in place of those with index j; k_rec^chi, k_rec^(rho,chi), k_rec^(0,chi), M_chi^(m), C_P^(0,chi), S_F^chi, r^chi, eps^chi; eta_chi, A_chi, B_chi, Y_chi, s_*^chi
    eq:tl5-hfchi-constants	paper/reader/proofs/P-GRD21.md@PENDING:153	P-GRD21, display	new
    thm:tl5-hfchi4	paper/reader/proofs/P-GRD21.md@PENDING:155	P-GRD21, Theorem	N = 4: thm:tl5-hfj4 (route s) with the constants with index chi; Y_sigma <= Y_chi; with forms of v alone along the curves and the same upsilon, u_0, u_1, n every constant equals its counterpart with index j, so the hypotheses are those of thm:tl5-hfj4
    eq:tl5-hfchi-closing4	paper/reader/proofs/P-GRD21.md@PENDING:161	P-GRD21, display	closing condition at N = 4: 4 eta_chi^(-3/2)(delta_w + eta_chi^(-1/2)(eps^chi + eps_M^chi))(S_F^chi + S_M^chi) < 1
    thm:tl5-hfchi	paper/reader/proofs/P-GRD21.md@PENDING:182	P-GRD21, Theorem	N >= 6: thm:tl5-hfj (either route) with the constants with index chi; Y_sigma <= Y_chi; with forms of v alone along the curves and the same upsilon, u_0, u_1, n every constant equals its counterpart with index j, so the hypotheses are those of thm:tl5-hfj
    eq:tl5-hfchi-closing	paper/reader/proofs/P-GRD21.md@PENDING:189	P-GRD21, display	closing condition at N >= 6: 4 eta_chi^(-3/2)(delta_w + eta_chi^(-1/2) eps^chi) S_F^chi < 1
    rem:tl5-hfchi-what	paper/reader/proofs/P-GRD21.md@PENDING:211	P-GRD21, Remark	what changes
