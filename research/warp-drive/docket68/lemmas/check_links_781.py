#!/usr/bin/env python3
"""check_links_781.py -- second reading of LINKS-781.md: the links by which shared bits could pull the planes together.

Page: CHECK-LINKS-781.md.  Own code from the laws; nothing of links_781.py or of the record's scripts is imported.
Units: a = 1 the throat's radius, hbar = c = 1, s half a plane's push, F in s a^2; E the README's energy, l the bulk's
reach.  Pairs: smallest and largest l.  Lines by 676's law (Born and Infeld's), b their field in the throat.
The neck: r = 1 + x^2, sqrt(r^4 + b^2) sin(psi) = sqrt(1 + b^2) + (pull inside r); its second change for a normal shift
u(length) Y_l with the lines free (l > 0) or kept (l = 0), written out by hand; its motion followed with 130 nodes.
  exact:    K5's rule and the level neck, K7 (law), K8 (thin planes), K9 (turning mass), K10's law, K11, K13.
  computed: K1 to K6, K8 to K10 amounts, K12's motion.   estimate: K4's far road, K12.
  read:     l, r_h; the page's own numbers, compared here.   assumed: thin sheets, Einstein's law at first order in
            weights, a pull held at its distance from the middle, the gap at rest held far out.
Run: python3 check_links_781.py [--selftest | --mutants]
"""

import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigh, eigh_tridiagonal
from scipy.optimize import brentq, minimize_scalar

PI, HB, C, GN = math.pi, 1.054571817e-34, 299792458.0, 6.6743e-11
ELL, A0 = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)
LA = [l / a for l, a in zip(ELL, A0)]  # E = pi^2 LA s a^3
SS = [3 * C**4 / (8 * PI * GN * l * l) * a**4 / HB / C for l, a in zip(ELL, A0)]
QE = math.sqrt(4 * PI / 137.036)
WIDE, NEAR = (3.16, 0.84), (1.7, 0.5)


# ------------------------------------------------------------ the still neck under a pull that is held in place
def spread(spot, cut):
    """how the pull is spread over r, and its slope.  (r0, width): a bell, none nearer than cut; ('shell', r1, r2):
    nought outside; ('waist', R): even through the waist, out to R; ('mix', A, B, x): A and x of B"""
    if spot[0] == "mix":
        (g1, d1), (g2, d2) = spread(spot[1], cut), spread(spot[2], cut)
        return lambda r: g1(r) + spot[3] * g2(r), lambda r: d1(r) + spot[3] * d2(r)
    if spot[0] == "shell":
        w = PI / (spot[2] - spot[1])
        on = lambda r: (r > spot[1]) & (r < spot[2])
        return lambda r: on(r) * np.sin(w * (r - spot[1])) ** 2, lambda r: on(r) * w * np.sin(2 * w * (r - spot[1]))
    if spot[0] == "waist":
        y = lambda r: np.clip((r - spot[1]) / 0.1, -300, 300)
        s = lambda r: 0.5 * (1 - np.tanh(y(r)))
        return lambda r: r * r * s(r), lambda r: 2 * r * s(r) - r * r * 5 / np.cosh(y(r)) ** 2
    e = lambda r: np.exp(-(((r - spot[0]) / spot[1]) ** 2) / 2)
    de = lambda r: -e(r) * (r - spot[0]) / spot[1] ** 2
    if not cut:
        return e, de
    y = lambda r: np.clip((r - cut) / 0.05, -300, 300)
    s = lambda r: 0.5 * (1 + np.tanh(y(r)))
    return lambda r: e(r) * s(r), lambda r: de(r) * s(r) + e(r) * 10 / np.cosh(y(r)) ** 2


class Neck:
    def __init__(s, b, spot, cut, n=220, R=400.0):
        t = np.linspace(0, 1, n + 1)
        s.xs = np.sinh(3.2 * t) / math.sinh(3.2) * math.sqrt(R - 1)
        s.xm = (s.xs[1:] + s.xs[:-1]) / 2
        s.r, s.dr, s.dx, s.b, s.R = 1 + s.xm**2, np.diff(1 + s.xs**2), np.diff(s.xs), b, R
        g, dg = spread(spot, cut)
        s.g, s.dg = g(s.r), dg(s.r)
        s.w = s.g * s.dr
        s.T2, s.c0 = s.r**4 + b * b, math.sqrt(1 + b * b)

    def shape(s, f):
        """rest gap, heights and the running pull for a pull f on each step of r"""
        c = s.c0 + np.cumsum(f * s.dr) - f * s.dr + f * (s.r - 1 - s.xs[:-1] ** 2)
        w = s.T2 - c * c
        if (w <= 0).any():
            return 1e3, None, None
        t = c / np.sqrt(w) * 2 * s.xm * s.dx
        return 2 * (t.sum() + (s.c0 + (f * s.dr).sum()) / s.R), np.cumsum(t) - t / 2, c

    def fit(s, h, D0):
        lo, hi = 0.0, 1.0
        while s.shape(hi * h)[0] < D0:
            hi *= 1.6
        for _ in range(48):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if s.shape(m * h)[0] < D0 else (lo, m)
        return lo

    def done(s, P, f):
        s.P, s.f = P, f
        _, s.z, s.c = s.shape(f)
        s.F = 4 * PI * (f * s.dr).sum()
        s.gap = 2 * (s.w * s.z).sum() / s.w.sum()
        return s


def dead(b, D0, spot=WIDE, cut=0.0, n=220):
    """a pull that doesn't answer to the gap; D0 = 0: the neck with no pull"""
    s = Neck(b, spot, cut, n)
    P = s.fit(s.g, D0) if D0 else 0.0
    s = s.done(P, P * s.g)
    s.fz, s.fr, s.ans = 0 * s.r, P * s.dg, None
    return s


def kern(r, q, D):
    """k = mean over the sphere of 1/(distance^2): -dk/dD, d2k/dD2, -d2k/dD dr"""
    p, d, m = (r + q) ** 2 + D * D, (r - q) ** 2 + D * D, 4 * r * q
    k1 = 2 * D / m * (1 / d - 1 / p)
    k2 = 2 / m * (1 / p - 1 / d) + 4 * D * D / m * (1 / d**2 - 1 / p**2)
    return k1, k2, -k1 / r + 4 * D / m * ((r + q) / p**2 - (r - q) / d**2)


def klobe(r, q, D, ng=40):
    """the one-lobed part of d2k/dD2"""
    out = 0.0
    for x, y in zip(*np.polynomial.legendre.leggauss(ng)):
        R = r * r + q * q + D * D - 2 * r * q * x
        out = out + y / 2 * x * (8 * D * D / R**3 - 2 / R**2)
    return out


def weights(b, D0, spot=WIDE, cut=1.2, n=220, R=400.0, waist=0.0):
    """weights held at their distance from the middle, on both sheets; each sheet's drawn by the other's.
    waist: so much of the whole is a pull at the waist that doesn't answer"""
    s = Neck(b, spot, cut, n, R)
    G, dG = (q(s.r) for q in spread(("waist", 1.2), 0))
    z = 1.5 * np.log(s.r + 0.01) + 0.1
    for _ in range(200):
        h = s.g * (kern(s.r[:, None], s.r[None], z[:, None] + z[None])[0] @ s.w)
        y0 = waist / (1 - waist) * (h * s.dr).sum() / (G * s.dr).sum()
        h = h + y0 * G
        K = s.fit(h, D0)
        y = s.shape(K * h)[1]
        far, z = abs(y - z).max(), 0.5 * (y + z)
        if far < 1e-8:
            break
    s = s.done(K, K * h)
    D = s.z[:, None] + s.z[None]
    k1, k2, kr = kern(s.r[:, None], s.r[None], D)
    s.fz, s.fr = -K * s.g * (k2 @ s.w), K * (s.dg * (k1 @ s.w) + s.g * (kr @ s.w))
    s.fr = s.fr + K * y0 * dG
    s.ans, s.D = k2, D
    s.m = [math.sqrt(8 * K * s.w.sum() ** 2 / PI / L) for L in LA]  # on each sheet, in E
    s.bulk = [m * PI**2 * L / 4 / PI for m, L in zip(s.m, LA)]  # their inertia over 4 pi s
    return s


def change(s, lobe=0, answer=1.0, load=0.0):
    """second change of the energy (matrix) and inertia for u (and B of the lines) alike on both sheets"""
    n, r, b, L = len(s.r), s.r, s.b, lobe * (lobe + 1.0)
    N, I = n + 1, np.arange(n)
    T = np.sqrt(s.T2)
    sn = s.c / T
    cs = np.sqrt(np.maximum(1 - sn * sn, 1e-14))
    h = s.dr / cs
    k1, k2 = (s.f * T - 2 * sn * r**3) / s.T2, sn / r  # the sheet's two bends
    a2 = (r**4 * (k1**2 + 6 * k2**2 + 8 * k1 * k2 + L / r**2) + b * b * k1**2) / (2 * T)
    a2 = a2 + 0.5 * (cs * s.fz * answer - sn * s.fr - k1 * s.f) - s.f**2 / (2 * T)
    A, m = np.zeros((2 * N, 2 * N)), np.zeros(2 * N)

    def add(p, q, X, Y, co):
        for i in (0, 1):
            for j in (0, 1):
                np.add.at(A, (p + I + i, q + I + j), co * X[i] * Y[j])

    U, d = (0.5, 0.5), (-1 / h, 1 / h)
    add(0, 0, U, U, h * a2)
    add(0, 0, d, d, h * T / 2)
    if s.ans is not None:
        V = np.zeros((n, 2 * N))
        V[I, I] = V[I, I + 1] = 0.5
        v = (s.g * h)[:, None] * V
        A -= 0.5 * answer * s.P * v.T @ (klobe(r[:, None], r[None], s.D) if lobe else s.ans) @ v
    A[n, n] += 0.5 * (1 + s.xs[-1] ** 2) * (lobe + 1)
    mm = h * 0.25 * (T + load * s.g / s.w.sum() / cs)
    m[:n] += mm
    m[1:N] += mm
    if not lobe:
        return A[:N, :N], m[:N], h
    x = h * (-k1 * b / T + b * s.f / (2 * s.T2))
    add(0, N, U, U, x)
    add(N, 0, U, U, x)
    add(N, N, U, U, h * (1 / (2 * T) - b * b / (2 * T**3)))
    add(N, N, d, d, h * r * r / L / (2 * T))
    mb = h * 0.25 / r**2
    m[N : N + n] += mb
    m[N + 1 : N + n + 1] += mb
    k = slice(0, 2 * N - 1)
    return A[k, k], m[k], h


def low(s, *a, **k):
    """lowest rate^2 (a clock is 1)"""
    A, m, _ = change(s, *a, **k)
    q = 1 / np.sqrt(m)
    return float(eigh(A * q[:, None] * q[None], eigvals_only=True, subset_by_index=[0, 0])[0])


def side(s, answer=1.0):
    """hold against a sideways move of the neck, both sheets, in half pushes x a: over nought it is held"""
    A = change(s, 1, answer)[0]
    e = np.zeros(len(A))
    e[0] = 1
    return 16 * PI / 3 / float(np.linalg.solve(A, e)[0])


def steepest(s):
    """the pull as (mean gap over the load)^-nu: the largest nu for which no round shake grows"""
    A, _, h = change(s)
    v = np.zeros(len(s.r) + 1)
    v[:-1] += s.g * h / 2
    v[1:] += s.g * h / 2
    return s.gap * s.w.sum() / (s.P * float(v @ np.linalg.solve(A, v)))


def fold(rate2):
    return (-min(rate2, -1e-14)) ** -0.5


def k1(mut=False):
    bare = [low(dead(b, 8.4)) for b in (1.0, 1.06, 1.11, 1.25, 1.4)]
    trim = [low(dead(b, 8.4, cut=1.2)) for b in (1.05, 1.13)]
    S = dead(1.11 if not mut else 1.4, 8.4)
    T = dead(1.25, 8.4, NEAR)
    ok = bare[0] < -1e-4 and min(bare[1:]) > 0 and trim[0] < -1e-4 and trim[1] > 0
    ok = ok and abs(S.F - 76) < 1 and abs(T.F - 25.7) < 0.3
    return ok, (
        "a pull that doesn't answer, rest gap 8.4: stands in the round from b = 1.03 up (1.11 if what sits "
        "within 1.2 a is cut off). It needs %.0f at 3.16 a, %.0f at 1.7: the record's numbers" % (S.F, T.F)
    )


def k2(mut=False):
    tab, two = {}, []
    for spot in (WIDE, NEAR):
        for D0 in (5.0, 6.0, 7.0, 8.4):
            for b in (1.11, 1.25, 1.4):
                tab[spot[0], D0, b] = steepest(dead(b, D0, spot))
    for b, D0 in ((1.25, 8.4), (1.4, 6.0)):  # lines and load kept, the throat's radius moved
        v = []
        for a in (0.99, 1.01):
            S = dead(b / a**2, D0 / a, (WIDE[0] / a, WIDE[1] / a), n=360)
            v.append((math.log(S.F * a * a), math.log(S.gap * a)))
        two.append((v[0][0] - v[1][0]) / (v[1][1] - v[0][1]) / tab[WIDE[0], D0, b] * (1 if not mut else 2))
    t = lambda r: "; ".join(
        "%.1f: %s" % (D, ", ".join("%.2f" % tab[r, D, b] for b in (1.11, 1.25, 1.4))) for D in (5.0, 6.0, 7.0, 8.4)
    )
    bits = [
        brentq(lambda D: steepest(dead(b, D, spot)) - 2, 2.622 * math.sqrt(1 + b * b) + 0.1, 8.4, xtol=0.02)
        for spot in (WIDE, NEAR)
        for b in (1.25, 1.4)
    ]
    ok = all(abs(q - 1) < 0.08 for q in two) and all(4.5 < q < 6 for q in bits)
    ok = ok and 0.4 < tab[3.16, 8.4, 1.25] < 0.55 < tab[3.16, 8.4, 1.4] < 0.8
    return ok, (
        "steepest exponent of the gap that stands in the round, b = 1.11, 1.25, 1.4. Ring at 3.16: %s. Ring at "
        "1.7: %s. By the other road (throat moved) %.2f, %.2f of it. Bonds at hbar c/gap^2 each stand "
        "only up to rest "
        "gaps of %.1f, %.1f (3.16), %.1f, %.1f (1.7; b = 1.25, 1.4)" % (t(3.16), t(1.7), *two, *bits)
    )


def edge(b, spot):
    lo, hi = 2.622 * math.sqrt(1 + b * b) + 0.08, 8.4
    for _ in range(9):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if low(weights(b, m, spot, 1.2, 150)) > -1e-6 else (lo, m)
    return lo


def k3(mut=False):
    far = {(p[0], b): weights(b, 8.4 if not mut else 4.7, p) for p in (WIDE, NEAR) for b in (1.25, 1.4)}
    grow = {k: [fold(low(s, 0, 1.0, x)) for x in (0.0, *s.bulk)] for k, s in far.items()}
    ed = {(p[0], b): edge(b, p) for p in (WIDE, NEAR) for b in (1.25, 1.4)}
    at = [weights(b, ed[3.16, b]) for b in (1.25, 1.4)]
    f, n = far[3.16, 1.25], far[1.7, 1.25]
    g, h = grow[3.16, 1.25], grow[3.16, 1.4]
    ok = 5.1 < ed[3.16, 1.25] < 5.4 and 5.7 < ed[3.16, 1.4] < 6.1 and 4.4 < ed[1.7, 1.25] < 4.8 < ed[1.7, 1.4] < 5.3
    ok = ok and abs(f.m[0] / 4.3e-3 - 1) < 0.05 and abs(f.m[1] / 1.7e-4 - 1) < 0.05
    ok = ok and 1.5 < g[0] < 4 and 150 < g[1] < 400
    return ok, (
        "weights on both sheets, rest gap 8.4: %.1e / %.1e E on each (3.16), %.1e / %.1e (1.7). They run off: "
        "e-fold %.1f to %.1f clocks if the pull weighed nothing, %.0f to %.0f / %.0f to %.0f with their own "
        "weight (3.16), %.0f / %.0f (1.7). In the round they stand up to rest gaps of %.1f, %.1f (3.16; "
        "pull %.0f,"
        " %.0f; %.1e, %.1e / %.1e, %.1e E), %.1f, %.1f (1.7)"
        % (
            *f.m,
            *n.m,
            g[0],
            h[0],
            g[1],
            h[1],
            g[2],
            h[2],
            *grow[1.7, 1.25][1:],
            ed[3.16, 1.25],
            ed[3.16, 1.4],
            at[0].F,
            at[1].F,
            at[0].m[0],
            at[1].m[0],
            at[0].m[1],
            at[1].m[1],
            ed[1.7, 1.25],
            ed[1.7, 1.4],
        )
    )


def k4(mut=False):
    """off the middle: weights"""
    rows = []
    for D0, spot, cut in (
        (4.6, WIDE, 0),
        (5.0, WIDE, 0),
        (5.5, WIDE, 0),
        (5.5, WIDE, 1.2),
        (5.5, (4.0, 1.3), 0),
        (5.5, ("shell", 2.0, 4.3), 0),
        (5.5, ("shell", 4.0, 8.0), 0),
    ):
        s = weights(1.4, D0, spot, cut, 160)
        rows.append(
            (
                low(s, 0),
                side(s, 1.0 if not mut else 0.0),
                side(s, 0.0),
                low(s, 1, 1.0, s.bulk[0]),
                low(s, 1, 1.0, s.bulk[1]),
                s.F,
            )
        )
    cure = [weights(1.4, 5.5, WIDE, 0, 160, waist=x) for x in (0.008, 0.015)]
    # far road: a neck moved by d tips the sheets there, weights answer, and their one-lobed part tilts the middle
    s = weights(1.25, 4.6, (8.0, 1.6), 3.0, 200, 600.0)
    dz = -s.c0 / s.r**2
    df = -s.P * s.g * ((s.ans @ s.w) * dz + klobe(s.r[:, None], s.r[None], s.D) @ (s.w * dz))
    far = -8 * PI / 3 * s.c0 * (df * s.dr / s.r**2).sum()
    num = side(s) - side(s, 0.0)
    ok = all(r[1] < -0.02 and r[0] > 0 for r in rows) and rows[1][2] > 0 and far < 0 and 0.4 < num / far < 2.5
    ok = ok and side(cure[0]) < 0 < side(cure[1]) and low(cure[1]) > 0
    return ok, (
        "moved off the middle under weights that stand in the round (rest gaps 4.6 to 5.5, b = 1.4, seven "
        "spreads, with a tail at the waist or without): the neck slides off in every one. Missing hold %.2f to "
        "%.1f half pushes x a, %.3f to %.2f of the pull a radius; e-fold %.0f to %.0f / %.0f to %.0f "
        "clocks with "
        "the weights' inertia (3.16 a). Far ring by a weak-pull sum: %.1e, matrix %.1e. "
        "With a dead pull at the waist, 1.5 in 100 of the whole, it stands (%+.2f), with 0.8 it doesn't (%+.2f)"
        % (
            -max(r[1] for r in rows),
            -min(r[1] for r in rows),
            min(-r[1] / r[5] for r in rows),
            max(-r[1] / r[5] for r in rows),
            *[f(fold(r[i]) for r in rows[:4]) for i in (3, 4) for f in (min, max)],
            far,
            num,
            side(cure[1]),
            side(cure[0]),
        )
    )


def k5(mut=False):
    """off the middle: pulls that don't answer.  To first order in the pull the energy is the pull summed over the free
    neck's own height, so a part at r > 1 gives (1/3) of that height's Laplacian, -2 c0/(r (r^4 - 1)^(3/2)):
    under nought"""
    c0 = math.sqrt(1 + 1.25**2)
    hill = lambda r: -4 / 3 * c0 / (r * (r**4 - 1) ** 1.5) * (1 if not mut else -1)  # of the pull
    far = [hill(r) * r**7 / (4 / 3 * c0) for r in (6.0, 12.0)]
    none = [side(dead(1.25, 0, n=n)) for n in (300, 600)]
    shells = [(1.2, 2.2), (1.3, 3.0), (1.5, 4.0), (2.0, 4.3), (2.0, 6.0), (3.0, 5.0), (4.0, 8.0)]
    off, got, weak = side(dead(1.25, 0)), {}, []
    for q in shells:
        sp = ("shell", *q)
        for D0 in (4.6, 8.4):
            s = dead(1.25, D0, sp)
            got[q, D0] = (side(s) - off, s.F, fold(low(s, 1)))
        s = dead(1.25, 4.24, sp)
        weak.append((side(s) - off) / s.F / ((s.w * hill(s.r)).sum() / s.w.sum()))
    bell = [
        side(dead(1.25, 8.4, sp, cut)) - off for sp, cut in ((WIDE, 0), (WIDE, 1.05), (NEAR, 0), ((3.16, 0.7), 0))
    ]
    need, share = {}, []
    for q in ((1.5, 4.0), (2.0, 4.3)):  # how little dead pull at the waist holds it
        lo, hi = 0.0, 0.2
        for _ in range(8):
            m = (lo + hi) / 2
            s = dead(1.25, 8.4, ("mix", ("shell", *q), ("waist", 1.2), m))
            lo, hi = (lo, m) if side(s) > off else (m, hi)
        w = spread(("waist", 1.2), 0)[0](s.r) * s.dr * hi
        share.append(w.sum() / s.w.sum())
    v = [got[q, 8.4] for q in shells]
    e = [got[q, 4.6] for q in shells]
    ok = all(x[0] < 0 for x in v + e) and all(0.9 < x < 1.15 for x in weak[:5]) and abs(far[0] + 1) < 0.01
    ok = ok and bell[0] > 0 > bell[1] and bell[2] > 0 > bell[3] and abs(none[1]) < 0.3 * abs(none[0]) < 1e-3 * 5
    # opposite poles spread evenly within 2 a of the middle, both sheets: 8 pi b^2 y/R^3, y their share of our lines
    poles = -got[(2.0, 4.3), 8.4][0] * 2.0**3 / (8 * PI * 1.25**2)
    ok = ok and max(share) < 0.01 and 0.03 < poles < 0.15
    return ok, (
        "no pull: level (%.0e, %.0e with twice the steps). Seven shells that are nought at the waist, "
        "rest gaps "
        "4.6 and 8.4: a hilltop, all of them; for weak pulls %.2f to %.2f of the exact rule. Missing "
        "hold at 8.4: "
        "%s half pushes x a (e-fold %s clocks); at 4.6: %s. The bell at 3.16 +%.2f, its tail inside "
        "1.05 cut off "
        "%.2f, too narrow %.2f; bell at 1.7 +%.1f. A pull at the waist of %.1e to %.1e of the whole "
        "holds; or opposite "
        "poles for %.2f of the lines, evenly within 2 a"
        % (
            *none,
            min(weak[:5]),
            max(weak[:5]),
            ", ".join("%.2g" % -x[0] for x in v),
            ", ".join("%.0f" % x[2] for x in v),
            ", ".join("%.2g" % -x[0] for x in e),
            bell[0],
            bell[1],
            bell[3],
            bell[2],
            min(share),
            max(share),
            poles,
        )
    )


# ------------------------------------------------------------ the neck let go in time
class Run:
    """r_i = a(t) + g_i, z_i(t); L = -sum T sqrt(len^2 - u^2) - pull's energy; u = dr zdot - dz adot at a step's ends"""

    def __init__(s, b, D0, nu, n=130, R=60.0):
        S = dead(b, D0, n=600)
        xs = np.sinh(2 * np.linspace(0, 1, n + 1)) / math.sinh(2) * math.sqrt(R - 1)
        s.b, s.nu, s.P, s.n, s.g, s.d = b, nu, S.P, n, xs**2, np.diff(xs**2)
        s.G, s.H = spread(WIDE, 0)
        s.w = (s.d[1:] + s.d[:-1]) / 2
        z = np.interp(xs, S.xm, S.z)
        s.zN, s.z0, s.q = z[-1], None, np.r_[1.0, z[1:-1]]
        for _ in range(12):
            J = np.array([(s.force(s.q + e) - s.force(s.q - e)) / 2e-5 for e in 1e-5 * np.eye(n)])
            st = np.linalg.solve(J, -s.force(s.q))
            s.q = s.q + st
            if abs(st).max() < 1e-10:
                break
        g = s.w * s.G(s.q[0] + s.g[1:-1])
        s.z0 = (g * s.q[1:]).sum() / g.sum()

    def geo(s, q):
        z = np.r_[0, q[1:], s.zN]
        rm = q[0] + (s.g[1:] + s.g[:-1]) / 2
        dz = np.diff(z)
        return z, rm, np.sqrt(rm**4 + s.b**2), dz, s.d**2 + dz**2

    def ends(s, v, dz):
        return np.array([s.d * np.r_[0, v[1:]] - dz * v[0], s.d * np.r_[v[1:], 0] - dz * v[0]])

    def force(s, q, v=None):
        z, rm, T, dz, l2 = s.geo(q)
        ad, u = (0.0, np.zeros((2, s.n))) if v is None else (v[0], s.ends(v, dz))
        ds = np.sqrt(np.maximum(l2 - u * u, 1e-14))
        f = (T / 2 / ds * (dz + u * ad)).sum(0)
        r = q[0] + s.g[1:-1]
        g, h, x = s.w * s.G(r), s.w * s.H(r), z[1:-1]
        if s.z0 is None:
            pz, pa = s.P * g, s.P * (h * x).sum()
        else:  # the whole pull goes as (mean gap)^-nu
            m = (g * x).sum() / g.sum()
            y = max(m, 1e-6) / s.z0
            W = s.z0 * (1 + ((y ** (1 - s.nu) - 1) / (1 - s.nu) if s.nu != 1 else math.log(y)))
            pz, pa = s.P * y**-s.nu * g, s.P * (h.sum() * W + y**-s.nu * (h * (x - m)).sum())
        return np.r_[(rm**3 / T * ds).sum() - math.sqrt((q[0] + s.g[-1]) ** 4 + s.b**2) + pa, f[:-1] - f[1:] + pz]

    def speed(s, q, p, v):
        _, _, T, dz, l2 = s.geo(q)
        top = 0.9999999 * np.sqrt(l2)
        for _ in range(60):
            u = np.clip(s.ends(v, dz), -top, top)
            ds = np.sqrt(l2 - u * u)
            Q, H = T / 2 * u / ds, T / 2 * l2 / ds**3
            e = p - np.r_[-(Q.sum(0) * dz).sum(), s.d[:-1] * Q[1, :-1] + s.d[1:] * Q[0, 1:]]
            D = H[1, :-1] * s.d[:-1] ** 2 + H[0, 1:] * s.d[1:] ** 2
            c = -(H[1, :-1] * s.d[:-1] * dz[:-1] + H[0, 1:] * s.d[1:] * dz[1:])
            x = (e[0] - (c * e[1:] / D).sum()) / ((H.sum(0) * dz * dz).sum() - (c * c / D).sum())
            dv = np.r_[x, (e[1:] - c * x) / D]
            k = 1.0
            while k > 1e-9 and (abs(s.ends(v + k * dv, dz)) >= top).any():
                k /= 2
            v = v + k * dv
            if abs(dv).max() < 1e-10:
                break
        return v

    def go(s, kick, T, dt=0.025):
        """(time, throat, gap at the ring) until the sheets meet there or T is over"""
        q, p, v, t, log, P = s.q.copy(), np.zeros(s.n), np.zeros(s.n), 0.0, [], s.P
        s.P = P * (1 + kick)
        at = lambda q: 2 * float(np.interp(WIDE[0], q[0] + s.g, np.r_[0, q[1:], s.zN], left=0.0))
        with np.errstate(all="ignore"):
            while t < T:
                log.append((t, q[0], at(q)))
                k = []
                for c in (0, 0.5, 0.5, 1):
                    x, y = (q, p) if not k else (q + c * dt * k[-1][0], p + c * dt * k[-1][1])
                    v = s.speed(x, y, v)
                    k.append((v, -s.force(x, v)))
                new = [o + dt / 6 * (k[0][i] + 2 * k[1][i] + 2 * k[2][i] + k[3][i]) for i, o in enumerate((q, p))]
                if not np.isfinite(new[0]).all() or not 0.05 < new[0][0] < 6 or at(new[0]) < 0.3:
                    break
                (q, p), t = new, t + dt
        s.P = P
        return log


def k6(mut=False):
    calm = Run(1.25, 8.4, 0.0 if not mut else 1.5)
    keep = [calm.go(k, 24.0) for k in (0.004, -0.004)]
    calm_ok = all(abs(x[1] - 1) < 0.08 for L in keep for x in L)
    if mut:
        return calm_ok, "a steep pull stays put"
    soft, hard = Run(1.25, 8.4, 1.5), Run(1.25, 8.4, 3.0)
    end = {(1.5, 1): soft.go(0.005, 30.0)[-1], (3.0, 1): hard.go(0.005, 24.0)[-1]}
    o, h = soft.go(-0.005, 30.0), hard.go(-0.005, 24.0)
    when = lambda L, b: next((t for t, a, _ in L if 1.25 / a**2 > b), float("nan"))
    ok = calm_ok and end[1.5, 1][1] > 1.8 and o[-1][1] < 0.75 and h[-1][1] < 0.55 and end[3.0, 1][1] > 1.2
    return ok, (
        "let go in time at a rest gap of 8.4, b = 1.25, no weight in the pull. Dead, 0.4 in 100 too strong or "
        "too weak: stays within %.0f in 100 for 24 clocks. As gap^-1.5: 0.5 in 100 too strong, the "
        "throat WIDENS "
        "and the sheets meet at the ring after %.0f clocks (throat %.1f, running out); too weak, it thins, its "
        "lines at b = 2 after %.0f and 2.9 after %.0f. As gap^-3: %.0f; %.0f and %.0f"
        % (
            100 * max(abs(x[1] - 1) for L in keep for x in L),
            end[1.5, 1][0],
            end[1.5, 1][1],
            when(o, 2),
            when(o, 2.9),
            end[3.0, 1][0],
            when(h, 2),
            when(h, 2.9),
        )
    )


# ------------------------------------------------------------ opposite charges
def lines(spot, b=1.25):
    """q in units of e/(4 pi sqrt(s)): lines on our plane before any crosses, and how the crossing ones answer to D"""
    S = dead(b, 8.4, spot, n=900)
    r0, P = spot[0], S.F / 4 / PI
    D = 2 * float(np.interp(r0, S.r, S.z))
    dl = np.hypot(S.dr, np.diff(np.interp(S.xs, np.r_[0, S.xm], np.r_[0, S.z])))
    flat = lambda q: 2 * q * quad(lambda t: 1 / math.sqrt(1 + q * q * t**4), 0, 1 / r0)[0]
    out = lambda q: 2 * ((q / np.sqrt(S.T2 + q * q) * dl)[S.r > r0].sum() + q / S.R)
    into = lambda q: 2 * (q / np.sqrt(S.T2 + q * q) * dl)[S.r <= r0].sum()
    qs = [brentq(lambda q: f(q) - D, 0.05, 400) for f in (flat, out, into)]
    give = [q * D / ((f(1.01 * q) - f(0.99 * q)) / 0.02) for q, f in zip(qs, (flat, out, into))]
    return dict(
        P=P,
        D=D,
        q=qs,
        nu=(give[0] / P, (give[1] + give[2]) / P),
        F=S.F,
        ask=math.sqrt(1 + 2 * S.c0 / P),
        askb=(-b + math.sqrt(b * b + P * P + 2 * S.c0 * P)) / P,
    )


def k7(mut=False):
    o, n = lines(WIDE), lines(NEAR)
    cnt = lambda q: "%.1e / %.1e" % tuple(4 * PI * q * math.sqrt(s) / QE for s in SS)
    may = steepest(dead(1.25, 8.4))
    cap = max(x / math.hypot(1, x) for x in np.geomspace(1e-3, 1e3, 99))  # a line's cost on a plane, strip = 1
    have = [q["q"][0] / q["P"] * (1 if not mut else q["P"] / q["q"][0]) for q in (o, n)]
    fit = math.sqrt((8.4 / 2.622) ** 2 - 1)
    ok = 5 < o["P"] < 6.2 and o["nu"][0] > 2 * may and o["nu"][1] > o["nu"][0] and o["q"][2] < o["q"][1] and cap < 1
    ok = ok and math.hypot(1.25, o["q"][2]) > 2.9
    ok = ok and abs(o["askb"] - 1.046) < 0.006 and 1.1 < have[0] < 1.25 and 1.6 < have[1] < 2.0
    ok = ok and 1.15 < o["ask"] < 1.35
    return ok, (
        "ring at 3.16: %s crossing pairs are the need. Lines cross only when %s stand on the plane (no "
        "neck), so "
        "%s on each plane in all. As the planes near more of them cross: the draw goes as gap^-%.1f, "
        "where %.2f is "
        "allowed (1.7 a: gap^-%.1f). Through the throat it is cheaper: %s lines go that way first, its "
        "field is "
        "then %.1f (lines snap from 1.4); a field of %.1f fits 8.4 a with no pull; in all %s, as "
        "gap^-%.1f. Like "
        "charges push by the lines that stay: %.2f of the draw at 3.16, %.2f at 1.7, not 1.000. Asked: "
        "%.3f for "
        "poles of the neck's own lines (the record's), %.2f and %.2f for electric ones"
        % (
            cnt(o["P"]),
            cnt(o["q"][0]),
            cnt(o["q"][0] + o["P"]),
            o["nu"][0],
            may,
            n["nu"][0],
            cnt(o["q"][2]),
            math.hypot(1.25, o["q"][2]),
            fit,
            cnt(o["P"] + o["q"][1] + o["q"][2]),
            o["nu"][1],
            *have,
            o["askb"],
            o["ask"],
            n["ask"],
        )
    )


# ------------------------------------------------------------ one particle on both planes
def even(x):
    return brentq(lambda X: X - x * (1 + math.exp(-X)), x * (1 - 1e-9), 2.1 * x)


def pull1(x):
    X = even(x)
    q = x * math.exp(-X)
    return X * X * q / (1 + q)


def k8(mut=False):
    m = minimize_scalar(lambda x: -pull1(x), bounds=(0.2, 12), method="bounded")
    h, X = 1e-4, even(m.x)
    num = -(even(m.x * (1 + h)) ** 2 / (1 + h) ** 2 - even(m.x * (1 - h)) ** 2 / (1 - h) ** 2) / 4 / h
    one = lambda X: X**3 / 2 / math.cosh(X / 2) ** 2 / (math.tanh(X / 2) + X / 2 / math.cosh(X / 2) ** 2)
    strip = minimize_scalar(lambda X: -one(X), bounds=(0.2, 12), method="bounded")
    soft = []
    for wd in (0.84, 0.5):  # mu as low as a lone plane allows
        k, D = 1 / 2 / wd, 3.98
        f = lambda x: -pull1(x) * k / math.sqrt(k * k - (even(x) ** 2 - x * x) / D**2)
        soft.append(-minimize_scalar(f, bounds=(0.2, 12), method="bounded").fun / 1.144)
    q = [[F * s / (1.144 / D**3 * 2 * wd) for s in SS] for F, D, wd in ((70.8, 3.98, 0.84), (25.7, 3.84, 0.5))]
    ok = abs(-m.fun - 1.144) < 1e-3 and abs(num / -m.fun - 1) < 1e-4
    ok = ok and abs(-strip.fun - (2.14 if not mut else 1.144)) < 0.01
    ok = ok and 1e21 < q[1][0] < q[0][0] < 2e22 and max(soft) < 1.1
    return ok, (
        "thin planes that waves pass on both sides: at most %.3f/(energy D^3), at k0 D = %.2f (X = "
        "%.2f). If the "
        "wave is kept to the strip: %.2f. A lighter mu gives %.2f times more at the most. Quanta: %.0e, %.0e / "
        "%.0e, %.0e" % (-m.fun, m.x, X, -strip.fun, max(soft), q[0][0], q[1][0], q[0][1], q[1][1])
    )


def k9(mut=False):
    """half spin across the strip, no sideways motion: energy^2 = lowest of -d2 + W^2 - W', W its rest mass"""
    n, h, m = 6001, 0.004, 1.5
    y = (np.arange(n) - n // 2) * h
    soft = lambda x: np.tanh(x / 0.03)

    def level(W):
        V = W * W - np.gradient(W, h)
        return math.sqrt(
            max(eigh_tridiagonal(2 / h**2 + V, np.full(n - 1, -1 / h**2), select="i", select_range=(0, 0))[0][0], 0.0)
        )

    turn = lambda D: m * (1 - (soft(y + D / 2) - soft(y - D / 2)))  # +m, -m between the planes, +m
    dip = lambda D, t=0.5: m * (1 - sum((soft(y - c + t / 2) - soft(y - c - t / 2)) / 2 for c in (-D / 2, D / 2)))
    kink = [level(turn(D)) for D in (1.4, 1.6)]
    X = brentq(lambda k: k * k - m * m * (1 - math.exp(-2 * k * 1.6)), 0.1, 2 * m)
    well = [level((dip if not mut else turn)(D)) for D in (1.4, 1.6)]
    ok = kink[0] > kink[1] and abs(kink[1] / (m * math.exp(-X * 1.6)) - 1) < 0.06 and well[0] < well[1]
    return ok, (
        "half spin kept by a rest mass that turns its sign at each plane: %.3f at D = 1.6 (m e^(-kappa "
        "D) = %.3f), "
        "%.3f at 1.4: pushes, as the page says. Kept by a dip in its rest mass, sign unturned: %.4f and %.4f: "
        "the lower level PULLS" % (kink[1], m * math.exp(-X * 1.6), kink[0], well[1], well[0])
    )


# ------------------------------------------------------------ weights, sharing, tubes, sewing
def k10(mut=False):
    """the law by two roads, and the two helpers' amounts on one ring"""
    E = quad(lambda a: 1 / (2 * PI * a) * 6 * PI**2 * a * a / 4, 0, 1)[0]  # first law, G5 = 1
    acc = (lambda f: (f(3.8 + 1e-4) - f(3.8 - 1e-4)) / 4e-4)(lambda R: 1 - 1 / R**2) * 3.8**3
    thin = lambda F, D, r: [2 * math.sqrt(F / PI**2 / L * D * (D * D + 4 * r * r)) for L in LA]
    ends = [thin(40.0, 3.4, 2.2), thin(107.0, 3.4, 4.0)]
    s, n, same = weights(1.25, 8.4), weights(1.25, 8.4, NEAR), thin(76.0, 3.4, 3.16)
    r = 2 * s.m[0] / same[0] * (1 if not mut else 0.5)
    ok = abs(E - 3 * PI / 8) < 1e-9 and abs(acc - 1) < 1e-6 and 0.9 < r < 1.2
    ok = ok and 3e-3 < ends[0][0] < 5e-3 and 1e-2 < ends[1][0] < 1.4e-2
    return ok, (
        "E = 3 pi a^2/(8 G5) by the first law and a^2/R^3 by free fall: E m m' a^2/D^3 holds (%.6f). On "
        "one ring at "
        "3.16 a both pages agree: %.1e / %.1e E on both planes together by mine, %.1e / %.1e for a thin "
        "ring. The "
        "other page's range, 2.2 to 4 a: %.1e to %.1e / %.1e to %.1e together; this page's, 1.7 to "
        "3.16: %.1e to "
        "%.1e / %.1e to %.1e on EACH plane"
        % (
            acc,
            2 * s.m[0],
            2 * s.m[1],
            *same,
            ends[0][0],
            ends[1][0],
            ends[0][1],
            ends[1][1],
            n.m[0],
            s.m[0],
            n.m[1],
            s.m[1],
        )
    )


def k11(mut=False):
    """mean of (weight here) x (weight there) over the whole squared, for a share P over there"""
    n, out = 12, []
    for P in (0.1, 0.5, 0.8):
        p = np.array([math.comb(n, k) * P**k * (1 - P) ** (n - k) for k in range(n + 1)])
        k = np.arange(n + 1)
        each = (p * k * (n - k)).sum() / n**2  # each quantum on both planes, P over there
        out.append((P, each, P * (1 - P) * (1 - 1 / n), P * (1 - P)))
    whole = sum(w * x * (1 - x) for w, x in ((0.5, 0), (0.5, 1))) if not mut else 0.25
    pairs = [k * k / (2 * 5) ** 2 for k in (0, 1, 3, 5)]  # k of 5 pairs made, one partner on each
    ok = all(abs(a - b) < 1e-12 and a < c for _, a, b, c in out) and whole == 0 and pairs[-1] == 0.25
    return ok, (
        "one law, weight here times weight there. n quanta each on both planes: P(1 - P)(1 - 1/n) of the whole "
        "squared; the same shares laid down without sharing: P(1 - P). One thing that is whole here or "
        "whole there: "
        "0. All in pairs: 1/4, shared or not. The two pages are in step"
    )


def k12(mut=False):
    b, M = 1.25, 10.98 * (1 + 3 * 1.25**2)
    c = math.sqrt(1 + b * b)

    def pair(q1, q2, d=3.16):
        """field energy of two far necks on the two sheets: bend draws, like lines push"""
        x = 8 * PI * (c * c - q1 * q2) / d**2
        t = solve_ivp(
            lambda t, y: [y[1], -x * d * d / y[0] ** 2 * 2 / M],
            (0, 60),
            [d, 0],
            max_step=0.05,
            events=[lambda t, y: y[0] - 2, lambda t, y: y[0] - 0.3],
            rtol=1e-8,
        ).t_events
        return x, t[0], t[1]

    like, turned = pair(b, b if not mut else 40 * b), pair(b, -b)
    if not (len(like[1]) and len(like[2])):
        return False, "like lines push the two necks apart"
    many = [(8.4 - 2.622 * c) * d / 2 / c for d in (2.0, 3.16)]
    ok = abs(like[0] * 3.16**2 / 8 / PI - 1) < 1e-9 and 4 < like[1][0] < like[2][0] < 9 and turned[1][0] < like[1][0]
    ok = ok and 2 < many[0] < 3 < many[1] < 5 and abs(4 * PI * c - 20.1) < 0.1
    return ok, (
        "each neck draws with %.1f. Two of them 3.16 a apart: like lines push back, what is left is 8 pi/d^2; "
        "throats touch after %.1f clocks, one after %.1f; turned lines %.1f, %.1f. The page's 8 is "
        "right within "
        "that. How many it takes: %.1f touching ours, %.1f at 3.16 a; none fits at 1.7 a, two throats "
        "need 2" % (4 * PI * c, like[1][0], like[2][0], turned[1][0], turned[2][0], *many)
    )


def k13(mut=False):
    r0, D = 3.16, 3.8
    wall = 4 * PI * r0**2 * D / (2 * PI**2)
    push = 1 / (4 * PI) * 4 * PI * r0**2 / 4 * 8 * PI / 3 * (1 if not mut else -1)  # T dS/dD, 1/(G5 l) = 8 pi s/3
    g = lambda D: 0.3 * math.exp(-D)
    f = lambda D, step: -math.hypot(g(D), step / 2)
    slope = lambda step: (f(1.001, step) - f(0.999, step)) / 0.002 / g(1.0)
    ok = abs(wall - 24.2) < 0.2 and abs(push - 20.9) < 0.2 and abs(slope(0) - 1) < 1e-3 and slope(5.0) < 0.1
    return ok, (
        "side wall %.1f N, at a plane's own warmth a push of %.1f half pushes x a^2 on that wall: "
        "right. A match: "
        "the pull is the link's own slope times %.2f, %.2f a step of five away; it brings no D of its own"
        % (wall, push, slope(0), slope(5.0))
    )


CHECKS = [("K%d" % (i + 1), f) for i, f in enumerate((k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13))]


def main():
    bad, t0 = 0, time.time()
    mut = "--mutants" in sys.argv
    for name, f in CHECKS:
        try:
            ok, text = f(mut)
        except Exception as x:  # a crash is no catch
            ok, text = mut, "crashed: %r" % x
        if mut:
            print(name, "mutant", "NOT CAUGHT" if ok else "caught", flush=True)
            bad += bool(ok)
        else:
            print(name, "ok  " if ok else "FAIL", text, flush=True)
            bad += not ok
    print("%s, %.0f s" % ("all good" if not bad else "%d bad" % bad, time.time() - t0))
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
