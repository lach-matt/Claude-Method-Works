### The residual in the frame of its components {#sec:tl5-hfphi}

This section sharpens the constant of [[lem:tl5-hfxi-residual]]. There the Lie derivatives of the residual are bounded
term by term: each term of [[eq:tl5-hf-residual-lie]] by the norm of its tensor factor times the supremum of its
derivative, and the chart factors by their suprema over the whole set. Here they are bounded component by component in a
k-orthonormal frame built from the residual's own frame, in which R̂ic has the components f̃_ab/ρ times powers of the
numbers |T|/√2 and √w ([[lem:tl5-hfphi-frame]]). The terms that multiply one derivative are added before their absolute
values are taken, the chart factors are taken at the point, and the norm is the root of the sum of the squares of the
components. The constant this gives is at most 𝒢_J(V), and it may replace 𝒢_J(V) in (b), (c) and (d) of
[[lem:tl5-hfxi-residual]]; in (b) and (c) there the squares over the words of one length may also be added at the point
before the supremum is taken ([[lem:tl5-hfphi-residual]]). Like [[lem:tl5-hfxi-residual]], it concerns the error
𝒮[s_N[2R̂ic]] and the number ϱ, which are common to all the theorems of [[sec:tl5-hfxi]], so it serves
[[thm:tl5-hfpsi4]], [[thm:tl5-hfpsi]], [[thm:tl5-hftheta4]] and [[thm:tl5-hftheta]] alike. No earlier statement changes.
The notation is that of [[sec:tl5-hfxi]].

**Lemma {#lem:tl5-hfphi-frame}** (The frame of the residual.) Let ĝ, f_ab, f̃_ab, ρ and w be as in
[[lem:tl5-hf-residual]], let l, n̂, e_x, e_1 and e_2 be the vectors of [[def:tl5-residual]] formed with ĝ at the points
with |x| < 1, and put

    E_± := (E₀ ± E₁)/√2,      F^Φ := (E_+, E_−, e_x, e_1, e_2),

with E₀, E₁ and |T| of [[def:tl5-hf-frame]]. Then F^Φ is k-orthonormal, l = (|T|/√2) E_+ and n̂ = (√2/|T|) E_−, every
2-tensor A has |A|² = Σ_(M,N) A(F^Φ_M, F^Φ_N)², the sum over M, N ∈ {0, …, 4}, and

    ρ² |R̂ic|² = 4|T|⁻⁴ f̃_ll² + 2f̃_ln² + |T|⁴ f̃_nn²/4 + w (4|T|⁻² f̃_lx² + |T|² f̃_nx²)
                 + f̃_xx² + f̃_11² + f̃_22².                                                   {#eq:tl5-hfphi-identity}

*Proof.* By [[def:tl5-residual]], e_x, e_1 and e_2 are ĝ-orthonormal, ĝ-orthogonal to l = ∂_v = ê₄ and to n̂ = (∂_u +
b∂_x)/(2Ω̂²) = ê₃/(2Ω̂²), and tangent to the leaf, b being the shift of ĝ and Ω̂² = e^(2W) for its field W. So they are a
ĝ-orthonormal frame of the leaf, and with them F := (E₀, E₁, e_x, e_1, e_2) is the frame of [[def:tl5-hf-frame]], in
which |A|² = Σ A(F_M, F_N)². The frame F^Φ is the image of F under the orthogonal matrix that acts on the first two
vectors by (1, 1; 1, −1)/√2 and fixes the others, so it is k-orthonormal, and the components of A in F^Φ are those in F
transformed by this matrix in each slot, which keeps the sum of their squares. By [[eq:tl5-hf-null-pair]] and |T| = 2√c
Ω̂, l = ê₄ = √c Ω̂ (E₀ + E₁) = (|T|/√2) E_+ and n̂ = (E₀ − E₁)/(2√c Ω̂) = (√2/|T|) E_−. By [[eq:tl5-residual]],
R̂ic(e_a, e_b) = f_ab/ρ for the eight pairs ab, and the other components of R̂ic in the frame (l, n̂, e_x, e_1, e_2)
vanish. So the components of ρ R̂ic in F^Φ are 2|T|⁻² f_ll at (E_+, E_+), f_ln at (E_+, E_−), |T|² f_nn/2 at (E_−,
E_−), (√2/|T|) f_lx at (E_+, e_x), (|T|/√2) f_nx at (E_−, e_x), and f_xx, f_11 and f_22 at (e_x, e_x), (e_1, e_1) and
(e_2, e_2), those at the transposed slots the same and all others zero. With f_lx = √w f̃_lx, f_nx = √w f̃_nx and
f̃_ab = f_ab for the other six, the sum of their squares is [[eq:tl5-hfphi-identity]]. ∎

**Lemma {#lem:tl5-hfphi-residual}** (The residual in the frame F^Φ.) Let the setting, the numbers B_(ab,β) and B^Ξ be
as in [[lem:tl5-hfxi-residual]], and F^Φ as in [[lem:tl5-hfphi-frame]]. For multi-indices α and γ in (u, v, x) and
i = 1, 2 put, as functions of (u, v) ∈ V, with P₁ := P, P₂ := Q and the suprema over −1 < x < 1 at (u, v),

    n_α := Σ_(b≤α₁) μ^((α₁−b)/2) |t_(α₁b)| |h′|^(−α₂),
    p^(i)_γ := Σ_(γ′≤γ) (γ!/(γ′! (γ − γ′)!)) μ^(|γ−γ′|/2) (sup |∂^(γ−γ′) e^(2P_i)| + sup |∂^(γ−γ′) e^(−2S)|) n_(γ′).

For a word J of length k ≤ k₀, a point of V × S³ with |x| < 1, one of the eight functions r_q and a multi-index α of
order |α| ≤ k, put

    c^(q,α)_MN := |Σ_U a^U_α (ℒ^(J∖U) 𝒲_q)(F^Φ_M, F^Φ_N)|,      M, N ∈ {0, …, 4},

the sum over the U ⊂ {1, …, k} with |U| ≥ |α|. Let z_(q,α) := μ^((k−|α|)/2) n_α for the six r_q among the f̃_ab; for
r_q = Δ₁/(1 + x) (i = 1) and r_q = Δ₂/(1 − x) (i = 2) let z_(q,α) := μ^((k−|α|−1)/2) (α₃ + 1)⁻¹ p^(i)_(α⁺) if |α| < k,
with α⁺ := (α₁, α₂, α₃ + 1), and z_(q,α) := min(α₃ + 1, 2) p^(i)_α/(1 ± x) if |α| = k, with the sign + for i = 1. Put

    𝒴^Φ_MN := Σ_q Σ_(|α|≤k) z_(q,α) c^(q,α)_MN,    𝒢^Φ_J(V) := sup (Σ_(M,N) (𝒴^Φ_MN)²)^(1/2),   {#eq:tl5-hfphi-residual}

the supremum over the points of V × S³ with |x| < 1, except that for J = ∅ the numbers 𝒴^Φ_33 and 𝒴^Φ_44 of the slots
(e_1, e_1) and (e_2, e_2) are replaced by ρ⁻¹.

(a) At every point of V × S³, μ^(k/2) |ℒ^J R̂ic| ≤ 𝒢^Φ_J(V) B^Ξ, and 𝒢^Φ_J(V) ≤ 𝒢_J(V). For J = ∅,

    𝒢^Φ_∅(V) = sup ρ⁻¹ (4|T|⁻⁴ + |T|⁴/4 + w (4|T|⁻² + |T|²) + 5)^(1/2),

the supremum over the points of V × S³ with |x| < 1.

(b) Parts (b), (c) and (d) of [[lem:tl5-hfxi-residual]] hold with the numbers 𝒢^Φ_J(V) and 𝒢^Φ_J(V_ℓ) in place of
𝒢_J(V) and 𝒢_J(V_ℓ), and with

    𝒢^Φ_(j′)(V) := sup (Σ_(|J|=j′) Σ_(M,N) (𝒴^Φ_MN)²)^(1/2)

in place of 𝒢_(j′)(V), the supremum over the points of V × S³ with |x| < 1 and the numbers 𝒴^Φ_MN formed for each word
J of length j′, and with 𝒢^q, 𝒢_ℓ and 𝒢 formed from these in the same way. Moreover 𝒢^Φ_(j′)(V) ≤ (Σ_(|J|=j′)
𝒢^Φ_J(V)²)^(1/2) ≤ 𝒢_(j′)(V).

(c) Let the sets V_ℓ and the numbers B^Ξ_ℓ be as in (d) of [[lem:tl5-hfxi-residual]], with 1 in place of μ, and ϱ̄ ≥ 0.
If B^Ξ_ℓ ≤ ϱ̄/(2 max_(|J|≤N−1) 𝒢^Φ_J(V_ℓ)) for every ℓ, the numbers 𝒢^Φ_J(V_ℓ) formed with 1 in place of μ, then ϱ(p)
≤ ϱ̄ at every p ∈ D^κ.

*Proof.* (a) Fix a point with |x| < 1 and (u, v) ∈ V. As in the proof of (a) of [[lem:tl5-hfxi-residual]], ∂^α f̃_ab =
Σ_(b≤α₁) t_(α₁b) h′^(−α₂) ∂_t^b ∂_σ^(α₂) ∂_x^(α₃) f̃_ab, and at (u, v, y), |y| < 1, each derivative on the right is at
most μ^(−(b+α₂+α₃)/2) B^Ξ in absolute value; so μ^(|α|/2) |∂^α f̃_ab(u, v, y)| ≤ n_α(u, v) B^Ξ for |α| ≤ k₀. With
this in place of the suprema, the Leibniz rule there gives μ^(|γ|/2) |∂^γ Δ_i(u, v, y)| ≤ p^(i)_γ(u, v) B^Ξ for |γ| ≤
k₀ and |y| < 1. Reordering the finite sum [[eq:tl5-hf-residual-lie]] and evaluating it on (F^Φ_M, F^Φ_N),

    (ℒ^J R̂ic)(F^Φ_M, F^Φ_N) = Σ_q Σ_(|α|≤k) (∂^α r_q) Σ_U a^U_α (ℒ^(J∖U) 𝒲_q)(F^Φ_M, F^Φ_N),

with U as in c^(q,α)_MN, so |(ℒ^J R̂ic)(F^Φ_M, F^Φ_N)| ≤ Σ_q Σ_α |∂^α r_q| c^(q,α)_MN. For the six f̃_ab, μ^(k/2) |∂^α
r_q| ≤ μ^((k−|α|)/2) n_α B^Ξ = z_(q,α) B^Ξ. For r_q = Δ₁/(1 + x) and |α| < k, the first inequality of
[[lem:tl5-hf-residual]] (d) and the bound of ∂^(α⁺)Δ₁, |α⁺| ≤ k ≤ k₀, give μ^(k/2) |∂^α r_q| ≤ z_(q,α) B^Ξ. For |α| = k
only U = {1, …, k} enters, where ℒ^(J∖U) 𝒲_q = 𝒲_q = 2R² (K₁₂^♭)²/ρ. As K₁₂^♭ = ((1 + x)/2) dφ1 vanishes on E_±, e_x and
e_2, and e^(2A) = R² e^(2P) (1 + x)/2, the only component of 𝒲_q in F^Φ that is not zero is 𝒲_q(e_1, e_1) = ρ⁻¹ (1 + x)
e^(−2P). If α₃ = 0, (1 + x) ∂^α(Δ₁/(1 + x)) = ∂^α Δ₁, as ∂_u and ∂_v do not act on (1 + x)⁻¹; if α₃ ≥ 1, (1 +
x) |∂^α(Δ₁/(1 + x))| ≤ 2 sup_y |∂^α Δ₁(u, v, y)| by the second inequality of (d) there. In both cases the product
μ^(k/2) |∂^α r_q| c^(q,α)_MN is at most min(α₃ + 1, 2) p^(1)_α (1 + x)⁻¹ c^(q,α)_MN B^Ξ, which is z_(q,α) c^(q,α)_MN B^Ξ.
Likewise for Δ₂/(1 − x), with K₃₄^♭, e_2, Q and 1 − x. Hence μ^(k/2) |(ℒ^J R̂ic)(F^Φ_M, F^Φ_N)| ≤ 𝒴^Φ_MN B^Ξ. For J = ∅
and the replaced slots, R̂ic(e_1, e_1) = f̃_11/ρ and R̂ic(e_2, e_2) = f̃_22/ρ by [[eq:tl5-residual]], at most ρ⁻¹ B^Ξ in
absolute value. By [[lem:tl5-hfphi-frame]], μ^(k/2) |ℒ^J R̂ic| ≤ (Σ_(M,N) (𝒴^Φ_MN)²)^(1/2) B^Ξ ≤ 𝒢^Φ_J(V) B^Ξ at the
point. The points with |x| < 1 are dense in V × S³ and ℒ^J R̂ic is continuous, which gives the first claim.

For the second, fix again a point with |x| < 1. By Minkowski's inequality in the components and |A|² = Σ A(F^Φ_M,
F^Φ_N)², (Σ_(M,N) (𝒴^Φ_MN)²)^(1/2) ≤ Σ_q Σ_α z_(q,α) Σ_U |a^U_α ℒ^(J∖U) 𝒲_q|. Each term z_(q,α) |a^U_α ℒ^(J∖U) 𝒲_q|
is at most the term 𝒴_(q,U,α) of [[eq:tl5-hfxi-residual]]: n_α ≤ 𝒩_α and p^(i)_γ ≤ 𝒫^(i)_γ, whose suprema are over
larger sets; and for |α| = k and r_q = Δ_i/(1 ± x), |𝒲_q| = ρ⁻¹ (1 ± x) e^(−2P_i) by [[lem:tl5-hf-residual]] (b), so
z_(q,α) |a^U_α 𝒲_q| = min(α₃ + 1, 2) p^(i)_α |a^U_α ρ⁻¹ e^(−2P_i)| ≤ 2 sup |a^U_α ρ⁻¹ e^(−2P_i)| 𝒫^(i)_α. For J = ∅ the
replaced numbers are at most those they replace: the term of Δ₁/(1 + x) in 𝒴^Φ_33 is z_(q,0) c^(q,0)_33 = p^(1)_0 ρ⁻¹
e^(−2P) ≥ ρ⁻¹, as p^(1)_0 ≥ e^(2P) at the point and a^∅_0 = 1, and likewise for 𝒴^Φ_44. So the root is at most the sum
of the 𝒴_(q,U,α), which is 𝒢_J(V), and so is its supremum.

For J = ∅ the only terms are those with U = ∅ and α = 0, with z_(q,0) = 1 for the six f̃_ab. By
[[eq:tl5-hf-residual]], ρ𝒲_q for these is dv², 4Ω̂² du dv, 4Ω̂⁴ du², R e^(−S) dv (dx − b du), 2Ω̂² R e^(−S) du (dx −
b du) and (R² e^(−2S)/4) ((dx − b du)²/w + 2(1 + x) dφ1² + 2(1 − x) dφ2²), as 4γ₀ = dx²/w + 2(1 + x) dφ1² + 2(1 − x)
dφ2² and b = ws. On F^Φ, dv takes the values √2/|T| on E_+ and 0 on the others, du the value |T|/(2√2 Ω̂²) on E_− and
0 on the others, and dx − b du the value e^(−ζ) on e_x and 0 on the others; and R e^(−S) e^(−ζ) = 2√w. So the nonzero
𝒴^Φ_MN are 2|T|⁻² ρ⁻¹ at (E_+, E_+), ρ⁻¹ at (E_+, E_−), |T|² ρ⁻¹/2 at (E_−, E_−), (√2/|T|) √w ρ⁻¹ at (E_+, e_x),
(|T|/√2) √w ρ⁻¹ at (E_−, e_x), ρ⁻¹ at (e_x, e_x), (e_1, e_1) and (e_2, e_2), and the same at the transposed slots; the
sum of their squares gives the formula for 𝒢^Φ_∅(V).

(b) Let J have length j′ ≤ N ≤ k₀. At a point of V × S³ with |x| < 1 the proof of (a) gives μ^(j′/2) |ℒ^J R̂ic| ≤
(Σ_(M,N) (𝒴^Φ_MN)²)^(1/2) B^Ξ, with the numbers 𝒴^Φ_MN of J at that point. Squaring and adding over the words of length
j′, (Σ_(|J|=j′) |ℒ^J(2R̂ic)|²)^(1/2) ≤ 2μ^(−j′/2) 𝒢^Φ_(j′)(V) B^Ξ at that point, and so at every point of the closure of
V × S³ in 𝒪, the left side being continuous there. The proof of (b) of [[lem:tl5-hfxi-residual]] uses 𝒢_(j′)(V) only
through this inequality; that of (c) there uses (a) and the proof of (b), on the closures of the sets V_ℓ; and that of
(d) uses (a) only. So with (a) here they hold as stated. At each point the sum over J of Σ_(M,N) (𝒴^Φ_MN)² is at most
Σ_J 𝒢^Φ_J(V)², which gives the first inequality, and (a) gives the second.

(c) By (b), (d) of [[lem:tl5-hfxi-residual]] holds with 𝒢^Φ_J: ϱ(p) ≤ 2 max_ℓ max_(|J|≤N−1) 𝒢^Φ_J(V_ℓ) B^Ξ_ℓ ≤ ϱ̄. ∎

**Remark {#rem:tl5-hfphi-what}** (What changes.) The bound of [[lem:tl5-hfphi-residual]] differs from that of
[[lem:tl5-hfxi-residual]] in five steps of the proof. The norm of a sum of terms is taken through its components in F^Φ,
where it is the root of the sum of their squares, in place of the sum of the norms of the terms. The terms that multiply
one derivative ∂^α r_q are added before their absolute values are taken. The chart factors n_α and p^(i)_γ, the
coefficients a^U_α and the tensor factors are taken at one point, so a single supremum is taken where
[[eq:tl5-hfxi-residual]] multiplies suprema; and a covering in (c) of [[lem:tl5-hfxi-residual]] by smaller sets, each
with the chart and the numbers B^Ξ_ℓ of a larger one, brings that supremum closer to the values at the points. The
squares over the words of one length are added at one point, so the words need not take their largest values at the same
point. And for α₃ = 0 the factor 2 of the second inequality of [[lem:tl5-hf-residual]] (d) is 1. At J = ∅ the bound is
the identity [[eq:tl5-hfphi-identity]] with every |f̃_ab| replaced by B^Ξ; its factors 2|T|⁻², |T|²/2, (√2/|T|)√w and
(|T|/√2)√w come from l = (|T|/√2) E_+ and n̂ = (√2/|T|) E_−, the vectors of the residual's frame against the unit vectors
of the norm k, so they belong to the norm and not to the bound. The scales of the chart may be chosen for each set V
after the numbers B_(ab,β) are known: dividing t by a positive constant multiplies each t_(ab) by its (−b)-th power,
multiplying h′ by a positive constant multiplies |h′|^(−α₂) by its (−α₂)-th power, and B_(ab,β) times the β₁-th power of
the first constant and the β₂-th power of the second may then be taken for B_(ab,β), by the chain rule. The triangle
inequality remains across the functions r_q and across the multi-indices α, whose derivatives the numbers B_(ab,β) bound
one by one. None of these statements changes a constant or a closing condition.
