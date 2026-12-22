import sys, re
P = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"
sys.path.insert(0, P)
import assemble
chs = assemble.load()
merged = open("/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/work/71-merged.md", encoding="utf-8").read().split("\n")
chs2 = [(f, merged if f == "71-explicit-constants.md" else L) for f, L in chs]
numbered, labels, p1 = assemble.number(chs2)
final, cnum, order, p2 = assemble.resolve(numbered, labels)
print("problems number:", p1)
print("problems resolve:", p2)
print("labels:", len(labels))
new = ["sec:cs-small","lem:cs-sharp","eq:cs-sharp","lem:uc-small-orders","eq:uc-small","eq:uc-small-diff","rem:uc-small-reading","prop:uc-d-small","eq:uc-d-small"]
for k in new: print(k, "->", labels.get(k))
# also original
n0, lab0, q0 = assemble.number(chs)
print("original labels:", len(lab0), "problems", q0)
# changed numbering of any pre-existing label?
moved = [k for k in lab0 if lab0[k] != labels.get(k)]
print("pre-existing labels whose number changed:", len(moved), moved[:20])
# line lengths: source and resolved for chapter 71 merged
idx = [f for f, _ in chs2].index("71-explicit-constants.md")
src = merged
res_lines = []
# build resolved lines of chapter 71 only
for fname, lines in numbered:
    if fname == "71-explicit-constants.md":
        for i, ln in enumerate(lines, 1):
            res_lines.append((i, assemble.REF_RX.sub(lambda mm: labels.get(mm.group(1)+":"+mm.group(2), "??"), ln)))
mx_s = max(len(l) for l in src); mx_r = max(len(l) for _, l in res_lines)
print("max source len:", mx_s, "max resolved len:", mx_r)
for i, l in enumerate(src, 1):
    if len(l) > 121: print("SRC LONG", i, len(l))
for i, l in res_lines:
    if len(l) > 121: print("RES LONG", i, len(l), l[:60])
open("/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/work/71-resolved.md","w",encoding="utf-8").write("\n".join(l for _, l in res_lines))
