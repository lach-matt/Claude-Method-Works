"""Recompute sec:cone-table-jumps and sec:cone-table-constants from the printed coefficients,
in exact rationals and arb balls (r_s, l enclosed rigorously).
Also checks R-bar of lem:cone-ellipse (iv) (87-ten-l5.md:297-299).
"""
import os, sys, re
from fractions import Fraction
from flint import arb, ctx
sys.path.insert(0, os.path.dirname(__file__))
from parse_tables import load, coeffs, dec, DEFAULT

ctx.prec = 300


def v(r):
    return 2 * (r - 10) + ((11 * (r - 1)) / (9 * (r + 1))).log()


def root(target):
    lo, hi = Fraction(10), Fraction(13)
    for _ in range(260):
        mid = (lo + hi) / 2
        val = v(arb(mid.numerator) / mid.denominator) - arb(target.numerator) / target.denominator
        if val > 0:
            hi = mid
        elif val < 0:
            lo = mid
        else:
            raise RuntimeError
    return arb(lo.numerator) / lo.denominator, arb(hi.numerator) / hi.denominator


def ball(lo, hi):
    return arb.union(lo, hi) if hasattr(arb, "union") else lo.union(hi)


rs_lo, rs_hi = root(Fraction(1, 2))
re_lo, re_hi = root(Fraction(7, 2))
RS = rs_lo.union(rs_hi)
RE = re_lo.union(re_hi)
ELL = (RE - RS) / 2


def af(q):
    return arb(q.numerator) / q.denominator


def sig_round(x, d):
    """round arb x (narrow) to d significant digits; return string mantissa e exp or None if undecided."""
    import math
    m = x.mid()
    f = float(m)
    if f == 0:
        return None
    e = math.floor(math.log10(abs(f)))
    scale = arb(10) ** (d - 1 - e)
    y = x * scale
    # nearest integer
    lo = (y - arb("0.5")).ceil() if False else None
    yl = float((y).mid())
    q = round(yl)
    # verify q is the correct rounding: |y - q| < 0.5
    if not (abs(y - q) < arb("0.5")):
        return None
    if abs(q) == 10 ** d:  # rounding carried
        q //= 10
        e += 1
    return q, e


T = load()
lines = T["lines"]
lo = T["lo"]


def printed_rows(tag_lines, prefix):
    vals = {}
    for L in tag_lines:
        m = re.match(r"^\s+" + prefix + r"\s+(\d+)\s+(.*)$", L)
        if m:
            j0 = int(m.group(1))
            for d, tk in enumerate(m.group(2).split()):
                vals[j0 + d] = tk
    return vals


def seg(a, b):
    return lines[a - lo:b - lo + 1]


jsegs = {"c1": (seg(4774, 4783), 4773), "c2": (seg(4786, 4795), 4785)}
for key, N in (("c1", 40), ("c2", 64)):
    C = coeffs(T["raw"], key)
    ds = []
    de = []
    for j in range(29):
        s_ = Fraction(0)
        e_ = Fraction(0)
        for i in range(N + 1):
            w = Fraction(i * i * (i * i - 1), 3)
            s_ += (-1) ** i * w * C[(i, j)]
            e_ += w * C[(i, j)]
        ds.append(af(s_) / ELL ** 2)
        de.append(af(e_) / ELL ** 2)
    rows, sumline = jsegs[key]
    ps = printed_rows(rows, "δ\\^s")
    pe = printed_rows(rows, "δ\\^e")
    mism = []
    for name, comp, pr in (("s", ds, ps), ("e", de, pe)):
        assert sorted(pr) == list(range(29)), (name, sorted(pr))
        for j in range(29):
            r = sig_round(comp[j], 4)
            pv = dec(pr[j])
            # compare: printed rounded to 4 sig digits
            if r is None:
                mism.append((name, j, "undecided", comp[j].str(10)))
                continue
            q, e = r
            if Fraction(q) * Fraction(10) ** (e - 3) != pv:
                mism.append((name, j, pr[j], comp[j].str(8)))
    sums = [sum((abs(x) for x in ds), arb(0)), sum((abs(x) for x in de), arb(0))]
    L = lines[sumline - lo]
    bnds = re.findall(r"≤\s*(\d\.\d+e\u2212\d\d)", L)
    print(f"{key}: jump table mismatches: {mism}")
    for nm, sm, b, pr in zip(("s", "e"), sums, bnds, (ps, pe)):
        bp = dec(b)
        printed_sum = sum(abs(dec(pr[j])) for j in range(29))
        half = sum(Fraction(5, 10 ** 4) * Fraction(10) ** (int(re.search(r"e(.)(\d\d)", pr[j].replace("\u2212", "-")).group(2)) * (-1 if "\u2212" in pr[j].split("e")[1] else 1)) for j in range(29))
        print(f"   sum|δ^{nm}| = {sm.str(6)}  printed bound {b}  holds: {sm < af(bp)};"
              f"  printed moduli + 29 half-units = {float(printed_sum + half):.6e} <= bound: {printed_sum + half <= bp}")
    # constants
    rho = Fraction(2) if key == "c1" else Fraction(3, 2)
    S1 = sum(abs(C[(i, j)]) * rho ** i for i in range(N + 1) for j in range(29))
    a = []
    b = []
    for j in range(29):
        sa = sum((-1) ** i * C[(i, j)] for i in range(N + 1))
        sb = sum((1 if (i - 1) % 2 == 0 else -1) * i * i * C[(i, j)] for i in range(N + 1))
        aj = (RS if j == 0 else arb(0)) - af(sa)
        bj = (arb(1) if j == 0 else arb(0)) - af(sb) / ELL
        a.append(aj)
        b.append(bj)
    SA = sum((abs(x) for x in a), arb(0))
    SB = sum((abs(x) for x in b), arb(0))
    print(f"   sum|C|rho^i = {float(S1):.9f} ; sum|a_j| = {SA.str(5)} ; sum|b_j| = {SB.str(5)}")
    print(f"   a_0 = {a[0].str(5)}, b_0 = {b[0].str(5)}")
    rhoa = af(rho)
    Rbar = af(S1) + SA + SB * (ELL * (rhoa + 1 / rhoa) / 2 + ELL)
    print(f"   R-bar computed = {Rbar.str(12)}")
