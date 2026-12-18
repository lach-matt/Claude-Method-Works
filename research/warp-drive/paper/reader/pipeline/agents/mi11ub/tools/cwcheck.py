#!/usr/bin/env python3
"""cwcheck.py ROOT [chapter-stem ...]: every label of each chapter has exactly one crosswalk row, in chapter order,
four tab-separated fields, no PENDING; header line first."""
import os, re, sys
root = sys.argv[1]
DEF = re.compile(r"\{#((?:thm|lem|prop|cor|def|rem|eq|ch|sec|app|part):[a-z0-9][a-z0-9\-]*)\}")
stems = sys.argv[2:] or sorted(f[:-3] for f in os.listdir(os.path.join(root, "chapters")) if f.endswith(".md"))
bad = 0
for s in stems:
    labs = DEF.findall(open(os.path.join(root, "chapters", s + ".md"), encoding="utf-8").read())
    rows = open(os.path.join(root, "crosswalk", s + ".tsv"), encoding="utf-8").read().split("\n")
    if rows and rows[-1] == "":
        rows = rows[:-1]
    probs = []
    if rows[0] != "label\tsource\tsource_name\tnote":
        probs.append("header")
    rl = []
    for i, r in enumerate(rows[1:], 2):
        f = r.split("\t")
        if len(f) != 4:
            probs.append("line %d has %d fields" % (i, len(f)))
        if "PENDING" in r:
            probs.append("line %d PENDING" % i)
        rl.append(f[0])
    if rl != labs:
        probs.append("rows != labels (%d rows, %d labels); missing %s; extra %s" % (
            len(rl), len(labs), [x for x in labs if x not in rl][:5], [x for x in rl if x not in labs][:5]))
    print("%-28s %4d labels %4d rows %s" % (s, len(labs), len(rl), "; ".join(probs) if probs else "OK"))
    bad += bool(probs)
sys.exit(1 if bad else 0)
