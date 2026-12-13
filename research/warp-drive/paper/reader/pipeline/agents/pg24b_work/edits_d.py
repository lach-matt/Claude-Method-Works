# Edits for chapter 33 (part D: sec:iv6).
EDITS = []

def E(i, title, old, new):
    EDITS.append((i, title, old, new))

E("T23", "def:iv6-0-2, admissibility at complex σ",
"""**Definition {#def:iv6-0-2}** (Admissible orders; [Hin26a, (B.13)] in dimension 4 + 1.) (s, ℓ, β) is *admissible at σ*
if β ∈ (0, 2 + C_0], ℓ < −½ + h⁻¹(1 − e)(1 − v) at R_out, and, when σ = ±1, ℓ > −½ − h⁻¹(1 − e)(1 + v) at R_in, with ℓ
constant near R_in and R_out and non-increasing along σH_(G_σ).""",
"""**Definition {#def:iv6-0-2}** (Admissible orders; [Hin26a, (B.13)] in dimension 4 + 1.) For real σ₀ ≠ 0 let
R_(σ₀,in) := {ρ = 0, ξ = 2σ₀, η = 0} and Char_(σ₀) := {ρ = 0, G_(σ₀) = 0}, with the real symbol G_(σ₀) of
[[lem:iv6-0-1]] (c); for σ₀ = ±1 these are the R_in of [[sec:iv6-0]] and the Char_σ of [[lem:iv6-0-flow]] (b). For
σ ∈ ℂ ∖ 0 with Im σ ≥ 0, (s, ℓ, β) is *admissible at σ* if β ∈ (0, 2 + C_0], ℓ is constant near R_out with
ℓ < −½ + h⁻¹(1 − e)(1 − v) there, and, when σ is real, ℓ is also constant near R_(σ,in) with
ℓ > −½ − h⁻¹(1 − e)(1 + v) there and σ𝖧_(G_σ)ℓ ≤ 0 on Char_σ, 𝖧 as in [[eq:iv6-0-flow]]. For Im σ > 0 nothing is
asked off R_out, which is then the whole characteristic set over ρ = 0 ([[lem:iv6-0-flow]] (a)). Fixed orders are
*admissible on* a set of such σ if they are admissible at every σ of the set and at Re σ for every σ of the set with
Re σ ≠ 0: as in [[sec:i-a-1-4]], the orders used at a complex σ are those for Re σ.""")

E("T24", "prop:iv6-1-1, the dual estimate and the uniformity clause",
"""(for admissible s_0 < s, ℓ_0 < ℓ, β_0 < β, in the strong sense) and its dual ([Hin26a, (B.28)]) hold uniformly for σ in
e^(i[0,π−δ]) near 1 and in e^(i[δ,π]) near −1, for fixed orders admissible there.""",
"""(for admissible s_0 < s, ℓ_0 < ℓ, β_0 < β, in the strong sense) and its dual

    ‖ω‖_(H^(−s+2,(−ℓ−1,−β+2))_(sc,b)) ≤ C(‖((□^C)^(σ))*ω‖_(H^(−s,(−ℓ,−β))_(sc,b)) + ‖ω‖_(H^(s_1,(ℓ_1,β_1))_(sc,b)))
                                                                                                          {#eq:iv6-1-3}

(for s_1 < −s + 2, β_1 < −β + 2 and ℓ_1 < −ℓ − 1 with ℓ_1 > −½ − h⁻¹(1 − e)(1 − v) near R_out, in the strong sense,
the adjoint being taken for the L² pairing of these spaces; [Hin26a, (B.28)]) hold uniformly for σ in e^(i[0,π−δ]) near
1 and in e^(i[δ,π]) near −1, for fixed orders admissible on that set ([[def:iv6-0-2]]).""")

E("T25", "prop:iv6-1-1, the shift at the sink",
"""- *Sink R_out.* With the commutant [Hin26a, (B.21)], a = ρ^(−ℓ−½)χ_0(ρ)χ₁(|η|²)χ₂(ξ), the principal symbol of
(i/2)[(□^C)^(σ), A²] is aH_(G_σ)a = ρa𝖧_(p_σ)a, given by [[lem:iv6-0-flow]] (c) ([Hin26a, (B.23)]). That of
(2i)⁻¹((□^C)^(σ) − (□^C)^(σ)*)A² adds at the zero section the shift [Hin26a, (B.24)]. By [[lem:iv6-0-1]] the shift
comes only from −2iσρh⁻¹S̄: (□^C)^(0) − (□^C)^(0)* ∈ ρ²Diff¹_b, whose quotient by ρ has scattering symbol vanishing at""",
"""- *Sink R_out.* With the commutant a = ρ^(−ℓ−½)χ_0(ρ)χ₁(|η|²)χ₂(ξ) ([Hin26a, (B.21)]), the principal symbol of
(i/2)[(□^C)^(σ), A²] is aH_(G_σ)a = ρa𝖧_(p_σ)a, given by [[lem:iv6-0-flow]] (c) ([Hin26a, (B.23)]). That of
(2i)⁻¹((□^C)^(σ) − (□^C)^(σ)*)A² is a²ρ times the principal symbol of (2iρ)⁻¹((□^C)^(σ) − (□^C)^(σ)*), whose value at
the zero section, the shift, adds to the coefficient (2ℓ + 1)σ of the main term. By [[lem:iv6-0-1]] the shift
comes only from −2iσρh⁻¹S̄: (□^C)^(0) − (□^C)^(0)* ∈ ρ²Diff¹_b ([[rem:i-a-hypotheses]] (a)), whose quotient by ρ has
scattering symbol vanishing at""")

E("T26", "prop:iv6-1-1, the symbol and threshold at the sink",
"""([[lem:iv6-0-1]] (b)), the shift is −2h⁻¹S̄, which gives [Hin26a, (B.25)].
The main term (2ℓ + 1)(σ − ξ) − 2h⁻¹S̄ is negative near the zero section iff
ℓ < −½ + h⁻¹ min spec S̄ = −½ + h⁻¹(1 − e)(1 − v); this is [Hin26a, (B.26)].""",
"""([[lem:iv6-0-1]] (b)), the shift is −2h⁻¹S̄. So the principal symbol of the commutator term is
ρ^(−2ℓ)((2ℓ + 1)(σ − ξ) − 2h⁻¹S̄ + O(|ξ| + |η|))χ_0²χ₁²χ₂² plus the three cut-off terms of [[lem:iv6-0-flow]] (c)
([Hin26a, (B.25)]). The main term (2ℓ + 1)(σ − ξ) − 2h⁻¹S̄ is negative near the zero section iff
ℓ < −½ + h⁻¹ min spec S̄ = −½ + h⁻¹(1 − e)(1 − v), the threshold of [[def:iv6-0-2]] at R_out.""")

E("T27", "prop:iv6-1-1, the estimates for real and complex σ",
"""The regularisation argument gives the strong form, and this proves [Hin26a, (B.20)], whose error term carries the
b-weight β. Near r = 0 the operator r²(□^C)^(σ) is b-elliptic ([[lem:iv6-0-1]] (c)), with Mellin transformed normal
operator that of r²(□^C)^(0). By (a) and the inversion ρ = r⁻¹, its indicial roots at r = 0 are −ι, with ι running over
those of [[lem:iv4-1-3]] at infinity. These have Re ι ∉ [−100, 19/10], and only ι = 2 in [−100, 2]. So no root at 0 has
real part in (−2, 100], and the b-weight β − 2 ∈ (−2, C_0] is root-free. With [β_0 − 2, β − 2] root-free as well, the
inverse Mellin transform of the normal operator gives [[eq:iv6-1-2]] from [Hin26a, (B.20)] ([[lem:s14-tf-inputs]]
(ii); [Hin26a, p. 89]). The dual estimate is the same with the propagation reversed.

*Complex σ.* Only R_out is characteristic ([[lem:iv6-0-flow]] (a)). Write σ⁻¹(□^C)^(σ) = P − iQ as in
[Hin26a, (B.29)], with Q_0 = 2ρh⁻¹S̄, P_1 = Re 2i(ρ²∂_ρ − (3/2)ρ), and Q_3 = (Im σ)Re (□^C)^(0) a nonnegative
absorption. With the same commutant, the zero-section symbol is (2ℓ + 1 − 2h⁻¹S̄)ρ^(−2ℓ). −AQ_3A has the sign of the
main term, because the b-principal symbol of (□^C)^(0) is ξ_b² + |η_b|², so (□^C)^(0) = Σ_jT_j*T_j + R with
T_j ∈ ρDiff¹_b and R ∈ ρ²Diff¹_b. The rest is subprincipal or elliptic ([Hin26a, p. 90]).""",
"""*The estimates.* These three commutator arguments are those of the estimates of [[ch:s01]] at the boundary face over
∂X, which give them: the pieces (C), (D), (E) and (F) of the proof of [[thm:i-a-7-2]] (1) ([[sec:i-a-7-1]]), namely
[[prop:i-a-4-6]] at R_in, [[prop:i-a-5-2]] with [[rem:i-a-5-2-uses]] (ii) along Char_σ, [[prop:i-a-4-9]] at R_out and
the elliptic estimate [[prop:i-a-5-1]] off Char_σ. These use only the form (H1)–(H2) of [[sec:i-a-1-3]] on {ρ < ρ_1},
their commutants being microsupported at the boundary face, and near ρ = 0, (□^C)^(σ) = (□^C)^(0) + σT has this form
with T := 2iρ(ρ∂_ρ − 3/2 − h⁻¹S̄), S = h⁻¹S̄, Q = 0 and P₂ = 0 ([[eq:iv6-0-2]]; the ξ of [[ch:s01]] is −ξ here). Their
thresholds are those found above: in the fibre inner product for which an eigenbasis of S̄ is orthonormal, S̄ is
self-adjoint and ½ inf min spec(S + S^(*h)) = h⁻¹(1 − e)(1 − v) in [[prop:i-a-4-9]]; and ϑ_in = −2h⁻¹(1 − e)(1 + v)
([[eq:s14-theta-in]]), so that (−1 + ϑ_in)/2 = −½ − h⁻¹(1 − e)(1 + v) in [[prop:i-a-4-6]]. So an order admissible at
σ ([[def:iv6-0-2]]) satisfies the conditions of these estimates at σ₀ := σ. Moreover (□^C)^(σ) = N_tf(σ) for
P̂ := (□^C_b)^ ([[lem:iv6-0-1]] (d)), which satisfies (H1)–(H2) ([[lem:iv4-1-6]]) with the indicial gap (β_−, 2), and
2 − β ∈ [−C_0, 2) lies in that gap. So the proof of [[thm:i-c-4-3]] (1) ([[sec:i-c-4-4]]) applies with q := β and with
these estimates at σ₀ := σ in place of those of [[thm:i-a-7-2]] (1): near the boundary at infinity the pieces, the a
priori term at R_in being absorbed as there; in the interior the elliptic estimate (K2) of [[sec:i-c-2-1]]; and near
r = 0 [[lem:i-c-2-5]] and [[lem:i-c-2-6]] for L := r²(□^C)^(σ), which is b-elliptic with the normal operator of
r²(□^C)^(0) ([[lem:iv6-0-1]] (c), the terms with σ being O(r)), at the b-weight β − 2 ([[lem:s14-tf-inputs]] (ii)). By
[[lem:iv6-0-1]] (a) and the inversion ρ = r⁻¹, the indicial roots at r = 0 are −ι, with ι running over those of
[[lem:iv4-1-3]] at infinity. These have Re ι ∉ [−100, 19/10], and only ι = 2 in [−100, 2]. So no root at 0 has real
part in (−2, 100], and β − 2 ∈ (−2, C_0] is not the real part of a root. This gives, for every M and every ω in the
domain of [[eq:iv6-1-1]],

    ‖ω‖_(H^(s,(ℓ,β))_(sc,b)) ≤ C(‖(□^C)^(σ)ω‖_(H^(s−2,(ℓ+1,β−2))_(sc,b)) + ‖ω‖_(H^(−M,(−M,−M))_(sc,b)))    {#eq:iv6-1-4}

([Hin26a, (B.19)–(B.20)]), which implies [[eq:iv6-1-2]]; its strong sense is that of the pieces ([[rem:i-a-7-3]]) and
of [[lem:i-c-2-5]]. The adjoint chain of the same proof (the estimates (2) of
[[prop:i-a-4-6]] and [[prop:i-a-4-9]], [[prop:i-a-5-2]] along the backward field, and near r = 0 [[lem:i-c-2-5]] and
[[lem:i-c-2-6]] for the normal operator of the adjoint) gives [[eq:iv6-1-3]] with the error term
‖ω‖_(H^(−M,(−M,−M))_(sc,b)), which is smaller, for ω in the domain, and in the strong sense with the a priori orders of
[[eq:iv6-1-3]] ([[rem:i-a-7-3]]).

*Complex σ.* Only R_out is characteristic over ρ = 0 ([[lem:iv6-0-flow]] (a)); so off R_out the elliptic estimate
[[prop:i-a-5-1]] applies at the boundary face, and at R_out [[prop:i-a-4-9]] (1), for σ in any compact subset of
{σ ≠ 0, Im σ ≥ 0}, with the threshold found above. With ℓ constant near R_out and below that threshold, the proof of
[[thm:i-c-4-3]] (2) applies as for real σ and gives [[eq:iv6-1-4]] and the dual estimate.""")

E("T28", "prop:iv6-1-1, uniformity: the absorption and the orders",
"""not depend on σ either, and −AQ_3A has the sign of the main term. So the estimate at R_out holds with constants""",
"""not depend on σ either, and the absorption (Im σ)Re (□^C)^(0) has the sign of the main term, as
(□^C)^(0) = Σ_jT_j*T_j + R with T_j ∈ ρDiff¹_b and R ∈ ρ²Diff¹_b, its b-principal symbol being ξ_b² + |η_b|²
near ρ = 0 ((H2) of [[sec:i-a-1-3]], which (□^C)^(σ) satisfies, as above). So the estimate at R_out holds with constants""")

E("T29", "prop:iv6-1-1, uniformity: the orders on a set",
"""[[rem:i-a-5-2-uses]] (ii) for the absorption (Im σ)Re T. Their constants are uniform for σ ∈ I + i[0, ν], I a compact
interval about ±1 not containing 0 (for [[prop:i-a-5-2]] by the argument of the proof of [[thm:i-a-7-2]] (1)), the
orders being admissible at every real σ₀ ∈ I with uniform margins, as the
orders constructed in the proof of [[lem:i-a-7-1]] are.""",
"""[[rem:i-a-5-2-uses]] (ii) for the absorption (Im σ)Re T. Their constants are uniform for σ ∈ I + i[0, ν], I the
compact interval of the Re σ, σ in the given set near ±1, which does not contain 0 (for [[prop:i-a-5-2]] by the
argument of the proof of [[thm:i-a-7-2]] (1)): the orders are admissible on that set ([[def:iv6-0-2]]), hence at every
real σ₀ ∈ I, with uniform margins and constancy neighbourhoods, as ℓ is continuous and constant near each R_(σ₀,in),
σ₀ ∈ I, hence near the compact connected union of these. The orders constructed in the proof of [[lem:i-a-7-1]] are of
this kind.""")

E("T30", "thm:iv6-2-1, the energy estimates near X_0",
"""[[prop:iv5-6-1]], with the level-set density r⁴|dr d𝑔̸|, gives [Hin26a, (B.34) and (B.35)] at T := ½, with
ρ_sf = (1 + r)⁻¹ and ρ_cf = r(1 + r)⁻¹ there. In it, [[lem:iv5-6-tform]] and [[cor:iv5-6-energy]] are used on
N := ℝ_t × (ℝ⁴ ∖ 0), with k = 1 and f_1 := τ − T, as there is no inner boundary. Their hypotheses hold: the components""",
"""[[prop:iv5-6-1]] (1), with the level-set density r⁴|dr d𝑔̸|, gives at T := ½, with ρ_sf = (1 + r)⁻¹ and
ρ_cf = r(1 + r)⁻¹ there, its two estimates on M with the weight ρ_sf^(α_sf)ρ_cf^(α_cf) in place of ρ_sf^(α_sf)
([Hin26a, (B.34) and (B.35)]): for ω vanishing for t < 0,

    ‖ω‖_(H^(1,(α_sf,α_cf))_(eb,h)(τ⁻¹([0,T]))) ≤ Ch⁻¹‖P_hω‖_(H^(0,(α_sf+2,α_cf−2))_(eb,h)(τ⁻¹([0,T]))),    {#eq:iv6-2-e1}

and, with no support condition, there being no inner boundary,

    ‖ω‖_(H^(1,(−α_sf−2,−α_cf+2))_(eb,h)(τ⁻¹([0,T/2])))
        ≤ C(h⁻¹‖P_h*ω‖_(H^(0,(−α_sf,−α_cf))_(eb,h)(τ⁻¹([0,T]))) + ‖ω‖_(H^(1,(−α_sf−2,−α_cf+2))_(eb,h)(τ⁻¹([T/2,T])))).
                                                                                                         {#eq:iv6-2-e2}

In it, [[lem:iv5-6-tform]], [[cor:iv5-6-energy]], [[lem:iv5-6-transport]] and [[lem:iv5-6-core]] are used on
N := ℝ_t × (ℝ⁴ ∖ 0), with k = 1, f_1 := τ − T and w := ρ_sf^(−α_sf−2)ρ_cf^(−α_cf+2)e^(−𝔛τ) for [[eq:iv6-2-e1]], and
f_1 := −τ and w := ρ_sf^(α_sf)ρ_cf^(α_cf)e^(𝔛τ) for [[eq:iv6-2-e2]]. Their hypotheses hold: the components""")

E("T31", "thm:iv6-2-1, the bulk covectors",
"""0 ≤ τ ≤ ½; and r dρ_sf/ρ_sf and r dρ_cf/ρ_cf are bounded, so that the bulk covector of the weight is past timelike,
with a uniform κ, for 𝔛 large.""",
"""0 ≤ τ ≤ ½; and r dρ_sf/ρ_sf and r dρ_cf/ρ_cf are bounded, so that rη_0 and rη_1 of [[lem:iv5-6-core]] are past
timelike (for [[eq:iv6-2-e2]], with −c and the opposite time orientation), with a uniform κ, for 𝔛 large.""")

E("T32", "thm:iv6-2-1, nonzero and infinite frequencies",
"""*Nonzero and infinite frequencies.* [Hin26a, (B.37)] is [[prop:iv5-1-3]] with the cut-offs χ_j(τ) of
[Hin26a, (B.36)] and no cut-off in r. There is no E_r term; the E_τ term is a negative square because ±H_Gτ > 0 at
future, resp. past, lightlike covectors, dτ being past timelike on supp χ₁′.""",
"""*Nonzero and infinite frequencies.* The estimates [[eq:iv5-fib]] and [[eq:iv5-fib-adj]] of [[prop:iv5-1-3]] hold on M,
by its proof, with the weights of [[eq:iv6-2-e1]], resp. [[eq:iv6-2-e2]], the cut-offs χ_(τ,j) of [[sec:iv5-1]]
at T and no cut-off in r (χ_(r,j) := 1) ([Hin26a, (B.36)–(B.37)]). There is no E_r term; the E_τ term is a negative
square because ±H_Gτ > 0 at future, resp. past, lightlike covectors, dτ being past timelike on supp χ′_(τ,1).""")

E("T33", "thm:iv6-2-1, the symbols at the cone face",
"""a = w⁻¹χ_cf(𝔛ρ_cf)χ_0(𝔛|ζ|)χ₁(t/r), w := ρ_sf^(α_sf+1)ρ_cf^(α_cf−1). The symbol identity is [Hin26a, (B.38)]:
aH_(−ℓ+j)a − Sa² = −c_0r⁻²a² − b_0² − b_cf² + e_τ² + f. Since dw/w ≡ (α_cf − 1)dr/r modulo
ρ_cf C^∞(M; ^(eb)T*M), the square roots exist for the following reasons.""",
"""a = w⁻¹χ_cf(𝔛ρ_cf)χ_0(𝔛|ζ|)χ₁(t/r), w := ρ_sf^(α_sf+1)ρ_cf^(α_cf−1), with 𝔛 := δ_r⁻¹, χ_cf a cut-off equal to 1 on
[0, 5/2] and supported in [0, 4), and χ₁ := χ_(τ,0) of [[sec:iv5-1]] at T, δ_r being fixed below so small that 𝔛 is
large enough. By
[[lem:iv5-2-symbols]], with r⁻¹ for ρ_sf, aH_(−ℓ+j)a − Sa² = −c_0r⁻²a² − b_0² − b_cf² + e_τ² + f ([Hin26a, (B.38)]),
with f as there and, χ_cf, χ_cf′ being evaluated at 𝔛ρ_cf and χ₁, χ₁′ at t/r,

    b_0 := a(S − ℓ(dw/w) − wH_j(w⁻¹) − c_0r⁻²)^(1/2),     b_cf := w⁻¹χ₁χ_0(−𝔛χ_cfχ_cf′)^(1/2)(−ℓ(dρ_cf) + H_jρ_cf)^(1/2),
    e_τ := w⁻¹χ_cfχ_0(χ₁χ₁′)^(1/2)(−ℓ(d(t/r)) + H_j(t/r))^(1/2).

Since dw/w ≡ (α_cf − 1)dr/r modulo ρ_cf C^∞(M; ^(eb)T*M), the square roots exist for the following reasons.""")

E("T34", "thm:iv6-2-1, the estimates at the cone face",
"""This gives [Hin26a, (B.39)], whose a priori term lies in τ ≤ (2.75/10)T, covered by [Hin26a, (B.34)]; and
[Hin26a, (B.40)] for P_h* likewise.""",
"""This gives, by the proof of [[prop:iv5-3-1]] (1), the estimate of the form of [[prop:iv5-3-1]] (1) at 𝖼𝖿, with 𝖼𝖿,
ρ_cf and the weights of [[eq:iv6-2-e1]] in place of ∂K⁺, ρ_K and those of M^♭, its operator E elliptic on
supp χ₁′(t/r) ⊂ {τ ≤ (2.75/10)T}, which [[eq:iv6-2-e1]] covers; we call it the forward cone estimate
([Hin26a, (B.39)]). For P_h*, with the commutant wχ_cf(𝔛ρ_cf)χ_0(𝔛|ζ|)χ̃(τ), χ̃ a non-decreasing cut-off in τ, and 𝓛_h*,
[[lem:iv5-2-symbols]] gives aH_(−ℓ+j)a + Sa² = c_0r⁻²a² + b_0² − b_cf² + b_τ² + f with the symbols formed in the same
way: the term of χ̃ has the sign of the main term, and that of χ_cf gives the a priori term. This gives the estimate of
the form of [[prop:iv5-3-1]] (2) at 𝖼𝖿, with the weights of [[eq:iv6-2-e2]], its a priori operator elliptic on
supp χ_cf′(𝔛ρ_cf) ∩ supp χ̃; we call it the backward cone estimate ([Hin26a, (B.40)]).""")

E("T35", "thm:iv6-2-1, item (a)",
"""(a) [Hin26a, (B.39) and (B.40)] hold on {ρ_cf ≤ 4δ_r} ∩ {τ ≥ T/40}, globally in t, with a priori sets in""",
"""(a) The forward cone estimate holds on {ρ_cf < 4δ_r} ∩ {τ ≥ T/40} and the backward one on
{ρ_cf < 4δ_r} ∩ {τ ≥ (2.75/10)T}, globally in t, with a priori sets in""")

E("T44", "thm:iv6-2-1, the choice of 𝔛 at the cone face",
"""the dilations), and that (6) holds on 𝗌𝖿 ∩ {s ∈ [δ_r, v(1 − δ_sf)]}. Then:""",
"""the dilations), that (6) holds on 𝗌𝖿 ∩ {s ∈ [δ_r, v(1 − δ_sf)]}, and that 𝔛 = δ_r⁻¹ is as large as the cone-face
symbols need. Then:""")

E("T36", "thm:iv6-2-1, the combination",
"""*Combination.* *Forward*: [Hin26a, (B.34)] on {τ ≤ ½} and [Hin26a, (B.37)]; (a) forward; (c) (1) on every compact
subset of Ω ∩ {ρ_cf ≥ 2δ_r}, from [Hin26a, (B.34)] and (a), with ε_X ≤ δ_rT so that its set {½ε_X ≤ t ≤ ε_X} lies
under [Hin26a, (B.34)], as τ ≤ ε_X/δ_r on {ρ_cf ≥ δ_r}; (b) along 𝗌𝖿 from s ∈ [2δ_r, 3δ_r] (by (a), as
ρ_cf = s/(1 + s) + O(ρ_sf) near 𝗌𝖿) and from s ∈ [5, 10] (by [Hin26a, (B.34)]), their interior a priori sets by (c);
and the sink, its a priori sets by (b) and (c). These cover a neighbourhood of o over Ω: near 𝖼𝖿 by (a) and
[Hin26a, (B.34)], near 𝗌𝖿 by (a), (b), the sink and [Hin26a, (B.34)], and the compact rest by (c). This gives
[Hin26a, (B.41)] at the Sobolev order 1, and at every order ≥ 1 by extension and restriction. *Adjoint*: the sink,""",
"""*Combination.* *Forward*: [[eq:iv6-2-e1]] on {τ ≤ ½} and [[eq:iv5-fib]] on M; (a) forward; (c) (1) on every compact
subset of Ω ∩ {ρ_cf ≥ 2δ_r}, from [[eq:iv6-2-e1]] and (a), with ε_X ≤ δ_rT so that its set {½ε_X ≤ t ≤ ε_X} lies
under [[eq:iv6-2-e1]], as τ ≤ ε_X/δ_r on {ρ_cf ≥ δ_r}; (b) along 𝗌𝖿 from s ∈ [2δ_r, 3δ_r] (by (a), as
ρ_cf = s/(1 + s) + O(ρ_sf) near 𝗌𝖿) and from s ∈ [5, 10] (by [[eq:iv6-2-e1]]), their interior a priori sets by (c);
and the sink, its a priori sets by (b) and (c). These cover a neighbourhood of o over Ω: near 𝖼𝖿 by (a) and
[[eq:iv6-2-e1]], near 𝗌𝖿 by (a), (b), the sink and [[eq:iv6-2-e1]], and the compact rest by (c). This gives

    ‖ω‖_(H^(1,(α_sf,α_cf))_(eb,h)(Ω)^(•,−)) ≤ Ch⁻¹‖P_hω‖_(H^(0,(α_sf+2,α_cf−2))_(eb,h)(Ω)^(•,−))                {#eq:iv6-2-ap}

([Hin26a, (B.41)]) at the Sobolev order 1, and the same estimate at every order s ≥ 1, with H^(s) and H^(s−1), by
extension and restriction. *Adjoint*: the sink,""")

E("T37", "thm:iv6-2-1, the adjoint chain",
"""t_1 < δ_r/9, as ρ_cf ≥ 2δ_r gives r ≥ 2δ_r), which contains the a priori set of [Hin26a, (B.40)], its χ₂(τ) being
supported in τ ≥ (2.25/10)T > κ; its late set (large t, r ≤ (t + c₁)/κ, ρ_cf ≥ δ_r) lies near 𝗌𝖿 with s ∈ [δ_r, 10], by
κ = 1/9, covered by the previous two steps; (a) adjoint, that is [Hin26a, (B.40)], its a priori set
{(5/2)δ_r ≤ ρ_cf ≤ 4δ_r} covered by (c) (2) and, near 𝗌𝖿, by (b) (2); and [Hin26a, (B.35)], its a priori set""",
"""t_1 < δ_r/9, as ρ_cf ≥ 2δ_r gives r ≥ 2δ_r), which contains the a priori set of the backward cone estimate, its
cut-off χ̃ := χ_(τ,2) being supported in τ ≥ (2.25/10)T > κ; its late set (large t, r ≤ (t + c₁)/κ, ρ_cf ≥ δ_r) lies
near 𝗌𝖿 with s ∈ [δ_r, 10], by κ = 1/9, covered by the previous two steps; (a) adjoint, that is the backward cone
estimate, its a priori set {(5/2)δ_r ≤ ρ_cf ≤ 4δ_r} covered by (c) (2) and, near 𝗌𝖿, by (b) (2); and [[eq:iv6-2-e2]],
its a priori set""")

E("T38", "thm:iv6-2-1, strong uniqueness",
"""localisation in (t − 1)/r), together with [Hin26a, (B.37) and (B.39)]. So a solution with zero forcing that is supported""",
"""localisation in (t − 1)/r), together with [[eq:iv5-fib]] on M and the forward cone estimate. So a solution with zero
forcing that is supported""")

E("T39", "thm:iv6-3-1, the uniformity clause",
"""uniformly for σ in each sector where fixed orders are admissible ([[prop:iv6-1-1]]).""",
"""uniformly for σ in each set on which fixed orders are admissible ([[def:iv6-0-2]]) and [[eq:iv6-1-2]] holds uniformly
([[prop:iv6-1-1]]).""")

E("T40", "thm:iv6-4-1, admissibility of the orders of [[sec:i-c-4]]",
"""those of [[lem:i-a-7-1]] at σ_* = ±1, constant near the radial sets and monotone along the flow, functions of ξ
and |η|²; and their thresholds are those of [[eq:i-a-1-5]] for (□^C_b)^, which are the data of □^C_b at ρ = 0""",
"""those of [[lem:i-a-7-1]] at σ_* = ±1, constant near the radial sets and monotone along the flow, functions of ξ
and |η|², and admissible on {e^(iθ) : θ ∈ Θ_±}, being admissible for every σ₀ ∈ J_± ∋ Re e^(iθ) ([[sec:i-c-4-3]]); the
constant orders used for θ ∈ (0, π) ([[thm:i-c-4-3]] (2)) are admissible at e^(iθ), being constant below the threshold
at R_out; and the thresholds are those of [[eq:i-a-1-5]] for (□^C_b)^, which are the data of □^C_b at ρ = 0""")
