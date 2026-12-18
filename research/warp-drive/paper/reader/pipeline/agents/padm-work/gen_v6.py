import importlib.util, json, os, re
SP = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("t", os.path.join(SP, "texts.py"))
T = importlib.util.module_from_spec(spec); spec.loader.exec_module(T)
exec(open(os.path.join(SP, "wrap.py"), encoding="utf-8").read())
olds = json.load(open(os.path.join(SP, "olds.json"), encoding="utf-8"))
items = {it[0]: it for it in T.ITEMS}

def P(text):
    """Wrap a prose paragraph written on one or more lines."""
    return wrap(" ".join(text.split()))

out = []
def emit(*parts):
    for x in parts:
        out.append(x)

NUM = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine",
       10: "ten", 11: "eleven", 12: "twelve", 13: "thirteen", 14: "fourteen", 15: "fifteen", 16: "sixteen",
       17: "seventeen", 18: "eighteen", 19: "nineteen", 20: "twenty", 21: "twenty-one", 22: "twenty-two",
       23: "twenty-three", 24: "twenty-four", 25: "twenty-five", 26: "twenty-six", 27: "twenty-seven",
       28: "twenty-eight", 29: "twenty-nine", 30: "thirty"}
def nl(t):
    n = t.count("\n") + 1
    return "the line" if n == 1 else "the %s lines" % NUM.get(n, str(n))

import sys; sys.path.insert(0, SP)
from order import order, n, ns
emit("### Admissible points of the damping and gauge parameters (proof file P-ADM)", "")
emit(P("""This file replaces the existential choice of the damping and gauge parameters in rows c2–c4 and u2–u5 of
[[sec:vi-c-1]] and in steps (1)–(2) of [[thm:vi-c-2-1]] by a definition of admissible points whose conditions are
explicit inequalities or conclusions of named results at the point. Parts A to C are chapter text. The sections after
them (the lead, the placement, the crosswalk rows, the interactions and the side findings) are notes for merging and
are not chapter text. This revision follows the author's decision to drop the cap h ≤ 10⁻⁶ from the definition: its
condition (AP0) now asks only what the proof of [[thm:settling]] uses, s_C > 100 and (C1), with e_Υ < 1 and γ_Υ < ¼, and
every merged statement that the cap kept true carries "h ≤ 10⁻⁶" (or "γ_C ≥ 10⁶") explicitly. The texts of Parts A to C
cite only labels that the chapters or Parts A to C define. The clauses of the definition are named (AP0)–(AP4), since
the chapters cite the properties (P1)–(P5) of [[lem:iii-i15-1-1]] by their bare names."""), "")

emit("#### Part A. Chapter 46: the definition, the existence of admissible points, and the theorem", "")
emit(P("""Block A1 goes into [[sec:vi-c-1]] before row c1; block A2 is the new row a1; block A3 is the new text of
steps (1)–(2) of [[thm:vi-c-2-1]]; block A4 goes into [[sec:vi-c-2]] after the paragraph that follows the proof of
[[thm:vi-c-2-1]]."""), "")
emit("*Block A1.*", "", T.DEF_BLOCK, "", "*Block A2.*", "", T.A1_ROW, "", "*Block A3.*", "", T.STEPS, "",
     "*Block A4.*", "", T.THM_BLOCK, "")

emit("#### Part B. Chapter 34: the clause (C4′) and the part (g) of the indicial roots", "")
emit(P("""Block B1 replaces the clause (C4) of [[sec:iii-f1-1]] by (C4) followed by (C4′); block B2 is the new
part (g) of the statement of [[prop:iii-f1-2-3]]; block B3 is the new end of its proof, (f) under (C4′) and the proof
of (g). The hypothesis of (f) becomes (C4′) (Placement, item 3)."""), "")
emit("*Block B1.*", "", T.C4P, "", "*Block B2.*", "", items["34d"][5], "", "*Block B3.*", "", T.G_PROOF, "")

emit("#### Part C. Chapter 71: the computational point", "")
emit(P("""The new [[rem:ec-point-outside]], which combines this file's statement of what is decided at the
computational point with the merged texts of P-LB, P-T78 and P-T49."""), "")
emit(T.REM_EC, "")

# ---------------------------------------------------------------- the lead
emit("### The lead: every use of the simplicity of indicial roots", "")
emit(P("""This section closes the lead of the audit. It lists every use, in the chapters, of the simplicity of an
indicial root of L̂_b(0), of the condition z_Υ ∉ Z_exc, of (C2), of (C3) and of row u5, directly or through a cited
result, and says which roots each concerns. The search was made over chapters 20–48 and 60–71 for "simple",
"simplicity", "multiplicity", "logarithm", "one-dimensional", "adj", "simple pole", Z_exc, (C2), (C3), u5,
[[prop:iii-f1-2-3]] (every citation, by part), [[lem:iii-g4-1-1]], [[lem:iii-g2-1-2]], [[thm:iii-g2-3-1]] and
[[sec:iii-g2-1]]; each hit was read in context. Uses of the simplicity of the roots of the gauge potential operator
(automatic for z > 0, [[lem:iii-d-4-1]]), of matrices (S̄ in [[lem:iii-g1-1-1]]) and of poles at ι⁺ are not uses of
the property in question and are omitted."""), "")
uses = [
 "(U1) [[prop:iii-f1-2-3]] (c), the root 0 at s0 and s2: used in [[lem:iii-f1-2-5]] (34:532) and [[lem:iii-g1-1-3]] (b) "
 "(35:1103). Real part 0. Part (c) is proved from the list and the bounds alone, with no use of (C2), (C3) or Z_exc.",
 "(U2) The root −2 at the types s2, v2 and t2 (34:1857, [[sec:iii-f4-5]]), cited to [[prop:iii-f1-2-3]] (the list). "
 "Real part −2.",
 "(U3) The standing hypothesis of [[sec:iii-g2-1]] (35:1422–1426), \"(C2)–(C3) ... with z_Υ outside Z_exc ..., so that "
 "every indicial root of L̂_b(0) is simple\", used in [[lem:iii-g2-1-2]] (35:1493, \"the hypothesis on z_Υ\"), for "
 "μ ∈ 𝒲(ℓ_K), ℓ_K < ℓ_K^max ≤ 3, that is −3 < μ ≤ 0; and in [[thm:iii-g2-3-1]] (35:1636, \"As μ is a simple root\"), "
 "for a root μ = −z with α < Re z = z_0 < ℓ_K, α ∈ (−1, 0), so −3 < Re μ < 1 and, by (a), −3 < Re μ ≤ 0.",
 "(U4) The standing hypothesis of [[sec:iii-g4-1]] (36:1138, \"z_Υ ∉ Z_exc, so that every indicial root of L̂_b(0) is "
 "simple\"), used in [[lem:iii-g4-1-1]] (2) (36:1153–1166), whose statement is made at every root; the lemma is used "
 "in [[lem:iii-g4-3-4]] (36:1360 and 36:1375), at the roots −μ in a strip {b < Re λ < b̃} with −1 < b < b̃ ≤ w₀ < ℓ_K^max ≤ 3, "
 "so −3 < Re μ ≤ 0; through it in [[thm:iii-g4-3-1]] (36:1423, \"the multiplicities are one per type, as each root "
 "is simple\", over 𝒲(w₀)); and in Step 2 of the proof of [[prop:iii-g4-5-1]] (36:1698, the residues Π_μ for "
 "μ ∈ 𝒲(w), w < 3). Its other citations (37:546, 38a:56, 39:85, 36:1226, 36:1552, 36:1706) use its parts (1) and "
 "(3) only.",
 "(U5) [[lem:iii-i12-2-3]] (41:1203–1205): \"the roots being simple\" for the roots of real part in (a, 1), a > −3, "
 "so −3 < Re μ ≤ 0, and \"As every indicial root is simple ([[sec:iii-g2-1]])\" at the least exponent μ_0 ∈ (−3, 0].",
 "(U6) Row u5 and step (2) of [[thm:vi-c-2-1]] (46:1740–1741, 46:1796–1797): they impose z_Υ ∉ Z_exc for (U3)–(U4) only.",
 "(U7) (C2) and (C3) themselves (34:290–294): used only in the proof of [[prop:iii-f1-2-3]] (e) (34:479–483) and in "
 "the hypothesis of (U3). (C2) is also a clause of [[thm:iii-e-1-1]] (3); no proof cites that clause otherwise.",
]
for u in uses:
    emit(P(u), "")
emit(P("""Places that meet roots outside the window allow multiplicity and use no simplicity: the index set ℰ_K
([[lem:iii-g1-1-3]], 35:1094: "(−μ, k) with k below the order of the root"), the count l_* of [[def:iii-i10-1-1]]
(41:154–156, which bounds "the multiplicities of the indicial roots of L̂_b(0)" at real part at most 5), the expansions
by [[lem:iii-a-1-4]] in [[prop:iii-f4-5-1]] Step 3 and [[lem:iii-i11-2-1]], and the finiteness
statements cited to (f) (36:1166, 43:68, 43:553). [[prop:is-mult]] (71) proves simplicity on [−101, 5] at the
computational point and is used by no theorem outside its chapter. [[cor:iii-g2-3-2]] uses simplicity through
[[thm:iii-g2-3-1]], for μ ∈ 𝒲(ℓ_K) ⊂ (−3, 0], which (g) covers."""), "")
emit(P("""Conclusion: every use concerns roots with real part in (−3, 0]. On [−101, 0] simplicity holds for every
z ∈ (0, ½] under (C1) alone: this is the new part (g) of [[prop:iii-f1-2-3]], proved in full in block B3 from the list
of that proposition, (d) (which uses (C1)), [[lem:iii-f1-2-2]] and the interval bounds [[eq:iii-d-4-2]]: at s0,
2 − ι^Υ_(s0,2) ∈ [−z/3, 0); at s1, −5/4 < 2 − ι^Υ_(s1,3) < −1 < −¼ < 2 − ι^Υ_(s1,2) < 0; at sl, l ≥ 2,
−l − ¼ < 2 − ι^Υ_(sl,l+2) < −l < 1 − l − ¼ < 2 − ι^Υ_(sl,l+1) < 1 − l < 2 − l; at vl, −l < 1 − l; and the root
−2 − 2γ_Cv_C at v1 is ι^C_(v1,≪) − 1 < −101 by (C1). So the lead is confirmed: u5, (C2), (C3) and the global
simplicity are not needed, and the sites (U3)–(U6) are rewritten to cite (g) or removed (Placement, items """ + ns("35a","35c","35d","36a","36b","36c","36d","36e","41b","46d","46j") + """). (e) itself stays, true and unused."""), "")

# ---------------------------------------------------------------- placement
emit("### Placement", "")
emit(P("""Each item names the place, the old text and the new text, given as lines of the chapter, with the
line breaks shown. Line numbers are those of the chapters at commit fb87f2fc (P-LB, the explicit order K, P-T78 and
P-T49 merged) and serve only to find the place; every old text occurs exactly once in its chapter, and no two items
overlap. Items 1–53 keep the numbers of the previous revision of this file, and the items in [[ch:s14]] follow them
(items """ + ns("33c","33d","33e","33a","33b") + """). Items """ + ns("71o","71p","71q","71d","71e","71f","71g","71h","71i","71s","71c","00a","01a","03k","03a","90c")
 + """ add "h ≤ 10⁻⁶" or "γ_C ≥ 10⁶" to the merged statements that the cap kept true."""), "")
refs = {
 "34b": "Block B1 of Part B.",
 "34d": "Block B2 of Part B.",
 "34e": "Block B3 of Part B.",
 "46c": "Block A1 of Part A, then a blank line, then the two lines of row c1 as they stand:\n\n" + T.C1_ROW,
 "46d": "Block A2 of Part A.",
 "46j": "Block A3 of Part A.",
 "46l": "the line as it stands, then a blank line, then Block A4 of Part A:\n\n" + olds["46l"],
 "71b": "Part C.",
}
CH = {"34": "[[ch:s15]]", "35": "[[ch:s16]]", "36": "[[ch:s17]]", "41": "[[ch:s22]]", "42": "[[ch:s23]]",
      "46": "[[ch:s27]]", "71": "[[ch:explicit-constants]]", "70": "[[ch:resolvent-bounds]]", "00": "The front matter",
      "01": "[[ch:introduction]]", "03": "[[ch:theorems]]", "90": "[[ch:scope]]", "63": "[[ch:own-data]]", "33": "[[ch:s14]]"}
assert set(order) == set(items), set(items) ^ set(order)
for k, key in enumerate(order, 1):
    key_, f, a, b, pre, new, title = items[key]
    old = olds[key]
    lines = "line %d" % a if a == b else "lines %d–%d" % (a, b)
    chap = CH[key[:2]]
    head = "*%d. %s, %s (%s).*" % (k, chap, title, lines)
    emit(wrap(head + " Old, %s:" % nl(old)), "", old, "")
    if key in refs:
        emit("New: " + refs[key], "")
    else:
        emit("New, %s:" % nl(new), "", new, "")
emit(P("""*""" + str(len(order) + 1) + """. Unchanged.* Every other statement of [[ch:s13]], [[ch:s15]]–[[ch:s29]] and [[ch:settling-proof]] keeps
its text: the standing phrases "small", "as [[prop:iii-d1-4-1]] allows" and "the parameters of [[prop:iii-f1-3-3]]" in
[[sec:iii-f1-1]], [[sec:iii-d2-1]], [[lem:iii-d1-5-1]], [[prop:iii-f2-3-1]], [[sec:iii-f3-1]],
[[thm:iii-g-5-1]], [[sec:iii-g2-1]] and [[sec:iii-h-1]] describe the setting in which the existence
results are proved, and [[thm:vi-c-adm-holds]] (1) extends every result to admissible points; the sentence added to
[[sec:iii-f-1]] (item 1) and the clause added to the opening of [[ch:s16]] (item """ + str(n("35e")) + """) say so
where the chapters read the parameters. [[thm:settling]] and
[[thm:settling-precise]] keep their texts: they refer to steps (3)–(6) of [[thm:vi-c-2-1]], whose numbering is kept,
and to δ_♯, ε_ind, (G⁺) and (G), which step (2) still fixes. Row c1, row u1 and rows b1, b4, w2 and n1 keep their
texts. [[prop:iii-f1-2-3]] (e) and the clauses (C2)–(C3) stay, unused by the proof of [[thm:settling]].
[[lem:ec-lb-ind]] keeps its text, as it assumes 0 < h ≤ 10⁻⁶ already, and [[cor:ec-lb-delta]] keeps its text, as it
is stated in the setting of [[thm:ec-lb-proved]]; every statement at the computational point keeps its text, h = 10⁻⁶
being within the cap. [[ch:s14]] is edited only by items """ + ns("33c","33d","33e","33a","33b") + """."""), "")

# ---------------------------------------------------------------- crosswalk
emit("### Crosswalk rows", "")
emit(P("""New rows for the crosswalk of [[ch:s27]], in its four columns separated by tabs, in chapter order: the first
two directly after the row of sec:vi-c-1, the third directly after the row of thm:vi-c-2-1. The line numbers are those
of this file, at the line that carries the label."""), "")
CW_MARK = len(out)
emit("CROSSWALK-PLACEHOLDER", "")
emit(P("""Notes to add to existing rows. [[ch:s27]]: sec:iii-k-0, "parameters: an admissible point (P-ADM item """ + str(n("46a")) + """)";
sec:vi-c-1, "rows c2–c4 and u2–u5 replaced by def:vi-c-admissible, prop:vi-c-adm-exist and row a1; thresholds of b2,
b3, w1, d1, d2 re-keyed (P-ADM items """ + ns("46b","46c","46d","46e","46f","46g","46h","46i") + """)"; thm:vi-c-2-1, "steps (1)–(2): an admissible point and the numbers it
fixes; proof sentence on steps (1)–(2); thm:vi-c-adm-holds after it (P-ADM items """ + ns("46j","46k","46l") + """)". [[ch:s15]]: sec:iii-f-1, "results hold at admissible
points (P-ADM item 1)"; sec:iii-f1-1, "(C4′) added (P-ADM item 2)"; prop:iii-f1-2-3, "(f) under (C4′); (g) simplicity
on [−101, 0] for every z ∈ (0, ½] (P-ADM items 3–5)". [[ch:s16]]: ch:s16, "(C1) at admissible points from (AP0) (P-ADM item """ + str(n("35e")) + """)"; sec:iii-g2-1, "simplicity from prop:iii-f1-2-3 (g);
(C5) at admissible points (P-ADM items """ + ns("35a", "35b") + """)"; lem:iii-g2-1-2 and thm:iii-g2-3-1, "simplicity from (g) (P-ADM
items """ + ns("35c", "35d") + """)". [[ch:s17]]: sec:iii-g4-1, lem:iii-g4-1-1, lem:iii-g4-3-4 and thm:iii-g4-3-1, "simplicity only on [−101, 0],
from (g) (P-ADM items """ + ns("36a","36b","36c","36d","36e") + """)". [[ch:s22]]: sec:iii-i10-1, "s_C > 100 cited to sec:iii-f-1, not to (C1) (P-ADM item
""" + str(n("41a")) + """)"; lem:iii-i12-2-3, "simplicity from (g) (P-ADM item """ + str(n("41b")) + """)". [[ch:s23]]: the row of the section that opens with the
setting (P-ADM item """ + str(n("42a")) + """), "s_C > 100 cited to sec:iii-f-1". [[ch:explicit-constants]]: ch:explicit-constants,
rem:ec-point-outside, thm:loss-d, prop:ec-delta-cap, sec:ec-lb-proved, thm:ec-lb-proved, rem:ec-lb-conditions,
rem:ec-lb-unbounded, sec:uc-data-order, rem:uc-data-order-limits and rem:ec-not-evaluated, "admissible points; the
lower bound on the proved set at h ≤ 10⁻⁶; the computational point not shown to lie in the proved set (P-ADM items
""" + ns("71o","71a","71b","71p","71q","71d","71e","71f","71g","71h","71i","71r","71s","71c") + """)". [[ch:resolvent-bounds]]: sec:rb-scalar-blocks, "point not shown to lie in the proved set (P-ADM item """ + str(n("70a")) + """)".
[[ch:own-data]]: thm:own-data, "point not shown to lie in the proved set (P-ADM item """ + str(n("63a")) + """)". [[ch:introduction]]:
sec:introduction-scope (item """ + str(n("01a")) + """). [[ch:theorems]]: sec:settling-statement and sec:further-results (items """ + ns("03k","03a") + """).
[[ch:scope]]: sec:scope-constants (items """ + ns("90c","90a","90b") + """). The front matter: the abstract (item """ + str(n("00a")) + """). [[ch:s14]]: sec:iv4-0, sec:s14-pa and rem:s14-eps-ind-scope,
"the theorems at admissible points; 𝖧 is where thm:iii-e-1-1 is stated (P-ADM items """ + ns("33c","33d","33e") + """)"; rem:t49-sets
and rem:t49-scope, "no rows named; the exclusions met at the point although not asked (P-ADM items """ + ns("33a","33b") + """)", the
latter in place of the note "rows c2, c3, u5"."""), "")

# ---------------------------------------------------------------- interactions
emit("### Interactions with other proof files", "")
INTER = open(os.path.join(SP, "interactions.txt"), encoding="utf-8").read().rstrip("\n")
emit(INTER, "")

# ---------------------------------------------------------------- side findings
emit("### Side findings of the audit, verified", "")
SIDE = open(os.path.join(SP, "side.txt"), encoding="utf-8").read().rstrip("\n")
emit(SIDE)

text = "\n".join(out)
lines = text.split("\n")
def find(label):
    for i, l in enumerate(lines, 1):
        if "{#" + label + "}" in l:
            return i
rows = [
 ("def:vi-c-admissible", "P-ADM, Definition (admissible points)", "new: (AP0)–(AP4)"),
 ("prop:vi-c-adm-exist", "P-ADM, Proposition (existence)", "new: replaces rows c2–u5"),
 ("thm:vi-c-adm-holds", "P-ADM, Theorem (admissible points)", "new: settling at 𝗉"),
]
cw = []
for lab, name, note in rows:
    cw.append("    %s\tpaper/reader/proofs/P-ADM.md@PENDING:%d\t%s\t%s" % (lab, find(lab), name, note))
ph = [i for i, l in enumerate(lines) if l == "CROSSWALK-PLACEHOLDER"]
assert len(ph) == 1
lines[ph[0]] = "\n".join(cw)
text = "\n".join(lines)
open(os.path.join(SP, "P-ADM.md"), "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
# re-check the crosswalk line numbers after the substitution (the substitution adds lines after the labels)
L2 = text.split("\n")
for lab, _, _ in rows:
    ln = [i for i, l in enumerate(L2, 1) if "{#" + lab + "}" in l][0]
    print(lab, ln)
print("lines", len(L2), "max", max(len(l) for l in L2))
