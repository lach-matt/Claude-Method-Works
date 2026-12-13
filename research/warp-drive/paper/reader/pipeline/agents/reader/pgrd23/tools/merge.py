#!/usr/bin/env python3
"""Apply P-GRD22 placement to a scratch tree. Usage: merge.py PROOF TREEROOT"""
import sys
proof, root = sys.argv[1], sys.argv[2]
P = open(proof, encoding="utf-8").read().split("\n")
end = P.index("### Placement") if "### Placement" in P else len(P)
chap_text = "\n".join(P[:end]).rstrip("\n")
ch = root + "/chapters/87-ten-l5.md"
C = open(ch, encoding="utf-8").read()
OLD = ("the thresholds 𝔰₀ and 𝔰₁^v and the rates are unchanged. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the hypotheses of\n"
       "[[thm:tl5-hfj4]] and [[thm:tl5-hfj]] are established in this paper for no background at 10 l5.")
PTR = open(__import__('os').path.join(__import__('os').path.dirname(__file__), '..', 'ptr.txt'), encoding="utf-8").read().strip("\n")
NEW = OLD + "\n" + PTR
assert C.count(OLD) == 1, C.count(OLD)
assert C.endswith(OLD + "\n")
C = C.replace(OLD, NEW) + "\n" + chap_text + "\n"
open(ch, "w", encoding="utf-8").write(C)
rows = [l[4:] for l in P if l.startswith("    ") and "\tpaper/reader/proofs/P-GRD22.md@PENDING:" in l]
cw = root + "/crosswalk/87-ten-l5.tsv"
T = open(cw, encoding="utf-8").read()
if rows:
    T = T.rstrip("\n") + "\n" + "\n".join(r.replace("@PENDING:", "@SCRATCH:") for r in rows) + "\n"
open(cw, "w", encoding="utf-8").write(T)
print("rows", len(rows), "new line", len(NEW.split("\n")[-1]))
