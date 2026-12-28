#!/usr/bin/env python3
"""check_slope_839.py -- second reader of SLOPE-839.md (items 839, 840, 847).  Page: CHECK-SLOPE-839.md.

Own code: slope_839.py is neither imported nor copied.  Read from the record, never written: the 2020 balance's table in
t3_powerlaw_top.py, the register in warptheorem.py (imported), the page's own slope_839.tsv (its verdicts).
Units: our stretch 1, R their gravity over ours; bends k0 beyond the summit, k1 on the way, k2 past us; t = -k1/k2 for a
plane by itself.  s: half a plane's push; c: the hole's radius; b: how crowded the lines are where a plane meets it.
exact:    s1 the room and whose gravity it is; s2 a push that goes keeps its energy; s3 the ways; s6 the pull;
          s9 the valley; s11 the scale t; s12 the far law
computed: s4, s5, s11, s12 the balance; s7, s8 what lines can hold; s13 M's own field; s10 the rows
READ:     balance's 95 % limits; heavy field 1.9 or 3.0 TeV and more; 1.4 km; lines last a write up to b = 1.4, some
          clocks to 2.9 (WIDTH-781, ONEHOLE-834); reaches of the walls; leaks 2.64, mass^2 -2.51 to -2.98 (702)
assumed:  one arrangement at rest, flat universes, thin planes; in s2 the push turns to light that runs off both ways
Run: --selftest, --mutants, or nothing for both.
"""
import contextlib
import io
import itertools
import math
import os
import random
import re
import sys
from fractions import Fraction as Fr

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import hankel1, jv, yv

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = "/home/user/Claude-Method-Works/research/warp-drive/docket68"
MUT, PI = set(), math.pi
G, C, HB, QE = 6.67430e-11, 2.99792458e8, 1.054571817e-34, 1.602176634e-19
ELL, WALL, H0 = (0.667e-9, 10.607e-6), ((9e-27, 3e-26), (2e-25, 8e-25)), 67.4e3 / 3.0857e22
X = math.sqrt(2) - 1
SHAPES = {"example": (1.0, X, 1.0), "reader's": (0.5, 0.5, 1.0)}


def near(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(abs(a), abs(b), 1e-300)


def room(k0, k1, k2, R):
    return R / 2 / k0 + (R - 1) / 2 / k1 + 1 / 2 / k2


def s1():
    """the room by adding up the stretch squared; no gravity passes G5 x deepest bend; what our own plane adds"""
    rng, ok = random.Random(1), True
    for _ in range(200):
        k0, k2 = rng.uniform(.1, 1), rng.uniform(.1, 1)
        k1, R = rng.uniform(.02, k2), 1 + rng.expovariate(.3)
        way = math.log(R) / 2 / k1
        v = quad(lambda y: math.exp(2 * k1 * y), 0, way)[0]
        v += quad(lambda y: R * math.exp(-2 * k0 * y), 0, 60 / k0, limit=200)[0]
        v += quad(lambda y: math.exp(-2 * k2 * y), 0, 60 / k2, limit=200)[0]
        ok &= near(v, room(k0, k1, k2, R), 1e-6) and R / v <= max(k0, k1, k2) * (1 + 1e-9)
    out = (lambda b, c: b) if "s1" not in MUT else (lambda b, c: c)                      # broken: our plane left in
    adds = [room(a, b, out(b, c), 2) / room(a, b, c, 2) for a, b, c in SHAPES.values()]  # taken out: k2 = k1
    share = [q / room(1, X, 1, 2) for q in (1.0, 1 / 2 / X, .5)]
    ok &= near(adds[0], 1.2612, 1e-3) and near(adds[1], 8 / 7)
    return ok, "with our plane gravity here is %.2f; %.2f times what the summit alone gives here; the wave lies %.0f, " \
        "%.0f, %.0f in 100 beyond the summit, on the way, past us" % (*adds, *(100 * q for q in share))


def s2():
    """the summit's push gone, its energy kept: light runs off both ways, half each.  Along the light's own two
    directions the stretch's slopes add up; the mass that the shell carries is counted twice, by focusing and by
    energy"""
    ok, out = True, []
    for name, (k0, k1, k2) in SHAPES.items():
        R = 2.0
        rs = math.sqrt(R)
        jump = -(k0 + k1) / 2 * rs                                      # focusing at the summit, each shell
        us = jump * rs ** 3                                             # carried down to stretch 1: goes as 1/stretch^3
        if "s2" in MUT:
            us = 0.0                                                    # the page's: the push vanishes, nothing is left
        by_focus = -2 * k1 * us                                         # f = k1^2 - M1 on the way, behind the shell
        by_energy = 2 / 3 * (3 * (k0 + k1) / 2) * k1 * rs ** 4          # (2/3) x half the push x k1 x stretch^4
        ok &= near(by_focus, by_energy) and us < 0                      # below nought: our sky begins to fall in
        M = (k0 + k1) * R * R

        def pace(r):
            f1, f2 = (k1 * r) ** 2 - k1 * M / r ** 2, (k2 * r) ** 2 - k2 * M / r ** 2
            total = -(f2 - f1) / ((k2 - k1) * r)                        # our own push goes on as it was
            return math.sqrt(max(((total - (k2 - k1) * r) / 2) ** 2 - f2, 0))
        end = quad(lambda r: 1 / pace(r), 0, 1)[0]
        ok &= near(end, 1 / (2 * M), 1e-6) and near(pace(1), M / 2, 1e-9)

        def heat(r):                                                    # or it stays on the summit as heat
            a, b, A = (k0 * r) ** 2, (k1 * r) ** 2, (k0 + k1) * r * (rs / r) ** 4
            return math.sqrt(max(((A * A + a - b) / 2 / A) ** 2 - a, 0))
        land = quad(lambda u: (lambda r: math.hypot(k1 * r, heat(r)) / (k1 * r * r) / heat(r) * 2 * u)(rs - u * u),
                    1e-9, math.sqrt(rs - 1), limit=200)[0]
        out.append((name, (1 - 1 / rs) / k1, end, land, room(k0, k1, k2, 2) / (1 / 2 / k0 + 1 / 2 / k2)))
    n = out[0]
    t = [[v * l / C for l in ELL] for v in n[1:4]]
    ok &= near(t[0][0], 1.57e-18, .01) and near(t[0][1], 2.5e-14, .01) and 0.8 < n[3] < 0.9
    return ok, "news %.1e; %.1e s as on the page; then our sky falls in, all over %.0e; %.0e s later (stretch^4 = " \
        "1 - 2Mt); as heat the summit lands on us after %.1e; %.1e s, our gravity up to %.1f times by then" % (
            *t[0], *t[1], *t[2], n[4])


def s3():
    """the ways, by slopes alone: a sheet is where two straight slopes meet, its push goes with the step, and one
    constant means that the slopes' squares add up to the same"""
    k1, k2, b1 = Fr(1, 5), Fr(1, 2), Fr(3)
    b2sq = b1 ** 2 - (k2 ** 2 - k1 ** 2) / 3
    ok = k1 ** 2 + 3 * b1 ** 2 == k2 ** 2 + 3 * b2sq
    b2 = math.sqrt(b2sq)
    n = np.array([k2 - k1] + [b2 - b1] * 3, float)
    g1, g2 = np.array([k1] + [b1] * 3, float), np.array([k2] + [b2] * 3, float)
    if "s3" in MUT:
        g2 = np.array([k2] + [b1] * 3, float)
    ok &= near(n @ g1, -(n @ g2), 1e-9)                                  # across the lean both sides alike
    pick = [[(1 - X * X) * (a / l) ** 2 / 6 for a in w] for l, w in zip(ELL, WALL)]
    lean = [[(1 + X) * a / l / 6 for a in w] for l, w in zip(ELL, WALL)]
    step = [[2 * v for v in p] for p in pick]
    ok &= near(pick[0][0], 2.5e-35, .02) and near(pick[1][1], 7.9e-40, .02) and near(step[0][1], 5.6e-34, .02)
    ok &= near(float(b1 - b2) / float(k2 - k1), float(k1 + k2) / 6 / 3, .02)              # lean = (k1 + k2) a/6
    ok &= near(1 - X * X, .828, 1e-3)
    return ok, "(i) %.0e to %.0e; %.0e to %.0e; (iii) half that, lean %.0e to %.0e; %.0e to %.0e; (ii) 0.83: all as " \
        "on the page" % (*step[0], *step[1], *lean[0], *lean[1])


# ------------------------------------------------------------------------------- the balance of 2020
def limits():
    if not hasattr(limits, "t"):
        src = open(os.path.join(D68, "lemmas", "t3_powerlaw_top.py"), encoding="utf-8").read()
        t = re.search(r'TABLE_11_4 = """(.*?)"""', src, re.S).group(1)
        a = np.array([[float(v) for v in c.split()] for ln in t.splitlines() for c in ln.split("|")])
        limits.t = (a[:, 0] * 1e3, a[:, 3])
    return limits.t


def allowed(lam):
    la, al = limits()
    s = math.log(al[0] / al[1]) / (1 / la[0] - 1 / la[1])
    short = np.minimum(math.log(al[0]) + s * (1 / lam - 1 / la[0]), 600)
    return np.exp(np.where(lam < la[0], short, np.interp(np.log(lam), np.log(la), np.log(al))))


def share(m, k0, k1, k2, R):
    """how strongly a swing of weight m shows on our plane, by waves that run off outward.  k0 None: no second plane,
    that side falls away with bend -k1"""
    right = m * hankel1(1, m / k2) / hankel1(2, m / k2)
    if k0 is None:
        left = m * hankel1(1, -m / k1) / hankel1(2, -m / k1)
    else:
        q = m / math.sqrt(R)
        e, z, u = q * hankel1(1, q / k0) / hankel1(2, q / k0), q / k1, m / k1
        c = -(e * jv(2, z) + q * jv(1, z)) / (e * yv(2, z) + q * yv(1, z))
        left = -m * (jv(1, u) + c * yv(1, u)) / (jv(2, u) + c * yv(2, u))
    return 2 * m / PI * np.abs(np.imag(1 / (right + left)))


def lone(t, v):
    """a plane by itself, room v, one side's bend t times the other's"""
    k = (1 + t) / (2 * t * v)
    return (None, -t * k, k, None), v


def leaning(shape, R, v):
    s = room(*shape, R) / v
    return tuple(q * s for q in shape) + (R,), v


def loud(p, v, n=3000):
    m = np.geomspace(1e-4, 2.5, n)
    return np.trapezoid(4 / 3 * v * share(m, *p) / allowed(1 / m), m)


def extra(p, v, r, n=6000):
    m = np.geomspace(1e-6, 60 / r, n)
    return np.trapezoid(4 / 3 * v * share(m, *p) * np.exp(-m * r), m)


def top():
    if not hasattr(top, "v"):
        top.v = loud(*lone(1.0, 10.607))
    return top.v


def s4():
    """every reach shrunk till the room is l: louder or quieter than like sides, at every l of the window?"""
    ok, wide = near(room(.5, .5, 1, 2), 3.5) and near(room(1, X, 1, 2), 2.7071, 1e-4), []
    for sh in SHAPES.values():
        for v in (3.0, 6.0, 10.607):
            ok &= loud(*leaning(sh, 2.0, v)) < loud(*lone(1.0, v)) * (1 if "s4" not in MUT else .01)
        wide.append(brentq(lambda v: loud(*leaning(sh, 2.0, v)) - top(), 11, 90, xtol=.02))
    ok &= near(wide[0], 47.8, .01) and near(wide[1], 32.7, .01) and near(top(), .1795, .01)
    ours = [(c - b) * room(a, b, c, 2) / 2 for a, b, c in SHAPES.values()]
    return ok, "3.5 and 2.7 right; quieter than like sides at every size tried; room up to %.0f; %.0f um; our push " \
        "%.2f; %.2f of the record's" % (*wide, *ours)


def heavy(push, g=1.0):
    return (g * push / 2 * (HB * C) ** 3 / (1e12 * QE) ** 4) ** .25


def s5():
    """what stops the summit when no bend may pass 1/l"""
    like = [3 * C ** 4 / (4 * PI * G * l * l) for l in ELL]
    gm = (46 / heavy(like[1])) ** 4

    def most(l, g, floor):
        best = (1.0, "")
        for x in (.41421, .7, .88, .94, .97):
            k = 1 / l

            def stop(R):
                v = room(k, x * k, k, R)
                if heavy(3 * C ** 4 / (8 * PI * G) * (1 - x) * k / v, g) < floor:
                    return "push"
                if v > 1400:
                    return "star"
                u = k * 1e-6
                return "balance" if l > 3e-6 and loud((u, x * u, u, R), v * 1e6, 1500) > top() else ""
            if stop(1.001):
                continue
            lo, hi = 0.001, 60.0
            while hi - lo > .02:
                q = (lo + hi) / 2
                lo, hi = (lo, q) if stop(math.exp(q)) else (q, hi)
            best = max(best, (math.exp(lo), stop(math.exp(hi))))
        return best
    f = 1.9 if "s5" not in MUT else 3.0
    r = [most(ELL[1], 1, f), most(ELL[1], 1, 3.0), most(ELL[1], 1, 0), most(ELL[1], gm, f), most(ELL[0], 1, f),
         most(ELL[0], gm, f)]
    ok = near(r[0][0], 81, .04) and r[0][1] == "push" and near(r[1][0], 13.4, .05) and r[2][1] == "balance" and \
        5e3 < r[3][0] < 6.5e3 and near(r[4][0], 2.0e10, .05) and 1.8e12 < r[5][0] < 2.2e12 and r[5][1] == "star"
    return ok, "largest l: %.0f (%s; %.0f with 3 TeV; %.0f by the balance alone), strongest field %.0f (%s); " \
        "smallest: %.0e (%s), %.0e (%s)" % (*r[0], r[1][0], r[2][0], *r[3], *r[4], *r[5])


# ------------------------------------------------------------------------------- the hole on a slope
def sheets(T, P, far=60.0, n=360):
    """planes that meet the hole at latitude T with line count P, many at once, in the flat drawing of the hole's
    space: far height, and pull on the hole in s c^2"""
    T, P = np.broadcast_arrays(np.asarray(T, float), np.asarray(P, float))
    d = 1e-3

    def g(q, z):
        r2 = q * q + z * z
        u = 1 / 4 / r2
        ur, x = -u / r2, (1 + u) * q
        w = 2 * x ** 3 / (x ** 4 + P * P)
        return -2 * ur / (1 - u), w * (1 + u + 2 * q * q * ur), w * 2 * q * z * ur

    def f(y):
        w, a, b = g(y[0], y[1])
        s, c = np.sin(y[2]), np.cos(y[2])
        return np.array([c, s, -s * (w * y[0] + a) + c * (w * y[1] + b)])
    q, z = np.cos(T) * (1 + d) / 2, np.sin(T) * (1 + d) / 2
    _, a, b = g(q, z)
    y = np.array([q, z, T + (-np.sin(T) * a + np.cos(T) * b) * d / 4])
    x = np.geomspace(d / 2, far, n)
    for h in np.diff(x):
        k1 = f(y)
        k2 = f(y + h / 2 * k1)
        k3 = f(y + h / 2 * k2)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + f(y + h * k3))
    q, z, a = y
    u = 1 / 4 / (q * q + z * z)
    return z + q * np.tan(a), 4 * PI * (1 - u) * np.sqrt(((1 + u) * q) ** 4 + P * P) * np.sin(a)


def pull(t):
    """the hole's own weight, 3 pi c^4 r^2/8 G5, times the mean bend, over 4 pi x push x r^2"""
    weight, push = 3 * PI / 8, 3 * (1 + t) / (8 * PI)
    return weight * (1 - t) / 2 / (4 * PI * push)


def s6():
    ok = all(near(pull(t), PI / 8 * (1 - t) / (1 + t)) for t in (1e-9, .3, .5, -X, -.9))
    ok &= pull(1) == 0 and near(pull(.5), PI / 24) and near(pull(-X), .9481, 1e-3) and near(pull(0), PI / 8)
    bare = sheets(np.linspace(-1.5, 1.5, 61), 0.0 if "s6" not in MUT else 1.0)[1] / 4 / PI
    ok &= abs(bare).max() < PI / 8                                       # with no line a plane never gives as much
    return ok, "pull = weight x mean bend: 0.95 for the example, 0.13 at two to one, nought alike; without lines a " \
        "plane gives under pi/8 = 0.39 at every place (most %.2f): a bare hole has a place to balance for t > 0 and " \
        "none on a slope" % abs(bare).max()


def held(b):
    T = np.linspace(.2, 1.1, 91)
    h, p = sheets(T, b * np.cos(T) ** 2)
    i = int(np.argmax(p))
    return p[i] / 4 / PI, b * math.cos(T[i]) ** 2


def s7():
    """the most one plane holds before its lines crowd too far at the edge"""
    m = {b: held(b if "s7" not in MUT else 9.0) for b in (1.4, 2.9)}     # broken: lines may crowd as they like
    T = np.linspace(.9, 1.45, 56)
    P = np.sqrt(2 * np.array([.9, 1.0, 1.1]))                            # the page's own field, e = P^2/2
    edge = []
    for v in P:
        p = sheets(T, v)[1] / 4 / PI
        if p.max() > pull(-X):
            edge.append(v / math.cos(float(np.interp(pull(-X), p, T))) ** 2)
    ok = .18 < m[1.4][0] < .21 and .64 < m[2.9][0] < .71 and m[1.4][0] < pull(0) and m[2.9][0] < pull(-X)
    ok &= len(edge) >= 1 and min(edge) > 8
    q = m[1.4][0] / (PI / 8)
    s7.t = (1 - q) / (1 + q)
    ok &= .31 < s7.t < .36
    return ok, "lines that last a write hold %.2f, some clocks %.2f; a slope asks 0.39 or more, the example 0.95; " \
        "with the page's count they crowd to %.0f and more; held for a write only for t over %.2f" % (
            m[1.4][0], m[2.9][0], min(edge), s7.t)


def s8():
    """the one hole that both planes run into, planes D apart, shifted from the middle: the most that the planes draw it
    back with before the draw stops growing or the lines crowd too far"""
    out, ok = [], True
    for b in (1.4, 2.9):
        cap = b if "s8" not in MUT else 6.0                              # broken: lines may crowd to 6
        P = np.linspace(.2, .995, 54)[:, None] * cap
        T = np.arccos(np.sqrt(P / cap)) * np.linspace(-1, 1, 81)[None, :]
        h, p = sheets(T, P)
        for D in (.5, 1.0, 1.6):
            best = 0.0
            for hi, pi in zip(h, p):
                stop = np.nonzero(np.diff(hi[40:]) <= 0)[0]
                n = 40 - (stop[0] if len(stop) else 40)
                hi, pi = hi[n:81 - n], pi[n:81 - n]
                if hi[-1] <= D / 2:
                    continue
                shift = np.linspace(0, min(hi[-1] - D / 2, 1.0), 60)
                back = np.interp(D / 2 + shift, hi, pi) - np.interp(D / 2 - shift, hi, pi)
                fall = np.nonzero(np.diff(back) <= 0)[0]
                best = max(best, float(back[fall[0]] if len(fall) else back[-1]))
            q = best / PI ** 2
            out.append((b, D, best, (1 - q) / (1 + q)))
    T, hold = np.linspace(-.9, .9, 73), []
    for v, D, want in ((.7, 1.2, 2.1), (1.0, .5, 6.1), (1.0, 1.6, 5.1)):
        h, p = sheets(T, v)
        e = .02
        hold.append((np.interp(D / 2 + e, h, p) - np.interp(D / 2 - e, h, p)) / e)
        ok &= near(hold[-1], want, .06)                                  # hold a unit of shift, against ONEHOLE's table
    ok &= all(q[2] < PI ** 2 for q in out[:3]) and .4 < out[0][3] < .6 and .7 < out[2][3] < .95
    return ok, "a slope asks pi^2 = 9.9 s c^2 or more, the example %.0f; lines that last a write give %.1f, %.1f, " \
        "%.1f at 0.5, 1.0, 1.6 c: t over %.2f, %.2f, %.2f; for some clocks %.0f, %.0f, %.0f (holds %.1f, %.1f, %.1f)" % (
            8 * PI * pull(-X), *(q[2] for q in out[:3]), *(q[3] for q in out[:3]), *(q[2] for q in out[3:]), *hold)


def s9():
    """weight + push across the depth is a sum of squares for any lines at all, mixed ones too; and a bulk of our own
    constant has a valley if its universes' skies are below nought"""
    rng, ok = np.random.default_rng(9), True
    eta = np.diag([-1.0] + [1.0] * 7)
    for p in (1, 2, 3, 4):
        F = np.zeros((8,) * p)
        for idx in itertools.combinations(range(8), p):
            v = rng.normal()
            for perm in itertools.permutations(range(p)):
                s = np.linalg.det(np.eye(p)[list(perm)])
                F[tuple(idx[i] for i in perm)] = v * s
        up = F
        for ax in range(1, p):
            up = np.moveaxis(np.tensordot(eta, up, (1, ax)), 0, ax)
        ax = list(range(1, p))
        T = np.tensordot(F, up, (ax, ax)) / math.factorial(p - 1) if p > 1 else np.outer(F, F)
        T = T - eta * np.sum(T * eta) / 2 / p
        n = np.array([1.0, 0, 0, 0, 1.0, 0, 0, 0])
        ok &= n @ T @ n >= -1e-9 * (1 if "s9" not in MUT else -1e12)
    y, h = .37, 1e-3
    A = [math.log(math.cosh(v)) for v in (y - h, y, y + h)]
    ok &= near((A[0] - 2 * A[1] + A[2]) / h / h, math.cosh(y) ** -2, 1e-4)                # A'' = -H^2/a^2, H^2 = -1
    ask = [3 * C ** 4 / (8 * PI * G * l) * 2 / l for l in ELL]
    ok &= near(ask[0], 6.5e61, .01) and near(ask[1], 2.6e53, .02)
    return ok, "exact for flat skies and for any mix of lines; ask %.0e; %.0e J/m^3; with skies below nought a valley " \
        "costs nothing" % tuple(ask)


def s10():
    """the rows: the page's count, my twelve, and what moves"""
    sys.path.insert(0, D68)
    with contextlib.redirect_stdout(io.StringIO()):
        import warptheorem as w
    names = [q[1].split()[0] for q in w.LEMMAS_NOW]
    page = {}
    for ln in open(os.path.join(D68, "SLOPE-839.tsv"), encoding="utf-8").read().splitlines()[1:]:
        q = ln.split("\t")
        if q[1] == "row":
            page[q[0]] = {"holds a": "H", "holds,": "N", "falls a": "F", "wants n": "W"}[
                [v for v in ("holds a", "holds,", "falls a", "wants n") if q[3].startswith(v)][0]]
    twelve = random.Random(839).sample(names, 12)
    mine = dict(zip(twelve, "HNWFHHFHNNNF"))                             # judged from the rows' own words
    moved = {"FARs": "H", "CLOSE": "N"}
    moved.update({k: "F" for k in ("MB", "O3s", "O3gs", "E1us", "E1xs", "WRITEs", "ARRIVALs", "CLOSEs", "B3s", "B4ds",
                                   "I3s")})
    if "s10" in MUT:
        moved.pop("MB")
    now = {**page, **moved}
    n = [sum(v == k for v in page.values()) for k in "HNFW"]
    m = [sum(v == k for v in now.values()) for k in "HNFW"]
    off = [k for k in twelve if mine[k] != page[k]]
    ok = n == [43, 27, 8, 21] and m == [44, 17, 18, 20] and off == ["FARs", "WRITEs"] and sorted(names) == sorted(page)
    # FARs: a round surface of size U about the hole spreads at 3/U on the rising side too, whatever its bend
    for k in (-.4, .3, 1.0):
        for a in np.linspace(0, PI, 7):
            U, z = .5, .5 * math.cos(a)
            ok &= near(3 / U * (1 + k * z) - 3 * k * math.cos(a), 3 / U)
    return ok, "page %s; with FARs, CLOSE and the hold put right %s; twelve: %d agree, not %s" % (
        n, m, 12 - len(off), ", ".join(off))


# ------------------------------------------------------------------------------- the scale of 847
def s11():
    """t from like sides to the slope: own gravity, the window's top, and no jump where a neighbour lies"""
    ok, tops = True, []
    for t in (1, .84, .5, .33, .1, .01):
        k = 1.0
        v = 1 / 2 / k + 1 / 2 / (t * k)
        ok &= near(1 / v, 2 * t / (1 + t) * k)                           # over like sides of the steeper bend
        ok &= near((1 / v) / ((1 + t) / 2), 4 * t / (1 + t) ** 2)        # over like sides with the same push
        tops.append((t, brentq(lambda v: loud(*lone(t, v)) - top(), 3, 14, xtol=.01)))
    ok &= near(tops[0][1], 10.607, .002) and all(a[1] > b[1] for a, b in zip(tops, tops[1:])) and tops[-1][1] > 5.2
    keep = []
    for t in (1, .5, .2, .05, 1e-6, -1e-6, -.2):                          # a neighbour one reach off
        R = math.exp(-2 * t)
        v = R / 2 + (1 - R) / 2 / t + .5
        keep.append((v, v / (.5 + .5 / t) if t > 0 else 0.0))
    jump = abs(keep[4][0] - keep[5][0])
    ok &= jump < 1e-5 and near(keep[4][0], 2, 1e-5) and (keep[1][1] < 1 if "s11" not in MUT else keep[1][1] > 1)
    s11.tops = tops
    return ok, "2t/(1 + t) right (4t/(1 + t)^2 at the same push); room up to %s um; with a neighbour one reach off " \
        "all is smooth through t = 0, what we'd keep alone: %s" % (
            ", ".join("%.1f at t %g" % (v, t) for t, v in tops), ", ".join("%.2f" % q[1] for q in keep[:4]))


def s12():
    """two distances tell a lone plane from one that leans"""
    ok, far = True, []
    for t in (1, .5, .1):
        k = (1 + t) / 2 / t
        law = (1 / k ** 3 + 1 / (t * k) ** 3) / 2
        ok &= near(law, 4 * (1 - t + t * t) / (1 + t) ** 2) and law >= 1
        far.append(extra(*lone(t, 1.0), 400) / extra(*lone(1.0, 1.0), 400))
        ok &= near(far[-1], law, .02)
    cube = 3 if "s12" not in MUT else 2                                  # broken: the room squared
    lean = [(1 / c ** 3 + 1 / a ** 3) / 2 / room(a, b, c, 2) ** cube for a, b, c in SHAPES.values()]
    gentle = (1 + .1 ** -3) / 2 / room(.1, .05, 1, 1.01) ** 3            # a slope that gives more, not less
    ok &= near(lean[0], .0504, .01) and near(lean[1], .105, .01) and gentle > 1
    v = 10.0
    rows = [[100 * extra(*p, r) for p in (lone(1.0, v), lone(.5, v), leaning(SHAPES["example"], 2.0, v))]
            for r in (5, 20, 50)]
    ok &= all(q[2] < q[0] < q[1] for q in rows)
    return ok, "far off a lone plane gives 1 to 4 times the like-sided law, never less; leaning %.2f, %.2f (a gentle " \
        "far side: %.1f); room 10 um, in 100, like, t 0.5, leaning: " % (*lean, gentle) + "; ".join(
            "%g um %.2g, %.2g, %.2g" % (r, *q) for r, q in zip((5, 20, 50), rows))


def s13():
    """beside the page: a neighbour below us that goes; the summit's stuff; M's own field with its leaks"""
    deep = [.25 * math.log(C / l / H0 / 2) for l in ELL]                 # (step of bend) x^4/2 under our sky's growth
    ok = 19 < deep[0] < 21 and 17 < deep[1] < 18.5
    lim = []
    for m2 in (2.51, 2.98):
        e, nu, b = 2 - math.sqrt(4 - m2), math.sqrt(m2 - 4 * X * X), 2 * 2.64
        if "s13" in MUT:
            b = 1e9                                                      # both planes shut it out
        way = (PI - math.atan(nu / (b - e - 2 * X)) - math.atan(nu / (b - e + 2 * X))) / nu
        lim.append(math.exp(2 * X * way))
    ok &= 3.5 < min(lim) < 4.2 and 4.4 < max(lim) < 5.1
    return ok, "a neighbour below whose push turns to light upsets our sky unless it lies %.0f; %.0f reaches down; " \
        "their stuff counts root R a piece, R^2 a room (R 2: 4 times); M's own field runs off on the example's way " \
        "from R %.1f to %.1f on" % (*deep, *sorted(lim))


CHECKS = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]


def main():
    both, bad = not {"--selftest", "--mutants"} & set(sys.argv), 0
    if both or "--selftest" in sys.argv:
        for f in CHECKS:
            ok, text = f()
            bad += not ok
            print("%s %s: %s" % ("ok  " if ok else "FAIL", f.__name__, text))
    if both or "--mutants" in sys.argv:
        for f in CHECKS:
            MUT.clear()
            MUT.add(f.__name__)
            ok = f()[0]
            bad += bool(ok)
            print("broken %s: %s" % (f.__name__, "NOT CAUGHT" if ok else "caught"))
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
