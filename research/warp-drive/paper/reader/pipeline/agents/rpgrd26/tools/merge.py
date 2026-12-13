#!/usr/bin/env python3
"""Reader's merge for P-GRD26. Usage: merge.py PROOF TREE_READER_DIR

Takes the chapter text (up to "### Placement"), the old and new text of Placement item 2 as printed in the
proof file itself, and the crosswalk rows; applies them to TREE/chapters/87-ten-l5.md and TREE/crosswalk."""
import sys, re
proof, root = sys.argv[1], sys.argv[2]
P = open(proof, encoding="utf-8").read().split("\n")
end = P.index("### Placement")
chap = "\n".join(P[:end]).rstrip("\n")
# Placement item 2: "Old:" block and "New ...:" block, read from the proof file
i_old = next(i for i, l in enumerate(P) if l.startswith("*2. "))
i_new = next(i for i in range(i_old, len(P)) if P[i].startswith("New "))
i_3 = next(i for i in range(i_new, len(P)) if P[i].startswith("*3. "))
old = "\n".join(l for l in P[i_old + 1:i_new] if l.strip())
blk = []
for l in P[i_new + 1:i_3]:
    if not l.strip():
        if blk: break
        continue
    blk.append(l)
new = "\n".join(blk)
assert new.startswith(old + "\n"), "new must be old plus a line"
ptr = new[len(old) + 1:]
assert "\n" not in ptr
ch = root + "/chapters/87-ten-l5.md"
C = open(ch, encoding="utf-8").read()
assert C.count(old) == 1, C.count(old)
assert C.endswith(old + "\n"), "item 2 old text is not the end of the chapter"
oldline = C[:C.index(old)].count("\n") + 1
C = C.replace(old, new) + "\n" + chap + "\n"
open(ch, "w", encoding="utf-8").write(C)
rows = [l[4:] for l in P if l.startswith("    ") and "\tpaper/reader/proofs/P-GRD26.md@PENDING:" in l]
cw = root + "/crosswalk/87-ten-l5.tsv"
T = open(cw, encoding="utf-8").read()
T = T.rstrip("\n") + "\n" + "\n".join(r.replace("@PENDING:", "@SCRATCH:") for r in rows) + "\n"
open(cw, "w", encoding="utf-8").write(T)
print("item 2 found at line", oldline, "; pointer line", len(ptr), "chars; rows", len(rows),
      "; chapter now", C.count("\n"), "lines")
