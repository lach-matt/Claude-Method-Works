#!/usr/bin/env python3
"""guides_782.py -- two ring guides, one on each plane: what draws, what pushes, does the gap stand (item 782).

Page: GUIDES-782.md.  Own code from the laws; nothing of the record's scripts is imported.
Units: a = r_h = 1, c = 1; s a half plane's push, 3/(8 pi G5 l), so 8 pi G5 = 3/(s l) and E = pi^2 s a^2 l.
Force for each length of guide in s a^2/l.  L: l in units of a (smallest, largest).
Shape: lines in circles between walls at A = 7.187 and B2 = 16.63, r H = C (so B = C/sqrt(r^2 - C^2)), gap D = 3.8.
  exact:    K1 (junction), the law's kernel, K2's local term, the sum rules in K3.
  computed: K2 to K11, K13.   estimate: K12, K14.
  READ from the record: l, a, D, w, the walls, the need of 23 to 76 s a^2, a holder k needs high, 7e-20 E of
            light at the mouth at once.
  READ from the thread: its holder, 8.13352, 1.31274, 7.97166, 0.982163, 0.99397, its street's settings, 0.04355.
  assumed:  nothing pulls or presses harder than it weighs; what is on a plane stays on it; first order in weight/(s l).

  K1  the loaded junction, exact: how many plane-times-guide terms part the planes (two)
  K2  the thread's own sums: 96.576, 8.13352, 1.31274, smooth walls, the logarithm at a thin wall
  K3  the least holders: floor, solid core with one hoop, two hoops; that they add up to weight at rest
  K4  draw, push and stiffness for each holder; how much the stresses add to the draw
  K5  the draw again by a double sum in plain space
  K6  stronger lines, nearer planes: does the draw ever win
  K7  newtons; the share of what the gap's holder bears; guides without planes: how soon they meet
  K8  the dent in the planes, with a holder and with none; steadiness
  K9  the light's own wave: pace, whole passage, weight of lines, for thin and thick walls
  K10 the guides' own gravity on the light's pace; thin walls again
  K11 95.88: ports and sweep
  K12 set round a throat: amounts and sign
  K13 the electrons' own law in place of 676's: is light held
  K14 a squeezed wall buckles; light's own weight in a guide

Run: python3 guides_782.py --selftest | --mutants
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np                                                    # noqa: E402
from numpy.polynomial.legendre import leggauss                        # noqa: E402
from scipy.integrate import quad, solve_ivp                           # noqa: E402
from scipy.optimize import brentq, linprog, minimize_scalar           # noqa: E402
from scipy.special import ellipkm1, i0e, i1e, j0, j1, jv, k0, k0e, k1e  # noqa: E402

PI, GN, CC, W = math.pi, 6.67430e-11, 299792458.0, 1.03
LM, AM = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)                    # metres (READ)
ELL = [p / q for p, q in zip(LM, AM)]
A, B2, D0 = 7.187, 16.63, 3.8
C0 = A * 0.3143 / math.sqrt(1 + 0.3143 ** 2)
X3, W3 = leggauss(300)
ETA = np.diag([-1.0, 1, 1, 1])


def seg(lo, hi, x=X3, w=W3):
    return lo + (hi - lo) * (x + 1) / 2, w * abs(hi - lo) / 2


# ------------------------------------------------------------------------------- guides as (r, dr, weight, rr, ff, zz)
class Ring:
    def __init__(s, C=C0):
        s.C = C
        s.u = lambda r: 1 / np.sqrt(1 - (C / r) ** 2)
        r, w = seg(A, B2)
        u = s.u(r)
        s.lines = [(r, w, u - 1, 1 - 1 / u, 1 - u, 1 - 1 / u)]
        s.p1, s.p2 = 1 - 1 / s.u(A), 1 - 1 / s.u(B2)
        s.lam = tot(s.lines)
        s.end = (2 * PI * r * w * (1 - 1 / u)).sum()                  # push on the ends, borne along the way

    def hoop(s, which, d):
        R, S, g = ((A, s.p1 * A, -1), (B2, -s.p2 * B2, 1))[which]
        r, w = seg(R, R + g * d)
        return r, w, abs(S) * R / r / d, 0 * r, S * R / r / d

    def along(s, parts):
        """spread the pull along the way over the parts by their weight"""
        k = -s.end / tot([q + (0,) for q in parts])
        return s.lines + [q + (k * q[2],) for q in parts]

    def hoops(s, d=0.02):
        return s.along([s.hoop(0, d), s.hoop(1, d)])

    def core(s, d=0.02):
        r, w = seg(0, A)
        o = s.p1 * np.ones_like(r)
        return s.along([(r, w, o, o, o), s.hoop(1, d)])


def tot(P):
    return sum((2 * PI * q[0] * q[1] * q[2]).sum() for q in P)


def trace(P):
    return sum((2 * PI * r * w * (rr + ff + zz - rho)).sum() for r, w, rho, rr, ff, zz in P)


def waves(P, p, still=True):
    """by waves along the sheet: weight, stress along p, across p, along the way"""
    T = np.zeros((4, len(p)))
    for r, w, rho, rr, ff, zz in P:
        J0, J2, m = j0(np.outer(p, r)), jv(2, np.outer(p, r)), 2 * PI * r * w
        T[0] += J0 @ (m * rho)
        if still:
            e, o = J0 @ (m * (rr + ff) / 2), J2 @ (m * (rr - ff) / 2)
            T[1:] += np.array([e - o, e + o, J0 @ (m * zz)])
    return T


def draw(P, D=D0, still=True, slope=False, top=12.0):
    p, w = seg(0, top, *leggauss(400))
    T = waves(P, p, still)
    x = 1.5 * ((T * T).sum(0) - (T[1] + T[2] + T[3] - T[0]) ** 2 / 3) * np.exp(-p * D) * w * p / (2 * PI)
    return (x * p).sum() if slope else x.sum()


# ------------------------------------------------------------------------------------------------------------- checks
def k1(mut=False):
    """s = l = 1, so 8 pi G5 = 3.  Outside K = -eta + k - 3 (t - eta tr t/3); the sheet's own bend from either side"""
    rng = np.random.default_rng(1)
    tr, dot = (lambda M: np.trace(ETA @ M)), (lambda M, N: (ETA @ M @ ETA * N).sum())
    hat = lambda t: t - ETA * tr(t) / 3                               # noqa: E731
    worst = far = 0.0
    for _ in range(20):
        t, k = (0.05 * (M + M.T) for M in rng.normal(size=(2, 4, 4)))

        def off(x):                                                   # same inner shape read off from both sides
            ki = k + x * ETA
            ko = ki - ETA - 3 * hat(t)
            return tr(ki) ** 2 - dot(ki, ki) - (tr(ko) ** 2 - dot(ko, ko) - 12)
        x = brentq(off, -3, 3, xtol=1e-15)
        ki = k + x * ETA
        worst = max(worst, abs(tr(ki) - (-tr(t) + dot(ki, t) - 1.5 * (dot(t, t) - tr(t) ** 2 / 3))))
    for _ in range(20):                                               # two sheets: own field half each way
        t1, t2 = (1e-3 * (M + M.T) for M in rng.normal(size=(2, 4, 4)))
        gap = 0.0
        for me, you in ((t2, t1), (t1, t2)):
            ki = 1.5 * hat(me) - 1.5 * hat(you)
            gap -= -tr(me) + dot(ki, me) - 1.5 * (dot(me, me) - tr(me) ** 2 / 3)
        n = 2 if not mut else 1                                       # mutant: one mixed term, as in the first sum
        law = -n * (tr(t1) + tr(t2)) / 4 - 1.5 * (dot(t1, t2) - tr(t1) * tr(t2) / 3)
        far = max(far, abs(-gap / 2 - law) / abs(gap))
    return worst < 1e-12 and far < 1e-12, (
        "the bend from both sides: tr k = -tr t/(s l) + k.t/s - (3/2)(t.t - (tr t)^2/3)/(s^2 l), off by %.0e; two "
        "loaded sheets: force on each = -(tr t1 + tr t2)/(2 l) - (3/2)(t1.t2 - ..)/(s l), off by %.0e. So two mixed "
        "terms" % (
            worst, far))


def thread(p, dw=0.0, mut=False):
    """its holder: no stress along the way anywhere, thin or smooth hoops, weight 2 p + 2 |hoop|"""
    J = lambda r, w, f: j0(np.outer(p, r)) @ (2 * PI * r * w * f)     # noqa: E731
    if not dw:
        r, w = seg(A, B2)
        t = np.sqrt(1 - (C0 / r) ** 2)
        S = [(R, g * R * (1 - math.sqrt(1 - (C0 / R) ** 2))) for R, g in ((A, 1), (B2, -1))]
        U = J(r, w, 1 / t - 1 + 2 * (1 - t)) + sum(2 * abs(x) * 2 * PI * R * j0(p * R) for R, x in S)
        return U, J(r, w, 2 - t - 1 / t) + sum(x * 2 * PI * R * j0(p * R) for R, x in S), S
    one = lambda y: (lambda q: 35 * q ** 4 - 84 * q ** 5 + 70 * q ** 6 - 20 * q ** 7)(np.clip(y, 0, 1))  # noqa: E731
    d1 = lambda y: np.where((y > 0) & (y < 1), 140 * y ** 3 * (1 - y) ** 3, 0)                           # noqa: E731
    U = V = 0
    for lo, hi in ((A - dw, A + dw), (A + dw, B2 - dw), (B2 - dw, B2 + dw)):
        r, w = seg(lo, hi)
        x, y = (r - A + dw) / 2 / dw, (B2 + dw - r) / 2 / dw
        H = C0 * one(x) * one(y) / r
        t = np.sqrt(1 - H * H)
        h = H / t * C0 * (d1(x) * one(y) - one(x) * d1(y)) / 2 / dw
        U, V = U + J(r, w, 1 / t - 1 + 2 * (1 - t) + 2 * abs(h)), V + J(r, w, 2 - t - 1 / t + h)
    return U, V, None


def k2(mut=False):
    p, w = seg(0, 12, *leggauss(500))

    def f(dw=0.0):
        U, V, _ = thread(p, dw)
        g = (U * U + (U * V if not mut else 0) + V * V) * w * p * np.exp(-p * D0) / (2 * PI)
        return g.sum(), (g * p).sum()
    U, V, S = thread(np.array([1e-9]))
    thin, soft = f(), f(0.5)
    R, x = S[0]                                                       # h00 = (6/(s l)) G (T00 + T/3), G = 1/(4 pi r)

    def h00(d):                                                       # at a distance d from a thin ring, over the sheet
        G = 4 * R * ellipkm1(d * d / (4 * R * R + d * d)) / math.sqrt(4 * R * R + d * d) / (4 * PI)
        return 6 * G * (2 * abs(x) + (x - 2 * abs(x)) / 3)
    one = (h00(1e-5) - h00(1e-4)) / math.log(10)
    size = (h00(1e-5) - one * math.log(8 * R / 1e-5)) / one
    said = (4 * abs(x) + x) / PI
    ok = abs(U[0] - 96.57615) < 1e-4 and abs(V[0]) < 1e-9 and abs(thin[0] - 8.13352) < 1e-4 and abs(
        thin[1] - 1.31274) < 1e-4 and abs(soft[0] - 7.97166) < 1e-4 and abs(soft[1] - 1.28376) < 1e-4
    ok = ok and abs(one / said - 1) < 1e-5 and abs(size) < 1e-4
    return ok, ("its holder: weight %.5f, cross trace %.0e; draw %.5f, stiffness asked %.5f; smooth walls %.5f, "
                "%.5f; push by both mixed terms %.3f, so apart by %.2f. Logarithm at the inner wall %.3f a/l each "
                "e-fold (%.0e, %.0e), its formula %.3f" % (
                    U[0], V[0], *thin, *soft, U[0], U[0] - thin[0], one, one / ELL[0], one / ELL[1], said))


def least(g, through, n=60, far=24.0):
    """least weight that holds walls and ends, weight >= every stress; with or without struts through the lines' room"""
    e = np.unique(np.r_[np.linspace(0, A, n + 1), np.linspace(A, B2, n + 1), np.linspace(B2, far, n // 3)])
    m, r, d = len(e) - 1, (e[1:] + e[:-1]) / 2, np.diff(e)
    k = m + 1
    N = 4 * m + 3 * k                                                 # rr, ff, zz, weight in cells; hoops without rr
    I = np.eye(N)
    cell, ring = (lambda t: I[t * m:(t + 1) * m]), (lambda t: I[4 * m + t * k:4 * m + (t + 1) * k])
    M = -ring(0).copy()
    M[:m] += r[:, None] * cell(0) - d[:, None] / 2 * cell(1)
    M[1:] -= r[:, None] * cell(0) + d[:, None] / 2 * cell(1)
    b = np.where(np.isclose(e, A), g.p1 * A, 0) - np.where(np.isclose(e, B2), g.p2 * B2, 0)
    M = np.vstack([M, 2 * PI * ((r * d) @ cell(2) + e @ ring(1))])
    up = [q * cell(t) - cell(3) for t in range(3) for q in (1, -1)]
    up += [q * ring(t) - ring(2) for t in (0, 1) for q in (1, -1)]
    shut = np.zeros(N, bool)
    if not through:
        i, j = (r > A) & (r < B2), (e > A + 1e-9) & (e < B2 - 1e-9)
        shut = np.r_[np.tile(i, 4), np.tile(j, 3)]
    s = linprog(2 * PI * ((r * d) @ cell(3) + e @ ring(2)), np.vstack(up), np.zeros(6 * m + 4 * k), M, np.r_[b, -g.end],
                bounds=[(0, 0) if q else (None, None) for q in shut], method="highs")
    return s.fun, [(r, d, *(s.x[t * m:(t + 1) * m] for t in (3, 0, 1, 2)))]


def k3(mut=False):
    g = Ring()
    floor, no = least(g, True)[0] / g.lam, least(g, False)[0] / g.lam
    by = (PI * A * A * g.p1 + 2 * PI * B2 * B2 * g.p2) / g.lam
    P = [g.core(), g.hoops()] if not mut else [g.lines, g.hoops()]
    two = tot(P[1]) / g.lam - 1
    sums = [trace(q) / tot(q) for q in P]
    ok = abs(floor * g.lam / g.end - 1) < 1e-6 and abs(no - by) < 1e-6 and all(abs(x + 1) < 1e-6 for x in sums)
    return ok and abs(two - 2.337) < 2e-3, (
        "lines weigh %.3f s a^2; a holder at least: with struts through the lines' room %.3f of that (the push on the "
        "ends), without %.3f (solid core and one hoop, by hand %.3f), two thin hoops %.3f. Whole guides: sum of "
        "stresses less weight = %.6f, %.6f of the weight: weight at rest" % (g.lam, floor, no, by, two, *sums))


def cases():
    g = Ring()
    return g, (("struts", g.lines + least(g, True, 100)[1]), ("core", g.core()), ("two hoops", g.hoops()))


def k4(mut=False):
    g, c = cases()
    out = []
    for n, P in c:
        lam = tot(P)
        out.append((n, 2 * lam * 31.80 / PI ** 2, lam * (1 if not mut else 0.05), draw(P), draw(P, slope=True), draw(
            P, still=False)))
    bare = -trace(g.lines), draw(g.lines), draw(g.lines, 1e-3, top=60)
    ok = all(x[2] > 10 * x[3] for x in out) and abs(bare[0] - 0.5635) < 1e-3 and abs(out[1][3] - 1.686) < 2e-3
    return ok, "; ".join("%s: %.0f E, push %.1f, draw %.2f, apart by %.1f, draw falls by %.2f an r_h, as mere weight "
                         "it would draw %.2f" % (n, E, p, d, p - d, q, m) for n, E, p, d, q, m in out) + (
        "; lines alone: push %.3f, draw %.3f (wide against the gap %.3f); one mixed term %.4f, with loose dust as "
        "heavy %.4f; held by as much weight, both terms %.2f" % (*bare, bare[0] / 2, (bare[0] + g.lam) / 2, 2 * g.lam))


def k5(mut=False):
    g = Ring()
    r, w = seg(A, B2, *leggauss(40))
    m = r * w * (g.u(r) - 1) * 2
    f = (np.arange(400) + 0.5) * PI / 200
    R2 = r[:, None, None] ** 2 + r[None, :, None] ** 2 - 2 * r[:, None, None] * r[None, :, None] * np.cos(f)
    K = (D0 / (4 * PI * (R2 + D0 * D0) ** (1.5 if not mut else 1.4))).mean(2)
    q = [(x[0], x[1], 2 * x[2], 0 * x[0], 0 * x[0], 0 * x[0]) for x in g.lines]
    H = draw(q)
    F = 3 * (2 / 3) * (2 * PI) ** 2 * (m @ K @ m)                     # (3/(s l)) x (1 - 1/3) x the double sum
    return abs(F / H - 1) < 1e-4, "twice the lines' weight, no stress: %.5f by waves, %.5f by plain sums" % (H, F)


def k6(mut=False):
    row = []
    for b in (0.3143, 0.6, 1.0, 1.4, 3.0, 8.0):
        g = Ring(A * b / math.sqrt(1 + b * b))
        row.append((b, *(draw(P, D) / tot(P) for D in (D0, 1.0) for P in (g.core(), g.hoops()))))
    if mut:
        row = [(q[0], 2 * q[1], *q[2:]) for q in row]                 # mutant: one mixed term
    ok = all(max(q[1:3]) < 1 for q in row) and row[-1][3] > 1 and row[0][4] < 1
    u = math.sqrt(2)                                                  # b = 1, endless width, over the holder's 2 s/l
    x = 1.5 * (2 * (u - 1) ** 2 + 2 * (1 - 1 / u) ** 2 - (2 * (u - 2 + 1 / u)) ** 2 / 3) / 2
    return ok, "wide bundle, b 1: its lines draw with %.2f of the holder's need, held they push with %.2f; " % (
        x, u - 1) + "draw over push at gap 3.8 (core, hoops) and at gap 1: " + "; ".join(
        "b %.2f: %.2f, %.2f and %.2f, %.2f" % q for q in row)


def k7(mut=False):
    _, c = cases()
    out, unit = [], [3 * CC ** 4 / (8 * PI * GN * l * l) * a * a for l, a in zip(LM, AM)]
    for n, P in c:
        lam, y = tot(P), np.linspace(0, D0, 60)
        F = np.array([draw(P, max(d, 0.02)) for d in y])
        U = np.r_[0, np.cumsum((F[1:] + F[:-1]) / 2 * np.diff(y))]
        x, w = seg(0, math.sqrt(D0))
        t = (w * 2 * x / np.sqrt(4 * (U[-1] - np.interp(D0 - x * x, y, U)) / lam)).sum()
        out.append((n, lam - F[-1], F[-1], *(t * math.sqrt(L) for L in ELL), (lam - F[-1]) / (PI * B2 ** 2) / 2))
    net = [out[1][1] * 31.8 * u * (1 if not mut else 1e3) for u in unit]
    ok = 2e30 < net[0] < 3e30 and 5e24 < net[1] < 7e24 and all(q[5] < 0.03 for q in out)
    text = "s a^2 = %.2e, %.2e N; s a^2/l = %.1e, %.1e N/m; " % (*unit, *(u / l for u, l in zip(unit, LM)))
    return ok, text + "; ".join(
        "%s: apart by %.1f, draw alone %.2f; if free of the planes they'd meet after %.0e, %.0e clocks; spread over "
        "its room, %.3f of what the gap's holder balances" % q for q in out) + (
        "; over the whole length %.1e, %.1e N apart; light runs through in %.1e, %.1e clocks" % (
            *net, *(31.8 * x for x in ELL)))


def k8(mut=False):
    g = Ring()
    P = g.core()
    net, S = tot(P) - draw(P), tot(P)
    out = []
    for L in ELL:
        ran = math.sqrt(L * D0 / 8)                                   # a turned holder, k = 1: rate^2 = 8 k/(l D)
        mid = lambda R: net / S * sum((2 * PI * r * w * (h - rr - ff - zz) * k0(np.maximum(r, 1e-9) / R)).sum()  # noqa
                                      for r, w, h, rr, ff, zz in P) / PI / L * (1 if not mut else L)
        far = net / PI * math.log(31.8 * L / 12) / L
        soft = PI / math.log(31.8 * L / 12) / (draw(P, slope=True) / L)
        out.append((ran, mid(ran), net / PI * k0(100 / ran) / L, far, far * draw(P) / net, soft))
    hold = 4 * PI * B2 ** 2 / D0
    ok = all(q[1] < 1e-5 and q[5] > 1e6 for q in out) and hold > 1e3 * draw(P, slope=True)
    return ok, "; ".join("range %.0f a; gap wider by %.1e a (100 a out: %.1e); with no holder of the gap's stiffness "
                         "%.1e, and drawn only, narrower by %.1e; the planes' tension over the draw's slope: %.0e" % q
                         for q in out) + "; the holder's stiffness (k = 1) over that slope %.0f; back in line " \
        "sideways with %.2f s a/l" % (hold / draw(P, slope=True), draw(P, slope=True) / 2)


class Mode:
    """light swung outward, H round: g = r h.  r H of the lines climbs evenly over a depth d inside A, falls past B2"""
    def __init__(s, d=0.0, old=False):
        s.d, s.old = d, old
        s.at = [A - d, A, B2, B2 + d] if d else [A, B2]
        s.k = brentq(s.miss, W * 1.0008, W * 1.02, xtol=1e-14)
        s.n, s.q = s.k / W, math.sqrt(s.k ** 2 - W * W)
        s.fields()

    def H(s, r):
        if s.d:
            return C0 * np.clip(np.minimum((r - A + s.d) / s.d, (B2 + s.d - r) / s.d), 0, 1) / r
        i = (r > A) & (r < B2)
        if s.old:
            b = 0.3143 * A / r
            return np.where(i, b / np.sqrt(1 + b * b), 0)
        return np.where(i, C0 / r, 0)

    def go(s, k, keep=False):
        q, a = math.sqrt(k * k - W * W), s.at[0]
        y, sol = [a * i1e(q * a), q * i0e(q * a)], []

        def rhs(r, y):
            t = math.sqrt(1 - float(s.H(np.array(r))) ** 2)
            return [t * r * y[1], (k * k / t - W * W / t ** 3) * y[0] / r]
        for lo, hi in zip(s.at, s.at[1:]):
            z = solve_ivp(rhs, (lo + 1e-10, hi - 1e-10), y, method="DOP853", rtol=1e-10, atol=1e-13, dense_output=keep)
            y = z.y[:, -1]
            sol.append(z.sol)
        return y, sol, q

    def miss(s, k):
        y, _, q = s.go(k)
        b = s.at[-1]
        return -y[0] * q * k0e(q * b) - y[1] * b * k1e(q * b)

    def fields(s):
        y, sol, q = s.go(s.k, True)
        a, b, x = s.at[0], s.at[-1], leggauss(50)
        c = y[0] / (b * k1e(q * b))
        rooms = [(lo, hi, lambda r: (r * i1e(q * r) * np.exp(q * (r - a)), q * i0e(q * r) * np.exp(q * (r - a))))
                 for lo, hi in ((0, a / 2), (a / 2, a))]
        rooms += [(lo, hi, z) for lo, hi, z in zip(s.at, s.at[1:], sol)]
        lo, st = b, 4.0
        while lo < b + 25 / q:
            rooms.append((lo, lo + st, lambda r: (c * r * k1e(q * r) * np.exp(q * (b - r)),
                                                  -c * q * k0e(q * r) * np.exp(q * (b - r)))))
            lo, st = lo + st, st * 1.4
        R, wt, g, e = [], [], [], []
        for lo, hi, f in rooms:
            r, w = seg(lo, hi, *x)
            v = f(r)
            R, wt, g, e = R + [r], wt + [w], g + [v[0]], e + [v[1]]
        s.R, wt, g, e = (np.concatenate(v) for v in (R, wt, g, e))
        s.wt, s.h, s.ez = 2 * PI * s.R * wt, g / s.R, e / W
        H = s.H(s.R)
        s.t = np.sqrt(1 - H * H)
        s.B, s.b, s.er = H / s.t, s.h / s.t ** 3, s.n * s.h / s.t
        s.P = (s.er * s.h * s.wt).sum() / 2

    def passage(s, D=D0, walls=1.0):
        """whole first-order stress, the walls' own shaking in it; a whole passage in l"""
        p, w = seg(0, 30 / D, *leggauss(240))
        J0, J1, J2 = (jv(i, np.outer(p, s.R)) for i in (0, 1, 2))
        Bb, m, t = s.B * s.b, s.wt, s.t
        T00, T0z = J0 @ (m * t * Bb), J0 @ (m * t * s.er * s.B)
        even, odd = J0 @ (m * Bb * (t ** 3 - t) / 2), -(J2 @ (m * Bb * (t ** 3 + t) / 2))
        Tz, T0p = J0 @ (m * Bb * t ** 3), -(J1 @ (m * t * s.B * s.ez))
        if s.d:                                                       # currents J = (r H)'/r; f = -J b, power J e_z
            J = C0 / s.d / s.R * (((s.R > A - s.d) & (s.R < A)) * 1.0 - ((s.R > B2) & (s.R < B2 + s.d)))
            f, g = J1 @ (m * J * s.b), J0 @ (m * J * s.ez)
        else:
            f = g = 0
            for R, I in ((A, C0), (B2, -C0)):
                i = np.sort(np.argsort(abs(s.R - R))[:6])
                b = np.interp(R, s.R[i], s.h[i]) / math.sqrt(1 - (C0 / R) ** 2)
                f, g = f + 2 * PI * I * b * j1(p * R), g + 2 * PI * I * np.interp(R, s.R[i], s.ez[i]) * j0(p * R)
        T0p, T00 = T0p - walls * f / W, T00 - walls * (p * f / W + g) / W
        s.kept = abs(-W * T00 + s.k * T0z + p * T0p).max() / abs(T00).max()
        x = T00 ** 2 + (even + odd) ** 2 + (even - odd) ** 2 + Tz ** 2 - 2 * T0p ** 2 - 2 * T0z ** 2
        x -= (2 * even + Tz - T00) ** 2 / 3
        Q = np.sqrt(p * p + s.q ** 2)
        return 2 * PI * s.P / (3 * W * (w * p / (2 * PI) * x * np.exp(-Q * D) / (2 * Q)).sum())

    def weight(s, L):
        f = lambda r: 2 * PI * r * (1 / math.sqrt(1 - float(s.H(np.array(r))) ** 2) - 1)                  # noqa: E731
        return 2 * L / PI ** 2 * sum(quad(f, lo + 1e-10, hi - 1e-10)[0] for lo, hi in zip(s.at, s.at[1:]))


def k9(mut=False):
    out = []
    for d in (0.0, 0.1, 0.33, 1.0):
        m = Mode(d)
        L = m.passage(walls=0.0 if mut else 1.0)
        out.append((d, m.n, L, m.weight(L), m.kept))
        if not d:
            f = m.er * m.h * m.wt / 2 / m.P
            rooms = [f[m.R < A].sum(), f[(m.R > A) & (m.R < B2)].sum(), f[m.R > B2].sum()]
    o = out[0]
    ok = abs(o[1] - 1.00442) < 1e-5 and abs(o[2] - 31.80) < 0.01 and abs(o[3] - 81.56) < 0.02 and abs(
        out[1][2] / o[2] - 1) < 0.02 and max(q[4] for q in out) < 1e-3
    text = "; ".join("walls %.2f thick: pace 1/%.5f, passage %.2f l, lines %.2f E (kept to %.0e)" % q for q in out)
    return ok, text + (
        "; light's flow inside the inner wall, between, outside: %.2f, %.2f, %.2f" % tuple(rooms))


def k10(mut=False):
    m, g = Mode(), Ring()
    tie = PI / 2 / 31.80
    p, w = seg(0, 12, *leggauss(400))
    f = j0(np.outer(p, m.R)) @ (m.wt * m.er * m.h) / 2 / m.P

    def slow(P):
        T = waves(P, p)
        x = 3 * W * w * f * (T[0] + T[3]) / (4 * PI)
        return x.sum() / tie, (x * np.exp(-p * D0)).sum() / tie
    rows = [slow(P) for P in (g.core(1.0), g.core(0.01), g.hoops(1.0), g.hoops(0.01))]
    if mut:
        rows[1] = (rows[1][0] * 2, rows[1][1])
    move = max(abs(sum(rows[i + 1]) / sum(rows[i]) - 1) for i in (0, 2))
    alike = 0.2 / (rows[3][0] - rows[3][1])
    dense = [g.p1 * A, g.p2 * B2]
    return move < 0.01 and 0.01 < alike < 0.2, (
        "both guides slow the light by %.0f (core) or %.0f (hoops) times the tie, alike on both; walls 1 or 0.01 thick "
        "change that by %.4f of itself; guides alike to %.2f in weight cost under 1 in 100; hoops thinner than %.2f "
        "and %.2f a are denser than a plane's half push" % (sum(rows[1]), sum(rows[3]), move, alike, *dense))


def k11(mut=False):
    out = []
    for old in (False, True):
        m = Mode(old=old)
        g = m.R * np.exp(-(m.R / 14.14035) ** 2)
        x = m.wt / (m.t if not mut else m.t ** 40)
        out.append((g * m.h * x).sum() ** 2 / ((g * g * x).sum() * (m.h ** 2 * x).sum()))
        if not old:
            o = minimize_scalar(lambda s: -(m.er * m.R * np.exp(-(m.R / s) ** 2) * m.wt).sum() ** 2 / (
                (m.er ** 2 * m.wt).sum() * ((m.R * np.exp(-(m.R / s) ** 2)) ** 2 * m.wt).sum()), bounds=(8, 25),
                method="bounded")
    rho, n, T = np.linspace(-2, 2, 101), 4000, 15.0
    a, b, J = np.ones(101, complex), np.zeros(101, complex), PI / 2 * T / n
    for i in range(n):
        d = rho + 2 * math.tan((1 - 2 * (i + 0.5) / n) * math.atan(24))
        q = np.sqrt(1 + d * d)
        c, s = np.cos(q * J), np.sin(q * J) / q
        a, b = (c - 1j * s * d) * a - 1j * s * b, (c + 1j * s * d) * b - 1j * s * a
    least_ = (abs(b) ** 2).min()
    all_ = out[0] ** 2 * 0.99397
    ok = abs(out[0] - 0.982163) < 2e-6 and abs(least_ - 0.995872) < 2e-5 and abs(all_ - 0.9588) < 1e-4
    bill = [15 * 81.56 * x for x in (1, 2.747, 96.576 / 12.658)]
    return ok, ("one port %.6f for r H constant (%.6f for the old 1/r lines); sweep of 15 lengths at worst %.6f; ports "
                "squared x 0.99397 = %.5f, x the sweep %.5f; by the electric side alone %.4f a port; 15 lengths of "
                "lines weigh %.0f E, with core and hoop %.0f, with the thread's holder %.0f" % (
                    *out, least_, all_, out[0] ** 2 * least_, -o.fun, *bill))


def k12(mut=False):
    lo, hi, R = 1.7, 3.2, 2.45
    room, near = 4 * PI / 3 * (hi ** 3 - lo ** 3), D0 * (D0 ** 2 + 4 * R * R)
    out = []
    for L in ELL:
        for b in (1.0, 1.4):
            x = 2 * (math.sqrt(1 + b * b) - 1) * room                 # weight a plane, lines and as much holder, s a^3
            if mut:
                x *= 1e3 if L < 1e9 else 1e5
            out.append((b, x / PI ** 2 / L, x * x / (PI ** 2 * near) / L, x / L))
        out.append(tuple(math.sqrt(n * near / PI ** 2 / L) for n in (23, 76)) + (near / L, 7e-20))
    ok = all(q[3] > q[2] and q[2] < 1e-5 for q in (out[0], out[1], out[3], out[4]))
    whole = [x * 31.8 for x in (34.77, 96.576)]
    return ok, "; ".join("b %.1f: %.1e E a plane, draw %.1e, push %.1e s a^2" % q if len(q) == 4 and q[0] >= 1 else
                         "asked %.1e to %.1e E a plane, the draw wins from %.1e E, light there %.0e E" % q
                         for q in out) + "; whole guides push a plane with %.0f or %.0f s a^2, outward" % (*whole,)


def electron(x):
    """one loop, field x in units of the electron's: t = H/B and dH/dB"""
    def f(y, n):
        if y < 1e-2:
            return -4 * y ** 3 / 45 if n == 1 else -12 * y * y / 45
        if y > 30:
            return 1 - 2 * y / 3 if n == 1 else -2 / 3
        s = math.sinh(y)
        if n == 1:
            return 1 / math.tanh(y) - y / s ** 2 - 2 * y / 3
        return -2 / s ** 2 + 2 * y * math.cosh(y) / s ** 3 - 2 / 3
    q, w = seg(-14, 4)
    z = np.exp(q)
    I = [(w * np.exp(-z) * np.array([f(x * v, n) for v in z]) * z ** (n - 2)).sum() for n in (1, 2)]
    k = 1 / 137.035999 / (2 * PI)
    return 1 + k * I[0] / x, 1 + k * I[1]


def k13(mut=False):
    c = W * W / 2
    r, w = seg(A, B2, *leggauss(12))
    lo, hi = (c * sum(v * u * (1 / e - 1 / t) for u, v in zip(r, w) for t, e in [electron(x * A / u)])
              for x in (94.69, 94.69 * B2 / A))
    t = np.sqrt(1 - (C0 / r) ** 2)
    ours = c * (w * r * (t ** -3 - 1 / t)).sum() * (1 if not mut else 0.1)
    allq = c * 0.006 * (B2 ** 2 - A ** 2) / 2
    t, e = electron(0.05)
    weak = (1 / e - 1 / t) / 0.05 ** 2 / (4 / 137.036 / 45 / PI)
    return 0.04 < lo < 0.04355 < hi < 0.045 and ours > 1 and allq < 1 and abs(weak - 1) < 0.01, (
        "has to reach 1: electrons alone %.4f (94.69 at the inner wall) to %.4f (at the outer), the thread's 0.04355; "
        "all known charges at most %.2f, so bluer light, %.1f times; 676's law %.2f. Weak field over the known law "
        "%.4f" % (
            lo, hi, allq, allq ** -0.5, ours, weak))


def k14(mut=False):
    # a thin ring under pressure p buckles from p = Y d^3/(4 r^3); no stiffer than it weighs: Y <= N p r/d
    need = [4 * (A / d) ** 2 * (1 if not mut else 1e-4) for d in (0.33, 1.0, 3.0)]
    run = [31.8 * l / CC for l in LM]
    light = [t / T for t, T in zip(run, (660.0, 1.8e4))]              # E in 11 minutes, 5 hours (READ)
    return min(need) > 10 and max(light) < 1e-15, (
        "an inner hoop 0.33, 1, 3 a thick has to weigh %.0f, %.0f, %.0f times the least so as not to buckle; light in "
        "a guide at once %.0e, %.0e E" % (*need, *light))


CHECKS = [("K%d" % i, f) for i, f in enumerate((k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14), 1)]


def main(argv):
    t0, bad = time.time(), 0
    mut = "--mutants" in argv
    for n, f in CHECKS:
        ok, note = f(mut) if mut else f()
        bad += ok if mut else not ok
        word = ("MISSED" if ok else "caught") if mut else ("ok " if ok else "BAD")
        print("%-4s%s %s" % (n, word, "" if mut else note), flush=True)
    print("%s: %d of %d, %.0f s" % ("mutants caught" if mut else "checks", len(CHECKS) - bad, len(CHECKS),
                                    time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
