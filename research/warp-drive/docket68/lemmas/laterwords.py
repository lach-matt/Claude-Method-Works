#!/usr/bin/env python3
"""laterwords.py -- do a change's new words still stand, or did a later item (1040, 1041, 1066, 1071) change the longer passage they lie in?
stands(file, new): True if the new words stand in the file, or if they lie in the old text of a change carried then, and that
change's own new text stands there.  Older checks of carried words ask here.  --selftest: three checks, one of them a false text."""
import csv
import os
import sys

D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LISTS = ("CHECK-DEFINITION-1035.tsv", "CHECK-LAW-1031.tsv", "CHECK-FARADAY-1038.tsv", "WORDS-1040.tsv", "WORDS-1066.tsv", "WORDS-1071.tsv")
flat = lambda s: " ".join(s.replace("⏎", "\n").replace("⇥", "\t").replace("\n> ", "\n").split())


def later():
    out = []
    for f in LISTS:
        with open(os.path.join(D, f), encoding="utf8") as q:
            out += [(flat(r[2]), flat(r[3])) for r in csv.reader(q, delimiter="\t", quoting=csv.QUOTE_NONE) if r[-1] in ("carried (1040)", "carried (1041)", "carried (1066)", "carried (1071)")]
    return out


def stands(name, new):
    with open(os.path.join(D, name), encoding="utf8") as q:
        t = flat(q.read())
    w = flat(new)
    for _ in range(3):                                                  # a passage may have been changed more than once
        if w in t:
            return True
        w = next((now for old, now in later() if w in old and now != w), next((w.replace(old, now) for old, now in later() if old in w and now not in w), w))
    return w in t


if __name__ == "__main__" and "--selftest" in sys.argv:
    ok = [stands("PREMISES-998.tsv", "the flash brings none (1005)"), stands("PREMISES-998.tsv", "something at n that builds from a list"),
          not stands("PREMISES-998.tsv", "the light brings none (1005)")]
    print("%d of 3 hold" % sum(ok))
    sys.exit(0 if all(ok) else 1)
