import sys
p = sys.argv[1]
t = open(p).read()
R = []
def rep(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:70])
    t = t.replace(old, new)
# M1 (i) opening
rep("""This subsection shows that the conditions (X) and (T) of [[thm:tl5-wg-data]] hold at the first stage of the problem at
10 l5 for an explicit background built from the seed and the data ([[cor:tl5-xt-data]]), and states them for every other
background as explicit inequalities on its departure from the data along N₁ ([[thm:tl5-xt]]). Three facts make this
possible.""", """This subsection shows that the conditions (X) and (T) of [[thm:tl5-wg-data]] hold at the first stage of the problem at
10 l5 when u* < −1, for an explicit background built from the seed and the data ([[cor:tl5-xt-data]]), and that for
every other background with the seed's values and first derivatives on N₀⁺ they follow from explicit inequalities on
its departure from the data along N₁ ([[thm:tl5-xt]]). Three facts make this
possible.""")
# M1 (ii) edit 2 new text
rep("""    whenever two explicit conditions on N⁺ hold ([[thm:tl5-wg-data]], [[cor:tl5-wg-data-first-stage]]); at the first
    stage they hold for an explicit background built from the seed and the data ([[cor:tl5-xt-data]]), and for any other
    background they are explicit inequalities on its departure from the data along N₁ ([[thm:tl5-xt]]). By""",
"""    whenever two explicit conditions on N⁺ hold ([[thm:tl5-wg-data]], [[cor:tl5-wg-data-first-stage]]); at the first
    stage with u* < −1 they hold for an explicit background built from the seed and the data ([[cor:tl5-xt-data]]), and
    for a background with the seed's values and first derivatives on N₀⁺ they follow from explicit inequalities on its
    departure from the data along N₁ ([[thm:tl5-xt]]). By""")
# M1 (iii) edit 3 new text
rep("""    explicit conditions of [[thm:tl5-wg-data]] for the invertibility of the map and for (W4). [[sec:tl5-xt]] shows that
    they hold at the first stage.""", """    explicit conditions of [[thm:tl5-wg-data]] for the invertibility of the map and for (W4). [[sec:tl5-xt]] shows that
    they hold at the first stage when u* < −1, for an explicit background.""")
# m1 + n4: lem:tl5-xt-rx numbers
rep("""most 2ℓ W̄ (r_e + X̄). With 2ℓ² ≤ 1.1064, 2ℓ ≤ 1.4876 and r_e ≤ 11.7351 ([[cor:cone-compare]], [[eq:cone-v]]), at the
first seed 2ℓ² W̄ ≤ 2.20174 × 10⁻³, X̄ ≤ 0.0258377/0.997798 ≤ 0.025895 and X̄′ ≤ 2.96033 × 10⁻³ × 11.76100 ≤
0.034817; at the second 2ℓ² W̄ ≤ 9.4598 × 10⁻⁴, X̄ ≤ 0.0111011/0.999054 ≤ 0.011112 and X̄′ ≤ 1.27190 × 10⁻³ × 11.74622
≤ 0.014940. ∎""", """most 2ℓ W̄ (r_e + X̄). With 2ℓ² ≤ 1.1064, 2ℓ ≤ 1.4876 (the proof of [[cor:cone-compare]]) and r_e ≤ 11.7351
([[eq:cone-v]]), at the first seed 2ℓ² W̄ ≤ 2.20174 × 10⁻³, X̄ ≤ 0.0258377/0.997798 ≤ 0.025895 and X̄′ ≤ 2.96033 ×
10⁻³ × 11.76100 ≤ 0.034817; at the second 2ℓ² W̄ ≤ 9.4598 × 10⁻⁴, X̄ ≤ 0.0111012/0.999054 ≤ 0.011112 and
X̄′ ≤ 1.271898 × 10⁻³ × 11.746212 ≤ 0.014940. ∎""")
# m2: remark
rep("""**Remark {#rem:tl5-xt-background}** (The background of the estimate.) ĝ_♮ serves [[thm:tl5-wg]]: it gives data in the
wave gauge and the local existence, uniqueness and continuation of the reduced problem for the first stage. It is the
seed outside the strip |u + 10| < η₁, and across the strip it passes from the data to the seed, so its Ricci tensor there
is not small. A background for an a priori estimate needs a small Ricci tensor on all of D̄, and so carries the incoming
wave on all of D̄; by [[prop:tl5-xt-seed]] the seed itself does not satisfy (T) for κ_m below 0.019 and 0.011. For such a
background, if its values and first derivatives on N₀⁺ are the seed's, (X) and (T) reduce to [[eq:tl5-xt-condition]] or
[[eq:tl5-xt-condition-general]] on N₁ alone. If G^♯ − ĝ is to vanish with its partial derivatives of order at most k on
N₀⁺, [[lem:tl5-xt-order]] asks that ĝ − g′ vanish to order k + 1 there; for k ≥ 3, by [[lem:tl5-xt-seed-jets]] (b), the
derivatives in v of ĝ of the orders 4 to k + 1 at the points of N₀⁺ must then be those of the development, which at order
4 are not the seed's.""", """**Remark {#rem:tl5-xt-background}** (The background of the estimate.) ĝ_♮ serves [[thm:tl5-wg]]: it gives data in the
wave gauge and the local existence, uniqueness and continuation of the reduced problem for the first stage. It is the
seed outside the strip |u + 10| < η₁, and across the strip it passes from the data to the seed; nothing here bounds its
Ricci tensor there. A background for an a priori estimate is to have a small Ricci tensor on all of D̄; by
[[prop:tl5-xt-seed]] the seed itself does not satisfy (T) for κ_m ≤ 0.01967 at the first seed when v* ≥ 9/4, nor for
κ_m ≤ 0.01100 at the second when v* ≥ 2. For a background whose values and first derivatives on N₀⁺ are the seed's,
(X) and (T) follow from [[eq:tl5-xt-condition]] or [[eq:tl5-xt-condition-general]], conditions on N₁ alone. For
G^♯ − ĝ to vanish with its partial derivatives of order at most k on N₀⁺ by [[lem:tl5-xt-order]], ĝ − g′ is to vanish to
order k + 1 there; for k ≥ 3, by [[lem:tl5-xt-seed-jets]] (b), this asks that the derivatives in v of ĝ of the orders 4
to k + 1 at the points of N₀⁺ be those of the development, which at order 4 are not the seed's.""")
# m3: sign of trchi
rep("""trχ = 3∂_vR/R, χ being that of g′, whose leaf metric on N₁ is the data's ([[lem:tl5-leaf-expansion]]).""",
"""trχ = 3∂_vR/R, χ being that of g′, whose leaf metric on N₁ is the data's ([[lem:tl5-leaf-expansion]]); and ∂_vR =
(f/2) ∂_rR > 0 on N₁ by [[prop:cone-exact]] (a), so (1/2) |trχ| = (3/2) ∂_vR/R.""")
# m4: lem:tl5-seed (d) citations
rep("""being 𝒢 computed from the seed's fields, since R_s(−10, v) = r ([[lem:tl5-seed]] (d)); and 𝒢 contains derivatives of W, b
and γ with at most one derivative in v, so 𝒢 − 𝒢_s vanishes to order 2 at v = 1/2. As r_s² ρ_s(1/2) = −r_s² f(r_s)/f(10),""",
"""being 𝒢 computed from the seed's fields, since R_s(−10, v) = r (the proof of [[lem:tl5-seed]] (d)); and 𝒢 contains
derivatives of W, b and γ with at most one derivative in v, so 𝒢 − 𝒢_s vanishes to order 2 at v = 1/2. As
r_s² ρ_s(1/2) = −r_s² f(r_s)/f(10),""")
rep("""([[lem:tl5-seed]] (d)); and ∂_uγ̂ = ∂_uγ_s + λγ_N.""", """(the proof of [[lem:tl5-seed]] (d)); and ∂_uγ̂ = ∂_uγ_s + λγ_N.""")
# n1
rep("""ξ₁ = 0, and the formula of [[thm:tl5-wg-data]] gives G^♯⁻¹ = g_N⁻¹ on N₁.""",
"""ξ₁ = 0, and the formula of [[thm:tl5-wg-data]] gives G^♯⁻¹ = g_N⁻¹ on N₁; on N₀⁺, G^♯ = g_N by (a).""")
# n2
rep("""[[lem:tl5-xt-order]] (c) with m = 3 gives the order 2. ∎""", """[[lem:tl5-xt-order]] (c) with m = 3 gives the order 2. As g_N is smooth data in the gauge on N⁺ satisfying the
constraints ([[cor:tl5-wg-data-first-stage]]) and ĝ_♮ is a background, [[thm:tl5-wg]] applies. ∎""")
# n3
rep("""gauge vector of the development is a multiple of ∂_v whose size is the difference of the transverse derivatives of R
([[lem:tl5-xt-gauge]]),""", """gauge vector of the development is ∂_v times 3e^(−2W)/(2R) times the difference of the transverse derivatives of R
([[lem:tl5-xt-gauge]]),""")
# n5
rep("""G_x = R² e^(−2(P+Q))/(4(1 − x²)) and |P + Q| = |(1 + x) m + (1 − x) n|/3 ≤ 2φ/3,""",
"""G_x = R² e^(−2(P+Q))/(4(1 − x²)) and |P + Q| = |(1 + x) m + (1 − x) n|/3 ≤ 2φ/3, by the Cauchy–Schwarz inequality
and h ((1 + x)² + (1 − x)²)^(1/2) = 2,""")
# n6
rep("""K̄₁ ≥ K₁, for instance the value of the formula of
[[lem:tl5-xt-gauge]] (a).""", """K̄₁ ≥ K₁, for instance K₁ itself, given by the
formula of [[lem:tl5-xt-gauge]] (a).""")
# n7
rep("""admissible departure of ĝ from the data along N₁, and nothing else. Neither condition involves N₀⁺, beyond the agreement
of ĝ with the seed to first order there.""", """departure of ĝ from the data along N₁ that they admit, and nothing else. Neither condition involves N₀⁺, beyond the
agreement of ĝ with the seed to first order there.""")
open(p, 'w').write(t)
