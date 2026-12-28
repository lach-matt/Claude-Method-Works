#!/usr/bin/env python3
"""ell_joint_890.py -- item 890: the roads to l laid over one another, each root once (ELL-JOINT-890.md).

  j1  every number of the page's table stands in the checked page that it is taken from
  j2  which stretch of l is left if all the "ifs" held but one, and which "ifs" can't both hold
  j3  computed: how often would the four marks near 10 nm fall together by chance?
  j4  the page's own form: length of lines, words of the last part
[--selftest | --mutants]   standard library only; about 3 s"""
import math
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.join(HERE, "..")
MUT = ""
FOOT, TOP = 0.667e-9, 10.607e-6
# name, root, low, high (metres; None: open), page, words that must stand there
ROADS = [
    ("gravity close by, 68", "A", None, 10.607e-6, "CHECK-ELL-A-890.md", "14.6 stands"),
    ("separate field's pull", "A", None, 24e-6, "CHECK-ELL-A-890.md", "under 24 μm (68), 28 (95)"),
    ("faded neutrino", "I", None, 0.64e-9, "CHECK-ELL-B-890.md", "0.46 to 0.64"),
    ("the count's light", "M", 0.74e-9, None, "CHECK-ELL-A-890.md", "over 0.74"),
    ("weights as depths, jets", "C", None, 45e-9, "CHECK-ELL-B-890.md", "10 to 45 nm"),
    ("weights as depths, kaons", "C", None, 7e-9, "CHECK-ELL-B-890.md", "2 to 7 nm"),
    ("electron's moment", "C", None, 0.5e-6, "CHECK-ELL-B-890.md", "39 TeV, 0.5 μm"),
    ("old holes, dark matter", "H", None, 11e-6, "CHECK-OLDHOLES-887.md", "0.05 to 11"),
    ("light field, six copies", "E", None, 10e-6, "CHECK-ELL-B-890.md", "6 to 10"),
    ("dark energy, step", "S", 12e-9, 26e-9, "ELL-SKY-890.md", "12 to 26 nm"),
    ("hum of walls", "S", 2e-9, 43e-9, "ELL-SKY-890.md", "2 to 43"),
    ("extreme ultraviolet", "J", 10e-9, 121e-9, "CHECK-ELL-A-890.md", "10 to 121"),
    ("copy made of E", "G", 9.8e-9, 31e-9, "ELL-INDEX-890.md", "9.8 nm"),
    ("850 as our skin", "R", None, 3e-9, "CHECK-ELL-B-890.md", "between 0.2"),
]


def flat(p):
    return " ".join(open(p, encoding="utf-8").read().split())


def j1():
    bad = [r[0] for r in ROADS if (r[5] if MUT != "j1" else "never there") not in flat(os.path.join(D68, r[4]))]
    return not bad, "%d numbers found in their pages%s" % (len(ROADS), "; missing: " + ", ".join(bad) if bad else "")


def j2():
    r = {x[0]: x for x in ROADS}
    floor = r["the count's light"][2]
    clash = [n for n, x in r.items() if x[3] is not None and x[3] < floor]
    left = (floor, min(x[3] for n, x in r.items() if x[3] and x[0] not in clash and x[1] in "ACHE" and "kaons" not in n))
    ok = clash == ["faded neutrino"] and abs(left[1] / 45e-9 - 1) < .01
    if MUT == "j2":
        ok = clash == []
    return ok, "clash with the floor of 0.74 nm: %s; left without it %.2f to %.0f nm" % (clash, left[0] * 1e9, left[1] * 1e9)


def j3():
    """three independent marks (strength one: 12 to 26 nm; ultraviolet; the copy's energy) thrown at random in the window,
    each with its own width in powers of ten: how often is there one l that all three allow?"""
    width = [math.log10(26 / 12), math.log10(12.1), math.log10(31 / 9.8)]
    lo, hi = math.log10(FOOT), math.log10(TOP)
    rnd = random.Random(890)
    n = hit = 0
    for _ in range(200000):
        a = [rnd.uniform(lo - w, hi) for w in width]            # each touches the window
        n += 1
        hit += max(a) < min(x + w for x, w in zip(a, width))
    p = hit / n
    return (.03 < p < .05) if MUT != "j3" else p < .01, "three marks share one l by chance in %.0f of 100" % (100 * p)


def j4():
    t = open(os.path.join(D68, "ELL-JOINT-890.md"), encoding="utf-8").read()
    long = [i for i, s in enumerate(t.split("\n"), 1) if len(s) > (121 if MUT != "j4" else 20) and not s.startswith("|")]
    words = len(re.split(r"\*\*For M, in plain words\.\*\*", t)[-1].split())
    return not long and words <= 170, "long lines %s, last part %d words" % (long, words)


ALL = [j1, j2, j3, j4]


def main():
    global MUT
    if "--mutants" in sys.argv:
        got = 0
        for f in ALL:
            MUT = f.__name__
            c = not f()[0]
            got += c
            print(MUT, "caught" if c else "MISSED")
        print("%d of %d caught" % (got, len(ALL)))
        return got != len(ALL)
    good = 0
    for f in ALL:
        ok, s = f()
        good += ok
        print("ok  " if ok else "FAIL", f.__name__, s)
    print("%d of %d" % (good, len(ALL)))
    return good != len(ALL)


if __name__ == "__main__":
    sys.exit(main())
