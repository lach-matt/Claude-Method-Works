"""Scratch tree: reader dir at HEAD (git archive), plus P-GRD's placement (section after rem:tl5-hf4-level, items 2-3)."""
import re, shutil, subprocess, sys, os
SRC = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"
DST = sys.argv[1]
if os.path.exists(DST):
    shutil.rmtree(DST)
os.makedirs(DST)
subprocess.run(f"cd {SRC} && git archive HEAD . | tar -x -C {DST}", shell=True, check=True)
f = open(os.path.join(SRC, "proofs/P-GRD.md")).read().split("\n")
pi = f.index("### Placement")
section = "\n".join(f[:pi]).rstrip("\n")
ci = next((i for i, l in enumerate(f) if i > pi and l.startswith("### ")), len(f))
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
anchor = "at 10 l5."
assert ch.rstrip("\n").endswith("[[thm:tl5-hf]] ([[rem:tl5-beyond]]), the hypotheses of [[thm:tl5-hf4]] are established in this paper for no background\nat 10 l5.")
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
