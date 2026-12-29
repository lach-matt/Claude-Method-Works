#!/usr/bin/env python3
"""CLOUD-972 (item 972): the bulk told and drawn as fields that turn through each other, with gravity's cloud beside it.

Own code.  The class of shapes: our four directions, flat or evenly growing, times a pace A that only the hidden ways
change:  ds2 = A(z)^2 [ q(x) + h(z) ],  n hidden ways, m = n + 2, Om = 1/A (how many times slower clocks go there),
A = 1 at our place; h is what light sees of the hidden ways (flat unless told).  Gravity's cloud: what share of its held
wave stands at a hidden place, A^2 per own room, A^m = Om^-m per room by light's count.  Units: 8 pi G of the bulk = 1.
Every sum on the bulk takes one arrangement, held fixed for the sum.
exact, tried at random spots: c01, c02, c03, c06, c07, c08;  exact by sum: c04, c09, c10, c14, c16;  computed: c05, c11,
c12, c13, c15, c17, c18;  c19 checks the table against the register and the lists of item 971.
READ: 52 um and 38.6 um (2002.11761, p. 1); 1.9 to 5,800 and 46 TeV, 1.9 as the colliders' floor (HEAVY-659, 3);
0.667 nm, an example, and 10.607 um.
Run: --selftest | --mutants | --words | --data | --lint PAGE | --quotes PAGE | --lean FILE"""
import csv
import functools
import glob
import inspect
import json
import math
import os
import re
import subprocess
import sys
import tempfile
import time

import numpy as np
from scipy.linalg import eigh, eigh_tridiagonal
from scipy.optimize import brentq, minimize_scalar
from scipy.stats import beta as beta_law

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
D68 = os.path.dirname(HERE[:-1]) + "/"
ELL = (0.667e-9, 10.607e-6)      # m: the smallest example; the largest that is allowed
HC = 1.973269804e-19             # TeV m
HCEV = 197.3269804e-9            # eV m
LP, BOHR = 1.616255e-35, 5.29177210544e-11
FLOOR = 1.9                      # TeV: the colliders' floor for the heavy field
TOP = (5800., 46.)               # TeV: where it stops being a field one can reckon with, at either l


# ---- the bend of any shape at a spot, out of its first and second slopes -------------------------------------------
def ricci(g, d, dd):
    gi = np.linalg.inv(g)
    low = .5 * (np.einsum("bac->abc", d) + np.einsum("cab->abc", d) - d)
    up = np.einsum("ea,abc->ebc", gi, low)
    dlow = .5 * (np.einsum("fbac->fabc", dd) + np.einsum("fcab->fabc", dd) - dd)
    dgi = -np.einsum("ab,fbc,cd->fad", gi, d, gi)
    dup = np.einsum("fea,abc->febc", dgi, low) + np.einsum("ea,fabc->febc", gi, dlow)
    return (np.einsum("ccab->ab", dup) - np.einsum("bcac->ab", dup) + np.einsum("ccd,dab->ab", up, up)
            - np.einsum("cbd,dac->ab", up, up))


class Jet:
    """a number with its first and second slopes"""
    def __init__(s, v, d, dd):
        s.v, s.d, s.dd = v, d, dd

    def __mul__(a, b):
        if not isinstance(b, Jet):
            return Jet(a.v * b, a.d * b, a.dd * b)
        return Jet(a.v * b.v, a.v * b.d + b.v * a.d,
                   a.v * b.dd + b.v * a.dd + np.outer(a.d, b.d) + np.outer(b.d, a.d))
    __rmul__ = __mul__

    def __add__(a, b):
        return Jet(a.v + b.v, a.d + b.d, a.dd + b.dd)


def some(rng, D, ways, v0=1., size=.3):
    d, M = np.zeros(D), rng.normal(size=(D, D))
    d[ways] = size * rng.normal(size=len(ways))
    dd = np.zeros((D, D))
    dd[np.ix_(ways, ways)] = size * (M + M.T)[np.ix_(ways, ways)]
    return Jet(v0 + .3 * size * rng.normal(), d, dd)


def fixed(D, v):
    return Jet(v, np.zeros(D), np.zeros((D, D)))


def shape(D, A, q, h, wave=None, p=4):
    """jets of A^2 (q + wave + h), q in the first p ways"""
    g, d = np.zeros((D, D), complex), np.zeros((D, D, D), complex)
    dd, A2 = np.zeros((D, D, D, D), complex), A * A
    for a in range(D):
        for b in range(a, D):
            j = q[a][b] if b < p else h[a - 4][b - 4] if a >= p else None
            if j is None:
                continue
            if wave is not None and (a, b) in ((1, 1), (2, 2)):
                j = j + wave * (1. if a == 1 else -1.)
            j = A2 * j
            for x, y in {(a, b), (b, a)}:
                g[x, y], d[:, x, y], dd[:, :, x, y] = j.v, j.d, j.dd
    return g, d, dd


def flat_q(D, p=4):
    return [[fixed(D, (-1. if a == 0 else 1.) * (a == b)) for b in range(p)] for a in range(p)]


def light_h(D, rng=None):
    n = D - 4
    h = [[fixed(D, float(i == j)) for j in range(n)] for i in range(n)]
    if rng is not None:
        for i in range(n):
            for j in range(i, n):
                h[i][j] = h[j][i] = some(rng, D, list(range(4, D)), float(i == j), .2)
    return h


def c01(bad=False):
    """the kernel: gravity's wave h(x) f(z) on any shape of the class, any pace, any hidden room, in 5, 6, 7 and 8:
    all of Einstein's 15 to 36 equations say (box + slopes of f weighed by A^m) = 0"""
    rng, worst, m0 = np.random.default_rng(1), 0., 1 if bad else 0
    for D in (5, 6, 7, 8):
        for crooked in (False, True):
            n, hid = D - 4, list(range(4, D))
            A, f, hx = some(rng, D, hid), some(rng, D, hid), some(rng, D, [0, 3])
            q, h = flat_q(D), light_h(D, rng if crooked else None)
            e = 1e-30j
            dR = ricci(*shape(D, A, q, h, hx * f * e)).imag / 1e-30
            R0 = ricci(*shape(D, A, q, h)).real
            H = np.array([[h[i][j].v for j in range(n)] for i in range(n)])
            dH = np.array([[[h[i][j].d[4 + k] for j in range(n)] for i in range(n)] for k in range(n)])
            Hi = np.linalg.inv(H)
            lnr = np.array([.5 * np.trace(Hi @ dH[k]) for k in range(n)])
            dHi = np.array([-Hi @ dH[k] @ Hi for k in range(n)])
            fd, Ad = f.d[4:], A.d[4:]
            lap = (np.sum(Hi * f.dd[4:, 4:]) + np.einsum("iij,j", dHi, fd) + lnr @ Hi @ fd
                   + (n + 2 - m0) * (Ad / A.v) @ Hi @ fd)
            want = np.zeros((D, D))
            want[1, 1] = R0[1, 1] * hx.v * f.v - .5 * ((hx.dd[3, 3] - hx.dd[0, 0]) * f.v + hx.v * lap)
            want[2, 2] = -want[1, 1]
            worst = max(worst, np.abs(dR - want).max())
    return worst < 1e-12, dict(worst=worst)


def c02(bad=False):
    """any shape of our four ways that solves the empty law solves it at every hidden place, set by gravity's own pace:
    it adds its own bend to the bulk's and nothing else, whatever the cloud; so do five ways (ours and one wide hidden
    way) set along three narrow ones"""
    rng, worst = np.random.default_rng(2), 0.
    for D, p in ((5, 4), (8, 4), (8, 5)):
        hid = list(range(p, D))
        A, h = some(rng, D, hid), light_h(D, None if p == 5 else rng)
        q = [[None] * p for _ in range(p)]
        for a in range(p):
            for b in range(a, p):
                q[a][b] = q[b][a] = some(rng, D, list(range(p)), (-1. if a == 0 else 1.) * (a == b), .2)
        R = ricci(*shape(D, A, q, h, p=p)).real
        Rx = ricci(*shape(D, A, flat_q(D, p), h, p=p)).real
        own = ricci(*shape(D, fixed(D, 1.), q, h, p=p)).real
        Q = np.array([[q[a][b].v for b in range(p)] for a in range(p)])
        w = Rx.copy()
        w[:p, :p] = Rx[1, 1] * Q * (1.1 if bad else 1.) + own[:p, :p]
        worst = max(worst, np.abs(R - w).max())
    return worst < 1e-12, dict(worst=worst)


def c03(bad=False):
    """the hill that holds the wave is the shape's own: bend of Om^(-m/2) over itself = m(m+2)/4 |slope|^2/Om^2 - m/2
    (bend of Om)/Om; in eight 12 and 3, in five 15/4 and 3/2; and by sound (squares) its lowest is nought"""
    rng, worst = np.random.default_rng(3), 0.
    for n in (1, 2, 3, 4):
        m = n + 2
        O = some(rng, n, list(range(n)))
        p, k = O.v**(-m / 2), -m / 2
        lap = sum(k * (k - 1) * O.v**(k - 2) * O.d[i]**2 + k * O.v**(k - 1) * O.dd[i, i] for i in range(n))
        hill = m * (m + 2) / 4 * O.d @ O.d / O.v**2 - (m / 2 + (1 if bad else 0)) * np.trace(O.dd) / O.v
        worst = max(worst, abs(lap / p - hill))
    return worst < 1e-12, dict(worst=worst, eight=(6 * 8 / 4, 3), five=(15 / 4, 3 / 2))


def c04(bad=False):
    """told twice: pace -> cloud -> pace, and room -> strength.  Random paces in one and in four ways; the plane alone
    has the room l, 638's four sheets 2 l a^3/15; light's sight of the hidden ways and the cloud give the rest"""
    rng, worst = np.random.default_rng(4), 0.
    for n in (1, 4):
        z = rng.normal(size=(500, n)) * 2
        k, s = rng.normal(size=(6, n)), rng.uniform(.2, 1, 6)
        Om = lambda x: 1 + np.log(np.cosh(x @ k.T)) @ s
        P = Om(z)**-(n + 2.) / 7.3                                   # the cloud, up to its total
        back = (P * 7.3)**(1 / (n + (1. if bad else 2.)))            # 1/7.3 = its height at our place
        worst = max(worst, np.abs(back * Om(z) - 1).max())
    room5 = 2 * brentq(lambda R: R - 1 / 2, 0, 1)                    # both sides, the sum of (1 + z)^-3
    room8 = 16 / (5 * 4 * 3 * 2)                                     # sixteen sides, the sum of (1 + z + u + v + w)^-6
    H, A = np.array([[1.3, .2], [.2, .8]]), .6                       # light's sight h, pace A: the shape is A^2 h
    w = np.sqrt(np.linalg.det(H)) * A**4                             # the cloud per mark, in 6 directions
    A2 = (w / np.sqrt(np.linalg.det(H)))**(1 / 2)
    ok = worst < 1e-12 and abs(room5 - 1) < 1e-9 and abs(room8 - 2 / 15) < 1e-12 and abs(A2 - A * A) < 1e-12
    return ok, dict(worst=worst, room5=room5, room8=room8)


# ---- waves on a cloud ------------------------------------------------------------------------------------------------
@functools.lru_cache(None)
def line(kind, far=400., N=700):
    """one hidden way: all waves of a pace, on a grid that is fine near us"""
    Om = {"sheet": lambda z: 1 + abs(z), "thick": lambda z: 1 + np.log(np.cosh(z)),
        "round": lambda z: np.sqrt(1 + z * z),
          "steep": lambda z: 1 + abs(z) + z * z, "level": lambda z: 1 + 0 * z}[kind]
    u = np.linspace(-1, 1, 2 * N + 1)
    z = far * np.sinh(6 * u) / np.sinh(6)
    h, w = np.diff(z), lambda x: Om(x)**-3.
    k, M = w((z[1:] + z[:-1]) / 2) / h, np.zeros_like(z)
    M[1:] += h / 2
    M[:-1] += h / 2
    M, d = M * w(z), np.zeros_like(z)
    d[1:] += k
    d[:-1] += k
    e, v = eigh_tridiagonal(d / M, -k / np.sqrt(M[1:] * M[:-1]))
    return z[:, None], M, np.sqrt(np.clip(e, 0, None)), v, N


@functools.lru_cache(None)
def sheet2(kind, far=30., N=20):
    """two hidden ways, two slanted planes or more"""
    dirs = {"slant": ((0., 1.), (55., .7)), "three": ((0., 1.), (70., .8), (130., .5))}[kind]
    u = np.linspace(-1, 1, 2 * N + 1)
    x = far * np.sinh(4 * u) / np.sinh(4)
    X, Y = np.meshgrid(x, x, indexing="ij")
    Om = lambda a, b: 1 + sum(s * .4 * np.log(np.cosh((a * math.cos(math.radians(t)) + b * math.sin(math.radians(t)))
                                                      / .4)) for t, s in dirs)
    w, h = lambda a, b: Om(a, b)**-4., np.diff(x)
    c = np.zeros_like(x)
    c[1:] += h / 2
    c[:-1] += h / 2
    M, L = (w(X, Y) * np.outer(c, c)).ravel(), np.zeros((X.size, X.size))
    idx = np.arange(X.size).reshape(X.shape)
    mid = (x[1:] + x[:-1]) / 2
    for a, b, k in ((idx[1:, :], idx[:-1, :], w(mid[:, None], x[None, :]) * c[None, :] / h[:, None]),
                    (idx[:, 1:], idx[:, :-1], w(x[:, None], mid[None, :]) * c[:, None] / h[None, :])):
        a, b, k = a.ravel(), b.ravel(), k.ravel()
        L[a, a] += k
        L[b, b] += k
        L[a, b] -= k
        L[b, a] -= k
    r = np.sqrt(M)
    e, v = eigh(L / np.outer(r, r))
    return np.array([X.ravel(), Y.ravel()]).T, M, np.sqrt(np.clip(e, 0, None)), v, idx[N, N]


def back_home(W, r):
    """gravity at r over gravity far off, the loose waves taken as the held one: the chance of being back, over the
    cloud's own"""
    z, M, mm, v, i = W
    return M.sum() * np.sum(v[i]**2 * np.exp(-mm * r)) / M[i]


def within(W, s, R):
    z, M, mm, v, i = W
    p = (v * np.exp(-mm * s)) @ v[i] / np.sqrt(M[i]) * np.sqrt(M)
    k = np.hypot(*z.T) <= R if z.shape[1] == 2 else abs(z[:, 0]) <= R
    return p[k].sum(), M[k].sum() / M.sum()


def c05(bad=False):
    """exactly one weightless wave to each piece, if the room has an end; none if it has none.  Any net of places: the
    waves that cost nothing are as many as the pieces.  A level way: gravity's far pull dies as the room grows"""
    rng, got = np.random.default_rng(5), []
    for pieces in (1, 2, 3):
        L = np.zeros((60, 60))
        for p in range(pieces):
            ids = np.arange(60)[np.arange(60) % pieces == p]
            links = list(zip(ids[1:], ids[:-1])) + [tuple(rng.choice(ids, 2, replace=False)) for _ in range(30)]
            for a, b in links:
                k = rng.uniform(.1, 3)
                L[a, a] += k
                L[b, b] += k
                L[a, b] -= k
                L[b, a] -= k
        got.append(int((np.linalg.eigvalsh(L) < 1e-9).sum()))
    held = [int((line(k)[2] < 1e-5).sum()) for k in ("sheet", "thick", "round", "steep")]
    level = [1 / line("level", far=L)[1].sum() for L in (10., 100., 1000.)]     # its share at our place
    ok = got == ([1, 2, 3] if not bad else [1, 1, 1]) and held == [1] * 4 and level[2] < level[0] / 90
    return ok, dict(pieces=got, held=held, level=level)


def c06(bad=False):
    """how fields weave: m (bend of Om)_ij/Om = what lies there, T_ij - g_ij T_x, + 3 H^2 for a sky that grows; in 5, 6
    and 8 directions, any pace.  Where nothing turns the pace runs straight"""
    rng, worst = np.random.default_rng(6), 0.
    for D in (5, 6, 8):
        for grow in (0., .37):
            n, hid = D - 4, list(range(4, D))
            A, q = some(rng, D, hid), flat_q(D)
            for i in (1, 2, 3):
                d, dd = np.zeros(D), np.zeros((D, D))
                d[0], dd[0, 0] = 2 * grow, 4 * grow**2
                q[i][i] = Jet(1., d, dd)
            R = ricci(*shape(D, A, q, light_h(D))).real
            Ad, Add, O = A.d[4:], A.dd[4:, 4:], 1 / A.v
            bend = 2 * np.outer(Ad, Ad) / A.v**3 - Add / A.v**2
            left = R[4:, 4:] - np.eye(n) * R[1, 1]
            right = (n + (1 if bad else 2)) * bend / O - 3 * grow**2 * np.eye(n)
            worst = max(worst, np.abs(left - right).max(), abs(R[0, 0] + R[1, 1]))
    return worst < 1e-11, dict(worst=worst)


def c07(bad=False):
    """any pace that bends upward everywhere is held by as many fields as there are hidden ways: take the fields to be
    the marks themselves, stiff as m (bend of Om)/Om; then each field's own law holds too, at any spot, with the height
    m/2 (Om lap Om - (m + 1) slope^2).  One field alone makes one sheet (its bend is a square)"""
    rng, worst = np.random.default_rng(7), 0.
    for n in (1, 2, 4):
        m, O, O1 = n + 2, 1.4, rng.normal(size=n)
        O2 = rng.normal(size=(n, n))
        O2 = O2 + O2.T
        O3 = rng.normal(size=(n, n, n))
        O3 = sum(np.transpose(O3, p) for p in ((0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)))
        G = m * O2 / O
        dG = m * (O3 / O - np.einsum("ij,l->ijl", O2, O1) / O**2)
        flow = O**2 * (-m / O * G @ O1 + np.einsum("ijj->i", dG))
        push = .5 * O**2 * np.einsum("jji->i", dG)
        hill = m / 2 * (O1 * np.trace(O2) + O * np.einsum("kki->i", O3) - 2 * (m + (0 if bad else 1)) * O2 @ O1)
        worst = max(worst, np.abs(flow - push - hill).max())
    s = rng.normal(size=4)
    return worst < 1e-10 and np.linalg.matrix_rank(np.outer(s, s)) == 1, dict(worst=worst)


def c08(bad=False):
    """a round middle: Om = root(1 + r^2/b^2) is held by one arrow of n + 1 parts that points outward all round, half a
    ball's skin of size root(m), under the law m/2 (n - (n + 4) sin^2 x): for one way just 659's law with t = l, for
    four 12 cos 2x"""
    rng, worst = np.random.default_rng(8), 0.
    for n in (1, 2, 4):
        m, z = n + 2, rng.normal(size=n)
        r2 = z @ z
        r, O = math.sqrt(r2), math.sqrt(1 + r2)
        bend = (np.eye(n) - np.outer(z, z) / O**2) / O
        x, e = math.atan(r), z / r
        skin = m * (np.outer(e, e) / (1 + r2)**2 + (math.sin(x) / r)**2 * (np.eye(n) - np.outer(e, e)))
        height = m / 2 * (O * np.trace(bend) - (m + 1) * r2 / O**2)
        law = m / 2 * (n - (n + (3 if bad else 4)) * math.sin(x)**2)
        worst = max(worst, np.abs(m * bend / O - skin).max(), abs(height - law))
        if n == 1:
            worst = max(worst, abs(law - (1.5 * math.cos(x)**2 - 6 * math.sin(x)**2)))
        if n == 4:
            worst = max(worst, abs(law - 12 * math.cos(2 * x)))
    return worst < 1e-12, dict(worst=worst)


def c09(bad=False):
    """the cusp: where a thin sheet lies the cloud's slope jumps by just the sheet's push, d(ln cloud) = -8 pi G sigma,
    for any number of hidden ways; so 6/l in five and 12/l in eight.  An atom's cloud has -2Z/a0 at its nucleus"""
    out = {}
    for n in (1, 4):
        m, reach = n + 2, 1.7
        slopes = 2 / reach                                         # the jump of Om's slope
        push = m * slopes                                          # c06, summed across the sheet
        out[n] = (push * reach, m * slopes)
    t, y = .01, np.linspace(-.3, .3, 60001)                        # and out of a smooth turn: Om = 1 + t ln cosh(z/t)
    f = 3 * np.cosh(y / t)**-2. / t / (1 + t * np.log(np.cosh(y / t)))
    smooth = np.sum(f) * (y[1] - y[0])
    ok = out[1][0] == 6 and out[4][0] == (12 if not bad else 6) and abs(smooth - 6) < .06
    return ok and all(abs(a[1] * 1.7 - a[0]) < 1e-12 for a in out.values()), dict(push=out, smooth=smooth)


def c10(bad=False):
    """hold = spread: over any cloud with an end to its room and a flat sky, the mean of all fields' turning is
    4(m + 1)/m times the mean unrest that the hidden ways give gravity's wave (5: 16/3; 8: 14/3).  The plane alone: 6 =
    16/3 x 9/8; 638: 6 for each way = 14/3 x 9/7; slanted and round ones by sum"""
    five = (6., 16 / 3 * 9 / 8)
    ways = 9 * (16 / (7 * 6 * 5 * 4)) / (16 / 120)                  # unrest one way: 9 Om^-8 over Om^-6
    turn = 12 * (8 / (6 * 5 * 4 * 1.)) / (16 / 120) / 1.            # push 12 on the sheet: eight sides, Om^-7 over it
    got = {}
    x = np.sinh(np.linspace(-1, 1, 1601) * 9) / math.sinh(9) * 4000
    X, Y = np.meshgrid(x, x, indexing="ij")
    c = np.gradient(x)
    for name, dirs in (("slant", ((0, 1.), (55, .7))), ("three", ((0, 1.), (70, .8), (130, .5)))):
        O, Ox, Oy, lap, T = 1., 0., 0., 0., .4
        for t, s in dirs:
            a, b = math.cos(math.radians(t)), math.sin(math.radians(t))
            u = np.abs(a * X + b * Y) / T
            O = O + s * T * (u + np.log1p(np.exp(-2 * u)) - math.log(2))
            th = np.tanh((a * X + b * Y) / T)
            Ox, Oy, lap = Ox + s * a * th, Oy + s * b * th, lap + s / T * (1 - th**2)
        dA = np.outer(c, c)
        got[name] = (np.sum(4 * lap / O * O**-4. * dA) / np.sum(O**-4. * dA),
                     (5. if not bad else 4.) * np.sum(4 * (Ox**2 + Oy**2) * O**-6. * dA) / np.sum(O**-4. * dA))
    ok = abs(five[0] - five[1]) < 1e-12 and abs(turn - 6) < 1e-12 and abs(14 / 3 * ways - 6) < 1e-12
    ok &= all(abs(a / b - 1) < 2e-3 for a, b in got.values())
    return ok, dict(five=five, unrest638=ways, turn638=turn, **got)


def c11(bad=False):
    """gravity close up = the chance of coming home: for a walker whose steady spread is the cloud, back after r, over
    the cloud's own share.  Never under 1, falling with r; the plane alone gives the known 1 + l^2/(2 r^2), and with 4/3
    for a loose wave's pull 1 + 2 l^2/(3 r^2); very near it is five-directional, l/(pi r)"""
    W = line("sheet")
    r = (.02, .3, 1., 3., 8., 20.)
    K = [back_home(W, x) for x in r]
    tail = [(k - 1) * 2 * x * x for k, x in zip(K, r)]
    near = K[0] * math.pi * r[0]
    others = [[back_home(line(k), x) for x in r] for k in ("thick", "round", "steep")] + \
             [[back_home(sheet2(k), x) for x in r[1:4]] for k in ("slant", "three")]
    ok = all(a > b > 1 - 1e-4 for q in [K] + others for a, b in zip(q, q[1:]))
    ok &= abs(tail[-1] - (1 if not bad else 1.5)) < .1 and abs(near - 1) < .15
    return ok, dict(K=K, tail=tail, near=near, at52=2 / 3 * (ELL[1] / 52e-6)**2)


FREE = {1: lambda t: 2 / math.pi * math.atan(t), 2: lambda t: 1 - (1 + t * t)**-.5,
        3: lambda t: 2 / math.pi * (math.atan(t) - t / (1 + t * t)),
        4: lambda t: 1 - 1.5 * ((1 + t * t)**-.5 - (1 + t * t)**-1.5 / 3)}
BALL = {1: 2., 2: math.pi, 3: 4 * math.pi / 3, 4: math.pi**2 / 2}


def c12(bad=False):
    """the limit on the cloud, tried: its share within R is at least (a free walker's chance to be within R after s)^2
    over gravity's excess at 2s, where the pace falls off every way from us.  Five shapes, twelve pairs each"""
    least, slack = 9., []
    for W, n in [(line(k), 1) for k in ("sheet", "thick", "round", "steep")] + [(sheet2("slant"), 2), (sheet2("three"),
                                                                                                        2)]:
        for s in (.5, 1., 3.):
            for R in (1., 2., 5., 10.):
                p, share = within(W, s, R)
                free = FREE[n](R / s) if not bad else min(1., FREE[n](R / s) * 1.5)
                least = min(least, share * back_home(W, 2 * s) - p * p + 1e-9, p - free + (.02 if n == 2 else 1e-6))
                slack.append(share - free**2 / back_home(W, 2 * s))
    return least >= 0 and min(slack) > 0, dict(least=least, slack=min(slack))


@functools.lru_cache(None)
def limits(n, eps):
    s = 26e-6
    half = brentq(lambda t: FREE[n](t)**2 / (1 + eps) - .5, .1, 1e3) * s
    q = minimize_scalar(lambda t: BALL[n] * t**n / FREE[n](t)**2, bounds=(.2, 10), method="bounded")
    room = q.fun * s**n * (1 + eps)
    return dict(half=half, quarter_mm=FREE[n](250 / 26)**2 / (1 + eps), room=room,
                grain=(LP**2 * room)**(1 / (n + 2)))


def c13(bad=False):
    """by measurement alone, no shape picked: gravity as 1/r^2 at 52 um with no more than 2 to 20 in 100 over (a tail as
    a depth's; a lone loose wave of 38.6 um): half of its cloud lies within 0.05 to 0.17 mm of us, for one to four ways;
    of the depth alone its room is under 0.24 mm; of four ways under 1.9e-16 m^4"""
    lone = .75 * math.exp(-52 / 38.6)
    e = (.021, .2 if not bad else 2.)
    t = {(n, x): limits(n, x) for n in (1, 2, 3, 4) for x in e}
    return (abs(lone - .2) < .01 and t[4, e[1]]["half"] < 1.75e-4 and t[1, e[0]]["half"] > 5e-5
            and t[1, e[1]]["room"] < 2.4e-4 and t[4, e[1]]["room"] < 2e-16), \
        dict(lone=lone, **{"n%d_%g" % k: v for k, v in t.items()})


def c14(bad=False):
    """each field's cloud across our plane, by 659's law (a choice): pace sech^(t/l), turning (f/t)^2 sech^2; the law of
    c06 holds to the letter; the slope of the pace changes by just what the turning weighs"""
    t, l = .3, 2.
    y = np.linspace(-6, 6, 4001)
    lnA2 = -1 / (t * l) * np.cosh(y / t)**-2.                       # second slope of ln A, by a ruler
    f2 = 3 * t / l
    turn = f2 / t**2 * np.cosh(y / t)**-2.
    law = np.abs(3 * lnA2 + (1 if not bad else 2) * turn).max()
    total = np.sum(turn) * (y[1] - y[0]) / 3
    return law < 1e-12 and abs(total - 2 / l) < 1e-6, dict(law=law, slope=total, table=fields())


def fields():
    out = {}
    for l, top in zip(ELL, TOP):
        for M in (FLOOR, top):
            t = HC / M
            out["l=%.3g m, M=%g TeV" % (l, M)] = dict(
                t=t, turning_half=t * math.atanh(.5), turning_fwhm=2 * t * math.acosh(math.sqrt(2)),
                gravity_half=l * math.log(2) / 2, gravity_in_plane=2 * t / l,
                hold_in_plane=math.tanh(1))
    return out


def c15(bad=False):
    """the atom beside it: along a straight way off our place gravity's share per own metre falls as e^(-2y/l), the
    electron's per room as e^(-2r/a0); the wave's hidden unrest and its hill cancel to the last bit (nought weight),
    where hydrogen's leave -13.6 eV; its hidden push, 1.06 h/l"""
    z = np.linspace(0, 60, 2000001)
    dz, p = z[1] - z[0], (1 + z)**-1.5
    norm = 2 * np.sum(p * p) * dz
    unrest = 2 * np.sum((1.5 * (1 + z)**-2.5)**2) * dz / norm
    hill = (2 * np.sum(15 / 4 * (1 + z)**-5) * dz - (3 if not bad else 2)) / norm
    push = [math.sqrt(9 / 8) * HCEV / l for l in ELL]
    y = np.linspace(0, 5, 50)
    own = np.abs((1 + (np.exp(y) - 1))**-2. - np.exp(-2 * y)).max()
    return abs(unrest - 9 / 8) < 1e-3 and abs(unrest + hill) < 2e-3 and own < 1e-12, \
        dict(unrest=unrest, hill=hill, push_eV=push, bohr=BOHR, mean=[l / 2 for l in ELL])


def c16(bad=False):
    """light isn't held by gravity: a light of the bulk weighs each own room alike, A^n by light's count, and with the
    slopes straight that sum grows by one piece for each doubling, for any number of ways: it has no end"""
    grow = {}
    for n in (1, 2, 3, 4):
        k = n if not bad else n + 1
        g = lambda S: S**(n - 1) * (1 + S)**-float(k)              # n ways, straight slopes: the sum over |z| + ...
        x = np.exp(np.linspace(math.log(1e3), math.log(2e3), 2001))
        y = np.exp(np.linspace(math.log(1e6), math.log(2e6), 2001))
        T = lambda u: np.sum((g(u)[1:] + g(u)[:-1]) / 2 * np.diff(u))
        grow[n] = T(y) / T(x)
    return all(abs(v - 1) < .01 for v in grow.values()), dict(grow=grow)


def c17(bad=False):
    """gravity's 36 parts at a place where planes cross that look alike from both sides: a part with one foot across a
    plane is nought on it.  10 stand there and are held as one cloud, 22 have a node there, 4 stand there and run off"""
    ours, hid = list(range(4)), list(range(4, 8))
    parts = [(a, b) for a in range(8) for b in range(a, 8)]
    odd = lambda a, b, s: ((a == s) + (b == s)) % 2 == 1
    node = [p for p in parts if any(odd(*p, s) for s in (hid if not bad else hid[:1]))]
    held = [p for p in parts if p not in node and p[0] in ours and p[1] in ours]
    size = [p for p in parts if p not in node and p[0] in hid]
    mixed = [p for p in node if p[0] in ours]
    return (len(parts), len(held), len(node), len(mixed), len(size)) == (36, 10, 22, 16, 4), \
        dict(held=len(held), node=len(node), mixed=len(mixed), askew=len(node) - len(mixed), sizes=len(size))


# ---- what to draw
# ------------------------------------------------------------------------------------------------------
SLANT = np.array([[1., 0, 0, 0], [.45, .893, 0, 0], [-.6, .62, .5, 0], [.75, -.3, .3, .5]])     # four ways, crooked
SLANT /= np.linalg.norm(SLANT, axis=1)[:, None]
STEEP, THICK = np.array([1., .8, .9, .7]), .25


def om_slant(x):
    u = np.abs(x @ SLANT.T) / THICK
    return 1 + (THICK * (u + np.log1p(np.exp(-2 * u)) - math.log(2))) @ STEEP


def om_cross(x):
    return 1 + np.abs(x).sum(axis=-1)


def om_round(x):
    return np.sqrt(1 + (x * x).sum(axis=-1))


@functools.lru_cache(None)
def dots_cross(N, seed):
    """dots strewn by the cloud of 638's shape, all four ways: |x| summed is a ratio of two gammas, the split even"""
    rng = np.random.default_rng(seed)
    S = rng.gamma(4, size=N) / rng.gamma(2, size=N)
    e = rng.exponential(size=(N, 4))
    return e / e.sum(axis=1)[:, None] * S[:, None] * rng.choice([-1, 1], size=(N, 4))


def dots_sheet(N, seed, way):
    """dots strewn where a thin sheet of 638 holds the cloud: Om^-7 on the sheet, out of Om^-8 in all four ways"""
    rng, x = np.random.default_rng(seed), dots_cross(N * 24, seed)
    x = x[rng.uniform(size=len(x)) < om_cross(x)**-2.][:N].copy()
    x[:, way] = 0
    return x


@functools.lru_cache(None)
def dots_walk(name, N, seed, steps=500):
    """dots strewn by any cloud: N walkers, each step tried and taken by the rule that sends as many back as over, so
    nothing flows and the spread is the cloud"""
    Om, rng = {"slant": om_slant, "round": om_round, "cross": om_cross}[name], np.random.default_rng(seed)
    x, tracks = rng.normal(size=(N, 4)), []
    lnw = -6 * np.log(Om(x))
    for k in range(steps):
        y = x + rng.normal(size=x.shape) * rng.choice([.15, .5, 1.5, 5.], size=(N, 1))
        ln = -6 * np.log(Om(y))
        go = np.log(rng.uniform(size=N)) < ln - lnw
        x, lnw = np.where(go[:, None], y, x), np.where(go, ln, lnw)
    for k in range(90):                                              # a few short walks, small steps, for the picture
        y = x[:10] + .13 * rng.normal(size=(10, 4))
        go = np.log(rng.uniform(size=10)) < -6 * np.log(Om(y)) - lnw[:10]
        x[:10], lnw[:10] = np.where(go[:, None], y, x[:10]), np.where(go, -6 * np.log(Om(y)), lnw[:10])
        tracks.append(x[:10, :2].copy())
    return x, np.array(tracks)


def shadow_cross(a, b):
    """638's cloud summed over the other two ways"""
    return 1.5 * (1 + np.abs(a) + np.abs(b))**-4.


def c18(bad=False):
    """the dots are strewn as told: for 638 the walkers and the straight draw give the shadow 3/2 (1 + |z| + |u|)^-4;
    the dots' ring counts fit the round cloud (r^2 is a ratio of two gammas); no flow: as many steps out as in"""
    R = np.array([.1, .25, .5, 1., 2., 4.])
    law = lambda s: 1 - (1 + 3 * s) / (1 + s)**3                    # |z| + |u| under s: 1 - (1+s)^-2 (1 + 2s/(1+s))
    got = {}
    for name, x in (("draw", dots_cross(40000, 1)), ("walk", dots_walk("cross", 12000, 2)[0])):
        s = np.abs(x[:, 0]) + np.abs(x[:, 1])
        got[name] = np.array([(s < q).mean() for q in R])
    want = law(R) if not bad else 1 - (1 + R)**-2.
    x = dots_walk("round", 12000, 3)[0]
    r2 = (x * x).sum(axis=1)
    ring = np.array([(r2 < q * q).mean() for q in R])
    round_law = beta_law.cdf(R**2 / (1 + R**2), 2, 1)
    on = np.abs(dots_sheet(6000, 4, 0)).sum(axis=1)                  # s^2 (1 + s)^-7: s/(1 + s) by a law of betas
    sheet = np.array([(on < q).mean() for q in R]) - beta_law.cdf(R / (1 + R), 3, 4)
    dev = max(np.abs(sheet).max(), np.abs(got["draw"] - want).max(), np.abs(got["walk"] - want).max(),
        np.abs(ring - round_law).max())
    return dev < .02, dict(dev=dev, want=want, walk=got["walk"], ring=ring, round=round_law)


def line_of(f):
    return "cloud_972.py:%d" % inspect.getsourcelines(f)[1]


def data(path=HERE + "cloud_972.json"):
    R = lambda a, k=3: np.round(np.asarray(a, float), k).tolist()
    rng, items = np.random.default_rng(972), []

    def put(name, unit, src, standing, says, **kw):
        items.append(dict(name=name, unit=unit, source=line_of(src), standing=standing, says=says, **kw))
    keep = lambda x, lim=8.: x[(np.abs(x[:, :2]) < lim).all(axis=1), :2]
    solid = "solid for the shape given: mathematics and Einstein's law far above the grain (L001)"
    # (a) one plane alone
    z = np.linspace(-6, 6, 241)
    put("a. one plane alone: gravity's cloud along the depth", "share per l by light's count; depth z in l", c04, solid
        + "; that our bulk is one plane with a depth is dropped (L088): one arrangement",
        "densest at our plane, a sharp crest, thinning to both sides without end", z=R(z),
            cloud=R(1 / (1 + abs(z))**3, 5),
        by_ruler=dict(y_over_l=R(np.linspace(0, 4, 81)), share_per_l=R(np.exp(-2 * np.linspace(0, 4, 81)), 5)))
    U = rng.uniform(size=900)
    d = (U**-.5 - 1) * rng.choice([-1, 1], 900)
    a = np.array([d, rng.uniform(-6, 6, 900)]).T
    put("a. dots, gravity's cloud, one plane alone", "depth z in l; second axis one of our own ways, no scale", c18,
        solid,
        "strewn by the cloud; alike all along us", color="gravity", dots=R(a[abs(a[:, 0]) < 6], 2))
    y = np.linspace(-4, 4, 161)
    th = np.tanh(y)
    put("a. inset, inside our plane", "y in t, our plane's own thickness (3e-23 to 1e-19 m); l is 6e9 to 3e15 t", c14,
        "open premise: that a field of one number makes our plane (660); choice: how it closes (L078), light by cos^2 "
        "(L003); L061 and L173 have one premise each",
        "the heavy field turns; light is where it turns; the filling is where it doesn't; gravity doesn't notice",
        y=R(y), heavy_field_over_its_size=R(2 * np.arctan(np.tanh(y / 2)), 4), turning=R(np.cosh(y)**-2. / 2, 4),
        light=R(np.cosh(y)**-2. / 2, 4), magnetic_filling=R(th**2, 4), gravity=R(np.ones_like(y), 1))
    # (b) 638, one arrangement
    g = np.linspace(-6, 6, 49)
    G = np.meshgrid(g, g, indexing="ij")
    put("b. four sheets at right angles (638), the cloud's shadow on depth and one wall's way",
        "share per l a by light's count; axes z/l and u/a", shadow_cross,
        solid + "; the shape is dropped (L178): one arrangement, not the bulk", "a four-pointed star; the other two "
            "ways "
        "summed over", axis=R(g, 2), shadow=[R(r, 4) for r in shadow_cross(*G)])
    put("b. dots, gravity's cloud, 638", "z/l, u/a", dots_cross, solid + "; one arrangement",
        "drawn in all four ways, seen from two", color="gravity", dots=R(keep(dots_cross(3000, 9)), 2))
    for i, nm in ((0, "our plane's field"), (1, "a wall's field")):
        x = dots_sheet(400, 10 + i, i)
        put("b. dots, where %s turns, 638" % nm, "z/l, u/a", dots_sheet, "solid: this much turning, there; open "
            "premise: which "
            "field", "its share in holding gravity's cloud; the sheet drawn with no thickness", color=nm,
            dots=R(keep(x), 2))
    # (c) no right angle
    x, tr = dots_walk("slant", 9000, 11)
    names = ["field 1", "field 2", "field 3", "field 4"]
    put("c. dots, gravity's cloud, four fields at crooked angles", "marks by light's count, sheets' reaches 1 to 1.4",
        om_slant, solid + "; the four ways and steepnesses are picked for the picture: one arrangement",
        "the cloud is the thing; where four fields cross it is densest, at any angles", color="gravity",
        dots=R(keep(x[:3000]), 2), ways=R(SLANT), steep=R(STEEP), thick=THICK)
    for i in range(4):
        w = np.cosh(np.clip(x @ SLANT[i] / THICK, -300, 300))**-2. / om_slant(x)
        k = x[rng.uniform(size=len(x)) < w][:300]
        put("c. dots, where %s turns, crooked" % names[i], "as above", c06, "solid: this much turning, there; open "
            "premise: which field", "each field turns across its own way; they pass through one another and each "
                                    "bends the "
            "pace", color=names[i], dots=R(keep(k), 2))
    X = np.zeros((49 * 49, 4))
    g2 = np.linspace(-4, 4, 49)
    X[:, 0], X[:, 1] = [q.ravel() for q in np.meshgrid(g2, g2, indexing="ij")]
    put("c. the pace on the cut through two of the four ways, crooked", "1 = our clock's pace; marks by light's count",
        om_slant, solid + "; one arrangement", "bends only where a field turns, straight between", axis=R(g2, 2),
        pace=[R(r, 3) for r in (1 / om_slant(X)).reshape(49, 49)])
    for i in range(4):
        t = 6 * STEEP[i] / THICK * np.cosh(np.clip(X @ SLANT[i] / THICK, -300, 300))**-2. / om_slant(X)
        put("c. how much %s turns, on the same cut" % names[i], "8 pi G of the bulk times its slope squared, by light's "
            "count", c06, "solid: this much turning, there; open premise: which field", "a band across the field's own "
            "way; the bands cross at crooked angles and pass through one another", color=names[i], axis=R(g2, 2),
            turning=[R(r, 2) for r in t.reshape(49, 49)])
    # (d) a round middle: room for shells
    xr, _ = dots_walk("round", 6000, 12)
    r = np.linspace(0, 8, 161)
    put("d. a round middle, gravity's cloud", "r in b, the middle's size; share per b by light's count", c08,
        solid + "; the round shape and its law, 12 cos 2x, are a choice: one arrangement",
        "a ball of cloud, held by one arrow of fields that points outward all round", color="gravity",
        dots=R(keep(xr[:2400]), 2), r=R(r, 2), share_by_r=R(4 * r**3 * (1 + r**2)**-3., 4))
    put("d. shells, room for them", "r in b", c05, "no sum of this page gives a shell",
        "gravity holds one wave here and no set of 4, 9 or 16: nothing to draw. If a sum of helper V's page holds a "
        "set of "
        "some field, one entry each, in that field's colour", shells=[],
        entry=dict(field="", color="", set=0, members=0, r=[], share_by_r=[], source="", standing=""))
    # motion
    put("motion: walkers on cloud c", "marks as in c; ten walks of 90 steps", dots_walk, "solid as mathematics (the "
        "steady "
        "spread is the cloud, and nothing flows); a way of showing: no walk is a thing's path",
        "tremble the dots; run the film backward and it looks the same; no arrows", color="gravity",
        walks=[R(tr[:, k], 2) for k in range(10)])
    put("motion: a passing wave of gravity", "stretch, alike at every depth", c01, solid,
        "our metres swing at every hidden place alike and at one moment: the whole cloud keeps time; nothing moves in "
        "the "
        "hidden ways", swing_by_depth=[1, 1, 1, 1])
    put("motion: gravity close up", "r in l; pull over the far pull, without the loose waves' 4/3", back_home,
        solid + "; the plane alone: one arrangement", "stronger by the chance of coming home, never weaker",
        r=[.05, .1, .3, 1, 3, 10], chance_of_return=R([back_home(line("sheet"), q) for q in (.05, .1, .3, 1, 3, 10)], 4))
    out = dict(item=972, note="Every shape here is one arrangement, held fixed for the sum. Shares are of gravity's "
                              "held "
               "wave; that a share is a chance asks that gravity comes in quanta, an open premise.",
               scales="Depth in l (an example 0.667 nm; at most 10.607 um), walls in their own reach, both by light's "
                      "count "
               "(a straight line is light's path). By a ruler y = l ln(1 + z/l). Our plane is 6e9 to 3e15 times thinner "
               "than l: a line, and beside it an inset in its own thickness.", items=items)
    s = json.dumps(out, separators=(",", ":"), ensure_ascii=True)
    with open(path, "w", encoding="ascii") as f:
        f.write(s)
    return len(s), len(items)


def c19(bad=False):
    """the table's rows stand in the register, its laws in the two lists; the drawing's file has a name, a unit, a source
    line and a standing for each item and weighs under 300 KB"""
    reg = open(D68 + "WARPTHEOREM.md", encoding="utf8").read().split("## The register as it stands (item 331)")[1]
    names = set(re.findall(r"^\| \w \| ([A-Z][\w']*) ", reg, re.M))
    ids = {r[0] for f in ("STANDS.tsv", "DROPPED.tsv") for r in csv.reader(open(D68 + f.replace(".tsv", "-971.tsv"),
        encoding="utf8"),
                                                                           delimiter="\t")}
    T = list(csv.DictReader(open(D68 + "CLOUD-972.tsv", encoding="utf8"), delimiter="\t", quoting=csv.QUOTE_NONE))
    rows = [w for r in T for w in r["rows"].replace(",", " ").split() if w != "-"] + (["ZZ9"] if bad else [])
    laws = [w for r in T for w in re.findall(r"L\d{3}", " ".join(v or "" for v in r.values()))]
    miss = sorted(set(rows) - names) + sorted(set(laws) - ids)
    J = json.load(open(HERE + "cloud_972.json", encoding="ascii"))
    ok = all(i[k] for i in J["items"] for k in ("name", "unit", "source", "standing", "says"))
    size = os.path.getsize(HERE + "cloud_972.json")
    return not miss and ok and size < 300000 and len(rows) > 10, dict(rows=len(set(rows)), laws=len(set(laws)),
        miss=miss,
                                                                      items=len(J["items"]), bytes=size)


CHECKS = [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12, c13, c14, c15, c16, c17, c18, c19]


def show(x):
    if isinstance(x, dict):
        return "{" + ", ".join("%s: %s" % (k, show(v)) for k, v in x.items()) + "}"
    if isinstance(x, (list, tuple, np.ndarray)):
        return "(" + "; ".join(show(v) for v in x) + ")"
    return "%.4g" % x if isinstance(x, (float, np.floating)) else str(x)


def lint(path):
    bad, L = 0, open(path, encoding="utf8").read().split("\n")
    for i, l in enumerate(L, 1):
        if len(l) > 121 and not l.startswith("|"):
            print("line %d: %d" % (i, len(l)))
            bad += 1
        if re.search(r"(?i)brought near|moved from afar|the dial\b|\bdevice\b|bulk (is )?(at rest|still|static|quiet"
                     r"|motionless)", l):
            print("word, line %d: %s" % (i, l[:90]))
            bad += 1
    m = re.search(r"\*\*For M, in plain words\.?\*\*(.*)", "\n".join(L), re.S)
    n = len(m.group(1).split()) if m else 999
    body = sum(not l.startswith("|") for l in L if l)
    print("%d lines, %d beside tables, %d words for M, %d faults" % (len(L) - (L[-1] == ""), body, n, bad))
    return bad == 0 and n <= 150 and body <= 110


def quotes(path):
    """every quoted old text stands once in the page it names"""
    ok = True
    for page, cell in re.findall(r"\| \*\*In `([^`]+)`:\*\* \| (.*?) \|\n", open(path, encoding="utf8").read()):
        t = " ".join(open(D68 + page, encoding="utf8").read().split()) if os.path.exists(D68 + page) else ""
        for old, _ in re.findall(r"«(.*?)» → «(.*?)»", cell):
            n = t.count(old)
            print("%-28s %2d  %s" % (page, n, old[:70]))
            ok &= n == 1
    return ok


def lean(path):
    exe, src, here = "/root/sci/bin/lean/lean", open(path, encoding="utf8").read(), os.path.dirname(
        os.path.abspath(path))

    def run(t):
        f = tempfile.NamedTemporaryFile("w", suffix=".lean", delete=False, dir=here, encoding="utf8")
        f.write(t)
        f.close()
        r = subprocess.run([exe, f.name], capture_output=True, text=True, timeout=55)
        os.unlink(f.name)
        return r
    good = run(src)
    print("file:", "accepted" if good.returncode == 0 and "sorry" not in src else good.stdout + good.stderr)
    bad = re.findall(r"^--BAD (.*)$", src.replace("\n--+ ", " "), re.M)
    base = src.split("/- broken copies")[0]
    ref = sum(run(base + "\n" + b + "\n").returncode != 0 for b in bad)
    print("theorems: %d; broken copies refused: %d of %d" % (len(re.findall(r"^theorem ", base, re.M)), ref, len(bad)))
    return good.returncode == 0 and ref == len(bad)


def main():
    a = sys.argv[1:] or ["--selftest"]
    if a[0] == "--words":
        for f in CHECKS:
            print(f.__name__, show(f()[1]))
        return 0
    if a[0] == "--data":
        print("cloud_972.json: %d bytes, %d items" % data())
        return 0
    if a[0] in ("--lint", "--quotes", "--lean"):
        return 0 if {"--lint": lint, "--quotes": quotes, "--lean": lean}[a[0]](a[1]) else 1
    n, t0 = 0, time.time()
    for f in CHECKS:
        if a[0] == "--mutants":
            try:
                got = not f(True)[0]
            except (ValueError, FloatingPointError, ZeroDivisionError):
                got = True
            print("broken copy of %s %s" % (f.__name__, "caught" if got else "MISSED"))
        else:
            got = bool(f()[0])
            print(("ok   " if got else "FAIL ") + f.__name__ + "  " + " ".join(f.__doc__.split())[:150])
        n += got
    print("%s: %d of %d, %.0f s" % (a[0][2:], n, len(CHECKS), time.time() - t0))
    return 0 if n == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
