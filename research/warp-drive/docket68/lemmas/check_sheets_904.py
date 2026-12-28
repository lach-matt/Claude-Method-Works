#!/usr/bin/env python3
"""CHECK-SHEETS-904: the second reader's own sums on SHEETS-904 (item 904, sheets).  Own code, another method:
a graded grid
whose steps shrink towards the cut, the held wave put in exactly, the wave's own space 1/k = 1 (or the gap = 1).
W^2 = -d2/dz2 + k^2 + V; our plane: V = 15/(4(l+|z|)^2) - (3/l) delta(z); two like planes: V = 0 between, half the
pull on each.
Odds are relative entropies in bits: 'own' against exp(-2 pi sum distance x own energy), 'level' against a level
depth's half.
--selftest: one line a check; --mutants: each check broken once must fail; --words: the old texts in SHEETS-904.md
stand once;
nothing: both, and the numbers."""
import math
import os
import re
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "2")
import mpmath as mp
import numpy as np

MUT = None
OUT = {}
L2, PI = math.log(2), math.pi
RH, ELL = (8.5e-18, 2.1e-16), (0.667e-9, 10.607e-6)
REACH = (9e-27, 2e-25)                                 # the walls' least reach
HERE = os.path.dirname(os.path.abspath(__file__))


def m(x):
    return MUT == x


# ------------------------------------------------------------------ the grid and the state
def outward(hmin, r, hmax, span):
    """distances from a cut: first at hmin/2, steps r x distance"""
    z, out = hmin / 2, [hmin / 2]
    while z < span:
        z += min(max(hmin, r * z), hmax)
        out.append(z)
    return np.array(out)


def side(hmin, r, hmax, span, g):
    """the same with a node on a plane at distance g/2 (g = 0: none), and small steps there too"""
    z, out, p = hmin / 2, [hmin / 2], g / 2
    while z < span:
        d = min(z, abs(z - p)) if g else z
        nz = z + min(max(hmin, r * d), hmax)
        if g and z < p - 1e-14 and nz > p - 0.5 * (nz - z):
            nz = p
        z = nz
        out.append(z)
    return np.array(out)


def grid(z):
    dz = np.diff(z)
    w = np.empty(len(z))
    w[1:-1], w[0], w[-1] = (dz[1:] + dz[:-1]) / 2, dz[0] / 2, dz[-1] / 2
    return 1 / dz, w


def well(z, b, f):
    """V x width at each node from the held wave's own shape f: exact held wave, pulls and all"""
    F, e = f(np.r_[2 * z[0] - z[1], z, 2 * z[-1] - z[-2]]), np.r_[b[0], b, b[-1]]
    return (e[1:] * (F[2:] - F[1:-1]) - e[:-1] * (F[1:-1] - F[:-2])) / F[1:-1]


def lawm(pot, b, lo, hi):
    n = len(pot)
    K, i = np.diag(pot.copy()), np.arange(n - 1)
    K[i, i] += b
    K[i + 1, i + 1] += b
    K[i, i + 1] -= b
    K[i + 1, i] -= b
    K[0, 0] += lo
    K[-1, -1] += hi
    return K


def spreads(K, w):
    s = 1 / np.sqrt(w)
    e, U = np.linalg.eigh(K * s[:, None] * s)
    if e[0] <= 0:
        raise ArithmeticError("no lowest state")
    e = np.sqrt(e)
    return (U / e) @ U.T / 2, (U * e) @ U.T / 2


def share(X, P):
    L = np.linalg.cholesky(P)
    v = np.sqrt(np.maximum(np.linalg.eigvalsh(L.T @ X @ L), 0.25))
    a, b = v + 0.5, np.maximum(v - 0.5, 1e-300)
    return float(np.sum(a * np.log(a) - b * np.log(b)))


def free(N, M):
    r = np.sqrt(N)
    e = np.sqrt(np.clip(np.linalg.eigvalsh(M * r[:, None] * r), 1e-300, None))
    return float(-np.sum(e / 2 + np.log1p(-np.exp(-e))))


def held(l, g=0.0, p=-1.5):
    return lambda z: (1 + np.maximum(np.abs(z) - g / 2, 0) / l) ** p


def cut(f, g=0.0, hmin=1e-4, r=0.08, hmax=0.2, span=12.0, u=0.0):
    """bits: share over a level depth's, odds own, odds level.  Cut at 0; u: how far off a lone plane the cut lies"""
    hp = outward(hmin, r, hmax, span) if not g else side(hmin, r, hmax, span, g)
    hm = side(hmin, r, hmax, span, 2 * u) if u else hp
    z, nl = np.r_[-hm[::-1], hp], len(hm)
    b, w = grid(z)
    s = np.sqrt(w[nl:])
    x, xb, xe = z[nl:], (z[nl:-1] + z[nl + 1:]) / 2, z[-1]
    res = []
    for V in (0 * z, well(z, b, f)):
        pot = w + V
        X, P = spreads(lawm(pot, b, b[0], b[-1]), w)
        X, P = X[nl:, nl:], P[nl:, nl:]
        N = 2 * PI * x
        M = lawm(2 * PI * x * pot[nl:], 2 * PI * xb * b[nl:], 0.0, 2 * PI * xe * b[-1]) / s[:, None] / s
        res.append((X, P, share(X, P), N, M))
    (X0, P0, S0, N0, M0), (X, P, S, N, M) = res
    mean = lambda N, M, X, P: 0.5 * float(np.sum(N * np.diag(P)) + np.sum(M * X))
    base = mean(N0, M0, X0, P0) + free(N0, M0) - S0
    own = mean(N, M, X, P) + free(N, M) - S - base
    lev = mean(N0, M0, X, P) - mean(N0, M0, X0, P0) - (S - S0)
    return (S - S0) / L2, own / L2, lev / L2


# ------------------------------------------------------------------ 1. the hold between
def k1():
    """by hand: |f'|^2 + k^2|f|^2 - 2k f(0)^2 = the sum of (f' -+ k f)^2 on the two sides, so a pull c takes at
    most c/2k of the level
    law, wherever it lies.  Tried: least of W^2/W0^2 for one pull is 1 - c/2k; for five planes at random it is over 1
    - (sum)/2k"""
    hp = outward(1e-4, 0.08, 0.2, 14.0)
    z = np.r_[-hp[::-1], hp]
    b, w = grid(z)
    K0 = lawm(w, b, b[0], b[-1])
    Li = np.linalg.inv(np.linalg.cholesky(K0))
    rng, ok = np.random.default_rng(5), True
    least = lambda v: float(np.linalg.eigvalsh(Li @ (K0 - np.diag(v)) @ Li.T)[0])
    v = np.zeros(len(z))
    v[len(hp)] = 0.6
    ok = ok and abs(least(v) - (1 - 0.6 / (2 if not m("k1") else 4))) < 0.002
    for _ in range(4):
        v = np.zeros(len(z))
        v[rng.integers(40, len(z) - 40, 5)] += rng.uniform(0, 0.4, 5)
        ok = ok and least(v) >= 1 - v.sum() / 2 - 1e-9
    OUT["1 - bound, k = 1/r, whatever holds the strip; both planes with their full pull"] = [
        (1.5 * r / l, 3 * r / l) for r, l in zip(RH, ELL)]
    return ok


def steps(kl):
    """halfway cut, planes together: the rule's steps from tanh^2(e/4) = G^-1/2 F^1/2 on one side, against the
    level ones"""
    hp = outward(1e-5, 0.1, 0.25, 13.0)
    z = np.r_[-hp[::-1], hp]
    b, w = grid(z)
    n, s, out = len(hp), 1 / np.sqrt(w[len(hp):]), []
    for V in (0 * z, well(z, b, held(kl))):
        pot = (w + V)[n:]
        root = []
        for lo in (0.0, 2 * b[n - 1]):                  # F: free end; G: fixed end
            e, U = np.linalg.eigh(lawm(pot, b[n:], lo, b[-1]) * s[:, None] * s)
            root.append((e, U))
        (e, U), (d, Q) = root
        F2, G4 = (U * np.sqrt(e)) @ U.T, (Q * d ** -0.25) @ Q.T
        t = np.linalg.eigvalsh(G4 @ F2 @ G4)
        X, P = spreads(lawm(w + V, b, b[0], b[-1]), w)
        out.append((t, share(X[n:, n:], P[n:, n:])))
    return out


def k2():
    """the closed form is right, and with the hold between it gives a PROOF that nearness of the law is
    nearness of the rule: every
    tanh^2(e/4) lies within ((1 - c)/(1 + d))^1/2 .. ((1 + d)/(1 - c))^1/2 of the level one, c = 3/2kl, d =
    15/4k^2l^2; and the bits
    differ by at most eta x sum e/(4 sinh(e/2)), eta = half the ln of (1 + d)/(1 - c)"""
    ok, tab = True, []
    for kl in (5.0, 30.0, 300.0):
        (t0, S0), (t, S) = steps(kl)
        e0 = 4 * np.arctanh(np.sqrt(np.minimum(t0, 1 - 1e-15)))
        bits = lambda t: float(np.sum([(lambda v: (v + .5) * math.log(v + .5) - (v - .5) * math.log(max(v - .5,
            1e-300)))(
            max((math.sqrt(x) + 1 / math.sqrt(x)) / 4, 0.5)) for x in t]))
        c, d = 1.5 / kl, 15 / 4 / kl**2
        eta = 0.5 * math.log((1 + d) / (1 - c)) * (1 if not m("k2") else 0.05)
        q = np.log(t / t0)
        top = eta * float(np.sum(e0[e0 > 1e-6] / 4 / np.sinh(np.minimum(e0[e0 > 1e-6], 1400) / 2)))
        tab.append((kl, float(np.abs(q).max()), eta, abs(S - S0), 1.05 * top))
        ok = ok and abs(bits(t) - S) < 1e-7 and np.all(np.abs(q) <= eta + 1e-12) and abs(S - S0) <= 1.05 * top
    OUT["k l; most that ln tanh^2 moves; bound; nats moved; bound"] = tab
    c = [1.5 * r / l for r, l in zip(RH, ELL)]
    OUT["at the hole: bits a wave, at most (proved, grain at the walls' reach); steps up to 12 off by at most"] = (
        [x * math.log(r / a) / 16 / L2 for x, r, a in zip(c, RH, REACH)], [x / 2 * math.sinh(6) for x in c])
    return ok


# ------------------------------------------------------------------ 2. the odds again
def k3():
    """odds with the cut at our plane, planes together: converged they are 2.0e-5, 2.3e-3, 0.031, 0.28, 2.1,
    8.7 at k l = 100 ... 0.1"""
    tab = [(kl, *cut(held(kl))) for kl in (100, 10, 3, 1, 0.3, 0.1)]
    fine = [(kl, *cut(held(kl), hmin=1e-5, r=0.05, hmax=0.15)) for kl in (10, 1, 0.1)]
    OUT["planes together: k l; share over level; odds own; odds level (its last figures lean on the grid)"] = tab
    want = (2.05e-5, 2.34e-3, 0.0306, 0.2815, 2.06, 8.75) if not m("k3") else (1.6e-5, 1.8e-3, 0.024, 0.21, 1.3, 3.8)
    return all(abs(t[2] / v - 1) < 0.01 for t, v in zip(tab, want)) and \
        all(abs(a[2] / b[2] - 1) < 0.004 for a, b in zip((tab[1], tab[3], tab[5]), fine))


def k4():
    """an even grid of twenty steps to 1/k, as the page has, is too coarse: its odds are 0.21 and 3.8 at k l =
    1 and 0.1, and still climb
    when the steps are halved twice"""
    def even(kl, st):
        h, n = 1 / st, int(8 * st)
        z = h * (np.arange(-n, n) + 0.5)
        o, res = np.ones(2 * n - 1) / h**2, []
        for f in (held(1e12), held(kl)):
            F = f(np.r_[z[0] - h, z, z[-1] + h])
            v = 1 + (F[2:] + F[:-2] - 2 * F[1:-1]) / F[1:-1] / h**2
            X, P = spreads(np.diag(2 / h**2 + v) - np.diag(o, 1) - np.diag(o, -1), np.ones(2 * n))
            X, P, x = X[n:, n:], P[n:, n:], 2 * PI * z[n:]
            y = 2 * PI * h * np.arange(n + 1) / h**2
            M = np.diag(y[1:] + y[:-1] + x * v[n:]) - np.diag(y[1:-1], 1) - np.diag(y[1:-1], -1)
            res.append((0.5 * float(np.sum(x * np.diag(P)) + np.sum(M * X)) + free(x, M) - share(X, P)) / L2)
        return res[1] - res[0]
    tab = {kl: [even(kl, s) for s in (20, 40, 80 if kl == 1 else 60)] for kl in (1, 0.1)}
    OUT["an even grid, 20, 40, 80 (60) steps to 1/k"] = tab
    a, b = tab[1], tab[0.1]
    lim = 1.0 if not m("k4") else 5.0
    return abs(a[0] - 0.2126) < 0.003 and abs(b[0] - 3.81) < 0.08 and a[2] / a[0] > 1.2 * lim and b[2] / b[0] > 1.5 * lim


def k5():
    """in 90 digits, with a level half's true rule and no formula put in: odds against it 2.0e-5, 4.0e-3, 0.34
    at k l = 100, 10, 1 on a
    coarse graded grid (0.0038, 0.32 when it is refined)"""
    mp.mp.dps = 90
    z = [mp.mpf(float(a)) for a in outward(1e-3, 1.0, 1.0, 10.0)]
    n = len(z)
    z = [-a for a in z[::-1]] + z
    dz = [z[i + 1] - z[i] for i in range(2 * n - 1)]
    b = [1 / d for d in dz]
    w = [(dz[i] + dz[i - 1]) / 2 if 0 < i < 2 * n - 1 else dz[0] / 2 for i in range(2 * n)]

    def half(f):
        F = [f(x) for x in [2 * z[0] - z[1]] + z + [2 * z[-1] - z[-2]]]
        e, A = [b[0]] + b + [b[-1]], mp.zeros(2 * n)
        for i in range(2 * n):
            v = (e[i + 1] * (F[i + 2] - F[i + 1]) - e[i] * (F[i + 1] - F[i])) / F[i + 1]
            A[i, i] = 1 + (v + e[i] + e[i + 1]) / w[i]
            if i:
                A[i, i - 1] = A[i - 1, i] = -b[i - 1] / mp.sqrt(w[i] * w[i - 1])
        E, U = mp.eigsy(A)
        R = U[n:2 * n, :]
        d = lambda p: mp.diag([x ** p / 2 for x in E])
        return R * d(mp.mpf(-0.5)) * R.T, R * d(mp.mpf(0.5)) * R.T

    def rule(X, P):
        L = mp.cholesky(P)
        E, U = mp.eigsy(L.T * X * L)
        v = [mp.sqrt(e) for e in E]
        T = L * U * mp.diag([1 / mp.sqrt(a) for a in v])
        Ti, h = mp.inverse(T), mp.mpf(1) / 2
        e = [mp.log((a + h) / (a - h)) for a in v]
        S = mp.fsum((a + h) * mp.log(a + h) - (a - h) * mp.log(a - h) for a in v)
        return S, T * mp.diag(e) * T.T, Ti.T * mp.diag(e) * Ti, mp.fsum(-mp.log(2 * mp.sinh(a / 2)) for a in e)
    X0, P0 = half(lambda x: mp.mpf(1))
    S0, Kq, Kp, lz = rule(X0, P0)
    tab, dot = [], lambda A, B: mp.fsum(A[i, j] * B[j, i] for i in range(n) for j in range(n))
    for kl in (100, 10, 1):
        X, P = half(lambda x: (1 + abs(x) / kl) ** mp.mpf(-1.5))
        S = rule(X, P)[0]
        tab.append(float((dot(X, Kq) / 2 + dot(P, Kp) / 2 + (lz if not m("k5") else lz * 1.01) - S) / mp.log(2)))
    mp.mp.dps = 15
    OUT["90 digits, coarse graded grid: odds against a level half, k l = 100, 10, 1"] = tab
    return all(abs(a / b - 1) < 0.02 for a, b in zip(tab, (2.02e-5, 3.98e-3, 0.343)))


def k6():
    """a cut 2/k off a lone plane: against its own energy at most 1.1e-3 bits; but against a level depth's
    boost 0.04 and 0.09 at k l = 1
    and 0.1.  And gravity turning once about the wave: 2.0e-5, 1.7e-3, 0.013, 0.055, 0.14, 0.21"""
    off = {kl: cut(lambda z, kl=kl: (1 + np.abs(z + 2) / kl) ** -1.5, u=2.0)[1:] for kl in (1, 0.1)}
    one = [(kl, *cut(held(kl, p=1.5))[:2]) for kl in (100, 10, 3, 1, 0.3, 0.1)]
    OUT["2/k off a lone plane: odds own, level"], OUT["turning once: share over level, odds own"] = off, one
    want = (2.0e-5, 1.7e-3, 0.0132, 0.055, 0.138, 0.205)
    lim = 1.2e-3 if not m("k6") else 5e-5
    return all(v[0] < lim for v in off.values()) and off[1][1] > 0.035 and off[0.1][1] > 0.08 and \
        all(abs(t[2] / v - 1) < 0.02 for t, v in zip(one, want))


# ------------------------------------------------------------------ 3. what our side and n's have in common, planes in
def common(k, f):
    """nats that all beyond the one plane and all beyond the other have in common; gap 1"""
    out, inn, z = outward(1e-2, 0.2, 0.4 / k, 8 / k), [], 0.005
    while z < 0.5:
        inn.append(z)
        z += max(1e-2, 0.2 * z)
    inn = np.array(inn)
    inn *= (0.5 - (inn[-1] - inn[-2]) / 2) / inn[-1]
    inn[0] = 0.005
    z = np.r_[-(0.5 + out)[::-1], -0.5 + inn, (0.5 - inn)[::-1], 0.5 + out]
    b, w = grid(z)
    X, P = spreads(lawm(k * k * w + well(z, b, f), b, b[0], b[-1]), w)
    a, n = len(out), len(z)
    s = lambda i: share(X[i, i], P[i, i])
    return s(slice(0, a)) + s(slice(n - a, n)) - s(slice(a, n - a))


def k7():
    """with the planes in, all beyond ours and all beyond n's have 1.8 g/l more in common than in a level
    depth: 3e-8; 4e-11 of it at g =
    1.2 r.  A kind's number is 1.31e-3 nats (print's), five kinds 0.0094 bits a volume over g^3; under the hole
    0.023, 0.005, 7e-5"""
    ks = np.array([0.1, 0.2, 0.3, 0.45, 0.6, 0.8, 1, 1.3, 1.7, 2.2, 3, 4])
    lev = np.array([common(k, held(1e9)) for k in ks])
    more = np.array([common(k, held(1e4, 1.0)) for k in ks]) - lev
    from scipy.interpolate import CubicSpline
    K = np.linspace(0, 4, 2001)
    tot = lambda y: float(np.trapezoid(CubicSpline(np.r_[0, ks], np.r_[0, ks**2 * y])(K), K)) / (2 * PI**2)
    kap, c = tot(lev), tot(more) / tot(lev) * 1e4
    five = 5 * kap / L2
    under = [five * 4 / 3 * PI / g**3 for g in (1.2, 2, 8.4)]
    OUT["kappa; five kinds, bits; under the hole at 1.2, 2, 8.4 r; the planes add c g/l, c; at 1.2 and 8.4 r"] = (
        kap, five, under, c, [(c * 1.2 * r / l, c * 8.4 * r / l) for r, l in zip(RH, ELL)])
    return abs(kap / 1.31e-3 - 1) < 0.01 and abs(c - (1.84 if not m("k7") else 1.0)) < 0.05 and abs(under[0] -
        0.0229) < 3e-4


def k8():
    """the boost rules a cut, not a pair with a gap: were the rule of 'beyond our plane and beyond n's' the sum
    of the two sides' own boosts,
    they would have nothing in common.  They have (k g = 0.3: 0.11 nats).  Each side alone is a half, and is ruled"""
    v = common(0.3, held(1e9))
    OUT["nats in common at k g = 0.3"] = v
    return v > (0.1 if not m("k8") else 0.2)


def k9():
    """whole states: 1 - overlap^2 = 9/(16 pi^2 (k l)^2), so any one reading of a wave tells them apart by at
    most 1.5e-9; 2.4e-12 over
    chance.  By hand: the double sum over the depth's waves is 2 in these units; tried by a plain sum"""
    a = np.linspace(-9, 9, 721)
    d = a[1] - a[0]
    A, B = np.meshgrid(a, a)
    two = float(np.sum(1 / (np.cosh(A) + np.cosh(B)) ** 2)) * d * d
    part = 9 * two / (32 * PI**2) * (1 if not m("k9") else 2)
    tell = [0.5 * math.sqrt(part) * r / l for r, l in zip(RH, ELL)]
    OUT["over chance"] = tell
    return abs(two - 2) < 1e-3 and abs(part - 9 / (16 * PI**2)) < 1e-4 and abs(tell[0] - 1.52e-9) < 2e-11


# ------------------------------------------------------------------ 4. which move is it?
def k10():
    """exact: gravity's held waves in the bare depth (V = 15/4Z^2, Z = l + depth, no plane) obey the boost that
    holds the dome x^2 + Z^2 =
    R^2 in place: one of the fifteen that the three walls leave, so one of the bulk's 36.  Near our place it is the
    straight boost but
    for r/l"""
    import sympy as sp
    t, x, y, u, Z, R, e = sp.symbols("t x y u Z R e", positive=True)
    f = sp.Function("f")(t, x, y, u, Z)
    c = sp.Rational(15, 4) if not m("k10") else sp.Rational(15, 4) * (1 + sp.Symbol("q") / Z)
    law = lambda g: -sp.diff(g, t, 2) + sum(sp.diff(g, v, 2) for v in (x, y, u, Z)) - c / Z**2 * g
    s = x**2 + y**2 + u**2 + Z**2
    B = lambda g: ((R**2 - t**2 - s) * sp.diff(g, t) - 2 * t * (x * sp.diff(g, x) + y * sp.diff(g, y) + u * sp.diff(g, u)
                                                                + Z * sp.diff(g, Z)) - 3 * t * g) / (2 * R)
    left = sp.expand(law(B(f)) - B(law(f)) + 2 * t / R * law(f))
    exact = sp.simplify(left) == 0
    near = [((R**2 - t**2 - s) / (2 * R)), -t * Z / R, -t * x / R]
    sub = {t: e * t, x: e * x, y: e * y, u: e * u, Z: R + e * Z}
    lead = [sp.series(sp.expand(v.subs(sub, simultaneous=True)), e, 0, 2).removeO() for v in near]
    return exact and [sp.simplify(a - b) for a, b in zip(lead, (-e * Z, -e * t, 0))] == [0, 0, 0]


def k11():
    """numbers: heat doesn't spoil the lowest state for waves as long as the hole (it would take 2.7e14; 1.1e13
    K); weight does: an energy E
    within r bends the depth by (r/distance)^2, 2e-8; 3e-11 only from 7,000; 180,000 r on.  The patch is 0.21 N"""
    warm = [2.28987e-3 / r for r in RH]
    far = [math.sqrt(l / (1.5 * r)) for r, l in zip(RH, ELL)]
    OUT["heat, K; how far off in r"] = (warm, far)
    return abs(warm[0] / 2.69e14 - 1) < 0.01 and abs(far[0] - (7230 if not m("k11") else 85)) < 60 and \
        abs(far[1] / 1.835e5 - 1) < 0.01 and abs((4 / 3 * PI) / (2 * PI**2) - 0.212) < 1e-3


# ------------------------------------------------------------------ 5. the half-turn field of five
def hand(k, mf, reach=1.0):
    """one letter on nodes, one between; cut at our plane; share and odds own, bits"""
    top = max(k, reach)
    hp = outward(1e-3 / top, 0.09, 0.15 / k, 12 / k)
    z = np.r_[-hp[::-1], hp]
    b, w = grid(z)
    n = len(z)
    N, pos = 2 * n - 1, np.empty(2 * n - 1)
    pos[0::2], pos[1::2] = z, (z[1:] + z[:-1]) / 2
    pos -= hp[0] / 2
    H, i = np.zeros((N, N)), np.arange(n - 1)
    H[2 * i + 1, 2 * i + 2] = (b + k / 2) / np.sqrt(b * w[1:])
    H[2 * i + 1, 2 * i] = (k / 2 - b) / np.sqrt(b * w[:-1])
    H = H + H.T + np.diag(mf(pos) * (-1.0) ** np.arange(N))
    e, U = np.linalg.eigh(H)
    R = pos > 0
    U, x = U[:, e < 0][R], pos[R]
    G, K = U @ U.T, PI * H[np.ix_(R, R)] * (x[:, None] + x)
    v = np.clip(np.linalg.eigvalsh(G), 1e-16, 1 - 1e-16)
    s = -float(np.sum(v * np.log(v) + (1 - v) * np.log1p(-v)))
    q = np.linalg.eigvalsh(K)
    return s / L2, (float(np.sum(G * K)) + float(np.sum(np.logaddexp(0, -q))) - s) / L2


def k12():
    """weightless: the boost, at any depth (the bend drops out; the grid's own odds 7e-4).  1.3 keV, 4.4 of the
    least l's bend: 0.006 bits at
    worst IF its sign is alike on both sides of the cut.  The hand that our plane holds turns its sign there
    (HAND-884, 1): then 0.57,
    0.36, 0.028 bits at k l = 0.03, 1, 10; 6e-16 at the hole"""
    M, tab = 4.394, []
    for k in (0.1, 1.0, 10.0, 30.0):
        lev = hand(k, lambda z: M + 0 * z, M)
        alike = hand(k, lambda z: M / (1 + np.abs(z)), M)
        edge = hand(k, lambda z: M * np.sign(z) / (1 + (np.abs(z))) if not m("k12") else M / (1 + np.abs(z)), M)
        tab.append((k, alike[1] - lev[1], edge[0] - lev[0], edge[1] - lev[1]))
    none = hand(1.0, lambda z: 0 * z)[1]
    OUT["hand: k l; odds, sign alike; sign turned at our plane: share over level, odds"] = tab
    OUT["hand, weightless; and with its edge at the hole"] = (none, tab[-1][3] * 900 * (RH[0] / ELL[0]) ** 2)
    return none < 1e-3 and all(t[1] < 0.007 for t in tab) and abs(tab[1][3] - 0.36) < 0.01 and abs(tab[2][3] -
        0.028) < 0.002 and \
        abs(tab[0][3] - 0.55) < 0.02


# ------------------------------------------------------------------ 6. a ball on our plane
def ball(x, na, l=0):
    """half ball of radius 1 = x l round a spot of our plane; nodes in radius and angle, no waves cut off; v =
    radius^1/2 x (sky x wave)"""
    d, h, z = [], 0.02, 0.01
    while z < 3.2:
        d.append(z)
        z += h
        h = min(1.35 * h, 0.13 if z < 1.2 else 0.35)
    d = np.array(d)
    inn = 1 - d[d < 0.98]
    rho, ni = np.r_[inn[::-1], 1 + d], len(inn)
    nr = len(rho)
    ed = np.r_[0, (rho[1:] + rho[:-1]) / 2, 0]
    ed[ni], ed[-1] = 1, 2 * rho[-1] - ed[-2]
    w, da = np.diff(ed), PI / 2 / na
    al = (np.arange(na) + 0.5) * da
    s = 1 / np.sqrt(np.repeat(w, na) * da)

    def build(be, xx):
        n = nr * na
        A = np.zeros((n, n))
        for i in range(nr):
            B = be(rho[i]) * w[i]
            for j in range(na):
                p = i * na + j
                v = (-0.25 + l * (l + 1) / math.cos(al[j]) ** 2) / rho[i] ** 2
                if xx:
                    v += 15 / 4 * xx * xx / (1 + xx * rho[i] * math.sin(al[j])) ** 2
                    A[p, p] -= 1.5 * xx * B / rho[i] if j == 0 else 0
                A[p, p] += B * da * v
                c = B / rho[i] ** 2 / da
                if j < na - 1:
                    A[p, p] += c
                    A[p + 1, p + 1] += c
                    A[p, p + 1] -= c
                    A[p + 1, p] -= c
                elif l == 0:
                    A[p, p] += 2 * c
                if i < nr - 1:
                    c, q = be(ed[i + 1]) * da / (rho[i + 1] - rho[i]), p + na
                    A[p, p] += c
                    A[q, q] += c
                    A[p, q] -= c
                    A[q, p] -= c
                else:
                    A[p, p] += be(ed[i + 1]) * da / w[i]
        return A * s[:, None] * s
    a, out = ni * na, []
    be = lambda r: PI * (1 - min(r, 1) ** 2) * (1 if not m("k13") else 0.8)
    for xx in (0.0, x):
        X, P = spreads(build(lambda r: 1.0, xx), np.ones(nr * na))
        X, P = X[:a, :a], P[:a, :a]
        N, M = np.repeat([be(r) for r in rho[:ni]], na), build(be, xx)[:a, :a]
        S = share(X, P)
        out.append((S / L2, (0.5 * float(np.sum(N * np.diag(P)) + np.sum(M * X)) + free(N, M) - S) / L2))
    return out[1][0], out[1][1] - out[0][1]


def k13():
    """a ball of radius 3 l, no turning about its spot: odds 0.011 bits, by another grid and with no waves cut
    off.  The bits it shares have no
    end: they grow as the grid gets finer"""
    a, b = ball(3.0, 9), ball(3.0, 13)
    OUT["ball at 3 l: share, odds; the same on a finer grid"] = (a, b)
    return 0.008 < a[1] < 0.013 and 0.009 < b[1] < 0.013 and b[0] > a[0] + 0.3


def k14():
    """all five kinds and all waves together, cut halfway in a gap g = 1.2 r, against the boost with the
    planes' own pulls in it: one bit under
    a cube 6e-12; 1.1e-8 m wide, so 1e-17; 2e-23 bits under the hole's width"""
    ks, l = np.array([0.05, 0.1, 0.2, 0.35, 0.5, 0.75, 1, 1.4]), 60.0
    y = [k * k * l * l * cut(held(k * l, k), g=k, hmin=1e-3 * min(1, k), span=11.0)[1] for k in ks]
    I = float(np.trapezoid(np.r_[0.24, y, 0], np.r_[0, ks, 3.0]))
    unit = 2 * PI**2 / 5 / I
    cube = [(unit * 1.2 * r * l * l) ** (1 / 3) for r, l in zip(RH, ELL)]
    under = [4 / 3 * PI * r**2 / (1.2 * unit * l * l) for r, l in zip(RH, ELL)]
    OUT["one bit: cube, m; under the hole, bits"] = (unit, cube, under)
    return 40 < unit < 80 and abs(cube[0] / (6.2e-12 if not m("k14") else 6.2e-11) - 1) < 0.08


def k15():
    """the bulk moving, by hand: let the planes' pulls c(t) change in time as they like.  The wave's energy
    form changes by at most |c'|/2k of
    itself a time, so every reading's spread stays within exp(+- (all changes of c, up and down)/2k) of the moment's
    own lowest state's.
    Tried on an even grid: pulls that swing by all of themselves, four times, below, at and above the wave's own
    double beat"""
    def spoil(beat, c0=0.2, h=0.1, n=160, dt=0.008):
        T = 8 * PI / beat
        N, a0 = int(round(T / dt)), np.full(n, 2 / h**2 + 1.0)
        dt, c = T / N, lambda t: c0 * (1 + math.sin(beat * t)) / 2 / h
        o = np.full(n - 1, 1 / h**2)

        def low(t):
            a = a0.copy()
            a[n // 2] -= c(t)
            return spreads(np.diag(a) - np.diag(o, 1) - np.diag(o, -1), np.ones(n))
        q, p = np.hstack([np.eye(n), np.zeros((n, n))]), np.hstack([np.zeros((n, n)), np.eye(n)])
        q = q + p * dt / 2
        for j in range(N):
            f = -a0[:, None] * q
            f[n // 2] += c((j + 0.5) * dt) * q[n // 2]
            f[1:] += q[:-1] / h**2
            f[:-1] += q[1:] / h**2
            p = p + f * dt
            q = q + p * dt * (1 if j < N - 1 else 0.5)
        X, P = low(0)
        G = np.vstack([q, p])
        G = G[:, :n] @ X @ G[:, :n].T + G[:, n:] @ P @ G[:, n:].T
        X, P = low(T)
        Li = np.linalg.inv(np.linalg.cholesky(np.block([[X, 0 * X], [0 * X, P]])))
        e = np.linalg.eigvalsh(Li @ G @ Li.T)
        return max(math.log(e[-1]), -math.log(e[0])), 4 * 2 * c0 / 2 / (1 - c0 / 2) * (1 if not m("k15") else 0.1)
    tab = [(b, *spoil(b)) for b in (0.5, 2.2, 5.0)]
    OUT["pulls that swing: beat; ln by which spreads are off; bound"] = tab
    OUT["at the hole, one full swing of both pulls adds at most"] = [3 * r / l for r, l in zip(RH, ELL)]
    return all(t[1] < t[2] for t in tab) and tab[1][1] > 5 * tab[0][1]


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14, k15]


def run(kind):
    global MUT
    bad = 0
    for f in CHECKS:
        t0, MUT = time.time(), (f.__name__ if kind == "mutants" else None)
        try:
            ok = bool(f())
        except ArithmeticError:
            ok = False
        good = ok if kind == "self" else not ok
        bad += not good
        word = {("self", True): "ok    ", ("self", False): "FAIL  "
            "", ("mutants", True): "caught", ("mutants", False): "MISSED"}[kind, good]
        print(word, f.__name__, "%.1fs" % (time.time() - t0), " "
            "".join(f.__doc__.split())[:140] if kind == "self" else "", flush=True)
    MUT = None
    print(kind, len(CHECKS) - bad, "of", len(CHECKS))
    return bad


def words():
    """in the record the changes are worked in: each old text is gone from its page, or stands once"""
    text, bad, n = open(os.path.join(HERE, "..", "CHECK-SHEETS-904.md"), encoding="utf-8").read(), 0, 0
    for page, row in re.findall(r"^\| \*\*In `([^`]+)`:\*\* \| (.*) \|$", text, re.M):
        path = os.path.join(HERE, "..", page)
        body = open(path, encoding="utf-8").read()
        flat = " ".join(body.split())
        for old, _ in re.findall(r"«(.*?)» → «(.*?)»", row):
            n += 1
            c = max(body.count(old.replace("¦", "|")), flat.count(old.replace("¦", "|")))
            if c > 1:
                bad += 1
                print("stands", c, "times:", old)
    long = [i + 1 for i, l in enumerate(text.splitlines()) if len(l) > 121 and not l.startswith("|")]
    print("words", n - bad, "of", n, "; lines", len(text.splitlines()), "; too long:", long)
    return bad + len(long)


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--words" in a:
        sys.exit(bool(words()))
    bad = 0
    if "--mutants" not in a:
        bad += run("self")
        if "--selftest" not in a:
            for k, v in OUT.items():
                print("*", k, ":", v)
    if "--selftest" not in a and "--numbers" not in a:
        bad += run("mutants")
    sys.exit(bool(bad))
