#!/usr/bin/env python3
"""Second reader's sums on item 891 (HEATS-PRINT-891.md, HEATS-891.md).  Own code; numpy and scipy.
Run: check_heats_891.py [--selftest | --mutants | --words].  c1..c17 return (ok, line); mut=True is a broken copy.
READ: printed in the paper named; recalled: remembered.  Pairs: smallest; largest l.  c1 to c14 came before I opened
their scripts, c15 to c17 after."""
import functools
import os
import re
import sys

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.special import dawsn

np.seterr(all="ignore")
G, C, HB, SUN, YR, MPC = 6.6743e-8, 2.99792458e10, 1.054572e-27, 1.98841e33, 3.15576e7, 3.0856776e24
KB, EV, T0 = 1.380649e-16, 1.602177e-12, 2.7255
LIGHT = np.pi**2 / 15 * (KB * T0) ** 4 / (HB * C) ** 3          # erg/cm3, the oldest light today
KIND = 7 / 8 * (4 / 11) ** (4 / 3)                              # one kind over the light
STD, MOST, ELL = 3.044, 0.107, (0.667e-7, 10.607e-4)            # cm
KAP = 0.34                                                       # cm2/g


def near(a, b, tol):
    return abs(a / b - 1) < tol


# ------------------------------------------------------------------ the first minutes: warmths and first elements
GF, HS, MPL, ME, SW = 1.16638e-11, 6.58212e-22, 1.22089e22, 0.511, 0.2315      # MeV, s
_X, _W = np.polynomial.laguerre.laggauss(60)
Z3 = 1.2020569


def _electrons(t):
    e = np.sqrt(_X**2 + (ME / t) ** 2)
    f = np.where(e > 600, 0, np.exp(_X - np.minimum(e, 600)) / (1 + np.exp(-np.minimum(e, 600)))) * _W
    return 2 / np.pi**2 * np.sum(f * _X**2 * e), 2 / np.pi**2 * np.sum(f * _X**4 / (3 * e))


_L = np.linspace(np.log(3e-4), np.log(60), 900)
_E = np.array([_electrons(np.exp(v)) for v in _L])
_RHO, _P = CubicSpline(_L, _E[:, 0]), CubicSpline(_L, _E[:, 1])
_TIES = 4 * ((0.5 + SW) ** 2 + SW**2) + 8 * ((SW - 0.5) ** 2 + SW**2)


def _plasma(lt):
    t, x = np.exp(lt), _RHO(lt)
    return (t, np.pi**2 / 15 * t**4 + x * t**4, 4 * np.pi**2 / 15 * t**3 + (4 * x + _RHO(lt, 1)) * t**3,
            np.pi**2 / 45 * t**4 + _P(lt) * t**4)


@functools.lru_cache(None)
def history(put=0.0, when=1.0, dark=0.0):
    """warmths of light and neutrinos; put: heat of a thing that ends in the light, over the light's own at 'when'
    (had it lasted till then); dark: extra kinds from the start"""
    start, sea = 20.0, 7 / 8 * np.pi**2 / 15 * 3
    x0 = 0.0
    if put:
        g = history()
        x0 = put * np.pi**2 / 15 * np.exp(4 * np.interp(np.log(when), g["lt"], np.log(g["T"]))
                                          + 3 * np.interp(np.log(when), g["lt"], g["grow"]))

    def pace(r):
        return np.sqrt(8 * np.pi / 3 * r) / MPL / HS

    def step(lt, y):
        t = np.exp(lt)
        w, r, dr, p = _plasma(y[0])
        v = np.exp(y[1])
        h = pace(r + sea * v**4 + y[3] + dark / 3 * sea * (start * np.exp(-y[2])) ** 4)
        q = GF**2 / np.pi**5 * _TIES * (32 * (w**9 - v**9) + 56 * w**4 * v**4 * (w - v)) / HS
        return [t * (-3 * h * (r + p) - q + y[3] / when) / dr / w, t * (-4 * h * sea * v**4 + q) / (4 * sea * v**4),
                t * h, t * (-3 * h - 1 / when) * y[3]]

    first = 1 / (2 * pace(_plasma(np.log(start))[1] + sea * start**4))
    s = solve_ivp(step, (np.log(first), np.log(max(1e5, 300 * when))), [np.log(start)] * 2 + [0.0, x0],
                  method="LSODA", rtol=1e-8, atol=[1e-10, 1e-10, 1e-10, 1e-14], dense_output=True)
    lt = np.linspace(s.t[0], s.t[-1], 3000)
    y = s.sol(lt)
    t, v = np.exp(y[0]), np.exp(y[1])
    n = (11 / 4) ** (4 / 3) / t[-1] ** 4 * (3 * v[-1] ** 4 + dark * (start * np.exp(-y[2][-1])) ** 4)
    return dict(lt=lt, T=t, V=v, grow=y[2], kinds=n)


_GX, _GW = np.polynomial.legendre.leggauss(400)


def _turns(t, v, tau=878.4, whole=1.6333):
    """n to p and p to n, a second"""
    q, top = 1.29333 / ME, max(40 * t / ME, 30.0)
    x, w = 0.5 * top * (_GX + 1), 0.5 * top * _GW
    e = np.sqrt(1 + x * x)

    def fe(s):
        return 1 / (np.exp(np.clip(s * e * ME / t, -700, 700)) + 1)

    def fv(en):
        return 1 / (np.exp(np.clip(en * ME / v, -700, 700)) + 1)

    a = np.sum(w * x * x * ((e - q) ** 2 * fe(-1) * fv(e - q) + (e + q) ** 2 * fe(1) * fv(-e - q)))
    b = np.sum(w * x * x * ((e - q) ** 2 * fe(1) * fv(q - e) + (e + q) ** 2 * fe(-1) * fv(e + q)))
    return a / whole / tau, b / whole / tau


def _rates(t):
    """rates of the seven steps, cm3 a mole a second (tables of 1993, recalled)"""
    c = t ** (1 / 3)
    return (
        4.742e4 * (1 - 0.8504 * t**0.5 + 0.4895 * t - 0.09623 * t**1.5 + 8.471e-3 * t * t - 2.80e-4 * t**2.5),
        2.65e3 / c**2 * np.exp(-3.720 / c) * (1 + 0.112 * c + 1.99 * c * c + 1.56 * t + 0.162 * t * c + 0.324 * t * c
            * c),
        3.95e8 / c**2 * np.exp(-4.259 / c) * (1 + 0.098 * c + 0.765 * c * c + 0.525 * t + 9.61e-3 * t * c + 0.0167 * t
            * c * c),
        4.17e8 / c**2 * np.exp(-4.258 / c) * (1 + 0.098 * c + 0.518 * c * c + 0.355 * t - 0.010 * t * c - 0.018 * t *
            c * c),
        7.21e8 * (1 - 0.508 * t**0.5 + 0.228 * t),
        1.063e11 / c**2 * np.exp(-4.559 / c - (t / 0.0754) ** 2)
        * (1 + 0.092 * c - 0.375 * c * c - 0.242 * t + 33.82 * t * c + 55.42 * t * c * c)
        + 8.047e8 / c**2 * np.exp(-0.4857 / t),
        5.021e10 / c**2 * np.exp(-7.144 / c - (t / 0.270) ** 2)
        * (1 + 0.058 * c + 0.603 * c * c + 0.245 * t + 6.97 * t * c + 7.19 * t * c * c)
        + 5.212e8 / t**0.5 * np.exp(-1.762 / t),
    )


# n p d t h a: what goes in, what comes out, the way back
_STEPS = (((0, 1), (2,), 4.71e9, 25.82), ((2, 1), (4,), 1.63e10, 63.750), ((2, 2), (0, 4), 1.73, 37.935),
          ((2, 2), (1, 3), 1.73, 46.798), ((4, 0), (3, 1), 1.002, 8.864), ((3, 2), (0, 5), 5.54, 204.127),
          ((4, 2), (1, 5), 5.55, 212.994))


@functools.lru_cache(None)
def elements(put=0.0, when=1.0, dark=0.0, eta=6.13e-10, steps=1300):
    """helium by weight and deuterium over hydrogen; heavies over light as the oldest light has them today"""
    h = history(put, when, dark)
    lt, t = h["lt"], h["T"]
    dens = eta * 2 * Z3 / np.pi**2 * t[-1] ** 3 * np.exp(3 * (h["grow"][-1] - h["grow"])) / 1.97327e-11**3 / 6.02214e23
    ix = np.where((t < 10) & (t > 0.006))[0][::6]
    tr = np.array([_turns(t[i], h["V"][i]) for i in ix])
    grid = np.linspace(lt[ix[0]], lt[ix[-1]], steps + 1)
    gm = 1 - 1 / np.sqrt(2)
    y = np.array([1 / (1 + np.exp(1.29333 / t[ix[0]])), 0, 0, 0, 0, 0.0])
    y[1] = 1 - y[0]
    names = ("w", "d", "a", "b")

    def at(l):
        return dict(zip(names, (np.interp(l, lt, np.log(t)), np.interp(l, lt, np.log(dens)),
                                np.interp(l, lt[ix], np.log(tr[:, 0])),
                                np.interp(l, lt[ix], np.log(np.maximum(tr[:, 1], 1e-300))))))

    one, two = at(grid[:-1] + gm * (grid[1] - grid[0])), at(grid[1:])

    def pull(tab, k, sec):
        t9, f = np.exp(tab["w"][k]) / 0.0861733, np.exp(tab["d"][k])
        a, b = np.exp(tab["a"][k]), np.exp(tab["b"][k])
        r = _rates(t9) if t9 < 9 else None

        def der(y):
            d, j = np.zeros(6), np.zeros((6, 6))
            d[0], d[1] = b * y[1] - a * y[0], a * y[0] - b * y[1]
            j[0, 0], j[0, 1], j[1, 0], j[1, 1] = -a, b, a, -b
            for (lf, rt, pre, ex), k in zip(_STEPS, r or ()):
                s = 0.5 if lf[0] == lf[1] else 1.0
                g = np.zeros(6)
                g[lf[0]] += s * k * f * y[lf[1]]
                g[lf[1]] += s * k * f * y[lf[0]]
                net = s * k * f * y[lf[0]] * y[lf[1]]
                back = k * pre * np.exp(-ex / t9) * (t9**1.5 if len(rt) == 1 else f)
                if len(rt) == 1:
                    net -= back * y[rt[0]]
                    g[rt[0]] -= back
                else:
                    net -= back * y[rt[0]] * y[rt[1]]
                    g[rt[0]] -= back * y[rt[1]]
                    g[rt[1]] -= back * y[rt[0]]
                move = np.zeros(6)
                for i in lf:
                    move[i] -= 1
                for i in rt:
                    move[i] += 1
                d += move * net
                j += np.outer(move, g)
            return sec * d, sec * j
        return der

    dl, eye = grid[1] - grid[0], np.eye(6)
    for k in range(steps):
        der = pull(one, k, np.exp(grid[k] + gm * dl))
        a = y.copy()
        for _ in range(3):
            d, j = der(a)
            a = a + np.linalg.solve(eye - gm * dl * j, y + gm * dl * d - a)
        base = y + (1 - gm) / gm * (a - y)
        der = pull(two, k, np.exp(grid[k + 1]))
        for _ in range(3):
            d, j = der(a)
            a = a + np.linalg.solve(eye - gm * dl * j, base + gm * dl * d - a)
        y = a
    return 4 * y[5], y[2] / y[1]


# ------------------------------------------------------------------ the glow of a hole, mode by mode
def through(v, w, n, steps=1600, far=45.0):
    """share of a wave that gets out; v(r, f) the hill, f = 1 - 1/r^(n-1), radius 1"""
    y0 = -13.0
    h = (np.log(far / w + 3) - y0) / steps

    def g(y, p, q):
        x = np.exp(y)
        f = -np.expm1(-(n - 1) * np.log1p(x))
        return x / f * q, x / f * (v(1 + x, f) - w**2) * p

    p, q, y = np.ones_like(w, complex), -1j * w, np.full_like(w, y0)
    for _ in range(steps):
        a = g(y, p, q)
        b = g(y + h / 2, p + h / 2 * a[0], q + h / 2 * a[1])
        c = g(y + h / 2, p + h / 2 * b[0], q + h / 2 * b[1])
        d = g(y + h, p + h * c[0], q + h * c[1])
        p, q, y = (p + h / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0]), q + h / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1]),
                   y + h)
    r = 1 + np.exp(y)
    k = np.sqrt(w**2 - v(r, -np.expm1(-(n - 1) * np.log(r))))
    return w / np.maximum(abs(p * np.sqrt(k) + 1j * q / np.sqrt(k)), abs(p * np.sqrt(k) - 1j * q / np.sqrt(k))) ** 2 * 4


def hills(kind, n):
    """(hill, how many) for a field on our plane (0, 1/2, 1) or gravity's grains in n + 2 directions (2)"""
    top, out = (5, 6)[n - 2], []

    def slope(r):
        return (n - 1) * r ** (-float(n))

    if kind == 0:
        out = [(lambda r, f, l=l: f * (l * (l + 1) / r**2 + slope(r) / r), 2 * l + 1) for l in range(top - 1)]
    elif kind == 1:
        out = [(lambda r, f, l=l: f * l * (l + 1) / r**2, 2 * l + 1) for l in range(1, top)]
    elif kind == 0.5:
        out = [(lambda r, f, k=k: f * k * k / r**2 + k * f * (slope(r) / (2 * np.sqrt(f) * r) - np.sqrt(f) / r**2), 2
            * k)
               for k in range(1, top)]
    else:
        for l in range(2, top + 1):
            m = l * (l + n - 1) - n
            base = l * (l + n - 1) + n * (n - 2) / 4
            if n == 3:
                out.append((lambda r, f, b=base: f / r**2 * (b + n * n / 4 * r ** (1.0 - n)), 2 * (l - 1) * (l + 3)))
            out.append((lambda r, f, b=base: f / r**2 * (b - 3 * n * n / 4 * r ** (1.0 - n)),
                        2 * l * (l + 2) if n == 3 else 2 * l + 1))

            def scalar(r, f, m=m):
                x = r ** (1.0 - n)
                q = (n**4 * (n + 1) ** 2 * x**3
                     + n * (n + 1) * (4 * (2 * n * n - 3 * n + 4) * m + n * (n - 2) * (n - 4) * (n + 1)) * x**2
                     - 12 * n * ((n - 4) * m + n * (n + 1) * (n - 2)) * m * x + 16 * m**3 + 4 * n * (n + 2) * m * m)
                return f * q / (16 * r**2 * (m + n * (n + 1) * x / 2) ** 2)

            out.append((scalar, (l + 1) ** 2 if n == 3 else 2 * l + 1))
    return out


@functools.lru_cache(None)
def glow(kind, n):
    """energy a clock (hbar c^2 / radius^2) for one kind and one spin; n = 2 plain gravity, 3 our bulk under l"""
    w = np.linspace(0.02, 1.2, 30) if n == 2 else np.linspace(0.04, 2.5, 32)
    s = -1 if kind == 0.5 else 1
    each = [(d, through(v, w, n)) for v, d in hills(kind, n)]
    return sum(d * np.trapezoid(w * t / (np.exp(4 * np.pi * w / (n - 1)) - s), w) for d, t in each) / (2 * np.pi)


def share(n, hot=False):
    """gravity's share of the glow; the rest; hot: all kinds, else no top, W, Z, H"""
    s, f, g = (4, 90, 24) if hot else (0, 78, 18)
    rest = s * glow(0, n) + f * glow(0.5, n) + g * glow(1, n)
    return glow(2, n) / (rest + glow(2, n)), rest + glow(2, n)


def weight_for(sec, ell, kinds=None):
    """g, a hole narrower than l that is gone after sec; radius^2 = 8 G l M / (3 pi c^2)"""
    p = share(3)[1] if kinds is None else kinds
    return np.sqrt(3 * np.pi * HB * C**2 * p * sec / (4 * G * ell))


def warmth(gram, ell):
    """GeV, warmth of such a hole"""
    r = np.sqrt(8 * G * ell * gram / (3 * np.pi * C**2))
    return HB * C / (2 * np.pi * r) / EV / 1e9


# ------------------------------------------------------------------ the checks
def c1(mut=False):
    """which way the count goes: heat in the light, heat in the dark, and a hole's end, which gives both"""
    sea = (1 if mut else STD) * KIND
    even = sea / (1 + sea)                               # share that must go dark for the count to stand still
    more = STD / 2.81 - 1
    return near(even, 0.409, 0.01) and near(more, 0.083, 0.01), \
        "one kind %.4f of the light; heat in the light lowers the count: 2.81 asks %.1f in 100 more light; it stands " \
        "still when %.2f of the heat goes dark" % (KIND, 100 * more, even)


PUT = {1.0: 0.2914, 60.0: 0.1385}                        # tuned so that the count ends at 2.81


def c2(mut=False):
    """the count and the first elements, step by step, heavies over light held at today's"""
    y0, d0 = elements()
    n0 = history()["kinds"]
    out, ok = [], near(n0, 3.043, 0.002) and 0.240 < y0 < 0.249 and 2.3e-5 < d0 < 2.8e-5
    for when, put in PUT.items():
        when_ = 0.003 if mut else when
        y, d = elements(put, when_)
        n = history(put, when_)["kinds"] / n0 * STD
        ok &= near(n, 2.81, 0.003) and -0.035 < d / d0 - 1 < -0.02 and -0.002 < y - y0 < 0
        out.append("%.0f s: count %.2f, deuterium %+.1f in 100, helium %+.4f" % (when, n, 100 * (d / d0 - 1), y - y0))
    early = history(0.08, 0.02)["kinds"] / n0 - 1
    y, d = elements(dark=MOST)
    ok &= abs(early) < 1e-3 and 0.01 < d / d0 - 1 < 0.02 and 0.001 < y - y0 < 0.002
    return ok, "alone: count %.3f, helium %.4f, deuterium %.2e; heat in the light at %s; at 0.02 s it is shared, " \
        "count %+.2f in 100; 0.107 dark kinds from the start: deuterium %+.1f in 100, helium %+.4f" \
        % (n0, y0, d0, "; ".join(out), 100 * early, 100 * (d / d0 - 1), y - y0)


def c3(mut=False):
    """deuterium against the sky (READ 2603.22391, eq. 15: 2.44+-0.04 or 2.51+-0.07 foreseen, 2.55+-0.03 seen)"""
    cut = 0.027 if not mut else -0.027
    rows = [((2.55 - m) / np.hypot(s, 0.03), (2.55 - m * (1 - cut)) / np.hypot(s, 0.03)) for m, s in ((2.44, .04),
        (2.51, .07))]
    return near(rows[0][0], 2.2, 0.02) and near(rows[0][1], 3.5, 0.03) and rows[1][1] > rows[1][0], \
        "too little deuterium by %.1f sd; with a light warmed to 2.81 by %.1f; by the softer reckoning %.1f and %.1f" \
        % (rows[0] + rows[1])


def change(part, walls, quick=20.0, long=7.0, mev=2.0):
    """2604.01304, eqs. 3 to 16, light's growth of space, their pace 0.95; unit: light's reach at the start"""
    k = 4 * np.pi / 3 * quick * walls * 0.95**3
    thin = quad(lambda a: a**4 * 3 * k * (a - 1) ** 2 * np.exp(-k * (a - 1) ** 3), 1, 14)[0]
    a = 1 + (np.log(10) / k) ** (1 / 3)
    wide = np.sqrt(2 * 0.5 / np.sqrt(part)) * a          # H R^2 / 2 = t_V
    lag = wide / a + 0.95 * (a - 1)
    x = np.sqrt(np.pi * quick) * lag / long
    chance = np.exp(-2 * walls * long**2 * lag * (1 - dawsn(x) / x))
    early = mev > 0.6
    clock = 2 * (0.74 if early else 1.32) / mev**2       # s
    big = lag * clock * C * mev * 1e6 * EV / (KB * T0) * ((11 / 4) ** (1 / 3) if early else 1) / MPC
    one = (43 / 7) if early else (1 + STD * KIND) / KIND
    return part * thin * one, part * thin * 4.4, chance / (4 / 3 * np.pi * big**3), \
        clock * wide**3 / a**4 / 2 * C**3 / G / SUN


def c4(mut=False):
    """do the two printed examples of the dark change stand under 0.107?"""
    a = [change(0.005 * (0.1 if mut else 1), 0.09, mev=m) for m in (2.0, 0.2)]
    b = [change(0.008 * (0.1 if mut else 1), w, mev=m) for w, m in ((0.11, 2.0), (0.05, 0.2))]
    own = change(0.01, 0.05)[1]
    return min(a[0][0], b[0][0]) > MOST and near(own, 0.30, 0.05), \
        "their 0.01 for 0.3 kinds comes out as %.2f by their eq. 2; example of 0.005: %.2f to %.2f kinds (by their " \
        "eq. 2 " \
        "%.3f), holes of %.0e to %.0e suns; of 0.008: %.2f to %.2f" \
        % (own, a[0][0], a[1][0], a[0][1], a[0][3], a[1][3], b[0][0], b[1][0])


def c5(mut=False):
    """what is left of it at 0.107, one hole in 1e6 cubic Mpc at least"""
    out = []
    for quick in (20.0, 300.0):
        for mev in (2.0, 0.2):
            def heat(p):
                w = brentq(lambda v: np.log(change(p, v, quick, mev=mev)[2] / 1e-6), 0.02, 0.4)
                return change(p, w, quick, mev=mev)[0]
            out.append(brentq(lambda p: heat(p) - (0.3 if mut else MOST), 1e-3, 0.03))
    return near(out[0], 0.0032, 0.05) and near(out[1], 0.0022, 0.05), \
        "at most %.4f (2 MeV) or %.4f (0.2 MeV) of all heat may be set free; if bubbles come 15 times as thick " \
        "%.4f; %.4f" \
        % tuple(out)


def c6(mut=False):
    """gravity's grains in a hole's glow, from the wave laws; plain gravity as the test (Page 1976, recalled)"""
    ph, gr, nu = glow(1, 2) / 4, glow(2, 2) / 4, glow(0.5, 2) / 4
    ours, plain = (share(3, True)[0], share(3)[0]), (share(2, True)[0], share(2)[0])
    if mut:
        ours = plain
    ok = near(ph, 1.685e-5, 0.03) and near(gr, 3.8e-6, 0.04) and near(nu, 4.09e-5, 0.03)
    ok &= near(ours[0], 0.0060, 0.06) and near(ours[1], 0.0072, 0.05)
    kinds = [s / (1 - s) * 43 / 7 * f for s, f in ((ours[0], (10.75 / 106.75) ** (1 / 3)), (ours[1], 1))]
    return ok, "test: light %.2e, grains %.2e, neutrinos %.2e; share ours %.4f; %.4f, plain %.5f; %.5f; as the whole " \
        "sky %.3f to %.3f kinds" % ((ph, gr, nu) + ours + plain + tuple(kinds))


def c7(mut=False):
    """weights and warmths of the holes that end while the light could be warmed, in our bulk"""
    w = [[weight_for(s, e * (1e6 if mut else 1)) for s in (0.05, 100.0)] for e in ELL]
    t = [[warmth(m, e) for m in v] for v, e in zip(w, ELL)]
    ok = near(w[0][0], 2470, 0.06) and near(w[1][0], 18.4, 0.15)
    return ok, "gone by 0.05 s: %.0f; %.0f g, by 100 s: %.0f kg; %.0f g; as warm as %.0f to %.1f GeV; %.1f to %.2f GeV" \
        % (w[0][0], w[1][0], w[0][1] / 1e3, w[1][1], *t[0], *t[1])


def dark_part(rest):
    """share of a small hole's heat that ends as neutrinos; rest: pions and muons stop before they fall apart"""
    n = share(3)[1]
    f, g = glow(0.5, 3) / n, glow(1, 3) / n
    pion = 0.6 * (0.2 if rest else 0.74)                 # six tenths of a jet is charged pions; recalled
    return 6 * f + 4 * f * (0.2 if rest else 0.66) + 4 * f * 0.4 + (60 * f + 16 * g) * pion


def c8(mut=False):
    """old holes that end after three minutes: their neutrinos are dark heat too"""
    d = [dark_part(True), dark_part(False)] if not mut else [0.0592] * 2
    seen = [0.04 * KIND * (1 - v) / v for v in d]
    return seen[1] < 0.03 < 0.15 and d[0] < 0.409 < d[1] + 0.05, \
        "neutrinos: %.2f of a hole's heat if pions stop first, %.2f if not; 0.04 kinds then bring %.3f to %.3f of the " \
        "light's energy as seen heat, not 0.15; 0.14" % (d[0], d[1], seen[1], seen[0])


def c9(mut=False):
    """a hole's end as the heat in the light: how much else comes with it"""
    out = []
    for when, put in PUT.items():
        t = np.interp(np.log(when), history()["lt"], history()["T"])
        grow = np.interp(np.log(when), history()["lt"], history()["grow"])
        last = history()
        heavy = 6.13e-10 * 2 * Z3 / np.pi**2 * last["T"][-1] ** 3 * np.exp(3 * (last["grow"][-1] - grow))
        each = put * np.pi**2 / 15 * t**4 / heavy / 1e3 * 0.8      # GeV in jets for each heavy
        out.append((each, each * (0.02 if not mut else 2e-8)))     # pairs a GeV, recalled, holes over some 5 GeV
    return min(o[1] for o in
        out) > 300, "at 1 s; 60 s: %.0e; %.0e GeV in jets for each heavy there is, so some %.0f; %.0f " \
        "pairs of heavies for each" % (out[0][0], out[1][0], out[0][1], out[1][1])


def c10(mut=False):
    """energy that lines draw from a hole's turning for each gram eaten, its turn held steady"""
    def ring(a):
        z = 1 + (1 - a * a) ** (1 / 3) * ((1 + a) ** (1 / 3) + (1 - a) ** (1 / 3))
        y = np.sqrt(3 * a * a + z * z)
        r = 3 + y - np.sqrt((3 - z) * (3 + z + 2 * y))
        return np.sqrt(1 - 2 / (3 * r)), 2 / (3 * np.sqrt(3)) * (1 + 2 * np.sqrt(3 * r - 2))
    a = np.linspace(0.01, 0.9999, 4000)
    e, l = ring(a)
    top = []
    for s in (0.5, 1.0):
        w = s * a / (2 * (1 + np.sqrt(1 - a * a)))
        top.append(max(w * (l - 2 * a * e * (0 if mut else 1)) / (1 - 2 * a * w)))
    roof = 1 + 0.27 * top[1] / 0.1
    return near(top[0], 0.16, 0.02) and near(top[1], 0.42, 0.02), \
        "%.3f of a gram at most power, %.3f with nothing lost; with 0.27 more food %.2f to %.1f times the glow; the " \
        "light " \
        "rulers ask 50 to 299, %.0f times more" % (top[0], top[1], 1 + 0.27 * top[0] / 0.1, roof, 50 / roof)


def since(z1, z2, f=lambda z: 1.0):
    return quad(lambda z: f(z) / ((1 + z) * np.sqrt(0.315 * (1 + z) ** 3 + 0.685)), z1, z2)[0] / (67.4e5 / MPC)


def c11(mut=False):
    """all the dots' light, as one count has it and as the other"""
    a = 6e-5 * 10**44.4 * since(4, 8, lambda z: 1 / (1 + z)) / MPC**3 / LIGHT
    b = 6.6e4 * SUN * C**2 / 9 / MPC**3 / 7 / LIGHT
    c = 5e5 * SUN * C**2 / 9 / MPC**3 / 3 / LIGHT / KIND
    if mut:
        a *= 1e3
    return near(a, 5.5e-6, 0.02) and near(b, 1.5e-4, 0.05) and 0.009 < c < 0.015, \
        "own's %.1e of the oldest light, print's highest %.1e: %.0f times apart; 0.04 kinds are %.0f and %.0f times " \
        "more; all holes ever %.3f kinds' worth" % (a, b, b / a, 0.04 * KIND / a, 0.04 * KIND / b, c)


def c12(mut=False):
    """a dot's whole life against the hole and against the whole; growth on both sides; the weighed dot"""
    out = [10**44.4 * t * 1e6 * YR / C**2 / SUN for t in (20, 46)]
    food = [9 * v for v in out]
    fold = KAP * C / (4 * np.pi * G) / 9 / YR / 1e6
    both = fold * np.log(5e5) / (1 if mut else 2)
    built = [750 * v / fold for v in (0.01, 0.02)]
    return near(both, 281, 0.02) and near(built[1], 0.35, 0.03), \
        "gives off %.1e to %.1e suns, grows by %.1e to %.1e; the whole weighs some 2e6 (READ): %.0f to %.0f in 100 " \
        "of it " \
        "goes out as light; 100 to 5e7 suns in %.0f, fed twice %.0f million years; the weighed dot built %.2f to %.2f" \
        % (*out, *food, out[0] / 2e4, out[1] / 2e4, 2 * both if not mut else both, both, *built)


def c13(mut=False):
    """one spread for the light holes and the seeds; and if the bend doesn't hold narrow ones"""
    lt, t = history()["lt"], history()["T"]
    warm = np.interp(np.log(0.05), lt, t) * 1e6 * EV
    dm = 0.265 * 3 * (67.4e5 / MPC) ** 2 / (8 * np.pi * G) * C**2
    room = LIGHT * 10.75 / 2 * (warm / (KB * T0)) * (4 / 11) ** (4 / 3) * (11 / 4) ** (1 / 3) / dm
    need = 0.04 * 7 / 43 / 0.0592 * room                 # had it lasted, over the dark matter
    line = [np.log(need / f) / np.log(m * SUN / 2470) for f, m in ((3e-13, 1e3), (3e-11, 1e4))]
    if mut:
        line = [v * 2 for v in line]
    slip = [0.04 * 7 / 43 * f for f in (1.0, (106.75 / 10.75) ** (1 / 3))]
    meal = -(1.307 + 0.25) / (2 - 1.307)
    even = 1e-17 * np.sqrt(1e-6 / 4e-20) * 60
    return near(line[0], 0.56, 0.03) and near(line[1], 0.48, 0.03) and near(meal, -2.25, 0.01) and even < 1e-8, \
        "line from 0.04 kinds to the seeds: p %.2f; %.2f, an even share gives 0.5; our own slopes 1/8 and %.2f; if " \
        "narrow " \
        "holes slip off, all of them is dark: %.4f to %.4f of the sky do, and an even spread brings under %.0e" \
        % (line[0], line[1], -meal, slip[0], slip[1], even)


def c14(mut=False):
    """what the running telescope can say by 2034 (READ 2503.00636: 0.045)"""
    s = 0.045 if not mut else 0.45
    return (STD + 0.04 - 2.81) / s > 5, "0.107 at %.1f sd, 0.04 at %.1f; three sd on 0.04 ask %.3f; if 2.81 stays, " \
    "0.04 " \
        "extra is %.1f sd off, today %.1f by the oldest light and %.1f by all" \
        % (MOST / s, 0.04 / s, 0.04 / 3, (STD + 0.04 - 2.81) / s, (STD + 0.04 - 2.81) / 0.12, (STD + 0.04 - 2.99) / 0.07)


def c15(mut=False):
    """the light against the weight; the dust reading (READ 2402.14706, tables; 2611.26483, table 4, app. D)"""
    eff = [1 / (1 + 9 / (r / 2.8e3)) for r in (3.0e4, 6.6e4)]
    table, rule = 20.4 / 3.34, 9 / 5.4 * 10 ** (0.4 * 2)
    if mut:
        table = 20.4 / 0.334
    return near(eff[0], 0.54, 0.02) and near(eff[1], 0.72, 0.02) and near(table, 6.1, 0.01), \
        "closes at %.2f and %.2f; dust taken off: %.1f times by their table, %.1f by the ruler" % (*eff, table, rule)


def c16(mut=False):
    """how far down: the face at 0.107 kinds, and holes that reach it"""
    a = 8 * np.pi * G * MOST * KIND * LIGHT / (3 * C**4)
    deep = [-0.25 * np.log(a * (1 if not mut else 1e20) * e * e) for e in ELL]
    suns = [e * np.exp(d) * C**2 / (2 * G) / SUN for d, e in zip(deep, ELL)]
    return near(deep[0], 44, 0.02) and near(deep[1], 39.4, 0.02), \
        "%.1f; %.1f l below us; holes over some %.0e; %.0e suns reach it" % (*deep, *suns)


def c17(mut=False):
    """a guess: walls whose own weight shuts them at 1e3 to 1e4 suns; how strong, and which l"""
    gev = 1.22089e19
    out = []
    for m in (1e3, 1e4):
        t = 2 * G * m * SUN / C**3 / 6.58212e-25         # 1/GeV
        out.append((gev**2 / (2 * np.pi * t)) ** (1 / (3 if not mut else 2)) / 1e3)
    ell = [0.667e-3 * (1120 / v) ** 2 for v in out]      # um; READ TWINS-889, 4: 1,120; 8.9 TeV, as l^(-1/2)
    return 8.9 < out[1] < out[0] < 1120, "walls of (%.0f; %.0f TeV)^3, between the 8.9 and 1,120 TeV of 889; if " \
    "they are " \
        "that field's, l is some %.2f to %.2f um" % (*out, *ell)


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16, c17]


def words():
    """each old wording stands once in its page, no new one has a bar"""
    here = os.path.dirname(os.path.abspath(__file__))
    text = open(os.path.join(here, "..", "CHECK-HEATS-891.md"), encoding="utf-8").read()
    where = {"HEATS-PRINT-891.md": "..", "HEATS-891.md": "..", "TWINS-889.md": ".."}
    bad = n = 0
    for name, cell in re.findall(r"^\| \*\*In `([^`]+)`:\*\* \| (.*) \|$", text, re.M):
        page = open(os.path.join(here, where[name], name), encoding="utf-8").read()
        flat = " ".join(page.split())
        for old, new in re.findall(r"«([^»]*)» → «([^»]*)»", cell):
            n += 1
            k = flat.count(old.replace("¦", "|"))
            if k != 1 or "|" in new:
                bad += 1
                print("stands %d times in %s: %s" % (k, name, old))
    lines = text.split("\n")
    long = [i + 1 for i, v in enumerate(lines) if len(v) > 121 and not v.startswith("|")]
    print("%d changes, %d bad; %d lines, too long: %s" % (n, bad, len(lines) - (lines[-1] == ""), long or "none"))
    return int(bool(bad or long))


def main(argv):
    if "--words" in argv:
        return words()
    broken = "--mutants" in argv
    good = 0
    for f in CHECKS:
        ok, line = f(broken)
        good += ok != broken
        print("%-4s %s" % (f.__name__, ("caught" if not ok else "MISSED") if broken else ("ok   " if ok else "FAIL "
            "") + line))
    print("%d of %d%s" % (good, len(CHECKS), " broken copies caught" if broken else ""))
    return int(good != len(CHECKS))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
