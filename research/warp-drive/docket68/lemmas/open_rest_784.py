#!/usr/bin/env python3
"""open_rest_784.py -- item 784, lot REST.  The page is OPEN-REST-784.md, the table OPEN-REST-784.tsv.

  exact (sympy, fractions): R1 a warped strip is empty bulk; R2 any number of planes side by side stand still, each with
  its share of one whole push; R3 a plane touches two others at the most.  computed: R4 how far a neighbour's gravity
  can differ from ours, and how far off one with half of ours would lie.  counted: R5 the rulings' table, up to 785.
  checked against the record's text: R6 every word of M's quoted on the page and in the table; R7 the files.
  read: the sizes (a, l) and the farthest planes a README's energy can draw (PULL-775 5, WIDTH-781 1).
  assumed: Einstein's law in five dimensions, thin planes that are flat and at rest, one direction of depth, and the
  same bulk as ours outside the row of planes, so that their pushes add up to our one whole push.
Run: python3 open_rest_784.py [--selftest | --mutants]      (a few seconds; sympy)
"""
import csv
import math
import re
import sys
from fractions import Fraction as F
from pathlib import Path

import sympy as sp
from lightline import unlit  # the line of item 1033 at the head of a page is not counted

HERE = Path(__file__).resolve().parent
ELL, A0, FAR = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16), (1000, 8500)          # metres, metres, radii (READ)
LOT = ["A02", "A03", "A04"] + ["B%d" % k for k in list(range(66, 78)) + [79, 80, 81, 82]]
VERDICTS = ("ANSWERED", "NARROWED", "AS IT STOOD", "REOPENED", "RULED ALREADY", "M'S", "FELL AWAY", "WRONG AS WORDED",
            "OPEN (NEW)")
# rulings since the table of 761, by the board's readings where there are any (my own sorting, one hand)
SINCE = {"767 (1)": "DEFINITION", "769": "POSSIBLE", "770 (1)": "NOT DERIVED", "770 (2)": "DEFINITION",
         "770 (3)": "FOLLOWS", "771, 785 (1)": "FOLLOWS", "772 (1)": "AGAINST", "772 (2)": "POSSIBLE",
         "773": "FOLLOWS IF", "775 (1)": "POSSIBLE", "776": "POSSIBLE", "781 (2)": "FOLLOWS", "785 (2)": "FOLLOWS",
         "785 (3)": "POSSIBLE"}


def record():
    """the record's folder, found by looking upward, or in the checkout beside the scratch folder"""
    for p in [*HERE.parents, Path.cwd(), *Path.cwd().parents, *Path("/home").glob("*/*/research/warp-drive/docket68")]:
        for q in (p, p / "research/warp-drive/docket68"):
            if (q / "M-RULINGS-2026-10-03.md").exists():
                return q
    raise SystemExit("the record isn't found")


def r1(mut=False):
    """ds2 = e^(2sy)(-dt2 + dx2) + dy2: Einstein's tensor is 6 s^2 g, so the strip is empty bulk of constant -6 s^2"""
    X = sp.symbols("t x1 x2 x3 y"); s = sp.symbols("s", real=True); y = X[4]
    f = sp.exp(2 * s * y); g = sp.diag(-f, f, f, f, 1 if not mut else f); gi = g.inv(); n = range(5)
    G = [[[sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d])) for d in n) / 2
           for c in n] for b in n] for a in n]
    ric = sp.Matrix(5, 5, lambda b, c: sum(sp.diff(G[a][b][c], X[a]) - sp.diff(G[a][b][a], X[c]) + sum(
        G[a][a][d] * G[d][b][c] - G[a][c][d] * G[d][b][a] for d in n) for a in n))
    R = sum(gi[a, b] * ric[a, b] for a in n for b in n)
    ein = (ric - g * R / 2).applyfunc(sp.simplify)
    ok = (ein - 6 * s ** 2 * g).applyfunc(sp.simplify) == sp.zeros(5, 5)
    return ok, "a strip whose lengths grow as e^(sy) is empty bulk with a constant of -6 s^2, whatever its depth"


def slopes(push):
    """the stretch's slope in each stretch of bulk, in 1/l, from outside to outside; push in whole pushes"""
    s = [F(1)]
    for p in push:
        s.append(s[-1] - 2 * p)
    return s


def r2(mut=False):
    """any number of planes stand still at any gaps, if the pushes add up to one whole push; the strips' constants"""
    like = {n: slopes([F(1, n if not mut else n + 1)] * n) for n in range(1, 9)}
    ends = all(s[-1] == -1 for s in like.values())                              # the far bulk is ours again
    two, three = like[2][1] ** 2, [v ** 2 for v in like[3][1:-1]]
    odd = [(F(k, 10), slopes([F(k, 10), 1 - F(k, 10)])[1]) for k in range(1, 10)]
    ok = ends and two == 0 and three == [F(1, 9)] * 2 and all(v == 1 - 2 * p for p, v in odd)
    return ok, "2 like planes: strip not bent; 3: strips' constant 1/9 of ours; pushes p and 1 - p: (1 - 2p)^2"


def r3(mut=False):
    """a tube from plane i to plane k has every plane between them in its way; so direct ends are next in the row"""
    row = range(9)
    way = lambda i, k: [j for j in row if min(i, k) < j < max(i, k)] if not mut else []
    direct = {i: [k for k in row if k != i and not way(i, k)] for i in row}
    most = max(len(v) for v in direct.values())
    hops = {k: 1 + len(way(0, k)) for k in row if k}
    ok = most == 2 and all(hops[k] == k for k in hops)
    return ok, "at the most %d direct ends; the k-th place takes k corridors" % most


def r4(mut=False):
    """the slope is never over 1/l, so strengths of gravity (stretch squared) differ by e^(2D/l) at the most"""
    gap = 5.5 if not mut else 5.5e7                                          # radii between planes at rest (WIDTH-781)
    off = [math.expm1(2 * gap * a / l) for a, l in zip(A0, ELL)]
    half = [math.log(2) / 2 * l / a for a, l in zip(A0, ELL)]                # radii, for one with half our gravity
    over = [h / f for h, f in zip(half, FAR)]
    ok = all(o < 2e-7 for o in off) and all(v > 1e3 for v in over)
    return ok, "a neighbour's gravity differs from ours by %.1e, %.1e at the most; half of ours needs %.1e, %.1e " \
        "radii, %.0e, %.0e times farther than planes can be drawn from" % (*off, *half, *over)


def r5(mut=False):
    """the table of 761 counted again, 336 moved by 785 (2), and what came since"""
    rows = list(csv.DictReader((record() / "OPEN-CELLS-RULINGS-761.tsv").open(), delimiter="\t"))
    c = {}
    for r in rows:
        v = r["verdict"] if r["items"] != "336" or mut else "TAKEN BACK"
        c[v] = c.get(v, 0) + 1
    for v in SINCE.values():
        c[v] = c.get(v, 0) + 1
    want = {"FOLLOWS": 13, "FOLLOWS IF": 21, "POSSIBLE": 13, "NOT DERIVED": 11, "AGAINST": 6, "DEFINITION": 8,
            "TAKEN BACK": 5}
    return len(rows) == 63 and c == want, "63 rows then, %d now: %s" % (sum(c.values()), ", ".join(
        "%s %d" % (k.lower(), c[k]) for k in want))


def flat(s):
    return re.sub(r"\s+", " ", s)


def r6(mut=False):
    """each quotation written as NNN: "words" on the page or in the table stands in that item of the rulings file"""
    text = (record() / "M-RULINGS-2026-10-03.md").read_text()
    part = {m[1]: flat(m[0]) for m in re.finditer(r"(?ms)^(\d+)\. .*?(?=^\d+\. |\Z)", text)}
    page = "".join(unlit((record() / f).read_text()) for f in ("OPEN-REST-784.md", "OPEN-REST-784.tsv"))
    page = flat(page.replace("“", '"').replace("”", '"').replace("’", "'"))
    q = re.findall(r'(\d{2,3})(?: \(\d\))?: "([^"]+)"', page) + ([("693", "always the same one")] if mut else [])
    bad = [x for x in q if x[1] not in part.get(x[0], "")]
    return len(q) > 15 and not bad, "%d quotations of M's looked up, %d not found%s" % (len(q), len(bad), bad[:3] or "")


def r7(mut=False):
    """the files: every item once, known verdicts, a question only where it is M's, the page within its size"""
    rows = list(csv.reader((record() / "OPEN-REST-784.tsv").open(), delimiter="\t", quoting=csv.QUOTE_NONE))
    md = unlit((record() / "OPEN-REST-784.md").read_text()).splitlines()
    ids = [r[0] for r in rows[1:]]
    ok = all(len(r) == 6 for r in rows) and [i for i in ids if i[0] != "N"] == LOT and len(ids) == len(set(ids))
    ok &= all(r[1] in VERDICTS and (bool(r[5]) == (r[1] == "M'S")) for r in rows[1:])
    ok &= len(md) <= (100 if not mut else 20) and max(map(len, md)) <= 121
    return ok, "%d rows, %d lines, the longest %d" % (len(ids), len(md), max(map(len, md)))


CHECKS = [r1, r2, r3, r4, r5, r6, r7]


def main():
    mut = "--mutants" in sys.argv
    good = 0
    for c in CHECKS:
        ok, say = c(mut)
        good += ok != mut
        word = ("caught" if not ok else "MISSED") if mut else ("ok" if ok else "FAIL")
        print("%s %s  %s" % (word, c.__name__.upper(), say))
    print("%d of %d %s" % (good, len(CHECKS), "mutants caught" if mut else "checks pass"))
    sys.exit(good != len(CHECKS))


if __name__ == "__main__":
    main()
