import re, os, sys, shutil
R = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"
SP = "/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad"
def parse(path, chmap, items_range, sec_end_marker):
    src = open(path, encoding="utf-8").read().split("\n")
    pl = src.index("### Placement"); cw = src.index("### Crosswalk rows")
    section = src[:pl]
    while section[-1] == "": section.pop()
    place = src[pl:cw]
    items = {}; cur = None
    for ln in place:
        m = re.match(r"^\*(\d+)\. ", ln)
        if m: cur = int(m.group(1)); items[cur] = []
        if cur is not None: items[cur].append(ln)
    res = {}
    for k in items_range:
        L = items[k]; i = 0
        while not L[i].rstrip().endswith(":"): i += 1
        i += 1; assert L[i] == ""; i += 1
        old = []
        while L[i] != "": old.append(L[i]); i += 1
        i += 1
        assert L[i].startswith("New"), (k, L[i])
        while L[i] != "": i += 1
        i += 1
        new = []
        while i < len(L) and L[i] != "": new.append(L[i]); i += 1
        res[k] = (chmap[k], old, new)
    return section, res
pk_map = {2: "71-explicit-constants.md", 3: "03-theorems.md", 4: "46-s27-nonlinear.md", 5: "46-s27-nonlinear.md",
          6: "63-own-data.md", 7: "63-own-data.md", 8: "90-scope.md", 9: "90-scope.md"}
lb_map = {2: "71-explicit-constants.md", 3: "71-explicit-constants.md", 4: "71-explicit-constants.md", 5: "71-explicit-constants.md",
          6: "71-explicit-constants.md", 7: "00-front.md", 8: "01-introduction.md", 9: "03-theorems.md", 10: "90-scope.md",
          12: "33-s14-constraint-damping.md"}
pk_sec, pk = parse(R + "/proofs/P-K.md", pk_map, range(2, 10), None)
lb_sec, lb = parse(R + "/proofs/P-LB.md", lb_map, [2,3,4,5,6,7,8,9,10,12], None)
def apply(d, sec, res, anchor_before, anchor_after_heading, tag):
    texts = {}
    ok = True
    for k, (f, old, new) in res.items():
        p = os.path.join(d, "chapters", f)
        t = texts.get(f) or open(p, encoding="utf-8").read()
        o = "\n".join(old)
        n = 0
        for g in os.listdir(os.path.join(d, "chapters")):
            gt = texts.get(g) or open(os.path.join(d, "chapters", g), encoding="utf-8").read()
            n += gt.count(o)
        if n != 1 or t.count(o) != 1:
            print(tag, "item", k, f, "occurs", n, "in all,", t.count(o), "in file"); ok = False
        pos = t.find(o)
        assert pos == 0 or t[pos-1] == "\n"; assert t[pos+len(o)] == "\n"
        texts[f] = t.replace(o, "\n".join(new), 1)
    f = "71-explicit-constants.md"
    t = texts.get(f) or open(os.path.join(d, "chapters", f), encoding="utf-8").read()
    anchor = anchor_before + "\n\n" + anchor_after_heading
    c = t.count(anchor)
    if c != 1: print(tag, "anchor count", c); ok = False
    t = t.replace(anchor, anchor_before + "\n\n" + "\n".join(sec) + "\n\n" + anchor_after_heading, 1)
    texts[f] = t
    for f, t in texts.items():
        open(os.path.join(d, "chapters", f), "w", encoding="utf-8").write(t)
    print(tag, "applied", "OK" if ok else "WITH PROBLEMS")
lb_ub = ("stop.", None)
# find P-LB anchor lines in current ch71
ch71 = open("/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/r2pk_head/chapters/71-explicit-constants.md", encoding="utf-8").read().split("\n")
i = ch71.index("### An upper bound for the accounted loss {#sec:ec-upper}") if "### An upper bound for the accounted loss {#sec:ec-upper}" in ch71 else None
print("ec-upper heading line", i+1 if i is not None else None, repr(ch71[i-2][-20:]) if i else None)
lb_after = ch71[i]; lb_before_last = ch71[i-2]
for order in (("PK", "LB"), ("LB", "PK")):
    d = os.path.join(SP, "r2pk_order_" + "_".join(order))
    if os.path.exists(d): shutil.rmtree(d)
    os.makedirs(d)
    shutil.copytree(HEADCH, d + "/chapters")
    for x in ("assemble.py", "lint.py", "OUTLINE.md"): shutil.copy(R + "/" + x, d)
    for o in order:
        if o == "PK":
            apply(d, pk_sec, pk, "under both.", "### The first constants of the linear theory {#sec:ec-linear}", "PK")
        else:
            apply(d, lb_sec, lb, lb_before_last, lb_after, "LB")
