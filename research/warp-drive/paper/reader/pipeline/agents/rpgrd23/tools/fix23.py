#!/usr/bin/env python3
"""Reader's fixes for P-GRD23. Usage: fix23.py IN OUT
Each fix replaces a range of lines (1-based, inclusive) of the original by a paragraph re-wrapped to the same number of
lines (chapter text: width 120; notes: width 120 with the original indent), after an exact substitution in the joined
text.  Every substitution must occur exactly once in its range."""
import sys, re
src, out = sys.argv[1], sys.argv[2]
P = open(src, encoding="utf-8").read().split("\n")
BAD = re.compile(r"(\+ |- |\* |> |#|=|\|)")
fixes = []
def fix(a, b, subs, width=120, first_indent=None, cont_indent=None, keep_count=True):
    fixes.append((a, b, subs, width, first_indent, cont_indent, keep_count))
def wrap(words, width, ind0, ind1, nlines):
    lines, cur = [], ind0
    for w in words:
        cand = (cur + " " + w) if cur.strip() else (cur + w)
        if len(cand) <= width or not cur.strip():
            cur = cand
        else:
            if BAD.match(w):          # never start a wrapped line with a list or table marker: carry one word down
                head, _, last = cur.rpartition(" ")
                lines.append(head); cur = ind1 + last + " " + w
            else:
                lines.append(cur); cur = ind1 + w
    lines.append(cur)
    return lines
def apply():
    global P
    for a, b, subs, width, i0, i1, keep in sorted(fixes, key=lambda f: -f[0]):
        seg = P[a - 1:b]
        ind0 = i0 if i0 is not None else re.match(r"\s*", seg[0]).group(0)
        ind1 = i1 if i1 is not None else (re.match(r"\s*", seg[1]).group(0) if len(seg) > 1 else ind0)
        text = " ".join(l.strip() for l in seg)
        for old, new in subs:
            assert text.count(old) == 1, (a, old, text.count(old))
            text = text.replace(old, new)
        # keep the first word of the segment as it starts (e.g. a bullet "- ")
        words = text.split(" ")
        new = wrap(words, width, ind0, ind1, b - a + 1)
        if keep:
            assert len(new) == b - a + 1, (a, b, len(new), new)
        for k, l in enumerate(new):
            assert len(l) <= width, (a, l)
            if k > 0 and BAD.match(l.lstrip()) and not l.lstrip().startswith("- "):
                raise SystemExit("bad start %d: %s" % (a, l))
            if k > 0 and l.lstrip().startswith("- ") and not seg[0].lstrip().startswith("-"):
                raise SystemExit("bullet-like start %d: %s" % (a, l))
        P[a - 1:b] = new

# m1: lem:tl5-hftheta-small claims its bounds, not the comparisons
fix(87, 89, [("holds with 𝔰₁ in place of 𝔰₁^v.",
              "holds with 𝔰₁ in place of 𝔰₁^v, its comparisons of constants with those they replace excepted.")])
fix(105, 106, [("So the proofs hold as written", "So the bounds hold as written")])
# n12: the factor k_1^D of the nonlinear part of l_D
fix(143, 145, [("which become (43n)^(1/2) 𝔵^ψ/(1 − 𝔵^ψ),", "which become k₁^D (43n)^(1/2) 𝔵^ψ/(1 − 𝔵^ψ),")])
# n13: the equality clause names X^Theta
fix(165, 167, [("in the parts with 𝒟_g and 𝒥_g; so the hypotheses", "in X^Θ ([[eq:tl5-hftheta-rec]]); so the hypotheses")])
# n10: hypothesis (b), not part (b) of the lemma
fix(187, 190, [("(c), with (b);", "(c), with hypothesis (b);")])
fix(192, 197, [("with the rates of (b);", "with the rates of hypothesis (b);")])
# n2: 1/(1 - x)
fix(202, 202, [("and x/(1 − x) are increasing", "and 1/(1 − x) are increasing")])
# n1, m2: the recovery constants are formed with s_1
fix(242, 250, [("𝔨_♯, the factors (1 − 𝔰₁)⁻¹", "𝔨_♯, K_rec^r, the factors (1 − 𝔰₁)⁻¹"),
               ("The counts, the recovery constants, the weights, the forms and the rates are unchanged.",
                "The counts, the weights, the forms and the rates are unchanged, and the recovery constants are formed with 𝔰₁.")])

# ---- notes ----
# n4: order with P-RIG0
fix(278, 279, [("only these numbers shift.",
                "only these numbers shift. P-RIG0 (sec:tl5-hfxi, adopted, not merged) is also placed after "
                "[[rem:tl5-hfpsi-what]], and its Placement item 4 proposes this section first; the numbers above assume "
                "that order. If P-RIG0 is merged first, this section goes between [[rem:tl5-hfpsi-what]] and "
                "sec:tl5-hfxi, item 2 applies as written, P-RIG0's pointer line moves to the end of "
                "[[rem:tl5-hftheta-what]] as its item 4 states, and the numbers of sec:tl5-hfxi shift by this "
                "section's counts.")], keep_count=False)
# n2 in the containment
fix(296, 296, [("and x/(1 − x) increase", "and 1/(1 − x) increase")])
fix(299, 300, [("(the last claims of the theorems and the last paragraph of the proof of thm:tl5-hftheta4).",
                "in X^Θ (the last claim of thm:tl5-hftheta4 and the last paragraph of its proof).")])
# n4, n3: the letter note
fix(308, 321, [("χ is reserved by P-GRD21 (unmerged);", "χ is reserved by P-GRD21 (unmerged) and Ξ by P-RIG0 (adopted, unmerged);"),
               ("θ̂₁, θ̂₂ beside the coframe θ̂^A of 87:2027.",
                "θ̂₁, θ̂₂ beside the coframe θ̂^A of 87:2027; the matrix B and its norm |B| of that proof beside the words B, "
                "their lengths |B| (also in the proof of thm:tl5-hftheta4) and B_Θ.")], keep_count=False)
# n5: line citations
fix(357, 357, [("and those at 87:6468 and 87:6585–6588 are in", "and those at 87:6468 and 87:6758 are in")])
fix(376, 377, [("(87:5289, 87:7372)", "(87:5289, 87:7545)")])
# m3: P23REC is the lemma
fix(427, 428, [("is a price, not a theorem (§4):", "is lem:tl5-hftheta-rec:")])
# n7: the s_flat grid at level six
fix(429, 430, [("with 10⁻³ and 3 × 10⁻⁴ added;",
                "with 10⁻³ and 3 × 10⁻⁴ added (and, at level six, 10⁻⁸ left out, where 𝔰₁ ≤ 𝔰_♭ = 10⁻⁸ cannot be optimal);")],
    keep_count=False)
# n6: what G0w flagged
fix(433, 440, [("which it flagged as needing 𝔵 ≤ 1/4 dropped;",
                "prices there because they changed the threshold itself, at x ≤ 1/4 (0.196, 0.232; G0w flagged its figures "
                "elsewhere, where x reached 5/16, as needing 𝔵 ≤ 1/4 dropped);")], keep_count=False)
# n8: computed against deduced at level six
fix(447, 449, [("/ 0.049 over C_P⁰ in D*.",
                "/ 0.049 over C_P⁰ in D*. At seed 2 D_A and seed 2 D* these gains exceed the deduced upper figures at "
                "G0w's pair below (+0.640 and +0.583): the pair moves to (0.0056, 0.03) and (0.0013, 0.03), and 𝔰_♭ to "
                "3 × 10⁻⁴ at seed 2 D_A.")], keep_count=False)
# n9: the split at the end of its grid
fix(456, 464, [("inside each grid.", "μ inside each grid, the split 0.999 at the end of its grid as in G0w.")],
    keep_count=False)
# n8: three exceedances at level four
fix(465, 475, [("the computed +0.161 and +0.536 at seed 1 D_A and seed 2 D* exceed it",
                "the computed +0.161, +0.022 and +0.536 at seed 1 D_A, seed 2 D_A and seed 2 D* exceed it"),
               ("(log₁₀ S_F = 14.57 / 17.52 against G0w's 14.62 / 17.83)",
                "(log₁₀ S_F = 14.57 / 13.55 / 17.52 against G0w's 14.62 / 13.57 / 17.83)")], keep_count=False)
apply()
open(out, "w", encoding="utf-8").write("\n".join(P))
print("written", out, len(P) - (1 if P[-1] == "" else 0), "lines")
