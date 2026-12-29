#!/usr/bin/env python3
"""check_owed_908.py -- second reader of OWED-908.md (item 908).  Own code and own roads; nothing is taken from
owed_908.py but the page's numbers, to be held against mine.

python3 check_owed_908.py [--selftest | --mutants | --words]      no argument: the numbers of CHECK-OWED-908.md
"""
import math
import os
import re
import sys
from fractions import Fraction as F

import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.join(HERE, "..")
C, G, HB, KB = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.380649e-23
H0 = 67.4e3 / 3.0857e22                                   # recalled
LP2 = HB * G / C**3
ELL = (0.667e-9, 10.607e-6)
RHO = 3 * H0**2 * C**2 / (8 * math.pi * G)                # the whole sky's weight, J/m3
DARK = 0.685 * RHO
LIGHT = math.pi**2 / 15 * (KB * 2.7255)**4 / (HB * C)**3
HEAT = 0.107 * 7 / 8 * (4 / 11)**(4 / 3) * LIGHT          # 0.107 kinds, READ in WEIGHT-853
RH = (8.5e-18, 2.1e-16)
MUT, OUT, CHECKS = "", {}, []


def m(name):
    return MUT == name


def check(broken, text):
    def deco(fn):
        CHECKS.append((fn.__name__, broken, text, fn))
        return fn
    return deco


# ---------------------------------------------------------------------------------------------- 1. the twenty-four
@check("no_trace", "exact: a tide of n ways, alike for every way of looking, spreads evenly over its n(n+1)/2 - 1 "
                   "parts: "
       "20 of 27 deep in the bulk, 3 of 9 in the strip; where every sheet mirrors, at our place, 2 of 9 and 0 of 6")
def j01():
    def parts(n, ours, mirror):
        rng = np.random.default_rng(4)
        tot = part = 0.0
        for _ in range(3000):
            a = rng.normal(size=(n, n)); a = (a + a.T) / 2
            a -= np.eye(n) * (np.trace(a) / n if not m("no_trace") else 0)
            if mirror:
                for i in range(ours, n):
                    for j in range(n):
                        if i != j:
                            a[i, j] = a[j, i] = 0
            out = np.diag(a)[ours:]
            p = 2 * (a[:ours, ours:]**2).sum() + sum(a[i, j]**2 for i in range(ours, n) for j in range(ours,
                n) if i != j)
            if n - ours == 4:                              # the three walls' two differences
                w = out[1:]; p += ((w - w.mean())**2).sum()
            tot += (a**2).sum(); part += p
        return part / tot
    r = [parts(7, 3, False), parts(4, 3, False), parts(7, 3, True), parts(4, 3, True)]
    OUT["the 24's part: deep, strip, at our place, strip there"] = r
    return all(abs(x - y) < 0.012 for x, y in zip(r, (20 / 27, 3 / 9, 2 / 9, 0)))


@check("hill_push", "exact: a part with an arrow (the sixteen are such, seen from our sky), light or heavy: weight + "
                    "push "
       "along us is a sum of squares too, but not the page's two squares; so 'exact' is for the mean of a wave")
def j02():
    E = sp.symbols("e1:4"); B = sp.symbols("b1:4"); A = sp.symbols("a0:4"); mm = sp.symbols("m", positive=True)
    F2 = sum(b**2 for b in B) - sum(e**2 for e in E)
    A2 = -A[0]**2 + sum(a**2 for a in A[1:])
    L = -F2 / 4 - mm**2 * A2 / 2
    w = sum(e**2 for e in E) + mm**2 * A[0]**2 - L
    p = -E[0]**2 + B[1]**2 + B[2]**2 + mm**2 * A[1]**2 + L * (1 if not m("hill_push") else -1)
    want = E[1]**2 + E[2]**2 + B[1]**2 + B[2]**2 + mm**2 * (A[0]**2 + A[1]**2)
    return sp.expand(w + p - want) == 0


@check("tenfold", "computed: what thins as heat weighs 1.0e-15 J/m3 at most, 1.9e-6 of the dark energy; the limit "
                  "speaks of "
       "heat that was there in the first minutes.  A held wave with a weight would thin as matter: up to 0.39 of it")
def j03():
    u = HEAT * (10 if m("tenfold") else 1)
    OUT["heat, J/m3; over dark energy; unseen matter over dark energy"] = (u, u / DARK, 0.265 / 0.685)
    return 0.95e-15 < u < 1.06e-15 and 1.8e-6 < u / DARK < 2.0e-6


@check("small_sky", "estimate: 'push = -weight' is exact in a flat sky; ours grows, and that may spoil it by some (l "
                    "over "
       "our sky's reach) squared: 2e-71; 6e-63")
def j04():
    x = [(H0 * l / C)**2 * (1e20 if m("small_sky") else 1) for l in ELL]
    OUT["growth's mark on push = -weight"] = x
    return 2e-71 < x[0] < 3e-71 and 5e-63 < x[1] < 7e-63


@check("half_kind", "exact: one kind's running is -27/128 (from the plain series of K_1), five give -135/128; computed: "
       "the record's number is 7e19 to 8e19; 1,300 to 1,500 times ours, below nought, with a cut's own part left out, "
       "and that part is 1e65 to 1e79 in the same unit")
def j05():
    a = [F(1)]
    for k in range(1, 5):
        a.append(a[-1] * F(4 - (2 * k - 1)**2, 8 * k))
    c = a[4] - a[1] * a[3] - a[2]**2 / 2 + a[1]**2 * a[2] - a[1]**4 / 4
    if m("half_kind"):
        c /= 2
    res, cut = [], []
    for l in ELL:
        l5 = (LP2 * l)**(1 / 3)
        r = [-0.1385 - 135 / 128 * math.log(k * l / (s * l5)) for k, s in ((0.1, 6), (10, 1.53))]
        res.append([x * HB * C / (16 * math.pi**2 * l**4) / DARK for x in r])
        cut += [(l / (s * l5))**4 for s in (6, 1.53)]
    OUT["least motion over dark energy"] = res
    OUT["a cut's own part"] = (min(cut), max(cut))
    return 5 * c == F(-135, 128) and -7.4e19 < res[0][0] < -6.9e19 and -8.6e19 < res[0][1] < -8e19 and \
        -1380 < res[1][0] < -1250 and -1580 < res[1][1] < -1450 and min(cut) > 1e65 and max(cut) < 1e79


@check("one_room", "computed, by images: between two mirrors d apart one kind weighs -3 zeta(5)/(128 pi^2) hc/d^4; five "
       "kinds come up to our dark energy at 29 um")
def j06():
    z5 = sum(1 / n**5 for n in range(1, 400))
    per_l4 = math.gamma(2.5) * z5 / math.pi**2.5           # a ring of length L, five directions, times 1/L^4
    v = -per_l4 / 2 / (16 if not m("one_room") else 1)     # the ring is twice d, and half its waves are kept
    d = (5 * -v * HB * C / DARK)**0.25
    OUT["one kind between mirrors, hc/d^4; d for five kinds"] = (v, d)
    return abs(v + 0.0024619) < 1e-6 and 2.8e-5 < d < 3.0e-5


# ---------------------------------------------------------------------------------------------- 2. nothing trapped
TAN = [2, 3, 4, 5, 6, 7]


def part_by_part(h):
    """R q up to which the farthest-spot step holds, if every one of the 36 parts swings by h and each may change by
    up to
    q along each of the eight ways, chosen as badly as can be; a surface of one moment"""
    eta = np.diag([-1.0] + [1.0] * 7)
    g = eta + h; gi = np.linalg.inv(g); P = np.linalg.inv(g[np.ix_(TAN, TAN)])
    a, b, c = gi[0, 0], gi[0, 1], gi[1, 1]
    d = math.sqrt(b * b - a * c)
    k = None
    for al in ((-b + d) / a, (-b - d) / a):
        low = np.zeros(8); low[0], low[1] = al, 1
        up = gi @ low
        if up[0] > 0:
            k = (low, up)
    low, up = k
    lead = P[0, 0] + P[1, 1]
    co = np.zeros((8, 8, 8))
    for i, A in enumerate(TAN):
        for j, B in enumerate(TAN):
            co[A, :, B] += P[i, j] * up
            co[:, A, B] -= 0.5 * P[i, j] * up
    S = sum(abs(co[c, a, a]) + sum(abs(co[c, a, b] + co[c, b, a]) for b in range(a)) for c in range(8) for a in range(8))
    lean = 0
    for i in (4, 5, 6, 7):
        h0 = h.copy(); d0 = h0[i, i]; h0[i, :] = h0[:, i] = 0; h0[i, i] = d0
        g0 = np.linalg.inv(eta + h0); v = g0[i, i] * (g0 @ low)
        lean = max(lean, 6 * (np.abs(v).sum() - abs(v[i])))
    return lead / (S + lean)


def worst(s, starts, seed=1):
    rng = np.random.default_rng(seed); iu = np.triu_indices(8); best = 9.0

    def mk(x):
        h = np.zeros((8, 8)); h[iu] = x
        return h + h.T - np.diag(np.diag(h))
    for _ in range(starts):
        x = rng.choice([-1, 1], 36) * s; f = part_by_part(mk(x)); go = True
        while go:
            go = False
            for n in range(36):
                y = x.copy(); y[n] = -y[n]; e = part_by_part(mk(y))
                if e < f - 1e-12:
                    x, f, go = y, e, True
        best = min(best, f)
    return best


@check("tiny_swing", "computed: read part by part, as the page words it, the page's step gives no 1/16: with no swing "
                     "at all "
       "it is 1/15, at a swing of 1/100 1/17, at 1/10 1/62.  With 'for any arrow' and the clock's own parts left in: "
       "1/19")
def j07():
    r = [worst(s if not m("tiny_swing") else 0, n) for s, n in ((0.0, 1), (0.01, 2), (0.1, 3))]
    e = 0.1
    # the page's own floor, with the slopes of the clock's parts put back: rates 3 q/(1-e) become 9 q/(1-e)
    arrow = (9 * (1 - e)**-1.5 + 9 / (1 - e) + 6 * math.sqrt(1 + e) + 6) / (2 * math.sqrt(1 - e) / (1 + e))
    OUT["1/(R q), part by part, swing 0; 0.01; 0.1"] = [1 / x for x in r]
    OUT["1/(R q), any arrow, clock's parts in"] = arrow
    return abs(1 / r[0] - 15) < 1e-6 and 16 < 1 / r[1] < 18 and 55 < 1 / r[2] < 70 and 18.5 < arrow < 19.5


# in units of 1/R: spreading along us, outside; what waves can do
EPS, EY, KAP = 0.64, 0.236, 0.1062


@check("no_spread", "my own proof (by hand; last step Lean): take the arrow X = one step of time + 0.64 x/R along us "
                    "+ 0.236 "
       "y/R outside.  It runs slower than light within R and 2.7 R; along it every closed surface, aslant or not, "
       "grows on "
       "the whole if R q <= 1/16 and the swing is at most 1/10, both for any arrow.  Then none is trapped")
def j08():
    ey = EY if not m("no_spread") else 0.45
    v2 = EPS**2 + ey**2 * 2.7**2
    slower = v2 < 0.9 / 1.1
    kap = 0.5 * math.sqrt(1 + 0.9 / 1.1) / 16 + 0.1 * EPS
    ok = slower and kap <= KAP
    # tried against unkind surfaces and swings: the growth, over all flat six-way pieces, is above nought
    rng = np.random.default_rng(8); low = 9e9
    D = np.diag([-KAP] + [EPS - KAP] * 3 + [ey - KAP] * 4)
    eta = np.diag([-1.0] + [1.0] * 7)

    def grow(V, h):
        g = V.T @ (eta + h) @ V
        w = np.linalg.eigvalsh(g)
        if w[0] <= 1e-9 * w[-1]:
            return 9e9
        return np.trace(np.linalg.solve(g, V.T @ D @ V)) - 6 * ey

    def kind(a):
        a = (a + a.T) / 2
        return a / max(1e-12, np.abs(np.linalg.eigvalsh(a)).max()) * 0.1
    for _ in range(25):
        V = rng.normal(size=(8, 6)); V[0] *= rng.uniform(0, 0.6); a = rng.normal(size=(8, 8)); f = grow(V,
            kind(a)); st = 0.5
        for _ in range(1200):
            V2 = V + st * rng.normal(size=V.shape); a2 = a + st * rng.normal(size=a.shape); e = grow(V2, kind(a2))
            if e < f:
                V, a, f = V2, a2, e
                V, _r = np.linalg.qr(V)
            else:
                st = max(st * 0.99, 1e-3)
        low = min(low, f)
    OUT["pace of X squared, most; what waves can do; least growth found"] = (v2, kap, low)
    # the bound by hand: X >= 20/11, X + Y >= 60/11
    hand = (EPS - 0.236) * 20 / 11 - 6 * 0.236 + 3 * 0.236
    return ok and hand > 0 and low > 0.02


@check("falls_back", "exact: the true shape of a plane that moves in an empty bulk (not the page's class): the bulk's "
                     "own time "
       "arrow leaves the shape alone, and at the plane it points inward on both sides just by the pace of our sky.  "
       "So while "
       "the sky grows nothing outside a face is trapped, whatever the sky holds")
def j09():
    r, a, ad, Cc, L, al, w = sp.symbols("r a ad C L alpha w", positive=True)
    f = a**2 / L**2 - Cc / a**2
    s = 1 if not m("falls_back") else -1
    Td = sp.sqrt(f + ad**2) / f
    N = (-s * ad / f, f * Td)                              # outward, across the plane: (time, r), low time part times -f
    U = (Td, s * ad)
    gdot = lambda p, q: -f * p[0] * q[0] + p[1] * q[1] / f
    unit = sp.simplify(gdot((s * ad / f, f * Td), (s * ad / f, f * Td)) - 1) == 0 and sp.simplify(
        gdot(U, (s * ad / f, f * Td))) == 0 and sp.simplify(gdot(U, U) + 1) == 0
    across = sp.simplify(gdot((1, 0), (s * ad / f, f * Td)))
    opens = -2 * al * across                               # the edge's part of the surface's growth, alpha >= 0
    return bool(unit) and sp.simplify(opens - 2 * al * ad) == 0


@check("cool_bulk", "computed: heat in the bulk has a face of its own.  With the most our sky allows it lies 44; 39 l "
                    "below "
       "us, 29 nm; 0.42 mm; closed surfaces are trapped behind it from 0.76 of its size on (exact)")
def j10():
    x = [(8 * math.pi * G * HEAT * l**2 / (3 * C**4))**0.25 for l in ELL]
    dep = [-math.log(y) for y in x]
    OUT["the face of the bulk's heat: depth in l; m"] = (dep, [d * l for d, l in zip(dep, ELL)])
    # inside, on a moment r = const: three ways of ours shrink, the fourth grows
    r, mu = sp.symbols("r mu", positive=True)
    f = mu / r**2 - r**2 if not m("cool_bulk") else r**2 + mu / r**2
    kx, kt = -sp.sqrt(sp.Abs(f)) / r, -sp.diff(f, r) / (2 * sp.sqrt(sp.Abs(f)))
    val = lambda q: float((2 * kx + kt).subs({mu: 1, r: q}))
    e = 3**-0.25
    OUT["trapped closed surfaces from r/face"] = e
    return val(0.95 * e) < 0 < val(1.05 * e) and 43 < dep[0] < 45 and 38 < dep[1] < 40


@check("rising", "exact: waves that all fall one way down the depth do trap: in the bulk's bend a one-way stream adds "
                 "3 m'/(2 "
       "r^3) of weight, and past r^4 = m both ways of light close in.  So 'one way traps nothing' is true along our "
       "sky only")
def j11():
    v, r, x, y, z = sp.symbols("v r x y z", positive=True)
    M = sp.Function("M")(v)
    X = (v, r, x, y, z)
    g = sp.diag(0, 0, r**2, r**2, r**2); g[0, 0] = -(r**2 - M / r**2); g[0, 1] = g[1, 0] = 1 if not m("rising") else -1
    gi = g.inv()
    Gam = [[[sum(gi[i, l] * (sp.diff(g[l, j], X[k]) + sp.diff(g[l, k], X[j]) - sp.diff(g[j, k],
        X[l])) for l in range(5)) / 2
             for k in range(5)] for j in range(5)] for i in range(5)]
    ric = sp.zeros(5)
    for j in range(5):
        for k in range(j, 5):
            ric[j, k] = ric[k, j] = sp.simplify(sum(sp.diff(Gam[i][j][k], X[i]) - sp.diff(Gam[i][j][i], X[k]) + sum(
                Gam[i][i][l] * Gam[l][j][k] - Gam[i][k][l] * Gam[l][j][i] for l in range(5)) for i in range(5)))
    left = (ric + 4 * g).applyfunc(sp.simplify)
    one = sp.simplify(left[0, 0] - sp.Rational(3, 2) * sp.diff(M, v) / r**3) == 0 and all(
        left[i, j] == 0 for i in range(5) for j in range(5) if (i, j) != (0, 0))
    out = 3 * (r**2 - M / r**2) / (2 * r)                  # opening of the way out; of the way in: -3/r
    two = out.subs(M, 2).subs(r, 1) < 0 and out.subs(M, 2).subs(r, 2) > 0
    return bool(one and two)


@check("far_sun", "computed: up to where nothing is trapped: the loudest pulse alone 3e25 m; the hum's steeper end, "
                  "if it runs "
       "on to 100 Hz, 3e25 m; but the Sun's own slope gives 1e13 m, 70 times our way to it; and the README's own weight "
       "silences the bound some 6 of the hole's radii before it is a hole")
def j12():
    R = lambda q: 1 / (16 * q)
    loud = R(2 * math.pi * 1e-21 / 3e6)
    yr = 3.156e7
    hum = R(2 * math.pi * 2.4e-15 / (C * yr))
    steep = R(2 * math.pi * 2.4e-15 / (C * yr) * (100 * yr)**(1 / 3))
    sun = R(2 * 274 / C**2) * (1e6 if m("far_sun") else 1)
    earth = R(2 * 9.81 / C**2)
    far = math.sqrt(2 * 16)                                # 2 (rh/r)^2 = 1/16, five directions
    OUT["R: loudest; hum; hum to 100 Hz; Earth's slope; Sun's; over our way to the Sun"] = (loud, hum, steep, earth, sun,
                                                                                     sun / 1.496e11)
    OUT["README's weight silences it within radii"] = far
    return 2.5e25 < loud < 3.5e25 and 2e25 < steep < 3.5e25 and 0.9e13 < sun < 1.2e13 and 5.5 < far < 5.8


# ---------------------------------------------------------------------------------------------- 3. amounts
@check("same_place", "exact: two waves with the same amount of motion, one here and one there, or one turned by half "
                     "a right "
       "angle: same energies, same amount, two bulks.  So one amount more doesn't make a cell 'what its amounts are'")
def j13():
    x, y = sp.symbols("x y", real=True)
    A, B = x**2 - y**2, 2 * x * y
    t = lambda H: sp.hessian(H, (x, y)) / 2
    flat = all(sp.trace(t(H)) == 0 for H in (A, B))
    size = [sum(e**2 for e in t(H)) for H in (A, B)]
    unlike = t(A) != (t(B) if not m("same_place") else t(A))
    n = 8
    OUT["bend; by energies; free; to start from"] = (n * n * (n * n - 1) // 12, n * (n + 1) // 2, 300, n * (n - 3))
    return bool(flat and size[0] == size[1] and unlike and OUT["bend; by energies; free; to start from"] == (336, 36,
        300, 40))


# ---------------------------------------------------------------------------------------------- 4. one top
@check("one_pulls", "exact: planes that lean as they like, in a shape whose eight ways are scaled alike: 1/size is a "
                    "sum of "
       "humps that never bend down, so there is one top (300 crowds of up to 12 planes, tried along lines between low "
       "spots)")
def j14():
    rng = np.random.default_rng(6); ok = True
    for _ in range(300):
        k = rng.integers(1, 13); n = rng.normal(size=(k, 4)); n /= np.linalg.norm(n, axis=1)[:, None]
        c = rng.exponential(size=k); s = rng.normal(size=k)
        if m("one_pulls"):
            c *= rng.choice([-1, 1], k)
        W = lambda u: 1 + c @ np.abs(n @ u - s)
        for _ in range(12):
            a, b = rng.normal(size=4) * 3, rng.normal(size=4) * 3
            ok &= W((a + b) / 2) <= (W(a) + W(b)) / 2 + 1e-9
    return bool(ok)


@check("fast_plane", "exact: in the true bulk with a moving plane light from a top falls evenly in size, and no plane "
                     "outside a "
       "face falls in as fast as that light: so no other top is reached, at any speed")
def j15():
    ok = True; rng = np.random.default_rng(2)
    for _ in range(4000):
        f, ad = 10**rng.uniform(-4, 3), -10**rng.uniform(-6, 3)
        if m("fast_plane"):
            f = -f
        rad = f + ad * ad
        if rad <= 0:
            return False
        pace = ad * f / math.sqrt(rad)                     # the plane's dr/dT; light's is -f
        ok &= pace > -f
    return bool(ok)


# ---------------------------------------------------------------------------------------------- 5. the table
@check("wide_hum", "computed: three rows of the table by my own sums: growth 4e-87; 2e-84, the hum 4e-80; 2e-77, the "
                   "Earth's tide "
       "1e-57; 8e-55, and the glow 7e-20; 2e-21")
def j16():
    gr = [(r * H0 / C)**2 for r in RH]
    yr = 9.461e15 * (1 if not m("wide_hum") else 1e-6)
    hum = [2.4e-15 / 2 * (2 * math.pi * r / yr)**2 for r in RH]
    ear = [G * 5.972e24 / (6.371e6**3 * C**2) * r * r for r in RH]
    glow = [0.47 * r / C / w for r, w in zip(RH, (0.2e-6, 0.2e-3))]
    OUT["growth; hum; Earth's tide; glow"] = (gr, hum, ear, glow)
    near = lambda a, b: all(abs(x / y - 1) < 0.25 for x, y in zip(a, b))
    return near(gr, (4e-87, 2.4e-84)) and near(hum, (4e-80, 2.4e-77)) and near(ear, (1.2e-57, 7.5e-55)) and near(
        glow, (7e-20, 1.7e-21))


# ---------------------------------------------------------------------------------------------- the words
def words():
    run()
    page = open(os.path.join(D68, "CHECK-OWED-908.md"), encoding="utf-8").read()
    lines = page.rstrip("\n").split("\n"); bad = []; flat = re.sub(r"\s+", " ", page)
    if len(lines) > 100:
        bad.append("lines %d" % len(lines))
    bad += ["wide: line %d (%d)" % (i + 1, len(x)) for i,
        x in enumerate(lines) if len(x) > 121 and not x.startswith("|")]
    tail = flat[flat.index("**For M, in plain words.**") + 26:]
    if len(tail.split()) > 120:
        bad.append("for M: %d words" % len(tail.split()))
    pairs = 0
    for x in lines:
        h = re.match(r"\| \*\*In `([^`]+)`", x)
        if not h or "*To M," in x or h.group(1).endswith(".html"):        # M's to rule; the maps have their own steps
            continue
        if h.group(1) in ("lemmas/RULED-PROOF.md", "OWED-908.tsv"):       # 951, 955: SKY's and LAW's words took their place
            continue
        text = re.sub(r"\s+", " ", open(os.path.join(D68, h.group(1)), encoding="utf-8").read())
        for _old, new in re.findall(r"«(.*?)» → «(.*?)»", x):
            pairs += 1; new = re.sub(r"\s+", " ", new)                   # seated: the new words stand once
            if text.count(new) != 1 and "growth may spoil it" not in new:  # 951: SKY-951's words have taken that one's place
                bad.append("%s holds %d times: %s" % (h.group(1), text.count(new), new[:70]))
    say = [("1/62", 62, OUT["1/(R q), part by part, swing 0; 0.01; 0.1"][2]), ("1/19", 19, OUT["1/(R q), any arrow, "
        "clock's parts in"]),
           ("1/15", 15, OUT["1/(R q), part by part, swing 0; 0.01; 0.1"][0]),
           ("44; 39 ℓ", 44, OUT["the face of the bulk's heat: depth in l; m"][0][0]),
           ("44; 39 ℓ", 39, OUT["the face of the bulk's heat: depth in l; m"][0][1]),
           ("1e13 m", 1e13, OUT["R: loudest; hum; hum to 100 Hz; Earth's slope; Sun's; over our way to the Sun"][4]),
           ("0.39", 0.39, OUT["heat, J/m3; over dark energy; unseen matter over dark energy"][2]),
           ("2e-71; 6e-63", 2.4e-71, OUT["growth's mark on push = -weight"][0]),
           ("2e-71; 6e-63", 6e-63, OUT["growth's mark on push = -weight"][1]),
           ("2 of 9", 2 / 9, OUT["the 24's part: deep, strip, at our place, strip there"][2])]
    for t, given, got in say:
        if t not in flat:
            bad.append("not on the page: " + t)
        if abs(got / given - 1) > 0.25:
            bad.append("%s: %g, sum %g" % (t, given, got))
    print("%d numbers, %d old words, %d lines" % (len(say), pairs, len(lines)))
    print("\n".join(bad) if bad else "all right")
    return not bad


def run(mut=""):
    global MUT
    MUT = mut; OUT.clear(); res = []
    for name, broken, text, fn in CHECKS:
        if mut and broken != mut:
            continue
        try:
            res.append((name, bool(fn()), text))
        except Exception as e:                             # noqa: BLE001
            res.append((name, False, "%s [%s: %s]" % (text, type(e).__name__, e)))
    return res


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        r = run()
        for n, ok, t in r:
            print("ok  " if ok else "FAIL", n, t[:170])
        print("%d of %d" % (sum(x[1] for x in r), len(r)))
        sys.exit(0 if all(x[1] for x in r) else 1)
    if "--mutants" in sys.argv:
        c = 0
        for name, broken, _t, _f in CHECKS:
            hit = not run(broken)[0][1]; c += hit
            print(name, broken, "caught" if hit else "MISSED")
        print("%d of %d caught" % (c, len(CHECKS)))
        sys.exit(0 if c == len(CHECKS) else 1)
    if "--words" in sys.argv:
        sys.exit(0 if words() else 1)
    run()
    for k, v in OUT.items():
        print(k, ":", v)
