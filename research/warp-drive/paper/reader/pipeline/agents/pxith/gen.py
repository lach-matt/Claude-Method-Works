#!/usr/bin/env python3
"""Build the merged chapter 87 for the scratch tree and the pieces of the draft. Scratch use only."""
import json, os, re, sys

S = os.path.dirname(os.path.abspath(__file__))
SRC = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/87-ten-l5.md"
W = 120
BAD = re.compile(r"^(\+|\*|>|#|=|\||-|−)")


def wrap(text, width=W):
    words = text.split(" ")
    lines, cur = [], []
    for w in words:
        if cur and len(" ".join(cur + [w])) > width:
            nxt = [w]
            # a continuation line may not start with a Markdown marker: carry words over
            while BAD.match(nxt[0]) and len(cur) > 1:
                nxt.insert(0, cur.pop())
            lines.append(cur)
            cur = nxt
        else:
            cur.append(w)
    lines.append(cur)
    out = [" ".join(l).replace("~", " ") for l in lines if l]
    for i, l in enumerate(out):
        assert len(l) <= width, l
        assert i == 0 or not BAD.match(l), l
    return out


def paras(text):
    return [p.strip("\n") for p in text.strip("\n").split("\n\n")]


src = open(SRC, encoding="utf-8").read().split("\n")
L = lambda n: src[n - 1]  # 1-based

# anchors, checked
assert L(9894).startswith("[[sec:tl5-hfxi]] states what an evaluation"), L(9894)
assert L(9898).startswith("This section states what an evaluation"), L(9900)
assert L(9910).startswith("more ([[lem:tl5-hfxi-choices]])."), L(9910)
assert L(10275).startswith("**Remark {#rem:tl5-hfxi-what}**"), L(10275)
assert L(10283).startswith("and form every constant with that 𝔰₁^Ξ. The couplings:"), L(10283)
assert L(10274) == "" and L(10273).endswith("∎")

lemma_src = open(os.path.join(S, "lemma.txt"), encoding="utf-8").read()
lemma = []
for p in paras(lemma_src):
    if lemma:
        lemma.append("")
    lemma += wrap(p)

# the pointer line in rem:tl5-hftheta-what
ptr_old = [L(9894)]
ptr_new = ["[[sec:tl5-hfxi]] states what an evaluation of the constants of [[thm:tl5-hfpsi4]] and [[thm:tl5-hfpsi]] by bounds",
           "needs, and [[lem:tl5-hfxi-theta]] states it for [[thm:tl5-hftheta4]] and [[thm:tl5-hftheta]]."]

# the opening of sec:tl5-hfxi
op_old = [L(n) for n in range(9898, 9911)]
head = ("This section states what an evaluation of the constants of [[thm:tl5-hfpsi4]] and [[thm:tl5-hfpsi]], and of "
        "[[thm:tl5-hftheta4]] and [[thm:tl5-hftheta]], by upper bounds needs. Such an evaluation encloses functions of "
        "the point over the cells of a covering of D^κ, so it obtains upper bounds")
assert op_old[0] + " " + op_old[1] == head.replace(", and of [[thm:tl5-hftheta4]] and [[thm:tl5-hftheta]],", ""), "head"
head_lines = wrap(head, 100)
tail = ("more ([[lem:tl5-hfxi-choices]]). Of these, the first, the fifth, the sixth and part (c) of the fourth name "
        "[[thm:tl5-hfpsi4]] and [[thm:tl5-hfpsi]]; they hold for [[thm:tl5-hftheta4]] and [[thm:tl5-hftheta]] in the "
        "forms of [[lem:tl5-hfxi-theta]], where the number 𝔰₁ is free and its conditions may be verified from the same "
        "bounds, and the others concern objects common to all the theorems. No earlier statement changes. The notation "
        "is that of [[sec:tl5-hfpsi]] and, for the constants with index Θ, of [[sec:tl5-hftheta]].")
assert op_old[12].startswith("more ([[lem:tl5-hfxi-choices]]). No earlier statement changes.")
op_new = head_lines + op_old[2:12] + wrap(tail)

# rem:tl5-hfxi-what, line 10283
rm_old = [L(10283)]
sent = ("and form every constant with that 𝔰₁^Ξ. For [[thm:tl5-hftheta4]] and [[thm:tl5-hftheta]] the same holds with "
        "𝔰₁ in place of 𝔰₁^Ξ and 𝔰_*^Θ in place of 𝔰_*^ψ ([[lem:tl5-hfxi-theta]] (c)), 𝔵^(ψ,Ξ) entering X^Θ through "
        "(k + 2x)/(1 − x) and 1/(1 − x), increasing in x ∈ [0, 1); there 𝔰₁ may be any number with the conditions of "
        "[[lem:tl5-hfxi-theta]] (b), which put 𝔰_♭ in place of 𝔰_♭/2, 𝔰₁ < 8/(8 + 5k₃^Ξ) in place of 𝔰₁ ≤ 1/(4k₃^Ξ) "
        "and a cap up to 𝔰_(θ,Θ) ≥ (2√2 + 1) 𝔰_(θ,v) in place of 𝔰_(θ,v), and need not give 𝔵^(z,Ξ) ≤ 1/6.")
rm_new = wrap(sent) + ["The couplings: the words of one level enter [[lem:tl5-hfxi-couplings]] (a)"]
assert rm_old[0] == "and form every constant with that 𝔰₁^Ξ. " + rm_new[-1]

# merged chapter: apply from the bottom up
new = list(src)
new[10283 - 1:10283] = rm_new
new[10275 - 1:10275 - 1] = lemma + [""]
new[9898 - 1:9911 - 1] = op_new
new[9894 - 1:9894] = ptr_new
open(os.path.join(S, "new87.md"), "w", encoding="utf-8").write("\n".join(new))

json.dump({"lemma": lemma, "ptr_old": ptr_old, "ptr_new": ptr_new, "op_old": op_old, "op_new": op_new,
           "rm_old": rm_old, "rm_new": rm_new, "src_lines": len(src), "new_lines": len(new)},
          open(os.path.join(S, "pieces.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("lemma lines", len(lemma), "chapter", len(src), "->", len(new))
for k in ("ptr_new", "op_new", "rm_new"):
    print(k, [len(x) for x in locals()[k]])
