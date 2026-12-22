#!/usr/bin/env python3
"""Reader's fixes for P-GRD25 (R-P-GRD25). Usage: fix25.py PROOF OUT

Each change is an exact replacement inside a paragraph or bullet given by its line range in the original file, asserted
to occur once; the paragraph or bullet is then rewrapped greedily at 120 characters with its own indentation, and no
wrapped line may start with a forbidden string. Ranges are applied from the bottom up, so the numbers are those of the
original file."""
import sys, re
src, out = sys.argv[1], sys.argv[2]
MD5 = sys.argv[3] if len(sys.argv) > 3 else "MD5PLACEHOLDER"
L = open(src, encoding="utf-8").read().split("\n")
W = 120
BAD = re.compile(r"^(\+ |- |\* |> |#|=|\|)")

def wrap(text, first, cont):
    words = text.split(" ")
    assert all(words), "double space"
    lines, cur = [], first
    started = False
    for w in words:
        if started and len(cur) + 1 + len(w) > W:
            lines.append(cur); cur = cont + w
        else:
            cur = cur + (" " if started else "") + w
        started = True
    lines.append(cur)
    for l in lines[1:]:
        assert not BAD.match(l[len(cont):] if cont else l), l
    return lines

def change(a, b, pairs, first="", cont=""):
    seg = L[a - 1:b]
    assert seg[0].startswith(first), (a, seg[0][:20])
    body = [seg[0][len(first):]] + [s[len(cont):] for s in seg[1:]]
    for s in seg[1:]:
        assert s.startswith(cont) and not s[len(cont):].startswith(" "), (a, s[:30])
    text = " ".join(body)
    for old, new in pairs:
        assert text.count(old) == 1, (a, old[:50], text.count(old))
        text = text.replace(old, new)
    new_lines = wrap(text, first, cont)
    L[a - 1:b] = new_lines
    print("lines %d-%d: %d -> %d" % (a, b, b - a + 1, len(new_lines)))

# ---- notes (bottom up) ----
# crosswalk row of rem:tl5-hfomega-what (one line, tabs)
i = next(k for k, l in enumerate(L) if l.startswith("    rem:tl5-hfomega-what\t"))
old = "and in its (c) s_Pi replaced as in rem:tl5-hfpi-what"
assert L[i].count(old) == 1
L[i] = L[i].replace(old, old + "; at N = 4 its (d) for a choice admissible with the constants of its (a)")
# n2: two roundings at level four (same lengths, P:642 and P:645)
for k, (old, new) in ((642, ("S_F falls 14.466 → 14.273", "S_F falls 14.466 → 14.272")),
                      (645, ("Z1 accounts for 0.064 / 0.020", "Z1 accounts for 0.065 / 0.020"))):
    assert L[k - 1].count(old) == 1, k
    L[k - 1] = L[k - 1].replace(old, new)
# n2: the entry at level six moves with C_S^h and C_S^f (P:626-638)
change(626, 638, [
    ("C₁ and the entry do not move where the optimum does not.",
     "where the optimum does not move, C₁ does not, and the entry, which carries C_S^h and C_S^f through 𝔐_p^(m), falls "
     "by 0.0013–0.0018."),
], first="   - ", cont="     ")
# n3: the SH_YCON assumption, the reason for Y' and what "admissible" means for the runs (P:616-620)
change(616, 620, [
    ("forms, which holds exactly where 𝔲 ≥ 𝔲_M there; as both evaluator forms bound the text's in the same way, the "
     "text's 𝔜′_(o,t) ≤ 𝔜′^l_(1,t) then holds,",
     "forms, which holds exactly where 𝔲 ≥ 𝔲_M there; 𝔲 ≥ 𝔲_M gives the text's 𝔜′_(o,t) ≤ 𝔜′^l_(1,t) there, as c₁ ≤ "
     "2𝔲⁻¹ ≤ 2𝔲_M⁻¹ and ∂_γ^1 ≤ |∂_γ|,"),
    ("(SCOPE-H's ZS and ZSC, the free choice of the theorem);",
     "(SCOPE-H's ZS and ZSC, the free choice of the theorem); so \"admissible\" below, for these runs, means admissible "
     "in the evaluator's forms, which certifies the text's condition on the part with ϱ and not that on 𝔜;"),
], first="   - ", cont="     ")
# the drafted remark (P:584-589)
change(584, 589, [
    ("and (c) with s_Π replaced as in rem:tl5-hfpi-what.",
     "(c) with s_Π replaced as in rem:tl5-hfpi-what; and, at level four, (d) for a choice admissible with the numbers "
     "of (a)."),
], first="   - ", cont="     ")
# n4: the sites of C_S^(f,j) and C_S^(h,j) (P:464-471)
change(464, 471, [
    ("only at the sites of def:tl5-hff-constants", "at the sites of def:tl5-hff-constants"),
    ("integrals and suprema; C_S^j at the one word",
     "integrals and suprema, and directly, with nonnegative coefficients, in 𝔨_rec^r at N = 4 and in 𝔨_rec^n(B) and "
     "𝔨_rec^r(B) at N ≥ 6 (87:8640, 8281, 8593), which replace forms of 𝔨_rec^p and which the definition reaches by "
     "\"wherever these enter\" (it names the 𝔨_rec(B)); C_S^j at the one word"),
], first="- ", cont="  ")
# Placement item 5 (P:445-447)
change(434, 447, [
    ("lem:tl5-hfxi-theta, its parts (a) and (c),", "lem:tl5-hfxi-theta, its parts (a), (c) and (d),"),
])
# n5: Placement item 4 (P:428-432): def:tl5-hfpi-constants is cited (P:277) and was not listed
change(428, 432, [
    ("lem:tl5-hfpi-words and lem:tl5-hfpi-transport by label",
     "lem:tl5-hfpi-words, lem:tl5-hfpi-transport and def:tl5-hfpi-constants by label"),
])
# Placement item 3 (P:418-426): the counts of the fixed copy
change(418, 426, [
    ("the chapter has 11,409 lines", "the chapter has 11,410 lines"),
    ("the section, 388 lines, at 87:11022–11409 (merged chapter md5 3fb6278d, the same at both heads).",
     "the section, 389 lines, at 87:11022–11410 (merged chapter md5 %s, the same at both heads; these are the counts "
     "with the fixes of R-P-GRD25)." % MD5[:8]),
    ("Checks on a tree from git archive of 71fce03d so merged:",
     "Checks on a tree from git archive of 59f4c703 (71fce03d with this file and its report) so merged:"),
])
# Placement, first paragraph (P:392-397)
change(392, 397, [
    ("and item 3's numbers and checks were taken again on a fresh tree there.",
     "and item 3's numbers and checks were taken again on a fresh tree there; for the fixed copy, on a fresh tree of "
     "59f4c703, which adds this file and its report to 71fce03d."),
])
# ---- chapter text ----
# m1: the carry-over of lem:tl5-hfxi-theta (d) at level four (P:380-388)
change(380, 388, [
    ("[[lem:tl5-hfpi-words]] does; and (c) holds with s_Π replaced as in [[rem:tl5-hfpi-what]].",
     "[[lem:tl5-hfpi-words]] does; (c) holds with s_Π replaced as in [[rem:tl5-hfpi-what]]; and at level four (d) holds "
     "for a choice of options that is admissible with 𝔜_(o,t), 𝔜′_(o,t) and those of ∘ formed as in (a), ∘ at every t "
     "among them, its comparison with index ψ passing through the constants with index Π."),
])
# n1: the inner minimum of 𝔜^Ω_(2,t) when U_Ω is empty (P:214-218)
change(214, 218, [
    ("with r = 2 and this 𝔲, and 𝔜_(∘,t)", "with r = 2 and this 𝔲, omitted when U_Ω is empty, and 𝔜_(∘,t)"),
])
open(out, "w", encoding="utf-8").write("\n".join(L))
