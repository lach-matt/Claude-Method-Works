#!/usr/bin/env python3
"""Scratch merge: HEAD (tree2 = ebc73adf = edafc288 chapters) + a P-TR file, parsing its Placement items."""
import os, shutil, sys, re
S = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(S, "tree2/research/warp-drive/paper/reader")
TRF = sys.argv[1]; OUT = os.path.join(S, sys.argv[2])
def occ(tl, old):
    n = len(old); return [k for k in range(len(tl) - n + 1) if tl[k:k + n] == old]
if os.path.exists(OUT): shutil.rmtree(OUT)
shutil.copytree(SRC, OUT)
shutil.copy(TRF, os.path.join(OUT, "proofs/P-TR.md"))
chd = os.path.join(OUT, "chapters")
files = {f: open(os.path.join(chd, f), encoding="utf-8").read().split("\n") for f in os.listdir(chd) if f.endswith(".md")}
tr = open(TRF, encoding="utf-8").read().split("\n")
pl = tr.index("### Placement")
sec = tr[:pl]
while sec[-1] == "": sec.pop()
fmap = {"2": "71-explicit-constants.md", "3": "71-explicit-constants.md", "4": "71-explicit-constants.md",
        "5": "03-theorems.md", "6": "90-scope.md", "7": "33-s14-constraint-damping.md", "8": "71-explicit-constants.md"}
def block(start):
    j = start + 1
    while tr[j] == "": j += 1
    b = []
    while tr[j] != "": b.append(tr[j]); j += 1
    return b, j
items = []
k = pl
while k < len(tr):
    m = re.match(r"^\*(\d)\. ", tr[k])
    if m and m.group(1) in fmap:
        j = k
        while not tr[j].endswith("Old:"): j += 1
        old, j = block(j)
        while not tr[j].endswith("New:"): j += 1
        new, j = block(j)
        items.append((m.group(1), fmap[m.group(1)], old, new)); k = j
    k += 1
base = {f: list(v) for f, v in files.items()}
for tag, f, o, n in items:
    kk = occ(base[f], o)
    print("item %s %s: old text occurs %d time(s) at HEAD%s" % (tag, f, len(kk), (", line %d" % (kk[0] + 1)) if kk else ""))
for tag, f, o, n in items:
    kk = occ(files[f], o); assert len(kk) == 1, tag
    files[f] = files[f][:kk[0]] + n + files[f][kk[0] + len(o):]
C71 = "71-explicit-constants.md"
tl = files[C71]
hk = [j for j, ln in enumerate(tl) if ln.endswith("{#sec:ec-linear}")]; assert len(hk) == 1
j = hk[0]; assert tl[j - 1] == ""
print("item 1: sec:ec-linear heading at HEAD line", [i + 1 for i, ln in enumerate(base[C71]) if ln.endswith("{#sec:ec-linear}")])
files[C71] = tl[:j] + sec + [""] + tl[j:]
for f, v in files.items():
    open(os.path.join(chd, f), "w", encoding="utf-8").write("\n".join(v))
