import re, sys, os
R = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"
S = sys.argv[1]
src = open(os.path.join(R, "proofs/P-K.md"), encoding="utf-8").read().split("\n")
pl = src.index("### Placement")
cw = src.index("### Crosswalk rows")
section = src[:pl]
while section and section[-1] == "":
    section.pop()
place = src[pl:cw]
# items
items = {}
cur = None
for ln in place:
    m = re.match(r"^\*(\d+)\. ", ln)
    if m:
        cur = int(m.group(1)); items[cur] = []
    if cur is not None:
        items[cur].append(ln)
chmap = {2: "71-explicit-constants.md", 3: "03-theorems.md", 4: "46-s27-nonlinear.md", 5: "46-s27-nonlinear.md",
         6: "63-own-data.md", 7: "63-own-data.md", 8: "90-scope.md", 9: "90-scope.md"}
def blocks(lines):
    # header line ends with "Old:"; old block after blank; then "New..." line; new block after blank
    i = 0
    assert lines[0].rstrip().endswith("Old:"), lines[0]
    i = 1
    assert lines[i] == ""; i += 1
    old = []
    while lines[i] != "":
        old.append(lines[i]); i += 1
    i += 1
    assert lines[i].startswith("New"), lines[i]
    while lines[i] != "":
        i += 1
    i += 1
    new = []
    while i < len(lines) and lines[i] != "":
        new.append(lines[i]); i += 1
    rest = [x for x in lines[i:] if x.strip()]
    return old, new, rest
res = {}
for k in range(2, 10):
    old, new, rest = blocks(items[k])
    res[k] = (old, new)
    if rest: print("item", k, "trailing", rest)
# occurrences
texts = {}
for f in set(chmap.values()):
    texts[f] = open(os.path.join(S, "chapters", f), encoding="utf-8").read()
for k in range(2, 10):
    old, new = res[k]
    f = chmap[k]
    o = "\n".join(old)
    n_occ = texts[f].count(o)
    # count across all chapters
    allc = 0
    for g in os.listdir(os.path.join(R, "chapters")):
        if g.endswith(".md"):
            allc += open(os.path.join(R, "chapters", g), encoding="utf-8").read().count(o)
    # line number
    ln = texts[f][:texts[f].find(o)].count("\n") + 1
    print("item %d: %s occurs %d (all chapters %d) at line %d, old %d lines, new %d lines" % (k, f, n_occ, allc, ln, len(old), len(new)))
    # old must be whole lines
    t = texts[f]
    p = t.find(o)
    assert p == 0 or t[p-1] == "\n"
    assert t[p+len(o)] == "\n"
    texts[f] = t.replace(o, "\n".join(new), 1)
# insertion
f = "71-explicit-constants.md"
t = texts[f]
anchor = "under both.\n\n### The first constants of the linear theory {#sec:ec-linear}"
print("anchor occurrences", t.count(anchor))
t = t.replace(anchor, "under both.\n\n" + "\n".join(section) + "\n\n### The first constants of the linear theory {#sec:ec-linear}", 1)
texts[f] = t
for f, t in texts.items():
    open(os.path.join(S, "chapters", f), "w", encoding="utf-8").write(t)
# write old/new for later inspection
import json
json.dump({k: v for k, v in res.items()}, open(os.path.join(S, "..", "r2pk_blocks.json"), "w"), ensure_ascii=False, indent=1)
