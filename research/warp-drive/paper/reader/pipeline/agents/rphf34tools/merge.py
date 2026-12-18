"""Scratch merge of P-HF34 items 1-3 and its crosswalk rows into a copy of the reader tree.

usage: python3 merge.py ROOT PHF34 [EDITS]
ROOT is the reader directory of the scratch tree; PHF34 the proof file; EDITS optional JSON list
of [old, new] pairs applied to the chapter text of PHF34 before merging (each old must occur once).
"""
import json
import sys

root, src = sys.argv[1], sys.argv[2]
edits = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else []
lines = open(src, encoding="utf-8").read().split("\n")
i_pl = lines.index("### Placement")
chap = lines[:i_pl]
while chap and chap[-1] == "":
    chap.pop()
text = "\n".join(chap)
for old, new in edits:
    n = text.count(old)
    assert n == 1, (n, old[:80])
    text = text.replace(old, new)
chap = text.split("\n")

ch = root + "/chapters/87-ten-l5.md"
body = open(ch, encoding="utf-8").read()
anchor = ("H² of a four-dimensional manifold does not embed in L^∞; so they give no bound of |D̂²h| at a point.")
blines = body.split("\n")
idx = [k for k, l in enumerate(blines) if l == anchor]
assert len(idx) == 1, idx
# item 2: old two lines -> new four lines
i_old = lines.index("[[lem:tl5-hf-conversions]] (b). The face energies of level 3 control D̂²h only in H² of the four-dimensional faces, and")
old2 = lines[i_old:i_old + 2]
assert lines[i_old + 3] == "New:", lines[i_old + 3]
new2 = lines[i_old + 5:i_old + 9]
assert lines[i_old + 9] == "", lines[i_old + 9]
occ = [k for k in range(len(blines) - 1) if blines[k:k + 2] == old2]
assert len(occ) == 1, occ
k = occ[0]
blines[k:k + 2] = new2
end = k + len(new2)
# item 1: insert after the last line of rem:tl5-hf-level with one blank line before
rest = blines[end:]
assert all(l == "" for l in rest), rest[:3]
blines = blines[:end] + [""] + chap + [""]
open(ch, "w", encoding="utf-8").write("\n".join(blines))

# crosswalk
rows = [l[4:] for l in lines[lines.index("### Crosswalk rows"):] if l.startswith("    ") and "\t" in l]
assert len(rows) == 22, len(rows)
cw = root + "/crosswalk/87-ten-l5.tsv"
c = open(cw, encoding="utf-8").read().rstrip("\n").split("\n")
r = [k for k, l in enumerate(c) if l.startswith("rem:tl5-hf-level\t")]
assert len(r) == 1
c[r[0]] += "; points to sec:tl5-hf4, the level-4 version (P-HF34 item 2)"
c = c + rows
open(cw, "w", encoding="utf-8").write("\n".join(c) + "\n")
print("merged: chapter lines", len(blines), "crosswalk rows", len(c))
