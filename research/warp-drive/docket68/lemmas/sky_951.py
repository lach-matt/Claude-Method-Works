#!/usr/bin/env python3
"""sky_951.py -- items 951 and 954: the least trembling in our real sky, and what loose things in the bulk weigh there.
sky_951.py [--selftest | --mutants | --words | --lean]      no argument: the numbers.   Own code (sympy, numpy).

One depth: ds2 = -n^2 dt^2 + b^2 dy^2 + a^2 dx^2, our plane at y = 0, sides alike, push sigma, kappa2 sigma/6 = 1/l.
q: what our plane sheds down each side, J/m2/s.  P: how hard what lies in the bulk presses on our plane, J/m3 of bulk.
READ: 1401.2026, gr-qc/9910076, hep-th/0206146, hep-ph/9912266, gr-qc/9704037, gr-qc/9305013, gr-qc/0407101,
2607.01226, 2607.28445, 2608.31136, 2609.22470, 2503.14738.  Pairs: 0.667 nm (an example); 10.607 um.
"""
import math
import os
import re
import subprocess
import sys
import tempfile
from fractions import Fraction as F

import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
HB, C, G = 1.054571817e-34, 299792458.0, 6.67430e-11               # CODATA 2022
LP2, MSUN, MPC = HB * G / C ** 3, 1.989e30, 3.0857e22
H0 = 68.17e3 / MPC                                                 # READ 2503.14738: 68.17(28), 0.3027(36)
OM, OR = 0.3027, 9.1e-5                                            # light and neutrinos: recalled
OL = 1 - OM - OR
ELL = (0.667e-9, 10.607e-6)
G8 = (3.7e-99, 9.4e-91)                                            # WAVE-SUMS-753, 3, walls 1.53 grains
GRAIN = tuple((HB * g / C ** 3) ** (1 / 6) for g in G8)            # the bulk's least length
RTOP, AS = 0.033, 2.1e-9                                           # r under 0.033: READ in CHASE-646; As: recalled
MUT = ""
Q = sp.Rational


def m(name):
    return MUT == name


def near(x, y, t=1e-9):
    return abs(x - y) <= t * max(abs(x), abs(y), 1e-300)


def pace(z=0.0):
    return H0 * math.sqrt(OM * (1 + z) ** 3 + OR * (1 + z) ** 4 + OL)


def crit():
    return 3 * H0 ** 2 * C ** 2 / (8 * math.pi * G)


# ------------------------------------------------------------------ bends of a shape with no cross terms
def bends(g, x):
    n = len(x)
    gi = [1 / v for v in g]
    d = [[sp.diff(g[a], x[b]) for b in range(n)] for a in range(n)]
    gam = [[[sp.S(0)] * n for _ in range(n)] for _ in range(n)]
    for a in range(n):
        for b in range(n):
            gam[a][a][b] = gam[a][b][a] = d[a][b] * gi[a] / 2
            if a != b:
                gam[a][b][b] = -d[b][a] * gi[a] / 2
    ric = sp.zeros(n, n)
    for a in range(n):
        for b in range(a, n):
            s = 0
            for c in range(n):
                s += sp.diff(gam[c][a][b], x[c]) - sp.diff(gam[c][a][c], x[b])
                for e in range(n):
                    s += gam[c][c][e] * gam[e][a][b] - gam[c][b][e] * gam[e][a][c]
            ric[a, b] = ric[b, a] = sp.simplify(s)
    r = sp.simplify(sum(gi[a] * ric[a, a] for a in range(n)))
    return gam, ric, r


def twice(g, x, gam, ric, r):
    """what (bend)^2 in the action adds: 2 R Rab - g R^2/2 - 2 DaDb R + 2 g box R"""
    n = len(x)
    dd = sp.zeros(n, n)
    for a in range(n):
        for b in range(n):
            dd[a, b] = sp.diff(r, x[a], x[b]) - sum(gam[c][a][b] * sp.diff(r, x[c]) for c in range(n))
    box = sum(dd[a, a] / g[a] for a in range(n))
    half = Q(1, 3) if m("half") else Q(1, 2)
    return sp.Matrix(n, n, lambda a, b: sp.simplify(2 * r * ric[a, b] - 2 * dd[a, b] + (
        g[a] * (2 * box - half * r ** 2) if a == b else 0)))


def spread(t, g, x, gam):
    """D^a T_ab of a symmetric T"""
    n = len(x)
    return [sp.simplify(sum((sp.diff(t[a, b], x[a]) - sum(gam[e][a][a] * t[e, b] + gam[e][a][b] * t[a, e] for e in
                                                          range(n))) / g[a] for a in range(n))) for b in range(n)]


def t01():
    """bend twice: kept by itself, not nought in a sky with matter, exactly nought wherever dark energy alone bends"""
    t, r, th, x1, x2, x3 = sp.symbols("t r th x1 x2 x3", positive=True)
    L, M, w = sp.symbols("L M w", positive=True)
    a = t ** Q(2, 3)
    g, x = [sp.S(-1), a ** 2, a ** 2, a ** 2], [t, x1, x2, x3]
    gam, ric, rr = bends(g, x)
    h = twice(g, x, gam, ric, rr)
    ok = all(v == 0 for v in spread(h, g, x, gam)) and h[0, 0] != 0
    f = 1 - 2 * M / r - L * r ** 2 / 3
    g, x = [-f, 1 / f, r ** 2, r ** 2 * sp.sin(th) ** 2], [t, r, th, x3]
    gam, ric, rr = bends(g, x)
    ok &= all(sp.simplify(ric[i, i] - L * g[i]) == 0 for i in range(4))
    ok &= all(v == 0 for v in twice(g, x, gam, ric, rr))
    # the tide squared, on a round shape: L = r^2 W^2, W = f'' - 2 f'/r + 2 (f - 1)/r^2
    W = sp.diff(f, r, 2) - 2 * sp.diff(f, r) / r + 2 * (f - 1) / r ** 2
    el = sp.diff(r ** 2 * W, r, 2) + sp.diff(2 * r * W, r) + 2 * W
    return ok and sp.simplify(el) == 0 and sp.simplify(W) != 0


def t02():
    """our plane's bend outward: K^2 = 16/l^2 + 4R/3 + 4 s^2/3, exact; s^2 = (kappa2/2)^2 x (matter's unlikeness)^2"""
    ok = True
    for seed in range(6):
        rng = np.random.default_rng(seed)
        l, k2, sg = rng.uniform(.5, 2), rng.uniform(.5, 2), rng.uniform(.5, 2)
        A = rng.normal(size=(4, 4))
        T = A + A.T
        tot = -sg * np.eye(4) + T                                  # push and matter, in a frame (Euclid's signs)
        K = -(k2 / 2) * (tot - np.eye(4) * np.trace(tot) / 3)
        R = np.trace(K) ** 2 - np.sum(K * K) - 12 / l ** 2         # Gauss's rule and his law across the plane
        un = T - np.eye(4) * np.trace(T) / 4
        s2 = (k2 / 2) ** 2 * np.sum(un * un)
        third = 5 / 3 if m("third") else 4 / 3
        ok &= near(np.trace(K) ** 2, 16 / l ** 2 + third * (R + s2))
    return ok


def runs(D, deg, first, open_, bent=True, N=6):
    """half the number before ln k^2 for a plain massless field inside a ball's skin, D ways, bend u = 1/l^2"""
    nu, e, r, u = sp.symbols("nu e r u", positive=True)
    n, s = D - 1, 1 if bent else 0
    rp = sp.sqrt(1 + s * u * r ** 2)

    def d(f):
        return sp.diff(f, r) * rp
    q2 = -Q(1, 4) / r ** 2 + s * Q(n * n, 4) * u
    S = [nu / r]
    for j in range(1, N):
        S.append(sp.simplify(((q2 if j == 2 else 0) - d(S[j - 1]) - sum(S[i] * S[j - i] for i in range(1, j))) / (
            2 * S[0])))
    even, odd = sum(S[j] * e ** j for j in range(0, N, 2)), sum(S[j] * e ** j for j in range(1, N, 2))
    B = -sp.log(even / S[0]) / 2
    if open_:
        B += sp.log((even + odd - Q(n, 2) * e * rp / r) / S[0])
    ser = sp.expand(sp.simplify(sp.expand(sp.series(B, e, 0, N).removeO())))
    P, c = sp.Poly(deg(nu), nu), 0
    for (p,), co in P.terms():
        c += co * sp.simplify(ser.coeff(e, p + 1) * nu ** (p + 1))
    reg = sum(co * sp.zeta(-p, first) for (p,), co in P.terms())
    return sp.expand(sp.simplify(-c + (Q(1, 2) if open_ else -Q(1, 2)) * reg) / 2), r, u


def t03():
    """how push and strength run with the size looked at: 27/128 and 9/64 a plain kind; five gravity kinds 135/128 and,
    counted as waves with two marks, -315/64"""
    ok = runs(3, lambda v: 2 * v, Q(1, 2), False, False)[0] == -Q(1, 48)      # known: a room of three with a skin
    ok &= runs(3, lambda v: 2 * v, Q(1, 2), True, False)[0] == Q(7, 48)
    for order, want in ((1, -F(27, 128)), (2, F(45, 128))):        # a flat plane by itself: ln K1 and ln K2, far out
        c, mu = [F(1)], 4 * order ** 2
        for j in range(1, 5):
            c.append(c[-1] * (mu - (2 * j - 1) ** 2) / (8 * j))
        ok &= c[4] - c[1] * c[3] - c[2] ** 2 / 2 + c[1] ** 2 * c[2] - c[1] ** 4 / 4 == want
    z, r, u = runs(5, lambda v: v ** 3 / 3 - v / 12, Q(3, 2), not m("shut"))
    w = sp.expand(6 * z / r ** 4)
    ok &= w.coeff(u, 2) == Q(27, 128) and sp.simplify(w.coeff(u, 1) * r ** 2) == Q(9, 64)
    z, r, u = runs(5, lambda v: Q(5, 3) * (v ** 3 - Q(25, 4) * v), Q(3, 2), True)
    w = sp.expand(6 * z / r ** 4)
    return bool(ok and w.coeff(u, 2) == Q(135, 128) and sp.simplify(w.coeff(u, 1) * r ** 2) == -Q(315, 64))


def strength_step(l):
    """how much our strength moves for each e-fold of the size looked at, part of itself: least and most"""
    k = LP2 / (12 * math.pi * l * l)
    return 45 / 64 * k, 315 / 64 * k


def t04():
    a, b = strength_step(ELL[0]), strength_step(ELL[1])
    want = 1e-53 if not m("step") else 1e-43
    return near(a[0], want, .2) and near(a[1], 7.7e-53, .05) and near(b[0], 4.3e-62, .05) and near(b[1], 3e-61, .05)


# ------------------------------------------------------------------ the bulk's weight on our sky, one depth
def t05():
    """C = a^2 (a^2/l^2 - (da)^2) is the weight of all that lies below: its change is only what is there and moves"""
    t, y, L, k2 = sp.symbols("t y L k2", positive=True)
    n, a, b = [sp.Function(s)(t, y) for s in "nab"]
    x = [t, y, *sp.symbols("x1 x2 x3")]
    g = [-n ** 2, b ** 2, a ** 2, a ** 2, a ** 2]
    val = {}
    rng = np.random.default_rng(5)
    f = []
    for s in range(3):                                             # any three functions: random ones, tried at a spot
        c = [Q(int(v), 7) for v in rng.integers(1, 9, 10)]
        f.append(3 + c[0] * t + c[1] * y + c[2] * t * t + c[3] * t * y + c[4] * y * y + c[5] * t ** 3 + c[6] * t * y * y)
    g = [v.subs({n: f[0], a: f[1], b: f[2]}) for v in g]
    N, A, B = f
    ats = {t: Q(1, 3), y: Q(2, 5)}
    gam = [[[sp.S(0)] * 5 for _ in range(5)] for _ in range(5)]
    for i in range(5):
        for j in range(5):
            gam[i][i][j] = gam[i][j][i] = sp.diff(g[i], x[j]) / g[i] / 2
            if i != j:
                gam[i][j][j] = -sp.diff(g[j], x[i]) / g[i] / 2
    ric = sp.zeros(5, 5)
    for i in range(5):
        for j in range(i, 5):
            s = 0
            for c in range(5):
                s += sp.diff(gam[c][i][j], x[c]) - sp.diff(gam[c][i][c], x[j])
                for e in range(5):
                    s += gam[c][c][e] * gam[e][i][j] - gam[c][j][e] * gam[e][i][c]
            ric[i, j] = ric[j, i] = s.subs(ats) if s != 0 else sp.S(0)
    ga = [sp.nsimplify(v.subs(ats)) for v in g]
    R = sum(ric[i, i] / ga[i] for i in range(5))
    l = Q(3, 2)
    T = lambda i, j: ric[i, j] - (ga[i] * (R / 2 + 6 / l ** 2) if i == j else 0)     # kappa2 x what is there
    C5 = A ** 2 * (A ** 2 / l ** 2 - (sp.diff(A, y) ** 2 / B ** 2 - sp.diff(A, t) ** 2 / N ** 2))
    up = [sp.diff(A, t).subs(ats) / ga[0], sp.diff(A, y).subs(ats) / ga[1]]
    tr = T(0, 0) / ga[0] + T(1, 1) / ga[1]
    a0, ok = A.subs(ats), True
    two = Q(2, 3) if not m("two") else Q(1, 3)
    for i in range(2):
        rhs = two * a0 ** 3 * (sum(T(i, j) * up[j] for j in range(2)) - tr * sp.diff(A, x[i]).subs(ats))
        ok &= sp.simplify(sp.diff(C5, x[i]).subs(ats) - rhs) == 0
    return bool(ok)


def dC(a, H, q, P, l, k2, over):
    """the same along our plane: over = matter's weight over our push"""
    return 2 * k2 / 3 * a ** 4 * (q * (1 + over) / l - H * P)


def t06():
    """print's own case, waves straight down (P = q): their eq. 23, 2 alpha a^4 r^2 (1 + r - H)"""
    ok = True
    for r, hh, al, a in ((.3, .9, .019, 1.7), (4., 2.2, .02, .4)):
        l, k2 = 1.3, .7
        lam = 6 / (k2 * l)
        q = al * k2 * (r * lam) ** 2 / 12
        mine = l ** 3 * dC(a, hh / l, q, 0 if m("nopress") else q, l, k2, r)
        ok &= near(mine, 2 * al * a ** 4 * r * r * (1 + r - hh))
    return ok


def t07():
    """books: rho_d a^4 changes by 2 a^4 (q (1 + over) - H l P): what we shed isn't lost, it goes on as heat"""
    ok = True
    for a, H, q, P, l, over in ((1.2, .4, .3, .1, 2., .05), (.7, 1.1, .2, -.6, .5, .4)):
        k4 = .9                                                    # kappa4^2 = kappa5^2/l
        k2 = k4 * l
        mine = 3 / k4 * dC(a, H, q, P, l, k2, over)
        ok &= near(mine, (1 if m("oneside") else 2) * a ** 4 * (q * (1 + over) - H * l * P))
    return ok


def press(n, rho, l):
    """what presses on our plane if the bulk's weight on our sky thins as a^-n"""
    return -(4 - n) * rho / (2 * l)


def t08():
    """nought: heat.  Always alike: dark energy.  -rho/2l: matter.  Stepped through a sky that grows"""
    ok, l = True, 1.0
    for n in (4, 0, 3, 3.66):
        a, w = 1.0, 1.0                                            # w = rho a^4
        N = 4000
        for i in range(N):                                         # H dt = d ln a, midpoint
            da = 1 / N
            f = lambda aa, ww: -2 * l * press(n if not m("press") else n - 1, ww / aa ** 4, l) * aa ** 4
            k = f(a, w)
            w += da * f(a * math.exp(da / 2), w + da / 2 * k)
            a *= math.exp(da)
        ok &= near(w / a ** 4, a ** -n, 1e-6)
    return ok


# ------------------------------------------------------------------ eight
def t09():
    """our place, where four sheets cross: our sky's own bend, summed, is minus the hidden ways' tides among
    themselves"""
    n, ok = 8, True
    for seed in range(4):
        rng = np.random.default_rng(100 + seed)
        # any tide: pairs in, pairs out, first rule of Bianchi, no trace; Euclid's signs, a frame
        A = rng.normal(size=(n,) * 4)
        A = A - A.transpose(1, 0, 2, 3)
        A = A - A.transpose(0, 1, 3, 2)
        A = A + A.transpose(2, 3, 0, 1)
        A = A - (A + A.transpose(0, 2, 3, 1) + A.transpose(0, 3, 1, 2)) / 3
        e = np.eye(n)
        ric = np.einsum("kikj->ij", A)
        r = np.trace(ric)
        kn = lambda h: (np.einsum("ik,jl->ijkl", h, e) + np.einsum("ik,jl->ijkl", e, h) - np.einsum("il,jk->ijkl", h, e)
                        - np.einsum("il,jk->ijkl", e, h))
        W = A - kn(ric) / (n - 2) + r / ((n - 1) * (n - 2)) * (kn(e) / 2)
        ks = rng.uniform(.3, 2, 4)                                 # the four sheets' bends outward: straight sheets
        k2 = np.sum(ks ** 2) if not m("untuned") else np.sum(ks ** 2) + .1
        full = W - k2 * kn(e) / 2                                  # the bulk's bend: constant and tide
        R4 = np.einsum("aibi->ab", full[:4, :4, :4, :4]) + 3 * np.sum(ks ** 2) * e[:4, :4]      # Gauss, four sheets
        hid = sum(W[i, j, i, j] for i in range(4, 8) for j in range(4, 8))
        ok &= near(np.trace(R4), hid, 1e-8)
    return ok


def t10():
    """the extra term is real: empty eight, no sheets, hidden sizes that change: our sky's weight thins as a^-3.66"""
    p = (6 + math.sqrt(36 + 252)) / 42                             # sizes grow as t^p (ours, three), t^h (four)
    h = (1 - 3 * p) / 4
    ok = near(3 * p + 4 * h, 1) and near(3 * p * p + 4 * h * h, 1)  # his law, empty
    t, n = 1.7, 2 / p                                              # 3 pace^2 ~ a^-n
    bend4 = 6 * (2 * p * p - p) / t ** 2
    hidden = (12 if not m("kasner") else 6) * (h / t) ** 2         # each two of the hidden ways, both orders
    return ok and near(bend4, hidden) and near((4 - n) * 3 * (p / t) ** 2, hidden) and near(n, 3.657, 1e-3)


def t11():
    """638's shape is alike at every scale round its far corner, so energy one power, room three: the fourth"""
    z, w1, w2, w3, s, l, a, E = sp.symbols("z w1 w2 w3 s l a E", positive=True)
    Om = z / l + (w1 + w2 + w3) / a
    if m("corner"):
        Om += 1
    big = Om.subs({z: s * z, w1: s * w1, w2: s * w2, w3: s * w3}, simultaneous=True)
    alike = sp.simplify(big / (s * Om) - 1) == 0                   # ds2 = (dx2 + dy2)/Om^2 unchanged
    size = 1 / Om.subs({w1: 0, w2: 0, w3: 0})                      # our metre with our plane at z
    x = sp.Symbol("x", positive=True)
    dens = (E / size) / (x * size) ** 3
    return alike and sp.simplify(dens * size ** 4 - E / x ** 3) == 0


def miss(z, l):
    """by how much eight may fail the fourth power: how far a growing sky's room differs from a flat one's (942)"""
    x = pace(z) * l / C
    return x * x * (math.log(2 / x) - 1)


def t12():
    s = .5 * ELL[0] / C, .5 * ELL[1] / C                           # one second old: pace 1/2 a second
    one = [x * x * (math.log(2 / x) - 1) for x in s]
    t = [miss(0, l) for l in ELL]
    k = 2 if m("room") else 1
    return near(k * t[0], 1.9e-69, .06) and near(k * t[1], 4.3e-61, .06) and one[1] < 2e-26


def t13():
    """heat's laws: warmth and disorder by our clock and metre.  Law 1 then leaves weight = 3/4 K/a^4 + a constant"""
    a, K, c, T, S = sp.symbols("a K c T S", positive=True)
    w = (T / a) * (S / a ** (3 if not m("metre") else 2))
    r = sp.Function("r")
    sol = sp.dsolve(sp.Eq(r(a).diff(a), -3 * w / a), r(a)).rhs
    left = sp.expand(sol - Q(3, 4) * T * S / a ** 4)
    return sp.diff(left, a) == 0 and sp.simplify((w - sol) - (sol - left) / 3 + left) == 0


# ------------------------------------------------------------------ waves as long as the sky
def slow(kind):
    """8 pi G rho a^2/(k^2 h^2) = H h'h + (h'^2 + slope^2)/8 for a wave longer than the sky (READ eq. 82, 93, 96)"""
    c, p = {"steady": (Q(1, 2), -2), "light": (-Q(1, 6), 2), "matter": (-Q(2, 5), 1)}[kind]
    return c * p + Q(1, 8 if not m("eighth") else 4)


def t14():
    return slow("steady") == -Q(7, 8) and slow("light") == -Q(5, 24) and slow("matter") == -Q(11, 40)


def long_waves():
    top = float(abs(slow("matter"))) / 3 * RTOP * AS
    unit = HB * H0 ** 4 / C ** 3 / crit()
    calm = 119 / (960 * math.pi ** 2) * unit, 361 / (960 * math.pi ** 2) * unit
    et = 2 / 0.0103 * MPC                                          # twice the sky's width when matter took over
    turn = math.log(0.0103 / 2 * C / H0 / MPC) / (4 * math.pi ** 2) * HB * C / et ** 4 / crit()
    return top, calm, turn


def t15():
    top, calm, turn = long_waves()
    if m("start"):
        top *= 100
    return near(top, 6.4e-12, .03) and 1e-124 < calm[0] < calm[1] < 2e-122 and 1e-117 < turn < 5e-117


# ------------------------------------------------------------------ sizes
def places():
    """bend per m^2; what may be left beside the two numbers, part of the bend: waves on our plane, the bulk's grain"""
    rs = 2 * G * 3 * MSUN / C ** 2
    sun = 6.957e8
    b = {"today": (pace() / C) ** 2, "first light": (pace(1090) / C) ** 2}
    out = {k: (v, LP2 * v, [g * g * v for g in GRAIN]) for k, v in b.items()}
    out["Sun"] = (G * MSUN / C ** 2 / sun ** 3, LP2 / sun ** 2, None)
    out["hole"] = (1 / rs ** 2, LP2 / rs ** 2, None)
    return out


def t16():
    p = places()
    g = [4.9e-27, 1.24e-25] if not m("grain") else [1.6e-35, 1.6e-35]
    return (near(p["today"][1], 1.4e-122, .05) and near(p["today"][2][0], g[0] ** 2 * p["today"][0], .05)
            and near(p["today"][2][1], g[1] ** 2 * p["today"][0], .05) and near(p["first light"][1], 7.4e-114, .05)
            and near(p["Sun"][1], 5.4e-88, .02) and near(p["hole"][1], 3.3e-78, .02))


def over_push(weight, l):
    """weight (J/m3) over our push: 1/l = 4 pi G sigma l/(3 c^4) ... sigma = 3 c^4/(4 pi G l^2)"""
    return weight / (3 * C ** 4 / (4 * math.pi * G * l * l))


def unlike(z, l):
    return over_push((OM * (1 + z) ** 3 + 4 / 3 * OR * (1 + z) ** 4) * crit(), l)


def t17():
    """the one term a sheet adds: matter's weight over our push, today, at first light, in a dead star (1e18 kg/m3)"""
    s = 1e18 * C * C
    k = 3 if m("push") else 1
    return (near(k * unlike(0, ELL[0]), 3.7e-72, .02) and near(unlike(0, ELL[1]), 9.2e-64, .02)
            and near(over_push(s, ELL[0]), 1.4e-27, .05) and near(over_push(s, ELL[1]), 3.5e-19, .05))


def pull_of_holder(l):
    """what a holder must pull on our plane with if all the unseen matter were kept that way, J/m4 of bulk"""
    return 0.26 * crit() / (2 * l)


def t18():
    a, b = [pull_of_holder(l) for l in ELL]
    return near(a, .15 if not m("hold") else .3, .1) and near(b, 9.6e-6, .1)


def t19():
    """one number times the metric keeps energy only if it is the same everywhere and always"""
    x = sp.symbols("t x1 x2 x3")
    a = sp.Function("a")(x[0])
    g = [sp.S(-1), a ** 2, a ** 2, a ** 2]
    A = sp.Function("A")(x[0]) if m("runs") else sp.Symbol("A")
    n = 4
    gam = [[[sp.S(0)] * n for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            gam[i][i][j] = gam[i][j][i] = sp.diff(g[i], x[j]) / g[i] / 2
            if i != j:
                gam[i][j][j] = -sp.diff(g[j], x[i]) / g[i] / 2
    T = sp.diag(*[A * v for v in g])
    return all(v == 0 for v in spread(T, g, x, gam))


CHECKS = [(t01, "half"), (t02, "third"), (t03, "shut"), (t04, "step"), (t05, "two"), (t06, "nopress"), (t07, "oneside"),
          (t08, "press"), (t09, "untuned"), (t10, "kasner"), (t11, "corner"), (t12, "room"), (t13, "metre"),
          (t14, "eighth"), (t15, "start"), (t16, "grain"), (t17, "push"), (t18, "hold"), (t19, "runs")]


def selftest():
    bad = 0
    for f, _ in CHECKS:
        ok = f()
        bad += not ok
        print("%s %s  %s" % ("ok  " if ok else "FAIL", f.__name__, " ".join((f.__doc__ or "sizes").split())))
    print("%d of %d checks pass" % (len(CHECKS) - bad, len(CHECKS)))
    return bad


def mutants():
    global MUT
    left = []
    for f, name in CHECKS:
        MUT = name
        try:
            if f():
                left.append(name)
        except Exception:
            pass
        MUT = ""
    print("%d of %d broken copies caught" % (len(CHECKS) - len(left), len(CHECKS)), left or "")
    return len(left)


def find(name):
    for d in (HERE, os.path.dirname(HERE)):
        if os.path.exists(os.path.join(d, name)):
            return os.path.join(d, name)
    raise FileNotFoundError(name)


def words():
    t = open(find("SKY-951.md"), encoding="utf-8").read()
    flat, bad = " ".join(re.sub(r"\n> ?", "\n", t).replace("*", "").split()), 0

    def e(v, k=0):
        return re.sub(r"e([+-])0*", lambda q: "e" + ("-" if q.group(1) == "-" else ""), "%.*e" % (k, v))

    def two(f, k=0):
        return "%s; %s" % tuple(e(f(l), k) for l in ELL)
    p, (top, calm, turn) = places(), long_waves()
    st = [strength_step(l) for l in ELL]
    say = [e(p["today"][0], 1), e(p["first light"][0], 1), e(p["Sun"][0], 1), e(p["hole"][0], 1),
           e(p["today"][1]), e(p["first light"][1]), e(p["Sun"][1]), e(p["hole"][1]),
           "%s; %s" % tuple(e(v) for v in p["today"][2]), "%s; %s" % tuple(e(v) for v in p["first light"][2]),
           two(lambda l: unlike(0, l)), two(lambda l: unlike(1090, l)),
           two(lambda l: over_push(1e18 * C * C, l), 1), "%s to %s; %s to %s" % (e(st[0][0]), e(st[0][1]), e(st[1][0]),
                                                                                e(st[1][1])),
           e(top), e(turn), e(calm[1]), two(lambda l: miss(0, l)), two(lambda l: miss(1090, l)),
           two(lambda l: H0 * l / C), "5e-35; 1e-26", "0.15; 9.6e-6", "−27/128", "−9/64", "−45/64", "+315/64", "3.66",
           "0.0024 ± 0.0011", "0.0008 ± 0.0013", "0.0030 ± 0.0011", two(lambda l: (H0 * l / C) ** 2)]
    for s in say:
        if s not in flat:
            bad += 1
            print("NOT on the page:", s)
    print("%d of %d numbers stand on the page as computed" % (len(say) - bad, len(say)))
    lines = t.rstrip("\n").split("\n")
    long = [i + 1 for i, s in enumerate(lines) if len(s) > 121 and not s.startswith("|")]
    last = t.strip().split("**For M, in plain words.**")
    n = len(last[-1].split())
    rest = re.findall(r"bulk (?:is|lies|stays) (?:at rest|still|static|quiet|motionless|undisturbed)", t)
    print("%d lines; too long: %s; words for M: %d; said against 908: %d" % (len(lines), long or "none", n, len(rest)))
    # the words to change: each old text stands once in its page
    root = os.path.dirname(HERE)
    miss_, tried = [], 0
    for row in re.findall(r"^\| \*\*In `([^`]+)`:\*\* \| (.*) \|$", t, re.M):
        try:
            page = open(os.path.join(root, row[0]), encoding="utf-8").read()
        except OSError:
            miss_.append((row[0], "no such page"))
            continue
        page = " ".join(page.split())
        for old in re.findall(r"«([^«»]+)» →", row[1]):
            tried += 1
            if page.count(" ".join(old.split()).replace("¦", "|")) != 1:
                miss_.append((row[0], page.count(old), old[:70]))
    print("%d old texts tried, each has to stand once; not so: %s" % (tried, miss_ or "none"))
    return bad + len(long) + (len(lines) > 130) + (len(last) != 2) + (n > 170) + len(rest) + len(miss_)


LEAN = "/root/sci/bin/lean/lean"
BROKEN = [("3 * K2 = 48 * u + 4 * R + 4 * s2 := by omega", "3 * K2 = 48 * u + 4 * R + 5 * s2 := by omega"),
          ("(parts : 4 * S = K2) :", "(parts : 3 * S = K2) :"), ("(sum : R = 4 * L)", "(sum : R = 3 * L)"),
          ("(A + -A)", "(A + A)"), ("(law : p = -w)", "(law : p = w)"), ("(no_trace : w = 3 * p)", "(no_trace : w = 2 "
              "* p)"),
          ("= H * X := by", "= 2 * H * X := by"), ("(b : t2 + c12 + c23 + c24 = 0)", "(b : t2 + c12 + c23 = 0)"),
          ("(4 - n) * w = -(2 * lP) := by\n  have", "(4 - n) * w = -(3 * lP) := by\n  have"), (": n = 4 := by",
              ": n = 3 := by"),
          ("(m : (4 - 3) * w = -(2 * lP)) : lP < 0", "(m : (4 - 5) * w = -(2 * lP)) : lP < 0"),
          ("dm + dd = o - h := by", "dm + dd = o := by"), ("(T * S) * (A * A * A * A) = t * s", "(T * S) * (A * A * "
              "A) = t * s"),
          (": p = k - c := by", ": p = k + c := by")]


def lean():
    src = open(find("Sky951.lean"), encoding="utf-8").read()

    def go(txt):
        with tempfile.TemporaryDirectory() as d:
            open(d + "/T.lean", "w", encoding="utf-8").write(txt)
            q = subprocess.run([LEAN, d + "/T.lean"], capture_output=True, text=True, timeout=50)
            return q.returncode == 0 and "sorry" not in q.stdout
    ok = go(src)
    print("Sky951.lean:", "passes" if ok else "FAILS")
    left = [q[0] for q in BROKEN if q[0] not in src or go(src.replace(q[0], q[1], 1))]
    print("%d of %d broken copies refused" % (len(BROKEN) - len(left), len(BROKEN)), left or "")
    return (not ok) + len(left)


if __name__ == "__main__":
    f = {"--selftest": selftest, "--mutants": mutants, "--words": words, "--lean": lean}.get((sys.argv + [""])[1])
    if f:
        sys.exit(1 if f() else 0)
    for k, v in places().items():
        print(k, "bend %.2e /m2, light's kind %.2e, grain %s" % (v[0], v[1], v[2] and ["%.1e" % q for q in v[2]]))
    print("grain", GRAIN, "strength a step", [strength_step(l) for l in ELL])
    print("over push today, first light", [(unlike(0, l), unlike(1090, l)) for l in ELL])
    print("long waves", long_waves(), "crit", crit(), "DE", OL * crit())
    print("miss today, first light", [(miss(0, l), miss(1090, l)) for l in ELL], "one second",
          [(.5 * l / C) ** 2 * (math.log(2 / (.5 * l / C)) - 1) for l in ELL])
    print("H l/c today", [H0 * l / C for l in ELL], "holder", [pull_of_holder(l) for l in ELL])
    print("trembling's dark energy as a pull", [2 * OL * crit() / l for l in ELL])
