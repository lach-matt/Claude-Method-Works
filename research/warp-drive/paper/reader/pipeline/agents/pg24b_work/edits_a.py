# Edits for chapter 33 (part A: sec:iv5-0 to sec:iv5-5). Each edit: (id, title, old, new).
EDITS = []

def E(i, title, old, new):
    EDITS.append((i, title, old, new))

E("T1", "def:iv5-0-1, the 3b vector fields",
"""Diff^k_3b with weights; ∂_(z^μ) ∈ ρ_sf 𝒱_3b(M^♭) by [Hin26a, Section 2];""",
"""Diff^k_3b with weights; ∂_(z^μ) = r⁻¹ · r∂_(z^μ) ∈ ρ_sf 𝒱_3b(M^♭), as r⁻¹ ∈ ρ_sf C^∞(M^♭) (r⁻¹ = ρ_sf near 𝗌𝖿,
and r ≥ r_♯);""")

E("T2", "lem:iv5-0-2 (c), proof",
"""because ∂_(z^μ) ∈ ρ_sf 𝒱_3b. The rest is [Hin26a, (2.13)–(2.14)], with the same proof. (On Tangherlini space,
Γ ∈ mρ³C^∞ by [[prop:np-10-22]] (i).)""",
"""because ∂_(z^μ) ∈ ρ_sf 𝒱_3b. In the frame dz^μ, ∇_(∂_(z^μ)) acts on components as ∂_(z^μ) + Γ_μ, with one
Christoffel symbol for each index; so ∇ = Σ_μ dz^μ ⊗ (∂_(z^μ) + Γ_μ) lies in ρ_sf Diff¹_3b. For V = r∂_(z^μ), the
function ρ_sf⁻¹V(ρ_sf) is smooth on M^♭: near 𝗌𝖿 it is −∂_(z^μ)r, which is 0 or −x^i/r, and elsewhere ρ_sf is smooth
and positive. Hence ρ_sf^a Diff^k_3b ∘ ρ_sf^b Diff^l_3b ⊂ ρ_sf^(a+b) Diff^(k+l)_3b, and, with g^(μν) ∈ C^∞(M^♭) by
(a), □_g = −g^(μν)(∇∇)_(μν) ∈ ρ_sf² Diff²_3b, while δ*_g, the symmetrisation of ∇, and δ_g, the contraction of ∇ with
−g⁻¹, lie in ρ_sf Diff¹_3b. (On Tangherlini space, Γ ∈ mρ³C^∞ by [[prop:np-10-22]] (i).)""")

E("T3", "lem:iv5-0-5, the size of δ_r",
"""there are δ_r ∈ (0, (4r_c)⁻¹) and δ_sf = 1/100 such that for b ∈ U, c satisfies the conditions (1)–(6) of""",
"""there are δ_r ∈ (0, min((4r_c)⁻¹, 1/5)) and δ_sf = 1/100 such that for b ∈ U, c satisfies the conditions (1)–(6) of""")

E("T4", "sec:iv5-2, commutants of product form and the symbol identity (inserted before prop:iv5-2-1)",
"""self-adjoint). The symbol j of J is homogeneous of degree 3 and vanishes cubically at o. Near (K⁺)°, ρ_K := t⁻¹, and the
weight at 𝗌𝖿 and the differential order are dropped.
""",
"""self-adjoint). The symbol j of J is homogeneous of degree 3 and vanishes cubically at o. Near (K⁺)°, ρ_K := t⁻¹, and the
weight at 𝗌𝖿 and the differential order are dropped.

*Commutants near o.* A *cut-off* below is a smooth function χ of one variable with values in [0, 1], equal to 1 on a
closed interval J, positive on a larger interval I that is open in the range of the variable, and 0 outside I,
non-decreasing to the left of J and non-increasing to its right, such that (χχ′)^(1/2) is smooth to the left of J and
(−χχ′)^(1/2) to its right; "supported in I" refers to this I. Such cut-offs exist: with φ(x) := e^(−1/x) for x > 0
and φ(x) := 0 for x ≤ 0, the function χ(x) := φ(β − x)/(φ(β − x) + φ(x − α)), α < β, is equal to 1 on (−∞, α],
positive on (−∞, β) and 0 on [β, ∞), and near α and near β the function −χχ′ is the square of a smooth positive
function times φ(x − α)^(1/2)(x − α)⁻¹, resp. φ(β − x)(β − x)⁻¹; cut-offs equal to 1 on a bounded J are products of
two such functions, one of them reflected. Also χ₁(x) := e^(−𝔛/x) for x > 0, χ₁(x) := 0 for x ≤ 0, is used, with
χ₁′ = 𝔛x⁻²χ₁ and (χ₁χ₁′)^(1/2) = 𝔛^(1/2)x⁻¹χ₁ smooth. Every commutant in [[sec:iv5-2]]–[[sec:iv5-5]] has the form

    a = w⁻¹φ_1⋯φ_mχ_0(𝔛|ζ|),                                                                              {#eq:iv5-2-a}

with w a positive function (a product of powers of boundary defining functions), each φ_k a cut-off or χ₁, composed
with a function on M^♭, 𝔛 ≥ 1, and χ_0 a cut-off equal to 1 on [0, 1] and supported in [0, 2); we put
a_k := w⁻¹χ_0(𝔛|ζ|)Π_(k′≠k) φ_(k′). The square roots of the symbols below are smooth: each is taken of a product of
a factor ±φ_kφ_k′ ≥ 0 (or χ₁′/χ₁ times a²), whose square root is smooth on the support in question, with a B-self-adjoint
factor that is positive definite there. In [[prop:iv5-5-3]] (2) the factor called f is one of the φ_k, not the symbol f
of [[lem:iv5-2-symbols]].

**Lemma {#lem:iv5-2-symbols}** (The commutator symbol of a product commutant; the form of [Hin26a, (5.39)–(5.43)].) For
a as in [[eq:iv5-2-a]] and either choice of sign,

    aH_(−ℓ+j)a ∓ Sa² = −a²(±S − ℓ(dw/w) − wH_j(w⁻¹)) + Σ_k a_k²φ_k(−ℓ(dφ_k) + H_jφ_k) + f,
    f := w⁻²(φ_1⋯φ_m)²χ_0(𝔛|ζ|)H_(−ℓ+j)(χ_0(𝔛|ζ|)),                                                       {#eq:iv5-2-leibniz}

and f is supported in supp a ∩ {1 ≤ 𝔛|ζ| ≤ 2}, off o.

*Proof.* H_(−ℓ+j), the Hamilton vector field of the End-valued symbol −ℓ + j, acts on scalar symbols as a derivation:
H(uv) = uHv + vHu. For a function φ on M^♭, H_(−ℓ)φ = −ℓ(dφ), ℓ being linear in the fibre; so
wH_(−ℓ+j)(w⁻¹) = w⁻¹ℓ(dw) + wH_j(w⁻¹) = ℓ(dw/w) + wH_j(w⁻¹). The Leibniz rule for the m + 2 factors of a gives
H_(−ℓ+j)a = a·wH_(−ℓ+j)(w⁻¹) + Σ_k a_kH_(−ℓ+j)φ_k + w⁻¹φ_1⋯φ_mH_(−ℓ+j)(χ_0(𝔛|ζ|)); multiplying by a and using
a·a_k = a_k²φ_k gives [[eq:iv5-2-leibniz]]. The support of f is that of χ_0′(𝔛|ζ|) within supp a. ∎
""")

E("T5", "prop:iv5-2-1 (1), the cut-offs",
"""for P_h, near o. With χ_0, χ_K and ψ as in [Hin26a, (5.35)] (r_c for r_0), take the commutant [Hin26a, (5.36)],""",
"""for P_h, near o. Let χ_K be a cut-off equal to 1 on [0, 1] and supported in [0, 3), and ψ = ψ(r) a cut-off equal to 1
on {|r − r_c| ≤ (55/50)ε_c} and supported in {|r − r_c| < (60/50)ε_c} ([Hin26a, (5.35)]). Take the commutant""")

E("T6", "prop:iv5-2-1 (1), the symbols b_0, b_R, e, f",
"""M^♭. This gives [Hin26a, (5.39)], aH_(−ℓ+j)a − Sa² = −c_0a² − b_0² − b_R² + e² + f, with b_0, b_R, e and f those of
[Hin26a, (5.40)–(5.43)]. Their square roots exist for the following reasons.""",
"""M^♭. So [[lem:iv5-2-symbols]], with w = ρ_K^(α_K), φ_1 = ψ(r) and φ_2 = χ_K(𝔛ρ_K), gives
aH_(−ℓ+j)a − Sa² = −c_0a² − b_0² − b_R² + e² + f ([Hin26a, (5.39)]), with f as there and, as ρ_K⁻¹ = t and
dρ_K/ρ_K² = −dt, so that ℓ(dw/w) = −α_Kρ_Kℓ(dt) and wH_j(w⁻¹) = α_Kρ_KH_jt,

    b_0 := a(S − c_0 + α_Kρ_K(ℓ(dt) − H_jt))^(1/2),     b_R := ρ_K^(−α_K)χ_Kχ_0(ψψ′(ℓ(dr) − H_jr))^(1/2),
    e := ρ_K^(−α_K)ψχ_0ρ_K(−𝔛χ_Kχ_K′)^(1/2)(ℓ(−dt) + H_jt)^(1/2),

χ_K and χ_K′ being evaluated at 𝔛ρ_K, χ_0 at 𝔛|ζ|. H_jt and H_jr are O(|ζ|²), j vanishing cubically at o. Their square
roots exist for the following reasons.""")

E("T7", "prop:iv5-2-1 (2), the adjoint pairing and its symbols",
"""(2) Replace P_h* by 𝓛_h* = iP_h*(1 − iCρ_sf⁻²L_h) = −L_h* + J + iQ and take
a = ρ_K^(α_K)ψχ_K(𝔛ρ_K)χ_0(𝔛|ζ|). The main symbol is aH_(−ℓ+j)a + Sa² = c_0a² + b_0² + b_K² − e² + f with the b_0, b_K,
e, f of [Hin26a]. The same three facts give the square roots, now with b_K from the sign of −ℓ(dt) and e from
[[lem:iv5-0-5]] (6) on supp ψ′.""",
"""(2) Replace P_h* by 𝓛_h* = iP_h*(1 − iCρ_sf⁻²L_h) = −L_h* + J + iQ and take
a = ρ_K^(α_K)ψχ_K(𝔛ρ_K)χ_0(𝔛|ζ|). As J and Q are self-adjoint and Im(−L_h*) = Im L_h = hS, the pairing is

    h⁻¹Im⟨𝓛_h*ω, A²ω⟩ = ⟨𝒞′ω, ω⟩,     𝒞′ = ((i/(2h))[−L_h* + J, A²] + h⁻¹(Im L_h)A²) + h⁻¹AQA + (1/(2h))[A, [A, Q]]
                                                                                                          {#eq:iv5-2-adj}

([Hin26a, (5.49)–(5.50)]), and the bracket has principal symbol aH_(−ℓ+j)a + Sa². By [[lem:iv5-2-symbols]] with
w = ρ_K^(−α_K), the main bracket S + ℓ(dw/w) + wH_j(w⁻¹) is again S + α_Kρ_K(ℓ(dt) − H_jt), and
aH_(−ℓ+j)a + Sa² = c_0a² + b_0² + b_K² − e² + f, where b_0, b_K and e are the b_0, e and b_R of (1) with ρ_K^(α_K) for
ρ_K^(−α_K). The same three facts give the square roots, now with b_K from the sign of −ℓ(dt) and e from
[[lem:iv5-0-5]] (6) on supp ψ′.""")

E("T8", "prop:iv5-3-1 (1), the cut-offs and symbols",
"""*Proof.* (1) Replace P_h by 𝓛_h. With χ_sf, χ_K and χ_0 as in [Hin26a], take the commutant [Hin26a, (5.53)],
a = w⁻¹χ_sf(𝔛ρ_sf)χ_K(ρ_K)χ_0(𝔛|ζ|). Then 𝒞 ∈ ρ_sf^(−2α_sf)ρ_K^(−2α_K)Ψ_3b, and [Hin26a, (5.54)] holds:
aH_(−ℓ+j)a − Sa² = −c_0ρ_sf²a² − b_0² − b_sf² + e² + f, with the b_0, b_sf, e and f of [Hin26a]. Their square roots
exist for the following reasons.""",
"""*Proof.* (1) Replace P_h by 𝓛_h. Let χ_sf be a cut-off equal to 1 on [0, 5/4] and supported in [0, 2), and χ_K a
cut-off equal to 1 on [0, (5/4)δ_r] and supported in [0, 2δ_r). Take the commutant ([Hin26a, (5.53)])
a = w⁻¹χ_sf(𝔛ρ_sf)χ_K(ρ_K)χ_0(𝔛|ζ|). Then 𝒞 ∈ ρ_sf^(−2α_sf)ρ_K^(−2α_K)Ψ_3b, and [[lem:iv5-2-symbols]] gives
aH_(−ℓ+j)a − Sa² = −c_0ρ_sf²a² − b_0² − b_sf² + e² + f ([Hin26a, (5.54)]), with f as there and, as dρ_sf = −ρ_sf²dr,

    b_0 := a(S − ℓ(dw/w) − wH_j(w⁻¹) − c_0ρ_sf²)^(1/2),     b_sf := w⁻¹χ_sfχ_0(−χ_Kχ_K′)^(1/2)(−ℓ(dρ_K) + H_jρ_K)^(1/2),
    e := w⁻¹χ_Kχ_0ρ_sf(−𝔛χ_sfχ_sf′)^(1/2)(−ℓ(dr) + H_jr)^(1/2),

χ_sf and χ_sf′ being evaluated at 𝔛ρ_sf, χ_K and χ_K′ at ρ_K. Their square roots exist for the following reasons.""")

E("T9", "prop:iv5-3-1 (1), the support of χ_K′",
"""- b_sf: on supp χ′_K, ρ_K ∈ [(5/4)δ_r, (3/2)δ_r), and [[lem:iv5-0-5]] (6) on 𝗌𝖿 ∩ {r/t ∈ [δ_r, v(1 − δ_sf)]} gives""",
"""- b_sf: on supp χ′_K, ρ_K ∈ [(5/4)δ_r, 2δ_r) ⊂ [δ_r, v(1 − δ_sf)], as δ_r < 1/5, and [[lem:iv5-0-5]] (6) on
𝗌𝖿 ∩ {r/t ∈ [δ_r, v(1 − δ_sf)]} gives""")

E("T10", "prop:iv5-3-1 (2), its symbols",
"""aH_(−ℓ+j)a + Sa² = c_0ρ_sf²a² + b_0² + b_K² − e² + f, with the symbols of [Hin26a]. These are those of (1) with
−α_sf − 2 for α_sf; b_0 comes from [[lem:iv5-0-5]] (4), and the a priori term from supp χ′_K. ∎""",
"""aH_(−ℓ+j)a + Sa² = c_0ρ_sf²a² + b_0² + b_K² − e² + f by [[lem:iv5-2-symbols]] with w⁻¹ in place of w, where b_0, b_K
and e are the b_0, e and b_sf of (1) with the prefactor w in place of w⁻¹: the main bracket S + ℓ(d(w⁻¹)/w⁻¹) + w⁻¹H_jw
is again S − ℓ(dw/w) − wH_j(w⁻¹). b_0 comes from [[lem:iv5-0-5]] (4), and the a priori term from supp χ′_K. ∎""")

E("T11", "prop:iv5-4-1 (1), cut-offs and symbols",
"""*Proof.* (1) The commutant is a = (w′)⁻¹χ_sf(𝔛ρ_sf)χ_R((r/t)/v − 1)χ_0(𝔛|ζ|), with χ_R supported in
(−2δ_sf, 2δ_sf) and equal to 1 on [−(5/4)δ_sf, (5/4)δ_sf]. Then [Hin26a, (5.57)] holds:
aH_(−ℓ+j)a − Sa² = −c_0ρ_sf²a² − b_0² + e₁² + e₂² + f. Their square roots exist for the following reasons.""",
"""*Proof.* (1) The commutant is a = (w′)⁻¹χ_sf(𝔛ρ_sf)χ_R((r/t)/v − 1)χ_0(𝔛|ζ|), with χ_sf as in [[prop:iv5-3-1]] and
χ_R a cut-off supported in (−2δ_sf, 2δ_sf) and equal to 1 on [−(5/4)δ_sf, (5/4)δ_sf]. With s := r/t,
[[lem:iv5-2-symbols]] gives aH_(−ℓ+j)a − Sa² = −c_0ρ_sf²a² − b_0² + e₁² + e₂² + f ([Hin26a, (5.57)]), with f as there,

    b_0 := a(S − ℓ(dw′/w′) − w′H_j((w′)⁻¹) − c_0ρ_sf²)^(1/2),
    e₁ := (w′)⁻¹χ_Rχ_0ρ_sf(−𝔛χ_sfχ_sf′)^(1/2)(−ℓ(dr) + H_jr)^(1/2),
    e₂ := (w′)⁻¹χ_sfχ_0(v⁻¹χ_Rχ_R′(−ℓ(ds) + H_js))^(1/2),

χ_R and χ_R′ being evaluated at s/v − 1. Their square roots exist for the following reasons.""")

E("T12", "prop:iv5-4-1 (2), its symbols",
"""(2) Take a = w′χ_sf(𝔛ρ_sf)χ_R((r/t)/v − 1)χ_0(𝔛|ζ|). Then aH_(−ℓ+j)a + Sa² = c_0ρ_sf²a² + b_0² + b₁² + b₂² + f. Every""",
"""(2) Take a = w′χ_sf(𝔛ρ_sf)χ_R((r/t)/v − 1)χ_0(𝔛|ζ|). Then [[lem:iv5-2-symbols]] gives
aH_(−ℓ+j)a + Sa² = c_0ρ_sf²a² + b_0² + b₁² + b₂² + f, with b_0 as in (1) and b₁, b₂ the e₁, e₂ of (1) with the prefactor
w′ in place of (w′)⁻¹. Every""")

E("T13", "prop:iv5-5-1 (1), cut-offs and symbols",
"""*Proof.* (1) The commutant is a = ρ_K^(−α_K)χ₁(r − r_1)χ₂(r)χ_K(ρ_K)χ_0(𝔛|ζ|), where χ₁(x) = e^(−𝔛/x) for x > 0, so
χ₁′(x) = 𝔛x⁻²χ₁(x). Then [Hin26a, (5.60)] holds: aH_(−ℓ+j)a − Sa² = −a² − b_0² + e_R² + e_T² + f, with the b_0, e_R,
e_T and f of [Hin26a]. The square roots exist for the following reasons.""",
"""*Proof.* (1) The commutant is a = ρ_K^(−α_K)χ₁(r − r_1)χ₂(r)χ_K(ρ_K)χ_0(𝔛|ζ|), where χ₁(x) = e^(−𝔛/x) for x > 0, so
χ₁′(x) = 𝔛x⁻²χ₁(x), χ₂ is a cut-off equal to 1 on (−∞, r_3] and supported in (−∞, r_4), and χ_K a cut-off equal to 1
on [0, t_3⁻¹] and supported in [0, t_1⁻¹). Then [[lem:iv5-2-symbols]] with w = ρ_K^(α_K), as in [[prop:iv5-2-1]], gives
aH_(−ℓ+j)a − Sa² = −a² − b_0² + e_R² + e_T² + f ([Hin26a, (5.60)]), with f as there and, χ₁ and χ₁′ being evaluated
at r − r_1,

    b_0 := a(S + α_Kρ_K(ℓ(dt) − H_jt) + (χ₁′/χ₁)(ℓ(dr) − H_jr) − 1)^(1/2),
    e_R := ρ_K^(−α_K)χ₁χ_Kχ_0(−χ₂χ₂′)^(1/2)(ℓ(dr) − H_jr)^(1/2),
    e_T := ρ_K^(−α_K)χ₁χ₂χ_0ρ_K(−χ_Kχ_K′)^(1/2)(ℓ(−dt) + H_jt)^(1/2),

the term of χ₁ being −a²(χ₁′/χ₁)(ℓ(dr) − H_jr). The square roots exist for the following reasons.""")

E("T14", "prop:iv5-5-1 (2), its symbols",
"""(2) Take a = ρ_K^(α_K)χ₁(r_4 − r)χ̃₂(r)χ_K(ρ_K)χ_0(𝔛|ζ|), with χ̃₂ = 0 near (−∞, r_1] and 1 near [r_2, ∞). Then
aH_(−ℓ+j)a + Sa² = a² + b_0² + b_T² − e_R² + f, and the only a priori term is e_R, on supp χ̃₂′. ∎""",
"""(2) Take a = ρ_K^(α_K)χ₁(r_4 − r)χ̃₂(r)χ_K(ρ_K)χ_0(𝔛|ζ|), with χ̃₂ a cut-off equal to 0 near (−∞, r_1] and 1 near
[r_2, ∞). Then [[lem:iv5-2-symbols]] gives aH_(−ℓ+j)a + Sa² = a² + b_0² + b_T² − e_R² + f, the symbols formed from the
factors of a as in (1), the term of χ₁(r_4 − r) now being a²(χ₁′/χ₁)(r_4 − r)(ℓ(dr) − H_jr) ≥ 0; the only a priori term
is e_R, on supp χ̃₂′. ∎""")

E("T15", "prop:iv5-5-2 (2), the adjoint pairing",
"""the sign the adjoint pairing [Hin26a, (5.49)] needs""",
"""the sign the adjoint pairing [[eq:iv5-2-adj]] needs""")

E("T16", "prop:iv5-5-3 (2), the adjoint pairing",
"""the adjoint pairing [Hin26a, (5.49)] the main term must be positive""",
"""the adjoint pairing [[eq:iv5-2-adj]] the main term must be positive""")

E("T41", "prop:iv5-2-1 (1), the passage from the symbol identity to the estimate (variant for the current text)",
"""Collecting, fix 𝔛 large and then h small to absorb ‖Aω‖². Then [Hin26a, (5.47)], with WF′(F) ⊂ Ell(𝓛_h), gives
[Hin26a, (5.48)], and finitely many iterations in h^(1/2) give [Hin26a, (5.33)], with δ := 𝔛⁻¹.""",
"""Collecting, fix 𝔛 large and then h small to absorb ‖Aω‖². Let B_0, B_R, E and F be quantisations of b_0, b_R, e and
f, and B̃_0 ∈ Ψ_(3b,ħ) elliptic on a neighbourhood of supp a in which A is microsupported. The pairing, the symbol
identity and the bound |h⁻¹⟨A𝓛_hω, Aω⟩| ≤ ¼c_0‖Aω‖² + c_0⁻¹h⁻²‖A𝓛_hω‖² give

    c_0‖Aω‖² + ‖B_0ω‖² + ‖B_Rω‖²
        ≤ C(h⁻²‖A𝓛_hω‖² + ‖Eω‖² + |⟨Fω, ω⟩| + h‖B̃_0ω‖² + h^(2N)‖χω‖²_(ρ_K^(α_K)H^(−N)_(3b,h))),

the term h‖B̃_0ω‖² collecting the remainders of the symbol calculus ([Hin26a, (5.47)]). As WF′(F) lies off o and in
Ell(𝓛_h), [[prop:iv5-1-2]] gives |⟨Fω, ω⟩| ≤ C(‖B̃_0𝓛_hω‖² + h^(2N)‖χω‖²_(ρ_K^(α_K)H^(−N)_(3b,h))). Dropping
‖B_Rω‖²,

    ‖B_0ω‖ ≤ C(h⁻¹‖B̃_0𝓛_hω‖ + ‖Eω‖ + h^(1/2)‖B̃_0ω‖ + h^N‖χω‖_(ρ_K^(α_K)H^(−N)_(3b,h)))      {#eq:iv5-2-iter}

([Hin26a, (5.48)]). The positivity used holds, by continuity, for commutants whose supports are larger by a fixed small
amount; so the same argument bounds h^(1/2)‖B̃_0ω‖ by h^(1/2) times the right side with B̃_0 replaced by an operator
B̃_1 of the same kind, and after 2N such steps the remaining term is h^N‖B̃_(2N)ω‖, which is at most
Ch^N‖χω‖_(ρ_K^(α_K)H^(−N)_(3b,h)), B̃_(2N) being microsupported in a compact set at finite frequencies. On the operator
wave front set of the B_0 of the statement, b_0 is elliptic where the fibre variable has length at most 𝔛⁻¹, and
[[prop:iv5-1-2]] applies where it has length at least 𝔛⁻¹. The quantisation of e is bounded by the E of the statement,
whose elliptic set contains supp e, and B̃_0𝓛_hω by B_1P_hω, B̃_0 being microsupported in Ell(B_1), each up to
h^N‖χω‖_(ρ_K^(α_K)H^(−N)_(3b,h)). This gives [Hin26a, (5.33)], with δ := 𝔛⁻¹.""")

E("T42", "prop:iv5-1-3, the inequality after the Cauchy–Schwarz step",
"""*Conclusion.* Cauchy–Schwarz on the left of [Hin26a, (5.25)] gives [Hin26a, (5.30)]. Drop ‖E_Rω‖², which has the sign""",
"""*Conclusion.* Let Λ⁻ be a microlocal parametrix of Λ* near supp a. By [Hin26a, (5.25)–(5.26)] and the split of the
commutator, with ∓Im⟨P_hω, A²ω⟩ ≤ (4c_0)⁻¹‖Λ⁻AP_hω‖² + c_0‖ΛAω‖² + h^(2N)‖ω‖²_(H^(−N,(α_sf,α_K))_(3b,h)), the terms
c_0‖ΛAω‖² cancel and

    ‖B̃_0Aω‖² + h‖E_Rω‖² ≤ (4c_0)⁻¹‖Λ⁻AP_hω‖² + h‖E_Tω‖² + h|⟨B̃_2Aω, Aω⟩| + h|⟨(E + F)ω, ω⟩|
                             + h|⟨AQP_hω, ω⟩| + Ch^(2N)‖ω‖²_(H^(−N,(α_sf,α_K))_(3b,h))

([Hin26a, (5.30)]), F collecting the remainders of the split, microsupported near supp a; the term with Q is bounded by
the elliptic estimate, WF′(Q) lying off the characteristic set. Drop ‖E_Rω‖², which has the sign""")

E("T43", "prop:iv5-1-3, the pairing for P_h*",
"""For [Hin26a, (5.22)], P_h* = □_h* + iL_h* with □_h* − □_h ∈ hDiff¹ and L_h* − L_h ∈ hDiff⁰, and [Hin26a, (5.28)] has
main term ∓ρ_sf⁻²ℓ, now negative definite. The weights in a become (−α_sf − 2, −α_K). [Hin26a, (5.29)] holds for P_h*,""",
"""For [Hin26a, (5.22)], P_h* = □_h* + iL_h* with □_h* − □_h ∈ hDiff¹ and L_h* − L_h ∈ hDiff⁰, and the pairing is now
∓Im⟨P_h*ω, A²ω⟩ = ⟨(∓(Re L_h − Im □_h)A² ∓ (i/2)[P_h*, A²])ω, ω⟩ ([Hin26a, (5.28)]), whose main term has the symbol
∓ρ_sf⁻²ℓ, now negative definite. The weights in a become (−α_sf − 2, −α_K). The split of the commutator holds for P_h*,""")

E("T45", "prop:iv5-7-1, what the estimates near Σ^♯ need on the extended domain",
"""[[prop:iv5-6-1]] are used, with ¾r_♯ for r_♯; they need only [[lem:iv5-0-3]] (c) and [[lem:iv5-0-4]], which hold on
{r ≥ ½r_♯}, where g is defined and c is past timelike ([[sec:iv5-0]]).""",
"""[[prop:iv5-6-1]] are used, with ¾r_♯ for r_♯; their proof needs only [[lem:iv5-0-3]] (a), (c), [[lem:iv5-0-4]] and the
bounds of its hypothesis paragraph, which hold on {r ≥ ½r_♯}, where g is defined and c is past timelike
([[sec:iv5-0]]).""")
