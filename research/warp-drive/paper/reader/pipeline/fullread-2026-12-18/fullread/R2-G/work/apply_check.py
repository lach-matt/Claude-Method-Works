import json, os, re, shutil, sys
P = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"
S = "/tmp/claude-0/s/973586964190/scratchpad/fullread"
W = os.path.join(S, "R2-G", "work")
labels = set()
for f in sorted(os.listdir(os.path.join(P, "chapters"))):
    if f.endswith(".md"):
        t = open(os.path.join(P, "chapters", f), encoding="utf-8").read()
        labels |= set(re.findall(r"\{#([a-z]+:[a-z0-9][a-z0-9_\-]*)\}", t))
def mk(name):
    d = os.path.join(W, name)
    if os.path.exists(d):
        shutil.rmtree(d)
    os.makedirs(d)
    shutil.copytree(os.path.join(P, "chapters"), os.path.join(d, "chapters"))
    for f in ("assemble.py", "lint.py", "OUTLINE.md"):
        shutil.copy2(os.path.join(P, f), os.path.join(d, f))
    return d
base = mk("baseP")
tmp = mk("tmpP")
bad = 0
for u in ("RR16", "RR12"):
    ps = json.load(open(os.path.join(S, u, "patches.final.json"), encoding="utf-8"))
    for p in ps:
        fn = os.path.join(tmp, "chapters", p["file"])
        t = open(fn, encoding="utf-8").read()
        occ = t.count(p["old"])
        oldlines = set(p["old"].split("\n"))
        long = [l for l in p["new"].split("\n") if len(l) > 120]
        # full lines touched after the replacement
        t2 = t.replace(p["old"], p["new"], 1) if occ == 1 else t
        i = t2.find(p["new"])
        a = t2.rfind("\n", 0, i) + 1
        b = t2.find("\n", i + len(p["new"]))
        touched = t2[a:b].split("\n")
        longt = [l for l in touched if len(l) > 120]
        refs = re.findall(r"\[\[([a-zA-Z]+:[a-z0-9][a-z0-9_\-]*)\]\]", p["new"])
        unres = [r for r in refs if r not in labels and not r.startswith("C:")]
        code = re.findall(r"\.py\b|\.md\b|\.json\b|```|def \w+\(|import ", p["new"])
        ok = occ == 1 and not long and not longt and not unres and not code
        bad += not ok
        print("%-9s occ=%d maxnew=%d maxtouched=%d unres=%s code=%s %s" % (
            p["id"], occ, max(len(l) for l in p["new"].split("\n")), max(len(l) for l in touched),
            unres, code, "OK" if ok else "FAIL"))
        if occ == 1:
            open(fn, "w", encoding="utf-8").write(t2)
print("patch failures:", bad)
