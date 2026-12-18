p="/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rsdata/S-DATA.fixed.md"
t=open(p,encoding='utf-8').read()
R=[]
def rep(old,new):
    global t
    n=t.count(old)
    assert n==1,(n,old[:80])
    t=t.replace(old,new)

# header
rep("""/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad.

Labels.""","""/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad.

[R-S-DATA] This is R-S-DATA's fixed copy of S/reader/reports/S-DATA.md (md5 981e1cf5a78ad22dd02b8b8470dde6ce), written
2026-12-13 from 01:59 UTC (date -u). Every change is marked [R-S-DATA]; struck text is kept as ~~…~~. "LEMMAS.fixed" is
S/rsdata/LEMMAS.fixed.md, the fixed copy of the draft lemmas; the review is S/reader/reviews/R-S-DATA.md. Line numbers
of the report's own text below are those of the original.

Labels.""")

# summary: new finding
rep("""  not for G^♯ − ĝ (the wave-gauge data). So η₀ at level four is formed from the derivatives of h of orders 3 and 4 on
  N₀, and the order-3 term is not zero. 𝔰 = 0 on N₀.""","""  not for G^♯ − ĝ (the wave-gauge data). So η₀ at level four is formed from the derivatives of h of orders 3 and 4 on
  N₀, and the order-3 term is not zero. 𝔰 = 0 on N₀.
  [R-S-DATA] Refined: the order-3 term is driven only by tr_γE_AB and E_uA, which on N₀ are −144𝒢^R/R_s and 6R_s²𝒢^s,
  with 𝒢^F the first-row sum (Σ_ij χ_iψ_jG^F_ij) at v = 1/2 (LEMMAS.fixed D1, (1.2)–(1.3)). So h vanishes to order 3 on
  N₀ ∩ D^κ if and only if 𝒢^R = 𝒢^s = 0. For rounded integers that is false in general, so the finding stands; but the
  condition is linear in the first-row integers and the rule could impose it exactly (a change to sec:appc-rule, the
  author's choice). B-SOLV's pilot has these components at about 10⁻³¹ (FLOAT); its 5·10⁻²⁸ is the m component, which
  does not enter.""")

# summary: route R
rep("""  system is diagonal, with closed-form integrating factors (D3′). No transport hierarchy of the development and no wave
  map is needed on N₀.""","""  system is diagonal, with closed-form integrating factors (D3′). No transport hierarchy of the development and no wave
  map is needed on N₀.
  [R-S-DATA] The sources on N₀ are themselves explicit linear expressions in the rule's integers (LEMMAS.fixed D3″):
  S₃'s only nonzero components are (S₃)_vv = −144𝒢^R/R_s and (S₃)_vx = 3R_s²e^(−2W_s)𝒢^s. They are enclosed by direct
  interval evaluation on N₀, with no cell certificate. That is needed, not optional: ∂_x²S₃ enters η₀ unweighted, and a
  cell certificate of order 4 is guaranteed only to μ^(−2)f_ij (§3.1). The corner value is
  Φ₄(S) = 𝔐(E₄) − 3c(−10)Ω̂_s²S₃(S), not 𝔐(E₄) (LEMMAS.fixed D3 (c)).""")

# summary: N1 bullet - quadratic
rep("""  at S, bounded by a defect Gronwall (D7).""","""  at S, bounded by a defect Gronwall (D7). [R-S-DATA: for k = 1 the equation is quadratic in Ξ₁, through Q's quadratic
  terms; the Gronwall is replaced by a continuity argument, LEMMAS.fixed (7.3).]""")

# summary (X),(T)
rep("""  K̄₁ ≤ 0.11 (thm:tl5-xt (c), PROVED). The margin is large (estimated).""","""  K̄₁ ≤ 0.11 ~~(thm:tl5-xt (c), PROVED)~~ [R-S-DATA: the reduction is thm:tl5-xt (c) (PROVED); K̄₁ ≤ 0.11 is a hypothesis
  to be computed for ĝ (B6), not a proved bound; and N⁺ ⊂ 𝒪̂ needs u⁺ < −1 (§1.5)]. The margin is large (estimated).""")

# summary risk
rep("""  derivatives on N₁ below about 10⁻²⁰. That means ε₀ ≲ 10⁻²⁰ and ε₁ ≲ 10⁻²¹ against the p1A set's ε^♯ = 1.88·10⁻¹⁷
  (estimated, FLOAT inputs). Nothing in the record measures ε₁.""","""  derivatives on N₁ below about 10⁻²⁰. That means ε₀ ≲ 10⁻²⁰ and ε₁ ≲ 10⁻²¹ against the p1A set's ε^♯ = 1.88·10⁻¹⁷
  (estimated, FLOAT inputs). Nothing in the record measures ε₁. [R-S-DATA: in the k-norm that δ_w uses,
  η_H = 2ε₀/c(−10) + √2e^(−2W)Ω̂ξ₁ (LEMMAS.fixed D6): lem:tl5-xt-gauge (c) bounds g_N⁻¹ − ĝ⁻¹ in k̂, and
  lem:tl5-hf-khat costs a factor c⁻¹ ≈ 2.02 on a rank-2 tensor. So the demand is ε₀ ≲ 5·10⁻²¹ (estimated).]""")

# summary built now
rep("""- **Built now, tested on the pilot:** everything except the comparison with η₀^♯ and ε^♯. η₀^♯ waits for K₃ (through
  𝔰₁) and for WP-I's R₀, r_M0, L_η, which are not built.""","""- **Built now, tested on the pilot:** everything except the comparison with η₀^♯ and ε^♯. η₀^♯ waits for K₃ (through
  𝔰₁) and for ~~WP-I's~~ R₀, r_M0, L_η, which are not built. [R-S-DATA: their producers are WP-G (R₀, r_M0) and WP-F
  (s_η0 = L_η/4) (WPH l.336–341, repository copy notes/reports/WPH.md); R₀ exists on FLOAT inputs, r_M0 and s_η0 have no
  producer yet (R-WP-PROV l.323). The comparison (9.1) for (X), (T) is against κ_m = 1/100, exact, and does not wait for
  K₃ or any target; nor do the N₀ sources (LEMMAS.fixed D3″), which need no p1A store.]""")

# 1.2
rep("""B-SOLV measured it on the pilot at ≤ 5·10⁻²⁸ (m) at order 4 and ≤ 1·10⁻²⁵ at order 5 (FLOAT, 45 digits, not an
enclosure). It is not zero, so h has order exactly 2 on N₀⁺ in general.""","""~~B-SOLV measured it on the pilot at ≤ 5·10⁻²⁸ (m) at order 4 and ≤ 1·10⁻²⁵ at order 5 (FLOAT, 45 digits, not an
enclosure). It is not zero, so h has order exactly 2 on N₀⁺ in general.~~

[R-S-DATA] Only two components of E enter. J₄'s source on N₀ is
∂_v³Υ = −½g^(uv)(γ^(AB)E_AB)∂_u + g^(uv)γ^(AB)E_uB∂_A (LEMMAS.fixed (1.2)), and on N₀ ∩ D^κ
γ^(AB)E_AB = −144𝒢^R/R_s and E_ux = 6R_s²𝒢^s (LEMMAS.fixed (1.3)), with 𝒢^F := (Σ_ij χ_iψ_jG^F_ij)|_(v=1/2): the
development's ∂_v⁴R and ∂_v⁴b are the seed's (lem:tl5-xt-seed-jets), P and Q drop out of det γ, and W enters only
E_uv. So h vanishes to order 3 on N₀ ∩ D^κ if and only if 𝒢^R = 𝒢^s = 0 there. B-SOLV's ≤ 5·10⁻²⁸ is the m
component, which does not enter; the R and s components are about 10⁻³¹ on the pilot (B-SOLV l.123–124, FLOAT, 45
digits, not an enclosure). For rounded integers 𝒢^R and 𝒢^s are not zero in general, so h has order exactly 2 on N₀⁺
in general. The condition is linear in the first-row integers, and the rule could impose it exactly; η₀'s order-3 term
would then vanish identically (a change to sec:appc-rule, the author's choice).""")

# 1.2 consequences M3 bullet
rep("""- R-SCOPE-W M3's "h vanishes to order 3 on N₀, so what remains are the v-derivatives of orders 4 to N + 1" is right for
  g′ − ĝ and wrong for h.""","""- R-SCOPE-W M3's "h vanishes to order 3 on N₀, so what remains are the v-derivatives of orders 4 to N + 1" is right for
  g′ − ĝ and wrong for h. [R-S-DATA: and no hierarchy of the development is needed on N₀ to certify h: route R with
  LEMMAS.fixed D3″ suffices.]""")

# 1.3 line refs
rep("""Definition used (F5 of LEMMAS): lem:tl5-hf4-mixed (87:4931),""","""Definition used (F5 of LEMMAS): lem:tl5-hf4-mixed (87:~~4931~~ [R-S-DATA] 4932, the hypothesis at 4934–4935),""")
rep("""- lem:tl5-hf4-mixed (87:4931) restates it at N = 4.""","""- lem:tl5-hf4-mixed (87:~~4931~~ [R-S-DATA] 4932–4935) restates it at N = 4.""")

# 1.3 inputs
rep("""- the corner jet E₄ = ∂_v⁴(g_N − ĝ)(S).

**Threshold.**""","""- the corner jet E₄ = ∂_v⁴(g_N − ĝ)(S).

[R-S-DATA] The inputs of order 4 (∂_x²S₃) are taken from LEMMAS.fixed D3″, not from the cells (§3.1). The corner value is
Φ₄(S) = 𝔐(E₄) − 3c(−10)Ω̂_s²(S)S₃(S) (LEMMAS.fixed D3 (c)), so the corner needs S₃(S) as well as E₄.

**Threshold.**""")

# 1.4 N0
rep("""integrals of Π, Φ₄, ℒ_KΠ and their derivatives along N₀. With μ ≤ 3·10⁻⁵ it is negligible beside η₀'s demand
(estimated).""","""integrals of Π, Φ₄, ℒ_KΠ and their derivatives along N₀. With μ ≤ 3·10⁻⁵ it is negligible beside η₀'s demand
(estimated). [R-S-DATA: 𝒥₄ holds |∇̸Ψ|² for the words TTTT and KTTT, so it needs ∂_x𝔐(E₄), ∂_xS₃(S), ∂_xS₄ and ∂_x³S₃.
The last is a derivative of R̂ic of order 5 on N₀ (two T, three angular), beyond any certificate with K = 4 and beyond
D4's list. LEMMAS.fixed D3″ supplies it. No transverse derivative of order 5 enters; the weight μ⁴ means no bound
changes, but the input was missing.]""")

# 1.4 N1 eta_H
rep("""  e^(−2W)|e₄|ξ₁ and |h| ≤ η_H/(1 − η_H) (D6).""","""  e^(−2W)|e₄|ξ₁ and |h| ≤ η_H/(1 − η_H) (D6). [R-S-DATA: in k-norms η_H := 2ε₀/c(−10) + √2e^(−2W)Ω̂ξ₁ (LEMMAS.fixed D6);
  ε₀ and ξ₁ are k̂-quantities (lem:tl5-xt-gauge (c)), and lem:tl5-hf-khat gives |A|_k ≤ c^(−r/2)|A|_k̂.]""")
rep("""The first needs ε₀ and |ξ′| ≲ 10⁻²⁰, and ξ′ ≤ ξ₁ ≈ 7 ε₁, so ε₁ ≲ 10⁻²¹.""","""The first needs ε₀ and |ξ′| ≲ 10⁻²⁰, and ξ′ ≤ ξ₁ ≈ 7 ε₁, so ε₁ ≲ 10⁻²¹. [R-S-DATA: with the factor 1/c(−10) of D6,
ε₀ ≲ 5·10⁻²¹.]""")

# 1.5
rep("""At v* = 7/2 and K̄₁ ≤ 0.11 this is 2ε₀ + 20.9ε₁ < 1/100 (4.996·3·e^0.33 = 20.85, computed).""","""At v* = 7/2 and K̄₁ ≤ 0.11 this is 2ε₀ + 20.9ε₁ < 1/100 (4.996·3·e^0.33 = 20.85, computed). [R-S-DATA: K̄₁ ≤ 0.11 is
to be computed for ĝ (B6). N⁺ = N₀⁺ ∪ N₁ must lie in the domain 𝒪̂ of the approximant, whose fields are defined only for
u < −1 (ξ = arsinh((u + 1)/a); C:23, C:119–122); so u⁺ ∈ (u*, min(u₀, −1)), which binds for D*, where u* = −1.1.]""")

# 1.6
rep("""Independently of K₃, R₀, r_M0 and L_η "are not built" (WPH l.135–136, citing SCOPE-R row T5). So η₀^♯ is itself a model
value until WP-I builds them.""","""Independently of K₃, R₀, r_M0 and L_η "are not built" (WPH l.135–136, citing SCOPE-R row T5). So η₀^♯ is itself a model
value until ~~WP-I builds them~~ [R-S-DATA] WP-G (R₀, r_M0) and WP-F (s_η0 = L_η/4) build them (WPH l.336–341); R₀
exists on FLOAT inputs, and r_M0 and s_η0 have no producer yet (R-WP-PROV l.323).""")

open(p,'w',encoding='utf-8').write(t)
print("ok part1")
