import os, sys, re
P = os.path.dirname(os.path.abspath(__file__)) + "/"
os.chdir(P); sys.path.insert(0, P)
from wrap import wrap
SRC = P + "../padm-src/research/warp-drive/paper/reader/chapters/"
exec(open("edit_items.py", encoding="utf-8").read())
def L(f, a, b):
    return "\n".join(open(SRC + f, encoding="utf-8").read().split("\n")[a-1:b])
def sub(old, pairs, first="", cont=""):
    t = " ".join(x.strip() for x in old.split("\n"))
    if first: t = t[len(first.strip()) and 0:]
    for a, b in pairs:
        assert t.count(a) == 1, (a, t[:80])
        t = t.replace(a, b)
    return t
def W(t, first="", cont=""):
    if first:
        assert t.startswith(first.strip() + " ") or first == "  "
    return wrap(" ".join(t.split()), first=first, cont=cont)
def item(key, f, a, b, pairs, title, after=None, first="", cont=""):
    old = L(f, a, b)
    pre = old.split("\n")[0][:60].strip()
    t = " ".join(x.strip() for x in old.split("\n"))
    for x, y in pairs:
        assert t.count(x) == 1, (key, x)
        t = t.replace(x, y)
    new = wrap(t, first=first, cont=cont) if not first else wrap(t, first=first, cont=cont)
    if after: additem(after, key, f, a, b, pre.replace('"', '\\"'), new, title)
    else: setitem(key, f, a, b, pre.replace('"', '\\"'), new, title)

# 46a: the parameters of sec:iii-k-0
setitem("46a", "46-s27-nonlinear.md", 89, 93, "*Parameters* ([Hin26, Section 13.1, Step 1]).", wrap(" ".join("""
*Parameters* ([Hin26, Section 13.1, Step 1]). The constraint damping E_C has v_C = ½, e_C = 1/102400 and C_0 = 100
([[eq:iv4-0-1]]), and γ_C = h⁻¹. The gauge modification E_Υ = (c_Υ, e_Υ, γ_Υ; c_(Υ,H), γ_(Υ,H)) has c_Υ and c_(Υ,H)
as in [[sec:iii-d-1]] and [[lem:iii-d1-3-1]]. The point (h, γ_(Υ,H), e_Υ, γ_Υ) is admissible ([[def:vi-c-admissible]]):
s_C := (1 − e_C)(1 − v_C)γ_C > 100, the indicial roots of □^C_b satisfy (C1) of [[sec:iii-f1-1]], 0 < e_Υ < 1 and
0 < γ_Υ < ¼; □^C_b has the properties (1)–(2) of [[thm:iii-e-1-1]], (C4′) of [[sec:iii-f1-1]] and tf-admissibility
with the weights in (1, 2); □^Υ_b has the mode stability of [[prop:iii-d1-4-1]]; and Λ_tf(γ_Υ, e_Υ) < 1, so that L_b
has the tf-admissibility of [[prop:iii-f1-3-3]]. Such points exist: h ∈ 𝖧 ([[eq:iv4-0-1]]) with γ_(Υ,H) ∈ (0, ε_0],
e_Υ ∈ (0, min(ε_1, ½)] and γ_Υ ∈ (0, min(ε_1, ¼)) ([[prop:vi-c-adm-exist]]). The data index set ℰ_0 and the weight ℓ_0
satisfy""".split())))

CH = "71-explicit-constants.md"
GE = "γ_C ≥ 10⁶"
# opening paragraph, the lower bound sentence
item("71o", CH, 18, 21,
     [("at every point of the set on which [[thm:settling]] is proved, where z = 4e_Υγ_Υ² and γ_C are the gauge and damping parameters",
       "at every point of the set on which [[thm:settling]] is proved at which γ_C ≥ 10⁶, where z = 4e_Υγ_Υ² and γ_C are the gauge and damping parameters")],
     "the opening paragraph, the lower bound on the proved set", after="42a")
# paragraph after thm:loss-d
item("71p", CH, 1478, 1479,
     [("At every point of the set on which [[thm:settling]] is proved, d_acc",
       "At every point of the set on which [[thm:settling]] is proved at which h ≤ 10⁻⁶, d_acc")],
     "the paragraph after [[thm:loss-d]]", after="71o")
# prop:ec-delta-cap
item("71q", CH, 1529, 1530,
     [("at every point of the proved set, [[cor:ec-lb-delta]]", "at every point of the proved set with h ≤ 10⁻⁶, [[cor:ec-lb-delta]]")],
     "[[prop:ec-delta-cap]], the sentence after the display", after="71p")
# sec:ec-lb-proved, the opening paragraph
setitem("71d", CH, 1549, 1556, "The lower bound of [[thm:loss-d]] (ii) is stated at the computational point", wrap(" ".join("""
The lower bound of [[thm:loss-d]] (ii) is stated at the computational point, which is not shown to lie in the set on
which [[thm:settling]] is proved ([[rem:ec-point-outside]]). This section proves a lower bound for d_acc, and so for
d_NM and N_NM, and an upper bound for δ, at every point of that set with h ≤ 10⁻⁶, in terms of the gauge parameter
z = 4e_Υγ_Υ² and of h = γ_C⁻¹, γ_C being the damping parameter. The proof of [[prop:ec-rounds]] uses the point only
through upper bounds for ε_g, ε_K and η_2. Here ε_Υ is bounded at every z ∈ (0, ½] ([[lem:ec-lb-gauge]]) and ε_ind at
every h ∈ (0, 10⁻⁶] ([[lem:ec-lb-ind]]), and the count of [[prop:ec-rounds]] is run with general bounds
([[lem:ec-lb-rounds]]); [[thm:ec-lb-proved]] assembles them, and [[rem:ec-lb-conditions]] lists the conditions that the
proof uses. Throughout, (v_C, e_C) = (1/2, 1/102400) as in [[eq:iv4-0-1]], and e := e_C.""".split())),
  "[[sec:ec-lb-proved]], the opening paragraph")
setitem("71e", CH, 1710, 1712, "**Theorem {#thm:ec-lb-proved}**", wrap(" ".join("""
**Theorem {#thm:ec-lb-proved}** (The loss at every point of the proved set with h ≤ 10⁻⁶.) Let the admissible point
(h, γ_(Υ,H), e_Υ, γ_Υ) of row a1 of [[sec:vi-c-1]], with h ≤ 10⁻⁶ and γ_C = h⁻¹, the constants ε_Υ and ε_ind, and the
weights be chosen as in [[thm:settling]], that is, so that the conditions of [[sec:vi-c-1]] hold ([[thm:vi-c-2-1]]).
Put z := 4e_Υγ_Υ², let g be the function of""".split())),
  "[[thm:ec-lb-proved]], the title and the first sentence")
setitem("71f", CH, 1730, 1733, "*Proof.* *The gaps.* By rows c1–c2", wrap(" ".join("""
*Proof.* *The gaps.* By row c1 of [[sec:vi-c-1]], (v_C, e_C) = (1/2, 1/102400); h ≤ 10⁻⁶ by hypothesis; and
z ∈ (0, ¼) ⊂ (0, ½] by (P0) of [[def:vi-c-admissible]]. [[sec:iii-d2-1]] fixes ε_Υ below half the least distance
between distinct points of ℳ, so ε_Υ < g(z) by [[lem:ec-lb-gauge]]. (C1) holds by (P0), and ε_ind is a constant with
[[eq:iii-f1-2-2]] ([[eq:iii-i9-1-1]]); so ε_ind < 40h/13 by [[lem:ec-lb-ind]].""".split())),
  "the proof of [[thm:ec-lb-proved]], *The gaps*")
head = wrap(" ".join("""**Remark {#rem:ec-lb-conditions}** (What the bound uses.) The proof of [[thm:ec-lb-proved]] uses exactly the
following conditions, each of which, except h ≤ 10⁻⁶, holds at every point of the proved set:""".split()))
setitem("71g", CH, 1768, 1776, "**Remark {#rem:ec-lb-conditions}**", head + "\n\n" + """- (v_C, e_C) = (1/2, 1/102400) (row c1 of [[sec:vi-c-1]]), through v = 1/2 and e in P_2 and [[eq:s14-f-two]];
- h ≤ 10⁻⁶, the hypothesis of the theorem, for [[lem:ec-lb-ind]] and for 6Θ_η < 2·10⁻⁵;
- (C1), part of (P0) of [[def:vi-c-admissible]], to read ι₂(h) − 1 as an indicial root of L_b^(0);
- (C4′) of [[sec:iii-f1-1]] ((P2)), only through the existence of the constant ε_ind ([[prop:iii-f1-2-3]] (f));
- z ∈ (0, ½], which (P0) gives, for [[lem:ec-lb-gauge]];""",
  "[[rem:ec-lb-conditions]], the opening sentence and the bullets on the parameter point")
setitem("71h", CH, 1782, 1786, "It uses none of the thresholds that define the proved set", wrap(" ".join("""
It uses no other condition: of (P0) only (C1) and z ∈ (0, ½]; not (P1), (P3) or (P4); not h < h_0, h < h_tf, h ∉ 𝖹,
γ_(Υ,H) ≤ ε_0, e_Υ < ε_1, γ_Υ < ε_1 or z ∉ 𝖹_exc, by which [[prop:vi-c-adm-exist]] exhibits admissible points; not
(C2), (C3) or (C5), nor (C4) beyond (C4′); not (G) beyond ε_K < ε_Υ, nor (G⁺), (Ex1)–(Ex4) or (A_J); and not the data
classes (rows d1–d2), the parameter set ℬ_* (rows b1–b4) or the smallness of row n1. So the bound holds at every point
of the proved set with h ≤ 10⁻⁶ without any threshold being evaluated. It holds as well at every
(h, z) ∈ (0, 10⁻⁶] × (0, ½] at which the constructions of [[sec:ec-floor]] are run""".split())),
  "[[rem:ec-lb-conditions]], the paragraph after the bullets")
setitem("71i", CH, 1790, 1798, "**Remark {#rem:ec-lb-unbounded}**", wrap(" ".join("""
**Remark {#rem:ec-lb-unbounded}** (No upper bound holds on all of the proved set.) Admissible points exist with h
arbitrarily close to 0 ([[prop:vi-c-adm-exist]]), and at each of them [[thm:vi-c-2-1]] completes the choice of the
parameters; at those with h ≤ 10⁻⁶ [[thm:ec-lb-proved]] gives d_NM > 0.3168γ_C² = 0.3168h⁻². So d_NM is unbounded on
the proved set, and an explicit upper bound for it can hold at points of that set but not on all of it; in particular
d_NM exceeds 1.57157·10⁵⁰, the bound of [[thm:uc-integer]], at every point of the proved set with h ≤ 4.48·10⁻²⁶.
Likewise, at a fixed h ∈ 𝖧 the points of [[prop:vi-c-adm-exist]] have e_Υ and γ_Υ arbitrarily small, so z takes values
arbitrarily close to 0, where the first bound of [[eq:ec-lb-numbers]] grows like z⁻². If (h, γ_(Υ,H), 1/100, 1/100) is
an admissible point for some h ≤ 10⁻⁶ and some γ_(Υ,H), the theorem gives d_NM > 1.4032·10²⁰ there, as at the
computational point, and the larger bound d_NM > 0.3168γ_C² when h < 4.75·10⁻¹¹. The bound 1.2497·10²⁴ of
[[cor:uc-two-offsets]] rests on the gap""".split())),
  "[[rem:ec-lb-unbounded]]")
item("71r", CH, 4920, 4922,
     [("which lies outside the set on which", "which is not shown to lie in the set on which")],
     "the opening paragraph of the section on the explicit data regularity, its last sentence", after="71i")
item("71s", CH, 5220, 5222,
     [("on which d is not evaluated and is bounded only from below ([[thm:ec-lb-proved]]); the numbers of its part (d) are those of the computational point, outside that set ([[rem:ec-point-outside]]).",
       "on which d is not evaluated, and at whose points with h ≤ 10⁻⁶ it is bounded only from below ([[thm:ec-lb-proved]]); the numbers of its part (d) are those of the computational point, which is not shown to lie in that set ([[rem:ec-point-outside]]).")],
     "[[rem:uc-data-order-limits]]", after="71r")
# 71c: rem:ec-not-evaluated, add the qualifier to its lower bound sentence
i = s.index('("71c",'); j = s.index("it holds at every point of the proved set as an explicit function", i)
seg_end = s.index('"""', s.index('"""', i) + 3)
blk = s[s.index('"""', i) + 3:seg_end]
t = " ".join(blk.split("\n"))
t = t.replace("it holds at every point of the proved set as an explicit function", "it holds at every point of the proved set with h ≤ 10⁻⁶ as an explicit function")
s = s[:s.index('"""', i) + 3] + wrap(t) + s[seg_end:]
# chapter 63
item("63a", "63-own-data.md", 70, 71,
     [("which lies outside the set where the theorem is proved.", "which is not shown to lie in the set where the theorem is proved.")],
     "the paragraph after [[thm:own-data]]", after="70a")
# chapter 03, the K text
item("03k", "03-theorems.md", 314, 316,
     [("there it is bounded below by", "at its points with γ_C ≥ 10⁶ it is bounded below by"),
      ("which lies outside that set", "which is not shown to lie in that set")],
     "[[sec:theorems-settling]] (the paragraph after [[thm:settling]] on the order K)", after="01a")
open("texts.py", "w", encoding="utf-8").write(s)
print("items done")
