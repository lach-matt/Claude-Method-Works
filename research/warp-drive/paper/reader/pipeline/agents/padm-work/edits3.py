exec(open("edit_items.py",encoding="utf-8").read())
additem("71f","71g","71-explicit-constants.md",1769,1773,"- h ≤ 10⁻⁶ (row c2:",
"""- h ≤ 10⁻⁶ ((P0) of [[def:vi-c-admissible]]), for [[lem:ec-lb-ind]] and for 6Θ_η < 2·10⁻⁵;
- (C1), which holds at every h ∈ (0, 10⁻⁶] ([[lem:iv4-1-3]] (a)), to read ι₂(h) − 1 as an indicial root of
  L_b^(0);
- (C4′) of [[sec:iii-f1-1]] ((P2)), only through the existence of the constant ε_ind ([[prop:iii-f1-2-3]] (f));
- z ∈ (0, ½], which (P0) gives, for [[lem:ec-lb-gauge]];""",
"[[rem:ec-lb-conditions]], the bullets on the parameter point")
additem("71g","71h","71-explicit-constants.md",1778,1782,"It uses none of the thresholds that define the proved set",
"""It uses no other condition of an admissible point: not (P1), (P3) or (P4); not h < h_0, h < h_tf, h ∉ 𝖹,
γ_(Υ,H) ≤ ε_0, e_Υ < ε_1, γ_Υ < ε_1 or z ∉ 𝖹_exc, by which [[prop:vi-c-adm-exist]] exhibits such points; not (C2),
(C3) or (C5), nor (C4) beyond (C4′); not (G) beyond ε_K < ε_Υ, nor (G⁺), (Ex1)–(Ex4) or (A_J); and not the data
classes (rows d1–d2), the parameter set ℬ_* (rows b1–b4) or the smallness of row n1. So the bound holds on the proved
set without any threshold being evaluated. It holds as well at every (h, z) ∈ (0, 10⁻⁶] × (0, ½] at which the
constructions of [[sec:ec-floor]] are run""",
"[[rem:ec-lb-conditions]], the paragraph after the bullets")
additem("71h","71i","71-explicit-constants.md",1787,1795,"**Remark {#rem:ec-lb-unbounded}**",
"""**Remark {#rem:ec-lb-unbounded}** (No upper bound holds on all of the proved set.) Admissible points exist with h
arbitrarily close to 0 ([[prop:vi-c-adm-exist]]), and at each of them [[thm:vi-c-2-1]] completes the choice of the
parameters; there [[thm:ec-lb-proved]] gives d_NM > 0.3168γ_C² = 0.3168h⁻². So d_NM is unbounded on the proved set, and
an explicit upper bound for it can hold at points of that set but not on all of it; in particular d_NM exceeds
1.57157·10⁵⁰, the bound of [[thm:uc-integer]], at every point of the proved set with h ≤ 4.48·10⁻²⁶. Likewise, at a
fixed h ∈ 𝖧 the points of [[prop:vi-c-adm-exist]] have e_Υ and γ_Υ arbitrarily small, so z takes values arbitrarily
close to 0, where the first bound of [[eq:ec-lb-numbers]] grows like z⁻². If (h, γ_(Υ,H), 1/100, 1/100) is an
admissible point for some h and γ_(Υ,H), the theorem gives d_NM > 1.4032·10²⁰ there, as at the computational point,
and the larger bound d_NM > 0.3168γ_C² when h < 4.75·10⁻¹¹. The bound 1.2497·10²⁴ of [[cor:uc-two-offsets]] rests on
the gap""",
"[[rem:ec-lb-unbounded]]")
open(p,"w",encoding="utf-8").write(s)
