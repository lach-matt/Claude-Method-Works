P = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-LB.md"
t = open(P, encoding="utf-8").read()

def rep(old, new, count=1):
    global t
    n = t.count(old)
    assert n == count, (n, old[:80])
    t = t.replace(old, new)

# m1
rep("which [[thm:settling]] is proved ([[rem:ec-point-outside]]). This section proves a lower bound for d_acc, and so for\n"
    "d_NM, N_NM and δ, at every point of that set, as an explicit function of the gauge parameter z = 4e_Υγ_Υ² and of\n",
    "which [[thm:settling]] is proved ([[rem:ec-point-outside]]). This section proves a lower bound for d_acc, and so for\n"
    "d_NM and N_NM, and an upper bound for δ, at every point of that set, in terms of the gauge parameter z = 4e_Υγ_Υ² and\n"
    "of ")
# re-wrap the rest of that sentence: 'of h = γ_C⁻¹, γ_C being ...'
rep("of h = γ_C⁻¹, γ_C being the damping parameter. The proof of [[prop:ec-rounds]] uses the point only through upper bounds\n"
    "for ε_g, ε_K and η_2.",
    "of h = γ_C⁻¹, γ_C being the damping parameter. The proof of [[prop:ec-rounds]] uses the point only through upper\n"
    "bounds for ε_g, ε_K and η_2.")

# n9
rep("[[lem:ec-gauge-gap]] shows 𝔡_ℳ = d₁(8) − d₂(7); and g(4·10⁻⁶) < 1.46214·10⁻¹⁰, the number δ̂ of [[prop:ec-rounds]]. The\n"
    "leading coefficient 1/13680 = 5/171 − 7/240 does not depend on z.\n",
    "[[lem:ec-gauge-gap]] shows 𝔡_ℳ = d₁(8) − d₂(7); and g(4·10⁻⁶) < 1.46214·10⁻¹⁰, the number δ̂ of [[prop:ec-rounds]].\n")

# n1
rep("last from f₂ = 2 + 10e + O(h). For 0 ≤ ξ ≤ 40/13 and 0 < e < 10⁻⁵, each p_j is bounded by the sum of the moduli of its\n"
    "terms, taken at ξ = 40/13 and e = 10⁻⁵:\n",
    "last from f₂ = 2 + 10e + O(h). For 0 ≤ ξ ≤ 40/13 and 0 < e < 10⁻⁵, each p_j is bounded by the sum of the moduli of its\n"
    "terms, each coefficient taken at its largest modulus for 0 ≤ e ≤ 10⁻⁵ and each power of ξ at ξ = 40/13:\n")

# m4: rename the abstract bounds of lem:ec-lb-rounds and thm:ec-lb-proved to B_g and B_η
start = t.index("**Lemma {#lem:ec-lb-rounds}**")
end = t.index("**Remark {#rem:ec-lb-unbounded}**")
mid = t[start:end].replace("δ̂", "B_g").replace("δ̄", "B_η")
t = t[:start] + mid + t[end:]

# n4, n5, n6, n7 in rem:ec-lb-conditions
rep("- (v_C, e_C) = (1/2, 1/102400) (row c1 of [[sec:vi-c-1]]), through e in P_2;\n",
    "- (v_C, e_C) = (1/2, 1/102400) (row c1 of [[sec:vi-c-1]]), through v = 1/2 and e in P_2 and [[eq:s14-f-two]];\n")
rep("  L_b^(0);\n- z ∈ (0, ½] (row u5), for [[lem:ec-lb-gauge]];\n",
    "  L_b^(0);\n- (C4) (row c3), only through the existence of the constant ε_ind ([[prop:iii-f1-2-3]] (f));\n"
    "- z ∈ (0, ½] (row u5), for [[lem:ec-lb-gauge]];\n")
rep("bounds ε_1, ε_L and γ_1 on e_Υ and γ_Υ; not z ∉ 𝖹_exc; not (C2)–(C5), beyond the existence of the constant ε_ind,\n"
    "which (C4) gives ([[prop:iii-f1-2-3]] (f)); not (G) beyond ε_K < ε_Υ, nor (G⁺), (Ex1)–(Ex4) or (A_J); and not the data\n"
    "classes, the parameter set ℬ_* or the smallness of rows d1–d2, b1–b4 and n1. So the bound\n",
    "bounds ε_1, ε_L and γ_1 on e_Υ and γ_Υ; not z ∉ 𝖹_exc; not (C2), (C3) or (C5), nor (C4) beyond the existence of ε_ind;\n"
    "not (G) beyond ε_K < ε_Υ, nor (G⁺), (Ex1)–(Ex4) or (A_J); and not the data classes (rows d1–d2), the parameter set ℬ_*\n"
    "(rows b1–b4) or the smallness of row n1. So the bound\n")
rep("conditions listed. At the computational point it gives d_acc > 3(1 − 2·10⁻⁵)g(4·10⁻⁶)⁻² > 1.4032·10²⁰, which is the\n"
    "bound of [[thm:loss-d]] (ii).\n",
    "conditions listed. At the computational point it gives d_acc > 3(1 − 2·10⁻⁵)g(4·10⁻⁶)⁻² > 1.4032·10²⁰, which implies\n"
    "the bound 1.403 × 10²⁰ of [[thm:loss-d]] (ii).\n")

# n2, n3 in text 3
rep("[[eq:iv4-0-1]], whose supremum h_* = min(10⁻⁶, h_0, h_tf) is at most 10⁻⁶ whatever the values of h_0 and h_tf, and 𝖧\n"
    "is open at h_*; so h = 10⁻⁶ is not in 𝖧 ([[rem:s14-eps-ind-scope]]). Whether the gauge half of the point lies in the\n",
    "[[eq:iv4-0-1]], whose supremum h_* = min(10⁻⁶, h_0, h_tf) is at most 10⁻⁶ whatever the values of h_0 and h_tf, and 𝖧\n"
    "⊂ (0, h_*); so h = 10⁻⁶ is not in 𝖧 ([[rem:s14-eps-ind-scope]]). Whether the gauge half of the point lies in the\n")
rep("existence is proved and whose values are not determined, and whether (γ_Υ, e_Υ) = (1/100, 1/100) lies below them is\n"
    "not decided. [[def:ec-point]] does not fix the parameter γ_(Υ,H) of the horizon modification (row u2 of\n",
    "existence is proved and whose values are not determined, and (γ_Υ, e_Υ) = (1/100, 1/100) is not shown to lie below them.\n"
    "[[def:ec-point]] does not fix the parameter γ_(Υ,H) of the horizon modification (row u2 of\n")

# m3 text 4
rep("New, the five lines:\n\nThe bounds (ii) are lower bounds",
    "New, the six lines:\n\nThe bounds (ii) are lower bounds")
rep("bound rises to 3R > 1.2497 × 10²⁴ ([[cor:uc-two-offsets]]). At every point of the set on which [[thm:settling]] is\n"
    "proved, d_acc ≥ 3R > 3(1 − 2·10⁻⁵) max(g(z)⁻², (13γ_C/40)²), an explicit function of the gauge and damping parameters\n"
    "([[thm:ec-lb-proved]]). The bound (iii) is explicit in the numbers of steps, which\n",
    "bound rises to 3R > 1.2497 × 10²⁴ ([[cor:uc-two-offsets]]). At every point of the set on which [[thm:settling]] is\n"
    "proved, d_acc ≥ 3R > 3(1 − 2·10⁻⁵) max(g(z)⁻², (13γ_C/40)²), where z = 4e_Υγ_Υ² is that point's gauge parameter, not\n"
    "4·10⁻⁶, and g is the function of [[eq:ec-lb-g]] ([[thm:ec-lb-proved]]). The bound (iii) is explicit in the numbers of\n"
    "steps, which\n")

# m2 text 6
rep("of the gauge and damping parameters, and it tends to infinity as they tend to 0, so that no upper bound for d holds on\n"
    "all of that set ([[rem:ec-lb-unbounded]]). Among the inputs\n",
    "of the gauge and damping parameters, and it tends to infinity as z tends to 0 or γ_C to infinity, so that no upper\n"
    "bound for d holds on all of that set ([[rem:ec-lb-unbounded]]). Among the inputs\n")

# n8, m5 (item 11)
rep("*11. Unchanged.* [[def:ec-point]], [[lem:ec-gauge-gap]], [[rem:ec-gauge-gap]], [[prop:ec-rounds]] (whose last sentence,\n"
    "on every h ∈ 𝖧 with the same (γ_Υ, e_Υ), stays true and is the case z = 4·10⁻⁶ of [[thm:ec-lb-proved]]), the statement\n"
    "of [[thm:loss-d]], [[cor:uc-two-offsets]], [[thm:uc-reduction]], [[thm:uc-integer]] with [[eq:uc-lower]], and every\n"
    "statement of [[ch:s14]] keep their texts.",
    "*11. Unchanged.* [[def:ec-point]], [[lem:ec-gauge-gap]], [[rem:ec-gauge-gap]], [[prop:ec-rounds]] (whose last sentence,\n"
    "on every h ∈ 𝖧 with the same (γ_Υ, e_Υ), stays true and follows from [[thm:ec-lb-proved]] at z = 4·10⁻⁶), the statement\n"
    "of [[thm:loss-d]], [[cor:uc-two-offsets]], [[thm:uc-reduction]], [[thm:uc-integer]] with [[eq:uc-lower]], and every\n"
    "statement of [[ch:s14]] except [[rem:s14-eps-ind-scope]] (text 12) keep their texts.")
open(P, "w", encoding="utf-8").write(t)
print("ok")
