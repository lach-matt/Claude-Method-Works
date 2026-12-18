"""Apply a patches JSON ({id, file, old, new}) to a copy of the paper; check each old occurs exactly once,
new lines <= 120 chars, no backticks/code, and that [[labels]] in new text are defined in the copy.
Usage: python3 apply_patches.py PATCHES.json COPY_ROOT
"""
import json, os, re, sys, glob
patches = json.load(open(sys.argv[1], encoding="utf-8"))
root = sys.argv[2]
labels = set()
for f in glob.glob(os.path.join(root, "chapters", "*.md")):
    labels |= set(re.findall(r"\{#([^}\s]+)\}", open(f, encoding="utf-8").read()))
bad = 0
for p in patches:
    rel = p["file"].split("paper/reader/")[-1]
    fp = os.path.join(root, rel)
    t = open(fp, encoding="utf-8").read()
    c = t.count(p["old"])
    if c != 1:
        print("FAIL count", p["id"], c); bad += 1; continue
    for ln in p["new"].split("\n"):
        if len(ln) > 120:
            print("FAIL long new-text line", p["id"], len(ln)); bad += 1
        if "`" in ln or re.search(r"\.(py|md|json|tsv)\b", ln):
            print("FAIL code/file name", p["id"], ln); bad += 1
    for lab in re.findall(r"\[\[([^\]]+)\]\]", p["new"]):
        if lab not in labels:
            print("FAIL label", p["id"], lab); bad += 1
    t = t.replace(p["old"], p["new"])
    open(fp, "w", encoding="utf-8").write(t)
# whole-line lengths of every line touched
for p in patches:
    rel = p["file"].split("paper/reader/")[-1]
    t = open(os.path.join(root, rel), encoding="utf-8").read().split("\n")
    first = p["new"].split("\n")[0]
    for i, l in enumerate(t):
        if first and first in l and len(l) > 120:
            print("FAIL resulting line over 120", p["id"], i + 1, len(l)); bad += 1
print("applied %d patches, %d problems" % (len(patches), bad))
sys.exit(1 if bad else 0)
