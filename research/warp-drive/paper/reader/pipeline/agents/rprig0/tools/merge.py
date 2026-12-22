#!/usr/bin/env python3
"""Merge a P-RIG0 proof file into a copy of the base tree, by its Placement items 1 and 2.

usage: merge.py PROOF BASE_TREE OUT_TREE
Reads item 2's old and new text from the proof file itself; checks that the old text occurs once and ends chapter 87.
"""
import os, shutil, sys

proof, base, out = sys.argv[1:4]
P = open(proof, encoding="utf-8").read().split("\n")
iplace = P.index("### Placement")
body = P[:iplace]
while body and body[-1] == "":
    body.pop()
# item 2
i2 = next(i for i, l in enumerate(P) if l.startswith("*2. The last sentence"))
j = i2 + 1
while P[j] == "":
    j += 1
old = []
while P[j] != "":
    old.append(P[j]); j += 1
k = next(i for i in range(j, len(P)) if P[i].startswith("New ("))
k += 1
while P[k] == "":
    k += 1
new = []
while P[k] != "":
    new.append(P[k]); k += 1
assert new[:len(old)] == old, "new text does not keep the old lines"
if os.path.exists(out):
    shutil.rmtree(out)
shutil.copytree(base, out)
ch = os.path.join(out, "chapters", "87-ten-l5.md")
C = open(ch, encoding="utf-8").read().split("\n")
trail = C and C[-1] == ""
if trail:
    C = C[:-1]
occ = [i for i in range(len(C) - len(old) + 1) if C[i:i + len(old)] == old]
print("item 2 old text occurrences:", [o + 1 for o in occ], "chapter lines:", len(C))
assert len(occ) == 1 and occ[0] + len(old) == len(C), "old text not unique or not at the end"
C = C[:occ[0]] + new + [""] + body
open(ch, "w", encoding="utf-8").write("\n".join(C) + ("\n" if trail else ""))
print("pointer line(s):", [(l, len(l)) for l in new[len(old):]])
print("section at 87:%d-%d (%d lines); chapter now %d lines" % (occ[0] + len(new) + 2, len(C), len(body), len(C)))
