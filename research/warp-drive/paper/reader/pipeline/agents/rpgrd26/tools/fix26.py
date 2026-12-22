#!/usr/bin/env python3
"""Reader's fixes for P-GRD26 (R-P-GRD26). Usage: fix26.py PROOF OUT

Notes only: the chapter text (lines 1-301) is not touched. Each change is an exact replacement inside a paragraph or
bullet given by its line range in the original file, asserted to occur once; the paragraph or bullet is then rewrapped
greedily at 120 characters with its own indentation, and no wrapped line may start with a forbidden string. Ranges are
applied from the bottom up, so the numbers are those of the original file."""
import sys, re
src, out = sys.argv[1], sys.argv[2]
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
    assert L[b] == "" or L[b].startswith("- "), (b + 1, L[b][:20])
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

# n2: the proof-local y_+ and y_- of lem:tl5-hftheta-quasi among the near-clashes (P:425-438)
change(425, 438, [
    ("y₊ and y₋ beside w₊ and w₋, which they are up to the factors √c Ω̂ and (cκ′)^(1/2) Ω̂/√c;",
     "y₊ and y₋ beside w₊ and w₋, which they are up to the factors √c Ω̂ and (cκ′)^(1/2) Ω̂/√c, and beside the "
     "proof-local y_± of lem:tl5-hftheta-quasi (87:9700–9715), both proof-local;"),
])
# n1: 87:10632-10633 is the introduction of sec:tl5-hfpi, not rem:tl5-hfphi-what (Comparison, P:381-392)
change(381, 392, [
    ("The other sites are text about it: rem:tl5-hfphi-what (87:10632–10633),",
     "The other sites are text about it: the introduction of sec:tl5-hfpi (87:10632–10633),"),
], first="- ", cont="  ")
# n1: the same in Placement item 4 (P:341-345)
change(341, 345, [
    ("sec:tl5-hfphi (Section 57.39) is not used; its remark mentions 𝔨_dir (87:10632–10633) and needs no change "
     "(Comparison).",
     "sec:tl5-hfphi (Section 57.39) is not used and does not mention 𝔨_dir; the introduction of sec:tl5-hfpi mentions it "
     "(87:10632–10633) and needs no change (Comparison)."),
])
open(out, "w", encoding="utf-8").write("\n".join(L))
