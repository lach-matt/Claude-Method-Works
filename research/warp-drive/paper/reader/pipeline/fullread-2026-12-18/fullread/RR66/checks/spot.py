"""Spot check of the preamble's statement (96-tables.md lines 4877-4878) that at the points of G and on the boxes of the
second kind the printed integers are the smallest with their property; also the five intervals of f_ll and the widths
w_pq at the points evaluated. Rules: box.py's evaluate (endpoint intervals, 200 bits), J^F_gamma of lem:tl5-centre.

Run after check_lambda.py: nice -n 19 python3 spot.py
"""
import math, re
from fractions import Fraction as Fr
import numpy as np
from mpmath import iv, mpf, mp
import core, parse, box

iv.prec = 200; mp.prec = 200
D = core.load(7)
lam = core.lambdas(D)
I, lo, hi = box.I, box.lo, box.hi
L = parse.lines()
AB = ('ll', 'ln', 'nn', 'lx', 'nx', 'xx', '11', '22')

# ---------------- the grid G
PI32 = iv.pi / 32
d = [(1 - iv.cos(PI32)) * iv.mpf(3) ** k / iv.mpf(2) ** k for k in range(10)] + [iv.mpf(1) / 4]


def xr(r):
    if r < 10:
        return -1 + (d[r] + d[r + 1]) / 2
    if r < 18:
        return Fr(-3, 4) + Fr((2 * (r - 10) + 1) * 3, 32)
    k = 27 - r
    return 1 - (d[k + 1] + d[k]) / 2


def tp(p):
    return Fr(2 * p - 23, 24)


def T_iv(x, n):
    x = I(x) if isinstance(x, Fr) else x
    T = [iv.mpf(1), x]
    for _ in range(2, n + 1):
        T.append(2 * x * T[-1] - T[-2])
    return T[:n + 1]


def centre_iv(kind, c, gammas):
    """Intervals F~_gamma(c) and r_gamma(c) for points c with possibly irrational coordinates (iv)."""
    Ts = [T_iv(c[0], 24), T_iv(c[1], 30), T_iv(c[2], 15)]
    out = {}
    for F in core.FIELDS:
        for g in gammas:
            A = D[(kind, F)][g]
            s = iv.mpf(0)
            for i in range(25):
                si = iv.mpf(0)
                for j in range(31):
                    sk = iv.mpf(0)
                    row = A[i, j]
                    for k in range(16):
                        if row[k]:
                            sk += int(row[k]) * Ts[2][k]
                    si += sk * Ts[1][j]
                s += si * Ts[0][i]
            out[(F, g)] = s * iv.mpf(10) ** -18 / core.fact(g)
    rad = {}
    for g in gammas:
        p = iv.mpf(1)
        for dd in range(3):
            o = core.ones(core.NS[dd], g[dd])
            p *= sum((o[l] * abs(Ts[dd][l]) for l in range(core.NS[dd] + 1)), iv.mpf(0))
        rad[g] = I(core.EPS0) * p / core.fact(g)
    return out, rad


g2 = core.multis(0, 2)
Z = iv.mpf(0)


def point(kind, c):
    Fc, rad = centre_iv(kind, c, g2)
    def coef(F, g):
        if sum(g) > 2:
            return Z      # order-0 coefficients of the results do not use these
        v = Fc[(F, g)]; r = rad[g]
        return iv.mpf([lo(v - r), hi(v + r)])
    c2 = I(c[2]) if isinstance(c[2], Fr) else c[2]
    Q = box.evaluate(coef, c2, I(c[0]))
    return {ab: Q['f_' + ab].c[0] for ab in AB}, lo(coef('R', (0, 0, 0)))


def points_table(kind):
    hdr = '*First kind (u = 10⁻⁵).*' if kind == 1 else '*Second kind (u = 10⁻⁷).*'
    i0 = next(i for i in range(12474, 13689) if L[i - 1].strip() == hdr)
    rows = {}
    for i in range(i0 + 1, i0 + 600):
        m = re.match(r'^\s*(\d+)\s+(\d+):\s+(.*)$', L[i - 1])
        if m:
            rows[(int(m.group(1)), int(m.group(2)))] = [int(t) for t in m.group(3).split()]
        if len(rows) == 576:
            break
    return rows


def widths():
    i0 = next(i for i in range(12474, 13689) if L[i - 1].startswith('*Widths.*'))
    w = {}
    for i in range(i0, i0 + 40):
        m = re.match(r'^\s*(\d+):\s+(.*)$', L[i - 1])
        if m:
            w[int(m.group(1))] = [int(t) for t in m.group(2).split()]
    return w


PT = {1: points_table(1), 2: points_table(2)}
W = widths()
U = {1: mpf(10) ** -5, 2: mpf(10) ** -7}
sel = [(1, 0, 23, 10), (1, 0, 23, 9), (1, 0, 23, 8), (1, 6, 17, 17), (1, 0, 23, 23), (1, 0, 22, 10), (1, 11, 5, 14),
       (1, 23, 0, 0), (2, 0, 23, 6), (2, 0, 23, 10), (2, 23, 23, 6), (2, 0, 0, 7), (2, 12, 12, 3), (2, 23, 0, 2),
       (2, 5, 19, 25)]
print('points of G: kind (p, q, r): printed v, smallest v by the rules, max width / 1e-9 vs w_pq, R lower end')
for kind, p, q, r in sel:
    c = (tp(p), tp(q), xr(r))
    f, Rlo = point(kind, c)
    mx = max(max(abs(lo(v)), abs(hi(v))) for v in f.values())
    vmin = int(mp.ceil(mx / U[kind]))
    wid = max(hi(v) - lo(v) for v in f.values())
    printed = PT[kind][(p, q)][r]
    print('  kind %d (%2d, %2d, %2d): printed %3d smallest %3d %s | width %.2f (w_pq %d) | J^R_0 >= %.5f' % (
        kind, p, q, r, printed, vmin, 'OK' if printed == vmin else 'DIFF', float(wid * 10 ** 9), W[p][q],
        float(Rlo)))
    if (kind, p, q, r) in ((1, 0, 23, 10), (1, 0, 23, 9), (1, 0, 23, 8), (1, 6, 17, 17), (2, 0, 23, 6)):
        fl = f['ll']
        other = max(max(abs(lo(f[ab])), abs(hi(f[ab]))) for ab in AB if ab != 'll')
        print('        f_ll in [%s, %s]; other seven max %s' % (mp.nstr(lo(fl), 9), mp.nstr(hi(fl), 9),
                                                            mp.nstr(other, 4)))
