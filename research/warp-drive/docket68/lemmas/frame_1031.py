#!/usr/bin/env python3
"""frame_1031.py -- the frame for item 1031: eight regions of the bulk, three positions in each, the ten conditions in
a form for any number of open directions, and the first sums for all 24. Own code; lengths in m, times in s.

  --selftest   f01 to f21        --mutants   broken copies, each caught by its own check
  --write      writes REGIONS-1031.tsv and POSITIONS-1031.tsv        --table   prints the page's table
  --words      every old text of WORDS stands once in its file       (run with python3.11 -B)

Each sum takes one arrangement of the bulk, held fixed for the sum. 'Folds' e of a place: clocks there run e^e times
slower than ours; gravity's wave there is e^(-2e) of ours. Mended by the second reader X1: f21, two columns, the words. Pairs: l = 0.667 nm; 10.607 um. A wall reaches a = 1.5 to 6 l5.
"""
import itertools
import math
import os
import sys
from fractions import Fraction as Fr

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigh_tridiagonal
from scipy.special import jv

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCK = HERE
G, C, HB, KB = 6.67430e-11, 2.99792458e8, 1.054571817e-34, 1.380649e-23
LP = math.sqrt(HB * G / C ** 3)
ELLS = (0.667e-9, 10.607e-6)
WALLS = (1.5, 6.0)                                       # a wall's reach in l5 (record, choice of 637)
LSKY = C / (67.4e3 / 3.0857e22 * math.sqrt(0.685))       # radius of our sky once only the dark energy is left
YEAR = 3.15576e7
LN2 = math.log(2)
NBODY = 2.5e28                                           # bits of a body's README, long code (record)
ALPHA, ME, MP, NP = 7.2973525693e-3, 0.51099895, 938.27208, 1.29333     # MeV; NP: neutron less proton
LIGHT_NP = 1.00                                          # MeV of light in neutron less proton (READ in ANYN-1001)
LEP = 102.6e3                                            # MeV, a lasting charged thing is heavier (READ hep-ex/0107015)
FLESH, BONES, BONDS = (2e8, 2e9), (2e10, 4e10), (1e13, 2e14)            # times our gravity, 70 kg (record)
STAR = 1e-5                                              # weakest gravity that lights a star (record, estimate)
MUT = ""
OUT = {}


def m(name):
    return MUT == name


def l5(l):
    return (LP ** 2 * l) ** (1 / 3)


def wall(l):
    return tuple(x * l5(l) for x in WALLS)


def l8(l, a):
    return ((2 / 15) * a ** 3 * l5(l) ** 3) ** (1 / 6)


def ball(d):
    """the skin of a ball in d directions of space, radius one"""
    return 2 * math.pi ** (d / 2) / math.gamma(d / 2)


# ---- the eight regions -----------------------------------------------------------------------------------------------
# key: (on our plane, walls that hold)
REG = {1: (1, 3), 2: (0, 3), 3: (1, 2), 4: (1, 1), 5: (0, 2), 6: (1, 0), 7: (0, 1), 8: (0, 0)}
RNAME = {1: "ours: our plane and three walls", 2: "the depth: three walls, no plane", 3: "our plane, past one wall",
         4: "our plane, past two walls", 5: "the depth, past one wall", 6: "our plane, past all three walls",
         7: "the depth, past two walls", 8: "the open rooms: no sheet at all"}


def ways(r):
    p, w = REG[r]
    return 8 - p - w


def bend(r, l, a):
    p, w = REG[r]
    return math.sqrt((0 if p else 1 / l ** 2) + (3 - w) / a ** 2)


def places(r):
    p, w = REG[r]
    return (1 if p else 2) * math.comb(3, w) * 2 ** (3 - w)


def f01():
    """81 places, 8 kinds; 5 by the count of sheets alone; what the count becomes if a premise goes"""
    spots = list(itertools.product((-1, 0, 1), repeat=4))
    kind = lambda s: (s[0] == 0, sum(x == 0 for x in s[1:]))
    n = {}
    for s in spots:
        n[kind(s)] = n.get(kind(s), 0) + 1
    ok = len(spots) == 81 and len(n) == (8 if not m("f01") else 9)
    ok &= all(n[(bool(REG[r][0]), REG[r][1])] == places(r) for r in REG) and sum(map(places, REG)) == 81
    by_sheets = {sum(x == 0 for x in s) for s in spots}
    unlike = {tuple(x == 0 for x in s) for s in spots}                          # walls of three pushes
    sign = {(s[0], sum(x == 0 for x in s[1:])) for s in spots}                   # the plane's sides told apart
    fewer = [len({(s[0] == 0, sum(x == 0 for x in s[1:])) for s in itertools.product((-1, 0, 1), repeat=k)}) for k in (1, 2, 3, 4, 5)]
    two = list(itertools.product(("off", "on", "strip", "on", "off"), *(((0, 1, 0),) * 3)))   # n's plane beside ours, strip level
    with_n = {("strip", 3) if s[0] == "strip" and sum(s[1:]) == 3 else ("on" if s[0] == "on" else "off", sum(s[1:])) for s in two}
    OUT["count"] = (len(by_sheets), len(unlike), len(sign), fewer, len(with_n))
    ok &= OUT["count"] == (5, 16, 12, [2, 4, 6, 8, 10], 9) and len(two) == 135
    return ok, "81 places, 8 kinds; by sheets 5; walls unlike 16; with the sign 12; with one to five fields %s; with n's strip 9" % fewer


def f02():
    """own bend of each region out of the shape itself, and a thing let go leaves in pi/2 over (bend x c)"""
    import sympy as sp
    z = sp.symbols("z1:5", positive=True); k = sp.symbols("k1:5", positive=True)
    Om = 1 + sum(a * b for a, b in zip(z, k)); D = 8
    box = sum(sp.diff(Om, x, 2) for x in z); grad = sum(sp.diff(Om, x) ** 2 for x in z)
    R = 2 * (D - 1) * Om * box - D * (D - 1) * grad                               # the bend of eta / Om^2
    ok = sp.simplify(R / (-D * (D - 1)) - sum(x ** 2 for x in k)) == 0            # even bend, squares add
    # fall from rest: z'' by own watch, metric (dz^2 - dt^2)/(b z)^2
    sol = solve_ivp(lambda s, y: [y[1], (2 * y[1] ** 2 + y[0] ** 2) / y[0]], (0, 1.45), [1, 0], rtol=1e-10, atol=1e-12)
    ok &= abs(sol.y[0][-1] * math.cos(1.45) - 1) < 1e-5                           # z = 1/cos(s): gone at pi/2
    leave = {r: [tuple((math.pi / 2 if not m("f02") else math.pi) / bend(r, l, a) / C for a in wall(l)) for l in ELLS] for r in range(2, 9)}
    OUT["leave"] = leave
    ok &= abs(leave[2][0][0] / 3.495e-18 - 1) < 2e-3 and abs(leave[2][1][0] / 5.558e-14 - 1) < 2e-3
    return ok, "depth %.1e; %.1e s; past one wall %.1e to %.1e; %.1e to %.1e s" % (leave[2][0][0], leave[2][1][0], *leave[3][0], *leave[3][1])


def f03():
    """round orbits in D directions: a small kick swings (D under 5) or runs off (D from 5 on)"""
    res = {}
    for D in range(4, 9):
        p = D - 2 if not m("f03") else 2
        f = lambda t, y: [y[2], y[3], -y[0] / math.hypot(y[0], y[1]) ** (p + 1), -y[1] / math.hypot(y[0], y[1]) ** (p + 1)]
        ev = lambda t, y: math.hypot(y[0], y[1]) - 0.5; ev.terminal = True
        big = lambda t, y: math.hypot(y[0], y[1]) - 2; big.terminal = True
        s = solve_ivp(f, (0, 120), [1, 0, 0, 1.002], events=(ev, big), rtol=1e-8, atol=1e-10)
        res[D] = s.status == 0
    return res == {4: True, 5: False, 6: False, 7: False, 8: False} and all((5 - D > 0) == res[D] for D in res), str(res)


def ground(D, g, cut, n=1500):
    """lowest level of a pull g/r^(D-3) in D-1 ways of space, a hard floor at cut; length one, energy one (log ruler)"""
    d = D - 1; x = np.linspace(math.log(cut), math.log(60.0), n); h = x[1] - x[0]; r = np.exp(x)
    # u = r^((d-1)/2) R = sqrt(r) w : -w'' + [ (d-2)^2/4 - 2 g r^(5-D) ] w = 2 E r^2 w
    V = (d - 2) ** 2 / 4 - 2 * g * r ** (5.0 - D)
    a = (2 / h ** 2 + V) / r ** 2; b = -1 / h ** 2 / (r[:-1] * r[1:])
    return eigh_tridiagonal(a, b, select="i", select_range=(0, 0), eigvals_only=True)[0] / 2


def f04():
    """atoms in D directions: in four the floor doesn't matter; in five none or a fall, by strength; from six on a fall"""
    four = [ground(4, 1, c) for c in (1e-2, 1e-3, 1e-4)]
    weak = [ground(5, .4, c) for c in (1e-2, 1e-3)]; strong = [ground(5, 1.5, c) for c in (1e-2, 1e-3, 1e-4)]
    six = [ground(6 if not m("f04") else 4, 1, c) for c in (1e-1, 3e-2, 1e-2)]
    ok = abs(four[2] + .5) < 2e-3 and min(weak) > 0 and strong[2] < 50 * strong[1] < 0 and six[2] < 5 * six[1] < 25 * six[0] * .99
    a0 = HB / (ME * 1e6 * 1.602176634e-19 / C ** 2 * C * ALPHA)
    OUT["atom room"] = math.pi * a0 / 2                                           # a way as long as this: the electron falls in
    return ok and abs(OUT["atom room"] / 8.31e-11 - 1) < 2e-3, "four: %.3f at any floor; five: none, or down without end; a fall from a way %.1e m long on" % (four[2], OUT["atom room"])


def f05():
    """a clump of loose grains under its own pull: stands only below five directions (exact)"""
    ok = True
    for D in range(4, 9):
        want = Fr(2 * (D - 2), D - 1); have = Fr(D + 1, D - 1) if not m("f05") else Fr(5, 3)
        ok &= (have > want) == (D < 5)
    return ok and Fr(5, 3) > Fr(4, 3), "stiffness (D+1)/(D-1) against 2(D-2)/(D-1): the same border as orbits"


def hole(N, D, least):
    """radius of an empty round hole of D directions with room for N bits; least: the least length there"""
    return (4 * LN2 * N / ball(D - 1)) ** (1 / (D - 2)) * least


def f06():
    """the body's own hole at every place of our bulk; and the most bits in a hole no wider than a wall reaches"""
    r = [hole(NBODY, 5, l5(l)) for l in ELLS]
    E = [3 * NBODY * LN2 * HB * C / (4 * math.pi) / x for x in r]
    most = sorted({round(ball(7) / (4 * LN2) * (a / l8(l, a)) ** 6, 6) for l in ELLS for a in wall(l)})
    if m("f06"): most = [x * 10 for x in most]
    wide = [x / a for x, l in zip(r, ELLS) for a in wall(l)]
    OUT["hole"] = (r, E, most, wide)
    ok = abs(r[0] / 8.49e-18 - 1) < .01 and abs(E[0] / 1.5e19 - 1) < .05 and abs(E[1] / 6.1e17 - 1) < .02
    return ok and 290 < most[0] < 320 and 1.8e4 < most[-1] < 2.1e4 and min(wide) > 2e8, \
        "%.1e; %.1e m, %.1e; %.1e J; %.0e to %.0e walls' reaches wide; a hole of the walls' own ways has room for %.0f to %.0f bits" % (*r, *E, min(wide), max(wide), most[0], most[-1])


def f07():
    """gravity's law by distance, the same in all eight: 8 ways, 5 ways, 4 ways; and at a bare place e folds down"""
    near = ((5 / 6 / ball(7)) / (2 / 3 / ball(4)) / 7.5) ** (1 / 3)               # in walls' reaches
    far = (2 / 3) * 8 * math.pi / ball(4)                                         # in l
    if m("f07"): near *= 2
    I = lambda u: quad(lambda x: x * jv(2, x) ** 2 * math.exp(-x * u), 0, min(400, 60 / u), limit=400)[0]
    res = []
    for e in (4., 12.):
        lo, hi = 1., 1e4                                                          # loose waves (alike and unlike on the two sides) to the one held
        for _ in range(60):
            mid = math.sqrt(lo * hi); lo, hi = (mid, hi) if math.exp(2 * e) * I(mid) > 1 else (lo, mid)
        res.append(lo / math.exp(e / 3))
    OUT["law"] = (near, far, res)
    return .44 < near < .48 and .8 < far < .9 and all(.95 < x < 1.15 for x in res), \
        "8 ways to %.2f a, 5 to %.2f l, 4 beyond; at a bare place e folds down four ways from %.2f to %.2f l e^(e/3)" % (near, far, *res)


# ---- what a place's folds do ------------------------------------------------------------------------------------------
def growth(e):
    """e-folds a second of the sky there, by its own clocks, if it keeps its depth from us"""
    return C / LSKY * math.exp(e if not m("growth") else -e)


def foot(r, l, a):
    return math.asinh(bend(r, l, a) * LSKY)


SPEED = {                                                                          # m/s: sqrt(8 strength / density); size m
    "flesh": (math.sqrt(8 * 1e3 / 1e3), math.sqrt(8 * 1e4 / 1e3), 1.7),
    "bones": (math.sqrt(8 * 5e3 * 1.7 / 70), math.sqrt(8 * 1e4 * 1.7 / 70), 1.7),
    "grain": (math.sqrt(8 * 1e8 / 2650), math.sqrt(8 * 1e8 / 2650), 1e-3),
    "water": (math.sqrt(4.8 * 1.602e-19 / 1.6605e-27),) * 2 + (1e-10,),
    "atom": (ALPHA * C,) * 2 + (5.29e-11,),
    "core": (0.2 * C,) * 2 + (1e-15,)}


def torn(thing):
    """folds from which a sky's growth pulls the thing apart (low, high)"""
    a, b, s = SPEED[thing]
    return math.log(a / s * LSKY / C), math.log(b / s * LSKY / C)


def f08():
    """the weak side's wall: a place e folds down grows e^e times as fast by its own clocks; where each thing is torn"""
    v = {k: torn(k) for k in SPEED}; OUT["torn"] = v
    ok = all(abs(growth(v[k][0]) * SPEED[k][2] / SPEED[k][0] - 1) < 1e-9 for k in v)
    # second road: a row of beads, each pulled outward by H^2 x, summed from the end inward
    H, L, rho, n = 2.0, 1.7, 1000., 20000
    x = (np.arange(n) + .5) * (L / 2) / n; pull = float(np.sum(rho * H * H * x) * (L / 2) / n)
    ok &= abs(pull / (rho * H * H * L * L / 8) - 1) < 1e-6
    # third: the shape itself: own sky over ours is the pace (record e8)
    y0 = 5.0; A = lambda y: math.sinh(y0 - y) / math.sinh(y0)
    ok &= all(abs(((math.cosh(y0 - y) / math.sinh(y0)) ** 2 - A(y) ** 2) * math.sinh(y0) ** 2 - 1) < 1e-9 for y in (0, 2, 4))
    OUT["gravity floor"] = tuple(math.exp(-2 * x) for x in reversed(v["flesh"]))
    return ok and 41 < v["flesh"][0] < 42 and 42 < v["flesh"][1] < 43 and 53 < v["grain"][0] < 55 and 73 < v["water"][0] < 75, \
        "; ".join("%s %.1f to %.1f" % (k, *x) for k, x in v.items()) + "; flesh: gravity %.0e to %.0e of ours" % OUT["gravity floor"]


def lump():
    """folds from which not even rock holds by its own pull against its sky's growth (rock's density, twice the dark one)"""
    dark = 3 * (C / LSKY) ** 2 / (8 * math.pi * G)
    return 0.25 * math.log(2600 / (2 * dark))


def f09():
    v = lump()
    if m("f09"): v *= 2
    OUT["lump"] = v
    return 16 < v < 18, "no clump holds by its own pull from %.1f folds on; the largest rock is then 550 m/s over the growth" % v


# ---- the 24 -----------------------------------------------------------------------------------------------------------
# e folds; g gravity (None: by e); laid: sheets laid at the place; al light, me electron, over ours; own: whose light
P = {}


def put(key, name, e, why, test, **k):
    d = dict(key=key, r=int(key[0]), name=name, e=e, g=None, al=1.0, me=1.0, T=1.0, grow=True, kind=True, stock="owed",
             sign="as ours", turned=False, why=why, test=test, full="not known: no star there could have made our elements", where="")
    d.update(k); P[key] = d


put("1.1", "ours, x(n)", 0., "it is", "the one place whose answers are measured", g=1., T=2.7, kind=False, stock="there", full="as ours", where="where all four cross")
put("1.2", "near the strong edge", 0., "gravity under the bulk's most, 1.1e16 to 4.5e16; 7e18 to 2.8e19 (record); its push fits", "WEIGHT from above", g=1e15, grow=False, kind=False, full="1e-15 of ours, or it falls in within 440 years", where="all four cross, its own plane pushing 1e15 times as hard")
put("1.3", "near the weak edge", 0., "above the weakest, 2e-71; 4e-63 (record); its push fits", "the same gravity as 2.3, but a sky that doesn't grow: is it gravity or growth that ends a body?", g=math.exp(-100), grow=False, kind=False, full="as ours", where="all four cross, its own plane pushing 4e-44 as hard")
put("2.1", "well down the depth", 13., "farther than 11; 0.9 l from us, so an unlike plane there leaves our dark energy alone (record)", "STOCK: no star there could make a body's elements", al=.65)
put("2.2", "right beside us, c(n)'s spot", 0., "the one like sheet that charge allows is our plane's opposite, over a level strip (961)", "what nearness alone changes: nothing but the sign", kind=False, stock="there", full="a quarter of ours at most", sign="turned", turned=True)
put("2.3", "far down the depth", 50., "the foot lies at 82; 73 l", "SKY: a body torn, a grain not")
put("3.1", "well along one wall", 13., "the foot lies at 116 to 121 reaches", "HOLD: the same gravity as 2.1 and 8.1, but our light")
put("3.2", "one step along one wall", LN2, "a quarter of our gravity; 1.2 to 2.4 grains off, hardly a place", "HOLD at its nearest; 943's place", stock="there", full="half as full as we are, by its own measure")
put("3.3", "far along one wall", 100., "the foot lies at 116 to 121 reaches", "past the end of cores: nothing of matter")
put("4.1", "well past two walls", 20., "foot as above", "HOLD with two ways let go")
put("4.2", "one step past two walls", math.log(3), "a ninth of our gravity", "HOLD at its nearest", stock="there", full="half as full as we are, by its own measure")
put("4.3", "far past two walls", 90., "foot as above", "where atoms end and cores don't")
put("5.1", "well down, past one wall", 20., "foot as above; light and electron each within its own wall", "LASTS: two amounts, each allowed, that fail together", al=1.25, me=2.3)
put("5.2", "beside us, one step past a wall", LN2, "our plane's opposite, and a wall behind a wall", "HOLD mended: a step along a wall with a light not ours", sign="turned", turned=True, stock="there", full="half as full as we are, by its own measure")
put("5.3", "the last place for a body", 40., "foot as above", "SKY from the good side")
put("6.1", "well past three walls", 30., "foot as above", "HOLD with three ways let go")
put("6.2", "one step past three walls", math.log(4), "a sixteenth of our gravity", "HOLD at its nearest", stock="there", full="half as full as we are, by its own measure")
put("6.3", "far past three walls", 110., "foot as above", "a sky narrower than a core")
put("7.1", "well down, past two walls", 30., "foot as above; the electron alone would be too heavy, weak light makes it fit", "LASTS: two amounts that hold only together", al=.3, me=3.5)
put("7.2", "beside us, one step past two walls", math.log(3), "our plane's opposite, and two walls behind walls", "HOLD mended, two laid", sign="turned", turned=True, stock="there", full="half as full as we are, by its own measure")
put("7.3", "far down, past two walls", 60., "foot as above", "SKY: a grain of 1 mm torn, a molecule not")
put("8.1", "well out in an open room", 13., "foot as above", "the twin of 2.1 in gravity: do four sheets laid do what one does?")
put("8.2", "beside us, one step past three walls", math.log(4), "our plane's opposite, and three walls behind walls", "HOLD mended, three laid", sign="turned", turned=True, stock="there", full="half as full as we are, by its own measure")
put("8.3", "far out in an open room", 80., "foot as above", "SKY: a molecule torn, a bare core not")
OLD = {}                                                                           # the eleven, for the same table


def old(key, **k):
    d = dict(key=key, r=1, e=0., g=1., al=1., me=1., T=1., grow=True, kind=False, stock="there", q=1, lasts=None, turned=False)
    d.update(k); OLD[key] = d


for _k, _v in {"x(n)": {}, "y(n)": dict(al=.305, stock="none"), "z(n)": {}, "a(n)": dict(q=2), "b(n)": dict(al=.197, stock="none"), "c(n)": {},
               "d(n)": dict(g=.5), "e(n)": dict(al=.305), "2b": dict(g=2., lasts=4e-18), "2c": dict(g=2., lasts=4e-18), "2P": dict(g=2., lasts=4e-18)}.items():
    old(_k, **_v)
CONDS = ("HOLD", "WAYS", "WHOLE", "CORES", "LASTS", "SHAPE", "COLD", "WEIGHT", "SKY", "STOCK")
THINGS = ("body", "water", "grain")


def grav(d):
    return d["g"] if d["g"] is not None else math.exp(-2 * d["e"])


def check(d, thing, bare=False, give_light=False, give_kind=False):
    """each of the ten: True, False or None (owed), and its number"""
    R = {}; r = d["r"]; on = REG[r][0]; w = 3 - REG[r][1]; k = ways(r) - 4; g = grav(d); mine = r == 1
    need = LEP / (ME * d["me"] * math.exp(-d["e"]))                                # how many times heavier its charged grains must be
    if bare and not mine:
        R["HOLD"] = (False, "no light there" if not on else "nothing keeps it there, and the light is ours")
        R["WAYS"] = (bool(on), "the depth, %d ways open, is longer than an atom" % ways(r) if not on else "the ways let go are 1e14 times and more narrower than an atom")
    else:
        if on and not mine and not give_light: R["HOLD"] = (False if not m("hold") else True, "our light: its electron would be %.0e times too light to have stayed unseen" % need)
        elif d["kind"] and not give_kind: R["HOLD"] = (None, "KIND")
        else: R["HOLD"] = (True, "")
        R["WAYS"] = (True, "4 ways")
    q = d.get("q", 1)
    R["WHOLE"] = (q == 1 or thing == "grain", "every %d-th element only" % q)
    top = {"body": 1.3, "water": 1.78, "grain": 2.2}[thing]
    R["CORES"] = (d["al"] < top, "light %.2f under %.2f" % (d["al"], top))
    left = NP - LIGHT_NP * (d["al"] - 1) - ME * d["me"]
    if m("lasts"): left = NP - ME * d["me"]
    R["LASTS"] = (left > 0 or thing == "grain", "%+.2f MeV" % left)
    R["SHAPE"] = (ME * d["me"] / MP < 1 / 250, "1 in %.0f" % (MP / ME / d["me"]))
    warm = 310 * d["al"] ** 2 * d["me"] * (1 if thing == "body" else 2)            # a molecule and a grain bear more
    R["COLD"] = (d["T"] < warm, "%.1f K under %.0f" % (d["T"], warm))
    if thing == "body": lim = FLESH
    elif thing == "grain": lim = (1e8 / (math.pi * G * 2650 ** 2 * 2.5e-7),) * 2
    else: lim = (1e30, 1e30)
    if m("weight"): lim = tuple(x * 1e8 for x in lim)
    heavy = g / d["al"]                                                            # pull over firmness, both in n's own atoms
    R["WEIGHT"] = (heavy < lim[0], "%.0e against %.0e to %.0e" % (heavy, *lim))
    s = {"body": "flesh", "water": "water", "grain": "grain"}[thing]; lo, hi, size = SPEED[s]
    firm = d["al"] * math.sqrt(d["me"]); lo, hi, size = lo * firm, hi * firm, size / d["al"] / d["me"]    # in n's own atoms
    H = growth(d["e"]) if d["grow"] else 0.
    sky = H * size < lo
    if d.get("lasts"): sky = d["lasts"] > size / C
    if bare and not mine: sky = False
    R["SKY"] = (sky, "%.0e m/s pulled, %.0e to %.0e held" % (H * size, lo, hi) if not d.get("lasts") else "gone in %.0e s" % d["lasts"])
    if bare and not mine: R["SKY"] = (False, "let go, it is off its place at once")
    st = d["stock"]
    R["STOCK"] = (True if st == "there" or thing != "body" else (None if st == "owed" else False), st)
    return R


def verdict(d, thing, **k):
    R = check(d, thing, **k)
    bad = [c for c in CONDS if R[c][0] is False]; owed = [c for c in CONDS if R[c][0] is None]
    if bad: return "no", bad[0], R[bad[0]][1], bad, owed
    return ("open", owed[0], R[owed[0]][1], bad, owed) if owed else ("yes", "", "", bad, owed)


def f10():
    """the expected answers for a body, a molecule and a grain at all 24, sheets laid and not"""
    want = {"yes": {"1.1", "2.2"}, "open": {"1.3", "2.1", "5.2", "5.3", "7.1", "7.2", "8.1", "8.2"}}
    got = {}
    for k, d in P.items():
        got.setdefault(verdict(d, "body")[0], set()).add(k)
    OUT["tally"] = {t: {v: sum(verdict(d, t)[0] == v for d in P.values()) for v in ("yes", "open", "no")} for t in THINGS}
    OUT["bare"] = {t: sum(verdict(d, t, bare=True)[0] == "no" for d in P.values()) for t in THINGS}
    ok = got["yes"] == want["yes"] and got["open"] == want["open"] and len(got["no"]) == 14
    return ok and OUT["bare"] == {"body": 22, "water": 21, "grain": 21}, str(OUT["tally"])


def f11():
    """two amounts: 5.1 passes each alone and fails both together; 7.1 fails with the electron alone and passes together"""
    one = lambda al, me: check(dict(P["1.1"], al=al, me=me), "body")["LASTS"][0]
    a = one(1.25, 1) and one(1, 2.3) and not one(1.25, 2.3)
    b = not one(1, 3.5) and one(.3, 3.5)
    wall_alone = NP / ME
    return a and b and abs(wall_alone - 2.53) < .01, "electron alone to %.2f; with light 1.25 to %.2f; with light 0.3 to %.2f" % (
        wall_alone, (NP - .25) / ME, (NP + .7) / ME)


def f12():
    """on our plane past a wall: with our light its charged grains would have been made here long ago"""
    lo = LEP / ME
    return abs(lo / 2.0e5 - 1) < .01 and all(verdict(P[k], "body")[1] == "HOLD" for k in P if k[0] in "346"), \
        "its electron would have to weigh %.1e e^e times ours" % lo


def f13():
    """none of the ten is idle: for each a universe that fails it and nothing else"""
    base = P["1.1"]; on = dict(P["3.2"], stock="there", kind=False)
    alone = {"HOLD": on, "WHOLE": dict(base, q=2), "CORES": dict(base, al=1.31), "LASTS": dict(base, me=2.6), "COLD": dict(base, T=400.),
             "SHAPE": dict(base, me=7.6), "WEIGHT": dict(base, g=1e12), "SKY": dict(base, e=50., g=1.), "STOCK": dict(base, stock="none")}
    res = {}
    for c, d in alone.items():
        if c == "SHAPE":                                                           # the electron too heavy, neutron made heavier to match
            left = NP + 4 - ME * d["me"]; res[c] = left > 0 and not check(d, "body")["SHAPE"][0]
            continue
        res[c] = verdict(d, "body")[3] == [c]
    res["WAYS"] = not (5 - 5 > 0)                                                  # a level strip wider than an atom (f04)
    if m("f13"): res["COLD"] = False
    return all(res.values()) and set(res) == set(CONDS), "each of the ten can fail alone"


def f14():
    """the same gravity three times, 1.3 and 2.3; 2.1, 3.1 and 8.1: gravity alone doesn't decide"""
    a = abs(grav(P["1.3"]) / grav(P["2.3"]) - 1) < 1e-12 and verdict(P["1.3"], "body")[0] != verdict(P["2.3"], "body")[0]
    b = len({round(math.log(grav(P[k])), 9) for k in ("2.1", "3.1", "8.1")}) == 1 and verdict(P["3.1"], "body")[0] == "no"
    near = [grav(P[k]) for k in ("3.2", "5.2", "4.2", "7.2", "6.2", "8.2")]
    c = all(abs(x - y) < 1e-12 for x, y in zip(near, (1 / 4, 1 / 4, 1 / 9, 1 / 9, 1 / 16, 1 / 16)))
    c &= all(l / grav(P["1.3"]) > 1e7 * LSKY for l in ELLS)                        # 1.3: gravity runs five ways as far as light has come
    if m("f14"): c = near[0] == 1 / 2
    return a and b and c, "1.3 and 2.3 at %.0e; near ends 1/4, 1/9, 1/16" % grav(P["2.3"])


def f15():
    """every place is lawful: above the foot, a grain or more from our sheets; weight on our sky under the limit"""
    ok = True; gr = []
    for k, d in P.items():
        for l in ELLS:
            for a in wall(l):
                if d["r"] > 1: ok &= d["e"] < foot(d["r"], l, a)
                if d["r"] in (3,) and k.endswith(".2"): gr.append(LN2 * a / l8(l, a))
    for k in ("2.1", "2.3", "5.1", "5.3", "7.1", "7.3", "8.1", "8.3"):              # an unlike plane: over 11; 0.9 l from ours
        n = 4 - sum(REG[P[k]["r"]]); ok &= P[k]["e"] - math.log(n) > 11
    heavy = max(grav(P[k]) ** 2 for k in ("3.2", "4.2", "5.2", "6.2", "7.2", "8.2"))
    feet = {r: (min(foot(r, l, a) for l in ELLS for a in wall(l)), max(foot(r, l, a) for l in ELLS for a in wall(l))) for r in range(2, 9)}
    if m("f15"): feet[2] = (60, 70)
    OUT["feet"] = feet; OUT["grains"] = (min(gr), max(gr))
    return ok and heavy < .107 and min(gr) > 1 and 72 < feet[2][0] < 73 and 82 < feet[2][1] < 83 and feet[3][1] < 122, \
        "foot of the depth %.0f to %.0f folds, past a wall %.0f to %.0f; near ends %.1f to %.1f grains off" % (*feet[2], *feet[3], min(gr), max(gr))


def pace_walls(d):
    """how much slower clocks go at the place than at the walls' crossing on the same plane; and how far past a wall, in a"""
    p, w = REG[d["r"]]; f = 3 - w; Om = math.exp(d["e"])
    if not f: return 1.0, 0.0
    flat = p or d["turned"]; s = (Om - 1) / (f + (0 if flat else 1)); top = 1.0 if flat else 1 + s
    return Om / top, s / top


def f16():
    """the hole of a body's README by n's own rulers. Small beside l, so as ours down the depth; wide beside a wall's
    reach, so past the walls 1/x as wide and x times as heavy, and only where it still covers the place"""
    rs = [hole(NBODY, 5, l5(l)) / (l / 1e15) for l in ELLS]                         # 1.2: wide beside its own l, four-way
    wide = math.sqrt(NBODY * LN2 / math.pi) * LP * math.sqrt(1e15); E = NBODY * LN2 * HB * C / (2 * math.pi) / wide
    if m("f16"): wide /= math.sqrt(1e15)
    broad = min(hole(NBODY, 5, l5(l)) / a for l in ELLS for a in wall(l))           # in walls' reaches, at the crossing
    cover = {k: pace_walls(d)[1] < broad for k, d in P.items()}
    x = {k: pace_walls(d)[0] for k, d in P.items()}
    OUT["1.2"] = (wide, E); OUT["cover"] = cover; OUT["x"] = x; OUT["broad"] = broad
    ok = [k for k in P if not cover[k]] == ["3.3", "4.3", "6.1", "6.3"] and [round(x[k], 2) for k in ("5.2", "7.2", "8.2", "5.3", "7.3", "8.3")] == [2, 3, 4, 2, 3, 4]
    return ok and min(rs) > 1e4 and abs(wide / 3.8e-14 - 1) < .01, \
        "1.2: %.1e m, %.1e J; past a wall it covers only what lies under %.0e reaches (%.1f folds) off; not 3.3, 4.3, 6.1, 6.3" % (wide, E, broad, math.log(broad))


def f17():
    """a sheet laid on a slope: bend before it b, behind it b/s; its push beside a like-sided one's, 1/(2s) - 1/2"""
    plane, walls = .5, .8
    push = lambda s: (1 / s - 1) / 2 if not m("f17") else (1 + s) / 2
    behind = [a / 1.25 / l8(l, a) for l in ELLS for a in wall(l)]
    OUT["push"] = (push(plane), push(walls))
    return abs(push(plane) - .5) < 1e-12 and abs(push(walls) - .125) < 1e-12 and min(behind) > 1.3, \
        "a plane at s = -1/2 pushes half as hard as ours; a wall at s = -0.8 an eighth, and the way behind it is still %.1f grains long" % min(behind)


def f18():
    """with the light given that no law gives, what the nine on our plane would say; and KIND granted, the nine owed"""
    a = {k: verdict(P[k], "body", give_light=True, give_kind=True)[:2] for k in P if k[0] in "346"}
    b = {k: verdict(P[k], "body", give_kind=True)[:2] for k in P if k[0] in "2578"}
    OUT["given"] = (a, b)
    ok = a["3.3"][1] == a["4.3"][1] == a["6.3"][1] == ("SKY" if not m("f18") else "HOLD") and all(a[k] == (("open", "STOCK") if k[2] == "1" else ("yes", "")) for k in a if k[2] != "3")
    n = lambda q, v: sum(x[0] == v for x in q.values())
    ok &= b["5.3"] == ("open", "STOCK") and all(b[k] == ("yes", "") for k in ("2.2", "5.2", "7.2", "8.2")) and b["8.3"][0] == "no"
    return ok, "KIND granted, off our plane: %d yes, %d open, %d no; light granted too, on it: %d, %d, %d" % (*(n(b, v) for v in ("yes", "open", "no")), *(n(a, v) for v in ("yes", "open", "no")))


def f19():
    """the eleven through the same ten: what is on record comes out again"""
    got = {k: verdict(d, "body")[:2] for k, d in OLD.items()}
    want = {"a(n)": ("no", "WHOLE"), "y(n)": ("no", "STOCK"), "b(n)": ("no", "STOCK"), "2b": ("no", "SKY"), "2c": ("no", "SKY"), "2P": ("no", "SKY")}
    if m("f19"): want["a(n)"] = ("yes", "")
    return all(got[k] == want.get(k, ("yes", "")) for k in got), ", ".join("%s %s %s" % (k, *v) for k, v in got.items())


def spans():
    """s: our sky's age, and light's way since it began, by our own clock today (67.4, 0.315; radiation with three neutrinos)"""
    h = 67.4e3 / 3.0857e22; rad = 2.473e-5 / .674 ** 2 * (1 + .2271 * 3.046); f = lambda a: math.sqrt(rad + .315 * a + (.685 - rad) * a ** 4)
    return quad(lambda a: a / f(a), 0, 1, limit=300)[0] / h, quad(lambda a: 1 / f(a), 0, 1, limit=300)[0] / h


AGE, WAY = spans()


def fate(d, thing="flesh"):
    """X1: torn or whole if kept at its depth; if loose and begun with our sky; if loose, laid later with a push that fits"""
    lo, hi, size = SPEED[thing]; x = math.exp(d["e"]) if not m("f21") else 1.
    return tuple("torn" if h * size > hi else "whole" for h in (x * C / LSKY, x / WAY, 0.))


def f21():
    """X1: depth alone decides nothing: the six that the growth tears are whole if laid later; own time so far under light's way over e^e"""
    six = [k for k, d in P.items() if d["grow"] and fate(d) != ("whole",) * 3]
    ok = six == ["2.3", "3.3", "4.3", "6.3", "7.3", "8.3"] and all(fate(P[k]) == ("torn", "torn", "whole") for k in six)
    return ok and 3.2 < WAY / AGE < 3.5, "only if kept or as old as our sky: %s; age %.1f, light's way %.1f billion years" % (", ".join(six), AGE / YEAR / 1e9, WAY / YEAR / 1e9)


def f20():
    """the two tables on disk are this program's"""
    try:
        a = open(os.path.join(HERE, "REGIONS-1031.tsv"), encoding="utf-8").read(); b = open(os.path.join(HERE, "POSITIONS-1031.tsv"), encoding="utf-8").read()
    except OSError as x:
        return False, str(x)
    if m("f20"): b += "x"
    return a == regions() and b == positions() and a.count("\n") == 9 and b.count("\n") == 25, "8 rows and 24 rows"


CHECKS = [f01, f02, f03, f04, f05, f06, f07, f08, f09, f10, f11, f12, f13, f14, f15, f16, f17, f18, f19, f20, f21]
MUTANTS = [(f, f.__name__) for f in (f01, f02, f03, f04, f05, f06, f07, f09, f13, f14, f15, f16, f17, f18, f19, f20, f21)] + [
    (f08, "growth"), (f10, "hold"), (f10, "weight"), (f11, "lasts")]


# ---- the tables -------------------------------------------------------------------------------------------------------
def pair(f, form="%.1e"):
    v = []
    for l in ELLS:
        x = sorted({form % f(l, a) for a in wall(l)}, key=float); v.append(" to ".join(x))
    return "; ".join(v)


LIGHT = {1: "ours, held by 675's field and the walls", 0: "none: our plane's ends within 1e-19 m, and the bulk's filling shuts it out (675, 676)", 2: "ours and no other, even along the way let go (961); by it nothing charged can be there but us"}


def regions():
    h = ["region", "name", "held by", "places", "directions open", "own bend, squared", "bend's length, m", "pull of the bare place, m/s2",
         "a thing let go is off its place in, s (own watch)", "light", "matter that could be there", "gravity, by distance (own metre)", "how long a sky there lasts",
         "near end (toward our place)", "far end (inward)", "sheets to lay for a sky of four", "stands on", "its three"]
    rows = []
    near, far, _ = OUT.get("law", (0.46, 0.85, 0))
    for r in range(1, 9):
        p, w = REG[r]; k = ways(r) - 4; f = 3 - w
        b2 = " + ".join(([] if p else ["1/l^2"]) + ([] if not f else ["%s/a^2" % f])) or "nought, but for the dark energy"
        mat = ("all kinds we know" if r == 1 else "what light can't hold: nothing bare; on sheets laid there, ours or its mirror image, if they hold the same four fields (KIND)" if not p
               else "our own grains, spread a wall's reach wide; of another's only what has no charge")
        rows.append([r, RNAME[r], ("our plane, " if p else "") + ("%d wall%s" % (w, "" if w == 1 else "s") if w else ("no wall" if p else "nothing")), places(r), ways(r), b2,
                     "-" if r == 1 else pair(lambda l, a: 1 / bend(r, l, a)), "0" if r == 1 else pair(lambda l, a: C * C * bend(r, l, a)),
                     "stays" if r == 1 else pair(lambda l, a: math.pi / 2 / bend(r, l, a) / C), LIGHT[1 if r == 1 else 2 if p else 0], mat,
                     "1/r^6 under 0.46 a, 1/r^3 to 0.85 l, 1/r^2 beyond" + ("" if r == 1 else "; at a bare place e folds down 1/r^2 only from some l x e^(e/3) on (region 2, computed)" if r == 2 else "; by light's count alike in all eight (815)"),
                     "by its push: for ever if it fits or is a hair over, else pi(l/c)/root(g^2-1)" if r == 1 else "as many beats as ours (exact); by own clocks its e-fold is e^e times shorter than our 17.5 billion years",
                     "the top: gravity 1.1e16 to 4.5e16; 7e18 to 2.8e19 of ours, where existence ends" if r == 1 else ("our plane's skin, 1e-19 m; a sheet like ours can lie 1.0e-17 to 1.7e-17; 2.5e-16 to 4.2e-16 m off (815)" if r == 2 else "one grain off each wall: nearer there is no place of its own"),
                     "gravity nought, never reached; 2e-71; 4e-63 with our dark energy" if r == 1 else "the foot, all round, where clocks stop as seen from here: %.0f to %.0f folds down" % OUT["feet"][r],
                     k, ("WORLD (999)" if r in (1, 2) else "WORLD and WALLS (L178, dropped at 971)") + ("; that three walls cross our plane there: WALLS" if r == 1 else ""), ", ".join(x for x in P if x[0] == str(r))])
    return "\n".join("\t".join(map(str, x)) for x in [h] + rows) + "\n"


def far_m(d):
    """how far from us by light's count, m: down the depth; past each wall let go"""
    p, w = REG[d["r"]]; f = 3 - w; flat = p or d["turned"]
    if d["r"] == 1: return "here"
    s = (math.exp(d["e"]) - 1) / max(1, f + (0 if flat else 1)); a = []
    if not p: a.append("down " + ("1.7e-17; 4.2e-16" if flat else pair(lambda l, a_: s * l)))
    if f: a.append("past each wall " + pair(lambda l, a_: s * a_))
    return ", ".join(a)


def amounts(d):
    r, e = d["r"], d["e"]; p, w = REG[r]; f = 3 - w
    if r == 1: return d["where"]
    if d["key"] == "2.2": return "across the level strip between the planes"
    if d["turned"]: return "across the strip, and one reach (by light's count) past each of %d wall%s" % (f, "" if f == 1 else "s")
    if d["key"].endswith(".2"): return "one reach (by light's count) past each of %d wall%s" % (f, "" if f == 1 else "s")
    n = f + (0 if p else 1)
    return "%.0f folds down%s" % (e, "" if n == 1 else ", an equal part of them along each of the %d ways let go" % n)


def laid(d):
    r = d["r"]; p, w = REG[r]; f = 3 - w
    if r == 1: return "nothing to lay"
    a = []
    if not p: a.append("our plane's opposite, strip level (s = 0)" if d["turned"] else "a plane that leans on us, s = -0.5, pushing half as hard as ours")
    if f: a.append("%d wall%s that lean%s, s = -0.8, an eighth of a wall's push" % (f, "" if f == 1 else "s", "s" if f == 1 else ""))
    return "; ".join(a)


def elements(al):
    return {1.0: "82 of the first 90, as here", .65: "1 to 120 (record: 120 last at 0.65)", 1.25: "fewer than here: iodine nearly lost, and no hydrogen", .3: "1 to some 240 (record: 240 at 0.305)"}[al]


def biggest(d):
    if d["key"] == "1.1": return "stars, clumps of galaxies"
    if d["key"] == "1.2": return "firm things of %.2g to %.1g kg; more is crushed by its own pull" % tuple(70 * (b / grav(d)) ** 1.5 for b in BONDS)
    if d["key"] == "1.3": return "whatever holds by its own firmness; no star, no planet by its own pull"
    e = d["e"]; R = 549 / growth(e)
    if e < 1.5: return "stars, if it has the stuff"
    if e < OUT.get("lump", 16.9): return "clumps of cold stuff by their own pull, no star (gravity under 1e-5)"
    if R > 1e-9: return "a rock %.0e m wide" % R
    return "a bare core" if e < torn("core")[0] else "nothing that is made of grains"


def holeat(d):
    r, E, most, wide = OUT["hole"]; k = d["key"]; x = OUT["x"][k]
    if k == "1.2": return "%.1e m; %.1e J; room N; wide there, four-way" % OUT["1.2"]
    if not OUT["cover"][k]: return "none: a hole here holds under 19,000 bits, or reaches up to us and holds far more than a body's README"
    s = "%.1e; %.1e m; %.1e; %.1e J; room N; " % (r[0] / x, r[1] / x, E[0] * x, E[1] * x)
    if d["r"] <= 2: return s + "as ours, five-way"
    return s + "it covers every place past the walls on its plane, " + ("ours too" if REG[d["r"]][0] or d["turned"] else "not ours")


def iv(d):
    if d["r"] <= 2: return "yes: a hole, and one for a body's README fits"
    return "open: a hole of its own fits only with 300 to 19,000 bits, under 4 grains wide, where Einstein's law isn't to be trusted"


def say(d, t, bare=False):
    v = verdict(d, t, bare=bare)
    if v[0] == "yes": return "yes"
    if v[0] == "no": return "no: %s (%s)" % (v[1], v[2]) + ("; also " + ", ".join(v[3][1:]) if v[3][1:] else "")
    return "open: " + ", ".join("KIND" if c == "HOLD" else c for c in v[4])


BUILD = {1: "A", 2: "A", 3: "B", 4: "B", 6: "B", 5: "C", 7: "C", 8: "C"}


def positions():
    h = ["position", "region", "name", "where", "how far from us by light's count, m", "folds e", "gravity, of ours", "Planck length and light by the beat, of ours", "directions open when bare",
         "what is laid there (b)", "sign", "light's strength, of ours", "electron's weight, of ours", "other amounts of matter", "sky's warmth, own K", "how full", "own sky's e-fold, if kept", "own sky's radius, m, if kept",
         "why lawful", "a test of", "elements", "largest thing that holds together (if KIND)", "hole for a body's README, own rulers", "expected, bare (a): a 70 kg body",
         "expected, laid (b): a 70 kg body", "expected: one molecule (water, or one hand of an amino acid)", "expected: a grain of 1 mm", "expected: (iv) a thing of gravity alone",
         "if its light were its own (no law gives it)", "builder", "status", "X1: a body if kept; if loose and begun with us; if loose and laid later", "X1: own time so far, kept; laid later at the most, s"]
    rows = []
    for k, d in P.items():
        g = grav(d); gs = "%.2g" % g if g > 1e-3 else "%.1e" % g; gr = d["grow"]; T = 17.5e9 * math.exp(-d["e"])
        fold = "none: its push fits" if not gr else ("%.3g billion years" % (T / 1e9) if T > 1e7 else "%.1e years" % T if T > 1 else "%.1e s" % (T * YEAR))
        give = "-"
        if REG[d["r"]][0] and d["r"] > 1:
            v = verdict(d, "body", give_light=True, give_kind=True); give = "%s: %s" % (v[0], v[1]) if v[1] else v[0]
        rows.append([k, d["r"], d["name"], amounts(d), far_m(d), "%.3g" % d["e"] if d["r"] > 1 else "its own", gs, "%.2g" % math.sqrt(g), ways(d["r"]), laid(d), d["sign"], d["al"], d["me"],
                     "step one to one; strong pull, neutron, neutrinos, families as ours", "%.1f" % d["T"] if d["T"] > 1 else "1 or less", d["full"], fold, "%.1e" % (LSKY * math.exp(-d["e"])) if gr else "no edge",
                     d["why"], d["test"], elements(d["al"]), biggest(d), holeat(d), say(d, "body", True), say(d, "body"), say(d, "water"), say(d, "grain"), iv(d), give, BUILD[d["r"]], "expected",
                     "; ".join(fate(d)) if d["grow"] and d["r"] > 1 and k != "2.2" else "-", "%.1e; %.1e" % (AGE * math.exp(-d["e"]), min(AGE, WAY * math.exp(-d["e"]))) if d["r"] > 1 else "-"])
    return "\n".join("\t".join(map(str, x)) for x in [h] + rows) + "\n"


WORDS = [
    ("ANYN-1001.md", "longer than light takes across the body, 3e-9 s: a bare least, chosen",
     "longer than light takes across the body, 3e-9 s: a bare least, chosen; *and by n's own clock it grows by less than some 2 to 5 e-folds a second, or flesh is pulled out of shape. Depth decides that, from 41 to 43 reaches down, only where something keeps n there or where n is as old as our sky (1031)*"),
    ("CHECK-ANYN-1001.md", "There one line is left, gravity under the body's own hold (c15): M's condition, derived.",
     "There one line is left above, gravity under the body's own hold (c15): M's condition, derived. *And its sky may not grow too fast (1031). Kept at its depth, or as old as our sky, it is too fast for flesh from 41 to 43 reaches down. Laid later, with a push that fits, it stands at any depth.*"),
    ("CHECK-ANYN-1001.md", "| sky lasts | over the time light takes across the body | standing at all | a bare least, chosen |",
     "| sky lasts, *and grows slowly (1031)* | over the time light takes across the body; *under some 2 to 5 e-folds a second by n's own clock* | standing at all | a bare least, chosen; *an estimate* |"),
]


def words():
    print("the changes of words have been carried or wait (CHECK-POSITIONS-X1.tsv, -X2.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    bad = 0
    for f, old_, new in WORDS:
        n = open(os.path.join(DOCK, f), encoding="utf-8").read().count(old_); bad += n != 1
        print("%s %d  %s ..." % (f, n, old_[:60]))
    print("words: %d old texts, %d not standing once" % (len(WORDS), bad)); return bad


def selftest():
    good = 0
    for f in CHECKS:
        ok, t = f(); good += bool(ok); print("%s %s %s" % (f.__name__, "ok " if ok else "BAD", t))
    print("%d of %d" % (good, len(CHECKS))); return good != len(CHECKS)


def mutants():
    global MUT
    for f in CHECKS: f()
    caught = 0
    for f, name in MUTANTS:
        MUT = name; ok = f()[0]; MUT = ""; f()
        caught += not ok; print("%s in %s: %s" % (name, f.__name__, "caught" if not ok else "MISSED"))
    print("%d of %d broken copies caught" % (caught, len(MUTANTS))); return caught != len(MUTANTS)


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]
    if "--write" in a:
        for f in CHECKS[:-1]: f()
        open(os.path.join(HERE, "REGIONS-1031.tsv"), "w", encoding="utf-8").write(regions())
        open(os.path.join(HERE, "POSITIONS-1031.tsv"), "w", encoding="utf-8").write(positions())
    if "--table" in a:
        for f in CHECKS[:-1]: f()
        for k, d in P.items():
            print(k, d["name"], "|", "%.1e" % grav(d), "|", say(d, "body"), "|", say(d, "water"), "|", say(d, "grain"), "|", biggest(d))
    sys.exit((selftest() if "--selftest" in a else 0) or (mutants() if "--mutants" in a else 0) or (words() if "--words" in a else 0))
