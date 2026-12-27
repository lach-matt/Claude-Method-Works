#!/usr/bin/env python3
"""open_cells_761.py -- item 761, lot "cells": what the bulk and its cells give the holder of 760, and more (after 765, 766).

Own code.  READ: 1807.04726 (eqs 5.22 to 5.47), 2606.12528 (eq. 2.4), 0907.1193 (theorems 3.1, 4.1), gr-qc/9912050,
1010.5513 (section 4), 2610.09847 (section 9), and by 760's reader 2005.06476.  RECALLED: like-charged cold holes stand
beside each other.  ASSUMED where it is said: 10 kinds of charge on each line (736), 1.4e17 and 3.6e18 lines (750), a
cold round mouth in five dimensions, N = 2.5e28.  Lengths in r, weights in E, c = 1.

  A1 (exact) At a still round throat the null sum along the corridor is -(D - 2) R''/R: below nought, in 4, 5, 6 dims.
  A2 (exact) The coin's thin holder keeps none of the four conditions (rung 0); lines alone keep all four (rung 3).
  A3 (exact in two dimensions) What a bent corridor does to light on lines adds up to int u'^2 dx, u = 1/sqrt(f), >= 0.
  A4 (exact, cold long throat) Lines that end give nought at best, so with no way round 4.5 ln2 = 3.1 kinds of wave are
     needed for each README bit; with a way round, below nought iff it is shorter than the way through.
  A5 (computed) Einstein's law with it, five dimensions: eps^3 = pi r |e|/(64 E), and each ray's bill is 4 E.  In four
     dimensions the same steps give the printed length 16 r^3/(G q).
  A6 (estimate) Both mouths on our plane, charge on the lines: length, light at once, least time, own energy, fall time.
  A7 (exact) Clocks: no loop in time iff |shift| < through + round; no shortcut either way iff round + |shift| < through.
     Drift of the coins of 758 and of the board's coin with lines.
  A8 (exact, thin) With gravity turned at n and weights alike the join costs nothing, all through, at any size.
  A9 (exact) 336 numbers of bend in eight dimensions: 36 by energy, 300 free of it; a gravity wave never opens a beam.
  A10 (exact) A trade keeps a mixed energy iff its second difference is nought; normal modes make it so.
  A11 (exact, and computed) Waves that are odd across our plane have no wave held there: 1 gravity for 2 cells, or 16.
  A12 (exact, first order) Gravity between a body and its mirror image draws, in 4 to 9 dimensions, moving or not.
  A13 OPEN-CELLS-RULINGS-761.tsv takes in every item of RULINGS-TO-DERIVE.md.
  A14 (exact, 638's shape at rest) No way through the bulk's depth or past the walls is quicker for light than the
     straight line between the mouths, which lies in our plane, though it can be shorter by the yard.  The bulk's
     horizon is endlessly far for light by our clock, a finite way by the yard: nothing goes round by it.
  A15 (computed; the scaling exact) A mouth lets a soft wave of a string by as 4 (w r)^2, one of the bulk's plain waves
     as (pi/2)(w r)^3, and light-like charge on a line whole.  So the bulk's own waves don't close the way round: what
     they add is under C/(E r) of the need, C the kinds of wave, at every length.
  A16 (estimate) What each carrier could give if it had no hill at the mouths, so at the very most.
  A17 (exact) One corridor or two: N bits in k throats cost more than E, up to k^(1/3) E; two holes in one gain
     room; two mouths draw each other iff M1 M2 > 4 sqrt(c1 c2); two coins open at once make a loop in time iff their
     shifts differ by more than the ways between their mouths.

python3 open_cells_761.py [--selftest | --mutants]
"""
import argparse
import glob
import math
import os
import re
import sys

import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
LIST = os.path.join(HERE, "..", "RULINGS-TO-DERIVE.md")
MUT, OUT, PI = None, {}, math.pi
N = 2.5e28
ER = 3 * N * math.log(2) / (4 * PI)                      # E r/(hbar c): N ln2 = pi^2 r^3/(2 G5), E = 3 pi r^2/(8 G5)
RL5 = (4 * N * math.log(2) / (2 * PI**2))**(1 / 3)       # r / l5
MOUTHS = {"small": (8.5e-18, 1.4e17), "large": (2.1e-16, 3.6e18)}       # metres; whole charges for the draw 2E/r (750)
KINDS = 10                                              # 736


def curved(dims):
    """rho + p along the corridor at the throat of -A^2 dt^2 + dl^2 + R^2 dOmega, from the metric"""
    n = dims - 2
    t, l = sp.symbols("t l")
    th = sp.symbols("h1:%d" % (n + 1))
    a, b = sp.symbols("a b")
    A, R = 1 + a * l, 1 + b * l**2 / 2
    x = (t, l) + th
    g = [-A**2, sp.Integer(1)]
    s = R**2
    for h in th:
        g.append(s)
        s = s * sp.sin(h)**2
    r = range(dims)

    def G(i, j, k):
        e = 0
        if i == j:
            e += sp.diff(g[i], x[k])
        if i == k:
            e += sp.diff(g[i], x[j])
        if j == k:
            e -= sp.diff(g[j], x[i])
        return e / (2 * g[i])
    gam = [[[G(i, j, k) for k in r] for j in r] for i in r]

    def ric(j, k):
        return sum(sp.diff(gam[i][j][k], x[i]) - sp.diff(gam[i][j][i], x[k])
                   + sum(gam[i][i][m] * gam[m][j][k] - gam[i][k][m] * gam[m][j][i] for m in r) for i in r)
    sign = -1 if MUT == "a1" else 1
    val = ric(0, 0) / A**2 + sign * ric(1, 1)               # G_ab k^a k^b = R_ab k^a k^b on a null k
    return sp.simplify(val.subs({h: sp.pi / 2 for h in th}).subs(l, 0)), b


def a1():
    ok = all(sp.simplify(v + (d - 2) * b) == 0 for d in (4, 5, 6) for v, b in [curved(d)])
    return ok, "rho + p_r = -(D - 2) R''/R at a throat, D = 4, 5, 6"


def kept(rho, p):
    n = len(p)
    null = all(rho + x >= -1e-12 for x in p)
    return (null, null and rho >= -1e-12, null and rho >= -1e-12 and all(abs(x) <= rho + 1e-12 for x in p),
            null and (n - 2) * rho + sum(p) >= -1e-12)


def shell(a, m1, m2, c=0.0):
    f = lambda m: 1 - m / a**2 + c / a**4
    fp = lambda m: 2 * m / a**3 - 4 * c / a**5
    q1, q2 = math.sqrt(f(m1)), math.sqrt(f(m2))
    s = -(q1 + q2) / a                                   # density, times 3/(8 pi G5)
    p = (fp(m1) / (2 * q1) + fp(m2) / (2 * q2) - 2 * s) / 3
    return q1, q2, (-s if MUT == "a2" else s), p


def a2():
    c = 1.1 * .99**4
    coins = {"1.41, 0 and E": (2**.5, 0, 1, 0), "half way": (2**.5, .5, .5, 0),
             "with lines, before": (.99, .69, 1.71, c), "with lines, half way": (.99, 1.19, 1.21, c)}
    rows, ok = {}, True
    for k, v in coins.items():
        q1, q2, s, p = shell(*v)
        ok &= not any(kept(s, [0, p, p, p]))
        rows[k] = dict(gates=(round(q1, 2), round(q2, 2)), density=round(s, 2), sideways=round(s + p, 2),
                       own=round(-2 * v[0]**2 * (q1 + q2), 2), of_natural=3 * (q1 + q2) / (8 * PI * v[0] * RL5))
    OUT["the coin's holder: density, sideways null sum in 3c^4/(8 pi G5 r); own energy in E; share of natural"] = rows
    ok &= kept(1, [-1, 1, 1, 1]) == (True,) * 4
    return ok, "all four broken on every coin; density is %.0e of the bulk's own" % rows["1.41, 0 and E"]["of_natural"]


def a3():
    """anomaly part e(x) = (C/24 pi)(w'' - w'^2), w = ln(f)/2; per ray int 2 e/f dx = (C/12 pi) int u'^2 dx"""
    rng, x, bad = np.random.default_rng(3), np.linspace(-40, 40, 80001), 0
    h, least = x[1] - x[0], 1e9
    for _ in range(40):
        lnf = sum(rng.uniform(-3, 1) * np.exp(-((x - rng.uniform(-8, 8)) / rng.uniform(1, 4))**2) for _ in range(3))
        w = lnf / 2
        w1 = np.gradient(w, h)
        w2 = np.gradient(w1, h)
        left = np.sum((w2 - w1**2) * np.exp(-2 * w)) * h * (-1 if MUT == "a3" else 1)
        right = np.sum(np.gradient(np.exp(-w), h)**2) * h
        bad += abs(left - right) > 2e-3 * max(1, right)
        least = min(least, left)
    u = sp.symbols("u")
    F = sp.tan(u / 2)
    schw = sp.simplify(sp.diff(F, u, 3) / sp.diff(F, u) - sp.Rational(3, 2) * (sp.diff(F, u, 2) / sp.diff(F, u))**2)
    return bad == 0 and least > 0 and schw == sp.Rational(1, 2), \
        "40 shapes: never below nought when the lines run on for ever (least %.2f); Schwarzian of tan(u/2) = %s" % (
            least, schw)


def avail(L, d, C, loop=True):
    """energy below nought for each length, hbar c/r^2 (minus e): L through, d round (for ends: the rest of the line)"""
    return PI * C * ((1 / 6 if loop else 1 / 24) / (L + d)**2 - (0 if MUT == "a4" else 1 / 24) / L**2)


def ends(eps):
    """lines that end just outside both mouths, y = rho/r from -1/2 to 1/2: (pi/X)^2 int u^2 dx - int u'^2 dx"""
    y = eps * np.sinh(np.linspace(-1, 1, 400001) * math.asinh(.5 / eps))
    f = 4 * (y**2 + eps**2)
    add = lambda g: float(np.sum((g[1:] + g[:-1]) / 2 * np.diff(y)))
    return (PI / add(1 / f))**2 * add(1 / f**2) - add((8 * y)**2 / (4 * f**2))


def a4():
    rng, bad = np.random.default_rng(4), 0
    kinds = [4 * ER * 12 * PI / ends(e) / N for e in (.3, 1e-2, 1e-6)]
    bad += abs(kinds[-1] / (4.5 * math.log(2)) - 1) > 1e-3 or min(kinds) < 2.5
    for _ in range(3000):
        L, d = rng.uniform(.1, 5, 2)
        bad += (avail(L, d, 1) > 0) != (d < L)
        bad += avail(L, d, 1, loop=False) > 0
    bad += abs(avail(1., 0., 1, loop=False)) > 1e-15
    return bad == 0, "a way round: below nought iff round < through; none: %.2f to %.2f kinds of wave a bit" % (
        min(kinds), max(kinds))


def eps_of(e, k=64):
    """five dimensions, f = 4(y^2 + eps^2), y = rho/r"""
    return (PI * e / ((32 if MUT == "a5" else k) * ER))**(1 / 3)


def a5():
    out = []
    for e in (1e-3, 1e3, 1e9):
        ep = eps_of(e)
        y = np.sinh(np.linspace(-14, 14, 400001)) * ep
        f = 4 * (y**2 + ep**2)
        ray = float(np.sum((2 * e / f**2)[:-1] * np.diff(y)))             # int 2|e|/f^2, the ray's bill, hbar c/r
        out.append((ray / ER, ray / ER * 8 * PI / 3 / (2 * PI**2) * 3 * PI / 8))          # slope gained: must be 2
    # four dimensions: f = y^2 + eps^2, 2 = pi G|e| r^3/eps^3, |e| = q eps^2/(8 pi r^4) -> length r^2/eps = 16 r^3/(G q)
    G, q, r = 1.0, 1e4, 7.0
    ep = np.linspace(1, 200, 2000001)
    lhs = PI * G * q * ep**2 / (8 * PI * r**4) * r**3 / ep**3
    got = r**2 / float(ep[int(np.argmin(abs(lhs - 2)))])
    ok = all(abs(a - 4) < 1e-3 and abs(b - 2) < 1e-3 for a, b in out) and abs(got / (16 * r**3 / (G * q)) - 1) < 1e-3
    return ok, "each ray's bill %.4f E, slope gained %.4f; in four dimensions the printed length to %.0e" % (
        out[1] + (abs(got / (16 * r**3 / (G * q)) - 1),))


def best(d, C):
    """the length that leaves most room for light, both ways alike: need pi^2 (E r)/L^3 (A5), hbar c/r^2"""
    L = np.geomspace(1e3, 1e34, 60001)
    room = avail(L, d, C, loop=MUT != "a6") - PI**2 * ER / L**3
    i = int(np.argmax(room))
    return float(L[i]), float(room[i])


def a6():
    rows, ratio = {}, []
    for k, (r, lines) in MOUTHS.items():
        C = lines * KINDS
        for dm in (1e-9, 1e-7, 1e-6, 1e-3, 1.0):
            d = dm / r
            L, room = best(d, C)
            t, fall = 2 * ER / room, d**2 / math.sqrt(2)
            rows[k, dm] = dict(through_m=L * r, light_at_once_E=room * L / ER, own_E=PI * C / 6 / (L + d) / ER,
                               least_s=t * r / 3e8, fall_s=fall * r / 3e8)
            ratio.append(t / fall)
    OUT["mouths in one universe, lines in loops: by mouth and distance in metres"] = rows
    big = rows["large", 1e-9]
    slow = rows["large", 1.0]["least_s"] / rows["large", 1e-3]["least_s"]
    ok = 1e4 < big["least_s"] < 6.5e4 and big["own_E"] < 1e-17 and min(ratio) > 5e9 and abs(slow / 1e6 - 1) < .05
    return ok and all(v["through_m"] > k[1] for k, v in rows.items()), \
        "large mouth, 1 nm: %.1f hours, own %.0e E; the mouths fall together at least %.0e times sooner" % (
            big["least_s"] / 3600, big["own_E"], min(ratio))


def back(L, d, s):
    """is there a trip that ends before it starts?  through 1 to 2 takes L + s, 2 to 1 takes L - s, round takes d"""
    small = min(L + s + d, L - s + d, 2 * d, 2 * L)
    return small < 0


def a7():
    rng, bad, thin = np.random.default_rng(7), 0, 0
    for _ in range(4000):
        L, d, s = rng.uniform(0, 3), rng.uniform(.01, 3), rng.uniform(-6, 6)
        rule = abs(s) > (L + d if MUT != "a7" else L + 2 * d)
        bad += back(L, d, s) != rule
        both_long = L + s >= d and L - s >= d
        bad += both_long != (L >= d + abs(s))
        bad += both_long and rule
        thin += min(s, -s) >= d                           # a thin coin, L = 0, no shortcut either way
    c = 1.1 * .99**4
    rows = {}
    for k, (a, m1, m2, cc) in {"0 and E, 1.41 wide": (2**.5, 0, 1, 0), "with lines": (.99, .69, 1.71, c),
                               "alike, light both ways": (2, 3, 3, 0)}.items():
        g = lambda m: math.sqrt(1 - m / a**2 + cc / a**4)
        tot, w = g(m1) + g(m2), np.linspace(0, 1, 2001)
        q1 = np.array([g(m1 + x * (0 if "both" in k else 1)) for x in w])
        run = np.concatenate([[0], np.cumsum((q1 / (tot - q1) - 1)[:-1] * np.diff(w))])
        rows[k] = tuple(round(float(v), 3) for v in (run.max(), run.min(), run[-1]))
    OUT["drift of n's far clock against ours, in writes: most ahead, most behind, at the end"] = rows
    return bad == 0 and thin == 0 and rows["alike, light both ways"] == (0, 0, 0) and rows["with lines"][0] > .1, \
        "both rules, 4000 cases; thin: always a shortcut one way; drift %.2f, %.2f of a write; both ways 0" % (
            rows["0 and E, 1.41 wide"][0], rows["with lines"][0])


def a8():
    g2 = 1 if MUT == "a8" else -1
    worst = 0
    for a in (1.05, 1.41, 3.0):
        for w in np.linspace(0, 1, 11):
            for v in (0, .3, 2.0):                        # v the throat's own speed
                q = math.sqrt(1 - w / a**2 + v**2)
                worst = max(worst, abs(q + q / g2))       # the sheet's energy, in 2 a^2 E
    return worst < 1e-15, "ours and theirs 0 before, E each after: the sheet at the join needs %.0e" % worst


def a9():
    num = lambda D: (D * D * (D * D - 1) // 12, D * (D + 1) // 2, D * (D - 3) // 2)
    n8, n5 = num(8), num(5)
    rng, bad = np.random.default_rng(9), 0
    for _ in range(30):                                   # a beam in a gravity wave: x'' = h x, y'' = -h y
        am, om, ph = rng.uniform(.1, 1), rng.uniform(.3, 3), rng.uniform(0, 6)
        z, s = np.array([1., 1., 0., 0.]), 2e-3
        area = []
        extra = .8 if MUT == "a9" else 0.0
        fn = lambda z, t: np.array([z[2], z[3], (am * math.cos(om * t + ph) + extra) * z[0],
                                    (-am * math.cos(om * t + ph) + extra) * z[1]])
        for i in range(1500):
            t = i * s
            k1 = fn(z, t)
            z = z + s * fn(z + s / 2 * k1, t + s / 2)
            if min(z[0], z[1]) <= .05:
                break
            area.append(math.sqrt(z[0] * z[1]))
        bad += np.diff(area, 2).max() > 1e-9
    r = sp.symbols("r", positive=True)
    hole = sp.simplify(sp.diff(r, r, 2))                  # along a radial ray of an empty round hole R = affine length
    return bad == 0 and hole == 0 and n8 == (336, 36, 20) and n5 == (50, 15, 5) and n8[0] - n8[1] == 300, \
        "8D: %d = %d by energy + %d; 5D: %d = %d + %d; 30 waves: the beam's width never curves outward" % (
            n8[0], n8[1], n8[0] - n8[1], n5[0], n5[1], n5[0] - n5[1])


def a10():
    rng, bad = np.random.default_rng(10), 0
    for _ in range(4000):
        x, y = rng.integers(0, 20, 2), rng.integers(0, 20, 2)
        g = int(rng.integers(1, 5))
        lo, hi = np.minimum(x, y), np.maximum(x, y)
        U = lambda v: g * v[0] * v[1]
        gain = int(U(lo) + U(hi) - U(x) - U(y))
        cross = (x[0] - y[0]) * (x[1] - y[1]) < 0 or MUT == "a10"
        bad += gain != (g * abs(x[0] - y[0]) * abs(x[1] - y[1]) if cross else 0)
        bad += (gain != 0) != cross
        S = lambda v: v[0]**2 + 3 * v[1]                  # no mixing: kept
        bad += S(lo) + S(hi) != S(x) + S(y)
    h = np.array([[2., .7], [.7, 1.]])
    w, v = np.linalg.eigh(h)
    ok = np.allclose(v.T @ h @ v, np.diag(w))
    return bad == 0 and ok, "a trade adds g x |step one| x |step two| to a mixed energy g x1 x2, nought to a split one"


def a11():
    y = sp.symbols("y", positive=True)
    even, bad = (1 + y)**sp.Rational(-3, 2), (1 + y)**sp.Rational(5, 2)
    V = sp.Rational(15, 4) / (1 + y)**2
    solves = all(sp.simplify(sp.diff(p, y, 2) - V * p) == 0 for p in (even, bad))
    held = sp.integrate(even**2, (y, 0, sp.oo)) == sp.Rational(1, 2)
    odd = sp.simplify((bad - even).subs(y, 0)) == 0 and sp.limit(bad - even, y, sp.oo) == sp.oo
    low = []
    for box in (100., 200.):
        n = 4000
        h = box / n
        z = np.arange(1, n) * h
        if MUT == "a11":
            z = np.arange(0, n - 1) * h
        d = 2 / h**2 + 3.75 / (1 + z)**2
        if MUT == "a11":                                  # the even wave's rule at the plane, psi' = -3/2 psi
            d[0] = 1 / h**2 - 1.5 / h + 3.75 / 2
        from scipy.linalg import eigh_tridiagonal
        low.append(eigh_tridiagonal(d, -np.ones(n - 2) / h**2, select="i", select_range=(0, 0))[0][0])
    fall = low[0] / low[1]
    return solves and held and odd and abs(fall - 4) < .15, \
        "even: one held wave; odd: none (lowest falls as 1/box^2, factor %.2f); cells at our place: 2, or 16" % fall


def a12():
    rng, least, off = np.random.default_rng(12), 1e9, 0
    for D in range(4, 10):
        for _ in range(300):
            T = np.zeros((D, D), complex)                 # directions: 0 across the mirror, 1 along k, the rest
            m = rng.normal(size=(D - 1, D - 1)) + 1j * rng.normal(size=(D - 1, D - 1))
            T[1:, 1:] = m + m.T
            T[0, 1:] = T[1:, 0] = 1j * T[1, 1:]           # kept: k T_0b + i k T_1b = 0, up to a sign
            T[0, 0] = 1j * T[1, 0]
            s = np.ones(D)
            s[0] = 1 if MUT == "a12" else -1
            ex = float(np.sum(np.outer(s, s) * abs(T)**2) - abs(np.trace(T))**2 / (D - 2))
            cut = T[2:, 2:]
            off = max(off, abs(ex - (np.sum(abs(cut)**2) - abs(np.trace(cut))**2 / (D - 2))))
            least = min(least, ex)
    return least > -1e-9 and off < 1e-8, "1800 kept sources: the pull is a sum of squares, least %.1e, off by %.0e" % (
        least, off)


def a13():
    text = open(LIST, encoding="utf-8").read()
    want = set()
    for line in text.splitlines():
        m = re.match(r"\| ([0-9, ]+) \|", line)
        if m:
            want |= {int(v) for v in m.group(1).split(",")}
    rows = [x.rstrip("\n").split("\t") for x in open(os.path.join(HERE, "..", "OPEN-CELLS-RULINGS-761.tsv"), encoding="utf-8")][1:]
    if MUT == "a13":
        rows = rows[1:]
    have = {int(v) for r in rows for v in re.findall(r"\d+", r[0])}
    tally = {}
    for r in rows:
        tally[r[2]] = tally.get(r[2], 0) + 1
    OUT["rulings.tsv, rows by verdict"] = tally
    kinds = {"FOLLOWS", "FOLLOWS IF", "POSSIBLE", "NOT DERIVED", "AGAINST", "DEFINITION", "TAKEN BACK"}
    return want <= have and set(tally) <= kinds and all(len(r) == 4 for r in rows), \
        "%d items of the list, all in; %d rows: %s" % (len(want), len(rows), ", ".join(
            "%s %d" % kv for kv in sorted(tally.items())))


def a14():
    """light in ds^2 = F^-2 (-dt^2 + dx^2), F = 1 + |y| + (|z1| + |z2| + |z3|)/s, depth and walls in units of ell"""
    rng, bad, short, s = np.random.default_rng(14), 0, 0, 1e-3
    for _ in range(3000):
        d = 10**rng.uniform(-1, 2)
        n = int(rng.integers(3, 12))
        p = np.zeros((n, 5))                              # along our plane, depth, three walls
        p[:, 0] = np.sort(rng.uniform(0, d, n))
        p[1:-1, 1] = rng.uniform(-1, 1, n - 2) * d
        p[1:-1, 2:] = rng.uniform(-1, 1, (n - 2, 3)) * s * rng.integers(0, 2)
        p[0, 0], p[-1, 0] = 0, d
        step = np.linalg.norm(np.diff(p, axis=0), axis=1)
        mid = (p[1:] + p[:-1]) / 2
        F = 1 + abs(mid[:, 1]) + abs(mid[:, 2:]).sum(1) / s
        light = (step / F).sum() if MUT == "a14" else step.sum()
        bad += light < d - 1e-12
        short += (step / F).sum() < d
    y = np.array([1e3, 1e6, 1e9])
    clock, own = y, 1 - 1 / (1 + y)                       # light's time to depth y, and its own measure int dy/F^2
    return bad == 0 and short > 500 and clock[-1] > 1e8 and own[-1] < 1, \
        "3000 ways round: none quicker than our plane, %d shorter by the yard; horizon: endless time, finite way" % short


def lets_by(w, p, k):
    """share of a wave w (in 1/r) that one cold mouth lets out: psi_xx + (w^2 - (R^p)_xx/R^p) psi = 0"""
    from scipy.integrate import solve_ivp
    f, fp = lambda r: (1 - r**-k)**2, lambda r: 2 * (1 - r**-k) * k * r**(-k - 1)
    V = lambda r: p * f(r) * (fp(r) / r + (p - 1) * f(r) / r**2)
    far, near = 60 / w, 1 + .02 * w
    q = math.sqrt(w * w - V(far))
    s = solve_ivp(lambda r, z: [z[1] / f(r), (V(r) - w * w) * z[0] / f(r)], (far, near), [1 + 0j, 1j * q],
                  rtol=1e-9, atol=1e-12, method="DOP853")
    return q / w / abs((s.y[0, -1] + s.y[1, -1] / (1j * w)) / 2)**2


def a15():
    w = .01
    wig, plain, charge = lets_by(w, 1, 2), lets_by(w, 1.5, 2), lets_by(w, 0, 2)
    ok = abs(wig / (4 * w**2) - 1) < .05 and abs(plain / (PI / 2 * w**3) - 1) < .05 and abs(charge - 1) < 1e-6
    k = np.linspace(1e-4, 40, 400001)
    worst = 0
    for L in (30., 300., 3e4):                            # cut by two such mouths, r = 1: what knows the way round
        for d in (1., 10., L / 3, L):
            def part(M):
                u = k / d if d < M else k / M
                a, b = np.minimum(u * d, 300), np.minimum(u * M, 300)
                g = u**2 * (1 / np.tanh(a) / np.tanh(b) - 1 / np.tanh(a) + 1 / np.sinh(a) / np.sinh(b))
                return -float(np.sum(g)) * (u[1] - u[0]) / PI
            room = (part(L * 1.001) - part(L * .999)) / (.002 * L)
            worst = max(worst, room / (PI**2 / L**3))     # against the need for each E r of 1
    if MUT == "a15":
        worst *= ER
    OUT["share of the need for each kind of wave with a hill, times E r = 4.1e27"] = {"at the most": worst}
    return ok and worst < 1, "let by at w r = 0.01: wiggle %.1e, plain %.1e, charge %.3f; at most %.2f C/(E r)" \
        % (wig, plain, charge, worst)


def a16():
    rows = {}
    for name, C in (("gravity's waves, five dimensions", (5, 5)), ("gravity's waves, eight", (20, 20)),
                    ("the separate field, six copies", (6, 6)),
                    ("strings of strength 1/l5^2, 3 wiggles", (1.08e10,) * 2),
                    ("676's strings, 3 wiggles", (2.4e19, 6e20)), ("charge on our plane's lines", (1.4e18, 3.6e19))):
        for k, c in zip(MOUTHS, C):
            r = MOUTHS[k][0]
            d = 1e-9 / r
            L, room = best(d, c)
            rows[name, k] = dict(kinds=c, through_m=L * r, own_E=PI * c / 6 / (L + d) / ER, light_at_once=room * L,
                                 least_s=2 * ER / room * r / 3e8 * (0 if MUT == "a16" else 1))
    OUT["at the very most, no hill, mouths 1 nm apart: kinds, way through (m), own energy (E), light at once "
        "(hbar c/r), least time (s)"] = rows
    st = [rows["strings of strength 1/l5^2, 3 wiggles", k]["least_s"] for k in MOUTHS]
    gr = [rows["gravity's waves, eight", k]["least_s"] for k in MOUTHS]
    return min(st) > 1e20 and min(gr) > 1e50, \
        "strings %.0e and %.0e s, gravity's waves %.0e s at the least, for a README; a write is 28 s to 18 h" % (
            st[0], st[1], min(gr))


def a17():
    rng, bad = np.random.default_rng(17), 0
    pw = 2 / 3 if MUT != "a17" else 4 / 3
    for _ in range(3000):
        n = rng.dirichlet(np.ones(int(rng.integers(2, 6))))
        bad += (n**pw).sum() <= 1                         # weight goes as bits^(2/3)
        w = rng.dirichlet(np.ones(2))
        bad += (w**1.5).sum() >= 1                        # room goes as weight^(3/2)
    # two still mouths far apart: pull M1 M2 - 4 sqrt(c1 c2) (five dimensions), nought for two cold ones
    pull = lambda m, c: m * m - 4 * c
    cold, c = pull(2.0, 1.0), 1.1 * .99**4
    board = [pull(m, c) for m in (.69, 1.71, 1.69, .714)]
    for _ in range(4000):                                 # out by A, home by B or the other way, d1, d2 between
        sa, sb, d1, d2 = rng.uniform(-2, 2), rng.uniform(-2, 2), rng.uniform(0, 1), rng.uniform(0, 1)
        early = min(sa - sb, sb - sa) + d1 + d2 < 0
        bad += early != (abs(sa - sb) > d1 + d2)
    OUT["the pull between two mouths, sign: cold; the board's coin with lines, ours and n's, before and after"] = {
        "cold": cold, "coin": [round(v, 2) for v in board]}
    return bad == 0 and cold == 0 and max(board) < 0, \
        "halves cost %.2f E, two empty holes of E/2 in one gain room %.2f times; two of the board's coins push apart" % (
            2**(1 / 3), 2**.5)


CHECKS = [a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14, a15, a16, a17]


def main():
    global MUT
    p = argparse.ArgumentParser()
    p.add_argument("--selftest", action="store_true")
    p.add_argument("--mutants", action="store_true")
    o = p.parse_args()
    if o.mutants:
        caught = 0
        for f in CHECKS:
            MUT = f.__name__
            ok = f()[0]
            caught += not ok
            print("mutant %-4s %s" % (MUT, "NOT CAUGHT" if ok else "caught"))
        print("%d of %d caught" % (caught, len(CHECKS)))
        return 0 if caught == len(CHECKS) else 1
    good = 0
    for f in CHECKS:
        ok, say = f()
        good += bool(ok)
        print("%-4s %-4s %s" % (f.__name__.upper(), "ok" if ok else "FAIL", say))
    print("%d of %d" % (good, len(CHECKS)))
    if not o.selftest:
        for k, v in OUT.items():
            print("\n" + k)
            for a, b in (v.items() if isinstance(v, dict) else [("", v)]):
                print("  ", a, {c: (float("%.3g" % d) if isinstance(d, float) else d) for c, d in b.items()}
                      if isinstance(b, dict) else b)
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
