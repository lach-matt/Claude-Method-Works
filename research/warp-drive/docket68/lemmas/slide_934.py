#!/usr/bin/env python3
"""slide_934.py -- item 934, the law: how l can slide within our own universe, and what slides with it.
Own code (numpy, scipy).   slide_934.py [--selftest | --mutants | --words | --lean]      no argument: the numbers.

Units: SI unless said.  l: our plane's reach; a: a wall's; l5, l8: the bulk's grain in five and in eight directions.
Shape (638): Omega = 1 + |z|/l + sum |w_i|/a.  Pull K8 = 1/l^2 + 3/a^2.  G = G5/l.  Pairs: l = 0.667 nm; 10.607 um.
READ here: hep-th/9911055, 9907209, 0211072, 0002196, 0003237, 0006007; 2010.06620, 2012.12032.
"""
import math
import os
import re
import subprocess
import sys
import tempfile
from fractions import Fraction as F

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import j1, k0e, k1e, y1

HERE = os.path.dirname(os.path.abspath(__file__))
HB, C, G = 1.054571817e-34, 299792458.0, 6.67430e-11             # CODATA 2022
LP = math.sqrt(HB * G / C ** 3)
PI, YR, EV = math.pi, 3.15576e7, 1.602176634e-19
H0 = 67.4e3 / 3.0857e22                                          # recalled (2018)
RHO_L = 0.69 * 3 * H0 ** 2 * C ** 2 / (8 * PI * G)               # J/m^3
AGE = 1.38e10                                                    # years
ELL = (0.667e-9, 10.607e-6)
WALL = (1.53, 6.0)                                               # a wall's reach in l5 (READ 638, 641: chosen)
# a free field's pull over gravity's, most (Cassini, 2 errors;
A2 = 1.25e-5
#                                                                  READ, the paper on the twenty-six, table 11)
MOON = 2 * 9.6e-15 + 5.0e-15                                     # READ 2012.12032, p. 9: (-5.0 +- 9.6)e-15 a year
CLOCK = 2 * 1.1e-18 + 1.0e-18                                    # READ 2010.06620: (1.0 +- 1.1)e-18 a year
MUT = ""


def m(name):
    return MUT == name


def near(x, y, t=1e-9):
    return abs(x - y) <= t * max(abs(x), abs(y), 1e-300)


def lhalf(ell):
    return (LP * LP * ell) ** (1 / 3)


def shape(ell, w):
    """l5, a, l8, and what is left of the pull: eps = a^2/(3 l^2)"""
    l5 = lhalf(ell)
    a = w * l5
    return l5, a, (2 / 15 * a ** 3 * l5 ** 3) ** (1 / 6), a * a / (3 * ell * ell)


def push(ell):
    return 3 * C ** 4 / (4 * PI * G * ell * ell)


# ---- 1. the tie ------------------------------------------------------------------------------------------------------
def s01():
    """gravity's room in 638's shape: 16 rooms x 1/((5)(4)(3)(2)) = 2/15 of l a^3; so l_P^2 l a^3 = (15/2) l8^6"""
    room = F(16)
    for k in (5, 4, 3, 2):
        room /= k
    rng = np.random.default_rng(1)                               # the same by throwing: w = t/(1-t)
    t = rng.random((400000, 4))
    w = t / (1 - t)
    est = 16 * np.mean((1 + w.sum(1)) ** -6 / np.prod((1 - t) ** 2, axis=1))
    l5, a, l8, _ = shape(ELL[0], 2.0)
    return (room == F(2, 15) and abs(est / (2 / 15) - 1) < 0.02
            and near(LP ** 2 * ELL[0] * a ** 3, 7.5 * l8 ** 6 * (1 if not m("s01") else 1.01)))


# way: gravity, l_P, l/l_P, push, strongest field, a's part
POW = {
    "l alone": (-1, -.5, 1.5, -1, -.5),
    "a in step": (-4, -2, 3, 2, 1),
    "all with l8": (2, 1, 0, -4, -2),
    "walls alone": (-3, -1.5, 1.5, 3, 1.5),
}


def amounts(ell, a, l8):
    lp = math.sqrt(7.5 * l8 ** 6 / (ell * a ** 3))
    g = lp * lp                                                  # hbar = c = 1
    sig = 3 / (4 * PI * g * ell * ell)
    return g, lp, ell / lp, sig, math.sqrt(2 * sig)


def s02():
    """powers for each way of sliding"""
    s = 1.7
    ways = {"l alone": (s, 1, 1), "a in step": (s, s, 1), "all with l8": (s, s, s), "walls alone": (1, s, 1)}
    if m("s02"):
        ways["a in step"] = (s, 1 / s, 1)
    x = amounts(3.0, 0.7, 0.4)
    for k, (p, q, r) in ways.items():
        y = amounts(3.0 * p, 0.7 * q, 0.4 * r)
        if not all(near(math.log(v / u) / math.log(s), e, 1e-9) or (e == 0 and near(u, v)) for u, v, e in zip(x, y,
            POW[k])):
            return False
    return True


def crossing(n1, n2, r1, r2):
    """bend of the circle where two spheres of radius r1, r2 cross, their normals there at an angle: 1/h^2"""
    cosang = n1 @ n2
    d2 = r1 * r1 + r2 * r2 - 2 * r1 * r2 * cosang                 # centres' distance
    d = math.sqrt(d2)
    x = (d2 + r1 * r1 - r2 * r2) / (2 * d)
    return 1 / (r1 * r1 - x * x)


def s03():
    """where sheets cross, the bends add as squares if they stand square (tried on spheres), and as k M^-1 k if they
    lean;
    so our push alone, moved by a part d, bends our sky by 2 d/l^2: allowed 8e-72; 2e-63"""
    ok = True
    for ang in (90, 80, 65):
        c = math.cos(math.radians(ang))
        n1, n2 = np.array([1.0, 0]), np.array([c, math.sqrt(1 - c * c)])
        k = np.array([1 / 2.0, 1 / 3.0])
        M = np.array([[1, c], [c, 1]]) if not m("s03") else np.eye(2)
        ok &= near(crossing(n1, n2, 2.0, 3.0), k @ np.linalg.solve(M, k), 1e-9)
    al = [0.5 * 0.69 * (H0 * x / C) ** 2 for x in ELL]
    return ok and near(al[0], 8.1e-72, 0.02) and near(al[1], 2.06e-63, 0.02) and near(al[0], RHO_L / push(ELL[0]), 1e-9)


def s04():
    """our ruler: if atoms follow the Planck length (587 to the letter), gravity stands, l goes as 3/2, the grain as
    1/2"""
    s = 1.7
    x, y = amounts(3.0, .7, .4), amounts(3.0 * s, .7, .4)
    atom = y[1] / x[1] if not m("s04") else 1.0                   # an atom's size over the grain, then over now
    grav = (y[0] / x[0]) / atom ** 2                              # G m^2 with m as one over the atom's size
    return near(grav, 1) and near(math.log(s / atom) / math.log(s), 1.5) and near(math.log(1 / atom) / math.log(s), .5)


# ---- 2. how closely one looks ----------------------------------------------------------------------------------------
def extra(u, force=False, tens=4 / 3):
    """what gravity has more at r = u l on our plane, over Newton's: the crowd of waves of the depth, Einstein's
    weights"""
    t = np.linspace(-25, math.log(700 / u), 40001)
    x = np.exp(t)
    y = 1 / (j1(x) ** 2 + y1(x) ** 2) * np.exp(-x * u) * ((1 + x * u) if force else 1)
    return tens * 2 / PI ** 2 * float(np.trapezoid(y, t))


def s05():
    """far: 2/3 (l/r)^2 as Garriga and Tanaka print it (eq. 23); near: 4 l/(3 pi r); in between by a second road"""
    tens = 4 / 3 if not m("s05") else 1.0
    far, close = extra(3000, tens=tens) * 3000 ** 2, extra(1e-5, tens=tens) * 1e-5
    p = np.linspace(1e-9, 400, 1000001)
    out = [4 / (3 * PI) * np.trapezoid(np.sin(p) * np.exp(-e * p) * k0e(p) / k1e(p), p) for e in (.1, .05, .025)]
    r1 = [2 * out[1] - out[0], 2 * out[2] - out[1]]
    return (near(far, 2 / 3, 1e-3) and near(close, 4 / (3 * PI), 1e-3)
            and near((4 * r1[1] - r1[0]) / 3, extra(1, tens=tens), 1e-3))


def s06():
    """eight directions: G(r)/G = l a^3/(6 pi^2 r^4), from the plain law of eight; the Planck length read at r is r
    itself
    at 0.71 grains (by energy), 0.93 (by force) by the law of eight alone (Q2: with the walls 0.85 to 1.16)"""
    omega6 = 16 * PI ** 3 / 15                                    # face of a ball in seven ways
    coef8 = 8 * PI / (6 * omega6) if not m("s06") else 8 * PI / (5 * omega6)      # potential G8 M coef8/r^5
    coef4 = 8 * PI / (2 * 4 * PI)
    ratio = coef8 / coef4 * 2 / 15                                # times l a^3/r^4
    end = (7.5 * ratio) ** (1 / 6)
    return near(ratio, 1 / (6 * PI ** 2)) and near(end, 0.7087, 1e-3) and near((5 * 7.5 * ratio) ** (1 / 6), 0.9267,
        1e-3)


def s07():
    """the depth that a pull meets: 2.36 r by energy, 1.18 r by force, once r is far under l; all l far off"""
    a = 1 / (1 + extra(1e-4)) / 1e-4
    b = 1 / (1 + extra(1e-4, True)) / 1e-4 * (1 if not m("s07") else 2)
    return near(a, 3 * PI / 4, 1e-3) and near(b, 3 * PI / 8, 1e-3) and near(1 / (1 + extra(3000)), 1, 1e-6)


def s08():
    """the Planck length and the depth met: one falls as the other grows, at every r; their tie stays"""
    us = np.logspace(-4, 3, 40)
    e = [1 + extra(u) for u in us]
    lp, dep = [math.sqrt(v) for v in e], [1 / v for v in e]
    if m("s08"):
        dep = [v for v in e]
    return (all(x > y for x, y in zip(lp, lp[1:])) and all(x < y for x, y in zip(dep, dep[1:]))
            and all(near(p * p * d, 1) for p, d in zip(lp, dep)))


def s09():
    """at the roof: 2.2, 7.4, 28 in 100 more at 52, 25, 10 um by energy; 6.1, 19, 66 by force"""
    e = [extra(r / ELL[1]) for r in (52e-6, 25e-6, 10e-6)]
    f = [extra(r / ELL[1], not m("s09")) for r in (52e-6, 25e-6, 10e-6)]
    return all(near(x, y, .02) for x, y in zip(e + f, (.0221, .0744, .282, .0607, .191, .663)))


def s10():
    """one-loop gravity: 41/(10 pi) (l_P/r)^2 more (READ); asymptotic safety: 118/(15 pi) of it less (READ, 2000);
    at r = l both are under 1e-51; 1e-59, where the depth gives 0.26"""
    c = 41 / (10 * PI)
    v = [c * (LP / x) ** 2 for x in ELL]
    safe = lambda q: 1 / (1 + 118 / (15 * PI) * q * q) - 1       # G(k)/G - 1 with k = 1/r, q = l_P/r
    if m("s10"):
        safe = lambda q: 1 / (1 - 118 / (15 * PI) * q * q) - 1
    return near(v[0], 7.7e-52, .01) and near(v[1], 3.0e-60, .02) and safe(1e-3) < 0 < c and near(extra(1), .26, .01)


def s11():
    """the depth's law is a crowd's loops: 45 pi alpha = 12 N1 + 3 N1/2 + N0 (READ); the crowd of print has (1, 4, 6)
    x N^2,
    N^2 = pi l^2/(2 G) a side; two sides give 2/3 l^2 exactly"""
    w = 12 * 1 + 3 * 4 + 1 * 6 if not m("s11") else 12 + 4 + 6
    alpha = F(w, 45)                                             # over pi, times N^2
    total = 2 * alpha * F(1, 2)                                  # pi cancels
    n2 = [PI * (x / LP) ** 2 for x in ELL]
    return total == F(2, 3) and near(n2[0], 5.35e51, .01) and near(n2[1], 1.35e60, .01)


def s12():
    """857's law: with a value that climbs, our reach at stretch x is l x^(nu^2): slides with depth; nought at nu = 0"""
    def bend(nu, d):                                             # lengths (1 + s k d)^(-1/s), k = 1, conformal depth d
        s = 1 - nu ** 2
        f = lambda t: (1 + s * t) ** (-1 / s)
        h = 1e-5
        return f(d), -(f(d + h) - f(d - h)) / (2 * h) / f(d) ** 2
    ok = True
    for nu in (0.0, .3, .7, .95):
        x, k = bend(nu, 2.0)
        ok &= near(1 / k, x ** (nu ** 2 if not m("s12") else nu), 1e-6)
    return ok


# ---- 3. time and place -----------------------------------------------------------------------------------------------
def swing():
    """one bend over a patch as wide as l, gravity of five directions; the ways of a wave tried by throwing"""
    rng = np.random.default_rng(7)
    k = rng.normal(size=(200000, 4))
    k /= np.linalg.norm(k, axis=1)[:, None]
    P = 1 - k[:, 0] ** 2
    pol = np.mean(P * P - P * P / 3)                              # sum over kinds of e_11^2
    q = np.linspace(1e-6, 12, 100001)
    waves = np.trapezoid(q ** 3 * q ** 4 / (2 * q) * np.exp(-q * q), q) / (8 * PI ** 2)
    bend = math.sqrt(32 * PI / 4 * pol * waves)                   # times sqrt(G5/s^7)
    return bend / 2                                              # dl = l^3 bend/2, G5 = l_P^2 l


def s13():
    """the least swing: a sixth of our Planck length, whatever l is; as the tie goes, the Planck length by half that
    share"""
    v = swing() * (1 if not m("s13") else 2)
    sh = [v * LP / x for x in ELL]
    return (near(v, .166, .01) and near(sh[0], 4.0e-27, .02) and near(sh[1], 2.5e-31, .02)
            and near(sh[0] / 2 * LP, 3.25e-62, .02) and near(sh[1] / 2 * LP, 2.04e-66, .02))


def room(x):
    """gravity's room beside a plane whose sky grows at H = x c/l, over l (print's F^-2)"""
    return math.sqrt(1 + x * x) - x * x * math.asinh(1 / x)


def s14():
    """our sky's first moments: turn l/(1 + y), y = weight over push; room by summing the depth; at y = 1: 1/2, 0.35,
    and the
    Planck length 1.69 of ours; age then 0.18 l/c, 1 in 100 left at 3.3 l/c; heat 546; 4.3 TeV"""
    ok = True
    for y in (.01, 1.0, 10.0):
        x = math.sqrt((1 + y) ** 2 - 1)
        zh = math.atanh(1 / math.sqrt(1 + x * x))
        num = 2 * quad(lambda z: (math.cosh(z) - math.sqrt(1 + x * x) * math.sinh(z)) ** 2, 0, zh)[0]
        ok &= near(num, room(x), 1e-8)
    age = lambda y: quad(lambda v: 1 / (4 * v * math.sqrt(v * v + (2 if not m("s14") else 1) * v)), y, np.inf)[0]
    heat = [(push(x) * 30 / (PI ** 2 * 106.75) * (HB * C) ** 3) ** .25 / EV / 1e12 for x in ELL]
    r = room(math.sqrt(3))
    return (ok and near(r, .352, .002) and near(r ** -.5, 1.685, .002) and near(age(1), (math.sqrt(3) - 1) / 4, 1e-6)
            and near(age(.01), 3.29, .003) and near(heat[0], 546, .01) and near(heat[1], 4.33, .01))


def s15():
    """what weighs on our plane turns it: 1/l (1 + weight/push).  Water, a nucleus, our sky now, and helium's time"""
    mev = PI ** 2 / 30 * 10.75 * (1e6 * EV) ** 4 / (HB * C) ** 3
    now = 3 * H0 ** 2 * C ** 2 / (8 * PI * G)
    v = [w / push(x) for w in (1000 * C * C, 2.3e17 * C * C, now, mev) for x in ELL]
    want = (1.4e-42, 3.5e-34, 3.2e-28, 8.0e-20, 1.2e-71, 3.0e-63, 1.1e-36, 2.9e-28)
    return all(near(a, b * (1 if not m("s15") else 3), .04) for a, b in zip(v, want))


def pull_nu(nu):
    """a free value whose bulk follows it by nu: print's bulk of n more ways, rolled up; n = 3 nu^2/(1 - nu^2).
    A rolled-up size pulls by n/(n + 2); told by the grain's ruler of five directions a third of the tie, a ninth of
    the pull"""
    n = 3 * nu ** 2 / (1 - nu ** 2)
    return n / (n + 2) / 9


def s16():
    """a free field's pull: nu^2/(6 + 3 nu^2); 1/9 at nu = 1 (the record's own); l with gravity's tie only: 1/3.
    The Sun's light leaves 1.25e-5: nu under 0.0087, stiffness over 4e4"""
    f = lambda nu: nu ** 2 / (6 + 3 * nu ** 2) if not m("s16") else nu ** 2 / (6 + nu ** 2)
    ok = all(near(pull_nu(v), f(v), 1e-9) for v in (.1, .5, .9)) and near(f(1), 1 / 9)
    nu = brentq(lambda v: f(v) - A2, 1e-6, .5)
    return ok and near(nu, .00866, .003) and near((1 / A2 - 3) / 2, 4e4, .001) and near((1 / 9) / A2, 8900, .01)


def s17():
    """a free one's slide: driven by matter 2 x pull x e-folds since first weight = 2e-4; by its own height at most
    1.8e-13 a
    year; the Moon allows 2.4e-14 a year, 3.3e-4 in our sky's age; swinging once a year as all dark matter: 4e-11"""
    drive = 2 * A2 * (math.log(3400) - .4)
    own = math.sqrt(2 * A2) * math.sqrt(3 * .13 * .69) * H0 * YR
    moon = MOON * AGE
    yr = 2 * math.sqrt(A2) * math.sqrt(8 * PI * G * 7.1e-22) / (2 * PI / YR) * (1 if not m("s17") else 100)
    return near(drive, 1.9e-4, .03) and near(own, 1.8e-13, .05) and near(moon, 3.3e-4, .02) and near(yr, 3.9e-11, .04)


def s18():
    """a held one (reach under 39 um): what weighs moves it by 8 pi G x pull x weight x reach^2/c^2: under 2e-61 now,
    5e-17 in
    a star of neutrons"""
    f = lambda rho: 8 * PI * G * rho * (38.6e-6) ** 2 / C ** 2 * (1 if not m("s18") else 1e6)
    now = 3 * H0 ** 2 / (8 * PI * G)
    return f(now) < 3e-61 and f(5e17) < 5e-17 and near(f(5e17), 1.39e-17, .02)


def s19():
    """729's sheet of just the least push: a free slide of 1/N in all, pull 1/(3N); the Sun's light asks N over
    2.7e4; so l may
    slide 3.8e-5 in all.  Near a weight a free field moves l by 2 x pull x depth of the well: Earth 1.7e-14, Sun 5e-11"""
    n = 1 / (3 * A2) if not m("s19") else 1 / A2
    e, s = 2 * A2 * 6.96e-10, 2 * A2 * 2.12e-6
    return near(n, 2.67e4, .01) and near(1 / n, 3.75e-5, .01) and near(e, 1.74e-14, .01) and near(s, 5.3e-11, .01)


def s20():
    """light's strength: 1/e^2 is the sum of light's room through our plane, whose thickness goes as l (729); so the best
    clocks hold l to 3.2e-18 a year, 4.4e-8 in all"""
    room_ = lambda q: quad(lambda z: 1 / math.cosh((q if not m("s20") else 1) * z) ** 2, 0, 40 / q)[0]
    p = math.log(room_(1.0) / room_(2.0)) / math.log(2)
    return near(p, 1, 1e-6) and near(CLOCK * AGE, 4.4e-8, .01)


# ---- 4. what holds it ------------------------------------------------------------------------------------------------
def s21():
    """pull held: a wall's reach need move by a^2/(3 l^2) of l's share only"""
    ok = True
    from mpmath import mp, mpf, sqrt
    mp.dps = 90
    for x in ELL:
        for w in WALL:
            _, a, _, eps = shape(x, w)
            K = 1 / mpf(x) ** 2 + 3 / mpf(a) ** 2
            a2 = sqrt(3 / (K - 1 / (mpf(x) * mpf("1.008")) ** 2))
            ok &= near(float((a2 - a) / a), -eps * (.008 if not m("s21") else .8), .02)
    v = [shape(x, w)[3] for x in ELL for w in WALL]
    return (ok and all(near(p, q, .01) for p, q in zip(v, (5.47e-35, 8.41e-34, 1.37e-40, 2.10e-39)))
            and near(v[0] * .008, 4.4e-37, .01) and near(v[3] * .008, 1.7e-41, .02))


def s22():
    """our flat sky, our push held, asks a wall's push steady to 4e-106 to 7e-105; 3e-103 to 4e-102: 4e67; 2e59 times
    more than l's own steadiness by the Moon.  So one flat law carries both"""
    f = lambda a: .69 * (H0 * a / C) ** 2 / 6 * (1 if not m("s22") else 9)
    v = [f(shape(x, w)[1]) for x in ELL for w in WALL]
    r = [shape(x, 1.53)[3] * MOON * AGE / f(shape(x, 1.53)[1]) for x in ELL]
    return (all(near(p, q, .03) for p, q in zip(v, (4.46e-106, 6.86e-105, 2.82e-103, 4.34e-102)))
            and near(r[0], 4.0e67, .05) and near(r[1], 1.6e59, .05))


def own_swing(ell):
    """a weightless field of gravity's stiffness, one look over a patch as wide as l: its least motion, as a share"""
    q = np.linspace(1e-6, 12, 100001)
    return math.sqrt(8 * PI * np.trapezoid(q / 2 * np.exp(-q * q), q) / (2 * PI ** 2)) * LP / ell


def s23():
    """a field of its own with gravity's stiffness that set a wall's reach would tremble by 1.4e-26; 8.6e-31 over a
    patch l
    wide, and blur l 1.6e7 to 6e9 times over, if the pull is given by itself.  (A bend trembles by one amount, great or
    small, so the shape's own trembling does no such thing: s13.)"""
    v = [own_swing(x) / shape(x, w)[3] for x in ELL for w in WALL]
    lo, hi = min(v), max(v)
    return near(lo, 1.62e7 if not m("s23") else 1.6, .02) and near(hi, 6.28e9, .02) and near(own_swing(ELL[0]),
        1.37e-26, .01)


# ---- 6. what it gives ------------------------------------------------------------------------------------------------
def s24():
    """the write asks l open by 4.6e-24; 4.2e-19 (READ): the least swing is 1,100; 1.7e12 times short; the hint asks
    0.8 in 100
    at 5 cm: 270,000 times more than the depth gives there"""
    r = [q * x / (swing() * LP) for q, x in zip((4.6e-24, 4.2e-19), ELL)]
    h = .008 / extra(.05 / ELL[1], m("s24"))
    return near(r[0], 1143, .02) and near(r[1], 1.66e12, .02) and near(h, 2.67e5, .01)


def s25():
    """dark energy by 665's law goes as one over l^4: one tenth in it is 2.5 in 100 of l"""
    v = 1 - 1.1 ** (-.25 if not m("s25") else -1)
    return near(v, .0235, .01)


CHECKS = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21,
    s22, s23, s24,
          s25]

LEAN_BROKEN = [                                                  # each must be refused
    ("(s * P) * (2 * l * a3) = P * (2 * (s * l) * a3)", "(s * P) * (2 * l * a3) = P * (2 * l * a3)"),
    ("(h2 : P' * l' = T) (hl : l < l') (hp : 0 < P') : P' < P", "(h2 : P' * l' = T) (hl : l < l') (hp : 0 < P') : P < "
        "P'"),
    ("p' - p = 3 * (w - w')", "p' - p = w - w'"),
    ("(h : K' = p + 3 * w') : p + 3 * w' - K' = 0", "(h : K' = p + 3 * w') : p + 3 * w - K' = 0"),
    ("(p + d) + 3 * w - K = d", "(p + d) + 3 * w - K = 0"),
    ("(hg : 0 < G r') : D r ≤ D r'", "(hg : 0 < G r') : D r' ≤ D r"),
    ("(s * m2) * P = m2 * (s * P)", "(s * m2) * P = s * m2 * (s * P)"),
    ("∀ q ∈ cell, q = q0", "∀ q ∈ cell, q = q0 + 1"),
]


def lean(path):
    exe = "/root/sci/bin/lean/lean"
    r = subprocess.run([exe, path], capture_output=True, text=True, timeout=55)
    return r.returncode == 0 and "sorry" not in r.stdout, r.stdout[:400]


def run_lean():
    src = os.path.join(HERE, "Slide934.lean")
    ok, out = lean(src)
    print("Slide934.lean:", "passes" if ok else "FAILS " + out)
    text, bad = open(src).read(), 0
    with tempfile.TemporaryDirectory() as td:
        for i, (a, b) in enumerate(LEAN_BROKEN):
            assert text.count(a) == 1, a
            p = os.path.join(td, "b%d.lean" % i)
            open(p, "w").write(text.replace(a, b))
            good, _ = lean(p)
            bad += not good
    print("broken copies refused: %d of %d" % (bad, len(LEAN_BROKEN)))
    return ok and bad == len(LEAN_BROKEN)


# ---- the page's numbers ----------------------------------------------------------------------------------------------
def sci(s):
    return float(s.replace(",", ""))


def words():
    page = open(os.path.join(HERE, "..", "SLIDE-934.md")).read()
    flat = re.sub(r"\s+", " ", page.replace("**", "").replace("*", ""))
    sw = swing()
    sh = {(x, w): shape(x, w) for x in ELL for w in WALL}
    ends = [.70866 * sh[x, w][2] / LP for x in ELL for w in WALL]
    eps = [sh[x, w][3] for x in ELL for w in WALL]
    y = [push(x) for x in ELL]
    heat = [(v * 30 / (PI ** 2 * 106.75) * (HB * C) ** 3) ** .25 / EV / 1e12 for v in y]
    want = [
        ("a sixth of our Planck length", [1 / 6], [sw]),
        (r"by 4e-27; 2.5e-31 of itself", [4e-27, 2.5e-31], [sw * LP / x for x in ELL]),
        (r"the Planck length by 2e-27; 1.3e-31", [2e-27, 1.3e-31], [sw * LP / x / 2 for x in ELL]),
        (r"8e-72; 2e-63", [8e-72, 2e-63], [RHO_L / v for v in y]),
        (r"2.4e-14 a year", [2.4e-14], [MOON]),
        (r"3 parts in 10,000", [3e-4], [MOON * AGE]),
        (r"7e-19 a year, 9e-9", [7e-19, 9e-9], [6.8e-19, 6.8e-19 * AGE]),
        (r"1.26; 1.62", [1.26, 1.62], [1 + extra(1), 1 + extra(1, True)]),
        (r"420; 850", [420, 850], [1 + extra(1e-3), 1 + extra(1e-3, True)]),
        (r"1.12; 1.27", [1.12, 1.27], [(1 + extra(1)) ** .5, (1 + extra(1, True)) ** .5]),
        (r"21; 29", [21, 29], [(1 + extra(1e-3)) ** .5, (1 + extra(1e-3, True)) ** .5]),
        (r"0.79; 0.62", [.79, .62], [1 / (1 + extra(1)), 1 / (1 + extra(1, True))]),
        (r"0.0024; 0.0012", [.0024, .0012], [1 / (1 + extra(1e-3)), 1 / (1 + extra(1e-3, True))]),
        (r"3e8 to 5e8; 8e9 to 1.4e10", [3e8, 5e8, 8e9, 1.4e10], [v * f for v, f in zip(ends, (1.54, 1.26) * 2)]),
        (r"2.2, 7.4 and 28 in 100", [2.2, 7.4, 28], [100 * extra(r / ELL[1]) for r in (52e-6, 25e-6, 10e-6)]),
        (r"6, 19 and 66", [6, 19, 66], [100 * extra(r / ELL[1], True) for r in (52e-6, 25e-6, 10e-6)]),
        (r"8e-52; 3e-60", [8e-52, 3e-60], [41 / 10 / PI * (LP / x) ** 2 for x in ELL]),
        (r"5e51; 1.4e60", [5e51, 1.4e60], [PI * (x / LP) ** 2 for x in ELL]),
        (r"0.35 of ours", [.35], [room(math.sqrt(3))]),
        (r"1.7 times ours", [1.7], [room(math.sqrt(3)) ** -.5]),
        (r"546; 4.3 TeV", [546, 4.3], heat),
        (r"7e-18; 1.2e-13 s", [7e-18, 1.2e-13], [3.294 * x / C for x in ELL]),
        (r"1e-36; 3e-28", [1e-36, 3e-28], [PI ** 2 / 30 * 10.75 * (1e6 * EV) ** 4 / (HB * C) ** 3 / v for v in y]),
        (r"3e-28; 8e-20", [3e-28, 8e-20], [2.3e17 * C * C / v for v in y]),
        (r"8,900 times", [8900], [1 / 9 / A2]),
        (r"0.0087", [.0087], [math.sqrt(6 * A2)]),
        (r"4e-11", [4e-11], [2 * math.sqrt(A2) * math.sqrt(8 * PI * G * 7.1e-22) / (2 * PI / YR)]),
        (r"2 in 10,000", [2e-4], [2 * A2 * (math.log(3400) - .4)]),
        (r"4 in 100,000", [4e-5], [3 * A2]),
        (r"1.7e-14", [1.7e-14], [2 * A2 * 6.96e-10]),
        (r"5e-11", [5e-11], [2 * A2 * 2.12e-6]),
        (r"5e-35 to 8e-34; 1.4e-40 to 2.1e-39", [5e-35, 8e-34, 1.4e-40, 2.1e-39], eps),
        (r"4e-37 to 7e-36; 1.1e-42 to 1.7e-41", [4e-37, 7e-36, 1.1e-42, 1.7e-41], [.008 * v for v in eps]),
        (r"4e-106 to 7e-105; 3e-103 to 4e-102", [4e-106, 7e-105, 3e-103, 4e-102],
         [.69 * (H0 * sh[x, w][1] / C) ** 2 / 6 for x in ELL for w in WALL]),
        (r"1.6e7 to 6e9 times", [1.6e7, 6e9], [min(own_swing(x) / sh[x, w][3] for x in ELL for w in WALL),
                                              max(own_swing(x) / sh[x, w][3] for x in ELL for w in WALL)]),
        (r"the trembling is 1,100; 1.7e12 times short", [1100, 1.7e12], [q * x / (sw * LP) for q, x in zip((4.6e-24,
            4.2e-19), ELL)]),
        (r"190,000 times", [190000], [.0057 / extra(.05 / ELL[1])]),
        (r"1.73 to 3.43", [1.73, 3.43], [sh[ELL[0], w][1] / sh[ELL[0], w][2] for w in WALL]),
        (r"2.5 in 100", [2.5], [100 * (1.1 ** .25 - 1) / 1.0]),
        (r"8e-5", [8e-5], [MOON * AGE / 4]),
    ]
    bad = 0
    for text, nums, vals in want:
        t = re.sub(r"\s+", " ", text)
        if t not in flat:
            print("NOT ON THE PAGE:", text)
            bad += 1
            continue
        if len(nums) != len(vals) or any(abs(a - b) > .13 * abs(b) for a, b in zip(nums, vals)):
            print("DOESN'T FIT:", text, vals)
            bad += 1
    lines = page.split("\n")
    long_ = [i + 1 for i, s in enumerate(lines) if len(s) > 121 and not s.startswith("|")]
    n = len(lines) - (lines[-1] == "")
    last = page[page.rindex("**For M, in plain words.**"):]
    w = len(last.replace("**For M, in plain words.**", "").split())
    rest = re.findall(r"(?i)\b(?:motionless|undisturbed|static)\b", page)
    print("%d numbers tried, %d bad; %d lines, too long: %s; last part %d words; words not ours: %s" % (len(want),
        bad, n, long_, w,
                                                                                                       rest))
    return not bad and not long_ and n <= 120 and w <= 150 and not rest


def numbers():
    for f in CHECKS:
        print(f.__name__, " ".join(f.__doc__.split()))
    for x in ELL:
        for w in WALL:
            l5, a, l8, e = shape(x, w)
            print("l %.3e  a %.2e  l8 %.2e  a/l8 %.2f  left of the pull %.2e  end of the slide %.2e l_P" % (
                x, a, l8, a / l8, e, .70866 * l8 / LP))


def main():
    global MUT
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "--selftest":
        r = [(f.__name__, bool(f())) for f in CHECKS]
        for n, v in r:
            print(n, "ok" if v else "FAILS")
        print("%d of %d" % (sum(v for _, v in r), len(r)))
        sys.exit(0 if all(v for _, v in r) else 1)
    if arg == "--mutants":
        c = 0
        for f in CHECKS:
            MUT = f.__name__
            v = bool(f())
            c += not v
            if v:
                print("NOT CAUGHT", MUT)
        print("broken copies caught: %d of %d" % (c, len(CHECKS)))
        sys.exit(0 if c == len(CHECKS) else 1)
    if arg == "--words":
        sys.exit(0 if words() else 1)
    if arg == "--lean":
        sys.exit(0 if run_lean() else 1)
    numbers()


if __name__ == "__main__":
    main()
