C71 = "chapters/71-explicit-constants.md"
FALLBACK = []
def B(key, f, a, b, new, note=""):
    FALLBACK.append(dict(key=key, file=f, a=a, b=b, new=new, note=note))

B("F1", C71, 24, 28, """
for the index sets as the proofs construct them ([[cor:uc-two-offsets]]). At that point d_acc, d_R and d_NM are bounded above by explicit functions of the admissible ε_K of the gap condition and of the counts of the index sets ([[prop:ec-upper]], [[prop:uc-dependence]]); every admissible ε_K there is below 1.6747859·10⁻¹⁷ ([[thm:is-gap]]), and the admissible ε_K and the number of points of Λ below 3 + ε_+ are not evaluated here, so these bounds are not evaluated. That parameter point is not shown to lie in the set on which [[thm:settling]] is proved ([[rem:ec-point-outside]]), and the bounds at
""", "chapter summary")

B("F2", C71, 33, 33, """
being an explicit number of derivatives; at the computational point K exceeds 2.7493 × 10²⁵
""", "chapter summary")

B("F3", C71, 1497, 1499, """
the index sets. At the computational point [[prop:uc-dependence]] gives d_acc, d_R and d_NM upper bounds that are explicit functions of the admissible ε_K and of the counts of the index sets, which are not evaluated.
""", "thm:loss-d, last sentence")

B("F4", C71, 1809, 1810, """
proved set, and an explicit upper bound for it can hold at points of that set but not on all of it. Likewise, at
""", "rem:ec-lb-unbounded")

B("F5", C71, 2206, 2215, """
**Remark {#rem:ec-upper-point}** (The upper bound at the computational point.) At the computational point ε_g ≤ ε_Υ < 1.46214·10⁻¹⁰ ([[lem:ec-gauge-gap]], [[rem:ec-gauge-gap]]), and for the index sets as the proofs construct them every ε_K with which (G) holds lies below 1.6747859·10⁻¹⁷ ([[thm:is-gap]]). The levels are then less than 1.6747859·10⁻¹⁷ apart, and the first line of [[eq:ec-upper]] is of the order 3/(ε_Kε_g), the order of the lower bound 3R of [[prop:ec-rounds]]. In the second line the levels above 3, about 1/ε_K of them, are each charged at most C_lev = 2N_ι + N̄_Λ + 529, which is quadratic in a bound N̄_Λ for the number N_Λ of points of Λ below 3 + ε_+ ([[lem:cs-levels]], [[prop:uc-dependence]]). The admissible ε_K and N_Λ are not evaluated in this paper, and so neither is the bound.
""", "rem:ec-upper-point")

B("F6", C71, 2759, 2796, """
**Theorem {#thm:uc-integer}** (The loss d at the computational point.) At the computational point, with the index sets as constructed, let the weights be chosen as in [[def:uc-choice]], with ε_K and ε_+ for which the choice is admissible, and the free orders and inner products as in [[def:cs-choices]], and let c_* be the largest of the numbers c(β_k) (1 ≤ k ≤ K), c_b, c′_b and c_0 defined before [[prop:ec-upper]] and c^Ψ(β_k), c^Ψ_b, c′^Ψ_b and c^Ψ_0 of [[lem:uc-dr]]: the largest loss that [[def:ec-accounted-loss]] assigns to a single step outside the long iterations. Then c_* ≤ C_*, at a level β ∈ (3, α] 1 + n_ι ≤ c(β) ≤ C_lev, and

    d_acc ≤ d_R ≤ D_acc,     d_NM ≤ D_NM,     N_NM = 21d_NM + 6 ≤ 21D_NM + 6,                         {#eq:uc-integer}

with C_*, C_lev, D_acc and D_NM the explicit functions of ε_K, ε_+, N̄_Λ, k̄_0, J_* and l_* of [[prop:uc-dependence]]. Every admissible ε_K is below 1.6747859·10⁻¹⁷ ([[thm:is-gap]]); this paper evaluates neither the admissible ε_K nor N_Λ, and so gives no number for D_acc or D_NM. Against these, for every admissible choice of the weights,

    d_NM ≥ d_acc ≥ 3R > 1.2497·10²⁴,     N_NM > 2.624·10²⁵.                                                {#eq:uc-lower}

*Proof.* The bounds for c_* and at the levels above 3 are [[prop:cs-cstar]], [[lem:uc-fourier-count]] and [[lem:cs-levels]] (b), and the others are [[prop:uc-dependence]]; N_NM = 21d_NM + 6 by [[thm:loss-d]]. [[eq:uc-lower]] is [[cor:uc-two-offsets]] (a), whose hypothesis holds by (b) there. ∎
""", "thm:uc-integer")

B("F7", C71, 5122, 5130, """
(d) At the computational point, with the index sets as constructed and the weights, orders and inner products chosen as in [[def:uc-choice]] and [[def:cs-choices]] with an admissible ε_K, J ≤ 8; so L_P ≤ 39 in the class of [[eq:vii-0-1]] and L_P ≤ 44 in the class ℰ_0^½, K ≤ 22d + 345, and K > 22d > 2.7493·10²⁵. In the class ℰ_0^½, k1 > 22d > 2.7493·10²⁵ and K*(a, M, k1) > 1.0078·10⁵¹ for every a ∈ (ℓ0 − 1, 3).
""", "prop:uc-data-order (d)")

B("F8", C71, 5209, 5230, """
(d) At such a choice, ℓ_I < 3.5 and γ_Υ = e_Υ = 1/100 ([[def:ec-point]]), so ℓ^♭_I = 3/2 + ¼ · (99/100) · (1/100) = 60,099/40,000 and 4(ℓ_I − ℓ^♭_I) + 1 < 4(7/2 − 60,099/40,000) + 1 = 89,901/10,000 < 9; so J ≤ 8, the weights being the same for the two classes ([[thm:own-half-settling]]). With L_0 ≤ 23, resp. 28, L_P ≤ 39, resp. 44, and K = 22d + 306 + L_P ≤ 22d + 345. By [[eq:uc-lower]], d ≥ d_acc > 1.2497·10²⁴, so K > 22d > 2.74934·10²⁵. In the class ℰ_0^½, k1 = d_1 + 4 > 22d > 2.74934·10²⁵, and by (c) K*(a, M, k1) > k1 + 4 + (4k1 + 35)(k1 + 2)/3 > (4/3)k1² > (4/3) · 7.5588·10⁵⁰ > 1.0078·10⁵¹. ∎
""", "prop:uc-data-order, proof of (d)")

B("FO1", "chapters/00-front.md", 35, 37, """
damping parameter, so that d is unbounded on that set, and, at a parameter point not shown to lie in it, for every admissible choice of the weights and the index sets as the proofs construct them, d > 1.2497 × 10²⁴; at equality, μ0 = √72 l5², timelike
""", "front matter")

B("FO2", "chapters/01-introduction.md", 155, 156, """
lie in it, d > 1.2497 × 10²⁴ at every admissible choice of the weights, for the index sets as the proofs construct them. A
""", "introduction")

B("FO3", "chapters/03-theorems.md", 316, 319, """
computational point of [[def:ec-point]], which is not shown to lie in that set ([[rem:ec-point-outside]]), d > 1.2497 × 10²⁴ at every admissible choice of the weights ([[cor:uc-two-offsets]]); an upper bound there is an explicit function of the admissible ε_K of the set Λ, which lies below 1.6747859·10⁻¹⁷ ([[thm:is-gap]]) and is not evaluated here.
""", "theorems chapter")

B("FO4", "chapters/03-theorems.md", 363, 366, """
  explicit lower bounds ([[thm:loss-d]], [[cor:uc-two-offsets]]); through the lower bounds, upper bounds for δ and for the modulus of the initial family at 2δ (and λ1 < δ); explicit resolvent bounds on five-dimensional Tangherlini ([[ch:resolvent-bounds]]); and where explicit evaluation of λ1 and δ stops ([[ch:explicit-constants]]).
""", "theorems chapter, list item")

B("FO5", "chapters/90-scope.md", 75, 79, """
loss that this proof's choices produce, not for the least loss with which the tame estimates hold ([[thm:loss-d]]). An upper bound at that point is an explicit function of the admissible ε_K of the set Λ, below 1.6747859·10⁻¹⁷ ([[thm:is-gap]]), and of the counts of the index sets, which are not evaluated here ([[thm:uc-integer]]). The order of the approximant of [[thm:settling]] is K = d_1 + 14 = 22d + 306 + L_P, with L_P ≤ 43 an explicit number of derivatives ([[prop:uc-data-order]]). The
""", "scope chapter")

B("FO6", "chapters/63-own-data.md", 70, 71, """
quadratic in d_1 ([[prop:uc-data-order]]); d is bounded below, and no upper bound for it is evaluated in this paper. The order k_P is what the subtracted
""", "own-data chapter")

B("FO7", "chapters/63-own-data.md", 298, 299, """
([[prop:uc-data-order]]). None of ε, λ1, δ is evaluated, in either class, and no upper bound for d is evaluated. (c) The weights α_1, α′ avoid finitely many more points in each bounded interval.
""", "own-data chapter")

import blocks_main as _bm
_m12 = [b for b in _bm.MAIN if b['key'] == "M12"][0]['new']
_dep = _m12[_m12.index("**Proposition {#prop:uc-dependence}**"):]
for _b in FALLBACK:
    if _b['key'] == "F6":
        _b['new'] = _b['new'].rstrip("\n") + "\n\n" + _dep
        _b['note'] = "thm:uc-integer, then prop:uc-dependence as in M12"

B("F9", C71, 425, 425, """
[[thm:loss-d]] (ii)), and at the computational point [[thm:uc-integer]] bounds d_acc, d_NM and N_NM from above by explicit functions of the admissible ε_K and of the counts of the index sets, which are not evaluated.
""", "rem:ec-other-losses, last sentence")
