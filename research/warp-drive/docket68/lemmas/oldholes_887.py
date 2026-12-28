#!/usr/bin/env python3
"""oldholes_887.py -- item 887: primordial black holes in our own bulk (OLDHOLES-887.md, OLDHOLES-887.tsv)

What an old small hole is on a plane with a depth, whether it can be the dark matter and what that says of l, what lines
do to it, what it can do with the count, and whether it can be a door.  Own code; nothing of the record is imported.
Labels: exact        p4 (law), p7 (ratio), p11 (books), p14 (slopes)
        computed     p1, p2, p3, p7, p9, p10, p12, p13
        estimate     p6 (the plane's own part, the bend 0.42: READ, own_part_823.py), p15, p16
READ in the record: masses of our poles 51,700; 410 TeV (778); the plane's own part 15 Planck lengths, the bend 0.42 r/l
        (684, 823); the common hole's heat 806; 6.4 TeV and 4.76 pushes (730);
        the count's limit 1.6e-13 of gravity (866);
        the half 0.7 or 16.9 units (882); lensing's top 1e22 to 1e23 g (854)
recalled: the X-ray sky (Gruber's fit); the hot rule stops at 132 GeV; the Sun's heart
Closed here: how a partner or a share is told apart; coupled sides; reading at n; quiet light.
Run: --selftest, --mutants (each check with one thing broken must fail), --tsv (writes the table)
"""
import math
import os
import sys
import time

import numpy as np

G, C, HB, KB, EV = 6.67430e-11, 299792458.0, 1.054571817e-34, 1.380649e-23, 1.602176634e-19
GEV, YR, PC = 1e9 * EV, 3.15576e7, 3.0856775814913673e16
GKG = GEV / C**2
HC = HB * C / GEV                                                                       # GeV m
LP, PI, ALPHA = math.sqrt(HB * G / C**3), math.pi, 1 / 137.035999
MPL = math.sqrt(HB * C**5 / G) / GEV                                                     # 1.22e19 GeV
ELL = (0.667e-9, 10.607e-6)
README = (8.5e-18, 2.1e-16)                                                              # the README's hole (834)
POLE = (51700e3, 410e3)                                                                  # GeV (778)
AGE = 13.8e9 * YR
SUN, AU = 1.98841e30, 1.495978707e11
RHO_LOC = 0.4 * GKG * 1e6                                                                # kg/m^3
RHOC = 3 * (67.4e3 / (1e6 * PC)) ** 2 / (8 * PI * G)
RDM = 0.264 * RHOC
NGAM, S0 = 4.107e8, 2.891e9                                                              # per m^3, today
RSKY = 4.40e26
ROWS = []


def near(x, y, tol):
    return abs(x - y) <= tol * max(abs(x), abs(y), 1e-300)


def pair(f):
    return tuple(f(e) for e in ELL)


# ------------------------------------------------------------------------------------------------- the glow, solved
def grey(n, waves, w, far=40.0, h=0.01):
    """the share of each wave that a hole's hill lets by.  Shape 1 - 1/r^n: n = 2 our small hole, n = 1 a plain one.
    kinds: 0 plain, h matter, 1 light on the plane; B plain, F matter in the bulk.  Numerov, matched to free waves"""
    xs = -30.0 / n
    cnt = int((far - xs) / h)
    x = np.linspace(xs, far, cnt + 1)
    h = x[1] - x[0]
    y = np.where(x < 1.5, (x - 1) * n + (0 if n == 1 else math.log(2)), np.log(np.maximum(x - 1, 0.2)))
    for _ in range(300):
        e = np.exp(y)
        r = 1 + e
        s = r + y if n == 1 else r + 0.5 * (y - np.log(r + 1))
        f = -np.expm1(-n * np.log1p(e))
        d = np.clip(-(s - x) * f / e, -1, 1)
        y = y + d
        if np.max(np.abs(d)) < 1e-12:
            break
    e = np.exp(y)
    r = 1 + e
    f = -np.expm1(-n * np.log1p(e))
    fp, q = n * r ** (-n - 1.0), np.sqrt(f)
    hill, order = [], []
    for k, m in waves:
        if k == "0":
            hill.append(f * (m * (m + 1) / r**2 + fp / r))
        elif k == "1":
            hill.append(f * m * (m + 1) / r**2)
        elif k == "h":
            hill.append((m * q / r) ** 2 - f * m * (fp / (2 * q) / r - q / r**2))
        elif k == "B":
            hill.append(f * ((m * (m + 2) + 0.75) / r**2 + 2.25 / r**4))
        else:
            u = m + 1.5
            hill.append((u * q / r) ** 2 - f * u * (fp / (2 * q) / r - q / r**2))
        order.append({"B": m + 1.0, "F": m + 2.0}.get(k, m + 0.5))
    hill, w = np.array(hill)[:, None, :], np.asarray(w)[None, :]
    c, one = h * h / 12, np.ones((len(waves), 1))
    a, b = np.exp(-1j * w * x[0]) * one, np.exp(-1j * w * x[1]) * one
    k1 = hill[:, :, 1] - w * w
    ua, ub, pb = a * (1 - c * (hill[:, :, 0] - w * w)), b * (1 - c * k1), a
    for i in range(2, cnt + 1):
        k2 = hill[:, :, i] - w * w
        ua, ub, k1, pb = ub, 2 * ub + 12 * c * k1 * b - ua, k2, b
        b = ub / (1 - c * k2)

    def free(z):
        nu = np.array(order)[:, None]
        t = np.ones_like(z, dtype=complex) * one
        s = t.copy()
        for j in range(1, 40):
            tn = t * (4 * nu * nu - (2 * j - 1) ** 2) / (j * 8 * z) * 1j
            t = np.where((np.abs(tn) < np.abs(t)) | (np.abs(tn) < 1e-300) | (j < nu + 1), tn, 0)
            s = s + t
        return np.exp(1j * z) * s
    h1, h2 = free(w * r[cnt - 1]), free(w * r[cnt])
    return 1 / np.abs((pb * h2 - b * h1) / (np.conj(h1) * h2 - np.conj(h2) * h1)) ** 2


W = np.linspace(0.02, 2.5, 125)
WAVES = [("0", m) for m in range(5)] + [("h", m) for m in range(1, 6)] + [("1", m) for m in range(1, 6)]
DEG = [2 * m + 1 for m in range(5)] + [2 * m for m in range(1, 6)] + [2 * m + 1 for m in range(1, 6)]
BULK = [("B", m) for m in range(5)] + [("F", m) for m in range(4)]
BDEG = [(m + 1) ** 2 for m in range(5)] + [2 * (m + 1) * (m + 2) for m in range(4)]
_S = {}


def lobes(n):
    """sum of degeneracy times share, by kind, on the grid W"""
    if n not in _S:
        wv, dg = (WAVES + BULK, DEG + BDEG) if n == 2 else (WAVES, DEG)
        g = grey(n, wv, W) if n == 2 else grey(n, wv, W, 150.0, 0.05)
        out = {}
        for (k, _), d, row in zip(wv, dg, g):
            out[k] = out.get(k, 0) + d * row
        _S[n] = out
    return _S[n]


def heat(n):
    return n / (4 * PI)


def glow(kind, n=2, mass=0.0, what="power"):
    """for one state of one kind, in hbar c^2/r^2 (power), c/r (number) or the answer to a lean (lean)
    mass: rest energy over the hole's heat; only waves above it go out (good to some tens of percent near one)"""
    t, s = heat(n), lobes(n)[kind]
    sg = -1 if kind in "hF" else 1
    x = W / t
    bath = 1 / (np.exp(x) - sg)
    y = {"power": W * s * bath, "number": s * bath, "lean": s * bath * (1 + sg * bath)}[what]
    lo = mass * t
    ww = np.linspace(max(lo, W[0]), W[-1], 800) if lo < W[-1] else None
    return 0.0 if ww is None else float(np.trapezoid(np.interp(ww, W, y), ww) / (2 * PI))


KINDS = [("light", "1", 2, 0, 0), ("neutrinos", "h", 6, 0, -1), ("electrons", "h", 4, 0.511e-3, -1),
         ("muons", "h", 4, 0.10566, -1), ("taus", "h", 4, 1.777, -1), ("gravity's waves, bulk", "B", 1.48, 0, 0)]
QUARK = [("u", "h", 12, 2e-3, 1 / 3), ("d", "h", 12, 5e-3, 1 / 3), ("s", "h", 12, 0.095, 1 / 3),
         ("c", "h", 12, 1.27, 1 / 3), ("b", "h", 12, 4.18, 1 / 3), ("t", "h", 12, 172.6, 1 / 3), ("gluons", "1", 16,
             0, 0)]
HEAVY = [("W", "1", 6, 80.4, 0), ("Z", "1", 3, 91.2, 0), ("Higgs", "0", 1, 125.0, 0)]
PION = [("pions", "0", 3, 0.138, 0)]
_P = {}


def out(t, n=2, what="power", free=None):
    """all kinds together at heat t (GeV); free: quarks free (default: above 0.155 GeV)"""
    free = t > 0.155 if free is None else free
    key = (round(math.log(t), 2), n, what, free)
    if key not in _P:
        u = math.exp(key[0])
        ks = KINDS + (QUARK + HEAVY if free else PION)
        tot = 0.0
        for name, k, g, m, q in ks:
            if n == 1 and k == "B":
                continue
            tot += g * (q * q if what == "lean" else 1) * glow(k, n, m / u, what)
        _P[key] = tot
    return _P[key]


def temp(r, ell):
    """heat in GeV"""
    return HC / (2 * PI * r) if r < 0.424 * ell else HC / (4 * PI * r)


def weight(r, ell):
    """kg, as felt on our plane: small law below 0.42 l, plain above"""
    return min(3 * PI * C**2 * r**2 / (8 * G * ell), C**2 * r / (2 * G))


def size(m, ell):
    return max(math.sqrt(8 * G * ell * m / (3 * PI)) / C, 2 * G * m / C**2)


def life(r, ell, lines=None, n_steps=400):
    """seconds of glow from radius r to nothing; lines: how many lines it holds at radius r (a function)"""
    u = np.linspace(math.log(r * 1e-4), math.log(r), n_steps)
    y = []
    for a in np.exp(u):
        t = temp(a, ell)
        n = 2 if a < 0.424 * ell else 1
        p = out(t, n)
        if lines:
            p += lines(a) * lane(t)
        dm = 3 * PI * C**2 * a / (4 * G * ell) if n == 2 else C**2 / (2 * G)
        y.append(dm * a**2 / (HB * p) * a)                                                 # dt = c^2 dM r^2/(p hbar c^2)
    return float(np.trapezoid(y, u))


def lane(t):
    """glow of one line, hbar c^2/r^2: one lane out for each kind of unit charge, matter and opposite (1/48 pi each)"""
    tot = 0.0
    for m, z in ((0.511e-3, 1), (0.10566, 1), (1.777, 1)):
        a = m / t
        v = np.linspace(a, a + 40, 2000)
        tot += z * float(np.trapezoid(v / (np.exp(np.minimum(v, 700)) + 1), v)) / (PI**2 / 12) / (48 * PI)
    return tot


def solve(f, lo, hi, want):
    for _ in range(80):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if f(mid) < want else (lo, mid)
    return lo


# ----------------------------------------------------------------------------------------------- the checks
def p1(mut=False):
    """the glow by my own solver, against known numbers and the README's hole"""
    a = [glow("0", 1), glow("h", 1), glow("1", 1)]
    known = [2.98e-4, 1.64e-4, 6.74e-5]                                                    # recalled, plain hole
    b = {k: glow(k) for k in "0h1BF"}
    e = [weight(r, x) * C**2 for r, x in zip(README, ELL)]
    pw = [out(temp(README[0], ELL[0])), out(temp(README[1], ELL[1]), free=True), out(temp(README[1], ELL[1]),
        free=False)]
    share = [p * HB * C**2 / r**2 / en * r / C for p, r, en in zip(pw, (README[0], README[1], README[1]),
                                                                   (e[0], e[1], e[1]))]
    t = [life(r, x) for r, x in zip(README, ELL)]
    if mut:
        share[0] *= 2
    ROWS.append(("README's hole: weight, kg; life, s", "%.0f; %.1f | %.0f; "
        "%.0f" % (e[0] / C**2, e[1] / C**2, *t), "computed"))
    return all(near(x, y, 0.02) for x, y in zip(a, known)) and near(share[0], 5.1e-29, 0.05) and \
        near(share[1], 3.6e-29, 0.12) and near(share[2], 1.2e-29, 0.12), \
        "plain hole a state %.2e, %.2e, %.2e (known 2.98e-4, 1.64e-4, 6.74e-5); ours, matter %.2e, light %.2e, plain " \
        "%.2e, a plain field of the bulk %.2e, a hand in the bulk %.2e; README's hole %.1e; %.1e, %.1e E a clock " \
        "(743: 5.1e-29; 3.6, 1.2e-29); its life %.0f s; %.1f h (795: 4.5 min; 3 h)" \
        % (*a, b["h"], b["1"], b["0"], b["B"], b["F"], *share, t[0], t[1] / 3600)


def p2(mut=False):
    """the least weight still here today, and the largest that is small"""
    rl = [solve(lambda r: life(r, x), 1e-15, 1e-11, AGE) for x in ELL]
    m = [weight(r, x) for r, x in zip(rl, ELL)]
    flat = solve(lambda k: life(2 * G * k / C**2, 1e-30), 1e9, 1e13, AGE * (100 if mut else 1))
    big = [0.424 * x for x in ELL]
    mb = [weight(r * 0.999, x) for r, x in zip(big, ELL)]
    ROWS.append(("least weight still here, g", "%.1e; %.1e (plain "
        "%.1e)" % (m[0] * 1e3, m[1] * 1e3, flat * 1e3), "computed"))
    ROWS.append(("its width, m; heat, keV", "%.1e; %.1e | %.0f; "
        "%.0f" % (*rl, *(temp(r, x) * 1e6 for r, x in zip(rl, ELL))),
                 "computed"))
    ROWS.append(("largest that is small, g", "%.1e; %.1e" % (mb[0] * 1e3, mb[1] * 1e3), "computed"))
    return near(m[0], 2e9, 0.25) and near(m[1], 2e7, 0.35) and near(flat, 5e11, 0.4), \
        "still here from %.1e; %.1e g (plain %.1e): %.1e; %.1e m wide, %.0f; %.0f keV; 'small' up to %.1e; %.1e g " \
        "(radius 0.42 l)" % (m[0] * 1e3, m[1] * 1e3, flat * 1e3, *rl, *(temp(r, x) * 1e6 for r, x in zip(rl, ELL)),
                             mb[0] * 1e3, mb[1] * 1e3)


def sky(e):
    """E^2 dN/dE of the even X-ray and gamma sky, keV/(cm^2 s sr), e in keV (Gruber's fit, recalled)"""
    if e < 60:
        return e * 7.877 * e**-0.29 * math.exp(-e / 41.13)
    return e * (0.0259 * (e / 60) ** -5.5 + 0.504 * (e / 60) ** -1.58 + 0.0288 * (e / 60) ** -1.05)


def p3(mut=False):
    """which can be all the dark matter: the foot by the X-ray sky, the top by lensing"""
    def worst(m, ell):
        r = size(m, ell)
        n = 2 if r < 0.424 * ell else 1
        t = temp(r, ell) * 1e6                                                               # keV
        s = lobes(n)["1"]
        dn = 2 * s / (np.exp(W / heat(n)) - 1) / (2 * PI) * C / r                            # per unit of w, a second
        e = W / heat(n) * t                                                                  # keV
        col = 1.2e22 * GKG / m * (1e-3 if mut else 1)                                        # half the sky, a cm^2
        flux = e * W * dn * col / (4 * PI)                                                   # E^2 dN/dE
        return max(f / sky(x) for f, x in zip(flux, e) if 1 < x < 1e5) if any((e > 1) & (e < 1e5)) else 0
    foot = [solve(lambda k: -worst(k, x), 1e8, 1e17, -1.0) for x in (*ELL, 1e-6)]
    top = 1e19
    r = [size(foot[0], ELL[0]), size(foot[1], ELL[1]), size(top, ELL[0]), size(top, ELL[1])]
    gap = [(k / RHO_LOC) ** (1 / 3) / AU for k in (*foot[:2], top)]
    ROWS.append(("window for all dark matter, g", "%.0e; %.0e to 1e22 (lensing, "
        "recalled)" % (foot[0] * 1e3, foot[1] * 1e3),
                 "computed on a recalled sky"))
    ROWS.append(("their width, m, foot | top", "%.1e; %.1e | %.1e; %.1e" % tuple(r), "computed"))
    return near(foot[0], 6e12, 0.6) and near(foot[1], 4e10, 0.6), \
        "all the dark matter from %.1e; %.1e g (at 1 um %.1e; 854: 6e15; 4e13) to 1e22 g; %.1e; %.1e m wide at the " \
        "foot, " \
        "%.1e; %.1e at the top; heat at the foot %.0f; %.1f keV; %.2f; %.2f and at the top %.0f times the way to " \
        "the Sun apart" \
        % (foot[0] * 1e3, foot[1] * 1e3, foot[2] * 1e3, *r, temp(r[0], ELL[0]) * 1e6, temp(r[1], ELL[1]) * 1e6, *gap)


def push4(ell):
    """fourth root of our plane's push, GeV"""
    return (3 * C**4 / (4 * PI * G * ell**2) * (HB * C) ** 3) ** 0.25 / GEV


def rise(x, share=1.0):
    """how many times heavier a small hole gets in the first heat from energy x (over twice the push): closed form"""
    return (math.sqrt(x) + math.sqrt(1 + x)) ** (4 * share / PI)


FLUID = 32 * math.sqrt(3) / 27                                                            # exact: a sea that flows


def fluid(n):
    """a sea of light that flows as a fluid (ripples at c/sqrt 3) into a hole: how much more than free light brings"""
    r2 = {2: 2.0, 1: 9.0}[n]
        # where the flow passes sound
    r = math.sqrt(r2)
    f, u2 = 1 - r**-n, n * r**-n / 4
    assert near(u2 / (f + u2), 1 / 3, 1e-9) or n == 1
    if n == 1:                                                                               # radius in 2GM/c^2: 1.5
        r, f, u2 = 1.5, 1 / 3, 1 / 6
    flow = 4 * PI * r**2 * math.sqrt(u2) * (f + u2) ** -2 * math.sqrt(f + u2) * 4 / 3
    return flow / (PI * (4 if n == 2 else 27 / 4))


def grown(m, x, share):
    """weight in c^2 l/G after the first heat, from weight m at energy x; small law below 0.42 l, plain above"""
    u = math.log(x)
    du = (u - math.log(1e-12)) / 6000
    for _ in range(6000):
        xx = math.exp(u)
        r = max(math.sqrt(8 * m / (3 * PI)), 2 * m)
        b2 = 4 * r * r if r < 0.424 else 6.75 * r * r
        m += share * 3 / 16 * b2 * math.sqrt(xx / (1 + xx)) * du
        u -= du
    return m


def p4(mut=False):
    """the meal of the first heat: dM/dt = share pi (2r)^2 rho c, M = 3 pi c^2 r^2/(8 G l), H^2 = (4/l^2) x(1+x)"""
    ell, x0 = 1.0, 40.0                                                                      # c = G = 1
    sig = 3 / (4 * PI * ell**2)
    x, lnm, steps = x0, 0.0, 200000
    u = np.linspace(math.log(x0), math.log(1e-10), steps)
    xx = np.exp(u)
    rho, hub = 2 * sig * xx, 2 / ell * np.sqrt(xx * (1 + xx))
    lnm = float(np.trapezoid(32 / 3 * ell * rho / (4 * hub), -u))
    want = rise(x0, 1.0 if not mut else 0.5)
    late = rise(0.02)
    fl = [fluid(n) for n in (2, 1)]
    ROWS.append(("growth in the first heat from x (energy over twice the push)", "(sqrt x + sqrt(1+x))^(4/pi): %.1f at "
        "half, "
                 "%.1f at 2.38, %.0f at 1e4" % (rise(0.5), rise(2.38), rise(1e4)), "exact on full uptake"))
    return near(math.exp(lnm), want, 1e-3) and late < 1.3 and all(near(a, FLUID, 1e-9) for a in fl), \
        "followed step by step from x = 40: %.3f times; closed form %.3f; from the push itself (x = 1/2) %.2f, from " \
        "4.76 " \
        "pushes %.2f, from x = 1e4 %.0f, from a fiftieth %.2f; as a flowing sea %.4f = 32 sqrt3/27 times faster " \
        "(both laws), so " \
        "time^%.3f and not time^%.3f: %.1f; %.0f; %.0e times" % (math.exp(lnm), want, rise(0.5), rise(2.38),
            rise(1e4), late, fl[0],
                                                              2 * FLUID / PI, 2 / PI, *(rise(q, FLUID) for q in (0.5,
                                                                  2.38, 1e4)))


def born(x, ell):
    """what lies inside one light's reach at energy x: kg, and that reach in m"""
    return C**2 * ell / (4 * G) * x**-0.5 * (1 + x) ** -1.5, ell / (2 * math.sqrt(x * (1 + x)))


def p5(mut=False):
    """the hole that falls in by itself while our plane is no hotter than its push: a road to l"""
    k = C**2 / G
    whole = [born(x, 1.0)[0] / k for x in (0.5, 2.38)]
    lo, mid, hi = 0.05 * whole[0], grown(0.2 * whole[0], 0.5, FLUID), grown(0.3 * whole[0], 0.5, FLUID)
    late = [0.05 * whole[1], grown(0.2 * whole[1], 2.38, FLUID), grown(0.5 * whole[1], 2.38, FLUID)]
    if mut:
        lo, mid, hi = lo / 1e3, mid / 1e3, hi / 1e3
    m = [[v * k * e * 1e3 for v in (lo, mid, hi)] for e in ELL]
    roof = [1e19 / (k * v) for v in (hi, mid, lo)]
    foot = (6.1e12, 4.8e10)                                                                 # the window's foot, kg

    def pushes(kg, e, share):
        return 2 * solve(lambda y: -0.2 * born(y, e)[0] * (rise(y, FLUID) if share else 1), 1e-1, 1e24, -kg)
    ask = [pushes(f, e, a) for a in (0, 1) for f, e in zip(foot, ELL)]
    moth = [pushes(f, e, 0) for f, e in zip((2.9e-5, 5.2e-7), ELL)]                           # leftovers' mothers (854)
    t = [push4(e) / (PI**2 / 30 * 106.75) ** 0.25 for e in ELL]
    beta = [RDM / GKG / S0 / (0.75 * a) for a in t]
    ROWS.append(("a hole that falls in at one push, after its meal, g: low, middle, high", "%.0e, %.0e, %.0e; %.0e, "
        "%.0e, %.0e"
                 % (*m[0], *m[1]), "estimate"))
    ROWS.append(("l, if such holes are the dark matter (at most 1e22 g), m", "under %.0e (%.0e to "
        "%.0e)" % (roof[1], roof[0], roof[2]),
                 "estimate"))
    ROWS.append(("energy over push asked for the window's foot: no meal | full meal", "%.0e; %.0e | %.0e; "
        "%.0e" % tuple(ask),
                 "estimate"))
    return near(whole[0], 0.1925, 0.01) and near(mid, 0.218, 0.02) and hi < 1 and min(ask) > 100, \
        "weight %.3f, %.2f, %.2f c^2 l/G at one push (a twentieth, a fifth, 0.3 of one reach falls in): %.0e, %.0e, " \
        "%.0e; %.0e, " \
        "%.0e, %.0e g; at 4.76 pushes %.4f, %.2f, %.2f; for at most 1e22 g l is under %.1e m (%.0e to %.0e); heat " \
        "at one push " \
        "%.0f; %.1f TeV, share of the sky %.0e; %.0e; the window's foot asks %.0e; %.0e pushes with no meal, %.0e; " \
        "%.0e with a " \
        "full one; leftovers' mothers %.0e; %.0e" \
        % (lo, mid, hi, *m[0], *m[1], *late, roof[1], roof[0], roof[2], t[0] / 1e3, t[1] / 1e3, *beta, *ask, *moth)


def slip(ell, bend=0.42, own=15.0, wait=AGE):
    """the size at which a hole with no lines leaves our plane: the bulk's bend holds, the plane's own part pushes off"""
    sig = 3 * C**4 / (4 * PI * G * ell**2)

    def held(r):
        h = bend * r / ell - 2 / 15 * own * LP * ell / r**2
        deep = PI * h * abs(h) / 0.27 * sig * r**3
        return deep / (HB * C / (2 * PI * r)) / math.log(0.15 * wait * C / r)
    return solve(held, 1e-19, 1e-13, 1.0)


def p6(mut=False):
    """a bare old hole slips off our plane before its end: no last flash, and where it stops gives l"""
    r = [slip(e, bend=0.42 if not mut else 0.042) for e in ELL]
    bad = [slip(e, own=5e-30 / LP) for e in ELL]
    zero = [(2 * LP * e * e / 0.42) ** (1 / 3) for e in ELL]
    m = [weight(a, e) for a, e in zip(r, ELL)]
    left = [life(a, e) for a, e in zip(r, ELL)]
    t = [temp(a, e) for a, e in zip(r, ELL)]
    mid = temp(slip(1e-7), 1e-7)
    slope = math.log(t[0] / t[1]) / math.log(ELL[0] / ELL[1])
    ROWS.append(("a bare hole leaves our plane at: width, m", "%.1e; %.1e" % tuple(r), "estimate on 684, 823"))
    ROWS.append(("with weight, kg; heat, GeV; glow left, s", "%.0f; %.0f | %.1f; %.3f | %.0f; "
        "%.1e" % (*m, *t, *left), "estimate"))
    return near(r[1], 2.5e-15, 0.25) and near(slope, -2 / 3, 0.05) and all(a >= b for a, b in zip(r, zero)), \
        "it goes at %.1e; %.1e m (697: 2.5e-15 at the largest l), with %.0f; %.0f kg, heat %.1f GeV; %.0f MeV (0.1 " \
        "um: %.2f " \
        "GeV), %.0f s; %.0f years before its end; heat goes as l^%.2f; " \
        "if the known particles' part is as bad as can be: %.1e; %.1e m" \
        % (*r, *m, t[0], t[1] * 1e3, mid, left[0], left[1] / YR, slope, *bad)


def pmax(r, ell):
    """lines whose field at the edge is as strong as our plane's push"""
    return math.sqrt(24 * ALPHA) * r**2 / (ell * LP)


def pcold(r, ell):
    """lines that put a small hole's glow out, if the field stays plain"""
    return math.sqrt(3 * PI * ALPHA * r**3 / (ell * LP**2)) if r < 0.424 * ell else math.sqrt(4 * ALPHA) * r / LP


def p7(mut=False):
    """lines on an old hole: they can put out its glow only from 0.4 l up; below that they make it glow faster"""
    ratio = [(pcold(1e-3 * e, e) / pmax(1e-3 * e, e)) ** 2 / 1e3 for e in ELL]                 # exact: 3 pi/24 l/r
    r0 = 3 * PI / 24
    m = [weight(r0 * e, e) for e in ELL]
    pole = [pmax(r0 * e, e) for e in ELL]
    rl = [solve(lambda r: life(r, e, (lambda a: pmax(a, e)) if not mut else None, 160), 1e-14, 1e-10, AGE) for e in ELL]
    mm = [weight(a, e) for a, e in zip(rl, ELL)]
    rd = [(pmax(r, e), pcold(r, e)) for r, e in zip(README, ELL)]
    ROWS.append(("a hole that lines put out: least weight, g; lines", "%.1e; %.1e | %.1e; "
        "%.1e" % (m[0] * 1e3, m[1] * 1e3, *pole),
                 "computed"))
    ROWS.append(("least weight still here if full of lines, g", "%.1e; %.1e" % (mm[0] * 1e3, mm[1] * 1e3), "computed"))
    ROWS.append(("README's hole: lines at its plane's push | lines that would put it out", "%.1e; %.1e | %.1e; %.1e"
                 % (rd[0][0], rd[1][0], rd[0][1], rd[1][1]), "computed"))
    return all(near(a, r0, 1e-6) for a in ratio) and mm[1] > 5 * 1.6e7 and near(rd[0][0], 2.8e9, 0.05), \
        "cold over most, squared, is %.3f l/r (exact); so from %.2f l: %.1e; %.1e g with %.1e; %.1e lines; full of " \
        "lines the " \
        "least still here is %.1e; %.1e g (%.0f; %.0f keV); README's hole: %.1e; %.1e lines at the push, %.1e; %.1e " \
        "would put " \
        "it out" % (r0, r0, m[0] * 1e3, m[1] * 1e3, *pole, mm[0] * 1e3, mm[1] * 1e3, *(temp(a, e) * 1e6 for a, e in
            zip(rl, ELL)),
                    rd[0][0], rd[1][0], rd[0][1], rd[1][1])


def p8(mut=False):
    """how many poles an old hole can have caught from the first heat, by chance"""
    got = []
    for e, m, hot in zip(ELL, POLE, (806e3, 6.4e3)):
        for x, t in ((0.5, push4(e) / (PI**2 / 30 * 106.75) ** 0.25), (2.38, hot)):
            v = 4 / 3 * PI * born(x, e)[1] ** 3
            n = (m * t / (2 * PI)) ** 1.5 * math.exp(-m / t * (0.1 if mut else 1)) / HC**3 * v
            dens = 2 * n / v / (2 * PI**2 / 45 * 106.75 * (t / HC) ** 3) * S0
                # a m^3 today, if none met since
            got.append((m / t, math.sqrt(2 * n), dens * m * GKG / RDM))
    want = [pmax(3 * PI / 24 * e, e) for e in ELL]
    sky_p = [6e-3 * RDM / weight(3 * PI / 24 * e, e) * 4 / 3 * PI * RSKY**3 for e in ELL]
    ROWS.append(("lines caught by chance at birth: at one push | at 4.76", "%.0e; %.0e | %.0e; %.0e"
                 % (got[0][1], got[2][1], got[1][1], got[3][1]), "estimate"))
    ROWS.append(("kept holes in our sky at most (6 in 1,000, READ)", "%.0e; %.0e" % tuple(sky_p), "estimate"))
    return got[0][1] < 1 and got[2][1] < 5e4 and got[1][1] < 1e-10 * want[0] * 1e3, \
        "pole over heat %.0f and %.0f; left over by chance %.0e; %.0e at one push, %.0e; %.0e at 4.76; wanted %.0e; " \
        "%.0e; at " \
        "most %.0e; %.0e of them in our sky; free poles left at 4.76, if none met again: %.0e; %.0e of the dark " \
            "matter" % (
            got[0][0], got[1][0], got[0][1], got[2][1], got[1][1], got[3][1], *want, *sky_p, got[1][2], got[3][2])


UNIT = 1e-10 * NGAM                                                                         # count per m^3


def p9(mut=False):
    """can lasting old holes hold the missing half?  weight per count against the heat they were born in"""
    per = RDM / GKG / UNIT
        # GeV of dark matter per unit
    need = {u: per / u for u in (0.7, 16.9)}                                                  # GeV per count
    tmax = {u: v / 3.15 for u, v in need.items()}
    t = [push4(e) / (PI**2 / 30 * 106.75) ** 0.25 * (1e-3 if mut else 1) for e in ELL]
    held = [per / (3.15 * a) for a in t]
    hor = []
    for v in tmax.values():
        g = 86.0 if v > 5 else 61.0
        hub = 1.66 * math.sqrt(g) * v**2 / MPL                                                # GeV
        hor.append(C**3 / (2 * G) / (hub * GEV / HB))                                         # kg
    fall = 4 * PI * G**2 * 1e16 * 1.67e-21 / (2.2e5) ** 3 * AGE
    least = [(4.2e10, 1.7e9)[i] / need[0.7] for i in (0, 1)]
    ROWS.append(("most count that old holes as all dark matter can hold, units", "%.0e; %.0e, asked 0.7 or "
        "16.9" % tuple(held),
                 "computed"))
    ROWS.append(("birth heat asked, GeV; weight then, g", "%.0f or %.1f; %.0e or "
        "%.0e" % (*tmax.values(), *(h * 1e3 for h in hor)),
                 "computed"))
    return held[1] < 0.01 and hor[0] > 1e25 and fall < 1e-20, \
        "the dark matter has %.1f GeV for each unit; to hold 0.7 or 16.9 units a hole may weigh %.0f or %.1f GeV a " \
        "count, so " \
        "be born under %.0f or %.1f GeV, and then it weighs %.0e or %.0e g; at one push it holds at most %.1e; %.1e " \
        "units, all " \
        "of one sign; gas since: %.0e of its weight; leftovers would need %.0e; %.0e counts each" \
        % (per, *need.values(), *tmax.values(), *(h * 1e3 for h in hor), *held, fall, *least)


def p10(mut=False):
    """old holes give off the other hand: how much, and what extra heat if they once ruled the sky"""
    t = 1e4
    allp = out(t)
    hand, deep = 2 * glow("h"), 2 * glow("F")
    share, sbulk = 3 * hand / (allp + 3 * hand), 3 * deep / (allp + 3 * deep)
    seen = (allp - 1.48 * glow("B")) / (allp + 3 * hand)
    warm = 43 / 7 * (10.75 / 106.75) ** (1 / 3) * share / seen * (3 if mut else 1)
    one = 43 / 7 * (10.75 / 106.75) ** (1 / 3) * 1.75 / 106.75
    m = []
    for r, e in zip(README, ELL):
        rr = solve(lambda a: life(a, e), 1e-20, 1e-14, 0.05)
        m.append(weight(rr, e))
    ROWS.append(("three hands' share of the glow: held | of the bulk; extra heat, kinds", "%.3f | %.3f; %.2f (one full "
        "sea %.3f)"
                 % (share, sbulk, warm, one), "computed"))
    return near(one, 0.047, 0.01) and 0.13 < warm < 0.19, \
        "three hands take %.1f in 100 if held at our plane, %.1f if loose in the bulk; if holes ruled and died, " \
        "held hands " \
        "make %.2f kinds, over the 0.107 allowed (full seas 3 x %.3f); mothers gone by 0.05 s weigh under %.1e; " \
        "%.1e kg" \
        % (100 * share, 100 * sbulk, warm, one, *m)


def pairs(lean, w=1.3):
    """one wave of matter on a hole with two outsides: four independent-looking slots, two pairs.  Returns the mean count
    here, there, and the largest sum here + there over all outcomes; lean = potential over heat"""
    pa, pb = 1 / (math.exp(w - lean) + 1), 1 / (math.exp(w + lean) + 1)
    here = there = 0.0
    worst = 0
    for a in (0, 1):
        # matter here, opposite there
        for b in (0, 1):
            # opposite here, matter there
            p = (pa if a else 1 - pa) * (pb if b else 1 - pb)
            h, t = a - b, b - a
            here, there, worst = here + p * h, there + p * t, max(worst, abs(h + t))
    return here, there, worst


def p11(mut=False):
    """M's one object with two faces as a sorter: the books are exact, the lean isn't there"""
    h0, t0, s0 = pairs(0.0 if not mut else 0.2)
    h1, t1, s1 = pairs(1e-3)
    quanta = 1.8
        # hot quanta per old grain of light
    asked = 16.9e-10 / quanta
    allq = quanta * NGAM * 4 / 3 * PI * RSKY**3
    chance = 1 / math.sqrt(allq)
    ROWS.append(("lean asked of a common hole's glow, count a quantum", "%.0e; chance gives "
        "%.0e" % (asked, chance), "computed"))
    return h0 == 0 == t0 and s0 == s1 == 0 and h1 > 0 and near(h1, -t1, 1e-12) and chance < 1e-40, \
        "in every outcome here + there = nought (exact); mean here %.0f with no lean, %.1e with a lean of 1e-3, " \
        "there the " \
        "same below nought; asked %.1e a quantum if all our heat came out of one; chance gives %.0e, %.0e times too " \
        "little" \
        % (h0, h1, asked, chance, asked / chance)


def tally(r, ell):
    """quanta given off in all, from radius r (small holes)"""
    u = np.linspace(math.log(r * 1e-3), math.log(r), 160)
    y = [3 * PI * C**2 * a / (4 * G * ell) * a**2 / (HB * out(temp(a, ell))) * C / a * out(temp(a, ell), 2, "number") * a
         for a in np.exp(u)]
    return float(np.trapezoid(y, u))


def p12(mut=False):
    """a hole with lines of the count through it does lean: matter here, opposites there; what strength that takes"""
    limit = 1.6e-13 * G * (0.9396 * GKG) ** 2 / (HB * C)
        # strength, as 1/137 is light's
    t_r = 132.0
    t = 0.301 / math.sqrt(106.75) * MPL / t_r**2 * HB / GEV                                    # s
    row = []
    for e in ELL:
        r = solve(lambda a: life(a, e), 1e-23, 1e-15, t)
        n, th = tally(r, e), temp(r, e)
        c1 = out(th, 2, "lean") / out(th, 2, "number")
        m = weight(r, e)
        lean = 16.9e-10 * NGAM / S0 * (4 / 3) / t_r * (m * C**2 / GEV / n)                     # count a quantum
        # count's light in the bulk: push over heat = 2 a Q l/r ; Q dies as exp(-2 a c1 n l/r)
        a_need = 1 / (2 * c1 * n * e / r) if not mut else 1e-60
        mother = 0.75 * t_r * S0 * 4 / 3 * PI * RSKY**3 * GKG / m
        row.append((m, th, n, lean, lean * n, a_need, c1, mother, r, a_need * (r / LP) ** 2))
    a, b = row
    rmin = LP * math.sqrt((a[9] + b[9]) / 2 / limit)
    ROWS.append(("mothers gone before the hot rule stops: weight, kg; heat, GeV", "%.0e; %.0e | %.0e; "
        "%.0e" % (a[0], b[0], a[1], b[1]),
                 "computed"))
    ROWS.append(("lean asked, count a quantum | lines of the count through each | how many holes in our sky",
                 "%.0e; %.0e | %.0e; %.0e | %.0e; %.0e" % (a[3], b[3], a[4], b[4], a[7], b[7]), "estimate"))
    ROWS.append(("strength asked of the count's light | allowed if whole", "%.0e; %.0e | "
        "%.1e" % (a[5], b[5], limit), "computed"))
    return a[5] / limit > 1e20 and b[5] / limit > 1e20 and near(a[9], b[9], 0.5), \
        "gone by %.1e s: %.1e; %.1e kg, %.0e; %.0e GeV hot, %.0e; %.0e quanta each, %.0e; %.0e of them in our sky; " \
        "asked %.0e; " \
        "%.0e a quantum, so %.0e; %.0e lines of the count through each; to give them up the light must have a " \
        "strength of %.0e; " \
        "%.0e, a whole one may have %.1e; strength x (r/Planck length)^2 = %.1f; %.1f, so a whole one sorts only " \
        "from %.0e m up" \
        % (t, a[0], b[0], a[1], b[1], a[2], b[2], a[7], b[7], a[3], b[3], a[4], b[4], a[5], b[5], limit, a[9], b[9],
            rmin)


def p13(mut=False):
    """old holes as doors: width, number, how blank they are, what a second plane does to their glow"""
    foot, top = (6.1e12, 4.8e10), 1e19
    vol = 4 / 3 * PI * RSKY**3
    n = [RDM * vol / f for f in foot] + [RDM * vol / top]
    least = [solve(lambda r: life(r, e), 1e-15, 1e-11, AGE) for e in ELL]
    room = [(a / b) ** 3 for a, b in zip(least, README)]
    two = [solve(lambda r: life(r, e), 1e-15, 1e-11, AGE * (2 if not mut else 1)) for e in ELL]
    up = [(a / b) ** 2 for a, b in zip(two, least)]
    ROWS.append(("bits in the least hole still here, in READMEs", "%.0e; %.0e" % tuple(room), "computed"))
    ROWS.append(("old holes in our sky, if all dark matter", "%.0e; %.0e to %.0e" % tuple(n), "computed"))
    return all(1.3 < u < 1.55 for u in up) and min(room) > 1e8, \
        "in our sky %.0e; %.0e of them at the foot, %.0e at 1e22 g; the least still here has room for %.0e; %.0e " \
        "READMEs and " \
        "weighs %.0e; %.0e times E; with a second plane on it, it glows twice as fast, and the least still here " \
        "weighs %.2f; " \
        "%.2f times as much" % (*n, *room, *((a / b) ** 2 for a, b in zip(least, README)), *up)


def p14(mut=False):
    """the last glow: warmth goes as time left to -1/4 here, -1/3 in plain gravity; how bright, how often"""
    ts, ell = (1.0, 1e-3), ELL
    heats, left = [], []
    for e in ell:
        rr = [solve(lambda a: life(a, e), 1e-23, 1e-13, t) for t in ts]
        heats.append([temp(a, e) for a in rr])
        left.append(weight(rr[0], e))
    plain = [solve(lambda k: life(2 * G * k / C**2, 1e-60), 1e-3, 1e10, t) for t in ts]
    tp = [HC / (4 * PI * 2 * G * k / C**2) for k in plain]
    s5 = [math.log(h[1] / h[0]) / math.log(1e3) for h in heats]
    s4 = math.log(tp[1] / tp[0]) / math.log(1e3)
    if mut:
        s5 = [s4, s4]
    dim = [(plain[0] / x) for x in left]
    back = [3 * HB**2 * C**4 / (32 * PI * G * m * (h[0] * GEV) ** 2) for m, h in zip(left, heats)]    # exact
    ROWS.append(("one second before the end, if it stays: weight, kg; heat", "%.1f; %.3f | %.1f; %.2f GeV (plain %.0e "
        "kg, %.0f GeV)"
                 % (*left, heats[0][0], heats[1][0], plain[0], tp[0]), "computed"))
    return all(near(a, 0.25, 0.08) for a in s5) and near(s4, 1 / 3, 0.06) and all(near(a, b, 1e-6) for a, b in
        zip(back, ELL)), \
        "one second before the end: %.1f; %.3f kg (plain %.1e), heat %.1f; %.2f GeV (plain %.0f); warmth rises as " \
        "time left to " \
        "-%.3f; -%.3f (plain -%.3f); the last second is %.0e; %.0e times fainter than a plain hole's; weight and heat " \
        "together give l back: %.3e; %.3e m" % (*left, plain[0], heats[0][0], heats[1][0], tp[0], *s5, s4, *dim, *back)


def p15(mut=False):
    """in a star's heart: a small hole feels gravity stronger, and grows at one pace whatever its weight"""
    rho, cs, lam = 1.5e5, 5e5, 0.25                                                           # the Sun's heart, recalled
    ef = [3 * cs / (16 * lam * G * rho * e) / YR for e in ELL]
    cross = [4 / (3 * PI) * e * cs**2 / G for e in ELL]
    late = [cs**3 / (4 * PI * lam * G**2 * m * rho) / YR for m in cross]
    if mut:
        ef = ef[::-1]
    ns = 3 * 1e8 / (16 * 1 * G * 5e17 * ELL[1])
    ROWS.append(("in the Sun's heart: time to grow by e, years; for holes lighter than, g", "%.0e; %.0e | %.0e; %.0e"
                 % (*ef, *(m * 1e3 for m in cross)), "estimate"))
    return near(ef[0] / ef[1], ELL[1] / ELL[0], 1e-9) and near(ef[1], late[1], 0.01) and ns < 1e6, \
        "e-fold in the Sun's heart %.0e; %.0e years, whatever its weight, below %.0e; %.0e g (above that as in " \
        "plain gravity, " \
        "where it goes as one over the weight); in a neutron star %.1f hours at the largest l" \
        % (*ef, *(m * 1e3 for m in cross), ns / 3600)


def p16(mut=False):
    """as seeds of the early heavy holes: growth in thin cold gas after the first light"""
    rho, v = 0.049 * RHOC * 21**3, 1e3
    top = 1e19 * (1e18 if mut else 1)
    t = v**3 / (4 * PI * G**2 * top * rho)
    need = v**3 / (4 * PI * G**2 * rho * 3e8 * YR) / SUN
    ROWS.append(("seeds: weight that grows by e in 3e8 years at redshift 20, suns", "%.0e" % need, "estimate"))
    return t > 1e10 * AGE and near(need, 2e5, 0.5), \
        "a hole of 1e22 g grows by e in %.0e ages of the sky at redshift 20; within 3e8 years only from %.0e suns " \
        "up, 1e%.0f " \
        "times wider than l at the most: there our bulk is plain gravity" \
        % (t / AGE, need, math.log10(2 * G * need * SUN / C**2 / ELL[1]))


def p17(mut=False):
    """those that end now: how many the X-ray and gamma sky allows, how near, how bright"""
    row = []
    for e in ELL:
        r = solve(lambda a: life(a, e), 1e-15, 1e-11, AGE)
        m, t = weight(r, e), temp(r, e)
        ek = 3.5 * t * 1e6                                                                   # keV, where they shine most
        part = 2 * glow("1") / out(t)
        flux = C * 100 / (4 * PI) * RDM * 1e-6 / GKG * 1e6 * part * 0.5
            # keV/(cm^2 s sr), were they all
        f = sky(ek) / flux
        rate = f * RHO_LOC / m / (2 * AGE) * (1e6 if mut else 1)                              # a m^3 and second
        rs = slip(e)
        left, power = life(rs, e), out(temp(rs, e)) * HB * C**2 / rs**2
        far = (3 / (4 * PI * rate * max(YR, left))) ** (1 / 3)
        row.append((f, rate * YR * PC**3, far / 9.4607e15, power, left, power * min(left, YR) / (4 * PI * far**2) * 1e3))
    a, b = row
    ROWS.append(("holes that end now: most share of the dark matter | ends a year in a cubic parsec", "%.0e; %.0e | "
        "%.0e; %.0e"
                 % (a[0], b[0], a[1], b[1]), "estimate"))
    ROWS.append(("the nearest at its slip: light years | erg/cm^2 here", "%.2f; %.3f | %.0e; "
        "%.0e" % (a[2], b[2], a[5], b[5]),
                 "estimate"))
    return a[0] < 1e-5 and b[0] < 1e-5 and a[1] < 100 and b[1] < 2e4 and a[5] < 1e-6 and b[5] < 1e-3, \
        "at most %.0e; %.0e of the dark matter; %.0e; %.0e ends a year in a cubic parsec; at the slip %.0e; %.0e W; " \
        "the nearest " \
        "in a year (large l: shining its last %.0f years) %.2f; %.3f light years off, %.0e; %.0e erg/cm^2 here " \
        "(large l: in a " \
        "year), of all kinds" % (a[0], b[0], a[1], b[1], a[3], b[3], b[4] / YR, a[2], b[2], a[5], b[5])


def well(r, ell, bend=0.42, own=15.0):
    """J: how deep a hole sits at our plane (684, 823)"""
    h = bend * r / ell - 2 / 15 * own * LP * ell / r**2
    return PI * h * abs(h) / 0.27 * 3 * C**4 / (4 * PI * G * ell**2) * r**3


def p18(mut=False):
    """does its own glow kick an old hole off our plane?  the flat rule, and our bulk's hold"""
    row = []
    for e, m in zip(ELL, (6.1e12, 4.8e10)):
        r = size(m, e)
        nq = 1.48 * glow("B", what="number")
        kick2 = 1.2 * (glow("B") / glow("B", what="number")) ** 2 / 4                         # one of four directions
        d = nq * C / r * kick2 * (HB / (r * m)) ** 2                                         # m^2/s^3
        t = (3 * r * r / d) ** (1 / 3)
        ek = 0.5 * m * d * AGE
        hold = well(r, e, 0.42 if not mut else 0.0)
        worst = well(r, e, own=5e-30 / LP)
        row.append((t / YR, hold, hold / (temp(r, e) * GEV), ek, worst / (temp(r, e) * GEV), hold / (m * C**2)))
    a, b = row
    ROWS.append(("window's foot: off its plane by its own glow in a flat depth, years", "%.0f; "
        "%.0f" % (a[0], b[0]), "estimate"))
    ROWS.append(("the same in our bulk: hold over heat | over the kicks of an age", "%.0e; %.0e | %.0e; %.0e"
                 % (a[2], b[2], a[1] / a[3], b[1] / b[3]), "estimate on 684, 823"))
    return 100 < a[0] < 2000 and 100 < b[0] < 2000 and a[4] > 1e3 and b[4] > 1e3 \
        and a[1] > 1e3 * a[3] and b[1] > 1e3 * b[3], \
        "flat depth, nothing that holds: %.0f; %.0f years (print 300; 500).  Ours: it sits %.0e; %.0e J deep (%.0e; " \
        "%.0e of its " \
        "weight), %.0e; %.0e heats, at the worst part of our plane %.0e; %.0e; all kicks of an age add %.0e; %.0e J" \
        % (a[0], b[0], a[1], b[1], a[5], b[5], a[2], b[2], a[4], b[4], a[3], b[3])


def p19(mut=False):
    """holes that went into the depth with what they ate: may the half be there?"""
    ms = [weight(slip(e), e) for e in ELL]
    push = [2 * solve(lambda y: -0.2 * born(y, e)[0], 1e-1, 1e24, -m) for e, m in zip(ELL, ms)]
    eat = [u * 1e-10 / 1.8 for u in (0.7, 16.9)]
        # of all our heat, if all one sign
    # does a hole that shrinks to its slip keep the count?  it gives a share 2 a c1 n l/r of it back
    limit = 1.6e-13 * G * (0.9396 * GKG) ** 2 / (HB * C) * (1e25 if mut else 1)
    back = []
    for e in ELL:
        r = slip(e) * 3
        c1 = out(temp(r, e), 2, "lean") / out(temp(r, e), 2, "number")
        back.append(2 * limit * c1 * tally(r, e) * e / r)
    ck = [8e10 * slip(e) / C for e in ELL]
    ROWS.append(("holes that slip off at once: weight up to, kg | pushes asked to be born by falling in", "%.0f; %.0f "
        "| %.0e; %.0e"
                 % (*ms, *push), "estimate"))
    ROWS.append(("share of our heat they must eat, if all of one sign, for 0.7 | 16.9 units", "%.0e | "
        "%.0e" % tuple(eat), "computed"))
    return max(back) < 1e-8 and min(push) > 1e7, \
        "born with up to %.0f; %.0f kg they are gone in %.0e; %.0e s; to hold 0.7 or 16.9 units they must eat %.0e " \
        "or %.0e of our " \
        "heat, all of one sign; a whole light at its limit makes them give back %.0e; %.0e of the count as they " \
        "shrink; to fall in " \
        "so light asks %.0e; %.0e pushes" % (*ms, *ck, *eat, *back, *push)


def p20(mut=False):
    """a hole with 1e7 poles from its birth: kept to what size, and what is the least still here"""
    n = 1e7 * (1e8 if mut else 1)
    end = [math.sqrt(n * e * LP / math.sqrt(24 * ALPHA)) for e in ELL]
    r = [solve(lambda a: life(a, e, lambda q: min(n, pmax(q, e)), 160), 1e-15, 1e-10, AGE) for e in ELL]
    m = [weight(a, e) for a, e in zip(r, ELL)]
    ROWS.append(("with 1e7 poles: held down to, m | least weight still here, g", "%.0e; %.0e | %.0e; %.0e"
                 % (*end, *(x * 1e3 for x in m)), "estimate"))
    return end[0] < slip(ELL[0]) and end[1] < slip(ELL[1]) and m[0] < 6e12 and m[1] < 4.8e10, \
        "the field reaches our plane's push only at %.0e; %.0e m, under the size where a bare one slips; the least " \
        "still here is " \
        "%.0e; %.0e g; heat then %.0f; %.0f keV" % (*end, *(x * 1e3 for x in m), *(temp(a, e) * 1e6 for a, e in zip(r,
            ELL)))


ALL = [p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11, p12, p13, p14, p15, p16, p17, p18, p19, p20]


def run(mut=False, only=None):
    good = 0
    for f in ALL:
        if only and f.__name__ not in only:
            continue
        t0 = time.time()
        ok, text = f(mut)
        ok = bool(ok)
        if mut:
            good += not ok
            print("%-4s %s" % (f.__name__, "caught" if not ok else "MISSED"))
        else:
            good += ok
            print("%-4s %-4s %s [%s; %.1f "
                "s]" % (f.__name__, "ok" if ok else "FAIL", f.__doc__.split("\n")[0], text, time.time() - t0))
    return good


if __name__ == "__main__":
    pick = [a for a in sys.argv[1:] if a.startswith("p")]
    n = len(pick) or len(ALL)
    if "--mutants" in sys.argv:
        g = run(True, pick)
        print("%d of %d broken copies caught" % (g, n))
    else:
        g = run(False, pick)
        print("%d of %d" % (g, n))
        if "--tsv" in sys.argv:
            here = os.path.dirname(os.path.abspath(__file__))
            with open(os.path.join(here, "..", "OLDHOLES-887.tsv"), "w") as fh:
                fh.write("what (pairs: smallest; largest l)\tvalue\tlabel\n")
                fh.writelines("\t".join(r) + "\n" for r in ROWS)
    sys.exit(int(g != n))
