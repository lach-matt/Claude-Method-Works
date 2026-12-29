#!/usr/bin/env python3
"""sky_942.py -- item 942 (1): the definition of l for our real sky, which isn't flat.  Own code (numpy, mpmath).
sky_942.py [--selftest | --mutants | --words | --lean]      no argument: the numbers.

Shape: ds2 = Om^-2 [ (1 - e s)^2 q + dy^2 ],  Om = 1 + sum k_i |y_i| + e s,  s = |y|^2,  e = H^2/4,  four hidden ways y.
q: the sky's own shape, any that bends by dark energy alone, R_mn(q) = 3 H^2 q_mn.  k_i: one over a way's reach.
sum k_i^2 = kap^2 + H^2.  Room V = sum over the hidden ways, out to |y| = 2/H (the foot), of (1 - e s)^2 Om^-6.
READ: hep-th/0403208, hep-th/0006007, gr-qc/9910076, 2503.14738, 2503.14454, 2607.28445.  Pairs: 0.667 nm; 10.607 um.
"""
import math
import os
import re
import subprocess
import sys
import tempfile

import numpy as np
from mpmath import mp, mpf
import mpmath as mpm
from numpy.polynomial.legendre import leggauss

HERE = os.path.dirname(os.path.abspath(__file__))
HB, C, G = 1.054571817e-34, 299792458.0, 6.67430e-11             # CODATA 2022
LP2, MSUN, YR = HB * G / C ** 3, 1.989e30, 3.15576e7
H0 = 68.17e3 / 3.0857e22                                         # READ 2503.14738, eq. 21 and table V: 68.17(28)
OM, OR = 0.3027, 9.1e-5                                          # READ, the same: 0.3027(36); light: recalled
OL = 1 - OM - OR
OK = ((2.3e-3, 1.1e-3), (1.9e-3, 1.5e-3), (3.0e-3, 1.1e-3))      # above nought: hollow.  READ, the three above
ELL = (0.667e-9, 10.607e-6)
WALL = (1.53, 6.0)
MUT = ""
mp.dps = 40


def m(name):
    return MUT == name


def near(x, y, t=1e-9):
    return abs(x - y) <= t * max(abs(x), abs(y), 1e-300)


# ---------------------------------------------------------------- his law, tried on a shape by small steps
def ricci(g, x, h=mpf(10) ** -10):
    """R_ab of a shape with no cross terms, g(x) the list of its entries"""
    n = len(x)

    def move(p, i, d):
        q = list(p)
        q[i] += d
        return q

    def gam(p):
        g0 = g(p)
        d = [[(u - v) / (2 * h) for u, v in zip(g(move(p, i, h)), g(move(p, i, -h)))] for i in range(n)]
        t = [[[mpf(0)] * n for _ in range(n)] for _ in range(n)]
        for a in range(n):
            for b in range(n):
                t[a][a][b] = t[a][b][a] = d[b][a] / (2 * g0[a])
                if b != a:
                    t[a][b][b] = -d[a][b] / (2 * g0[a])
        return t
    G0 = gam(x)
    dG = []
    for i in range(n):
        u, v = gam(move(x, i, h)), gam(move(x, i, -h))
        dG.append([[[(u[a][b][c] - v[a][b][c]) / (2 * h) for c in range(n)] for b in range(n)] for a in range(n)])
    R = [[mpf(0)] * n for _ in range(n)]
    tr = [sum(G0[a][a][d] for a in range(n)) for d in range(n)]
    for b in range(n):
        for c in range(b, n):
            R[b][c] = R[c][b] = sum(dG[a][a][b][c] - dG[c][a][a][b] for a in range(n)) + sum(
                tr[d] * G0[d][b][c] for d in range(n)) - sum(
                G0[a][c][d] * G0[d][a][b] for a in range(n) for d in range(n))
    return R


K = [mpf(1), mpf("1.7"), mpf("2.2"), mpf("0.6")]
HH = mpf("0.8")


def shape(sky, H, k=K):
    """the bulk of eight over a given sky: entries of its shape at (four of the sky, four hidden)"""
    def g(x):
        s = sum(t * t for t in x[4:])
        om = 1 + sum(a * b for a, b in zip(k, x[4:])) + H * H * s / 4
        n = 1 - (H * H * s / 4 if not m("s01") else 0)
        return [n * n * q / om ** 2 for q in sky(x[:4])] + [1 / om ** 2] * 4
    return g


def grows(H):
    return lambda p: [-1] + [mpm.exp(2 * H * p[0])] * 3


def with_hole(H, M=mpf("0.1")):
    def q(p):
        f = 1 - 2 * M / p[1] - H * H * p[1] ** 2 * (1 if not m("s02") else 2)
        return [-f, 1 / f, p[1] ** 2, (p[1] * mpm.sin(p[2])) ** 2]
    return q


Y = [mpf("0.31"), mpf("0.12"), mpf("0.23"), mpf("0.44")]


def obeys(sky, H, p):
    x = p + Y
    g = shape(sky, H)
    R, g0 = ricci(g, x), g(x)
    kap2 = sum(a * a for a in K) - H * H
    return max(abs(R[a][b] + (7 * kap2 * g0[a] if a == b else 0)) for a in range(8) for b in range(8)) < 1e-15


def s01():
    """a growing sky over 638's four sheets: his law in eight holds between them, bent by kap^2 = sum k^2 - H^2"""
    return obeys(grows(HH), HH, [mpf("0.2"), mpf("0.3"), mpf("0.5"), mpf("0.7")])


def s02():
    """the same with a hole in the growing sky: his law holds again, with the very same hidden part, so the same room"""
    return obeys(with_hole(HH), HH, [mpf("0.2"), mpf("0.6"), mpf("0.9"), mpf("0.7")])


def s03():
    """each sheet bends alike in all seven of its ways, time too, by just k_i: a plain push, kept all along it"""
    g = shape(grows(HH), HH)
    ok, h = True, mpf(10) ** -12
    for i in range(4):
        x = [mpf("0.2"), mpf("0.3"), mpf("0.5"), mpf("0.7")] + Y
        x[4 + i] = mpf(0)
        u, v = list(x), list(x)
        u[4 + i] += h
        v[4 + i] -= h
        g0, a, b = g(x), g(u), g(v)
        for w in range(8):
            if w != 4 + i:
                bend = -(a[w] - b[w]) / (4 * h * g0[w]) / mpm.sqrt(g0[4 + i])
                ok &= abs(bend - K[i] * (1 if not m("s03") else mpf("1.01"))) < 1e-15
    return ok


# ---------------------------------------------------------------- the room
def gl(n, a, b):
    x, w = leggauss(n)
    return (b - a) / 2 * x + (a + b) / 2, (b - a) / 2 * w


def rooms(k1, kw, H, nR=160, nf=80, na=14):
    """the wave to the power 2 (the room), 0 (plain size) and 4, summed out to the foot; three walls alike"""
    th, wt = gl(na, 0, math.pi / 2)
    S = (np.sin(th)[:, None] * (np.cos(th) + np.sin(th))[None, :] + np.cos(th)[:, None]).ravel()
    W = (np.sin(th)[:, None] * wt[:, None] * wt[None, :]).ravel()
    u, wu = gl(nf, -12, 20)
    t = np.exp(u) * k1 / kw
    v, wv = gl(nR, math.log(1e-7 / kw), math.log(2 / H if H else 1e9 / min(k1, kw)))
    R, c = np.exp(v), 1 / np.sqrt(1 + t * t)
    jac = (R ** 4 * wv)[:, None] * ((t * c) ** 2 * (t / (1 + t * t)) * wu)[None, :]
    q = (H * R / 2)[:, None] ** 2
    a = b = c4 = 0.0
    for si, wi in zip(S, W):
        om = 1 + np.outer(R, k1 * c + kw * si * t * c) + q
        a += wi * np.sum((1 - q) ** 2 / om ** 6 * jac)
        b += wi * np.sum(jac / om ** 4)
        c4 += wi * np.sum((1 - q) ** 4 / om ** 8 * jac)
    return 16 * a, 16 * b, 16 * c4


def sheets(k1, kw, H, w=2, n=90):
    """sum of k_i x (the wave to the power w, summed over sheet i, both sides)"""
    def one(a, b, c):                                                     # the sheet's three ways have bends a, b, c
        th, wt = gl(16, 0, math.pi / 2)
        v, wv = gl(n, math.log(1e-7), math.log(2 / H))
        R = np.exp(v)
        q, tot = (H * R / 2) ** 2, 0.0
        for ti, wi in zip(th, wt):
            for pj, wj in zip(th, wt):
                mu = a * math.sin(ti) * math.cos(pj) + b * math.sin(ti) * math.sin(pj) + c * math.cos(ti)
                tot += wi * wj * math.sin(ti) * np.sum((1 - q) ** w / (1 + mu * R + q) ** (3 + w) * R ** 3 * wv)
        return 16 * tot
    return k1 * one(kw, kw, kw) + 3 * kw * one(k1, kw, kw)


def five(x):
    """one depth only, l = 1: the room of a sky with pace x; closed form (1/l - H^2 d)/kap^2, d the foot's depth"""
    kap2 = 1 - x * x
    kap = math.sqrt(kap2)
    d = math.atanh(kap) / kap
    return (1 - x * x * d) / kap2, d


def miss(x):
    """how far the four ways multiplied overshoot the room, in parts of it; x = pace times l"""
    return x * x * (math.log(2 / x) - 1)


def s04():
    """no pace: the room is 2/15 of the four reaches multiplied, walls alike to us or not"""
    return all(near(rooms(1, w, 0, 240)[0], (2 / 15 if not m("s04") else 1 / 8) / w ** 3, 1e-7) for w in (1, 3, 50))


def s05():
    """the law of the room in eight: 5 kap^2 x room + H^2 x plain size = sum of k x the wave squared over the sheets;
    and 7 kap^2 x (wave^4) + 3 H^2 x room = the same with wave^4: what makes the action close (Lean action_closes)"""
    ok = True
    for k1, kw, H in ((1, 1, .5), (1, 2.5, .3), (1, 1.4, 1.0)):
        a, b, c = rooms(k1, kw, H, 220, 110, 18)
        kap2 = k1 ** 2 + 3 * kw ** 2 - H * H
        ok &= near((5 if not m("s05") else 4) * kap2 * a + H * H * b, sheets(k1, kw, H), 1e-6)
        ok &= near(7 * kap2 * c + 3 * H * H * a, sheets(k1, kw, H, 4), 1e-6)
    return ok


def s06():
    """one depth: the closed form is the plain sum, and print's (hep-th/0006007, eq. 37, one over F squared)"""
    ok = True
    for x in (.05, .3, .8):
        v, d = five(x)
        k = math.sqrt(1 - x * x)
        y, w = gl(200, 0, d)
        ok &= near(v, 2 * np.sum((np.cosh(k * y) - np.sinh(k * y) / k) ** 2 * w), 1e-10)
        z = x / k
        f2 = 1 / (math.sqrt(1 + z * z) - z * z * math.log(1 / z + math.sqrt(1 + 1 / z ** 2)))
        ok &= near(v, 1 / (k * f2) if not m("s06") else f2 / k, 1e-10)
    return ok


def s07():
    """walls far shorter than l: four ways multiplied overshoot the room by (H l)^2 (ln(2/(H l)) - 1): 1.4e-69;
    3.0e-61"""
    ok = True
    for H in (.03, .01, .003):
        v = 1 - rooms(1, 100, H)[0] / (2 / 15 / 100 ** 3)
        ok &= near(v, miss(H) if not m("s07") else H * H, .003)
    q = [miss(pace(l)) for l in ELL]
    return ok and near(q[0], 1.4e-69, .03) and near(q[1], 3.05e-61, .01)


def s08():
    """the other way to read strength, how the pace answers a push: H^2 = k^2 - kap^2 gives G5/l for ever, at any pace;
    in eight the walls' part alone moves, by some (H a)^2: 4e-105 to 6e-104; 2e-102 to 4e-101"""
    ok = True
    for k, dk in ((1.0, 1e-6), (1.3, 1e-6), (2.0, 1e-6)):
        kap2 = .7
        pace2 = lambda q: q * q - kap2                                    # k = K5 x push/6;  sky: H^2 = K4 x weight/3
        slope = (pace2(k + dk) - pace2(k - dk)) / (2 * dk) / 6 * 3
        ok &= near(slope, k if not m("s08") else 1.0, 1e-8)
    v = [(H0 * reach(l, w) / C) ** 2 for l in ELL for w in WALL]
    return ok and near(v[0], 4e-105, .1) and near(v[1], 6e-104, .1) and near(v[2], 2.5e-102, .1) and near(
        v[3], 3.9e-101, .1)


def two_rooms(x, w=0.0, dps=30):
    """one depth, a sky with matter of x pushes: clocks n and rulers a at a depth; room of pulls, room of motion"""
    q, p = 1 + x, 1 - (2 + 3 * w) * x
    yh = mpm.atanh(1 / q)
    a, n = (lambda y: mpm.cosh(y) - q * mpm.sinh(y)), (lambda y: mpm.cosh(y) - p * mpm.sinh(y))
    pts = [0, 1, 3, yh / 2 + 2, yh]
    return 2 * mpm.quad(lambda y: a(y) * n(y), pts), 2 * mpm.quad(lambda y: a(y) ** 3 / n(y), pts)


def s09():
    """a sky with matter has no one room: pulls' is more by x/2 ln(2/x), motion's less by 5x/2 ln(2/x) (estimate):
    they part by 1.8e-69; 4.0e-61 for ours.  With dark energy alone the two are one"""
    ok = True
    for x in (mpf(10) ** -8, mpf(10) ** -12):
        L = mpm.log(2 / x)
        d = [(v - 1) / (x * L) for v in two_rooms(x)]
        ok &= abs(d[0] - .5) < .12 and abs(d[1] + (2.5 if not m("s09") else 1)) < .4
        e = two_rooms(x, -1)
        ok &= abs(e[0] - e[1]) < 1e-25
    p = [3 * weigh(OM * crit(), l) * math.log(2 / weigh(OM * crit(), l)) for l in ELL]
    return ok and near(p[0], 1.8e-69, .02) and near(p[1], 4.04e-61, .02)


# ---------------------------------------------------------------- what isn't flat about our sky
def crit():
    return 3 * H0 ** 2 * C ** 2 / (8 * math.pi * G)                       # J/m^3


def push(l):
    return 3 * C ** 4 / (4 * math.pi * G * l * l)


def weigh(rho, l):
    return rho / push(l)


def pace(l, part=OL):
    return H0 * math.sqrt(part) * l / C


def reach(l, w):
    return w * (LP2 * l) ** (1 / 3)


def s10():
    """bends times l squared: pace 2.4e-71; 6.1e-63, dark energy 1.7e-71; 4.3e-63, room's own 6e-74; 1e-65; the foot"""
    a = [pace(l, 1) ** 2 for l in ELL]
    b = [pace(l) ** 2 for l in ELL]
    r = [2.3e-3 * t for t in a]
    d = [math.log(2 / pace(l)) for l in ELL]
    f = 1 if not m("s10") else 2
    return (near(a[0], 2.42e-71, .01) and near(a[1], 6.11e-63, .01) and near(b[0], 1.68e-71 * f, .01)
            and near(b[1], 4.26e-63, .01) and near(r[0], 5.6e-74, .02) and near(r[1], 1.4e-65, .02)
            and near(d[0], 82.2, .002) and near(d[1], 72.5, .002) and near(d[0] * ELL[0], 5.5e-8, .01)
            and near(d[1] * ELL[1], 7.7e-4, .01))


def s11():
    """weight over our push: matter on the mean 3.7e-72; 9.2e-64, the Earth 7.6e-42; 1.9e-33, the Sun's middle, a
    neutron star's, a nucleus; the edge of a hole of three Suns bends by 2.8e-27; 7.2e-19 and weighs nought there"""
    rows = [(OM * crit(), 3.66e-72, 9.25e-64), (5514 * C * C, 7.6e-42, 1.9e-33), (1.6e5 * C * C, 2.2e-40, 5.6e-32),
            (1e18 * C * C, 1.4e-27, 3.5e-19), (2.3e17 * C * C, 3.2e-28, 8.0e-20)]
    ok = all(near(weigh(r, ELL[0]), a, .03) and near(weigh(r, ELL[1]), b, .03) for r, a, b in rows)
    rh = 2 * G * 3 * MSUN / C ** 2
    e = [l * l / (2 * rh * rh) * (1 if not m("s11") else 4) for l in ELL]
    return ok and near(e[0], 2.8e-27, .02) and near(e[1], 7.2e-19, .02)


def s12():
    """the turn: alike along time and our three ways just when weight + push is nought, so with dark energy alone;
    matter splits it by 3 weights over push: 1.1e-71; 2.8e-63 today; 1e-27; 2.4e-19 in a nucleus"""
    ok = True
    for x, w in ((.2, 0.), (.2, -1.), (.1, 1 / 3)):
        ways, time = 1 + x, 1 - (2 + 3 * w) * x
        ok &= near(ways - time, 3 * (1 + w) * x if not m("s12") else 2 * x, 1e-12) or (w == -1 and ways == time)
    v = [3 * weigh(OM * crit(), l) for l in ELL] + [3 * weigh(2.3e17 * C * C, l) for l in ELL]
    return ok and near(v[0], 1.1e-71, .01) and near(v[1], 2.8e-63, .01) and near(v[2], 9.6e-28, .02) and near(
        v[3], 2.4e-19, .02)


def s13():
    """within one l of depth lie 86 in 100 of gravity's wave, squared, at any slow pace"""
    out = []
    for x in (1e-3, 1e-2):
        v, d = five(x)
        k = math.sqrt(1 - x * x)
        y, w = gl(100, 0, 1 if not m("s13") else 2)
        out.append(2 * np.sum((np.cosh(k * y) - np.sinh(k * y) / k) ** 2 * w) / v)
    return all(near(t, 1 - math.exp(-2), 1e-3) for t in out)


# ---------------------------------------------------------------- the pixel
def pixel(h):
    """sheets alike, pace h (kap = 1): the reach in pixels, pace times reach, gravity over the pixel's"""
    k = math.sqrt((1 + h * h) / 4)
    return 1 / (2 * k), h / k, 2 / 15 / .5 ** 4 / rooms(k, k, h)[0]


def s14():
    """a growing sky's longest reach is at least 1/sqrt(1 + (H/kap)^2) pixels; as wide as its reach: 0.87, gravity 6.6
    times the pixel's; 1 in 100 narrower: grows e-fold while light crosses 3.5 pixels; ours off by 7e-106 to 6e-102"""
    rnd, ok = np.random.default_rng(14), True
    for _ in range(2000):
        n = np.abs(rnd.normal(size=4))
        h = rnd.random() * 2
        k = n / np.linalg.norm(n) * math.sqrt(1 + h * h)
        ok &= 1 / (2 * min(k)) >= 1 / math.sqrt(1 + h * h) - 1e-12
    a, b, c = pixel(1 / math.sqrt(3))
    h = math.sqrt(1 / .99 ** 2 - 1)
    q = [(H0 / C) ** 2 / 2 / (1 / l ** 2 + 3 / reach(l, w) ** 2) for l in ELL for w in WALL]
    return (ok and near(a, math.sqrt(3) / 2 if not m("s14") else .5) and near(b, 1) and near(c, 6.62, .002)
            and near(1 / h / 2, 3.5, .01) and near(q[0], 6.6e-106, .03) and near(q[3], 6.4e-102, .03))


# ---------------------------------------------------------------- the law of rest without "flat"
def s15():
    """a bulk at rest over an even sky with a bend b of its own (round, flat, hollow), any clock N and ruler R by depth:
    bend along time less bend along our ways = -(change of (R^3 N' - N R^2 R')) / (N R^3) - 2b/R^2.  So with his law
    sum of N R^3 (weight + push) x coupling = 2b x sum of N R, and no sheet or constant is in it"""
    N = lambda y: 1 + mpf("0.3") * y[0] + mpf("0.2") * y[1] ** 2 + mpf("0.1") * y[2] * y[3]
    R = lambda y: mpm.exp(mpf("0.4") * y[0] * y[1]) + mpf("0.3") * y[2] ** 2 + mpf("0.2") * y[3]
    W = lambda y: 1 + mpf("0.5") * y[1] + mpf("0.2") * y[0] * y[3]        # hidden shape W^2 dy^2
    ok, h = True, mpf(10) ** -10
    for b, f in ((1, mpm.sin), (0, lambda c: c), (-1, mpm.sinh)):
        g = lambda x: [-N(x[4:]) ** 2, R(x[4:]) ** 2, (R(x[4:]) * f(x[1])) ** 2,
                       (R(x[4:]) * f(x[1]) * mpm.sin(x[2])) ** 2] + [W(x[4:]) ** 2] * 4
        x = [mpf(0), mpf("0.5"), mpf("0.8"), mpf("0.3")] + Y
        r, g0 = ricci(g, x), g(x)
        left = r[0][0] / g0[0] - r[1][1] / g0[1]

        def flow(y, i):
            u, v = list(y), list(y)
            u[i] += h
            v[i] -= h
            dn, dr = (N(u) - N(v)) / (2 * h), (R(u) - R(v)) / (2 * h)
            return W(y) ** 2 * (R(y) ** 3 * dn - N(y) * R(y) ** 2 * dr)
        div = mpf(0)
        for i in range(4):
            u, v = list(Y), list(Y)
            u[i] += h
            v[i] -= h
            div += (flow(u, i) - flow(v, i)) / (2 * h)
        right = -div / (W(Y) ** 4 * N(Y) * R(Y) ** 3) - 2 * b / R(Y) ** 2 * (1 if not m("s15") else 0)
        ok &= abs(left - right) < 1e-14
    return ok


def s16():
    """what rest asks of our sky: round by 0.45 of the whole for ever, 0.76 for one moment at any size; measured:
    hollow by 0.0023(11), 0.0019(15), 0.0030(11), so round by at most 0.0011 (two errors); 410 and 690 times too little.
    With 2018's 0.0030, 151 and 252 times"""
    ever = 1.5 * OM + 2 * OR
    once = min(OM / x + OL * x * x for x in np.linspace(.1, 3, 29001))
    most = max(-(v - 2 * e) for v, e in OK) * (1 if not m("s16") else 3)
    return (near(ever, .4542, .001) and near(once, .7555, .001) and near(most, .0011, 1e-6)
            and near(ever / most, 413, .01) and near(once / most, 687, .01) and near(ever / .003, 151.4, .01)
            and near(once / .003, 252, .01))


def s17():
    """lumps: in four, at rest, clock and room as uneven as you like: R_tt/g_tt = -(lap N)/N and G_tt/g_tt = -(room's
    bend)/2, so on the whole the clock's part sums to nought, and the room's mean bend is
    16 pi G <weight> + 8 pi G <N (weight + 3 push)>/<N>: above nought.  Tried on a lumpy ring-room"""
    n, two = 24, 2 * math.pi
    t = np.arange(n) / n * two
    x, y, z = np.meshgrid(t, t, t, indexing="ij")
    N = 1 + .2 * np.sin(x) * np.cos(y) + .1 * np.cos(z + x)
    f = np.exp(.15 * np.cos(x + y) + .1 * np.sin(z))                      # room: f^2 dx^2
    k = np.fft.fftfreq(n, 1 / n)

    def d(u, a):
        s = [1, 1, 1]
        s[a] = n
        return np.real(np.fft.ifft(1j * k.reshape(s) * np.fft.fft(u, axis=a), axis=a))
    lap = sum(d(f * d(N, a), a) for a in range(3)) / f ** 3
    total = np.sum(lap * f ** 3) / np.sum(np.abs(lap) * f ** 3)

    def g(p):
        u = 1 + mpf(".2") * mpm.sin(p[1]) * mpm.cos(p[2]) + mpf(".1") * mpm.cos(p[3] + p[1])
        v = mpm.exp(mpf(".3") * mpm.cos(p[1] + p[2]) + mpf(".2") * mpm.sin(p[3]))
        return [-u * u, v, v, v]
    i = (3, 5, 7)
    p = [mpf(0)] + [mpm.pi * 2 * j / n for j in i]
    r, g0 = ricci(g, p), g(p)
    w = r[0][0] / g0[0]
    whole = sum(r[a][a] / g0[a] for a in range(4))
    room_bend = whole - 2 * w                                             # Gauss, at rest
    ok = abs(total) < 1e-12 and near(float(w), -lap[i] / N[i] * (1 if not m("s17") else -1), 1e-6)
    return ok and abs((w - whole / 2) + room_bend / 2) < 1e-20


def s18():
    """round, even, at rest, in four: the mean-bend rule gives 1917's: bend 6b = 24 pi G weight, so b = 4 pi G weight,
    0.45 of our whole; and 1.5 x matter's share is the same number as s15's sum in eight gives"""
    rho = 1.0                                                             # 8 pi G = 1
    lam = rho / 2
    mean = 2 * rho + 2 * lam
    b = mean / 6
    return near(b, rho / 2) and near(b * (1 if not m("s18") else 2) / (1 / 3.0), 1.5)


CHECKS = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18]


def selftest():
    bad = 0
    for f in CHECKS:
        ok = bool(f())
        bad += not ok
        print(("ok   " if ok else "FAIL ") + f.__name__ + "  " + " ".join(f.__doc__.split()))
    print("%d of %d checks pass" % (len(CHECKS) - bad, len(CHECKS)))
    return bad


def mutants():
    global MUT
    left = []
    for f in CHECKS:
        MUT = f.__name__
        try:
            ok = bool(f())
        except Exception:
            ok = False
        if ok:
            left.append(MUT)
    MUT = ""
    print("%d of %d broken copies caught" % (len(CHECKS) - len(left), len(CHECKS)), left or "")
    return len(left)


# ---------------------------------------------------------------- the page
def find(name):
    for d in (HERE, os.path.join(HERE, "..")):
        if os.path.exists(os.path.join(d, name)):
            return os.path.join(d, name)
    raise FileNotFoundError(name)


def words():
    t = open(find("SKY-942.md"), encoding="utf-8").read()
    flat, bad = " ".join(re.sub(r"\n> ?", "\n", t).replace("*", "").split()), 0

    def e(v):
        return re.sub(r"e([+-])0*", lambda q: "e" + ("-" if q.group(1) == "-" else ""), "%.1e" % v)

    def r(v):
        return re.sub(r"e([+-])0*", lambda q: "e" + ("-" if q.group(1) == "-" else ""), "%.0e" % v)
    two = lambda f, s=e: "%s; %s" % tuple(s(f(l)) for l in ELL)
    a, b, c = pixel(1 / math.sqrt(3))
    ever = 1.5 * OM + 2 * OR
    once = min(OM / x + OL * x * x for x in np.linspace(.1, 3, 29001))
    say = [two(lambda l: miss(pace(l))), two(lambda l: pace(l, 1) ** 2), two(lambda l: pace(l) ** 2),
           two(lambda l: 2.3e-3 * pace(l, 1) ** 2), two(lambda l: weigh(OM * crit(), l)),
           two(lambda l: weigh(5514 * C * C, l)), two(lambda l: weigh(1.6e5 * C * C, l)),
           two(lambda l: weigh(1e18 * C * C, l)), two(lambda l: weigh(2.3e17 * C * C, l)),
           two(lambda l: l * l / (2 * (6 * G * MSUN / C ** 2) ** 2)),
           two(lambda l: 3 * weigh(OM * crit(), l) * math.log(2 / weigh(OM * crit(), l)), r),
           "%.1f; %.1f ℓ" % tuple(math.log(2 / pace(l)) for l in ELL), "%.2f pixels" % a, "%.1f times" % c,
           "%.2f of the whole, for ever as for one moment" % once, "%.2f would do only with" % ever, "86 in 100",
               "0.0011", "0.0023 ± 0.0011",
           "0.0019 ± 0.0015", "0.0030 ± 0.0011", "%.0f times" % (round(once / .0011, -1)),
           "%.0f times" % (ever / .003), "7e-106", "6e-102", "3.5 pixels", "55 nm; 0.77 mm", "2/15", "7.5"]
    for s in say:
        if s not in flat:
            bad += 1
            print("NOT on the page:", s)
    print("%d of %d numbers stand on the page as computed" % (len(say) - bad, len(say)))
    lines = t.rstrip("\n").split("\n")
    long = [i + 1 for i, s in enumerate(lines) if len(s) > 121 and not s.startswith("|")]
    last = t.strip().split("**For M, in plain words.**")
    n = len(last[-1].split())
    law = "By Einstein's law no bulk can lie at rest while anything that weighs fills "
    rest = [q for q in re.findall(r"bulk (?:is|lies|stays) (?:at rest|still|static|quiet|motionless|undisturbed)", t)]
    print("%d lines; too long: %s; words for M: %d; the law stands %d times" % (len(lines), long or "none", n,
                                                                               flat.count(law)))
    return bad + len(long) + (len(lines) > 175) + (len(last) != 2) + (n > 150) + len(rest) + (flat.count(law) < 2)


LEAN = "/root/sci/bin/lean/lean"
BROKEN = [("(1 + m + u) * (1 + m + u)", "(1 + m + u) * (1 + m + 2*u)"), ("= -(6 * HV) := by omega",
                                                                         "= -(5 * HV) := by omega"),
          ("(foldA : 2 * KV + 2 * HHd = 2 * k)", "(foldA : 2 * KV + HHd = 2 * k)"),
          (") : L' < L := by", ") : L < L' := by"),
          ("rho + p = 0 := by omega", "rho + 2*p = 0 := by omega"), ("4 * p ≤ S + H2 := by omega",
                                                                     "4 * p ≤ S := by omega"),
          ("4 * (N * p) ≤ (N + 1) * S", "4 * (N * p) ≤ N * S"), (": 0 < b := by", ": 1 < b := by"),
          ("(hollow : b ≤ 0)", "(hollow : b ≤ 1)"), ("(m1 : 1 < n)", "(m1 : 0 < n)"),
          ("0 < B := by omega", "4*W < B := by omega")]


def lean():
    src = open(find("Sky942.lean"), encoding="utf-8").read()

    def go(txt):
        with tempfile.TemporaryDirectory() as d:
            open(d + "/T.lean", "w", encoding="utf-8").write(txt)
            q = subprocess.run([LEAN, d + "/T.lean"], capture_output=True, text=True, timeout=50)
            return q.returncode == 0 and "sorry" not in q.stdout
    ok = go(src)
    print("Sky942.lean:", "passes" if ok else "FAILS")
    left = [q[0] for q in BROKEN if q[0] not in src or go(src.replace(q[0], q[1], 1))]
    print("%d of %d broken copies refused" % (len(BROKEN) - len(left), len(BROKEN)), left or "")
    return (not ok) + len(left)


if __name__ == "__main__":
    f = {"--selftest": selftest, "--mutants": mutants, "--words": words, "--lean": lean}.get((sys.argv + [""])[1])
    if f:
        sys.exit(1 if f() else 0)
    for l in ELL:
        print("l = %.4g m: pace^2 %.2e, dark energy %.2e, miss %.2e, foot %.1f l = %.3g m" % (
            l, pace(l, 1) ** 2, pace(l) ** 2, miss(pace(l)), math.log(2 / pace(l)), l * math.log(2 / pace(l))))
    for h in (.142, 1 / math.sqrt(3), 1.0):
        print("pace over the bulk's bend %.3f: reach %.3f pixels, pace x reach %.2f, gravity %.2f" % ((h,) + pixel(h)))
