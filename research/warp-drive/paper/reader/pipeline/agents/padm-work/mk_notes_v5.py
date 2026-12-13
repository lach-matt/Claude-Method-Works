import os, sys, importlib.util
SP = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SP)
from wrap import wrap
from order import n, ns
spec = importlib.util.spec_from_file_location("t", os.path.join(SP, "texts.py"))
T = importlib.util.module_from_spec(spec); spec.loader.exec_module(T)
items = {it[0]: it for it in T.ITEMS}
def P(t): return wrap(" ".join(t.split()))
def Q(t): return t.strip("\n")
def N(k): return str(n(k))

I = []
I.append(P("""*Merge order and base.* P-LB (commit a722cb42), the explicit order K of the proof file P-K (commit
7e73223b), P-T78 (commit 7854b15c) and P-T49 (commit fb87f2fc) are merged; the old texts of this file are their merged
texts, at the line numbers of fb87f2fc, and no item of this file is a combination any longer. Item """ + N("71b") + """
replaces the merged [[rem:ec-point-outside]] as a whole; its new text, Part C, keeps the sentence of P-T49 on the
countable exclusions at the point. The merged tree was checked on a scratch copy: the chapters at fb87f2fc, then every
item of this file. The check lint.py --chapters reports 0 hits, assemble.py --check reports 4652 labels and 0
problems, and no new line is longer than 121 characters, also with every new label resolved to "Proposition 49.999"."""))
I.append(P("""*The cap h ≤ 10⁻⁶ (the author's decision).* The definition no longer contains h ≤ 10⁻⁶. (P0) asks the two
consequences of the cap that the proof of [[thm:settling]] uses, s_C > 100 and (C1), and keeps e_Υ < 1 and γ_Υ < ¼,
which it uses directly; the definition says where each is used. Every place that used the cap was checked again. (C1)
is now asked by (P0), and [[prop:iii-f1-2-3]] assumes only z ∈ (0, ½] and (C1). Its new part (g) uses (b), (d),
[[lem:iii-f1-2-2]] and the bounds [[eq:iii-d-4-2]], none of which involves h. (P2), that is (C4′), follows from (C1)
and (C4) by an argument on the roots alone, and part (f) under (C4′) uses [[lem:iii-f1-2-4]] for a compact set of
parameters, with no bound on h. (P4) and [[prop:iii-f1-3-3]] as merged: its hypotheses are (C1), 0 < e_Υ < 1,
γ_Υ > 0, z ≤ ½ and Λ_tf < 1; its Step 4 uses (4) of [[thm:iii-e-1-1]] only at the weight β_C = 1 + 2β ∈ (1, 2); and
the section of P-T78 in [[ch:s13]] and [[lem:tf-lin-reduction]] contain no bound on h or γ_C. The horizon threshold of
[[lem:iii-f2-1-1]] holds for every γ_C. [[lem:iii-e-2-1]] (2) uses (3) of [[thm:iii-e-1-1]] only through (C1). A
search of chapters 34–48 for 10⁻⁶, 10⁶, h_*, [[lem:iv4-1-3]] and bounds on γ_C finds only rows c2–c4 and the two
sentences that items """ + ns("46a", "35b") + """ replace, each of which uses the cap only for s_C > 100 or (C5). At the
computational point (P0) holds: s_C = 499995.1171875 and (C1) holds by [[lem:iv4-1-3]] (a), which is stated for
h ∈ (0, 10⁻⁶], closed at 10⁻⁶. In [[prop:vi-c-adm-exist]], h ∈ 𝖧 ⊂ (0, 10⁻⁶) gives (P0) by the same lemma. So no
statement of this file needs a further hypothesis. The admissible set may now contain points with
10⁻⁶ < h < (1 − e_C)/200, where s_C > 100 still holds; no result of the paper certifies any of them, as
[[thm:iii-e-1-1]] is proved only for h ∈ 𝖧. The statements that the cap kept true are [[thm:ec-lb-proved]] and those
resting on it, whose proof uses h ≤ 10⁻⁶ in [[lem:ec-lb-ind]] and in 6Θ_η < 2·10⁻⁵. Items
""" + ns("71o", "71p", "71q", "71d", "71e", "71f", "71g", "71h", "71i", "71s", "71c", "00a", "01a", "03k", "03a", "90c") + """
add the qualifier: "h ≤ 10⁻⁶" in [[ch:explicit-constants]], where h is in use, and "γ_C ≥ 10⁶" (in the abstract, "the
damping parameter is at least 10⁶") where the text speaks of the damping parameter. Part C carries it in its last
sentence. "d is unbounded on the proved set" and "no upper bound holds on all of it" stay true without the qualifier,
since admissible points with h arbitrarily small exist. [[lem:ec-lb-ind]] already assumes 0 < h ≤ 10⁻⁶,
[[cor:ec-lb-delta]] is stated in the setting of [[thm:ec-lb-proved]], [[lem:ec-lb-gauge]] and [[lem:ec-lb-rounds]]
do not involve h, and the statements at the computational point are within the cap; none of these changes."""))
I.append(P("""*P-LB (merged).* No statement or number of P-LB changes. Its section cited rows c1–c3 and u5 and assumed
h ∈ 𝖧; items """ + ns("71d", "71e", "71f", "71g", "71h", "71i") + """ restate [[thm:ec-lb-proved]] at an admissible point with
h ≤ 10⁻⁶, cite row c1, (P0) and (P2) in place of the removed rows, and say in [[rem:ec-lb-conditions]] that h ≤ 10⁻⁶
is the one condition the proof uses that an admissible point need not satisfy. The words "outside" of its merged
texts become "not shown to lie in" (items """ + ns("71a", "71b", "71d", "71c", "70a", "00a", "01a", "03a", "90a") + """), since the
definition does not exclude the computational point."""))
I.append(P("""*The explicit order K (merged from P-K, commit 7e73223b).* The four phrase substitutions for P-K's texts and the note on its
text 8 that this file gave before P-K merged are replaced by direct items against the merged chapters.
Its sentences that put the computational point outside the proved set are items """ + ns("71r", "71s", "03k", "63a", "90a") + """
([[sec:uc-data-order]], [[rem:uc-data-order-limits]], [[sec:settling-statement]], [[ch:own-data]] and
[[sec:scope-constants]]), and its two sentences that bound d from below on the proved set get the qualifier (items
""" + ns("71s", "03k") + """). Nothing else in its section depends on the cap: the count "holds at every choice of the parameters
of [[thm:vi-c-2-1]]" and uses no bound on h, and its numbers are those of the computational point. Its texts in
[[ch:s27]] (lines 248–249 and 1604–1606), in [[ch:own-data]] (lines 295–299) and in [[ch:scope]] (lines 136–138) say
nothing about the proved set and stay."""))
I.append(P("""*P-T78 (merged, commit 7854b15c).* Its texts at rows u3 and u4, at step (2) of [[thm:vi-c-2-1]], in
[[rem:ec-point-outside]], in [[rem:ec-lb-conditions]], in [[rem:ec-not-evaluated]] and in [[sec:scope-constants]] are
the old texts of items """ + ns("46d", "46j", "71b", "71h", "71c", "90b") + """, which are no longer combinations, and the new texts
keep their content: (P4) is P-T78's criterion Λ_tf < 1; [[prop:iii-f1-3-3]] as merged applies at every admissible
point, its hypotheses being in (P0) and (P4); Part C states Λ_tf < 1.0111·10⁻⁴ at the point ([[eq:tf-lambda-point]]);
and items """ + ns("71c", "90b") + """ keep P-T78's parentheses on the explicit conditions. Its labels are cited directly. The cap
changes nothing for P-T78: none of [[lem:iii-d-7-1]] (a), [[prop:tf-gauge-explicit]], [[lem:tf-lin-reduction]] and
[[prop:iii-f1-3-3]] uses a bound on h or γ_C. Its sentence in the opening of [[ch:s16]] (line 54) gets a clause
(item """ + N("35e") + """); its text at line 561 of [[ch:s15]] is not touched. Its crosswalk notes for rows u3 and u4 and for step (2)
are replaced by this file's notes."""))
I.append(P("""*P-T49 (merged, commit fb87f2fc).* The cap changes nothing for P-T49. [[thm:t49-uniform]] is stated
for h ≤ 10⁻⁶ and the definition does not use it, since it asks none of (C2), (C3), z ∉ Z_exc and h ∉ 𝖹;
[[thm:t49-point]], at h = 10⁻⁶, is cited by Part C for the exclusions that the definition does not ask; [[cor:t49-right]]
is not used. Its merged texts in [[rem:ec-point-outside]] are part of the old text of item """ + N("71b") + """; its texts at
lines 114–117, 3539–3542 and in its new section of [[ch:s14]], at lines 490–492 of [[ch:s15]] and at lines 3125–3129,
3465 and 4076–4080 of [[ch:explicit-constants]] do not overlap this file (the last three concern the computational
point only). Two of its texts named rows that this file removes: [[rem:t49-sets]] (d) and [[rem:t49-scope]]; items
""" + ns("33a", "33b") + """ rewrite them, the second stating that the exclusions are met at the point although the definition does not
ask them, and that whether the point is admissible is decided by the conditions [[rem:ec-point-outside]] lists as open.
Its crosswalk note for rem:t49-scope ("rows c2, c3, u5") is replaced by this file's note."""))

# P-TR: combined texts
PTR2 = ("The same upper bounds hold at the gauge values 1/100 for every h ∈ 𝖧 ∩ [4.76·10⁻¹¹, 10⁻⁶) outside an explicit "
        "set of total length below 1.7·10⁻¹¹, if those gauge values are admissible at that h, and they fail near the "
        "excluded values of h ([[thm:tr-transfer]], [[prop:tr-fail]]); whether such an h exists is not decided "
        "([[rem:tr-scope]]).")
PTR3 = ("The upper bounds of [[thm:uc-integer]] hold, with the same numbers, at (h, 1/100, 1/100) for "
        "h ∈ 𝖧 ∩ [h₁, 10⁻⁶), h₁ = 4.76·10⁻¹¹, outside a set 𝖩 of total length below 1.7·10⁻¹¹, if that point is "
        "admissible for some γ_(Υ,H), which is not decided ([[thm:tr-transfer]]).")
PTR4 = ("Points of the proved set at which an upper bound holds are given, under the same condition on (γ_Υ, e_Υ), by "
        "[[thm:tr-transfer]]: there d_NM < 1.57157·10⁵⁰ for h ∈ [4.76·10⁻¹¹, 10⁻⁶) outside a set 𝖩 of total length "
        "below 1.7·10⁻¹¹, and near the points of 𝖩 the bound fails ([[prop:tr-fail]]).")
PTR5 = (", which hold at the same gauge parameters for h ∈ 𝖧 ∩ [4.76·10⁻¹¹, 10⁻⁶) outside a set of length below "
        "1.7·10⁻¹¹ if those gauge parameters are admissible there, a condition not decided ([[thm:tr-transfer]])")
PTR6 = ("The upper bounds hold with the same numbers at the points (h, 1/100, 1/100) with h ∈ 𝖧 ∩ [4.76·10⁻¹¹, 10⁻⁶) "
        "outside a set 𝖩 of total length below 1.7·10⁻¹¹, provided the gauge values 1/100 are admissible at h; this "
        "conditional statement may be empty, as h_* is not determined and the conditions that [[rem:ec-point-outside]] "
        "lists as open are not decided, and near the points of 𝖩 the bounds fail ([[thm:tr-transfer]], "
        "[[rem:tr-scope]], [[prop:tr-fail]]).")
def flat(t): return " ".join(t.split())
def ins_after(t, mark, add):
    f = flat(t); assert f.count(mark) == 1, mark
    return f.replace(mark, mark + add)
def ins_before_last_word(t, add):  # t ends with " The"
    f = flat(t); assert f.endswith(" The"), f[-10:]
    return f[:-4] + " " + add + " The"
c2_old = items["71a"][5]; c2_new = wrap(ins_before_last_word(c2_old, PTR2))
rc = T.REM_EC.split("\n"); k = max(i for i, l in enumerate(rc) if "At every point of the proved set" in l)
c3_old = "\n".join(rc[k:]); c3_new = wrap(flat(c3_old) + " " + PTR3)
SRC = os.path.join(os.path.dirname(SP), "padm-src3", "research/warp-drive/paper/reader/chapters")
L71 = open(os.path.join(SRC, "71-explicit-constants.md"), encoding="utf-8").read().split("\n")
a = items["71i"][3]
c4_old = "\n".join(L71[a:a + 2]); assert c4_old.startswith("condition (G) for the index sets"), c4_old[:40]
c4_new = wrap(flat(c4_old) + " " + PTR4)
c5_old = items["03a"][5]; c5_new = wrap(ins_after(c5_old, "products ([[thm:uc-integer]])", PTR5), first="  ", cont="  ")
c6_old = items["90a"][5]; c6_new = wrap(ins_after(c6_old, "([[rem:ec-point-outside]]).", " " + PTR6))
I.append(P("""*P-TR (not merged).* Nothing in P-TR's mathematics changes. [[thm:tr-transfer]] is stated at
h ∈ 𝖧 ∩ [h₁, 10⁻⁶), within the cap, and uses [[thm:ec-lb-proved]] and [[lem:ec-lb-ind]] only there. After this file its
hypothesis "the gauge parameters e_Υ = γ_Υ = 1/100 meet the conditions that [[thm:vi-c-2-1]] places on them, for some
γ_(Υ,H)" means that (h, γ_(Υ,H), 1/100, 1/100) is admissible for some γ_(Υ,H), and should say so; in [[rem:tr-scope]],
"that (1/100, 1/100) lie below the gauge thresholds of [[thm:vi-c-2-1]] at that h" should read "that
(h, γ_(Υ,H), 1/100, 1/100) be admissible for some γ_(Υ,H), whose open conditions are (P1), (P3) and the
tf-admissibility of □^C_b in (P4) ([[rem:ec-point-outside]])". P-TR may keep h ∈ 𝖧 in its hypotheses; whether its
proof needs more of 𝖧 than h < 10⁻⁶ is for P-TR to say. Its texts 2–6 change the places of items
""" + ns("71a", "71b", "71i", "03a", "90a") + """ of this file. If P-TR merges after this file, its texts 2–6 read as follows, against
this file's new texts; each new text is P-TR's with its added sentence, and in texts 3 and 6 the words about the gauge
thresholds follow the definition. P-TR text 2, old (item """ + N("71a") + """, new):"""))
for lab, old, new in [("P-TR text 2", c2_old, c2_new), ("P-TR text 3", c3_old, c3_new), ("P-TR text 4", c4_old, c4_new),
                      ("P-TR text 5", c5_old, c5_new), ("P-TR text 6", c6_old, c6_new)]:
    if lab != "P-TR text 2":
        where = {"P-TR text 3": "the last lines of Part C", "P-TR text 4": "the two lines that follow item " + N("71i"),
                 "P-TR text 5": "item " + N("03a") + ", new", "P-TR text 6": "item " + N("90a") + ", new"}[lab]
        I.append(P(lab + ", old (" + where + "):"))
    I.append(Q(old)); I.append(P(lab + ", new:")); I.append(Q(new))
I.append(P("""Its text 7 ([[rem:s14-eps-ind-scope]] in [[ch:s14]]) does not overlap this file."""))
I.append(P("""*Other proof files.* P-F123's item 15 changes lines 37–38 of the front matter; item """ + N("00a") + """ of this file ends at
line 36 and leaves those lines as they stand, so the two do not overlap. Its item 13 ([[ch:introduction]], lines
157–159) follows the lines of item """ + N("01a") + """ (152–156) without overlap, and its items 12 and 14 are elsewhere. P-CIVP and
P-CIVP2 edit [[ch:introduction]] near its lines 189–193, [[ch:theorems]] near its lines 367–374 and [[ch:scope]] near
its lines 195–204, away from items """ + ns("01a", "03k", "03a", "90c", "90a", "90b") + """. P-G24b edits only [[ch:s14]]. The remaining proof files
(the B, D, E and H series, P-F-edge, P-G1 and the T-files) change no place that this file changes."""))
I.append(P("""*[[ch:s14]].* With P-T49 merged, the three sentences there that described the parameter set of the
paper's theorems as h ∈ 𝖧, which earlier revisions of this file gave as suggestions, are now items
""" + ns("33c", "33d", "33e") + """. P-TR's text 7 changes the later lines of [[rem:s14-eps-ind-scope]] (from "What changes for h ∈ 𝖧"),
after the sentence of item """ + N("33e") + """, and P-G24b does not touch these sentences."""))
open(os.path.join(SP, "interactions.txt"), "w", encoding="utf-8").write("\n\n".join(x for x in I if x != "") + "\n")

S = []
S.append(P("""*1. "s_C large" credited to (C1) (41:123–124, 42:559).* True. [[sec:iii-i10-1]] says "The condition
ℓ_I < 3/2 + s_C of [[thm:iii-g2-4-2]] is no restriction, s_C being large by (C1) of [[ch:s15]]", and the setting of
[[ch:s23]] says "[[eq:iii-g3-1-2]] holds, s_C being large by (C1)". (C1) is a statement about the indicial roots of
□^C_b, and no proof in the chapters derives s_C > 100 from it; by [[lem:iii-f1-2-2]] it gives at vector type 1 only
−1 − 2γ_Cv_C < −C_0, that is γ_Cv_C > 49.5, so s_C = (1 − e_C)γ_Cv_C > 49.49 at v_C = ½. The inequality s_C > 100
is the explicit condition of [[sec:iii-f-1]] (row c4, now part of (P0)); this is also why (P0) asks s_C > 100 and (C1)
separately. Items """ + ns("41a", "42a") + """ cite it."""))
S.append(P("""*2. 𝖹₂ and 𝖹₃ in row c2.* True. Row c2 removes from 𝖧 the sets 𝖹₂ and 𝖹₃ of [[prop:np-10-52]] (ii)–(iii),
and [[sec:s14-simple]] defines them at z := 4e_Υγ_Υ² = 4·10⁻⁶, "(e_Υ, γ_Υ) = (1/100, 1/100) ... the constants of the
gauge modification"; but step (1) of [[thm:vi-c-2-1]] chose h ∈ 𝖧 before the gauge of step (2), which was any gauge
below the thresholds. For a gauge with z ≠ 4·10⁻⁶ the two sets were a countable excision that gave nothing: the
simplicity and the constant ε_ind at the chosen gauge came from [[prop:iii-f1-2-3]] (e) and (f). Under the definition
𝖧 enters only through [[prop:vi-c-adm-exist]], as one way to produce admissible points; and P-T49
(thm:t49-uniform) shows 𝖹₂ = ∅."""))
S.append(P("""*3. [[sec:iii-k-0]] (46:92) names [[prop:iii-d1-4-1]] and [[prop:iii-f1-3-3]] but not [[lem:iii-d-7-1]].* True,
and consistent with the audit: [[lem:iii-d-7-1]] (now its part (b)) enters only the proof of [[prop:iii-d1-4-1]].
Item """ + N("46a") + """ rewrites that paragraph."""))
S.append(P("""*4. A further point found while tracing the roots (not repaired; outside the lead).* [[lem:iii-i11-2-1]]
(41:575–590) builds E′ from "the indicial roots of L̂_b(0) ([[prop:iii-f1-2-3]]) with real part in (q − 2, q′ − 2)"
and says "Below the real part 3 the only such root is 2 (of type s0: the mass)", listing in its proof the roots 2, 3,
1 + λ^Υ, 4, 5 and l + 2. The list omits the roots ι^C_(·,+) − 1 that come from □^C, which have real part > 1 and
can lie below 3: [[lem:ec-lb-ind]] gives, for every h ≤ 10⁻⁶, the root ι₂(h) − 1 ∈ (1, 1 + 40h/13) of L̂_b(0) at
scalar type 2, and at h = 10⁻⁶ [[lem:s14-scalar-zero]] and [[prop:s14-damping-distance]] put further roots of C and
of P_l in (2, 3), that is entries ι − 1 in (1, 2). Unless their coefficients are shown to vanish, E′ contains them,
and the lemma's last sentence ("in u-exponents at level j these are Λ-valued") and its uses in [[ch:s22]] need to
account for them. This does not involve simplicity and is reported for the coordinator."""))
S.append(P("""*5. A small point in the setting of [[sec:iii-d2-1]].* "Fix γ_(Υ,H) ∈ (0, ϵ_0] and then ... e_Υ ∈ (0, ϵ_1] and
0 < |γ_Υ| < ϵ_1 as in [[prop:iii-d1-4-1]], so that z ∈ (0, ½]" needs 4ϵ_1³ ≤ ½, which [[prop:iii-d1-4-1]] does not
state. At an admissible point (P0) gives z ∈ (0, ¼), so nothing depends on it."""))
open(os.path.join(SP, "side.txt"), "w", encoding="utf-8").write("\n\n".join(S) + "\n")
print("ok")
