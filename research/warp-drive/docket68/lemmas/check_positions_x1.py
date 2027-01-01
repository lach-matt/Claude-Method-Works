#!/usr/bin/env python3
"""Second reader X1 of item 1031: FRAME and BUILDA, and a laid sheet's own growth, gravity and time for all 24. Own code.
exact:    p01 (long way), p02, p03, p06, p09, p14; computed: p01 (by distance), p04, p05, p07, p08, p10; estimate: p11 to p13, p15
Units: one reach of our depth is 1 where no other is named. Sky: 67.4, 0.315 (measured, recalled), warmth 2.7255 K.
Run: python3.11 -B check_positions_x1.py [--selftest | --mutants | --tsv | --words]"""
import math, os, sys
import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.special import iv, jv, kv, sici
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__)); BOX = os.path.dirname(HERE)
S31 = DOCK = BOX
C, G, HB, KB, YEAR = 2.99792458e8, 6.6743e-11, 1.054571817e-34, 1.380649e-23, 3.15576e7
H0 = 67.4e3 / 3.0857e22; OM = .315; OR = 2.473e-5 / .674 ** 2 * (1 + .2271 * 3.046); OL = 1 - OM - OR; T0 = 2.7255
ELL = (0.667e-9, 10.607e-6); SOFT = (1e3, 1e4); ROCK = 1e8; BODY = 1.7
MUT, OUT = set(), {}
E = lambda a: math.sqrt(OR + OM * a + OL * a ** 4)       # size squared times growth, over ours today


def m(k): return k in MUT


# ---- a loose sheet's pull, from five directions ------------------------------------------------------------------------
def delta(q, e, s, k2=None):
    """gravity's wave between two spots of a sheet e folds down, by its own metre: our plane above it (like sides), bend 1 on
    the way, 1/s past it; a spike on the sheet; q: one over length"""
    k2 = 1 / s; p = q * math.exp(-e)
    b = (iv(1, p) * kv(2, p) - iv(2, p) * kv(1, p)) / (2 * kv(1, p) * kv(2, p))
    up = q * (iv(1, q) - b * kv(1, q)) / (iv(2, q) + b * kv(2, q)); down = -q * kv(1, q / k2) / kv(2, q / k2)
    return 1 / (up - down)


def wave(e, s): return 1 / (math.exp(2 * e) - (1 - s) / 2)   # what of gravity's own wave is there: turns light, makes ripples


def pull(e, s):
    """bodies on a loose sheet far apart, over ours: four thirds of the wave's part and the sheet's own bending"""
    return 4 / 3 * wave(e, s) + (2 / 3 if not m("pull") else 1 / 3) / (1 - s)


def near_pull(r, e, s):
    """the same at own distance r, by a sine sum"""
    top = 300.; f = lambda q: q * delta(q, e, s) - .5
    v = quad(f, 1e-9, top, weight="sin", wvar=r, limit=800)[0]; tail = f(top) * top * (math.pi / 2 - sici(top * r)[0])
    return 4 / 3 * (2 / math.pi * (v + tail) + 1 / (math.pi * r)) + 2 / 3 / (1 - s)


def p01():
    """own road, from five directions: a loose half-push sheet pulls bodies with 4/3 of ours from about three reaches on"""
    ok = True
    for e in (.35, 3., 13.):
        for s in (.5, 1 / 3):
            q = 1e-5 * math.exp(-e); ok &= abs(delta(q, e, s) * q * q / wave(e, s) - 1) < 1e-4
    far = [near_pull(r, 13., .5) for r in (1., 3., 10.)]; lit = near_pull(10., 13., 1 / 3); half = pull(.3466, .5)
    OUT["far"] = far; OUT["half"] = half
    return ok and abs(far[2] / pull(13., .5) - 1) < 2e-3 and abs(far[1] - 4 / 3) < .01 and abs(lit - 1) < 3e-3, \
        "13 folds down, half push: %.2f, %.3f, %.3f of ours at 1, 3, 10 reaches; lit by our own field: %.3f; laid loose where half our gravity is: %.2f" % (*far, lit, half)


def p02():
    """the jump's law: a loose leaning sheet's growth squared goes as minus its push and stuff; even dust falls in three times as
    hard as two bodies draw; whole life 34 billion years as thin at its widest as we are; a push may miss by little"""
    X, k1, k2, K, r = sp.symbols("X k1 k2 K r", positive=True)
    join = sp.sqrt(X + k2 ** 2) - sp.sqrt(X + k1 ** 2) - (k2 - k1)
    rate = sp.simplify(K * r / 3 / sp.diff(join, X).subs(X, 0))     # X per K r/3, first order
    half = sp.simplify(rate.subs({k2: 2 * k1}) / (K * k1 * r / 3)); third = sp.simplify(rate.subs({k2: 3 * k1}) / (K * k1 * r / 3))
    if m("sign"): half = -half
    dust = -half / 3; life = 8 / 3 / math.sqrt(4 * OM) / H0 / YEAR
    miss = [[(h * l / C) ** 2 / 4 for h in (1.66, 5.26)] for l in ELL]
    OUT["life"] = life; OUT["miss"] = miss
    return half == -4 and third == -3 and abs(float(dust) - pull(40., .5)) < 1e-9 and abs(life / 3.45e10 - 1) < .01, \
        "growth squared: -4 (half push), -3 (push as ours) times ours for the same stuff; a third of it is the pull, 4/3 and 1; life %.1e years; miss under %.0e; %.0e" % (life, miss[0][0], miss[1][0])


def p03():
    """the record had it: CHECK-EQNS-807, 3 (K6), for any plane of push above nought down the depth: the same formula, and never
    under two thirds"""
    e, be = sp.symbols("e be", positive=True)                # be = (1 - s)/2
    A2 = sp.exp(-2 * e); c1, c2 = 1, -be * A2
    old = A2 * (2 / (3 * (c1 + c2)) - 1 / (6 * c2)) / sp.Rational(1, 2)
    new = sp.Rational(4, 3) / (sp.exp(2 * e) - be) + sp.Rational(1, 3) / be * (1 if not m("old") else 2)
    low = min(pull(x, s) for x in np.linspace(0, 8, 60) for s in np.linspace(0, .99, 60))
    return sp.simplify(old - new) == 0 and low >= 2 / 3, "the same to the letter; least %.3f" % low


# ---- own time and growth -----------------------------------------------------------------------------------------------
def skies():
    age = quad(lambda a: a / E(a), 0, 1, limit=300)[0] / H0; way = quad(lambda a: 1 / E(a), 0, 1, limit=300)[0] / H0
    return age, way, quad(lambda a: 1 / E(a), 1, np.inf)[0] / H0, 1 / (H0 * math.sqrt(OL))


AGE, WAY, TOGO, FOLD = skies()                            # s: our age; light's way since our start; what is to come; our e-fold


def own(e):
    """own time so far and own e-fold: kept; loose and begun with us; loose, laid later (most)"""
    x = math.exp(e); gone = quad(lambda a: 1 / E(a), 0, 1 / x, epsabs=0, limit=300)[0] / H0     # light's way up to the meeting
    return dict(kept=(AGE / x, FOLD / x), begun=(WAY / 2 / x, WAY / x), later=((WAY - gone) / x if not m("later") else 9 * WAY / x, math.inf))


def p04():
    """own time: no sheet under us has had more than light's way over e^e; kept it is our age over e^e; C's hours are right to 3.4"""
    t = {e: own(e) for e in (13., 20., 30., 40., 50.)}; yrs = [t[13.][k][0] / YEAR for k in ("kept", "begun", "later")]
    # second road: a sheet with size a_n = v w (w light's way): time = v w^2/2, growth = 1/(v w^2)
    v = 1e-6; w = WAY; tau = quad(lambda y: v * y, 0, w)[0]; grow = v / (v * w) ** 2
    OUT["own"] = t
    ok = abs(grow * 2 * tau - 1) < 1e-9 and 3.2 < t[20.]["later"][0] / t[20.]["kept"][0] < 3.5 and abs(t[20.]["kept"][0] / YEAR / 28.4 - 1) < .02
    return ok and abs(yrs[2] / 1.04e5 - 1) < .02, "13 folds: %.1e, %.1e, at most %.1e years; 20: %.0f to %.0f years; 50: %.0e to %.0e s; age %.2f, way %.1f, e-fold %.1f billion years" % (
        *yrs, t[20.]["kept"][0] / YEAR, t[20.]["later"][0] / YEAR, t[50.]["kept"][0], t[50.]["later"][0], AGE / YEAR / 1e9, WAY / YEAR / 1e9, FOLD / YEAR / 1e9)


def p05():
    """a loose sheet that hasn't grown was met by our plane when our sky was e^e times smaller: warmth and our age then"""
    res = {}
    for e in (3.1, 13., 20., 30., 50.):
        a = math.exp(-e) if not m("met") else math.exp(-e / 2)
        res[e] = (T0 / a, quad(lambda y: y / E(y), 0, a, epsabs=0, limit=300)[0] / H0)
    seen = math.log(4e6 * 1.602e-19 / KB / T0)               # helium: our sky was over 4 MeV warm (recalled)
    gev = lambda e: res[e][0] * KB / 1.602e-10
    M5 = [((2.435e18) ** 2 * 1.97327e-16 / l) ** (1 / 3) for l in ELL]; end = [math.log(x / (T0 * KB / 1.602e-10)) for x in M5]
    OUT["met"] = res; OUT["seen"] = seen; OUT["end"] = end
    return abs(res[13.][0] / 1.2e6 - 1) < .02 and 3 < res[13.][1] / YEAR < 5 and 23 < seen < 24.5 and 45 < end[1] < end[0] < 55, \
        "3.1 folds: our sky at %.0f K; 13: %.1e K, %.1f years old; 50: %.0e GeV; seen back to %.1f folds; Einstein's law to %.0f; %.0f" % (
            res[3.1][0], res[13.][0], res[13.][1] / YEAR, gev(50.), seen, *end)


def p06():
    """flesh: kept, torn from 41.4 to 42.5 folds; begun with us and loose, from 42.3 to 43.5; laid later with a push that fits, never"""
    lim = [math.sqrt(8 * y / 1e3) / BODY for y in SOFT]
    k = [math.log(h * FOLD) for h in lim]; b = [math.log(h * WAY) for h in lim]
    if m("torn"): b = k
    six = {p: (e > k[1], e > b[1], not math.isinf(own(e)["later"][1])) for p, e in (("2.3", 50.), ("3.3", 100.), ("4.3", 90.), ("6.3", 110.), ("7.3", 60.), ("8.3", 80.))}
    OUT["torn"] = (k, b)
    return abs(k[0] - 41.36) < .05 and abs(k[1] - 42.51) < .05 and 42.2 < b[0] < 42.5 and 43.3 < b[1] < 43.6 and all(v == (True, True, False) for v in six.values()), \
        "%.2f to %.2f; %.2f to %.2f; the six x.3 and 2.3: no, no, not torn" % (*k, *b)


def p07():
    """hidden from us: today from 4.4 folds down by the Sun's measure, 2.4 by our oldest light; but that light is old, and a sheet
    that hasn't grown lay 7.0 folds nearer then"""
    at = lambda s, w: .5 * math.log((1 - s) / 6 * (2 * w + 3))
    today = [at(s, 4e4) for s in (.5, 1 / 3)]; first = [at(s, 692.) for s in (.5, 1 / 3)]; z = math.log(1091) if not m("old light") else 0.
    way = quad(lambda a: 1 / E(a), 0, 1 / 1091, epsabs=0, limit=300)[0] / H0; grown = z - math.log(WAY / way)
    OUT["hid"] = (today, [f + z for f in first], [f + grown for f in first])
    return abs(today[0] - 4.43) < .05 and 9.3 < first[0] + z < 9.6, "today %.1f; %.1f; not grown since the oldest light %.1f; %.1f; grown as it can %.1f; %.1f" % (*today, *OUT["hid"][1], *OUT["hid"][2])


def p08():
    """a holder that keeps a sheet against our growth may be soft: its own wave under half n's own sky. Nearer than that wave bodies
    still draw each other with 4/3 (or 1) of ours. So kept and weak aren't one"""
    reach = {e: C * FOLD / math.exp(e) / 2 for e in (13., 20., 30., 40., 50.)}
    if m("soft"): reach = {e: 1e-4 for e in reach}
    LY = C * YEAR; OUT["reach"] = reach
    return 1.9e4 < reach[13.] / LY < 2.1e4 and 17 < reach[20.] / LY < 19 and 1.5e4 < reach[50.] < 1.7e4, \
        "%.0f light-years at 13 folds, %.0f at 20, %.0e m at 30, %.0e m at 40, %.0f km at 50" % (reach[13.] / LY, reach[20.] / LY, reach[30.], reach[40.], reach[50.] / 1e3)


def p09():
    """a sheet lit by our own heavy field pushes as hard as ours: its bend past it is three times ours on the way, the bulk's constant
    steps by 168; and then bodies on it draw each other just as we do"""
    k1, k2 = 1, 3 if not m("lit") else 2; s = sp.Rational(k1, k2)
    step = 21 * (k2 ** 2 - k1 ** 2); own_pull = sp.Rational(2, 3) / (1 - s)
    return own_pull == 1 and step == 168 and 21 * (4 - 1) == 63 and k2 - k1 == 2, "s -1/3, step %d, pull %s" % (step, own_pull)


def p10():
    """823's holder, a field with a value of its own on each plane (ours 0.1): down to which depth it beats our growth"""
    def deepest(eps, l, u0=.1, s=.5):
        nu = 2 + eps; f = lambda e: l / math.sqrt(2 * nu * eps ** 2 * u0 * math.exp(-2 * eps * e) / (3 * s)) * (1 if not m("823") else 1e-9) - C * FOLD / math.exp(e) / 2
        return brentq(f, 0, 200)
    x = 2 ** -.5; known = 1 / math.sqrt(2 * 3 * .1 * x * x / (3 * 2 / 3 * (1 - x ** 6))) * ELL[0]     # d(n) on record: 1.6e-9 m
    one = [deepest(1., l) for l in ELL]; soft = [deepest(.2, l) for l in ELL]; OUT["823"] = (one, soft)
    return abs(known / 1.6e-9 - 1) < .03 and 38 < one[0] < 42 and 33 < one[1] < 37, "record's d(n) %.1e m; to %.0f; %.0f folds as worked there, %.0f; %.0f for a run five times gentler" % (known, *one, *soft)


def p11():
    """1.2: own weight on flesh, rock, a cell; 1.3: no growth, five-way pull at a body's size"""
    R = (3 * 70 / (4 * math.pi * 1e3)) ** (1 / 3); press = 2 * math.pi / 3 * G * 1e6 * R * R
    bear = [y / press for y in SOFT]; g = 1e15 if not m("1.2") else 1e7
    cell = [2 * math.sqrt(y / (2 * math.pi / 3 * G * g * 1e6)) for y in SOFT]
    kappa = 8 * math.pi * G / C ** 2; grow = kappa * ELL[1] * OM * 3 * H0 ** 2 / (8 * math.pi * G) / 6 * C      # five-way law: growth goes as stuff
    near = [8 / (3 * math.pi) * l / BODY for l in ELL]
    OUT["1.2"] = (bear, cell)
    return 1e8 < bear[0] < 1.2e8 and g > 1e4 * bear[1] and 1.5e-4 < cell[0] < 2e-4 and grow < 1e-45 and abs(near[0] / 3.3e-10 - 1) < .02, \
        "flesh bears %.0e to %.0e, 1.2 has %.0e; cells to %.2f to %.2f mm; 1.3 grows under %.0e a second, pull %.0e; %.0e at a body's size" % (*bear, g, cell[0] * 1e3, cell[1] * 1e3, grow, *near)


def p12():
    """has a star burnt out yet? the shortest life, 3 million years (recalled), goes as light's strength squared over the pull"""
    life = lambda al, g: 3e6 * al ** 2 / g
    had = own(13.)["later"][0] / YEAR * (1 if not m("star") else 1e6)
    loose = brentq(lambda e: own(e)["later"][0] / YEAR - life(1, 1), 1, 30); kept = brentq(lambda e: own(e)["kept"][0] / YEAR - 3e6 * math.exp(2 * e), 0, 30)
    OUT["star"] = (loose, kept)
    return had < life(.65, 4 / 3) and 9 < loose < 10 and abs(kept - 2.8) < .1, "2.1: %.1e years at most, a star there takes %.1e; stars have ended down to %.1f folds (loose), %.1f (kept stiff)" % (had, life(.65, 4 / 3), loose, kept)


def p13():
    """2.2: loose it would add a third to bodies' pull here; told two radii off, the holder's gap 5e-4 to 0.28; 3e-3 to 0.014 radii"""
    LP2 = HB * G / C ** 3; r = [(4 * math.log(2) * 2.5e28 * LP2 * l / (2 * math.pi ** 2)) ** (1 / 3) for l in ELL]
    third = 1 / 3; gap = ((4e-21, 2.4e-18), (5e-19, 2.8e-18)); told = [t / x for t, x in zip((1.7e-17, 4.2e-16), r)]
    if m("2.2"): told = [1, 1]
    ok = all(1.9 < t < 2.1 for t in told) and abs(gap[0][1] / r[0] - .28) < .01 and abs(gap[1][1] / r[1] - .0135) < .001 and third > 1e3 / 6003
    return ok, "told %.1f; %.1f radii; the holder %.0e to %.2f; %.0e to %.3f" % (*told, gap[0][0] / r[0], gap[0][1] / r[0], gap[1][0] / r[1], gap[1][1] / r[1])


def p14():
    """stuff on a loose sheet needs heat in the bulk between us and it, next to nothing; and doesn't weigh on our growth as stuff"""
    a, X, k, K, rho, C1, C2 = sp.symbols("a X k K rho C1 C2", positive=True)
    low = lambda kk, cc: kk + X / (2 * kk) - cc / (2 * kk * a ** 4)
    n = sp.solve(low(2 * k, C2) - low(k, C1) - k - K * rho / 3, X)[0]
    ours = sp.solve(low(k, C1) + low(k, 0) - 2 * k - K * rho / 3, X)[0]                  # no amount of n's in it
    need = 2 * 4 * OM * math.exp(-4 * 13) / 2; OUT["heat"] = need
    ok = sp.expand(n - (-sp.Rational(4, 3) * K * k * rho + (2 * C1 - C2) / a ** 4)) == 0 and not ours.has(C2)
    return ok and (need < 1e-20 if not m("heat") else need > 1), "heat of %.0e of what fills our sky does; our growth knows only the bulk's heat, one over size to the fourth" % need


def p15():
    """the frame against page C: at a bare place 1/r^2 takes over at e^(e/3) reaches, not e^(2e/7); and only the stiffly kept"""
    e = 20.; near = lambda r: quad(lambda x: x * jv(2, x) ** 2 * math.exp(-x * r), 0, 60 / r, limit=300)[0]      # the bulk's own waves, bodies r apart
    six = [near(r) * r ** 6 for r in (20., 40.)]; far = (six[1] / 2 * math.exp(2 * e)) ** (1 / 6)                    # against the held wave, 2 e^(-2e)
    grow = (e / 3 if not m("third") else 2 * e / 7)
    return abs(six[1] / (120 / 64) - 1) < .02 and abs(math.log(far) - grow) < .1, "%.0f reaches at 20 folds, %.1e; %.1e m" % (far, far * ELL[0], far * ELL[1])


# ---- the verdicts -----------------------------------------------------------------------------------------------------
HEAD = ["position", "folds", "bare: body; molecule; grain; hole", "laid: 70 kg body", "laid: water; one hand of an amino acid", "laid: 1 mm grain", "laid: a hole",
        "premises it hangs on", "first condition that fails, or what decides", "its number", "if kept", "if loose and begun with us", "if loose, laid later, push fits",
        "own time so far: kept; begun with us; laid later, at the most", "light meant, and its maker", "the builder's body verdict", "mine on it", "how sure"]
DEEP = {"2.1": 13, "2.3": 50, "3.1": 13, "3.2": .693, "3.3": 100, "4.1": 20, "4.2": 1.0986, "4.3": 90, "5.1": 20, "5.2": .693, "5.3": 40, "6.1": 30, "6.2": 1.3863, "6.3": 110,
        "7.1": 30, "7.2": 1.0986, "7.3": 60, "8.1": 13, "8.2": 1.3863, "8.3": 80}
THINGS = {"body": math.sqrt(8.), "water": math.sqrt(4.8 * 1.602e-19 / 1.6605e-27), "grain": math.sqrt(8 * ROCK / 2650)}
SIZE = {"body": 1.7, "water": 1e-10, "grain": 1e-3}; HIGH = {"body": math.sqrt(80.), "water": THINGS["water"], "grain": THINGS["grain"]}


def holds(e, thing, how):
    h = {"kept": math.exp(e) / FOLD, "begun": math.exp(e) / WAY, "later": 0.}[how]
    if m("holds") and how != "later": h = 0.
    return h * SIZE[thing] < HIGH[thing]


def say(t):
    return "%.1e years" % (t / YEAR) if t > 3e7 else "%.1e s" % t


def rows():
    T = [HEAD]; BARE2 = "no; no; no; yes, but it slides off"; BAREON = "no; no; no; only a small one of its own (300 to 19,000 bits past one wall, 1/8, 1/27 past two, three), not redone"
    K5 = "K5, n's own light on its way, and B1, the electric pull; both made by n's own charges"; K7 = "K7 (proposed), a light of another kind of matter on our plane, and its pull; made by that matter's charges"
    one = lambda *a: T.append(list(a))
    one("1.1", "-", "nothing to lay", "yes", "yes; yes", "yes", "yes", "none", "none fails", "measured", "-", "-", "-", "13.8e9 years", "F1, B1, made by our charges", "yes", "stands", "measured")
    one("1.2", "-", "nothing to lay", "no", "yes; yes", "yes", "yes", "a push that fits", "WEIGHT", "gravity 1e15 against %.0e to %.0e for flesh" % tuple(OUT["1.2"][0]), "-", "-", "-", "own, as it likes", "B1 and K5, made by its own charges", "no", "stands, own sum", "sure; the flesh's number an estimate")
    one("1.3", "-", "nothing to lay", "yes, if cores may be made new (1022, 1030); as its stock lies open", "yes; yes", "yes", "yes", "a push that fits", "STOCK only", "4.2e28 grains in reach; growth nought", "-", "-", "-", "own, as it likes", "B1 and K5, made by its own charges; no F2, no star stands", "yes by 1030", "stands, with the «if» that y(n) and b(n) have too", "sure on that reading")
    for p, e in sorted(DEEP.items()):
        t = own(e); ages = "; ".join(say(t[k][0]) for k in ("kept", "begun", "later")); reg, pos = p.split(".")
        v = {th: [holds(e, th, h) for h in ("kept", "begun", "later")] for th in SIZE}; w = ["whole" if x else "torn" for x in v["body"]]
        near = pos == "2"; off = reg in "2578"
        if near: w[1:] = ["shut out: it would show in our gravity"] * 2; ages = "%s; loose ones are shut out" % say(t["kept"][0])
        prem = {"2": ["BEND", "KIND (SORT, and our heavy field turned there or a light of another make)"], "3": ["WALLS", "SORT", "TWIN"], "4": ["WALLS", "SORT", "TWIN"], "6": ["WALLS", "SORT", "TWIN"],
                "5": ["WALLS", "BEND", "SORT", "LIT", "APART or TWIN"], "7": ["WALLS", "BEND", "SORT", "LIT", "APART or TWIN"], "8": ["WALLS", "BEND", "SORT", "LIT", "APART or TWIN"]}[reg][:]
        if near: prem.append("KEPT, for a loose one so near would show in our gravity")
        if near and off: prem.remove("BEND")
        if not v["body"][0]: prem.append("LATER (laid since our start, loose, push fits)")
        full = lambda th: "open" if not (th == "body" and False) else "no"
        light = K5 if off else K7
        was = {"2.1": "open: KIND; stars make its stock if loose", "2.3": "open if loose, no if kept"}.get(p) or ({"1": "open: TWIN, STOCK", "2": "open: TWIN", "3": "no, torn, whatever the light"}[pos] if reg in "346" else
               {"1": "no by our fields; open with five premises and START", "2": "no by our fields; yes with five premises", "3": "no by our fields; " + ("no, torn" if reg != "5" else "open with premises and START")}[pos])
        if p == "2.1": mine = "open stands; «stars make it» falls, for at most 1.0e5 years of its own have passed; lit by our own fields it is s -1/3, sign turned, light as ours"
        elif p == "2.3": mine = "open only if laid later; loose and as old as our sky it is torn, too"
        elif not v["body"][0]: mine = "changes: «no» leans on KEPT or on its age; open on LATER as well"
        elif reg in "578" and pos in "13": mine = "open stands; START falls if 1030's reading of STOCK is used for all 24 alike"
        elif reg in "346" and pos == "1": mine = "open stands; its STOCK by the one reading"
        else: mine = "stands; «yes» and «open» are one thing here, both on premises"
        fail = ("SKY if kept or as old as our sky" if not v["body"][0] else "no number fails") + ("" if reg == "2" else "; our own kinds of matter: HOLD")
        num = "%.0e m/s kept, %.0e begun with us, nought laid later; flesh bears 3 to 9" % (1.7 * math.exp(e) / FOLD, 1.7 * math.exp(e) / WAY)
        mol = "open" if all(v["water"]) else "open; on LATER, else torn"; gr = "open" if all(v["grain"]) else "open; on LATER, else torn"
        one(p, "%.3g" % e, BARE2 if reg == "2" else BAREON, "open" if v["body"][0] else "open; on LATER, else no", mol, gr, "yes" if reg == "2" or near else "see page B, C; not redone", "; ".join(prem), fail, num, *w, ages, light, was, mine,
            {"2": "own growth and time exact for thin sheets; premises open"}.get(reg, "growth deduced for walls; premises X2's"))
    one("2.2", "0", BARE2, "yes, on premises; by one measure for all 24: open", "the same", "the same", "yes", "L061 (our heavy field holds light), LIGHT8, KEPT (938's holder, four choices), cold from its start", "no number fails", "loose it adds a third to bodies' pull here, 1 in 6,000 allowed; 5e-4 to 0.28; 3e-3 to 0.014 radii off",
        "whole", "shut out by measurement", "shut out by measurement", "our age", K5, "yes, on two premises", "stands as «on premises»; two more named; as warm as we it is shut out (938)", "sums sure; premises open")
    T[1:] = sorted(T[1:], key=lambda r: [int(x) for x in r[0].split(".")])
    return T


def p16():
    """24 rows; who changes; the table on disk is this program's"""
    if "1.2" not in OUT: p11()
    T = rows()[1:]; later = [r[0] for r in T if "on LATER, else no" in r[3]]
    f = os.path.join(BOX, "VERDICTS-X1.tsv"); disk = open(f, encoding="utf-8").read() if os.path.exists(f) else ""
    ok = len(T) == 24 and len({r[0] for r in T}) == 24 and later == ["2.3", "3.3", "4.3", "6.3", "7.3", "8.3"] and all(len(r) == len(HEAD) for r in T)
    hard = [r[0] for r in T if r[3] == "no"]
    return ok and hard == ["1.2"] and disk == table(), "hard no: %s; on LATER: %s" % (", ".join(hard), ", ".join(later))


def table(): return "\n".join("\t".join(r) for r in rows()) + "\n"


def words():
    print("the changes of words have been carried or wait (CHECK-POSITIONS-X1.tsv, -X2.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    """every old text stands once in its file"""
    bad = 0; f = os.path.join(BOX, "CHECK-POSITIONS-X1.tsv")
    for line in open(f, encoding="utf-8").read().splitlines()[1:]:
        n, file, old, new, kind, why = line.split("\t"); base = S31 if file.startswith(("F/", "A/", "B/", "C/")) else DOCK
        c = open(os.path.join(base, file), encoding="utf-8").read().count(old); bad += c != 1; print(n, file, c)
    print("old texts not standing once: %d" % bad); return bad


ALL = [p01, p02, p03, p04, p05, p06, p07, p08, p09, p10, p11, p12, p13, p14, p15, p16]
BROKEN = ["pull", "sign", "old", "later", "met", "torn", "old light", "soft", "lit", "823", "1.2", "star", "2.2", "heat", "third", "holds"]


def selftest():
    good = 0
    for f in ALL:
        ok, txt = f(); good += bool(ok); print(f.__name__, "ok " if ok else "BAD", txt)
    print("%d of %d" % (good, len(ALL))); return good != len(ALL)


def mutants():
    left = []
    for k in BROKEN:
        MUT.clear(); MUT.add(k); caught = False
        for f in ALL:
            try: caught |= not f()[0]
            except Exception: caught = True
            if caught: break
        if not caught: left.append(k)
    MUT.clear(); print("%d of %d broken copies caught %s" % (len(BROKEN) - len(left), len(BROKEN), left)); return bool(left)


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]
    if "--tsv" in a: p11(); open(os.path.join(BOX, "VERDICTS-X1.tsv"), "w", encoding="utf-8").write(table())
    elif "--words" in a: sys.exit(words() > 0)
    elif "--mutants" in a: sys.exit(mutants())
    else: sys.exit(selftest())
