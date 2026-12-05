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
b∂_x)/(2Ω̂²) = ê₃/(2Ω̂²), and tangent to the leaf, b being the shift of ĝ and Ω̂² = e^(2W) for its field W. So they are
a ĝ-orthonormal frame of the leaf, and with them F := (E₀, E₁, e_x, e_1, e_2) is the frame of [[def:tl5-hf-frame]], in
which |A|² = Σ A(F_M, F_N)². The frame F^Φ is the image of F under the orthogonal matrix that acts on the first two
vectors by (1, 1; 1, −1)/√2 and fixes the others, so it is k-orthonormal, and the components of A in F^Φ are those in F
transformed by this matrix in each slot, which keeps the sum of their squares. By [[eq:tl5-hf-null-pair]] and |T| = 2√c
Ω̂, l = ê₄ = √c Ω̂ (E₀ + E₁) = (|T|/√2) E_+ and n̂ = (E₀ − E₁)/(2√c Ω̂) = (√2/|T|) E_−. By [[def:tl5-residual]],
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
(e_1, e_1) and (e_2, e_2) are replaced by ρ⁻¹, here and in (b).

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
μ^(k/2) |∂^α r_q| c^(q,α)_MN is at most min(α₃ + 1, 2) p^(1)_α (1 + x)⁻¹ c^(q,α)_MN B^Ξ, which is z_(q,α) c^(q,α)_MN
B^Ξ. Likewise for Δ₂/(1 − x), with K₃₄^♭, e_2, Q and 1 − x. Hence μ^(k/2) |(ℒ^J R̂ic)(F^Φ_M, F^Φ_N)| ≤ 𝒴^Φ_MN B^Ξ. For
J = ∅ and the replaced slots, R̂ic(e_1, e_1) = f̃_11/ρ and R̂ic(e_2, e_2) = f̃_22/ρ by [[eq:tl5-residual]], at most ρ⁻¹
B^Ξ in absolute value. By [[lem:tl5-hfphi-frame]], μ^(k/2) |ℒ^J R̂ic| ≤ (Σ_(M,N) (𝒴^Φ_MN)²)^(1/2) B^Ξ ≤ 𝒢^Φ_J(V) B^Ξ at
the point. The points with |x| < 1 are dense in V × S³ and ℒ^J R̂ic is continuous, which gives the first claim.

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
V in 𝒪 times S³, the left side being continuous there. The proof of (b) of [[lem:tl5-hfxi-residual]] uses 𝒢_(j′)(V) only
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
the identity [[eq:tl5-hfphi-identity]] with every |f̃_ab| replaced by B^Ξ; its factors 2|T|⁻², |T|²/2, √2/|T| and |T|/√2
come from l = (|T|/√2) E_+ and n̂ = (√2/|T|) E_−, the vectors of the residual's frame against the unit vectors of k,
and √w from f_lx = √w f̃_lx and f_nx = √w f̃_nx, so they belong to the norm and not to the bound. The scales of the
chart may be chosen for each set V after the numbers B_(ab,β) are known: dividing t by a positive constant multiplies
each t_(ab) by its (−b)-th power, multiplying h′ by a positive constant multiplies |h′|^(−α₂) by its (−α₂)-th power, and
B_(ab,β) times the β₁-th power of the first constant and the β₂-th power of the second may then be taken for B_(ab,β),
by the chain rule. The triangle inequality remains across the functions r_q and across the multi-indices α, whose
derivatives the numbers B_(ab,β) bound one by one. None of these statements changes a constant or a closing condition.

### Placement

This part, the comparison and the crosswalk rows below are instructions and notes for merging; they are not chapter text.
Old texts are quoted exactly from chapters/87-ten-l5.md at HEAD 453f8e61, the chapter unchanged since dc40126f, where
sec:tl5-hfxi is merged with lem:tl5-hfxi-theta (Section 57.38 at 87:9897–10466, the chapter 10,466 lines, md5
bc1425dd). Line numbers serve only to find the place.

*1. Where the section goes.* The section above, from its heading (label sec:tl5-hfphi) through the last line of
[[rem:tl5-hfphi-what]], is inserted at the end of [[ch:ten-l5]], after the last line of [[rem:tl5-hfxi-what]] (line
10467, as changed by item 2), with one blank line before it, as a sibling "###" section. No number already printed
changes.

*2. The last line of [[rem:tl5-hfxi-what]] (line 10466).* Old:

bounds of Ψ_I, D̂Ψ_I and H on N. None of these statements changes a constant or a closing condition.

New (one line added, of 113 characters, 95 after the labels resolve; the old line is unchanged):

bounds of Ψ_I, D̂Ψ_I and H on N. None of these statements changes a constant or a closing condition.
[[sec:tl5-hfphi]] bounds the Lie derivatives of the residual component by component ([[lem:tl5-hfphi-residual]]).

*3. Nothing else changes.* No earlier text is edited, and nothing in the section changes a statement of
[[sec:tl5-hfxi]]: [[lem:tl5-hfphi-residual]] (b) states that (b), (c) and (d) of [[lem:tl5-hfxi-residual]] hold with the
new numbers, by their own proofs. The section uses lem:tl5-hfxi-residual, lem:tl5-hf-residual, def:tl5-hf-frame and
def:tl5-residual, and nothing of lem:tl5-hfxi-thresholds, lem:tl5-hfxi-rates, lem:tl5-hfxi-data, lem:tl5-hfxi-choices or
lem:tl5-hfxi-theta; lem:tl5-hfxi-residual and the residual sentences of the opening of sec:tl5-hfxi and of
rem:tl5-hfxi-what are byte-identical at 453f8e61 to the text this section was written against. Merged at HEAD 453f8e61
the section is Section 57.39, with Lemmas 57.307 and 57.308, Remark 57.309 and the displays (57.219) and (57.220), and
the chapter has 10,614 lines, the section at 87:10469–10614. If another section is merged after sec:tl5-hfxi first, this
one comes after it: the pointer line of item 2 then goes after the last line of that section's last remark, and these
numbers shift by its count; nothing in this section refers to it.

*4. The Θ theorems.* The sharpening is not stated for the ψ theorems alone. Like lem:tl5-hfxi-residual, which the
opening of sec:tl5-hfxi lists among the facts concerning objects common to all the theorems, it bounds the error
𝒮[s_N[2R̂ic]] and the number ϱ of lem:tl5-hf-linfty, and the section's opening says that it serves thm:tl5-hfpsi4,
thm:tl5-hfpsi, thm:tl5-hftheta4 and thm:tl5-hftheta alike.

*5. Round 24.* P-GRD24 (sec:tl5-hfpi), which is merged after this section, provides for it in its Placement (item 5): its
pointer line, unchanged, goes after the last line of [[rem:tl5-hfphi-what]] in place of that of rem:tl5-hfxi-what, with
one blank line and then its section, and its numbers rise by this section's counts: one section, three numbered
statements, two displays and 148 lines. Merged in that order at HEAD 453f8e61 it is Section 57.40, with Lemmas
57.310–57.314, Definition 57.315, Theorems 57.316 and 57.317 and Remark 57.318, and the chapter has 11,019 lines; with
both sections merged, lint reports 0 hits (5,464 labels) and the assembly check 0 problems. The two sections share no
label and no new symbol; P-GRD24 uses Φ_Z for a family of 2-tensor fields inside one lemma, never as an index, and its
residual enters only through ϱ(p), which this section bounds through (c) of [[lem:tl5-hfphi-residual]] without changing
its definition, so P-GRD24 needs no re-basing.

### Comparison and measurements

Not chapter text. [[lem:tl5-hfphi-residual]] acts on the constant of [[lem:tl5-hfxi-residual]] and on nothing else: the
numbers B_(ab,β), B^Ξ, the charts, the coverings and the forms of (b), (c) and (d) there are kept, and the new numbers
are at most the old ones, 𝒢^Φ_J(V) ≤ 𝒢_J(V) and 𝒢^Φ_(j′)(V) ≤ 𝒢_(j′)(V), so every statement made with the old numbers
stays true and holds with the new ones. No closing condition, threshold or rate changes; the gain is in the targets f
and ϱ_t that Appendix C must meet.

**Containment, exactly where.**
- 𝒢^Φ_J(V) ≤ 𝒢_J(V): the second paragraph of the proof of (a) (Minkowski in the components, then each term
  z_(q,α) |a^U_α ℒ^(J∖U) 𝒲_q| ≤ 𝒴_(q,U,α); n_α ≤ 𝒩_α and p^(i)_γ ≤ 𝒫^(i)_γ pointwise; at |α| = k the factor
  min(α₃ + 1, 2) ≤ 2; at J = ∅ the replaced slots).
- 𝒢^Φ_(j′)(V) ≤ (Σ_(|J|=j′) 𝒢^Φ_J(V)²)^(1/2) ≤ 𝒢_(j′)(V): the last sentence of the proof of (b).
- (b), (c), (d) of lem:tl5-hfxi-residual: their proofs use the constant only through the pointwise bound of (a) (for
  (d)) and through (Σ_J |ℒ^J(2R̂ic)|²)^(1/2) ≤ 2μ^(−j′/2) 𝒢_(j′) B^Ξ (for (b), and (c) through the proof of (b)); the
  proof of (b) here supplies both with the new numbers. (c) of lem:tl5-hfphi-residual is (d) there read as a condition
  on the B^Ξ_ℓ.

**The letter Φ.** Section letters taken are none, 4, g, s, t, q, v, w, x, y, z, p, u, d, e, c, f, k, n, r, a, j, ψ, Θ
and Ξ; χ is reserved. Φ occurs in chapter 87 as a symbol, and as an index only of the numbers a_Φ, r_Φ, 𝔫_Φ, E_Φ, R_Φ
of a low quantity Φ (87:6039–6226), never as a superscript: the map Φ of the first sections, Φ_αβ of eq:tl5-wg-form,
the primitives Φ_o, Φ_i of the weight in lem:tl5-hf-identity and after (87:3791–3958), the factors Φ, Φ₁, Φ₂ of products
in the later sections and those low quantities; no "^Φ" occurs. The new symbols F^Φ, E_±, n_α, p^(i)_γ, c^(q,α)_MN,
z_(q,α), 𝒴^Φ_MN, 𝒢^Φ_J, 𝒢^Φ_(j′) occur nowhere in chapter 87 (checked by grep), and of Appendix C's new symbols
𝒢^ϱ_ij, ϱ_ij and B^Ξ_ij none occurs in P-APPC2. |T| of def:tl5-hf-frame is used for the length of l and n̂ in place
of a new letter; λ (the wavelength and λ_M), ϑ, 𝒵, 𝒦 and Ω are in use and were avoided. The labels are ASCII (prefix
tl5-hfphi). B^Ξ_ij renames Appendix C's B_ij, which R-P-RIG0 notes beside the box B_ij of def:appc-layout; it occurs
only in sec:appc-outcomes and in the new eq:appc-target paragraph. P-GRD24, which is merged after this section, takes
Π with the prefix tl5-hfpi, a different string from tl5-hfphi, and uses Φ_Z for a family of 2-tensor fields inside
lem:tl5-hfpi-column and its uses, never as an index; none of the new symbols above occurs in it (checked by grep at
453f8e61).

**What each lever became.**
1. *The decomposition.* Taken, as far as it goes. In the k-orthonormal frame F^Φ = (E_+, E_−, e_x, e_1, e_2) each of the
   eight tensors 𝒲_q of eq:tl5-hf-residual has one component (𝒲_xx three diagonal ones), so at J = ∅ the decomposition
   is orthogonal and |R̂ic| is the root sum of squares of eq:tl5-hfphi-identity, exactly. For J ≠ ∅ the Lie derivatives
   spread each 𝒲_q over several components; the lemma bounds each component of ℒ^J R̂ic and takes the root sum of
   squares over the 25 slots (Minkowski gives back the old sum). The triangle inequality over U is avoidable: the terms
   with one (q, α) multiply the same ∂^α r_q and are added before the absolute value (c^(q,α)_MN). Across q and α it is
   not: the certificates bound each derivative of each f̃_ab separately and fix no sign, so a component's bound must
   add the terms. No frame makes the ℒ^J 𝒲_q orthogonal for all J at once.
2. *The frame factors.* Not artefacts: 2|T|⁻² = 1/(2cΩ̂²) on f̃_ll, |T|²/2 on f̃_nn, (√2/|T|)√w and (|T|/√2)√w on f̃_lx,
   f̃_nx are the k-lengths of l and n̂ against the unit vectors E_±, i.e. the closing's own norm, and the identity holds
   with equality. What was an artefact is that the triangle inequality over q attached the norm of each whole 𝒲_q to
   its term, and the old program's √15 ρ⁻¹, which leaves the factors out and is not a bound. The residual's
   components are taken in its own frame (l, n̂, e_x, e_1, e_2), where the factors are absent (the f̃_ab), and the
   conversion to the closing's frame is made once, slot by slot, with the exact factor: that is lem:tl5-hfphi-frame
   and the frame form of lem:tl5-hfphi-residual.
3. *The chart near u*.* No change of Appendix C's element charts is proposed. (i) Near u* the growth of t′ is
   cancelled: a T-letter brings c ê₃, so its u-derivative enters with c t′, and for Appendix C's charts (ξ = arsinh((u
   + 1)/a), t = (ξ − m_i)/h_i) c|t′| ≤ (1 + |u|)/(2u²h_i) ≤ 1/h_i on u ≤ −1; on the use intervals its largest values
   are 0.27, 0.58 (D_A), 0.33, 0.66 ((2, D*)) and 0.28, 0.66, 0.99 ((1, D*)), against 1/h_i of 0.76–1.65. With the
   chart factors taken at the point (n_α, p^(i)_γ) this is what the bound sees. (ii) A rescaled chart moves factors
   between the conversion and the certificates term by term (t → t/λ: t_(ab) → λ^(−b) t_(ab), B_(ab,β) → λ^(β₁)
   B_(ab,β)), so it changes nothing in a product B_(ab,β) n_α; it acts only through B^Ξ, the maximum over the orders of
   μ^(|β|/2) B_(ab,β), and can lower the bound only where those are unbalanced across orders. The remark states that
   the scales may be chosen per set after the certificates are known; the gain cannot be measured before the
   certificates are entered. (iii) What RIG-S1 read as growth with t′ (10^0.1 at u = −10 to 10^3.7 at u = −1.26) is
   the growth of ρ⁻¹ = √72/R⁴ and of 1/(2cΩ̂²) toward u*: the maximising words of 𝒢_J(1) at |J| = 3, at the two nodes
   examined in each row (global chart, v0 and v4), are K13·K13·K13, which carry no u-derivative. Measured below: the
   element charts raise 𝒢_j at small μ against RIG-S1's global chart (h = 2.25, h′ = 3/2), and leave the ϱ_t factor
   unchanged.
4. *The order of sups and products.* Taken twice. The chart factors, the a^U_α and the tensor factors are taken at one
   point and one supremum is taken of the whole expression (in eq:tl5-hfxi-residual each term is a product of
   suprema); and the squares over the words of one length are added at one point before the supremum (𝒢^Φ_(j′) of
   (b)), which lem:tl5-hfxi-residual takes word by word. The cells of (c) may be any open subsets of an element with
   its chart and certificate, so finer coverings bring the cell function toward the pointwise value.
5. *ϱ_t.* Stated on the f̃_ab with the factor, per element: ϱ_ij := ϱ_t/(2𝒢^ϱ_ij), 𝒢^ϱ_ij := max_(|J|≤3) 𝒢^Φ_J on the
   element's interior with its chart and μ = 1, ϱ_t staying one tenth of the bound of ϱ that the closing needs
   (lem:tl5-hfphi-residual (c), from (d) of lem:tl5-hfxi-residual, which takes the maximum over the cells of the
   products). The certificate B^ϱ_ij is then held directly against a number of its own element, and the elements away
   from u* get the larger allowance their own factor permits. A target on the converted quantity |ℒ^J(2R̂ic)| would
   need a certificate of that quantity, which Appendix C's elements do not produce: they certify chart derivatives of
   the f̃_ab. f is restated in the same way (2f 𝒮₀[𝒢] one tenth of the bound of 𝒮[s₄[2R̂ic]]), with its per-element
   form f_ij unchanged.

**Measurements (floating point, at lattice nodes; not certified).** RIG-S1's engine, copied: the same jets, the same
eight 𝒲_q, Lie derivatives and a^U_α, the same lattice (13 t-rows at u = −10, −9.28, −7.49, −5.41, −3.67, −2.50, −1.81,
−1.45, −1.26, −1.17, −1.12, −1.10, −1.1 × 10 v-nodes, with the row u = −2 for D_A), the supremum over S³ by 9 x-nodes,
16 phases and their orbit images. The engine's v0 reproduces RIG-S1's numbers to 4.4 × 10⁻¹⁶ (relative). The variants v0
to v4w, each an upper bound at the sampled points of the next, and v5, at most v4 there; each at a node an upper bound
of μ^(k/2)|ℒ^J R̂ic|/B^Ξ there (v4w of the root of the sum of its squares over the words of one length):
- v0: eq:tl5-hfxi-residual as RIG-S1 evaluated it, each term the product of the suprema of its factors over the node's
  points;
- v1: eq:tl5-hfxi-residual as stated, the supremum of each product (at three pairs of nodes, below);
- v2: one point and one supremum (lever 4, first half): the sum of the products at the point, then the supremum;
- v3: v2 in the frame F^Φ (levers 1 and 2): per component the sum of the terms, then the root sum of squares;
- v4: v3 with min(α₃ + 1, 2) in place of 2 and the slots (e_1, e_1), (e_2, e_2) of J = ∅ at ρ⁻¹;
- v4w: v4 with the words of one length added at the point (lever 4, second half; 𝒢^Φ_(j′) of (b));
- v5: v4 with the terms of one (q, α) added before the absolute value, as c^(q,α)_MN, for k ≤ 3 (at three pairs of
  nodes, below).
At a node, with the same sampled points, the expression whose supremum is 𝒢^Φ_J is v5, and the one whose supremum is
𝒢^Φ_(j′) is v5 with the words added at the point; these are at most v4 and v4w. So the falls from v0 measured with v4
and v4w are lower bounds of the lemma's falls from v0 at the sampled points. They are not lower bounds of its gains
over eq:tl5-hfxi-residual as stated (v1), which lies below v0: see v1 and v5 below. The charts: "g" is RIG-S1's global
chart (h = 2.25, h′ = 3/2), "e" Appendix C's element charts, per node the largest over the elements whose use interval
holds it (the certificates are in the element charts, so "e" is the honest baseline; "g" is RIG-S1's). 𝒞_f = 2𝒮₀[𝒢]
by RIG-S1's level computation (G0w's choices, variant H, the program's 𝔮_(jj′)) with the conversion lattice replaced,
everything else fixed; f ∝ 1/𝒞_f at fixed choices, so the gain on f is the fall of log₁₀ 𝒞_f. ϱ_t's factor is 2 max over
the nodes with u ≤ u* of max_(|J|≤3) 𝒢_J(1).

**𝒞_f per case** (log₁₀; the gain on f is the fall; differences are those of the printed entries). "RIG-S1" is RIG-S1's
engine with its global chart, re-run with the level computation's current interpolation of 𝒢_j (as a ratio to the old
factor): this reproduces RIG-S1's 4.772 (1, D_A), 4.761 (2, D_A) and 5.313 (2, D*) exactly; its printed 5.417 (1, D*)
was formed before that interpolation was introduced (its own records say so), and the same chunks give 5.387 now. D_A is
formed on the lattice with the row u = −2. The global chart "g" was run for seed 1 only.

    case      old    RIG-S1   v0 e    v2 e    v3 e    v4 e    v4w e   v4w g   e: v0 → v4w   against RIG-S1
    (1, D_A)  3.747  4.772    4.992   4.860   4.563   4.563   4.256   4.002   −0.736        −0.516
    (2, D_A)  3.740  4.761    4.979   4.849   4.551   4.551   4.168   –       −0.811        −0.593
    (1, D*)   4.277  5.387    5.681   5.536   5.239   5.238   4.893   4.535   −0.788        −0.494
    (2, D*)   4.239  5.313    5.523   5.395   5.091   5.091   4.712   –       −0.811        −0.601

"old" is the old program's factor (7^(j′/2) √15 ρ⁻¹ in place of 𝒢_(j′)), which is not a bound; the excess over it falls
from RIG-S1's 1.03, 1.02, 1.11 and 1.07 decades (in the order of the table) to 0.51, 0.43, 0.62 and 0.47 with v4w e, and
to 0.25 and 0.26 in the two seed-1 cases with v4w g. By lever, on 𝒞_f (seed 1, D_A / D*): one point and one supremum (v0
→ v2) −0.132 / −0.145; the frame form (v2 → v3) −0.297 / −0.297; the factor 1 for α₃ = 0 and the exact slots at J = ∅ (v3
→ v4) −0.000 / −0.001; the words at one point (v4 → v4w) −0.307 / −0.345. Seed 2: −0.130 / −0.128, −0.298 / −0.304, 0.000
/ 0.000 and −0.383 / −0.379.

**ϱ_t's factor** 2 max_(|J|≤3) 𝒢_J(1) (log₁₀), over the nodes with u ≤ u*:

    case      v0      v2      v3      v4      gain
    (1, D_A)  2.799   2.537   2.187   2.187   −0.612
    (2, D_A)  2.799   2.537   2.187   2.187   −0.612
    (1, D*)   4.470   4.156   3.966   3.966   −0.504
    (2, D*)   4.046   3.804   3.492   3.492   −0.554

The factor is the same in every chart (its maximising words are K13·K13·K13 at every row, which carry no u- or
v-derivative), and v4w does not change it (a maximum over the words commutes with the supremum). Per element (v0 → v4),
the numbers 2𝒢^ϱ_ij that eq:appc-target divides by:
- (1, D_A), layout A: (1, 1) 1.143 → 0.527, (1, 2) 0.935 → 0.324, (2, 1) 2.799 → 2.187, (2, 2) 2.430 → 1.830;
- (1, D*), layout of (1, D*): (1, 1) 1.787 → 1.172, (1, 2) 1.514 → 0.907, (2, 1) 3.381 → 2.777, (2, 2) 3.028 → 2.452,
  (3, 1) 4.046 → 3.492, (3, 2) 4.470 → 3.966;
- (2, D_A), layout A: (1, 1) 1.143 → 0.527, (1, 2) 0.911 → 0.296, (2, 1) 2.799 → 2.187, (2, 2) 2.350 → 1.745;
- (2, D*), layout of (2, D*): (1, 1) 2.799 → 2.187, (1, 2) 2.350 → 1.745, (2, 1) 4.046 → 3.492, (2, 2) 3.618 → 3.017.
So per element the allowance ϱ_ij exceeds the single ϱ_t/(2 max 𝒢) by the difference to the case's largest: up to 1.86
and 1.89 decades in the two D_A cases, 3.06 in (1, D*) and 1.75 in (2, D*), at the elements far from u*; at the worst
element only the 0.50–0.61 of the bound itself is gained. The maximum in D_A is the same for both seeds to the digits
shown; the elements (i, 2) differ.

**The chart** (seed 1). The element charts raise 𝒞_f against RIG-S1's global chart by 0.220 (v0) and 0.254 (v4w) in (1,
D_A), by 0.294 and 0.358 in (1, D*). The global chart is the element chart rescaled as the remark allows (t divided by
h_g/h_i, h′ multiplied by (3/2)/h′_j, both constants > 1), so "v4w g" is the conversion with that rescaling; it is usable
with the certificates multiplied by (h_g/h_i)^(β₁) ((3/2)/h′_j)^(β₂), and it gains its 0.25 / 0.36 decades on f less the
rise of B^Ξ under that multiplication, which is zero when, after it, the largest weighted certificate is still one with
β₁ = β₂ = 0. The certificates decide; they are not yet entered.

**What the nodes say about the order of the bound.** Against the old factor, the largest over the nodes of log₁₀ of the
ratio of 2𝒢_j to 7^(j/2) 2√15 ρ⁻¹ (j = 0, …, 4), from v0 e to v4w e: (1, D_A) 0.67, 1.00, 1.17, 1.27, 1.34 to 0.03, 0.62,
0.71, 0.74, 0.76; (2, D_A) 0.65, 0.98, 1.15, 1.26, 1.33 to 0.03, 0.39, 0.46, 0.50, 0.53; (1, D*) 0.80, 1.13, 1.35, 1.51,
1.64 to 0.38, 0.62, 0.70, 0.73, 0.81; (2, D*) 0.79, 1.09, 1.26, 1.36, 1.44 to 0.38, 0.52, 0.58, 0.62, 0.64. At J = ∅ the
exact bound of eq:tl5-hfphi-identity is within 0.03 decades of √15 ρ⁻¹ in D_A and 0.38 above it in D*, where |T| = 2√c Ω̂
is small near u* (c(u*) = 0.087 at u* = −1.1).

**v1 and v5 at three pairs of nodes** (seed 1, the nodes v = 1.74 and 2.26 of the rows u = −10, −2.50 and −1.12, element
charts, the case's μ; log₁₀ of the larger of the pair). The lemma of sec:tl5-hfxi as stated (v1) lies below v0 by 0.04,
0.06 and 0.07 at k = 2, 3 and 4, and above v2 by 0.045–0.068: taking each supremum of a product whole gives about half
of the first half of lever 4. The grouping over U (v5) lies below v4 by 0.004–0.008 at k = 2 and 0.010–0.012 at k = 3,
below v4w by 0.009–0.019 and 0.019–0.032 with the words added at the point, and lowers max_(|J|≤3) 𝒢_J(1) by 0.02–0.06.
So at these nodes the lemma's numbers lie at most about 0.03 decades below the v4 and v4w measured above at the case's
μ, and 0.02–0.06 below v4 in max_(|J|≤3) 𝒢_J(1); its falls from v0 are therefore at least those measured. Its gains
over the lemma as stated (v1) are smaller than its falls from v0 by v0 − v1 less v4 − v5: at these nodes by 0.036–0.051
in 𝒢_(j′) at the case's μ (k = 2, 3), by roughly 0.02–0.04 with the words added at the point, and by 0.03–0.12 in
max_(|J|≤3) 𝒢_J(1), most at u = −1.12. So the gains in the tables, counted from v0, exceed those over the lemma as
stated by about these amounts; the factor of ϱ_t, set near u*, is the most affected. At u = −1.12 and μ = 1 the factor
min(α₃ + 1, 2) of v4 lowers max_(|J|≤3) 𝒢_J(1) by 0.13 against v3 at these nodes; the row's largest value, attained at
another node, does not move.

### Crosswalk rows

    sec:tl5-hfphi	paper/reader/proofs/P-RES2.md@PENDING:1	P-RES2, section	new; at the end of ch:ten-l5, after rem:tl5-hfxi-what; the residual of lem:tl5-hfxi-residual bounded in the k-orthonormal frame F^Phi = (E_+, E_-, e_x, e_1, e_2) built from its own frame: components, terms of one (q, alpha) added before |.|, chart factors at the point, one supremum, the words of one length added at the point
    lem:tl5-hfphi-frame	paper/reader/proofs/P-RES2.md@PENDING:16	P-RES2, Lemma	F^Phi is k-orthonormal; l = (|T|/sqrt2) E_+, n = (sqrt2/|T|) E_-; rho^2 |Ric|^2 = 4|T|^-4 f_ll^2 + 2 f_ln^2 + |T|^4 f_nn^2/4 + w (4|T|^-2 f_lx^2 + |T|^2 f_nx^2) + f_xx^2 + f_11^2 + f_22^2
    eq:tl5-hfphi-identity	paper/reader/proofs/P-RES2.md@PENDING:26	P-RES2, display	new
    lem:tl5-hfphi-residual	paper/reader/proofs/P-RES2.md@PENDING:41	P-RES2, Lemma	(a) mu^(k/2) |L^J Ric| <= G^Phi_J(V) B^Xi with G^Phi_J := sup (sum_MN (Y^Phi_MN)^2)^(1/2), Y^Phi_MN = sum_q sum_alpha z_(q,alpha) c^(q,alpha)_MN; G^Phi_J <= G_J; G^Phi_() in closed form; (b) (b)-(d) of lem:tl5-hfxi-residual with G^Phi_J and G^Phi_(j') := sup (sum_(|J|=j') sum_MN (Y^Phi_MN)^2)^(1/2) <= (sum G^Phi_J^2)^(1/2) <= G_(j'); (c) B^Xi_l <= rhobar/(2 max_(|J|<=N-1) G^Phi_J(V_l)) (mu = 1) gives rho <= rhobar on D^kappa
    eq:tl5-hfphi-residual	paper/reader/proofs/P-RES2.md@PENDING:57	P-RES2, display	new
    rem:tl5-hfphi-what	paper/reader/proofs/P-RES2.md@PENDING:130	P-RES2, Remark	what changes: five steps (components, grouping over U, one point and one supremum, the words at one point, factor 1 for alpha_3 = 0); the J = () factors belong to the norm; the chart scales may be chosen after the certificates; the triangle inequality remains across q and alpha
