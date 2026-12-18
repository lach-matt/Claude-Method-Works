import json, re, os, sys, glob
patches_path, root = sys.argv[1], sys.argv[2]
P = json.load(open(patches_path, encoding="utf-8"))
chap = os.path.join(root, "chapters")
labels = set()
for f in glob.glob(os.path.join(chap, "*.md")):
    labels |= set(m.group(1) for m in re.finditer(r"\{#([a-z]+:[a-z0-9\-]+)\}", open(f, encoding="utf-8").read()))
otext = open(os.path.join(root, "OUTLINE.md"), encoding="utf-8").read()
labels |= set(re.findall(r"\b(?:part|ch|app):[a-z0-9][a-z0-9\-]*", otext))
bad = re.compile(r"\.py\b|\.md\b|\.json\b|`|sympy|mpmath|python|script|checks/")
ok = True
# 1. each old occurs exactly once in the base file; overlaps between patches
texts = {}
for p in P:
    f = os.path.join(chap, p["file"])
    t = texts.setdefault(p["file"], open(f, encoding="utf-8").read())
    n = t.count(p["old"])
    spans = [m.start() for m in re.finditer(re.escape(p["old"]), t)]
    p["_span"] = (spans[0], spans[0] + len(p["old"])) if spans else None
    if n != 1:
        print("OLD COUNT", p["id"], n); ok = False
    for ln in p["new"].split("\n"):
        if len(ln) > 120:
            print("LONG", p["id"], len(ln), ln); ok = False
    for m in re.finditer(r"\[\[([a-z]+):([a-z0-9\-_]+)\]\]", p["new"]):
        k = m.group(1) + ":" + m.group(2)
        if k not in labels:
            print("UNRESOLVED", p["id"], k); ok = False
    if bad.search(p["new"]):
        print("NAME/CODE?", p["id"], bad.search(p["new"]).group(0)); ok = False
    print(p["id"], "old once:", n == 1, "max new line:", max(len(l) for l in p["new"].split("\n")),
          "labels:", re.findall(r"\[\[[^\]]+\]\]", p["new"]))
sp = sorted((p["_span"], p["id"]) for p in P if p["_span"])
for (a, ia), (b, ib) in zip(sp, sp[1:]):
    if b[0] < a[1]:
        print("OVERLAP", ia, ib); ok = False
# 2. apply in order
for p in P:
    f = os.path.join(chap, p["file"])
    t = open(f, encoding="utf-8").read()
    if t.count(p["old"]) != 1:
        print("APPLY FAIL", p["id"]); ok = False; continue
    open(f, "w", encoding="utf-8").write(t.replace(p["old"], p["new"]))
# 3. line lengths of the patched file
for fn in set(p["file"] for p in P):
    for i, ln in enumerate(open(os.path.join(chap, fn), encoding="utf-8").read().split("\n"), 1):
        if len(ln) > 120:
            print("FILE LINE > 120", fn, i, len(ln)); ok = False
print("ALL OK" if ok else "PROBLEMS")
