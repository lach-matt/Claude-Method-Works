# Simulate the merge of P-T49 (items 1, 2) into a chapters directory at 7854b15c.
import sys, os
D = sys.argv[1]
R = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/"
def rd(f): return open(os.path.join(D, f), encoding="utf-8").read()
def wr(f, t): open(os.path.join(D, f), "w", encoding="utf-8").write(t)
def strip_blank(t): return t.strip("\n")
T49 = open(R + "P-T49.md", encoding="utf-8").read().split("\n")
# P-T49: section appended to ch33, tables into ch96
i372 = T49.index("### Tables for the exceptional sets {#sec:tab-t49}")
i534 = T49.index("### Placement")
sec49 = strip_blank("\n".join(T49[0:i372]))
tab49 = strip_blank("\n".join(T49[i372:i534]))
t = rd("33-s14-constraint-damping.md").rstrip("\n") + "\n\n" + sec49 + "\n"
wr("33-s14-constraint-damping.md", t)
t = rd("96-tables.md"); m = "*Used in* [[lem:s14-vector-distance]].\n"
k = t.index(m) + len(m); t = t[:k] + "\n" + tab49 + "\n" + t[k:]
wr("96-tables.md", t)
print("merged P-T49 items 1,2 (P-T78 is in the chapters at 7854b15c)")
