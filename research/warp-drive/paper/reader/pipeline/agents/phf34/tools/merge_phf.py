"""Build a scratch reader tree: chapters at HEAD + P-HF placement (items 1-8)."""
import re, shutil, subprocess, sys, os
SRC = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"
DST = sys.argv[1]
if os.path.exists(DST):
    shutil.rmtree(DST)
os.makedirs(DST)
# copy tools and chapters from HEAD (git archive of the reader dir)
subprocess.run(f"cd {SRC} && git archive HEAD . | tar -x -C {DST}", shell=True, check=True)
phf = open(os.path.join(SRC, "proofs/P-HF.md")).read().split("\n")
# section text: from line 1 to the line before '### Placement'
pi = phf.index("### Placement")
section = "\n".join(phf[:pi]).rstrip("\n")
ci = phf.index("### Crosswalk rows")
place = phf[pi:ci]
items = []
cur = None
for ln in place:
    m = re.match(r"^\*(\d+)\. ", ln)
    if m:
        cur = {"n": int(m.group(1)), "lines": [ln]}
        items.append(cur)
    elif cur is not None:
        cur["lines"].append(ln)
ch = open(os.path.join(DST, "chapters/87-ten-l5.md")).read()
def block(lines, start, stop):
    a = lines.index(start) if start in lines else None
    return a
for it in items:
    if it["n"] == 1:
        continue
    L = it["lines"]
    # 'Old:' is at end of first line
    assert L[0].rstrip().endswith("Old:"), L[0]
    ni = L.index("New:")
    old = "\n".join(L[1:ni]).strip("\n")
    new = "\n".join(L[ni+1:]).strip("\n")
    cnt = ch.count(old)
    assert cnt == 1, (it["n"], cnt)
    ch = ch.replace(old, new)
# item 1: append section after rem:tl5-constants (end of chapter)
ch = ch.rstrip("\n") + "\n\n" + section + "\n"
open(os.path.join(DST, "chapters/87-ten-l5.md"), "w").write(ch)
print("merged items", [it["n"] for it in items])
