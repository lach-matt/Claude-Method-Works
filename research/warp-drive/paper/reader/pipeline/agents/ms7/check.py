#!/usr/bin/env python3
"""usage: check.py TREE BASE  -- crosswalk order, line lengths and wrapped-line starts for the six chapters.
BASE is a tree holding the pre-merge files (to list only new or changed lines)."""
import re, sys, os, difflib

tree, base = sys.argv[1], sys.argv[2]
NAMES = ["23-s04-compactified", "27-s08-iota-normal", "28-s09-forward", "33-s14-constraint-damping",
         "37-s18-augmented", "95-standard-results"]
DEF = re.compile(r"\{#([A-Za-z]+):([A-Za-z0-9_\-]+)\}")
BAD = ("+ ", "- ", "* ", "> ", "#", "=", "|")
bad = 0
for nm in NAMES:
    ch = open(os.path.join(tree, "chapters", nm + ".md"), encoding="utf-8").read().split("\n")
    xw = open(os.path.join(tree, "crosswalk", nm + ".tsv"), encoding="utf-8").read().split("\n")
    labels = [m.group(1) + ":" + m.group(2) for ln in ch for m in DEF.finditer(ln)]
    rows = [r for r in xw if r.strip()]
    assert rows[0].split("\t")[0] == "label", rows[0]
    rows = rows[1:]
    keys = [r.split("\t")[0] for r in rows]
    prob = []
    if keys != labels:
        prob.append("order/membership differs: %d labels, %d rows" % (len(labels), len(keys)))
        for d in difflib.unified_diff(labels, keys, lineterm="", n=0):
            prob.append("  " + d)
    for r in rows:
        if len(r.split("\t")) != 4:
            prob.append("row with %d fields: %s" % (len(r.split("\t")), r[:60]))
        if "PENDING" in r:
            prob.append("PENDING in row: %s" % r[:60])
        if "COMMIT" in r:
            prob.append("COMMIT placeholder in row: %s" % r[:60])
    if any(l != l.lower() for l in labels):
        prob.append("uppercase label")
    if len(set(labels)) != len(labels):
        prob.append("duplicate label")
    # lines: new/changed ones only (against base), and whole file max
    old = open(os.path.join(base, "chapters", nm + ".md"), encoding="utf-8").read().split("\n")
    sm = difflib.SequenceMatcher(None, old, ch, autojunk=False)
    newidx = set()
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != "equal":
            newidx.update(range(j1, j2))
    for j in sorted(newidx):
        ln = ch[j]
        if len(ln) > 121:
            prob.append("line %d has %d chars" % (j + 1, len(ln)))
        prev = ch[j - 1] if j else ""
        if prev.strip() and ln.startswith(BAD):
            prob.append("line %d (after non-blank) starts with forbidden: %s" % (j + 1, ln[:40]))
        if "`" in ln or "\\" in ln:
            prob.append("line %d has backtick/backslash" % (j + 1))
    mx = max(len(l) for l in ch)
    print("%-28s labels %4d rows %4d new/changed lines %4d max line %d %s" %
          (nm, len(labels), len(rows), len(newidx), mx, "OK" if not prob else "PROBLEMS"))
    for p in prob:
        print("   ", p)
    bad += len(prob)
    # crosswalk ascii
    for r in rows:
        if any(ord(c) > 127 for c in r):
            pass
sys.exit(1 if bad else 0)
