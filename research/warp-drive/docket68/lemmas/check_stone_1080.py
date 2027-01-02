#!/usr/bin/env python3
"""check_stone_1080.py -- second reader of STONE-1080 (item 1080). Own sums; the record's programs are only asked.
k01 to k06 own sums, k07 the table of joins (table_998), k08 the record's lines (chainrun_1043), k09 the old texts.
Run: --selftest | --mutants"""
import csv
import os
import sys
from math import log, log2, pi

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.environ.get("DOCKET68", "/home/user/Claude-Method-Works/research/warp-drive/docket68")
sys.path.insert(0, os.path.join(D, "lemmas"))
HB, C, G, EV, NA = 1.054571817e-34, 299792458.0, 6.6743e-11, 1.602176634e-19, 6.02214076e23
ELL, BODY = (0.667e-9, 10.607e-6), 1.4e28
BAD = set()


def near(a, b, t=.02): return abs(a / b - 1) < t


def hole(N, i):
    """five directions: face 2 pi^2 r^3, weight 3 pi c^2 r^2 over 8 G ell"""
    r = (2 * N * log(2) * G * HB / C**3 * ELL[i] / pi**2) ** (1 / (3 if "power" not in BAD else 2.9))
    return r, 3 * pi * C**4 * r * r / (8 * G * ELL[i]), HB * C / (2 * pi * r) / EV / 1e9


def k01():
    """E goes as N to the two thirds, not as the root"""
    a = [hole(BODY, 0)[1] / hole(N, 0)[1] for N in (1e17, 1e21)]
    return near(a[0], 2.7e7) and near(a[1], 5.8e4) and not near(a[1], (BODY / 1e21) ** .5), "%.3g; %.3g" % tuple(a)


def k02():
    """width, weight, warmth at 1e17 and 1e21 bits, as the page prints them"""
    w = {(1e17, 0): (1.35e-21, 3.9e11, 23300), (1e17, 1): (3.4e-20, 1.54e10, 927), (1e21, 0): (2.9e-20, 1.8e14, 1080),
         (1e21, 1): (7.3e-19, 7.2e12, 43)}
    return all(near(x, y) for k, v in w.items() for x, y in zip(hole(*k), v)), "eight pairs held"


def k03():
    """N at which the hole is as narrow as our plane is measured thin"""
    a = [BODY * (4e-20 / hole(BODY, i)[0]) ** 3 for i in (0, 1)]
    return near(a[0], 2.62e21) and near(a[1], 1.64e17), "%.3g; %.3g" % tuple(a)


def k04():
    """1 mg of salt: share of foreign ions, of all ions, from which it has 1e17 bits; only a sodium's places are open"""
    n = 1e-6 / 0.05844 * NA; h = lambda q: -q * log2(q) - (1 - q) * log2(1 - q); lo, hi = 1e-7, .1
    for _ in range(80):
        m = (lo * hi) ** .5; lo, hi = (m, hi) if n * h(2 * m) < 1e17 else (lo, m)
    return 3.5e-4 < lo < 4.5e-4, "%.2g of all ions" % lo


def k05():
    """1 kg of silica glass by the model's 0.97 k, and by 5 J/(mol K) of heat kept (recalled)"""
    n = NA / .060084; a = n * .97 / log(2), n * 5 / 8.314 / log(2)
    return near(a[0], 1.4e25) and near(a[1], 8.7e24), "%.3g; %.3g" % a


def k06():
    """the field of the lines goes as lines over width squared; the weight of an end as its root"""
    k = (1e17 / BODY) ** (1 / 3); f = k / k**2 if "field" not in BAD else k ** -.5
    return near(log(f, 10), 3.7) and near(log(f**.5, 10), 1.86), "%.2f; %.2f" % (log(f, 10), log(f**.5, 10))


def k07():
    """line h1: flat on a face right over a gap, not beside one; NiO, FeO, TiC lie on h5's wall, MgO and salt don't"""
    import table_998 as T
    def walls(a, b, d, miss=None):
        Q = [(i, j, k) for i in range(4) for j in range(4) for k in range(3) if (i, j, k) != miss]
        try: T.string(T.at(" ".join(a if sum(c) % 2 == 0 else b for c in Q), [tuple(x * d for x in c) for c in Q]))
        except T.OnWall: return True
        return False
    gap = (2, 1, 1) if "gap" not in BAD else (0, 1, 1)
    yes = [walls("Na", "Cl", 2.82, gap),
           walls("Mg", "O", 2.106, gap), walls("Ni", "O", 2.09), walls("Fe", "O", 2.16),
           walls("Ti", "C", 2.16)]
    no = [walls("Na", "Cl", 2.82), walls("Mg", "O", 2.106),
          walls("Na", "Cl", 2.82, (0, 1, 1)), walls("Na", "Cl", 2.82, (0, 0, 1))]
    return all(yes) and not any(no), "%s; %s" % (yes, no)


def k08():
    """the record's own program: field and lines at 1e17 over 1.4e28 bits"""
    import chainrun_1043 as R
    a, b = R.s_lines(1e17, 0, "1e17"), R.s_lines(BODY, 0, "body"); c = R.s_lines(1e17, 1, "1e17")
    p = log(a["T"] / b["T"], 10), log(a["heavy"] / b["heavy"], 10)
    ok = near(p[0], 3.7) and near(p[1], 1.83) and (c["thick"], c["most"]) == (3, 3)
    return ok, "%.2f; %.2f; thick %d, most %d" % (
        *p, c["thick"], c["most"])


def k09():
    """each old text of the record stands once in its file now; a sentence that the maps' step has taken in is left to the map"""
    p = os.path.join(HERE, "..", "CHECK-STONE-1080.tsv"); n = 0; ok = True
    for r in csv.DictReader(open(p, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE):
        if r["old"] == "-" or r["kind"] in ("page", "no") or (r.get("became") or "").startswith(("carried at the maps", "said in other words")): continue
        t = open(os.path.join(D, r["file"]), encoding="utf-8").read(); n += 1
        if t.count(r["old"]) != 1: ok = False; print("not once:", r["n"], r["file"], t.count(r["old"]))
    return ok and n > 4, "%d texts" % n


TESTS = [k01, k02, k03, k04, k05, k06, k07, k08, k09]
if __name__ == "__main__":
    if "--mutants" in sys.argv:
        got = 0; M = (("power", k01), ("power", k02), ("power", k03), ("field", k06), ("gap", k07))
        for m, f in M:
            BAD.clear(); BAD.add(m); c = not f()[0]; got += c; print("caught" if c else "MISSED", m, f.__name__)
        print("%d of %d broken copies caught" % (got, len(M))); sys.exit(got != len(M))
    bad = 0
    for f in TESTS:
        ok, s = f(); bad += not ok; print("[%s] %s %s" % ("ok" if ok else "FAIL", f.__name__, s))
    print("selftest: %d/%d" % (len(TESTS) - bad, len(TESTS))); sys.exit(bad > 0)
