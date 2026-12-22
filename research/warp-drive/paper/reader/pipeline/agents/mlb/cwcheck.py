#!/usr/bin/env python3
"""Check that crosswalk/NN.tsv has exactly one row per label defined in chapters/NN.md, in chapter order."""
import sys, os, re
sys.path.insert(0, ".")
import lint
names = sys.argv[1:]
for nm in names:
    ch = open(os.path.join("chapters", nm + ".md"), encoding="utf-8").read()
    labs = [k + ":" + v for k, v in lint.DEF_RX.findall(ch)]
    rows = open(os.path.join("crosswalk", nm + ".tsv"), encoding="utf-8").read().rstrip("\n").split("\n")
    assert rows[0].split("\t")[0] == "label", rows[0]
    bad_nf = [i + 1 for i, r in enumerate(rows) if len(r.split("\t")) != 4]
    cw = [r.split("\t")[0] for r in rows[1:]]
    status = "OK" if cw == labs else "MISMATCH"
    print("%s: %d labels, %d rows, fields!=4 at %s, %s" % (nm, len(labs), len(cw), bad_nf, status))
    if cw != labs:
        for i, (a, b) in enumerate(zip(labs, cw)):
            if a != b:
                print("  first difference at index %d: chapter %s, crosswalk %s" % (i, a, b)); break
        print("  only in chapter:", [x for x in labs if x not in cw][:20])
        print("  only in crosswalk:", [x for x in cw if x not in labs][:20])
