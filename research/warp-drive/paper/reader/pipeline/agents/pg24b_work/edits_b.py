# Edits for chapter 33 (part B: sec:iv5-6 and sec:iv5-7).
EDITS = []

def E(i, title, old, new):
    EDITS.append((i, title, old, new))

E("T17", "cor:iv5-6-energy (i), up to three boundary pieces",
"""(i) (*The divergence identity, integrated.*) Let k ∈ {1, 2}, let f_1, …, f_k ∈ C^∞(N) have linearly independent
differentials at each point where they vanish, and let R := {f_1 ≤ 0, …, f_k ≤ 0}, ∂_iR := R ∩ {f_i = 0}, and σ_i the""",
"""(i) (*The divergence identity, integrated.*) Let k ∈ {1, 2, 3}, let f_1, …, f_k ∈ C^∞(N) be such that at each point at
most two of them vanish, and those that vanish there have linearly independent differentials, and let
R := {f_1 ≤ 0, …, f_k ≤ 0}, ∂_iR := R ∩ {f_i = 0}, and σ_i the""")

E("T18", "new lem:iv5-6-transport and lem:iv5-6-core, inserted after the proof of cor:iv5-6-energy",
"""each term is at most Cr⁻⁴(|r∇ω|²_B + B(ω, ω)), B being comparable to the Euclidean inner product on K₀. ∎
""",
"""each term is at most Cr⁻⁴(|r∇ω|²_B + B(ω, ω)), B being comparable to the Euclidean inner product on K₀. ∎

**Lemma {#lem:iv5-6-transport}** (The damping term as a transport term.) Let N, g, c, e, ℓ, B, ∇, R, f_i, ∂_iR and σ_i
be as in [[cor:iv5-6-energy]], and A := (2ih)⁻¹L_(g,c,e,h) = 2δ_g(c ⊗_s ·) + e dι_(c♯), so that −iL_(g,c,e,h) = 2hA.

(i) Aω = −½ℓ⟨∇ω⟩ + 𝒩ω, with the bundle map 𝒩 of the proof of [[prop:np-10-13]] (ii),
(𝒩ω)_a = −K(ω♯, ∂_a) − (tr K)ω_a + eK(∂_a, ω♯), K(X, Y) = (∇_Xc)(Y).

(ii) For real φ ∈ C^∞(N) and real ω ∈ C¹(N; T*N) with R ∩ supp ω compact, S being the bundle map of [[eq:s14-s]],

    ½∫_R B(ℓ(dφ)ω, ω) |dg| − ½Σ_i ∫_(∂_iR) φB(ℓ(df_i)ω, ω) σ_i = ∫_R φ(2B(Aω, ω) − B(Sω, ω)) |dg|.     {#eq:iv5-6-transport}

(iii) Where the components of g and rc lie in a compact set K₀ as in [[cor:iv5-6-energy]] (ii) and those of g, g⁻¹
and rc have bounded derivatives of order at most 2 along the r∂_(z^μ), we have |𝒩ω|_B + |Sω|_B ≤ C_Nr⁻²|ω|_B, where
the norm is |·|_B := B(·, ·)^(1/2) and C_N depends only on these bounds, K₀ and e.

Replacing c by −c replaces A, ℓ, 𝒩 and S by −A, −ℓ, −𝒩 and −S and leaves B unchanged.

*Proof.* (i) In the proof of [[prop:np-10-13]] (ii), Aω = ∇_μ(M^μω) = M^μ∇_μω + 𝒩ω, with ζ_μM^μ = −½ℓ(ζ) for every
covector ζ; so M^μ = −½ℓ^μ and M^μ∇_μω = −½ℓ⟨∇ω⟩.

(ii) Each M^μ is B-self-adjoint. As in that proof, at every point,
B(Aω, ω) = ∇_μ(B(M^μω, ω)) − (∇_μB)(M^μω, ω) − B(ω, M^μ∇_μω) and B(ω, M^μ∇_μω) = B(ω, Aω) − B(ω, 𝒩ω); so
2B(Aω, ω) = ∇_μ(B(M^μω, ω)) + B(ω, 𝒩ω) − (∇_μB)(M^μω, ω) = ∇_μ(B(M^μω, ω)) + B(Sω, ω), by the formula for S there.
Multiplying by φ and using −(∂_μφ)M^μ = ½ℓ(dφ),

    2φB(Aω, ω) = ∇_μ(φB(M^μω, ω)) + ½B(ℓ(dφ)ω, ω) + φB(Sω, ω).

Integrate over R. By the divergence theorem, as in the proof of [[cor:iv5-6-energy]] (i), the first term gives
Σ_i ∫_(∂_iR) φB((df_i)_μM^μω, ω) σ_i = −½Σ_i ∫_(∂_iR) φB(ℓ(df_i)ω, ω) σ_i, the vector field φB(M^μω, ω)∂_(z^μ) being
C¹ and R ∩ supp ω compact. This is [[eq:iv5-6-transport]].

(iii) With ĉ := rc, K_(μν) = ∂_μc_ν − Γ^λ_(μν)c_λ = r⁻²(r∂_μĉ_ν − (∂_μr)ĉ_ν − rΓ^λ_(μν)ĉ_λ), and
rΓ = ½g⁻¹(r∂g) is bounded; so the components of K are O(r⁻²), and |𝒩ω|_B ≤ Cr⁻²|ω|_B, B being comparable to the
Euclidean inner product on K₀. Each term of [[eq:s14-s]] is a product of one component of K with components of g⁻¹,
of c and of G(c)⁻¹, with twice as many factors c as factors G(c)⁻¹; under c = r⁻¹ĉ, G(c)⁻¹ = r²G(ĉ)⁻¹, with |G(ĉ)|
bounded below on K₀, so each term is O(r⁻²), and |Sω|_B ≤ Cr⁻²|ω|_B. ∎

**Lemma {#lem:iv5-6-core}** (The energy estimate with damping.) Let N, g, c, e ∈ (0, 2/5), ℓ, B, ∇, R, f_i, ∂_iR and
σ_i be as in [[cor:iv5-6-energy]], A as in [[lem:iv5-6-transport]], h ∈ (0, 1], and P := h²□_g + 2hA + hY, where Y is
a linear differential operator of order at most 1 with |Yω|_B ≤ C_Yr⁻²(|ω|_B + h|r∇ω|_B) pointwise. Let ψ ∈ C^∞(N) be
real, w := e^(−ψ), η_0 := dψ = −dw/w and η_1 := η_0 + r⁻¹dr; let κ ∈ (0, 1], λ ≥ 1, and {1, …, k} = I_+ ⊔ I_−. Let
ω ∈ C²(N; T*N) be real, with R ∩ supp ω compact, and suppose that at every point of R ∩ supp ω the components of g
and rc lie in a compact set K₀ as in [[cor:iv5-6-energy]] (ii), the bounds of [[cor:iv5-6-energy]] (iii) hold with a
constant C₁, rη_0 is past timelike with G(rη_0) ≤ −κ|rη_0|², rη_1 is past causal, and |rη_0|, |rη_1| ≥ λ; and that
for i ∈ I_+, at every point of ∂_iR ∩ supp ω, df_i is past timelike with G(r df_i) ≤ −κ|r df_i|². Put

    E_0 := ∫_R w²r⁻⁴|ω|²_B |dg|,     E_1 := ∫_R w²r⁻⁴|r∇ω|²_B |dg|,     F := ∫_R w²|Pω|²_B |dg|,
    β⁰_i := ∫_(∂_iR) w²r⁻⁴|r df_i||ω|²_B σ_i,     β¹_i := ∫_(∂_iR) w²r⁻⁴|r df_i||r∇ω|²_B σ_i.

There are λ_* and C_*, depending only on K₀, κ, e, C₁ and C_Y, such that if λ ≥ λ_*, then

    E_0 + h²E_1 + Σ_(i∈I_+)(β⁰_i + h²β¹_i) ≤ C_*(h⁻²F + Σ_(i∈I_−)(β⁰_i + β¹_i)).                             {#eq:iv5-6-core}

*Proof.* Write |·| for |·|_B, and ∫ for integrals over R against |dg| and over ∂_iR against σ_i. *Constants.* Let c₀
be the constant of [[cor:iv5-6-energy]] (ii) for K₀ and κ, C_R that of [[cor:iv5-6-energy]] (iii) for C₁, K₀ and e,
and C_N that of [[lem:iv5-6-transport]] (iii). By [[lem:iv4-1-causal]] (d) with K := K₀ there is c₁ > 0 with
B(ℓ_(g,ĉ,e)(ζ)v, v) ≥ c₁|ζ||v|² for (g, ĉ) ∈ K₀ and future causal ζ, and by continuity on compact sets there are C_ℓ
and C_Q with |B(ℓ_(g,ĉ,e)(ζ)v, v)| ≤ C_ℓ|ζ||v|² and |𝒬_(G,ζ,ℓ_(g,ĉ,e))(ξ)| ≤ C_Q|ζ|Σ_μ|ξ_μ|² for (g, ĉ) ∈ K₀ and all
ζ, v and ξ. As ℓ_(g,c,e)(ζ) is bilinear in (c, ζ) and B does not change under c ↦ rc, at the points of R ∩ supp ω
B(ℓ(ζ)v, v) ≥ c₁r⁻²|rζ||v|² for future causal ζ, |B(ℓ(ζ)v, v)| ≤ C_ℓr⁻²|rζ||v|², and, by the identity in the proof of
[[cor:iv5-6-energy]] (ii), |𝒬_(G,ζ,ℓ)(ξ)| ≤ C_Qr⁻⁴|rζ|Σ_μ|rξ_μ|². Put C₂ := 2C_Y² + 4C_N² + C_R and

    λ_* := max(1, 2(2C_Y² + C_R)/c₀, 8C_N/c₁, 4C₂^(1/2)/c₁),     C_* := (32c₁⁻² + 4c₀⁻¹)(1 + C₂C_ℓ/c₁ + C_Q) + 2C_ℓ/c₁.

*The energy identity.* Apply [[eq:iv5-6-energy]], with −d(w²) = 2w²η_0. By the hypotheses and [[cor:iv5-6-energy]] (ii),
its bulk term is at least c₀∫w²r⁻⁴|rη_0||r∇ω|² ≥ c₀λE_1, its boundary terms for i ∈ I_+ are at least ½c₀β¹_i, and
those for i ∈ I_− are at least −½C_Qβ¹_i. By [[lem:iv5-6-transport]] (i), h²□_gω = Pω − hYω + hℓ⟨∇ω⟩ − 2h𝒩ω. With
Λ := ∫w²|ℓ⟨∇ω⟩|², the Cauchy–Schwarz inequality, ∫w²|Yω|² ≤ 2C_Y²(E_0 + h²E_1), the bound |𝒩ω| ≤ C_Nr⁻²|ω| and
the bound |𝓡(ω)| ≤ C_Rr⁻⁴(|r∇ω|² + |ω|²) of [[cor:iv5-6-energy]] (iii), the right side of [[eq:iv5-6-energy]] is
at most

    −h⁻¹Λ + h⁻²F^(1/2)Λ^(1/2) + h⁻¹(2C_Y²(E_0 + h²E_1))^(1/2)Λ^(1/2) + 2h⁻¹C_NE_0^(1/2)Λ^(1/2) + C_R(E_0 + E_1)
        ≤ −¼h⁻¹Λ + h⁻³F + 2C_Y²h⁻¹(E_0 + h²E_1) + 4C_N²h⁻¹E_0 + C_R(E_0 + E_1),

each of the three products being at most ¼h⁻¹Λ plus the corresponding square. As h ≤ 1,

    (c₀λ − 2C_Y² − C_R)E_1 + ½c₀Σ_(I_+)β¹_i + ¼h⁻¹Λ ≤ h⁻³F + C₂h⁻¹E_0 + ½C_QΣ_(I_−)β¹_i.                     {#eq:iv5-6-core-1}

*The transport identity.* Apply [[eq:iv5-6-transport]] with φ := r⁻²w². Then dφ = −2φη_1, and −rη_1 is future causal,
so ½B(ℓ(dφ)ω, ω) = φB(ℓ(−η_1)ω, ω) ≥ c₁λw²r⁻⁴|ω|²; for i ∈ I_+, −df_i is future timelike, so
−½φB(ℓ(df_i)ω, ω) ≥ ½c₁w²r⁻⁴|r df_i||ω|²; for i ∈ I_−, −½φB(ℓ(df_i)ω, ω) ≥ −½C_ℓw²r⁻⁴|r df_i||ω|². By (i) and (iii)
of [[lem:iv5-6-transport]], |2B(Aω, ω) − B(Sω, ω)| ≤ |ℓ⟨∇ω⟩||ω| + 2C_Nr⁻²|ω|². So

    c₁λE_0 + ½c₁Σ_(I_+)β⁰_i − ½C_ℓΣ_(I_−)β⁰_i ≤ Λ^(1/2)E_0^(1/2) + 2C_NE_0 ≤ (c₁λ)⁻¹Λ + ¼c₁λE_0 + 2C_NE_0,

and as 2C_N ≤ ¼c₁λ,

    ½c₁λE_0 + ½c₁Σ_(I_+)β⁰_i ≤ (c₁λ)⁻¹Λ + ½C_ℓΣ_(I_−)β⁰_i.                                               {#eq:iv5-6-core-2}

*Conclusion.* By [[eq:iv5-6-core-2]] and λ ≥ 1, E_0 ≤ 2(c₁λ)⁻²Λ + (C_ℓ/c₁)Σ_(I_−)β⁰_i. Insert this into
[[eq:iv5-6-core-1]]: as λ ≥ λ_*, c₀λ − 2C_Y² − C_R ≥ ½c₀λ and 2C₂(c₁λ)⁻² ≤ ⅛, so

    ½c₀λE_1 + ½c₀Σ_(I_+)β¹_i + ⅛h⁻¹Λ ≤ h⁻¹Θ,     Θ := h⁻²F + (C₂C_ℓ/c₁)Σ_(I_−)β⁰_i + ½C_QΣ_(I_−)β¹_i.

Hence Λ ≤ 8Θ, h²(E_1 + Σ_(I_+)β¹_i) ≤ 4c₀⁻¹hΘ ≤ 4c₀⁻¹Θ, and, by [[eq:iv5-6-core-2]] once more,
E_0 + Σ_(I_+)β⁰_i ≤ 4c₁⁻²Λ + (2C_ℓ/c₁)Σ_(I_−)β⁰_i ≤ 32c₁⁻²Θ + (2C_ℓ/c₁)Σ_(I_−)β⁰_i. Adding, and using
Θ ≤ h⁻²F + (C₂C_ℓ/c₁ + C_Q)Σ_(I_−)(β⁰_i + β¹_i), gives [[eq:iv5-6-core]] with the C_* above. ∎
""")

E("T19", "prop:iv5-6-1 (1), the support condition at Σ^♯ of the second estimate",
"""and for every ω ∈ ρ_sf^(−α_sf−2)H²_(3b,h), without support condition,""",
"""and for every ω ∈ ρ_sf^(−α_sf−2)H²_(3b,h) supported at Σ^♯ (as are the elements of the spaces (·)^(−,•) of
[[def:iv5-0-1]]), without support condition at X_0,""")
