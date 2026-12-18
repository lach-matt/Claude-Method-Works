#!/usr/bin/env python3
"""Apply one unit's patch set to a copy of the chapters and check every patch.
usage: apply_check.py PATCHES.json COPY_DIR
COPY_DIR holds chapters/ (a copy of P/chapters). For each patch, in order:
  - old occurs exactly once in the pristine file and exactly once at application time;
  - every line of the patched file that the new text occupies is at most 120 characters;
  - no file or program names and no code in the new text (heuristic patterns below);
  - every [[kind:key]] in the new text resolves to a label defined in the chapters (after all patches).
Exit 1 on any failure."""
import json, os, re, sys
pf, cd = sys.argv[1], sys.argv[2]
chap = os.path.join(cd, "chapters")
patches = json.load(open(pf, encoding="utf-8"))
pristine = {}
bad = 0
REF = re.compile(r"\[\[(thm|lem|prop|cor|def|rem|eq|ch|sec|app|part|C):([a-z0-9][a-z0-9_\-]*)\]\]")
CODEISH = re.compile(r"\.py\b|\.md\b|\.json\b|\.tsv\b|`|\bdef |\bimport |\breturn\b|==|!=|\w+\(\)|/[a-z_]+/|\bnumpy\b|\bsympy\b|\bmpmath\b")
spans = {}  # file -> list of (start_char, end_char) of new text in the current state
for p in patches:
    fn = os.path.join(chap, p["file"])
    if p["file"] not in pristine:
        pristine[p["file"]] = open(fn, encoding="utf-8").read()
    cur = open(fn, encoding="utf-8").read()
    n0 = pristine[p["file"]].count(p["old"]); n1 = cur.count(p["old"])
    i = cur.find(p["old"])
    if n0 != 1 or n1 != 1:
        print("FAIL occurrences", p["id"], "pristine", n0, "at-apply", n1); bad += 1
        if n1 != 1:
            continue
    new = cur[:i] + p["new"] + cur[i + len(p["old"]):]
    delta = len(p["new"]) - len(p["old"])
    # shift earlier recorded spans that lie after this edit
    sp = []
    for a, b in spans.get(p["file"], []):
        if a >= i + len(p["old"]):
            sp.append((a + delta, b + delta))
        elif b <= i:
            sp.append((a, b))
        else:
            print("FAIL overlap", p["id"], "touches the new text of an earlier patch"); bad += 1
            sp.append((a, b))
    sp.append((i, i + len(p["new"])))
    spans[p["file"]] = sp
    open(fn, "w", encoding="utf-8").write(new)
    m = CODEISH.findall(p["new"])
    if m:
        print("FLAG code-or-file pattern", p["id"], m); bad += 1
labels = set()
for f in os.listdir(chap):
    if f.endswith(".md"):
        t = open(os.path.join(chap, f), encoding="utf-8").read()
        labels |= set(re.findall(r"\{#((?:thm|lem|prop|cor|def|rem|eq|ch|sec|app|part):[a-z0-9\-]+)\}", t))
for p in patches:
    for k, key in REF.findall(p["new"]):
        if k == "C":
            continue
        if "%s:%s" % (k, key) not in labels:
            print("FAIL unresolved", p["id"], k + ":" + key); bad += 1
for f, sp in spans.items():
    t = open(os.path.join(chap, f), encoding="utf-8").read()
    for a, b in sp:
        ls = t.rfind("\n", 0, a) + 1
        le = t.find("\n", b); le = len(t) if le < 0 else le
        first = t.count("\n", 0, ls) + 1
        for j, ln in enumerate(t[ls:le].split("\n")):
            if len(ln) > 120:
                print("FAIL long line", f, first + j, len(ln)); bad += 1
        print("ok-span", f, "lines %d-%d" % (first, first + t[ls:le].count("\n")),
              "max", max(len(x) for x in t[ls:le].split("\n")))
print("patches", len(patches), "problems", bad)
sys.exit(1 if bad else 0)
