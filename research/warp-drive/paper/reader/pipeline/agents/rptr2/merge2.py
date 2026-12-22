#!/usr/bin/env python3
"""Scratch merge: HEAD ebc73adf + P-TR (reviewer's own script, R2-P-TR)."""
import os, shutil, sys
S = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(S, "tree2/research/warp-drive/paper/reader")
OUT = os.path.join(S, "merged2")
TRF = os.path.join(SRC, "proofs/P-TR.md")
def occ(tl, old):
    n = len(old); return [k for k in range(len(tl) - n + 1) if tl[k:k + n] == old]
if os.path.exists(OUT): shutil.rmtree(OUT)
shutil.copytree(SRC, OUT)
chd = os.path.join(OUT, "chapters")
files = {f: open(os.path.join(chd, f), encoding="utf-8").read().split("\n") for f in os.listdir(chd) if f.endswith(".md")}
tr = open(TRF, encoding="utf-8").read().split("\n")
L = lambda a, b: tr[a - 1:b]
C71, C3, C90, C33 = "71-explicit-constants.md", "03-theorems.md", "90-scope.md", "33-s14-constraint-damping.md"
items = [("TR-2", C71, L(725, 725), L(729, 734)), ("TR-3", C71, L(739, 740), L(744, 750)),
         ("TR-4", C71, L(755, 756), L(760, 763)), ("TR-5", C3, L(767, 767), L(771, 774)),
         ("TR-6", C90, L(779, 779), L(783, 788)), ("TR-7", C33, L(793, 795), L(799, 805)),
         ("TR-8", C71, L(810, 810), L(814, 815))]
if len(sys.argv) > 1:   # optional replacement items file: python merge2.py repl.py
    exec(open(sys.argv[1]).read())
base = {f: list(v) for f, v in files.items()}
for tag, f, o, n in items:
    k = occ(base[f], o)
    print("%s %s: old occurs %d time(s) in the base%s" % (tag, f, len(k), (" at line %d" % (k[0] + 1)) if k else ""))
for tag, f, o, n in items:
    k = occ(files[f], o); assert len(k) == 1, tag
    files[f] = files[f][:k[0]] + n + files[f][k[0] + len(o):]
sec = SECTION if 'SECTION' in dir() else L(1, 696)
tl = files[C71]
hk = [k for k, ln in enumerate(tl) if ln.endswith("{#sec:ec-linear}")]; assert len(hk) == 1
k = hk[0]; assert tl[k - 1] == ""
print("TR-1: sec:ec-linear heading at base line", [j + 1 for j, ln in enumerate(base[C71]) if ln.endswith("{#sec:ec-linear}")],
      "preceded by", repr(tl[k - 2][:70]))
files[C71] = tl[:k] + sec + [""] + tl[k:]
for f, v in files.items():
    open(os.path.join(chd, f), "w", encoding="utf-8").write("\n".join(v))
