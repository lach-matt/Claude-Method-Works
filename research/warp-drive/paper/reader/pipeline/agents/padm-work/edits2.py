exec(open("edit_items.py",encoding="utf-8").read())
setitem("34a","34-s15-linearised.md",76,77,"fixed in [[sec:iv4-0]], for which",
"""fixed in [[sec:iv4-0]], for which (1 − e_C)(1 − v_C)γ_C > 100 and the constraint propagation operator □^C_b of
[[eq:iii-e-1-1]] has the properties of [[thm:iii-e-1-1]]. Every result below holds as well, with the same proof, at
every admissible point of the parameters ([[def:vi-c-admissible]], [[thm:vi-c-adm-holds]]). The *linearised
gauge-fixed Einstein operator* is""")
setitem("46a","46-s27-nonlinear.md",89,93,"*Parameters* ([Hin26, Section 13.1, Step 1]).",
"""*Parameters* ([Hin26, Section 13.1, Step 1]). The constraint damping E_C has v_C = ½, e_C = 1/102400 and C_0 = 100
([[eq:iv4-0-1]]), and γ_C = h⁻¹. The gauge modification E_Υ = (c_Υ, e_Υ, γ_Υ; c_(Υ,H), γ_(Υ,H)) has c_Υ and c_(Υ,H)
as in [[sec:iii-d-1]] and [[lem:iii-d1-3-1]]. The point (h, γ_(Υ,H), e_Υ, γ_Υ) is admissible ([[def:vi-c-admissible]]):
h ≤ 10⁻⁶, so that s_C := (1 − e_C)(1 − v_C)γ_C > 100, 0 < e_Υ < 1 and 0 < γ_Υ < ¼; □^C_b has the properties (1)–(2)
of [[thm:iii-e-1-1]], (C4′) of [[sec:iii-f1-1]] and tf-admissibility with the weights in (1, 2); □^Υ_b has the mode
stability of [[prop:iii-d1-4-1]]; and Λ_tf(γ_Υ, e_Υ) < 1, so that L_b has the tf-admissibility of
[[prop:iii-f1-3-3]]. Such points exist: h ∈ 𝖧 ([[eq:iv4-0-1]]) with γ_(Υ,H) ∈ (0, ε_0], e_Υ ∈ (0, min(ε_1, ½)] and
γ_Υ ∈ (0, min(ε_1, ¼)) ([[prop:vi-c-adm-exist]]). The data index set ℰ_0 and the weight ℓ_0 satisfy""")
setitem("71a","71-explicit-constants.md",26,28,"most an integer below 1.57157 × 10⁵⁰, and N_NM at most one below",
"""most an integer below 1.57157 × 10⁵⁰, and N_NM at most one below 3.30029 × 10⁵¹ ([[thm:uc-integer]]). That parameter
point is not shown to lie in the set on which [[thm:settling]] is proved ([[rem:ec-point-outside]]), and the bounds at
it bound what this proof's choices produce, not the optimal loss. The""")
import re
i=s.index('("71b",')
m=re.compile(r'\("71b", .*?\n(  ".*?"\),)', re.S).match(s,i)
s=s[:i]+'("71b", "71-explicit-constants.md", 52, 68, "**Remark {#rem:ec-point-outside}**", REM_EC,\n  "[[rem:ec-point-outside]] (combined text: P-LB as merged, P-T78 text 8, P-T49 text 7 and this file)"),'+s[m.end():]
setitem("71c","71-explicit-constants.md",4961,4968,"positive by the proof of [[thm:settling]]. Explicit values stop",
"""positive by the proof of [[thm:settling]]. Explicit values stop first upstream of every constant: the proof fixes the
gauge and damping parameters only at admissible points ([[def:vi-c-admissible]]), which it exhibits only below
thresholds whose existence it proves ([[prop:vi-c-adm-exist]]; the conditions of tf-admissibility on the gauge are
explicit, [[prop:tf-gauge-explicit]]), and the cut-offs and orders of its function spaces only up to admissibility, so
explicit constants need those choices made with numbers, which this chapter does only at a point not shown to lie in
the proved set: [[def:ec-point]] for the gauge and damping parameters, and [[def:uc-choice]] and [[def:cs-choices]] for
the weights, orders and inner products on which d depends. The lower bound for d of [[thm:ec-lb-proved]] needs no such
choice: it holds at every point of the proved set as an explicit function of the gauge and damping parameters, and it
tends to infinity as z tends to 0 or γ_C to infinity, so that no upper bound for d holds on all of that set
([[rem:ec-lb-unbounded]]). Among the inputs""",
"[[rem:ec-not-evaluated]] (combined text: P-LB as merged, P-T78 text 9 and this file)")
setitem("00a","00-front.md",35,38,"that set, and, at a parameter point outside it",
"""that set, and, at a parameter point not shown to lie in it, for one admissible choice of the weights, orders and inner
products and the index sets as the proofs construct them, 1.2497 × 10²⁴ < d < 1.57157 × 10⁵⁰; at equality,
μ0 = √72 l5², timelike curves of g_λ cross the boundary in a layer whose width tends to zero with λ; and at the
physical wavelength 10 l5 there is no separation of scales, existence holding where the solution is the seed.""")
setitem("01a","01-introduction.md",154,156,"([[thm:ec-lb-proved]]), so that d is unbounded on that set.",
"""([[thm:ec-lb-proved]]), so that d is unbounded on that set. At a point of the gauge and damping parameters not shown
to lie in it, d > 1.2497 × 10²⁴ at every admissible choice of the weights, for the index sets as the proofs construct
them, and d < 1.57157 × 10⁵⁰ at one admissible choice of the weights, orders and inner products ([[thm:uc-integer]]).
A""")
setitem("03a","03-theorems.md",354,358,"  and γ_C² ([[thm:ec-lb-proved]]); at a parameter point that lies outside",
"""  and γ_C² ([[thm:ec-lb-proved]]); at a parameter point that is not shown to lie in the proved set, explicit lower
  bounds ([[thm:loss-d]]) and explicit upper bounds for d and N_NM at one admissible choice of the weights, orders and
  inner products ([[thm:uc-integer]]); through the lower bounds, upper bounds for δ and for the modulus of the initial
  family at 2δ (and λ1 < δ); explicit resolvent bounds on five-dimensional Tangherlini ([[ch:resolvent-bounds]]); and
  where explicit evaluation of λ1 and δ stops ([[ch:explicit-constants]]).""")
setitem("90a","90-scope.md",77,79,"computational point is a point at which",
"""computational point is a point at which the formulas of the proof can be evaluated, and it is not shown to lie in the
set on which [[thm:settling]] is proved ([[rem:ec-point-outside]]). No result of [[ch:explicit-constants]] is used in
the proof of any theorem outside that chapter; the explicit indices of [[prop:ii-a1-2-4]] and [[lem:ii-a-8-5]], which""")
setitem("90b","90-scope.md",83,85,"Explicit values stop upstream",
"""Explicit values stop upstream of every constant of [[thm:settling]]: the proof fixes the gauge and damping parameters
only at admissible points, which it exhibits only below thresholds whose existence it proves (the conditions of
tf-admissibility on the gauge are explicit: e_Υ ≤ ½ and γ_Υ ≤ ¼ suffice, [[prop:tf-gauge-explicit]]), and the cut-offs
and orders of its function spaces only up to admissibility; arguments by contradiction, compactness and defect measures
give constants without a value; and the""",
"[[sec:scope-constants]], the paragraph on explicit values (combined text: P-T78 text 10 and this file)")
additem("71c","71d","71-explicit-constants.md",1546,1547,"The lower bound of [[thm:loss-d]] (ii) is stated at the computational point",
"""The lower bound of [[thm:loss-d]] (ii) is stated at the computational point, which is not shown to lie in the set on
which [[thm:settling]] is proved ([[rem:ec-point-outside]]). This section proves a lower bound for d_acc, and so for""",
"[[sec:ec-lb-proved]], the opening paragraph")
additem("71d","71e","71-explicit-constants.md",1707,1709,"**Theorem {#thm:ec-lb-proved}**",
"""**Theorem {#thm:ec-lb-proved}** (The loss at every point of the proved set.) Let the admissible point
(h, γ_(Υ,H), e_Υ, γ_Υ) of row a1 of [[sec:vi-c-1]], with γ_C = h⁻¹, the constants ε_Υ and ε_ind, and the weights be
chosen as in [[thm:settling]], that is, so that the conditions of [[sec:vi-c-1]] hold ([[thm:vi-c-2-1]]). Put
z := 4e_Υγ_Υ², let g be the function of""",
"[[thm:ec-lb-proved]], the first sentence")
additem("71e","71f","71-explicit-constants.md",1727,1730,"*Proof.* *The gaps.* By rows c1–c2",
"""*Proof.* *The gaps.* By row c1 of [[sec:vi-c-1]] and (P0) of [[def:vi-c-admissible]], (v_C, e_C) = (1/2, 1/102400),
h ≤ 10⁻⁶ and z ∈ (0, ¼) ⊂ (0, ½]. [[sec:iii-d2-1]] fixes ε_Υ below half the least distance between distinct points of
ℳ, so ε_Υ < g(z) by [[lem:ec-lb-gauge]]. (C1) holds, as h ≤ 10⁻⁶ ([[lem:iv4-1-3]] (a)), and ε_ind is a constant with
[[eq:iii-f1-2-2]] ([[eq:iii-i9-1-1]]); so ε_ind < 40h/13 by [[lem:ec-lb-ind]].""",
"the proof of [[thm:ec-lb-proved]], *The gaps*")
open(p,"w",encoding="utf-8").write(s)
