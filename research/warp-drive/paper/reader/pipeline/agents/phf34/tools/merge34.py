"""Scratch tree: reader dir at HEAD (git archive), plus P-HF34's placement (section after rem:tl5-hf-level, item 2)."""
import re, shutil, subprocess, sys, os
SRC = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"
DST = sys.argv[1]
if os.path.exists(DST):
    shutil.rmtree(DST)
os.makedirs(DST)
subprocess.run(f"cd {SRC} && git archive HEAD . | tar -x -C {DST}", shell=True, check=True)
f = open(os.path.join(SRC, "proofs/P-HF34.md")).read().split("\n")
pi = f.index("### Placement")
section = "\n".join(f[:pi]).rstrip("\n")
# items
ci = next(i for i, l in enumerate(f) if l.startswith("### Comparison") or l.startswith("### Crosswalk"))  if any(l.startswith("### Comparison") or l.startswith("### Crosswalk") for l in f) else len(f)
place = f[pi:ci]
items, cur = [], None
for ln in place:
    m = re.match(r"^\*(\d+)\. ", ln)
    if m:
        cur = {"n": int(m.group(1)), "lines": [ln]}; items.append(cur)
    elif cur is not None:
        cur["lines"].append(ln)
chp = os.path.join(DST, "chapters/87-ten-l5.md")
ch = open(chp).read()
anchor = "H² of a four-dimensional manifold does not embed in L^∞; so they give no bound of |D̂²h| at a point."
assert ch.count(anchor) == 1 and ch.rstrip("\n").endswith(anchor)
for it in items:
    L = it["lines"]
    if not L[0].rstrip().endswith("Old:"):
        continue
    ni = L.index("New:")
    old = "\n".join(L[1:ni]).strip("\n"); new = "\n".join(L[ni+1:]).strip("\n")
    assert ch.count(old) == 1, (it["n"], ch.count(old))
    ch = ch.replace(old, new)
ch = ch.rstrip("\n") + "\n\n" + section + "\n"
open(chp, "w").write(ch)
print("applied items", [it["n"] for it in items])
