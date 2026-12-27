#!/usr/bin/env python3
"""waist_813.py -- the other party's waist test, checked and run on sheets that may bend.  Page: WAIST-813.md.

Own derivation and code; only W9 loads the record's own operator (check_links_781.py, by path) to run it as it stands.
Units: a = 1 the throat's radius, c = 1, s = 1 half a plane's push; holds K in s a for both sheets (over nought: held),
rates^2 in (c/a)^2.  b: the lines' field in the throat (676's law).  Pulls keep their place and strength: a pressure
P(r) on each bit of room as seen from above, f = r^2 P.
The still sheet: r = 1 + x^2, T = sqrt(r^4 + b^2), T sin(psi) = c(r) = sqrt(1 + b^2) + (integral of f from 1 to r).
Its second change, from sqrt(det(g + F)): u the shift along the normal, chi the lines' stream (a patch loses L chi).
Two ways to solve: thin steps in x with a banded matrix; and the backward (Riccati) equation with its own step control.
  exact:    W1's sum, W3's formula, W10's rule and m = 5.     computed: W2 to W12.
  read:     l, r_h, L0, the loss rate, their F, the record's own holds (compared in W2, W9).
  assumed:  thin sheets, pulls that don't answer to the gap (weights in W9 do), the gap at rest held far out.
Run: python3 waist_813.py [--selftest | --mutants]
"""

import glob
import importlib.util
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.dont_write_bytecode = True

import numpy as np
from numpy.polynomial import Polynomial as Poly
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp
from scipy.linalg import eig_banded, solve_banded
from scipy.optimize import brentq
from scipy.special import erf

PI, G3 = math.pi, leggauss(3)
ELL, A0 = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)
TWO = ((1.5, 4.0), (2.0, 4.3))
RECORD = "/home/user/*/research/warp-drive/docket68/lemmas/check_links_781.py"


# ------------------------------------------------------------ how a pull is spread: f, its integral from 1, its slope
class Shell:
    """sine squared between p and q"""

    def __init__(s, p, q):
        s.p, s.q, s.w, s.brk = p, q, 2 * PI / (q - p), (p, q)

    def on(s, r, y):
        return np.where((r > s.p) & (r < s.q), y, 0.0)

    def f(s, r):
        return s.on(r, (1 - np.cos(s.w * (r - s.p))) / 2)

    def df(s, r):
        return s.on(r, s.w * np.sin(s.w * (r - s.p)) / 2)

    def I(s, r):
        t = np.clip(r, s.p, s.q) - s.p
        return t / 2 - np.sin(s.w * t) / 2 / s.w


class Edge:
    """theirs: P = (1 - u)^2 (1 + m u), u = (r - 1)/w, nought beyond u = 1, the same law going on inward"""

    def __init__(s, m, w=0.04):
        u = Poly([0, 1.0])
        s.w, s.brk, s.P = w, (1 + w,), (1 - u) ** 2 * (1 + m * u)
        F = s.P * (1 + w * u) ** 2
        s.F, s.J, s.D = F, F.integ() * w, F.deriv() / w

    def f(s, r):
        u = (r - 1) / s.w
        return np.where(u < 1, s.F(np.minimum(u, 1)), 0.0)

    def df(s, r):
        u = (r - 1) / s.w
        return np.where(u < 1, s.D(np.minimum(u, 1)), 0.0)

    def I(s, r):
        return s.J(np.minimum((r - 1) / s.w, 1))


class Even:
    """the record's: P even through the waist, falling round r = 1.2 over some 0.1"""

    brk = (1.1, 1.3, 1.6, 2.2)

    def __init__(s):
        s.g = 1 + np.linspace(0, 1, 3001) * 1.4
        x, w = leggauss(5)
        h = s.g[1] - s.g[0]
        s.t = np.r_[0, np.cumsum((s.f(s.g[:-1, None] + h * (1 + x) / 2) * w).sum(1) * h / 2)]

    def f(s, r):
        return r * r * 0.5 * (1 - np.tanh((np.minimum(r, 9) - 1.2) / 0.1))

    def df(s, r):
        return 2 * s.f(r) / r - r * r * 5 / np.cosh((np.minimum(r, 9) - 1.2) / 0.1) ** 2

    def I(s, r):
        r = np.minimum(np.asarray(r, float), s.g[-1])
        i = np.minimum(((r - 1) / (s.g[1] - s.g[0])).astype(int), len(s.g) - 2)
        h = r - s.g[i]
        return s.t[i] + h * s.f(s.g[i] + h / 2)


class Bell:
    def __init__(s, r0, w):
        s.r0, s.w, s.brk = r0, w, (r0, r0 + 4 * w)

    def f(s, r):
        return np.exp(-(((r - s.r0) / s.w) ** 2) / 2)

    def df(s, r):
        return -(r - s.r0) / s.w**2 * s.f(r)

    def I(s, r):
        k = s.w * math.sqrt(2)
        return s.w * math.sqrt(PI / 2) * (erf((r - s.r0) / k) - erf((1 - s.r0) / k))


class Mix:
    """share x of the whole pull in B, the rest in A"""

    def __init__(s, A, B, x):
        far = np.array(1e3)
        s.A, s.B, s.p, s.q = A, B, (1 - x) / float(A.I(far)), x / float(B.I(far))
        s.brk = (*A.brk, *B.brk)

    def f(s, r):
        return s.p * s.A.f(r) + s.q * s.B.f(r)

    def df(s, r):
        return s.p * s.A.df(r) + s.q * s.B.df(r)

    def I(s, r):
        return s.p * s.A.I(r) + s.q * s.B.I(r)


# ------------------------------------------------------------ the still neck and its second change
class Neck:
    def __init__(s, b, load, D0, n=120, R=400.0, tied=False):
        s.b, s.load, s.R, s.c0, s.tied = b, load, R, math.sqrt(1 + b * b), tied
        p = np.sqrt(np.array(sorted({1.0, 6.0, 30.0, R, *load.brk})) - 1)
        s.X = np.unique(np.concatenate([np.linspace(i, j, n + 1) for i, j in zip(p[:-1], p[1:])]))
        h = np.diff(s.X)[:, None]
        s.x, s.w, s.y = s.X[:-1, None] + h * (1 + G3[0]) / 2, h * G3[1] / 2, (1 + G3[0]) / 2
        s.h, s.r = h, 1 + s.x**2
        s.J, s.all, s.A = load.I(s.r), float(load.I(np.array(1e3))), 0.0
        s.q = (s.r - 1) * (s.r + 1) * (s.r**2 + 1)
        if D0:
            hi = 0.5
            while s.gap(hi) < D0:
                hi *= 1.5
            s.A = brentq(lambda A: s.gap(A) - D0, 0, hi, xtol=1e-14, rtol=1e-14)
        s.F = 4 * PI * s.A * s.all
        c, r = s.c0 + s.A * s.J, s.r
        root = np.sqrt(s.q - s.A * s.J * (2 * s.c0 + s.A * s.J))
        s.T, s.f, s.df = np.sqrt(r**4 + b * b), s.A * load.f(r), s.A * load.df(r)
        s.sn, s.zr, s.ds, s.dP = c / s.T, c / root, 2 * s.x * s.T / root, s.df - 2 * s.f / r  # dP: r^2 P'

    def gap(s, A):
        v = s.q - A * s.J * (2 * s.c0 + A * s.J)
        if (v <= 0).any():
            return 1e3
        return 2 * (((s.c0 + A * s.J) / np.sqrt(v) * 2 * s.x * s.w).sum() + (s.c0 + A * s.all) / s.R)

    def rigid(s):
        """K = -(8 pi/3) int r^2 z' P' dr"""
        return -8 * PI / 3 * (s.zr * s.dP * 2 * s.x * s.w).sum()

    def bands(s, l):
        L, n = l * (l + 1.0), len(s.X)
        uu, uc, cc, pu, pc = change(s.b, s.r, s.T, s.sn, s.f, s.dP, L)
        phi, dph = (1 - s.y, 0 * s.x + s.y), (-1 / s.h / s.ds, 1 / s.h / s.ds)
        A, M, J, e = np.zeros((4, 2 * n)), np.zeros((4, 2 * n)), s.ds * s.w, 2 * np.arange(n - 1)

        def put(B, i, j, v):
            if j >= i:
                np.add.at(B, (3 + i - j, e + j), (v * J).sum(1))

        for i in (0, 1):
            for j in (0, 1):
                pp, dd = phi[i] * phi[j], dph[i] * dph[j]
                put(A, 2 * i, 2 * j, uu * pp + pu * dd)
                np.add.at(M, (3, e + 2 * i), (s.T * pp * J).sum(1))
                put(A, 2 * i + 1, 2 * j + 1, cc * pp + pc * dd)
                np.add.at(M, (3, e + 2 * i + 1), (pc * pp * J).sum(1))
                put(A, 2 * i, 2 * j + 1, uc * pp)
                put(A, 2 * i + 1, 2 * j, uc * pp)
        A[3, 2 * n - 2] += s.R * (l + 1)
        A[3, 2 * n - 1] += L * l / s.R
        if s.tied:
            A[3, 1::2] += 1e12
        return A, M[3]

    def hold(s):
        """hold against moving the throat off when the sheets and their lines may give as they like"""
        A, n = s.bands(1)[0], 2 * len(s.X)
        full, e = np.zeros((7, n)), np.zeros(n)
        full[:4], e[0] = A, 1
        for k in (1, 2, 3):
            full[3 + k, : n - k] = A[3 - k, k:]
        return 8 * PI / 3 / solve_banded((3, 3), full, e)[0]

    def low(s, l=1, k=1):
        """the k lowest rates^2 for l lobes, both sheets alike (round: the lines keep their count)"""
        A, m = s.bands(l)
        if l == 0:
            A, m = np.array([A[1, ::2], A[3, ::2]]), m[::2]
        q, K = 1 / np.sqrt(m), len(A) - 1
        for d in range(K + 1):
            A[K - d, d:] *= q[d:] * q[: len(q) - d]
        v = eig_banded(A, eigvals_only=True, select="i", select_range=(0, k - 1))
        return v if k > 1 else float(v[0])


def change(b, r, T, sn, f, dP, L):
    """the second change's factors: u u, u chi, chi chi, (du/ds)^2, (dchi/ds)^2"""
    k2 = -sn / r
    k1 = (2 * sn * r**3 / T - f) / T
    D1 = 2 * k1 * T * T + 4 * k2 * r**4
    uu = (r**4 * (k1 * k1 + 6 * k2 * k2 + 8 * k1 * k2) + (k1 * b) ** 2 + L * r * r) / T - D1**2 / 4 / T**3
    uu = uu - sn * dP + f * (k1 + 2 * k2)
    return uu, b * L * (D1 / 2 / T**3 - 2 * k1 / T), L * L * r**4 / T**3, T, L * r * r / T


# ------------------------------------------------------------ second way
def back(N, lam=0.0, l=1, tol=1e-9):
    """from far out to the throat: (T du/ds, chi's) = -S (u, chi).  S at the throat, by step control"""
    L, A, one = l * (l + 1.0), N.A, np.array(1.0)

    def rhs(x, S):
        r = 1 + x * x
        v = np.array(r)
        J, f = A * float(N.load.I(v)), A * float(N.load.f(v))
        T = math.sqrt(r**4 + N.b**2)
        ds = 2 * T / math.sqrt(4 - 2 * N.c0 * A * float(N.load.f(one)))
        if x > 1e-7:
            ds = 2 * x * T / math.sqrt((r - 1) * (r + 1) * (r * r + 1) - J * (2 * N.c0 + J))
        dP = A * float(N.load.df(v)) - 2 * f / r
        uu, uc, cc, pu, pc = change(N.b, r, T, (N.c0 + J) / T, f, dP, L)
        p, h, c = S
        uu, cc = uu - lam * T, cc - lam * pc
        return [
            ds * (p * p / pu + h * h / pc - uu),
            ds * (p * h / pu + h * c / pc - uc),
            ds * (h * h / pu + c * c / pc - cc),
        ]

    S = [N.R * (l + 1), 0.0, L * l / N.R]
    P = sorted({0.0, math.sqrt(N.R - 1), *[math.sqrt(p - 1) for p in N.load.brk]}, reverse=True)
    for i, j in zip(P[:-1], P[1:]):
        o = solve_ivp(rhs, (i, j), S, method="LSODA", rtol=tol, atol=1e-10)
        if not o.success or not np.isfinite(o.y).all():
            raise ArithmeticError("a shake with the throat held still grows")
        S = o.y[:, -1]
    return S


def hold2(N):
    p, h, c = back(N)
    return 8 * PI / 3 * (p - h * h / c)


def low2(N):
    def g(lam):
        p, h, c = back(N, lam, tol=1e-8)
        return p - h * h / c

    return brentq(g, -20, -1e-3, xtol=1e-7)


def moved(N, d, hole=True):
    """the energy of both loaded sheets carried bodily by d against a pull that stays: second difference, no formula.
    hole: the pull goes on inside the hole, where the carried sheet comes to lie"""
    y, wy = leggauss(12)
    basis = [Poly.fromroots([g for g in G3[0] if g != p]) / np.prod([p - g for g in G3[0] if g != p]) for p in G3[0]]
    W = np.array([[(q.integ()(g) - q.integ()(-1)) for q in basis] for g in G3[0]])
    dz = N.zr * 2 * N.x
    step = (dz * N.w).sum(1)
    z = (np.cumsum(step) - step)[:, None] + (dz @ W.T) * N.h / 2
    P = lambda r: N.A * N.load.f(r) / r**2 * (hole | (r >= 1))
    r = N.r[..., None]
    diff = (P(np.sqrt(r * r + d * d + 2 * r * d * y)) * wy / 2).sum(-1) - P(N.r)
    return 2 * 2 / d**2 * (4 * PI * N.r**2 * z * diff * 2 * N.x * N.w).sum()


def rule(b, load, A=1.0):
    """the weak-pull rule: (8 pi/3) sqrt(1 + b^2) times the sum over all falls of the pressure x r^2/sqrt(r^4 - 1)"""
    x, w = leggauss(40)
    P, out = sorted({0.0, 7.0, *[math.sqrt(p - 1) for p in load.brk]}), 0.0
    for i, j in zip(P[:-1], P[1:]):
        e = np.linspace(i, j, 9)
        for p, q in zip(e[:-1], e[1:]):
            X = (p + q) / 2 + (q - p) / 2 * x
            r = 1 + X * X
            out += ((load.df(r) - 2 * load.f(r) / r) * 2 / np.sqrt((r + 1) * (r * r + 1)) * w).sum() * (q - p) / 2
    return -8 * PI / 3 * math.sqrt(1 + b * b) * A * out


def case(q, m, D=8.4, x=0.002, **k):
    return Neck(1.25, Mix(Shell(*q), Edge(m), x), D, **k)


def turns(q, D, l=1, hi=100.0, n=60):
    """the m from which a shake with l lobes grows"""
    lo = 0.0
    if case(q, hi, D, n=n).low(l) > 0:
        return None
    for _ in range(18):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if case(q, m, D, n=n).low(l) > 0 else (lo, m)
    return hi


def share(q, B, D=8.4):
    return math.exp(
        brentq(lambda y: Neck(1.25, Mix(Shell(*q), B, math.exp(y)), D, 90).hold(), -18, -1.5, xtol=1e-3)
    )


# ------------------------------------------------------------ checks
def w1(mut=False):
    """wall loss: g = ln(F/0.90) r_h/(rate x N x L0)"""
    g = lambda F, N: [math.log(F / 0.9) * a / (0.0041738274 * N * 31.798912 * l) for a, l in zip(A0, ELL)]
    one, many, own = g(1.0, 1), g(1.0, 15), g(0.98216327**2 * 0.99397, 15 if not mut else 1)
    k = one[0] / own[0]
    ok = abs(one[0] / 1.012e-8 - 1) < 1e-3 and abs(one[1] / 1.572e-11 - 1) < 1e-3 and abs(k - 24.96) < 0.01
    ok = ok and abs(own[0] / 4.053e-10 - 1) < 1e-3 and abs(own[1] / 6.297e-13 - 1) < 1e-3
    say = "one perfect length %.3e, %.3e; fifteen %.3e, %.3e; fifteen with their losses %.3e, %.3e; one over that %.2f"
    return ok, say % (*one, *many, *own, k)


def w2(mut=False):
    """the neck with no pull is level, and the record's missing holds come out"""
    free = [Neck(1.25, Shell(*TWO[0]), 0, n) for n in (60, 240)]
    want = {(1.2, 2.2): 15.2, (1.5, 4.0): 0.832, (2.0, 4.3): 0.343, (3.0, 5.0): 0.090}
    got = {q: Neck(1.25 if not mut else 1.4, Shell(*q), 8.4).hold() for q in want}
    ok = abs(free[1].hold()) < 1e-3 and abs(free[1].gap(0) / (2.62205755 * free[1].c0) - 1) < 1e-7
    ok = ok and all(abs(-got[q] / want[q] - 1) < 0.01 for q in want)
    return ok, "no pull: %.0e, %.0e; missing at 8.4: %s" % (
        free[0].hold(), free[1].hold(), ", ".join("%.3g" % -v for v in got.values()))  # fmt: skip


def w3(mut=False):
    """their formula against the energy of sheets carried bodily"""
    out = []
    for q in TWO:
        for m in (0, 25):
            N = case(q, m, n=200)
            out.append((4 * moved(N, 0.001, not mut) - moved(N, 0.002, not mut)) / 3 / N.rigid())
    ok = all(abs(v - 1) < 1.0e-3 for v in out)
    return ok, "energy of a carried pair over the formula: %s" % ", ".join("%.5f" % v for v in out)


def w4(mut=False):
    """their four numbers"""
    want = {(0, 0): 109.04, (1, 0): 135.10, (0, 25): -14.92, (1, 25): -19.41}
    got = {k: case(TWO[k[0]], k[1] if not mut else 2 + k[1]).rigid() for k in want}
    f1 = [case(q, 0).A * float(case(q, 0).load.f(np.array(1.0))) / (2 / math.sqrt(1 + 1.25**2)) for q in TWO]
    ok, say = all(abs(got[k] - want[k]) < 0.011 for k in want), ", ".join("%+.2f" % v for v in got.values())
    return ok, "carried stiffly: %s. At m = 0 the edge bears %.2f, %.2f of all it can" % (say, *f1)


def w5(mut=False):
    """the stiff test passes shells that do slide off"""
    out = [(D, q, N.rigid(), N.hold()) for D in (8.4, 4.6) for q in TWO for N in [Neck(1.25, Shell(*q), D)]]
    ok = all(a > 0 > h for _, _, a, h in out) if not mut else all(a * h > 0 for _, _, a, h in out)
    return ok, "shell alone, stiff then free to bend: " + "; ".join("%.1f %s %+.2f, %+.4f" % v for v in out)


def w6(mut=False):
    """their cases with sheets and lines free to give, two ways, more and more points"""
    want, say, ok = {0: (55.55, 63.14), 25: (-43.73, -53.41)}, [], True
    for i, q in enumerate(TWO):
        for m in (0, 25):
            v = [case(q, m, n=n, tied=mut).hold() for n in (30, 60, 120, 240)] + [hold2(case(q, m))]
            ok = ok and all(abs(x / want[m][i] - 1) < 2e-3 for x in v)
            say.append("%s m=%d %s; other way %.3f" % (q, m, " ".join("%.3f" % x for x in v[:4]), v[4]))
    return ok, "; ".join(say)


def w7(mut=False):
    """lowest rate^2, two ways, and how many ways of growing there are"""
    say, ok = [], True
    fold = [(-Neck(1.25, Shell(*q), 8.4, 240).low()) ** -0.5 for q in ((1.2, 2.2), *TWO, (3.0, 5.0), (4.0, 8.0))]
    say.append("shells alone, e-fold %s clocks" % ", ".join("%.1f" % v for v in fold))
    for q in TWO:
        N, alone, calm = case(q, 25 if not mut else 4), Neck(1.25, Shell(*q), 8.4), case(q, 0)
        v = N.low(k=2)
        two = low2(N) if v[0] < -1e-2 else float("nan")
        ok = ok and abs(two / v[0] - 1) < 1e-3 and v[1] > 0 and calm.low() > 0 and v[0] < 100 * alone.low()
        row = (q, calm.low(), v[0], two, v[1], abs(v[0]) ** -0.5, alone.low(), (-alone.low()) ** -0.5)
        say.append(
            "%s m=0 %.0e (the box's own), m=25 %.4f, other way %.4f, next %.0e, e-fold %.2f; shell alone %.5f, %.1f"
            % row
        )
    return ok, "; ".join(say)


def w8(mut=False):
    """where m turns it: sideways two ways, stiff, and round by two roads"""
    say, ok = [], True
    for q, near, want in zip(TWO, (4.967, 4.994), (4.328, 4.234)):
        m1 = brentq(lambda m: case(q, m, n=60).hold(), 3, 7, xtol=1e-5)
        m2 = brentq(lambda m: hold2(case(q, m)), 3, 7, xtol=1e-4)
        ms = brentq(lambda m: case(q, m).rigid(), 5, 20)
        m4 = brentq(lambda m: case(q, m, 4.6, n=60).hold(), 3, 7, xtol=1e-5)
        lob = [turns(q, 8.4, l) for l in (0, 2, 3, 4)]

        def slope(m):  # lines and load kept, the throat's radius moved: the rest gap has to fall as it widens
            N, D = case(q, m), []
            for a in (0.999, 1.001):
                B = 1.25 * (a * a if mut else 1)  # mutant: the field kept and not the lines
                x, w = leggauss(24)
                P = sorted({0.0, 1.5, 4.0, math.sqrt(400 - a), *[math.sqrt(p - a) for p in N.load.brk]})
                I0, c0, tot = float(N.load.I(np.array(a))), math.sqrt(a**4 + B * B), 0.0
                for i, j in zip(P[:-1], P[1:]):
                    e = np.linspace(i, j, 13)[:, None]
                    X = (e[1:] + e[:-1]) / 2 + (e[1:] - e[:-1]) / 2 * x
                    r = a + X * X
                    J = N.A * (N.load.I(r) - I0)
                    v = (r - a) * (r + a) * (r * r + a * a) - J * (2 * c0 + J)
                    tot += ((c0 + J) / np.sqrt(v) * 2 * X * w * (e[1:] - e[:-1]) / 2).sum()
                D.append(2 * (tot + (c0 + N.A * (N.load.I(np.array(1e3)) - I0)) / 400))
            return D[1] - D[0]

        m0 = brentq(slope, 3, 7) if slope(3) * slope(7) < 0 else 99.0
        ok = ok and abs(m1 - want) < 0.01 and abs(m2 - m1) < 0.002 and abs(m4 - near) < 0.01 and m0 > m1
        ok = ok and abs(m0 - lob[0]) < 0.02 and ms > 10
        row = (q, m1, m2, ms, m4, lob[0], m0, ", ".join("%.1f" % v for v in lob[1:]))
        say.append(
            "%s sideways %.3f, other way %.3f (stiff %.2f; at 4.6 %.3f); round %.3f, by the still shapes %.3f; 2, 3, 4 "
            "lobes %s" % row
        )
    return ok, "; ".join(say)


def w9(mut=False):
    """the record's own operator, with more points; dead shells, and weights that answer"""
    here = os.path.dirname(os.path.abspath(__file__))
    path = glob.glob(os.path.join(here, "check_links_781.py")) + glob.glob(RECORD)
    if not path:
        return mut, "the record's script isn't here"
    sp = importlib.util.spec_from_file_location("rec", path[0])
    rec = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(rec)
    old = rec.spread

    def edge(m):
        E = Edge(m)
        return E.f, E.df

    say, ok = [], True
    rec.spread = lambda spot, cut: edge(spot[1]) if spot[0] == "edge" else old(spot, cut)
    for q, want in zip(TWO, ((55.55, -43.73), (63.14, -53.41))):
        for m, y in zip((0, 25), want):
            N = rec.Neck(1.25, ("shell", *q), 0, 440)
            k = (N.g * N.dr).sum() / (edge(m)[0](N.r) * N.dr).sum() * 0.002 / 0.998
            v = rec.side(rec.dead(1.25, 8.4, ("mix", ("shell", *q), ("edge", m), k), n=440))
            ok = ok and abs(v / y - 1) < 5e-3
            say.append("%.2f" % v)
    hold = []
    for m in (None, 0, 25 if not mut else 0):
        rec.spread = lambda spot, cut, m=m: edge(m) if spot[0] == "waist" and m is not None else old(spot, cut)
        W = rec.weights(1.4, 5.5, rec.WIDE, 0, 240, waist=0.015)
        hold.append((rec.side(W), rec.low(W, 0)))
    ok = ok and hold[0][0] > 0 and hold[1][0] > 0 and hold[2][0] < -50 and hold[2][1] < -1
    return ok, (
        "record's operator, m = 0 and 25: %s. Weights with 1.5 in 100 at the waist (b = 1.4, gap 5.5): even %+.2f, "
        "m=0 %+.1f, m=25 %+.1f (round, rate^2 %.1f)"
        % (", ".join(say), hold[0][0], hold[1][0], hold[2][0], hold[2][1])
    )


BELLS = {"%.4g/%.4g" % q: Bell(*q) for q in ((3.16, 0.84), (1.7, 0.5), (4.2, 1.1), (3.16, 0.77), (3.16, 0.7))}


def w10(mut=False):
    """the plain rule: exact for weak pulls, and how far it goes"""
    # a thin layer: int u^(-1/2) d/du[(1-u)^2 (1+m u)] du = (m - 2) 4/3 - 3 m 4/15, nought at m = 5
    thin = lambda m: (m - 2) * 4 / 3 - 3 * m * 4 / 15
    loads = {**{"%s-%s" % q: Shell(*q) for q in ((1.2, 2.2), *TWO, (3.0, 5.0))}, **BELLS}
    k, say, ok = (-1 if mut else 1), [], abs(thin(5)) < 1e-12
    for D, tol in ((4.24, 0.05), (4.6, 0.25), (8.4, None)):
        row = []
        for nm, L in loads.items():
            N = Neck(1.25, L, D, 240)
            v, w = N.hold() - Neck(1.25, L, 0, 240).hold(), k * rule(1.25, L, N.A)
            row.append("%s %+.4g/%+.4g" % (nm, float("%.3g" % v), float("%.3g" % w)))
            if tol and abs(w) > (5e-3 if D > 4.5 else 1e-4):
                ok = ok and abs(v / w - 1) < tol
        say.append("gap %.2f: %s" % (D, ", ".join(row)))
    m = [brentq(lambda m: rule(1.25, Mix(Shell(*q), Edge(m), 0.002)), 1, 20) for q in TWO]
    ok = ok and all(abs(v - 5.05) < 0.05 for v in m)
    return ok, "thin layer turns at m = 5; by the rule %.2f, %.2f. Hold computed/by the rule: %s" % (*m, "; ".join(say))


def w11(mut=False):
    """the share needed hangs on where the pull falls off"""
    say, ok = [], True
    for q, e in zip(TWO, (1.97e-3, 7.0e-4)):
        v = [share(q, Even())] + [share(q, Edge(0, w if not mut else 0.04)) for w in (0.5, 0.2, 0.04, 0.01)]
        ok = ok and abs(v[0] / e - 1) < 0.02 and 7 < v[3] / v[4] < 9 and v[1] / v[4] > 300
        N = Neck(1.25, Mix(Shell(*q), Even(), v[0]), 8.4)
        S, tiny = Neck(1.25, Mix(Shell(*q), Even(), 0.0), 8.4).hold(), []
        for B in (Even(), Edge(0)):
            T = Neck(1.25, Mix(Shell(*q), B, 1e-6), 8.4)
            tiny.append((T.hold() - Neck(1.25, Mix(Shell(*q), B, 0.0), 8.4).hold()) / rule(1.25, B, T.A * T.load.q))
        lose = S / rule(1.25, Shell(*q), Neck(1.25, Shell(*q), 8.4).A)
        ok = ok and all(1 < x < 1.15 for x in tiny) and lose > 2
        p, near = N.A * float(N.load.f(np.array(1.0))), share(q, Even(), 4.6)
        row = (q, v[0], p, near, ", ".join("%.1e" % x for x in v[1:]), *tiny, lose)
        say.append(
            "%s even to 1.2: %.2e, that is %.3f s at the edge (at 4.6 %.1e); theirs, m = 0, 0.5, 0.2, 0.04, 0.01 wide: "
            "%s. Over the rule: a little pull there gains %.2f, %.2f times, the shell loses %.1f times" % row
        )
    return ok, "; ".join(say)


def w12(mut=False):
    """a pass and a fail, both rising outward right at the edge, with the same share"""
    say, ok = [], True
    for q in TWO:
        for m, sign in ((4, 1), (5, -1)):
            N = case(q, m if not mut else 9 - m)
            up = N.A * float(N.load.df(np.array(1.0)) - 2 * N.load.f(np.array(1.0)))
            ok = ok and up > 0 and N.hold() * sign > 0 and (N.low() > 0) == (sign > 0)
            say.append("%s m=%d slope %+.1f hold %+.2f" % (q, m, up, N.hold()))
    for nm, sign in (("3.16/0.84", 1), ("1.7/0.5", 1), ("4.2/1.1", 1), ("3.16/0.77", -1), ("3.16/0.7", -1)):
        N = Neck(1.25, BELLS[nm], 8.4)
        P, up = N.A * float(N.load.f(np.array(1.0))), N.A * float(N.load.df(np.array(1.0)) - 2 * N.load.f(np.array(1.0)))
        ok = ok and up > 0 and N.hold() * sign > 0
        say.append("bell %s P %.3f slope %+.3f hold %+.2f" % (nm, P, up, N.hold()))
    E = Even()
    ok = ok and abs(float(E.df(np.array(1.0)) - 2 * E.f(np.array(1.0)))) < 0.4
    for x in (0.001, 0.003):
        say.append("even, %.3f: %+.2f, %+.2f" % (x, *[Neck(1.25, Mix(Shell(*q), E, x), 8.4).hold() for q in TWO]))
    return ok, "; ".join(say)


CHECKS = [w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12]


def main():
    mut, bad, t0 = "--mutants" in sys.argv, 0, time.time()
    for i, c in enumerate(CHECKS, 1):
        t = time.time()
        try:
            ok, say = c(mut)
        except (ArithmeticError, ValueError) as e:
            ok, say = False, "broke: %s" % e
        good = ok != mut
        bad += not good
        word = ("caught" if good else "MISSED") if mut else ("ok" if good else "FAIL")
        print("W%-2d %s (%.1f s)%s" % (i, word, time.time() - t, "" if mut else "  " + say), flush=True)
    what = "mutants caught" if mut else "checks pass"
    print("%d of %d %s, %.0f s" % (len(CHECKS) - bad, len(CHECKS), what, time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
