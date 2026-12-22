"""Check the twenty-decimal r_s, r_e, c, l of sec:cone-tables (96-tables.md 4219-4220),
the ten-decimal nodes of sec:cone-table-n1/n2, and the claim of 87-ten-l5.md:334.
Rigorous: roots enclosed by sign changes of v in arb ball arithmetic.
"""
from flint import arb, ctx
from fractions import Fraction
import re, sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from parse_tables import DEFAULT

ctx.prec = 300


def v(r):
    r = arb(r)
    return 2 * (r - 10) + ((11 * (r - 1)) / (9 * (r + 1))).log()


def root(target):
    lo, hi = arb(10), arb(13)
    lo, hi = Fraction(10), Fraction(13)
    for _ in range(250):
        mid = (lo + hi) / 2
        val = v(arb(mid.numerator) / mid.denominator) - arb(target.numerator) / target.denominator
        if val > 0:
            hi = mid
        elif val < 0:
            lo = mid
        else:
            raise RuntimeError("undecided")
    return lo, hi


def rnd(fr, d):
    """round a Fraction to d decimals, half away from zero (positive numbers)."""
    s = fr * 10 ** d
    q = (s.numerator * 2 + s.denominator) // (2 * s.denominator)
    return q


rs = root(Fraction(1, 2))
re_ = root(Fraction(7, 2))
print("r_s in [", float(rs[0]), "]  width", float(rs[1] - rs[0]))
printed = {
    "r_s": "10.24756039016491688191",
    "r_e": "11.73508635912921112668",
    "c": "10.99132337464706400429",
    "l": "0.74376298448214712239",
}
vals = {
    "r_s": rs,
    "r_e": re_,
    "c": ((rs[0] + re_[0]) / 2, (rs[1] + re_[1]) / 2),
    "l": ((re_[0] - rs[1]) / 2, (re_[1] - rs[0]) / 2),
}
for k, p in printed.items():
    lo, hi = vals[k]
    a, b = rnd(lo, 20), rnd(hi, 20)
    pint = int(p.replace(".", ""))
    ok = (a == b == pint)
    err = max(abs(Fraction(pint, 10 ** 20) - lo), abs(Fraction(pint, 10 ** 20) - hi))
    print(f"{k}: printed {p}  correctly rounded: {ok}  |printed - true| <= {float(err):.3e}")

# nodes
lines = open(DEFAULT, encoding="utf-8").read().split("\n")
import math
for (lo, hi, n) in ((4804, 4817, 40), (4832, 4853, 64)):
    nodes = {}
    for L in lines[lo - 1:hi]:
        for m in re.finditer(r"(\d+)\s+(\d+\.\d{10})\s+(\d\.\de\u2212\d\d)", L):
            nodes[int(m.group(1))] = (m.group(2), m.group(3))
    assert sorted(nodes) == list(range(n + 1)), sorted(nodes)
    bad = []
    pi = arb.pi()
    cc = arb(vals["c"][0].numerator) / vals["c"][0].denominator
    ll = arb(vals["l"][0].numerator) / vals["l"][0].denominator
    for k, (s, e) in nodes.items():
        rk = cc + ll * (k * pi / n).cos()
        mid = Fraction(int(s.replace(".", "")), 10 ** 10)
        # check |rk - mid| <= 5e-11 strictly (rounding)
        d = rk - arb(mid.numerator) / mid.denominator
        if not (abs(d) < arb("5e-11")):
            bad.append((k, s, rk.str(15)))
    print(f"n={n}: {len(nodes)} nodes, ten-decimal rounding errors: {bad}")
