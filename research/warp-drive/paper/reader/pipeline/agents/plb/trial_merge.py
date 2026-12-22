import re, os, sys
S = "/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/plb/merge"
P = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-LB.md"
t = open(P, encoding="utf-8").read()
cut = t.index("### Placement")
section = t[:cut].rstrip("\n") + "\n"
place = t[cut:]

files = {
    "2": "71-explicit-constants.md", "3": "71-explicit-constants.md", "4": "71-explicit-constants.md",
    "5": "71-explicit-constants.md", "6": "71-explicit-constants.md", "7": "00-front.md",
    "8": "01-introduction.md", "9": "03-theorems.md", "10": "90-scope.md", "12": "33-s14-constraint-damping.md",
}
items = re.split(r"\n(?=\*\d+\. )", place)
done = 0
for it in items:
    m = re.match(r"\*(\d+)\. ", it)
    if not m or m.group(1) not in files: continue
    k = m.group(1)
    mo = re.search(r"Old[^\n]*:\n\n(.*?)\n\nNew[^\n]*:\n\n(.*?)(?:\n\n|\Z)", it, re.S)
    if not mo:
        mo = re.search(r"Old[^\n]*\n[^\n]*:\n\n(.*?)\n\nNew[^\n]*:\n\n(.*?)(?:\n\n|\Z)", it, re.S)
    old, new = mo.group(1), mo.group(2)
    f = os.path.join(S, "chapters", files[k])
    c = open(f, encoding="utf-8").read()
    n = c.count(old)
    if n != 1:
        print("ITEM", k, "old text found", n, "times"); continue
    c = c.replace(old, new)
    open(f, "w", encoding="utf-8").write(c)
    done += 1
print("replacements applied:", done)
# insertion of the section
f = os.path.join(S, "chapters", "71-explicit-constants.md")
c = open(f, encoding="utf-8").read()
anchor = "stop.\n\n### An upper bound for the accounted loss {#sec:ec-upper}"
assert c.count(anchor) == 1, c.count(anchor)
c = c.replace(anchor, "stop.\n\n" + section + "\n### An upper bound for the accounted loss {#sec:ec-upper}")
open(f, "w", encoding="utf-8").write(c)
print("section inserted")
