#!/usr/bin/env python3
"""Reader's merge for P-RES2 (and P-GRD24 after it). Usage: merge.py PROOF TREE_READER_DIR [chain]

Takes the chapter text (up to "### Placement"), the old and new text of Placement item 2 as printed in the proof file,
and the crosswalk rows. Without 'chain': the old text must end chapter 87, and the pointer line is added after it.
With 'chain': the pointer line is added after the chapter's current last line (the last line of the section merged
before), as P-RES2's item 5 and P-GRD24's own Placement provide."""
import sys
proof, root = sys.argv[1], sys.argv[2]
chain = len(sys.argv) > 3 and sys.argv[3] == "chain"
P = open(proof, encoding="utf-8").read().split("\n")
end = P.index("### Placement")
chap = "\n".join(P[:end]).rstrip("\n")
i_old = next(i for i, l in enumerate(P) if l.startswith("*2. "))
i_new = next(i for i in range(i_old, len(P)) if P[i].startswith("New "))
i_3 = next(i for i in range(i_new, len(P)) if P[i].startswith("*3. "))
old = "\n".join(l for l in P[i_old + 1:i_new] if l.strip())
new = "\n".join(l for l in P[i_new + 1:i_3] if l.strip())
assert new.startswith(old + "\n"), "new must be old plus a line"
ptr = new[len(old) + 1:]
assert "\n" not in ptr
ch = root + "/chapters/87-ten-l5.md"
C = open(ch, encoding="utf-8").read()
assert C.endswith("\n")
if not chain:
    assert C.count(old) == 1, C.count(old)
    assert C.endswith(old + "\n"), "item 2 old text is not the end of the chapter"
C = C + ptr + "\n\n" + chap + "\n"
open(ch, "w", encoding="utf-8").write(C)
key = proof.split("/")[-1].replace(".fixed", "")
rows = [l[4:] for l in P if l.startswith("    ") and "\tpaper/reader/proofs/%s@PENDING:" % key in l]
cw = root + "/crosswalk/87-ten-l5.tsv"
T = open(cw, encoding="utf-8").read()
T = T.rstrip("\n") + "\n" + "\n".join(r.replace("@PENDING:", "@SCRATCH:") for r in rows) + "\n"
open(cw, "w", encoding="utf-8").write(T)
print("pointer line", len(ptr), "chars; rows", len(rows), "; chapter now", C.count("\n"), "lines")
