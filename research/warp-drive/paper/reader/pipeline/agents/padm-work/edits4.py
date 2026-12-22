# Cap removal: new blocks and items. Run once on texts.py (after rebase to 7e73223b line numbers).
import re, os, sys
P = os.path.dirname(os.path.abspath(__file__)) + "/"
sys.path.insert(0, P)
from wrap import wrap, rewrap_para
SRC = P + "../padm-src/research/warp-drive/paper/reader/chapters/"
s = open(P + "texts.py", encoding="utf-8").read()

def W(par):  # wrap one unwrapped paragraph
    return wrap(" ".join(par.split()))
def blocks(*pars):
    return "\n\n".join(W(p) for p in pars)
def setblock(name, new):
    global s
    m = re.search(r'^%s = """(.*?)"""' % name, s, re.S | re.M)
    assert m, name
    s = s[:m.start(1)] + new + s[m.end(1):]
def lines(f, a, b):
    L = open(SRC + f, encoding="utf-8").read().split("\n")
    return "\n".join(L[a-1:b])

# ---------------- definition ----------------
DEF = blocks(
"""**Definition {#def:vi-c-admissible}** (Admissible points of the damping and gauge parameters.) Let
(v_C, e_C, C_0) := (½, 1/102400, 100), let c_C be the damping 1-form of [[sec:iv4-0]], and let c_Υ = ζ(|x|)|x|⁻¹dt and
c_(Υ,H) = −½χ(|x|)d|x| be the gauge 1-forms of row u1. For 𝗉 = (h, γ_(Υ,H), e_Υ, γ_Υ) ∈ (0, ∞)⁴ put γ_C := h⁻¹,
s_C := (1 − e_C)(1 − v_C)γ_C and z_Υ := 4e_Υγ_Υ², and let □^C_b, □^Υ_b and L_b be the operators of [[eq:iii-e-1-1]],
[[sec:iii-d-1]] and [[eq:iii-f-1-1]] with the damping (c_C, e_C, γ_C) and the gauge modification
E_Υ = (c_Υ, e_Υ, γ_Υ; c_(Υ,H), γ_(Υ,H)). The point 𝗉 is *admissible* if:""",
"""(P0) s_C > 100, e_Υ < 1 and γ_Υ < ¼, and for every b in a neighbourhood of b₀ the indicial roots of □^C_b satisfy
(C1) of [[sec:iii-f1-1]];""",
"""(P1) for every b in a neighbourhood of b₀, □^C_b has the properties (1) and (2) of [[thm:iii-e-1-1]]: mode stability
for σ ≠ 0, and the invertibility of P^C_b, with (H1)–(H4) and ½ + ϑ_ℋ < −C_0;""",
"""(P2) the indicial roots of □^C_b satisfy (C4′) of [[sec:iii-f1-1]]: every non-real one with |ι − 1| ≤ 50 has
non-integer real part;""",
"""(P3) there is a neighbourhood ℬ(γ_(Υ,H)) of b₀ such that for every b ∈ ℬ(γ_(Υ,H)) and every σ with Im σ ≥ 0,
(□^Υ_b)^(σ) is invertible, as a map 𝒳_σ → 𝒴_σ when σ ≠ 0, and as a map 𝒳_0 → 𝒴_0 for every s > 3/2 and every α with
α + 2 ∈ (0, ι^Υ_(s1,2)) when σ = 0 (the spaces of [[sec:iii-d1-1]]); this is the conclusion of [[prop:iii-d1-4-1]];""",
"""(P4) Λ_tf(γ_Υ, e_Υ) < 1 ([[eq:tf-lambda]]), and for every b in a neighbourhood of b₀, (□^C_b)^(·) is tf-admissible
([[def:i-c-5-1]]) with every weight in (1, 2), as (4) of [[thm:iii-e-1-1]] asserts with every weight in [−C_0, 2).""",
"""Each condition is a property of 𝗉 alone, and [[thm:settling]] holds at every admissible point
([[thm:vi-c-adm-holds]]). By (P0), γ_C > 2s_C > 200, so γ_Cv_C > 100, which is (C5) of [[sec:iii-g2-1]]; z_Υ ∈ (0, ¼),
so the results of [[ch:s13]] and [[ch:s15]] stated for z ∈ (0, ½] apply; 2γ_Υ < ½ < s_C and γ_Υ < ⅜, so
γ_Υ < min(½s_C, ⅜) ([[lem:iii-g1-1-1]]); and δ_♯ := (1 − e_Υ)γ_Υ lies in (0, ¼). (C1) and (C4) imply (C4′). By (P0) and
(P4), L_b^(·) is tf-admissible with every weight in (0, 1] for b near b₀ ([[prop:iii-f1-3-3]]); Λ_tf(γ_Υ, e_Υ) < 1
holds whenever e_Υ ≤ ½, and at (γ_Υ, e_Υ) = (1/100, 1/100) it is below 1.0111·10⁻⁴ ([[prop:tf-gauge-explicit]]).""",
"""The proof of [[thm:vi-c-adm-holds]] uses each condition, and only where it says: s_C > 100 in its item (f), directly
and through γ_Cv_C > 100 and γ_Υ < ½s_C; (C1) in its item (b), which lists its uses, among them the hypothesis of
[[prop:iii-f1-2-3]] on which (c) and (d) rest, and in (j) as a hypothesis of [[prop:iii-f1-3-3]]; e_Υ < 1 and
γ_Υ < ¼ in (l), directly and through z_Υ ∈ (0, ¼) and γ_Υ < ⅜, and in (j); (P1) in (a); (P2) in (c); (P3) in (i);
and (P4) in (e) and (j).""",
"""s_C > 100 and (C1) hold whenever h ≤ 10⁻⁶: then s_C ≥ (1 − e_C)·10⁶/2 > 100, and (C1) holds by [[lem:iv4-1-3]] (a).
The definition does not ask h ≤ 10⁻⁶, h ∈ 𝖧 ([[eq:iv4-0-1]]), the gauge parameters below the thresholds of
[[prop:iii-d1-4-1]] or of [[lem:iii-d-7-1]] (b), or z_Υ ∉ Z_exc ([[prop:iii-f1-2-3]] (e)): the proofs use those
requirements only through (P0)–(P4), and the simplicity of indicial roots of L̂_b(0) only where (P0) gives it
([[prop:iii-f1-2-3]] (g)). [[thm:ec-lb-proved]] and the bounds that rest on it assume h ≤ 10⁻⁶ in addition.
[[rem:ec-point-outside]] records which conditions are decided at the computational point.""")

PROP = blocks(
"""**Proposition {#prop:vi-c-adm-exist}** (Admissible points exist.) Let h ∈ 𝖧 ([[eq:iv4-0-1]]) and γ_C := h⁻¹; let
γ_(Υ,H) ∈ (0, ϵ_0], with ϵ_0 of [[prop:iii-d1-4-1]] and its ϵ_1 and ℬ(γ_(Υ,H)) at this γ_(Υ,H); and let
e_Υ ∈ (0, min(ϵ_1, ½)] and γ_Υ ∈ (0, min(ϵ_1, ¼)). Then the point (h, γ_(Υ,H), e_Υ, γ_Υ) is admissible, with the
neighbourhood ℬ(γ_(Υ,H)) of [[prop:iii-d1-4-1]] in (P3). Such points exist, with h, e_Υ and γ_Υ arbitrarily small;
they include the points that satisfy in addition 4e_Υγ_Υ² ∉ Z_exc ([[prop:iii-f1-2-3]] (e)), and those with e_Υ and
γ_Υ below the threshold of [[lem:iii-d-7-1]] (b).""",
"""*Proof.* (P0): h ∈ 𝖧 gives h < 10⁻⁶, so s_C > (1 − e_C)·10⁶/2 > 100, and (C1) holds by [[lem:iv4-1-3]] (a); e_Υ ≤ ½
and γ_Υ < ¼ by the choice. (P1), (P2) and the second half of (P4): at h ∈ 𝖧, [[thm:iii-e-1-1]] holds for every b near
b₀ ([[thm:iv4-2-1]], [[thm:iv6-4-1]]); its (1) and (2) are those of (P1), its (4) contains the tf-admissibility of
(P4), and the clauses of its (3) include (C1) and (C4) of [[sec:iii-f1-1]], which give (C4′). (P3): (Dyn) holds for b
near b₀ ([[thm:vi-a-6-1]], [[thm:vi-b1-5-1]]), and γ_(Υ,H) ∈ (0, ϵ_0], e_Υ ∈ [0, ϵ_1] and 0 < γ_Υ < ϵ_1; so
[[prop:iii-d1-4-1]] gives the invertibility of (P3) for b ∈ ℬ(γ_(Υ,H)), shrunk if necessary so that (Dyn) holds on it.
The first half of (P4): e_Υ ≤ ½ and γ_Υ < ¼ give Λ_tf(γ_Υ, e_Υ) ≤ 41/64 ([[prop:tf-gauge-explicit]]). Existence:
𝖧 = (0, h_*) ∖ 𝖹 with h_* > 0 and 𝖹 countable, so 𝖧 contains points arbitrarily close to 0; and ϵ_0 and ϵ_1 are
positive, so the conditions on γ_(Υ,H), e_Υ and γ_Υ define non-empty intervals with left end point 0. The further
conditions of the last sentence are upper bounds on e_Υ and γ_Υ and, at fixed e_Υ, the exclusion from an open interval
of the countable set {γ > 0 : 4e_Υγ² ∈ Z_exc}, which leaves points. ∎""")
setblock("DEF_BLOCK", DEF + "\n\n" + PROP)

setblock("A1_ROW", W(
"""**a1.** (h, γ_(Υ,H), e_Υ, γ_Υ), with γ_C = h⁻¹: an admissible point ([[def:vi-c-admissible]]), that is (P0)
s_C > 100, 0 < e_Υ < 1, 0 < γ_Υ < ¼ and (C1) of [[sec:iii-f1-1]], with (P1)–(P4): the properties (1)–(2) of
[[thm:iii-e-1-1]], (C4′) of the same section, the conclusion of [[prop:iii-d1-4-1]], and Λ_tf(γ_Υ, e_Υ) < 1 with the
tf-admissibility of □^C_b at the weights in (1, 2) ([[sec:iii-f-1]], [[sec:iii-g2-1]], [[sec:iii-i10-1]],
[[eq:iii-c-1-1]], [[sec:iii-k-0]], [[prop:iii-f1-3-3]]). Threshold: c1, u1; every condition is a property of the point
alone."""))

# ---------------- theorem: (b), (f), (h) ----------------
m = re.search(r'^THM_BLOCK = """(.*?)"""', s, re.S | re.M); thm = m.group(1)
flat = thm
def sub1(t, a, b):
    assert t.count(a) == 1, a[:50]
    return t.replace(a, b)
paras = thm.split("\n\n")
out = []
for p in paras:
    q = " ".join(p.split("\n"))
    if q.startswith("*The damping.*"):
        q = sub1(q, "[[sec:iii-h-1]]. It follows from (P0), by [[lem:iv4-1-3]] (a). (c)",
                    "[[sec:iii-h-1]]. It is part of (P0). (c)")
        q = sub1(q, "[[sec:iii-i10-1]]. These follow from (P0). (g)",
                    "[[sec:iii-i10-1]]. These follow from (P0): s_C > 100 is part of it, and γ_Cv_C = γ_C/2 > s_C. (g)")
        q = sub1(q, "The bound h ≤ 10⁻⁶ enters through s_C > 100 and (C1).",
                    "The bound h < 10⁻⁶ that h ∈ 𝖧 contains enters these proofs only through s_C > 100 and (C1) "
                    "([[lem:iv4-1-3]] (a)), which (P0) asks directly.")
        out.append(wrap(q))
    else:
        out.append(p)
setblock("THM_BLOCK", "\n\n".join(out))

# ---------------- computational point remark ----------------
m = re.search(r'^REM_EC = """(.*?)"""', s, re.S | re.M); rem = " ".join(m.group(1).split("\n"))
rem = sub1(rem, "Completed by any γ_(Υ,H) > 0, it satisfies (P0), as h = 10⁻⁶ and e_Υ = γ_Υ = 1/100 (so s_C = 499995.1171875); in (P1),",
               "Completed by any γ_(Υ,H) > 0, it satisfies (P0): s_C = 499995.1171875 > 100, (C1) holds at h = 10⁻⁶ "
               "([[lem:iv4-1-3]] (a)), and e_Υ = γ_Υ = 1/100 < ¼; in (P1),")
rem = sub1(rem, "At every point of the proved set a lower bound for d holds",
               "At every point of the proved set with h ≤ 10⁻⁶ a lower bound for d holds")
setblock("REM_EC", wrap(rem))
open(P + "texts.py", "w", encoding="utf-8").write(s)
print("blocks done")
