#!/usr/bin/env python3
"""builda_1031.py -- item 1031, builder A: positions 1.1 to 1.3, 2.1 to 2.3, and the ten old names. Own code.

  --selftest   a01 to a20      --mutants   broken copies, each caught by its own check
  --write      writes BUILDA-1031.tsv       --table   prints the verdicts       --words   each old text stands once

Lengths in m, times in s. Each sum takes one arrangement, held fixed for the sum. LOOSE: nothing ties n's sheet to ours;
KEPT: something holds the folds between them as they are. Mended by the second reader X1: a19, a20, rows of 2.1, 2.3. 'Folds' e: clocks there run e^e times slower than ours.
Pairs: l = 0.667 nm; 10.607 um.
"""
import math
import os
import sys

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCK = HERE
G, C, HB = 6.67430e-11, 2.99792458e8, 1.054571817e-34
EV, U = 1.602176634e-19, 1.66053907e-27
LP = math.sqrt(HB * G / C ** 3)
ELL = (0.667e-9, 10.607e-6)
H0, OL, OM = 67.4e3 / 3.0857e22, .685, .315
LSKY = C / (H0 * math.sqrt(OL))                       # our sky's radius once only the dark energy is left
YEAR, LN2 = 3.15576e7, math.log(2)
NBODY, GRAINS = 2.5e28, 4.2e28                       # bits and protons with neutrons of a body (record)
SUN, RSUN, EARTH, REARTH = 1.989e30, 6.957e8, 5.972e24, 6.371e6
SOFT, ROCK = (1e3, 1e4), 1e8                         # Pa: flesh gives; rock breaks (record)
MUT = ""
OUT = {}


def m(name):
    return MUT == name


# ---- the growth of a laid sheet ---------------------------------------------------------------------------------------
def most(size, strength, rho=1e3):
    """e-folds a second that a rod of this size bears: strength = rho H^2 L^2 / 8"""
    return math.sqrt((8 if not m("a01") else 80) * strength / rho) / size


def folds_of(h):
    return math.log(h * LSKY / C)


def chain(size, stiff, rho, h, n=600):
    """a row of beads and springs on a growing sheet: its slowest stretch's rate squared (above nought: it runs away)"""
    dx = size / n; k = stiff / (rho * dx * dx)
    d = np.full(n, 2 * k - h * h); d[0] = d[-1] = k - h * h
    w = eigh_tridiagonal(d, np.full(n - 1, -k), select="i", select_range=(0, 1), eigvals_only=True)
    return -w[1]                                      # w[0] is the whole rod going along


def a01():
    """kept: flesh gives from 41.4 to 42.5 folds. Two roads: the pull in a still rod; a rod that runs away by itself"""
    one = [most(1.7, s) for s in SOFT]
    two = [brentq(lambda h: chain(1.7, s, 1e3, h), .1, 100) for s in SOFT]
    a, b = [folds_of(x) for x in one], [folds_of(x) for x in two]
    OUT["rate"] = one; OUT["folds"] = a; OUT["folds2"] = b; OUT["tough"] = [folds_of(most(1.7, s)) for s in (1e5, 1e6)]
    ok = all(abs(x / (math.pi / 1.7 * math.sqrt(s / 1e3)) - 1) < 5e-3 for x, s in zip(two, SOFT))
    return ok and abs(a[0] - 41.36) < .02 and abs(a[1] - 42.51) < .02 and max(abs(x - y) for x, y in zip(a, b)) < .15, \
        "%.2f to %.2f /s, folds %.2f to %.2f; by itself %.2f to %.2f; gristle %.1f to %.1f" % (*one, *a, *b, *OUT["tough"])


def own_rate(push, k1, k2):
    """a sheet between bends k1 and k2: k2 root(1 + (H/k2)^2) - k1 root(1 + (H/k1)^2) = push. No depth stands in it"""
    f = lambda h: math.sqrt(k2 * k2 + h * h) - math.sqrt(k1 * k1 + h * h) - push
    return brentq(f, 0, 1e3 * k2)


def a02():
    """a sheet's own push sets its growth; a leaning one grows if it pushes UNDER the fit, an own top if it pushes over"""
    lean = own_rate((2 - 1) * (1 - 1e-4), 1., 2.)     # bends 1 and 2
    want = math.sqrt(1e-4 * 2 * 1 * 2)                # miss = H^2/(2 k1 k2)
    top = math.sqrt(((2 * (1 + 1e-4)) / 2) ** 2 - 1)  # both bends 1, push 2 root(1 + H^2)
    ok = abs(lean / want - 1) < 1e-3 and abs(top / math.sqrt(2e-4) - 1) < 1e-3
    half = 4 if not m("a02") else 40
    miss = [[(h * l / C) ** 2 / half for h in OUT["rate"]] for l in ELL]
    ours = [(C / LSKY * l / C) ** 2 / 2 for l in ELL]
    OUT["miss"] = miss; OUT["ours miss"] = ours
    return ok and abs(miss[0][0] / 3.43e-36 - 1) < .01 and abs(miss[1][1] / 8.66e-27 - 1) < .01, \
        "push may miss the fit by %.0e to %.0e; %.0e to %.0e; ours misses by %.0e; %.0e" % (*miss[0], *miss[1], *ours)


def a03():
    """a sheet whose push fits, let alone, in our growing slices: it sinks one fold in each e-fold of ours, and by its
    own clock is past our foot after our sky's radius over e^e"""
    r0 = math.asinh(1e6)                              # our sheet, in reaches: our sky 1e6 reaches wide
    zn = 1.0; fold = []
    for t in (0., 1., 2., 3.):                        # our e-folds
        eta = 1e4 * math.exp(-t * (1 if not m("a03") else 2)); rn = math.asinh(eta / zn); fold.append(math.log(math.sinh(r0) / math.sinh(rn)))
    steps = [b - a for a, b in zip(fold, fold[1:])]
    own = []
    for e in (13., 50.):
        sh = LSKY * math.exp(-e)                      # its warp, as a radius
        own.append([(math.sqrt(sh * sh + l * l) - l) / C for l in ELL])
    OUT["to foot"] = own
    return all(abs(s - 1) < 1e-9 for s in steps) and abs(own[0][0] / YEAR / 3.96e4 - 1) < .01 and abs(own[1][0] / 1.07e-4 - 1) < .01, \
        "sinks %.6f folds an e-fold of ours; past our foot after %.1e years (13), %.1e s (50) of its own" % (steps[0], own[0][0] / YEAR, own[1][0])


def kept_rate(e):
    return C / LSKY * math.exp(e)


def a04():
    """kept: our growth, e^e times as fast. Not held, with just that push: it keeps its own growth and slides off"""
    y0 = 8.
    ok = all(abs(math.cosh(y0 - y) ** 2 - math.sinh(y0 - y) ** 2 - 1) < 1e-6 for y in (0, 3))
    own = lambda y: math.sinh(y0) / math.sinh(y0 - y)  # growth there over ours
    ok &= abs(math.log(own(3.)) - 3) < 1e-2 and own(3.) > 1
    # let alone: a round sheet z = -b (T - s) pushed aside by s: how far off its first slice, in its own e-folds
    b = .5; off = []
    for t in (0., 1., 2., 3.):
        T = -math.exp(-t); z = -b * (T - 1e-6 * (1 if not m("a04") else math.exp(-t))); off.append(math.acosh(-T / z) - math.acosh(1 / b))
    rate = [math.log(abs(q / p)) for p, q in zip(off, off[1:])]
    root = (-3 + math.sqrt(9 + 16)) / 2                # x^2 + 3x - 4 = 0: print's weight squared, -4 H^2
    return ok and all(abs(r - root) < 1e-3 for r in rate), "own growth e^e times ours if kept; let alone it slides off e-fold by e-fold"


# ---- the pull of a loose sheet ----------------------------------------------------------------------------------------
def loose(s):
    """pull between bodies on a loose sheet that leans, bends b and b/|s|, in our gravity: (2/3)/(1 - |s|)"""
    return (2 / 3 if not m("a05") else 1 / 3) / (1 - abs(s))


def a05():
    """three roads to a loose sheet's pull: a still body's (own sum); dust let go (the jump law as it stands); 839's C6"""
    k1, k2 = 1., 2.; gap = 1 / k1 - 1 / k2
    still = loose(k1 / k2)                             # G5 over l is our gravity
    # dust M on the sheet, at rest at r = 1, then let go; K = 8 pi G5
    K, M = 1., 1e-6
    rhs = k2 - K / 3 * (3 * (k2 - k1) / K + M); mu = k1 * k1 - rhs ** 2
    f = lambda v2, r: math.sqrt(k2 ** 2 * r * r + v2) - math.sqrt(k1 ** 2 * r * r + v2 - mu / r ** 2) - K / 3 * (3 * (k2 - k1) / K * r + M / r ** 2)
    r = .9999; fall = brentq(lambda v2: f(v2, r), 0, 1e-3) / 2 / (1 - r)
    fromdust = fall / (4 * math.pi / 3 * M) * 8 * math.pi / K / 3      # a loose field's even dust falls 3 times as hard
    a, b = 1., gap / 2; R = math.exp(26.)              # record's two-slope law: bends 1 above and 1 between, 2 past it
    c6 = (1 + a * R / (3 * b)) / (a * R - b)
    # print's two planes: k2 = -k1, number 3/2 (e^-2d - 1)
    d = 2.; V = (1 - math.exp(-2 * d)) * math.exp(2 * d); mine = (4 / 3) / V + (2 / 3) / 2
    bd = 1.5 * (math.exp(-2 * d) - 1); theirs = (1 / V) * (1 + 1 / (3 + 2 * bd))
    OUT["loose"] = still
    ok = abs(still - 4 / 3) < 1e-9 and abs(fromdust / still - 1) < 1e-3 and abs(c6 / still - 1) < 1e-9 and abs(mine / theirs - 1) < 1e-9
    return ok, "loose: %.4f, %.4f, %.4f of our gravity at any depth; print's two planes come out again" % (still, fromdust, c6)


def extra(x, s):
    """for our own sheet: what a loose neighbour's gap adds to the pull on bodies, over light's share; x = e^(-2e)"""
    V = .5 + (1 - x) / 2 + x * abs(s) / 2 * (1 if not m("a06") else .2)             # room, our length one; past n the reach is |s|
    return ((4 / 3) / V - 1 / 3) * V - 1


def a06():
    """a loose neighbour near us would bend light wrongly: 3.1 folds are the least; the level strip fails by a third"""
    far = brentq(lambda e: extra(math.exp(-2 * e), .5) - 1 / (3 + 2 * 3000), 0, 20)
    near = 1 / 3                                       # level strip: no cancelling part at all
    deep = [extra(math.exp(-26), .5)]
    half = extra(.5, .5)
    OUT["near"] = (far, near, half)
    return abs(far - 3.1) < .1 and near > 1e3 / 6003 and abs(half - .0417) < .001 and deep[0] < 1e-11, \
        "loose only from %.1f folds down; a level strip gives 1/3; half our gravity, loose, 1 in %.0f" % (far, 1 / half)


def a07():
    """a loose sheet with a fitting push and dust: H^2 = A/r^4 - B/r^3; its whole life, as thin at its widest as we are"""
    dust = 4 if not m("a07") else 1
    w = math.sqrt(dust * OM) * H0
    num = 2 * quad(lambda u: 2 * (1 - u * u), 0, 1)[0]  # r = 1 - u^2
    OUT["loose life"] = num / w / YEAR
    return abs(num - 8 / 3) < 1e-9 and abs(num / w / YEAR / 3.45e10 - 1) < .01, "life %.1e years" % (num / w / YEAR)


def a08():
    """2.2: who holds it. The gap as told, the record's holder's gap, the drift of a loose pair, a star's dent"""
    r = [hole(5, l)[0] for l in ELL]
    told = (1.7e-17, 4.2e-16); holder = ((5e-4, .28), (3e-3, .014))
    drift = []; dent = []
    for l, gap in zip(ELL, told):
        acc = 8 * math.pi * G * l * (OM * 3 * H0 ** 2 / (8 * math.pi * G)) * 1.25 / 3
        drift.append(math.sqrt(2 * gap / acc) / YEAR); dent.append(2 / 3 * G * SUN / (RSUN * C * C) * l / gap)
    if m("a08"): told = tuple(t / 10 for t in told)
    OUT["2.2"] = ([t / x for t, x in zip(told, r)], [[h * x for h in hh] for hh, x in zip(holder, r)], drift, dent)
    ok = all(1.9 < t / x < 2.1 for t, x in zip(told, r)) and abs(drift[0] / 5.2e6 - 1) < .02 and 50 < dent[0] < 60
    return ok, "told %.1f; %.1f radii off; holder %.0e to %.0e; %.0e to %.0e m; loose it is off in %.0e; %.0e years; the Sun's dent %.0f; %.0e gaps" % (
        *OUT["2.2"][0], *OUT["2.2"][1][0], *OUT["2.2"][1][1], *drift, *dent)


# ---- holes ------------------------------------------------------------------------------------------------------------
def hole(D, l, g=1., N=NBODY):
    """radius, energy of an empty round hole with room for N bits; D = 5: small beside l; D = 4: wide, gravity g"""
    if D == 5:
        r = (4 * LN2 * N * LP ** 2 * l / (2 * math.pi ** 2)) ** (1 / 3); k = 3 / 4
    else:
        r = math.sqrt(N * LN2 * LP ** 2 * g / math.pi); k = 1 / 2
    if m("a09"): r *= 1.1
    return r, k * N * LN2 * HB * C / math.pi / r


def a09():
    """the hole of a body's README by n's own rulers at all six: five-way at five of them, wide at 1.2"""
    five = [hole(5, l) for l in ELL]; wide = hole(4, ELL[0], 1e15)
    # a second road for the energy: the five-way law weight = 3 pi c^2 r^2/(8 G5)
    two = [3 * math.pi * C ** 4 * r * r / (8 * G * l) for (r, _), l in zip(five, ELL)]
    own = [l / 1e15 for l in ELL]
    OUT["hole"] = (five, wide)
    ok = all(abs(t / E - 1) < 1e-6 for t, (_, E) in zip(two, five)) and abs(wide[1] / (C ** 4 * wide[0] / (2 * G * 1e15)) - 1) < 1e-6
    return ok and wide[0] > 1e4 * max(own) and abs(five[0][0] / 8.5e-18 - 1) < .01, \
        "%.1e; %.1e m, %.1e; %.1e J; at 1.2 %.1e m, %.1e J" % (five[0][0], five[1][0], five[0][1], five[1][1], *wide)


# ---- the two edges of our own region ----------------------------------------------------------------------------------
WEAK = math.exp(-100)


def a10():
    """1.3: gravity runs five ways out to its own reach, so near by it is not 4e-44 of ours; clumps, firm things"""
    reach = [l / WEAK for l in ELL]
    pull = lambda l, r: 8 / (3 * math.pi) * l / r      # beside ours
    if m("a10"): pull = lambda l, r: WEAK
    at = [[pull(l, r) for r in (1.7, RSUN)] for l in ELL]
    rng = np.random.default_rng(1); p = rng.normal(size=(400000, 3)); p /= np.linalg.norm(p, axis=1)[:, None]
    p *= rng.random(400000)[:, None] ** (1 / 3); mean = float(np.mean(1 / np.sum((p[::2] - p[1::2]) ** 2, axis=1)))
    wide = [ROCK / (math.pi / 2 * 8 / (3 * math.pi) * G * l * 2650 ** 2) for l in ELL]
    border = 5 / 3 - (1 + 2 / 3)                       # a gas of slow grains against a pull energy 1/r^2: just on the border
    OUT["1.3"] = (reach, at, wide)
    ok = abs(mean / 2.25 - 1) < .02 and abs(border) < 1e-12 and max(a[1] for a in at) < 1e-5 and all(w < x for w, x in zip(wide, reach))
    return ok and abs(at[0][0] / 3.3e-10 - 1) < .02 and abs(at[1][0] / 5.3e-6 - 1) < .02, \
        "own reach %.0e; %.0e m; at a body's size %.0e; %.0e of ours, at a star's %.0e; %.0e; rock holds to %.0e; %.0e m" % (
            *reach, at[0][0], at[1][0], at[0][1], at[1][1], *wide)


def burnt(T, l, g=WEAK):
    """how many times over hydrogen is used up from T down, in a slow start (rate recalled: the plain p + p law)"""
    sig = 3 * C ** 2 / (4 * math.pi * G * l * l / g)

    def f(x):
        t = math.exp(x); t9 = t / 1e9; rr = 1.68 * 7.5657e-16 * t ** 4 / C ** 2
        H = math.sqrt(8 * math.pi * G * g / 3 * rr * (1 + rr / (2 * sig)))
        rate = 4.01e-15 * t9 ** (-2 / 3) * math.exp(-3.380 * t9 ** (-1 / 3)) * (1 + .123 * t9 ** (1 / 3) + 1.09 * t9 ** (2 / 3) + .938 * t9)
        return 1.5 * .75 * .0493 * 3 * H0 ** 2 / (8 * math.pi * G) * (t / 2.725) ** 3 * 1e-3 * rate / H
    return quad(f, math.log(1e5), math.log(T), limit=300, points=[math.log(T) - .5])[0]


def a11():
    """1.3: what a warm start leaves: hydrogen only if it was cool enough, and nothing heavy beside it"""
    hot = brentq(lambda T: burnt(T, ELL[0]) - 1, 1e7, 1e8); big = burnt(1e9, ELL[1]); us = burnt(1e9, ELL[0], 1.)
    if m("a11"): hot *= 3
    OUT["burn"] = (hot, big)
    sky = 4 / 3 * math.pi * LSKY ** 3 * OM * .157 * 3 * H0 ** 2 / (8 * math.pi * G) / U
    OUT["share"] = GRAINS / sky                        # of a sky no wider than ours, what one body takes
    return 3.5e7 < hot < 4.5e7 and .1 < big < .2 and us < 1e-15, \
        "half the hydrogen gone if it began over %.0e K at the small l; %.0f in 100 by 1e9 K at the large; with our gravity %.0e; a body takes 1 part in %.0e of such a sky" % (hot, 100 * big, us, sky / GRAINS)


def a12():
    """1.2: what still holds there: soft things, rock; and its stars, by the plain scaling"""
    g = 1e15; ball = lambda S, rho: math.sqrt(S / (2 * math.pi / 3 * G * g * rho * rho))
    if m("a12"): g = 1e13
    soft = [2 * ball(s, 1e3) for s in SOFT]; rock = 2 * ball(ROCK, 2650); kg = 4 / 3 * math.pi * (rock / 2) ** 3 * 2650
    star = (SUN * g ** -1.5, RSUN * g ** -.5, 1e10 * YEAR / g)
    body = [s / (2 * math.pi / 3 * G * 1e6 * (3 * 70 / (4 * math.pi * 1e3)) ** (2 / 3)) for s in SOFT]
    OUT["1.2"] = (soft, rock, kg, star, body)
    return 1.6e-4 < soft[0] < 1.8e-4 and 5.2e-4 < soft[1] < 5.5e-4 and rock > 1e-3 and 5e7 < star[0] < 7e7 and 1e8 < body[0] < 2e8, \
        "soft things to %.2f to %.2f mm, rock to %.0f mm, %.0f g; a star %.0e kg, %.0f m, %.0f min; a body bears %.0e to %.0e" % (
            soft[0] * 1e3, soft[1] * 1e3, rock * 1e3, kg * 1e3, star[0], star[1], star[2] / 60, *body)


def a13():
    """2.1 and 2.3 if kept: growth, widest thing, how many grains its sky holds as thin as ours"""
    res = {}
    for k, e in (("2.1", 13.), ("2.3", 50.)):
        H = kept_rate(e if not m("a13") else e - 5); R = C / H
        soft = [math.sqrt(8 * s / 1e3) / H for s in SOFT]; rock = math.sqrt(8 * ROCK / 2650) / H
        n = 4 / 3 * math.pi * R ** 3 * OM * .157 * 3 * H0 ** 2 / (8 * math.pi * G) / U     # atoms a seventh of all matter
        res[k] = (H, 1 / H, R, soft, rock, n)
    OUT["kept"] = res
    a, b = res["2.1"], res["2.3"]
    return a[5] > GRAINS > b[5] and 2.9e-4 < b[3][0] < 3.1e-4 and .055 < b[4] < .062 and abs(a[1] / YEAR / 3.96e4 - 1) < .01, \
        "2.1: %.1e years, sky %.0e m, %.0e grains; 2.3: %.1e s, %.1e m, soft to %.2f to %.2f mm, rock %.0f mm, %.0e grains" % (
            a[1] / YEAR, a[2], a[5], b[1], b[2], b[3][0] * 1e3, b[3][1] * 1e3, b[4] * 1e3, b[5])


# ---- the CAN ----------------------------------------------------------------------------------------------------------
# g: pull at a body's size over ours; grow: own e-folds a second; owe: premises owed; stuff: grains; elem: elements
CASES = {
    "1.1": dict(g=1., grow=C / LSKY),
    "1.2": dict(g=1e15, grow=0., elem=None),
    "1.3": dict(g=5.3e-6, grow=0., elem=None),
    "2.1 loose": dict(g=4 / 3, grow=0., al=.65, owe=["KIND"], elem=None),
    "2.1 kept": dict(g=math.exp(-26), grow=kept_rate(13.), al=.65, owe=["KIND", "KEPT"], elem=None),
    "2.2 kept": dict(g=1., grow=C / LSKY),
    "2.3 loose": dict(g=4 / 3, grow=0., owe=["KIND", "LATER"], elem=None),
    "2.3 kept": dict(g=math.exp(-100), grow=kept_rate(50.), owe=["KIND", "KEPT"], elem=None, stuff=None),
}
OLD = {"y(n)": dict(al=.305, elem=False), "z(n)": {}, "a(n)": dict(q=2), "b(n)": dict(al=.197, elem=False), "c(n)": {}, "d(n)": dict(g=.5),
       "e(n)": dict(al=.305), "2b": dict(g=2., lasts=4e-18), "2c": dict(g=2., lasts=4e-18), "2P": dict(g=2., lasts=4e-18)}
THINGS = {                                             # size, own-weight bound on gravity, speed it bears, light's top, needs hydrogen, grains
    "body": (1.7, 1.1e8, math.sqrt(8.), 1.3, True, GRAINS), "cell": (1.2e-4, 1.1e8 * (.52 / 1.2e-4) ** 2, math.sqrt(8.), 1.3, True, 2e18),
    "water": (1e-10, 1e30, math.sqrt(4.8 * EV / U), 1.78, True, 18), "amino": (5e-10, 1e30, math.sqrt(2 * 3.6 * EV / (45 * U)), 1.78, True, 89),
    "grain": (1e-3, 3e17, math.sqrt(8 * ROCK / 2650), 2.2, False, 1e21)}


def can(d, thing, strict=True):
    """the ten, in order: (name, True/False/None, number)"""
    size, heavy, speed, top, hyd, _ = THINGS[thing]; al, me = d.get("al", 1.), d.get("me", 1.); owe = d.get("owe", [])
    R = [("HOLD", None if owe else True, ", ".join(owe)), ("WAYS", True, "four"), ("WHOLE", d.get("q", 1) == 1 or not hyd, "1 in %d" % d.get("q", 1)),
         ("CORES", al < top, "%.2f" % al), ("LASTS", 1.29333 - (al - 1) - .511 * me > 0 or not hyd, "%.2f MeV" % (1.29333 - (al - 1) - .511 * me)),
         ("SHAPE", me / 1836.15 < 1 / 250, ""), ("COLD", d.get("T", 2.7) < 310 * al ** 2 * me, "")]
    pull = d.get("g", 1.) / al
    R.append(("WEIGHT", pull < (heavy if not m("weight") else 1e30), "%.0e against %.0e" % (pull, heavy)))
    sky = d.get("grow", 0.) * size / al / me < speed * al * math.sqrt(me) and d.get("lasts", 1e9) > size / C
    if m("sky"): sky = True
    R.append(("SKY", sky, "%.0e m/s against %.0e" % (d.get("grow", 0.) * size, speed)))
    st = d.get("stuff", True)
    if st is True and strict and thing in ("body", "cell"): st = d.get("elem", True)
    R.append(("STOCK", st if thing in ("body", "cell") or st is not None else True, ""))
    return R


def verdict(d, thing, strict=True):
    R = can(d, thing, strict); bad = [x for x in R if x[1] is False]; owed = [x for x in R if x[1] is None]
    if bad: return "no", bad[0][0], bad[0][2]
    return ("open", ", ".join(x[2] or x[0] for x in owed), "") if owed else ("yes", "", "")


def a14():
    """the verdicts for a body, by both readings of STOCK; where the frame is overturned"""
    got = {k: (verdict(d, "body")[:2], verdict(d, "body", False)[:2]) for k, d in CASES.items()}
    want = {"1.1": ("yes", "yes"), "1.2": ("no", "no"), "1.3": ("open", "yes"), "2.1 loose": ("open", "open"), "2.1 kept": ("open", "open"),
            "2.2 kept": ("yes", "yes"), "2.3 loose": ("open", "open"), "2.3 kept": ("no", "no")}
    OUT["got"] = got
    ok = all((got[k][0][0], got[k][1][0]) == want[k] for k in want) and got["2.3 loose"][1][1] == "KIND, LATER" and got["2.1 loose"][1][1] == "KIND"
    ok &= got["1.2"][0][1] == "WEIGHT" and got["2.3 kept"][0][1] == "SKY" and got["1.3"][0][1] == "STOCK"
    for t in ("water", "amino", "grain"):
        ok &= [verdict(d, t)[0] for d in CASES.values()][:2] == ["yes", "yes"] and "no" not in [verdict(d, t)[0] for d in CASES.values()]
    ok &= all(verdict(CASES[k], "cell")[0] != "no" for k in ("1.1", "1.3", "2.1 kept", "2.2 kept", "2.3 kept"))
    return ok, "; ".join("%s %s %s" % (k, *v[0]) for k, v in got.items())


def a15():
    """the ten other old names: what is on record comes out again; by count and energy alone y(n) and b(n) turn"""
    got = {k: verdict(d, "body")[:2] for k, d in OLD.items()}; soft = {k: verdict(d, "body", False)[0] for k, d in OLD.items()}
    want = {"a(n)": ("no", "WHOLE"), "y(n)": ("no", "STOCK"), "b(n)": ("no", "STOCK"), "2b": ("no", "SKY"), "2c": ("no", "SKY"), "2P": ("no", "SKY")}
    if m("a15"): want["y(n)"] = ("yes", "")
    return all(got[k] == want.get(k, ("yes", "")) for k in got) and soft["y(n)"] == soft["b(n)"] == "yes" and soft["2b"] == "no", str(got)


def a16():
    """any README made like flesh: a round thing of width w bears gravity as 1/w^2 and growth as 1/w; what both edges leave"""
    soft = OUT["1.2"][0]; tiny = OUT["kept"]["2.3"][3]
    bits = lambda w: NBODY * 1e3 * math.pi / 6 * w ** 3 / 70
    egg = 1.2e-4 if not m("a16") else 1.2e-2           # a human egg cell's width (recalled)
    OUT["bits"] = ([bits(w) for w in soft], [bits(w) for w in tiny], bits(egg))
    ok = egg < soft[0] and egg < tiny[0] and bits(egg) > 1e17 and max(soft + tiny) < 1e-2
    # the law itself: bound on gravity for width w, from the body's own
    ok &= abs(OUT["1.2"][4][0] * ((6 * 70 / (1e3 * math.pi)) ** (1 / 3) / soft[0]) ** 2 / 1e15 - 1) < 1e-6
    return ok, "most bits at 1.2 %.0e to %.0e, at 2.3 kept %.0e to %.0e; a human egg cell %.0e" % (*OUT["bits"][0], *OUT["bits"][1], OUT["bits"][2])


def a17():
    """heat and hydrogen at light 0.65; the electron alone to 2.53; light at 2.1 is well inside"""
    left = 1.29333 + (.35 if not m("a17") else -.35) - .511; lim = 1.29333 / .511
    return left > 1.1 and abs(lim - 2.53) < .01 and .65 ** 2 * 310 > 100, "hydrogen has %.2f MeV to spare at 2.1; it lives under %.0f K" % (left, .65 ** 2 * 310)


def a18():
    """the table on disk is this program's"""
    try:
        t = open(os.path.join(HERE, "BUILDA-1031.tsv"), encoding="utf-8").read()
    except OSError as x:
        return False, str(x)
    if m("a18"): t += "x"
    return t == rows(), "%d rows" % (t.count("\n") - 1)


def a19():
    """X1: a loose sheet that hasn't grown lay against our plane when our sky was e^e times smaller; own time under us at most light's
    way over e^e; loose and as old as our sky it grows one e-fold in that time, and flesh gives there too, one fold farther down"""
    rad = 2.473e-5 / .674 ** 2 * (1 + .2271 * 3.046); f = lambda a: math.sqrt(rad + OM * a + (OL - rad) * a ** 4)
    way = quad(lambda a: 1 / f(a), 0, 1, limit=300)[0] / H0; x = lambda e: math.exp(e if not m("a19") else e / 2)
    age13 = quad(lambda a: a / f(a), 0, 1 / x(13.), epsabs=0)[0] / H0 / YEAR
    fl = [math.log(most(1.7, s) * way) for s in SOFT]; OUT["past"] = (way / x(13.) / YEAR, way / x(50.)); OUT["old folds"] = fl
    return 3 < age13 < 5 and abs(OUT["past"][0] / 1.04e5 - 1) < .02 and 42.2 < fl[0] < 42.5 and 43.3 < fl[1] < 43.6, \
        "13 folds: met at %.1e K, %.1f years after our start; own time under us at most %.1e years; 50: %.1e s; as old as our sky flesh gives from %.1f to %.1f folds" % (
            2.7255 * x(13.), age13, *OUT["past"], *fl)


def a20():
    """X1: a holder that beats our growth may reach half n's own sky, and nearer than that the pull is the loose one; and a plane lit by
    our own heavy field (push as ours, so s = -1/3) pulls bodies just as we do"""
    reach = [LSKY * math.exp(-e) / 2 for e in (13., 50.)]; lit = loose(1 / 3 if not m("a20") else 1 / 2); OUT["holder"] = reach
    return abs(lit - 1) < 1e-9 and 1.9e4 < reach[0] / C / YEAR < 2.1e4 and 1.5e4 < reach[1] < 1.7e4, \
        "a holder's reach under %.0f light-years at 13 folds, %.0f km at 50; lit by our own field: %.3f of our gravity" % (reach[0] / C / YEAR, reach[1] / 1e3, lit)


CHECKS = [a01, a02, a03, a04, a05, a06, a07, a08, a09, a10, a11, a12, a13, a14, a15, a16, a17, a19, a20, a18]
MUTANTS = [(f, f.__name__) for f in CHECKS if f not in (a14,)] + [(a14, "weight"), (a14, "sky")]


# ---- the table and the words to change ---------------------------------------------------------------------------------
HEAD = ["position", "question", "bare place", "a sheet there, let alone (loose)", "a sheet there, kept at its depth (KEPT)", "number, l = 0.667 nm", "number, l = 10.607 um",
        "which light (codes of KINDS-1033) and what makes it", "how sure, which check", "the frame said; what became of it"]
QS = {1: "1 amounts, and the law that lets them be", 2: "2 open directions, and what holds there", 3: "3 gravity by distance", 4: "4 light: whose, how strong, whom it binds",
      5: "5 which grains last", 6: "6 atoms, how many elements", 7: "7 the largest thing that holds, and what ends it", 8: "8 sky: warmth, growth, life", 9: "9 stock",
      10: "10 the hole for a body's README", 11: "11a CAN: a 70 kg body", 12: "11b CAN: water; one hand of an amino acid", 13: "11c CAN: a grain of 1 mm", 14: "11d CAN: a hole",
      15: "11e the richest thing a list can tell there", 16: "12 premises"}


def rows():
    o = OUT; f5, w12 = o["hole"]; r13, at, wide = o["1.3"]; soft, rock, kg, star, body = o["1.2"]; K = o["kept"]; ms = o["miss"]
    a, b = K["2.1"], K["2.3"]; far, _, half = o["near"]; told, hold, drift, dent = o["2.2"]; n = "-"
    T = []

    def put(p, q, bare, loose_, kept, s, l, light, sure, was):
        T.append([p, QS[q], bare, loose_, kept, s, l, light, sure, was])

    def same(p, q, text, s, l, light, sure, was):       # region 1: nothing to lay, bare and laid are one
        put(p, q, "as the next: nothing to lay", text, n, s, l, light, sure, was)
    holes = ("%.1e m; %.1e J" % f5[0], "%.1e m; %.1e J" % f5[1])
    BE = "B1, the electric pull between its own charges (electrons and cores); made by the charges that are there"
    # 1.1
    same("1.1", 1, "all as ours: gravity, push, light 1/137, step one to one", "1", "1", n, "measured; push misses the fit by %.0e; %.0e (a02)" % tuple(o["ours miss"]), "kept")
    same("1.1", 2, "four; in and out and three walls hold our stuff here", "0.667 nm in and out", "10.607 um", "675's field keeps our light on the plane (L061, a premise)", "measured to 52 um; WORLD", "kept")
    same("1.1", 3, "1/r^2 beyond 0.85 l, 1/r^3 nearer", "5.7e-10 m", "9.0e-6 m", n, "measured beyond 52 um; else Einstein's law", "kept")
    same("1.1", 4, "ours; binds every charge we know", "1/137", "1/137", BE + "; F2 starlight, F3 the oldest light, F7 the light of single steps", "measured", "kept")
    same("1.1", 5, "proton, electron, neutron in cores, neutrinos, light", "1.29 MeV over 0.51", "the same", n, "measured", "kept")
    same("1.1", 6, "82 of the first 90", "82", "82", "B1", "measured", "kept")
    same("1.1", 7, "clumps of galaxies, by gravity; the growth ends it", "-", "-", n, "measured", "kept")
    same("1.1", 8, "2.7 K; an e-fold in 17.5 billion years to come; no end known", "17.5e9 years", "the same", "F3, made by the heat of the start", "measured; the e-fold computed", "kept")
    same("1.1", 9, "there, made by stars", "4.2e28 grains", "the same", "F2 is paid for by it", "measured", "kept")
    same("1.1", 10, "five-way hole, small beside l", *holes, "none needed to be there; its glow is N2, its lines B3 (premise LOADED)", "computed, two roads (a09)", "kept")
    same("1.1", 11, "YES", "all ten met", "the same", "B1", "measured", "yes; kept")
    same("1.1", 12, "YES, YES", "-", "-", "B1", "measured", "yes; kept")
    same("1.1", 13, "YES", "-", "-", "B1", "measured", "yes; kept")
    same("1.1", 14, "YES", *holes, "none; gravity alone makes it", "computed (a09)", "yes; kept")
    same("1.1", 15, "a living body with its world: a planet, a star and a body in one sky", "-", "-", "B1, F2", "measured", "new")
    same("1.1", 16, "none for the body", n, n, n, n, "kept")
    # 1.2
    same("1.2", 1, "gravity 1e15 of ours, a push that fits, as much stuff as keeps our age: 1e-15 of ours", "under the most, 1.1e16 to 4.5e16", "7e18 to 2.8e19", n, "record (845)", "kept")
    same("1.2", 2, "four; its own reach is l over 1e15", "6.7e-25 m", "1.1e-20 m", "K5, kept on its plane as ours is (L061)", "computed (a09)", "kept")
    same("1.2", 3, "1/r^2 at every length that anything has", "1e15", "1e15", n, "computed", "kept")
    same("1.2", 4, "its own, as strong as ours", "1/137", "1/137", "K5: " + BE, "an amount chosen", "kept")
    same("1.2", 5, "as ours", n, n, n, "amounts as ours", "kept")
    same("1.2", 6, "82 of the first 90; atoms don't feel it", "4e-25 of an atom's hold", "the same", "B1", "computed", "kept")
    same("1.2", 7, "soft things to %.2f to %.2f mm, rock to %.0f mm and %.0f g; by bonds alone 0.07 to 6 kg (record). Its own weight ends it" % (soft[0] * 1e3, soft[1] * 1e3, rock * 1e3, kg * 1e3), "%.0e to %.0e m" % tuple(soft), "the same", "B1 bears the load", "estimate (a12)", "narrowed: the frame gave the bonds' limit only")
    same("1.2", 8, "cold; no growth of its own; as old as ours by own clocks", n, n, "K5's oldest light, if it began hot", "exact for even dust (gravity times stuff as ours)", "kept")
    same("1.2", 9, "grains enough in 3e14 m round; stars of %.0e kg, %.0f m wide each way, that last some minutes" % star[:2], "%.0e kg; %.0f s" % (star[0], star[2]), "the same", "F2 of its own, from those stars; whether cores join fast enough isn't shown", "estimate by scaling (a12)", "new")
    same("1.2", 10, "wide beside its own reach, so four-way", "%.1e m; %.1e J" % w12, "the same", "none needed", "computed (a09)", "kept")
    same("1.2", 11, "NO: WEIGHT, 1e15 against %.0e to %.0e. A yes: gravity under that, or a thing under %.2f to %.2f mm. A human egg cell (0.12 mm, recalled) bears it" % (*body, soft[0] * 1e3, soft[1] * 1e3), "1e15", "1e15", "B1 is what gives way", "estimate (a12, a14)", "no; kept, its number a little lower")
    same("1.2", 12, "YES, YES", n, n, "B1", "computed (a14)", "yes; kept")
    same("1.2", 13, "YES, 300 times under its bound", "1e15 of 3e17", "the same", "B1", "estimate", "yes; kept")
    same("1.2", 14, "YES", "%.1e m" % w12[0], "the same", "none", "computed", "yes; kept")
    same("1.2", 15, "one list for a star with its planets, %.0e kg in all, a few kilometres wide; of living things a single cell, up to %.0e to %.0e bits" % (star[0], *o["bits"][0]), n, n, "B1; F2", "estimate (a12, a16)", "new")
    same("1.2", 16, "a push that fits; no premise for the no", n, n, n, n, "kept")
    # 1.3
    same("1.3", 1, "far off gravity 3.7e-44 of ours, a push that fits, as full as we are", "over 2e-71", "over 4e-63", n, "record (845)", "kept")
    same("1.3", 2, "four for light and stuff; gravity has five as far as anything reaches", "%.0e m" % r13[0], "%.0e m" % r13[1], "K5, kept on its plane as ours is (L061)", "computed (a10)", "kept")
    same("1.3", 3, "1/r^3 all the way. So near by it isn't 4e-44 of ours: at a body's size %.0e; %.0e, at a star's %.0e; %.0e" % (at[0][0], at[1][0], at[0][1], at[1][1]), "%.1e at 1.7 m" % at[0][0], "%.1e at 1.7 m" % at[1][0], n, "computed (a10)", "mended: «3.7e-44» holds past its own reach only")
    same("1.3", 4, "its own, as strong as ours", "1/137", "1/137", "K5: " + BE + "; F7 when atoms join; no starlight (F2): no star stands", "an amount chosen; deduced", "kept, and told")
    same("1.3", 5, "as ours", n, n, n, "amounts as ours", "kept")
    same("1.3", 6, "82 of the first 90 would last", "82", "82", "B1", "amounts as ours", "kept")
    same("1.3", 7, "what is firm: rock %.0e; %.0e m across its half before its own weight breaks it. No ball of gas: against 1/r^3 slow gas is just on the border" % tuple(wide), "%.0e m" % wide[0], "%.0e m" % wide[1], "B1", "estimate; the border exact (a10)", "new number")
    same("1.3", 8, "cold; no growth of its own; no end", n, n, "the light left of its start, if it began hot", "exact for a push that fits", "kept")
    same("1.3", 9, "grains enough within 3e9 m round. Elements: no star makes them; a hot even start leaves hydrogen only if it was cool (small l), and next to nothing heavy beside it. But one body takes only 1 part in %.0e of a sky as wide as ours: a trace will do" % (1 / o["share"]), "half gone if over %.0e K" % o["burn"][0], "%.0f in 100 gone by 1e9 K" % (100 * o["burn"][1]), "no light is a maker here; E is enough to make the cores new (record, 1022)", "estimate; rate recalled (a11)", "sharpened: grains yes; elements in bulk have no known maker, a trace is enough")
    same("1.3", 10, "small beside its own reach: as ours", *holes, "none needed", "computed (a09)", "kept")
    same("1.3", 11, "YES by 1030's words (how it comes about doesn't matter: the grains are there, and E is enough); OPEN if ready elements are asked for: then a trace of each, 1 part in %.0e, is needed. A no: grains under 4.2e28 in reach, or no such push" % (1 / o["share"]), n, n, "B1", "deduced (a14)", "open; half turned")
    same("1.3", 12, "YES, YES: a few atoms of carbon, nitrogen, oxygen in a whole sky will do", n, n, "B1", "deduced (a14)", "yes; kept")
    same("1.3", 13, "YES (of plain hydrogen if nothing heavier is there, and then it wants under 14 K)", n, n, "B1", "deduced; the 14 K recalled", "yes; narrowed")
    same("1.3", 14, "YES", *holes, "none", "computed", "yes; kept")
    same("1.3", 15, "one firm thing light-years wide, told atom by atom, that its own weight doesn't break", "%.0e light-years" % (2 * wide[0] / 9.461e15), "%.0e light-years" % (2 * wide[1] / 9.461e15), "B1 alone holds it", "estimate (a10)", "new")
    same("1.3", 16, "a push that fits; STOCK read by 1030", n, n, n, n, "kept")
    NOL = "none: nothing there has charge, and ours ends within 1e-19 m of our plane"
    # 2.x: what the bare place is, once for all three
    for p, e in (("2.1", 13), ("2.2", 0), ("2.3", 50)):
        put(p, 2, "five open, the fifth in and out. Nothing holds: a thing let go is off it in 3.5e-18; 5.6e-14 s of its own", {"2.2": "-"}.get(p, "four; 675's kind of field of its own keeps its charges and their pull there (KIND)"),
            "four; its own light field's keeper (KIND)" if p != "2.2" else "four; between the planes a level strip, %.1e to %.1e; %.1e to %.1e m wide by the one known holder" % (*hold[0], *hold[1]), "0.667 nm", "10.607 um", "bare: " + NOL, "exact (bare, record); deduced",
            "no light bare; kept")
    # 2.1
    put("2.1", 1, "13 folds down", "push half ours, to within %.0e of the fit; light 0.65" % ms[0][0], "the same, and something that holds 13 folds", "misfit up to %.0e" % ms[0][1], "up to %.0e" % ms[1][1], n, "exact (a02); that the constant steps there: KIND", "the frame had KEPT without its name")
    put("2.1", 3, "1/r^2 from some l e^(e/3) on, 5e-12 of ours", "on bodies %.2f of ours from about l on, at any depth; on light only 5e-12" % o["loose"], "5e-12 of ours, past the holder's reach", "%.2f" % o["loose"], "%.2f" % o["loose"], n, "exact, three roads (a05); READ, hep-th/9911055, p. 7, eq. 27; record, SLOPE-839 C6", "OVERTURNED if loose: «5.1e-12»")
    put("2.1", 4, "none", "its own, 0.65 of ours", "the same", "0.0047", "0.0047", "bare: " + NOL + ". Laid: K5, " + BE + "; F2 if loose, for stars can burn; no F2 if kept", "an amount chosen", "kept; the maker told")
    put("2.1", 5, "light grains none; gravity's waves G2", "as ours; hydrogen has 1.13 MeV to spare", "the same", "1.13 MeV", "the same", n, "computed (a17)", "kept")
    put("2.1", 6, "none", "1 to 120 (record)", "1 to 120", "120", "120", "B1", "record", "kept")
    put("2.1", 7, "a hole", "stars, as here", "rock to some 7e14 m; stars only if the holder is soft (X1), for under its own reach the pull is 4/3, too", n, "rock %.0e m" % a[4], "B1; gravity", "estimate (a13)", "OVERTURNED if loose: «no star»")
    put("2.1", 8, n, "growth is its own push's; full of dust as thin at its widest as we are it lasts %.1e years in all, of which at most %.1e have passed (X1). It sinks a fold in each e-fold of ours" % (o["loose life"], o["past"][0]), "an e-fold in %.1e years, sky %.0e m wide each way" % (a[1] / YEAR, a[2]), "%.1e years" % (a[1] / YEAR), "the same", n, "exact for thin sheets (a03, a04, a07)", "holds if KEPT only")
    put("2.1", 9, "none", "grains by count; no star of its own has had time to end, so no elements made there (X1)", "%.0e grains in its sky; no star, so no elements in bulk; a body takes 1 part in %.0e of it" % (a[5], a[5] / GRAINS), "%.0e" % a[5], "the same", "F2 if loose", "estimate (a13, a19)", "STOCK as if kept: read by 1030 it asks for grains only (X1)")
    put("2.1", 10, "a hole lies there but goes off the place", "as ours", "as ours", *holes, "none needed", "computed (a09)", "kept")
    put("2.1", 11, "NO: HOLD, then WAYS", "OPEN: KIND, and STOCK unless read by 1030 (X1)", "OPEN: KIND, KEPT, and STOCK unless read by 1030", n, n, "B1 of K5", "a14, a19", "open: KIND, STOCK")
    put("2.1", 12, "NO: HOLD", "OPEN: KIND", "OPEN: KIND, KEPT", n, n, "B1 of K5", "a14", "kept")
    put("2.1", 13, "NO: HOLD", "OPEN: KIND", "OPEN: KIND, KEPT", n, n, "B1 of K5", "a14", "kept")
    put("2.1", 14, "YES, though it doesn't stay", "YES", "YES", *holes, "none", "computed", "kept")
    put("2.1", 15, "a hole", "a body, a star; things whose pull holds bodies and hardly turns light", "a body, and cold heaps; no fire by joining cores", n, n, "B1", "deduced (a05)", "new")
    put("2.1", 16, "WORLD", "WORLD, BEND, KIND", "WORLD, BEND, KIND, KEPT", n, n, n, n, "KEPT is new; BEND by X1")
    # 2.2
    put("2.2", 1, "a hair off our plane", "NOT beside our sky: a loose like plane adds a third to the pull on bodies and nothing to light's turning", "our plane's opposite over a level strip: gravity, clocks, light as ours; 0.1 to 0.4 as full, under 0.94 K (record)", "told %.1f hole's radii off; the holder gives 5e-4 to 0.28" % told[0], "told %.1f; the holder 3e-3 to 0.014" % told[1], n, "exact (a06, a08); two of 961's four roads allow it, none asks; the limit READ, hep-th/9911055, p. 7", "lawful, but not where told: the width is the most, not its place")
    put("2.2", 3, "five-way by then", "-", "as ours, to the strip's share of l", "1", "1", n, "record", "kept")
    put("2.2", 4, "none", "-", "its own, as strong as ours: two planes, two lights", "1/137", "1/137", "bare: " + NOL + ". Laid: K5, " + BE + "; F2 from its own stars", "on L061 and the holder's circle", "kept")
    put("2.2", 5, "none", "-", "as ours, signs turned", n, n, n, "record", "kept")
    put("2.2", 6, "none", "-", "82 of the first 90", "82", "82", "B1", "record", "kept")
    put("2.2", 7, "a hole", "-", "stars, if it has the stuff", n, n, "gravity; B1", "record (945)", "kept")
    put("2.2", 8, n, "left alone the gap opens within %.0e; %.0e years; our Sun's own dent is %.0f; %.0e gaps deep" % (*drift, *dent), "our growth; cold", "%.0e years" % drift[0], "%.0e years" % drift[1], "its oldest light under 0.94 K", "estimate (a08)", "new")
    put("2.2", 9, "none", "-", "its own, a tenth to four tenths as full as we are; stars there made elements", n, n, "F2 of its own", "record, estimate", "kept")
    put("2.2", 10, "as ours", "-", "as ours, and both planes run into it", *holes, "none needed", "computed (a09)", "kept")
    put("2.2", 11, "NO: HOLD", "no such place beside us", "YES, on L061 and a holder (KEPT)", n, n, "B1 of its own", "a14", "yes; now with its two premises named")
    put("2.2", 12, "NO: HOLD", "-", "YES, YES, on the same two", n, n, "B1", "a14", "kept")
    put("2.2", 13, "NO: HOLD", "-", "YES, on the same two", n, n, "B1", "a14", "kept")
    put("2.2", 14, "YES, though it doesn't stay", "-", "YES", *holes, "none", "computed", "kept")
    put("2.2", 15, "a hole", "-", "whatever ours can, as its mirror image: a body of turned charge", n, n, "B1", "deduced", "new")
    put("2.2", 16, "WORLD", "-", "WORLD, L061 (LIGHT), KEPT", n, n, n, n, "KEPT is new")
    # 2.3
    put("2.3", 1, "50 folds down; the foot lies at 82; 73", "push half ours, to within the same misfit as 2.1", "the same, and something that holds 50 folds", "misfit up to %.0e" % ms[0][1], "up to %.0e" % ms[1][1], n, "exact (a02)", "the frame had KEPT without its name")
    put("2.3", 3, "1/r^2 from some l e^(e/3) on, 4e-44 of ours", "as 2.1: %.2f of ours on bodies, at any depth; on light 4e-44" % o["loose"], "4e-44 of ours", "%.2f" % o["loose"], "%.2f" % o["loose"], n, "exact, three roads (a05)", "OVERTURNED if loose: «3.7e-44»")
    put("2.3", 4, "none", "its own, as strong as ours", "the same", "1/137", "1/137", "bare: " + NOL + ". Laid: K5, " + BE + "; F2 if loose only", "an amount chosen", "kept; the maker told")
    put("2.3", 5, "gravity's waves G2", "as ours", "as ours", n, n, n, "amounts as ours", "kept")
    put("2.3", 6, "none", "82 of the first 90", "82 of the first 90", "82", "82", "B1", "amounts as ours", "kept")
    put("2.3", 7, "a hole", "stars, as here", "rock to %.0f mm; soft things to %.2f to %.2f mm; its sky's growth ends it" % (b[4] * 1e3, b[3][0] * 1e3, b[3][1] * 1e3), n, "%.1e m (rock)" % b[4], "B1", "estimate (a13)", "holds if KEPT only")
    put("2.3", 8, n, "its own push's growth; as long as 2.1's. By its own clock past our foot in %.1e s, by ours never; it goes on. At most %.1e s of its own have passed under us (X1)" % (o["to foot"][1][0], o["past"][1]), "an e-fold in %.1e s, sky %.1e m wide each way" % (b[1], b[2]), "%.1e s" % b[1], "the same", n, "exact for thin sheets (a03, a04)", "holds if KEPT only")
    put("2.3", 9, "none", "as 2.1", "as thin as ours its whole sky holds %.0e grains: no body's worth. Fuller is allowed" % b[5], "%.0e" % b[5], "the same", n, "computed (a13)", "new")
    put("2.3", 10, "a hole, not staying", "as ours", "as ours", *holes, "none needed", "computed (a09)", "kept")
    put("2.3", 11, "NO: HOLD", "OPEN: KIND, and LATER (laid since our sky began): then nothing pulls it apart. As old as our sky it is torn, flesh from %.1f to %.1f folds (X1)" % tuple(o["old folds"]), "NO: SKY, 1.6e4 m/s against 2.8 to 8.9. A yes: under 41.4 folds, or a thing under %.2f to %.2f mm" % (b[3][0] * 1e3, b[3][1] * 1e3), "folds %.1f to %.1f" % tuple(o["folds"]), "the same", "B1 is what gives way", "exact law, flesh an estimate; two roads (a01)", "no; stands if KEPT or as old as our sky, open if laid later (X1)")
    put("2.3", 12, "NO: HOLD", "OPEN: KIND", "OPEN: KIND, KEPT", n, n, "B1", "a14", "kept")
    put("2.3", 13, "NO: HOLD", "OPEN: KIND", "OPEN: KIND, KEPT: 9 m/s against 550", n, n, "B1", "a14", "kept")
    put("2.3", 14, "YES, though it doesn't stay", "YES", "YES", *holes, "none", "computed", "kept")
    put("2.3", 15, "a hole", "as 2.1, loose", "a single cell or a seed crystal: up to %.0e to %.0e bits for a soft thing" % tuple(o["bits"][1]), n, n, "B1", "estimate (a16)", "new")
    put("2.3", 16, "WORLD", "WORLD, BEND, KIND, LATER", "WORLD, BEND, KIND, KEPT", n, n, n, n, "KEPT is new; LATER, BEND by X1")
    order = {p: i for i, p in enumerate(("1.1", "1.2", "1.3", "2.1", "2.2", "2.3"))}; qo = {q: i for i, q in enumerate(QS.values())}
    T.sort(key=lambda r: (order[r[0]], qo[r[1]]))
    say = {"y(n)": ("light 0.305; elements 121 to 240", "no: STOCK. By count and energy alone (1030, 1022) yes"), "z(n)": ("no weak force; 1 to 120", "yes"), "a(n)": ("the electron's step a half", "no: WHOLE; a grain yes"),
           "b(n)": ("light 0.197; elements 241 on", "no: STOCK. By count and energy alone yes"), "c(n)": ("our sign turned; it is 2.2", "yes, on L061 and a holder"),
           "d(n)": ("half our gravity", "yes with a bend of its own; by depth (0.35 l) only if KEPT: loose it would show in our sky, 1 part in %.0f" % (1 / half)), "e(n)": ("light 0.305, with elements 1 to 120", "yes"),
           "2b": ("twice our gravity, our push", "no: SKY, gone in 4e-18; 6e-14 s. A push that fits makes it a yes"), "2c": ("as 2b, another build", "no: SKY, as 2b"), "2P": ("as 2b, another build", "no: SKY, as 2b")}
    for k, (am, v) in say.items():
        g = verdict(OLD[k], "body"); assert v.startswith(g[0])
        T.append([k, "the same ten conditions, a 70 kg body", "as the next: nothing to lay", am + ". " + v, n, n, n, "K5: B1 between its own charges", "a15; amounts from the record", "as on record"])
    assert all(len(r) == len(HEAD) and "\t" not in "".join(r) for r in T)
    return "\n".join("\t".join(r) for r in [HEAD] + T) + "\n"


WORDS = [
    (DOCK, "ANYN-1001.md", "longer than light takes across the body, 3e-9 s: a bare least, chosen",
     "longer than light takes across the body, 3e-9 s: a bare least, chosen; *and by n's own clock it grows by less than some 2 to 5 e-folds a second, or flesh is pulled out of shape. Depth decides that, from 41 to 43 reaches down, only where something keeps n there or where n is as old as our sky (1031)*"),
    (DOCK, "CHECK-ANYN-1001.md", "There one line is left, gravity under the body's own hold (c15): M's condition, derived.",
     "There one line is left above, gravity under the body's own hold (c15): M's condition, derived. *And its sky may not grow too fast (1031). Kept at its depth, or as old as our sky, it is too fast for flesh from 41 to 43 reaches down. Laid later, with a push that fits, it stands at any depth.*"),
    (DOCK, "CHECK-ANYN-1001.md", "| sky lasts | over the time light takes across the body | standing at all | a bare least, chosen |",
     "| sky lasts, *and grows slowly (1031)* | over the time light takes across the body; *under some 2 to 5 e-folds a second by n's own clock* | standing at all | a bare least, chosen; *an estimate* |"),
]


def words():
    print("the changes of words have been carried or wait (CHECK-POSITIONS-X1.tsv, -X2.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    bad = 0
    for d, f, old_, new in WORDS:
        c = open(os.path.join(d, f), encoding="utf-8").read().count(old_); bad += c != 1; print("%s %d  %s ..." % (f, c, old_[:60]))
    print("words: %d old texts, %d not standing once" % (len(WORDS), bad)); return bad




def selftest():
    good = 0
    for f in CHECKS:
        ok, t = f(); good += bool(ok); print("%s %s %s" % (f.__name__, "ok " if ok else "BAD", t))
    print("%d of %d" % (good, len(CHECKS))); return good != len(CHECKS)


def mutants():
    global MUT
    for f in CHECKS: f()
    n = 0
    for f, name in MUTANTS:
        MUT = name; ok = f()[0]; MUT = ""; f(); n += not ok; print("%s in %s: %s" % (name, f.__name__, "caught" if not ok else "MISSED"))
    print("%d of %d broken copies caught" % (n, len(MUTANTS))); return n != len(MUTANTS)


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]
    if "--write" in a:
        for f in CHECKS[:-1]: f()
        open(os.path.join(HERE, "BUILDA-1031.tsv"), "w", encoding="utf-8").write(rows())
    if "--table" in a:
        for k, d in list(CASES.items()) + list(OLD.items()):
            print(k, "|", " | ".join("%s: %s %s %s" % (t, *verdict(d, t)) for t in THINGS))
    sys.exit((selftest() if "--selftest" in a else 0) or (mutants() if "--mutants" in a else 0) or (words() if "--words" in a else 0))
