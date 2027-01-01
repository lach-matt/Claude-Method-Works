#!/usr/bin/env python3
"""ownbody_1037.py -- item 1037: a body that looks and behaves like ours, its grains x times as heavy, in step. Own code.
Mended by the second reader (CHECK-LAW-1031.md): a sheet as old as our sky slows, so it presses a body and adds to its weight.
  --selftest  o01 to o22      --mutants  broken copies, each caught by its own check     --table  the 24, one line each
  --write     OWNBODY-1037.tsv        --words  each old text stands once in its file     (python3.11 -B)
One arrangement a sum, held fixed for the sum. Folds e: clocks there go e^e times slower than here. Lengths in n's own metre
(the bulk's, not the atoms'). Pairs: l = 0.667 nm, an example; 10.607 um. exact: o01, o05 (law), o12 (powers), o18;
computed: o02 to o06, o14; estimate: what hangs on flesh's firmness or on a world under the feet."""
import math
import os
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq, minimize
from scipy.special import iv, kv, sici

HERE = os.path.dirname(os.path.abspath(__file__)); BOX = os.path.dirname(HERE)
DOCK = BOX
C, G, HB, KB, YEAR, GEV = 2.99792458e8, 6.6743e-11, 1.054571817e-34, 1.380649e-23, 3.15576e7, 1.602176634e-10
H0 = 67.4e3 / 3.0857e22; OM = .315; OR = 2.473e-5 / .674 ** 2 * (1 + .2271 * 3.046); OL = 1 - OM - OR
E_ = lambda a: math.sqrt(OR + OM * a + OL * a ** 4)
FOLD = 1 / (H0 * math.sqrt(OL)); WAY = quad(lambda a: 1 / E_(a), 0, 1, limit=300)[0] / H0
AGE = quad(lambda a: a / E_(a), 0, 1, limit=300)[0] / H0
ELL = (0.667e-9, 10.607e-6); LP = math.sqrt(HB * G / C ** 3); MP = .93827208
SOFT = (1e3, 1e4); RHO = 1e3; BODY = 1.7; ROUND = (3 * 70 / (4 * math.pi * RHO)) ** (1 / 3)      # Pa; kg/m3; m; m (record)
V = [math.sqrt(8 * y / RHO) for y in SOFT]                                                       # m/s, width times growth (1031)
W = [y / (2 * math.pi / 3 * G * RHO ** 2 * ROUND ** 2) for y in SOFT]                            # gravity flesh bears (1031)
LOOSE = 4 / 3                                            # bodies' pull on a sheet that nothing holds stiffly, half push (1031)
WARM = 310.0; MUT = ""; OUT = {}; np.seterr(over="ignore")


def m(k): return MUT == k
def l5(l): return (LP ** 2 * l) ** (1 / 3)


# ---- 1. the law --------------------------------------------------------------------------------------------------------
def o01():
    """powers of everything, from the law alone: electron x_e, cores x_c times as heavy, light's strength a times ours"""
    a, e, c, g, h = sp.symbols("a e c g h", positive=True); x = sp.symbols("x", positive=True)
    r, p, M, q, k = sp.symbols("r p M q k", positive=True)
    H = p ** 2 / (2 * M) - q / r
    law = sp.simplify(H.subs({M: x * M, p: x * p, r: r / x}, simultaneous=True) / H) == (x if not m("law") else x ** 2)
    # lengths from balance of motion 1/(e r^2) and pull a/r
    L = 1 / (a * e); En = a ** 2 * e; firm = sp.simplify(En / L ** 3); dens = sp.simplify(c / L ** 3); speed2 = sp.simplify(firm / dens)
    weight = sp.simplify(g * dens ** 2 * L ** 2 / firm); torn = sp.simplify(h * L / sp.sqrt(speed2))
    step = {e: x, c: x, a: 1}; on = lambda z: sp.simplify(z.subs(step, simultaneous=True))
    OUT["powers"] = dict(length=on(L), energy=on(En), firmness=on(firm), density=on(dens), speed2=on(speed2), weight=on(weight), torn=on(torn))
    ok = law and on(L) == 1 / x and on(firm) == x ** 4 and on(dens) == x ** 4 and on(speed2) == 1 and on(weight) == g * x ** 2 and on(torn) == h / x
    ok &= sp.simplify(weight - g * c ** 2 / a) == 0 and sp.simplify(torn ** 2 - h ** 2 * c / (a ** 4 * e ** 3)) == 0
    return ok, "H goes to x H; %s" % "; ".join("%s %s" % kv_ for kv_ in OUT["powers"].items())


def bond(me, mc, q=1.0):
    """a proton pair with one electron, worked in fixed units (ours), no scaling used: width of the cloud and distance found by search"""
    def en(z, R):
        w = z * R; S = math.exp(-w) * (1 + w + w * w / 3); J = (1 - math.exp(-2 * w) * (1 + w)) / R; K = z * (1 + w) * math.exp(-w)
        TA = z * z / (2 * me); TB = (-z * z / 2 * S + z * K) / me
        return (TA + TB - q * (z + J + 2 * K)) / (1 + S) + q / R
    s = minimize(lambda u: en(math.exp(u[0]), math.exp(u[1])), [math.log(1.2 * me), math.log(2 / me)], method="Nelder-Mead", options=dict(xatol=1e-11, fatol=1e-15, maxiter=4000))
    z, R = math.exp(s.x[0]), math.exp(s.x[1]); best = lambda R_: minimize(lambda u: en(math.exp(u[0]), R_), [math.log(z)], method="Nelder-Mead", options=dict(xatol=1e-11, fatol=1e-15)).fun
    d = .01 * R; k = (best(R + d) + best(R - d) - 2 * s.fun) / d ** 2
    return R, s.fun, s.fun + me / 2, math.sqrt(2 * k / mc)        # distance, energy, depth of the join, pace of its swing (reduced weight mc/2)


def o02():
    """second road: one join worked in our own metres for grains 1, 7 and 1/40 times ours"""
    one = bond(1., 1836.15); ok = abs(one[0] - 2.003) < .003 and abs(one[1] + .5865) < 5e-4; far = 0
    for x in (7., 1 / 40.):
        b = bond(x, 1836.15 * (x if not m("step") else 1)); s = (b[0] * x, b[1] / x, b[2] / x, b[3] / x); far = max(far, max(abs(u / v - 1) for u, v in zip(s, one)))
    OUT["bond"] = one
    return ok and far < 1e-5, "distance %.3f, energy %.4f, depth %.4f, swing %.5f at x = 1; at 7 and 1/40 an x-th, x, x, x times, off by %.0e" % (*one, far)


def split(M, width, hill, n=1400):
    """a light core hops through a hill between two seats: the pair's two lowest levels, in fixed units"""
    L = 2.6 * width; y = np.linspace(-L, L, n); d = y[1] - y[0]; Vx = hill * ((y / width) ** 2 - 1) ** 2
    w = eigh_tridiagonal(1 / (M * d * d) + Vx, -np.ones(n - 1) / (2 * M * d * d), select="i", select_range=(0, 2), eigvals_only=True); return w[1] - w[0], w[2] - w[0]


def o03():
    """a hop's pace goes as x, its odds beside the next level stay; and steps driven by warmth keep their odds if warmth goes along"""
    a = split(1836., .8, .012); x = 23.; b = split(1836. * x, .8 / (x if not m("hop") else 1), .012 * x)
    arr = [math.exp(-20 * u / (w)) for u, w in ((1, 1), (x, x))]
    return abs(b[0] / a[0] / x - 1) < 1e-6 and abs(b[1] / b[0] * a[0] / a[1] - 1) < 1e-6 and arr[0] == arr[1], "hop %.3e, %.3e at x = 23: %.4f times" % (a[0], b[0], b[0] / a[0])


def tear(x, n=60):
    """a row of beads and springs in our metres and seconds, its ends pulled by growth: the growth at which it runs away"""
    L = BODY / x; d = L / n; mass = RHO * x ** 4 * d ** 3; k = SOFT[0] * 6 * x ** 4 * d                         # a stiffness six times the firmness
    M = (np.diag([1.] + [2.] * (n - 2) + [1.]) - np.diag(np.ones(n - 1), 1) - np.diag(np.ones(n - 1), -1)) * k / mass
    return math.sqrt(np.sort(np.linalg.eigvalsh(M))[1])


def o04():
    """growth: by running away, and by the pull in a still rod (1031): the growth a body bears goes as x"""
    r = [tear(x) / tear(1.) / x for x in (1e-3, 50., 5e3)]; lim = [v / BODY for v in V]
    e = [math.log(h * FOLD * (1 if not m("growth") else 2)) for h in lim]; b = [math.log(h * WAY) for h in lim]; OUT["edge"] = (e, b)
    # own weight in our metres: pressure in the middle of a ball, by steps
    def mid(x, g=1.0, n=2000):
        R = ROUND / x; d = RHO * x ** 4; rr = (np.arange(n) + .5) * R / n; return float(np.sum(G * g * 4 / 3 * math.pi * d * d * rr) * R / n) / (SOFT[0] * x ** 4)
    q = mid(300.) / mid(1.) / 9e4
    return max(abs(u - 1) for u in r) < 1e-6 and abs(q - 1) < 1e-9 and abs(e[0] - 41.36) < .02 and abs(e[1] - 42.51) < .02 and abs(b[0] - 42.33) < .05 and abs(1 / mid(1.) / W[0] - 1) < 1e-3, \
        "bears x times the growth; own weight felt x^2 times; at x = 1 torn from %.2f to %.2f folds held, %.2f to %.2f as old as our sky; weight borne %.2e to %.2e" % (*e, *b, *W)


# ---- 2. the window -----------------------------------------------------------------------------------------------------
def o05():
    """some x will do just when growth^2 times gravity is under a number of the body's own: n's sky told in n's own Planck lengths"""
    wide = [C / (v / BODY) / (LP * math.sqrt(w)) for v, w in zip(V, W)]; ours = C * FOLD / LP
    if m("window"): wide = [x / 1e3 for x in wide]
    OUT["sky"] = (wide, ours, [math.pi * x * x / math.log(2) for x in wide])
    ok = True; rng = np.random.default_rng(1)
    xs = np.logspace(-12, 20, 64001)
    for _ in range(400):                                                        # brute search beside the law
        h = 10 ** rng.uniform(-20, 20); g = 10 ** rng.uniform(-30, 20); i = int(rng.integers(2))
        N = C / h / (LP * math.sqrt(g)); some = bool(np.any((h * BODY / xs <= V[i]) & (g * xs ** 2 <= W[i]))); need = C * BODY / V[i] / (LP * math.sqrt(W[i])) * (1 if not m("window") else 1e-3)
        x0 = h * BODY / V[i]
        if 1e-11 < x0 < 1e19 and abs(math.log(N / need)) > .01: ok &= some == (N > need)
    return ok and 1.0e39 < wide[0] < 1.1e39 and 1.0e38 < wide[1] < 1.1e38, "n's sky has to be %.2e; %.2e of its own Planck lengths wide (soft; firm flesh); ours is %.2e; in bits %.0e; %.0e" % (*wide, ours, *OUT["sky"][2])


def Wp(p, s):
    q = 1j * p; return -(1 / (q * iv(1, q) / iv(2, q) + q * kv(1, q * s) / kv(2, q * s))).imag


def o06():
    """a sheet held stiffly deep down: what pull is left close by is the bulk's own. Beyond l it dies as 1/r^8 (force); summed over
    distance it has an exact weight, l/3; what bends a shape is its skin, 0.19 l^3"""
    s = .5; p = np.linspace(1e-3, 60, 15001); w = np.array([Wp(u, s) for u in p])
    M1 = 8 / (3 * math.pi) * (np.trapezoid(w / p, p) + .5 / 60); M2 = 16 / (3 * math.pi) * (np.trapezoid(w / p ** 2, p) + .25 / 3600)
    g = lambda r: 8 / (3 * math.pi) * (np.trapezoid(p * w * np.exp(-p * r), p) + .5 * math.exp(-60 * r) / r)
    D = lambda q: 1 / (q * iv(1, q) / iv(2, q) + q * kv(1, q * s) / kv(2, q * s))
    other = 8 / (3 * math.pi) * (quad(lambda q: q * D(q) - .5, 1e-9, 200, weight="sin", wvar=1., limit=2000)[0] + .375 * (math.pi / 2 - sici(200.)[0]) + .5)   # straight, by sines
    slope = math.log(g(40.) / g(20.)) / math.log(2)
    if m("near"): M2 *= 1e3
    OUT["near"] = (p, w, g, M2)
    return abs(M1 - 1 / 3) < 2e-4 and abs(other / g(1.) - 1) < 5e-3 and abs(slope + 6) < .1 and .18 < M2 < .20 and abs(g(.05) * .05 * 3 * math.pi / 4 - 1) < .05, \
        "pull over Newton's at l/10, l, 10 l: %.2f, %.2f, %.0e; falls as r^%.2f; sum %.4f; skin %.3f" % (g(.1), g(1.), g(10.), slope, M1, M2)


def skin(x, l, share=1.0, a=1.0, beta=1.0):
    """pull of the bulk's own gravity on a shape over its firmness, sheet held stiffly (soft flesh 1e3 Pa); share: 1/ways let go"""
    R = ROUND / (x * a * beta); d = RHO * x ** 4 * (a * beta) ** 3; ll = l * share
    f = math.pi * G * d * d * ll ** 3 * OUT["near"][3] * (share ** 2) / R
    return f / (x ** 4 * a ** 5 * beta ** 4)


def xnear(l, i, share=1.0, a=1.0, beta=1.0):
    return math.exp(brentq(lambda u: math.log(skin(math.exp(u), l, share, a, beta) / SOFT[i]), -5, 90))


def grain(l):
    """x at which a proton alone weighs what the bulk's own least length allows (walls of 1.5 to 6 l5)"""
    return tuple(HB * C / (((2 / 15) * (w * l5(l)) ** 3 * l5(l) ** 3) ** (1 / 6)) / GEV / MP for w in (6.0, 1.5))


def ball(l, Y):
    """second road: the same x from a round body summed pair by pair, with the pull as it is at every distance"""
    p, w, g, _ = OUT["near"]; r = np.logspace(-3, 3, 500); q = np.array([g(u) if u > .02 else 4 / (3 * math.pi * u) for u in r])
    def less(x):                                                               # what its skin lacks, per volume
        R = ROUND / x / l; h = np.where(r < 2 * R, .75 * r / R - r ** 3 / (16 * R ** 3), 1.); d = RHO * x ** 4
        return 2 * math.pi * G * d * d * l * l * np.trapezoid(r * r * q * h, np.log(r))
    return math.exp(brentq(lambda u: math.log(2 / 3 * less(math.exp(u)) / (Y * math.exp(4 * u))), 2, 25))


def o07():
    """how deep: what is the last fold at which some x is left"""
    e, b = OUT["edge"]; soft = [x + .5 * math.log(w / LOOSE) for x, w in zip(e, W)]; old = [x + .5 * math.log(w / LOOSE) - math.log(2) for x, w in zip(b, W)]      # weight and sky both press: 2 sqrt(both) under the hold
    if m("deep"): soft = [x + 40 for x in soft]
    stiff = {j: [e[i] + math.log(xnear(ELL[j], i)) for i in (0, 1)] for j in (0, 1)}
    OUT["deep"] = dict(soft=soft, old=old, stiff=stiff); OUT["xsoft"] = [math.sqrt(w / LOOSE) for w in W]; OUT["xstiff"] = {j: [xnear(ELL[j], i) for i in (0, 1)] for j in (0, 1)}
    far = max(abs(ball(ELL[j], SOFT[i]) / OUT["xstiff"][j][i] - 1) for j in (0, 1) for i in (0, 1))
    wallonly = [e[0] + math.log(min(grain(ELL[1]))), e[1] + math.log(max(grain(ELL[0])))]; OUT["wallonly"] = wallonly
    return far < .07 and abs(soft[0] - 50.5) < .1 and abs(soft[1] - 52.8) < .1 and 50.7 < old[0] < 50.9 and 53.0 < old[1] < 53.2 and 56.5 < stiff[0][0] < 58 and 58 < stiff[0][1] < 59.5 and 51 < stiff[1][0] < 52 and 52.5 < stiff[1][1] < 53.5, \
        "held softly %.1f to %.1f; as old as our sky %.1f to %.1f; held stiffly %.1f to %.1f; %.1f to %.1f; walls alone %.0f to %.0f. x up to %.1e, %.1e; stiff %.1e, %.1e; %.1e, %.1e; a ball summed pair by pair differs by %.0f in 100" % (
            *soft, *old, *stiff[0], *stiff[1], *wallonly, *OUT["xsoft"], *OUT["xstiff"][0], *OUT["xstiff"][1], 100 * far)


def o08():
    """near the strong edge (1.2) lighter grains, near the weak edge (1.3) no end but the bulk's own five-way pull"""
    g = 1e15 if not m("edge12") else 1e9; up = [math.sqrt(w / g) for w in W]; T = [WARM * u for u in up]
    five = lambda l, i: (SOFT[i] / (.8 * 2 * math.pi * 4 / (3 * math.pi) * .75 * G * RHO ** 2 * l * ROUND)) ** (1 / 3)
    OUT["1.2"] = (up, T, [BODY / u for u in up], [70 * u for u in up]); OUT["1.3"] = [[five(l, i) for i in (0, 1)] for l in ELL]
    return 3.2e-4 < up[0] < 3.4e-4 and 1e-3 < up[1] < 1.1e-3 and .09 < T[0] < .11 and .32 < T[1] < .34 and 2e5 < OUT["1.3"][0][0] < 5e5, \
        "1.2: x under %.1e; %.1e, %.0f; %.0f times lighter; a sky under %.2f; %.2f K; %.1f; %.1f km tall, %.0f; %.0f g. 1.3: x to %.1e, %.1e; %.1e, %.1e" % (
            *up, *[1 / u for u in up], *T, *[u / 1e3 for u in OUT["1.2"][2]], *[1e3 * u for u in OUT["1.2"][3]], *OUT["1.3"][0], *OUT["1.3"][1])


# position: folds, ways let go (0: our region; the depth counts one), light, electron over cores, whose light, 1031's two words (look, behaviour)
POS = {"1.1": (0, 0, 1, 1), "1.2": (0, 0, 1, 1), "1.3": (0, 0, 1, 1), "2.1": (13, 1, .65, 1), "2.2": (0, 1, 1, 1), "2.3": (50, 1, 1, 1),
       "3.1": (13, 1, 1, 1), "3.2": (math.log(2), 1, 1, 1), "3.3": (100, 1, 1, 1), "4.1": (20, 2, 1, 1), "4.2": (math.log(3), 2, 1, 1), "4.3": (90, 2, 1, 1),
       "5.1": (20, 2, 1.25, 2.3), "5.2": (math.log(2), 2, 1, 1), "5.3": (40, 2, 1, 1), "6.1": (30, 3, 1, 1), "6.2": (math.log(4), 3, 1, 1), "6.3": (110, 3, 1, 1),
       "7.1": (30, 3, .3, 3.5), "7.2": (math.log(3), 3, 1, 1), "7.3": (60, 3, 1, 1), "8.1": (13, 4, 1, 1), "8.2": (math.log(4), 4, 1, 1), "8.3": (80, 4, 1, 1)}
LOOK = dict(yes=("1.1", "1.3", "2.2"), no=("1.2", "2.3", "3.3", "4.3", "6.3", "7.3", "8.3"))          # the 24 as they stood at 1031 (X2), a body
ACT = dict(yes=("1.1", "1.3", "2.2"), no=LOOK["no"] + ("2.1", "5.1", "7.1"))
PLANE = "346"                                                                                          # regions on our own plane


def both(lo, hi):
    """weight goes as x^2, a slowing sky's press as 1/x^2, and they add: the window that is left, or its two ends turned round if none is"""
    q = (lo / hi) ** 2
    if q >= .25: return max(lo, hi) * 1.001, min(lo, hi)
    u = (1 + math.sqrt(1 - 4 * q)) / 2; return hi * math.sqrt(q / u), hi * math.sqrt(u)


def five(e, i, l):
    """held stiffly on our own plane: our plane's own five-way pull is left there too, e^-2e of it (0.85 l/r)"""
    return math.exp(brentq(lambda u: 2 * u - 2 * e + math.log(1 + .85 * l * math.exp(u) / ROUND) - math.log(W[i]), -30, 400))


def room(k):
    """for a position: least and most x, for soft and firm flesh, by how n's sheet is held"""
    e, ways, a, be = POS[k]; r = {}; F = a ** 2 * be ** 1.5
    low = lambda span, i: math.exp(e) / span * BODY / V[i] / F
    if k[0] == "1":
        g = {"1.1": 1., "1.2": 1e15, "1.3": None}[k]
        up = [math.sqrt(w / g) for w in W] if g else OUT["1.3"]
        return {"own": ([FOLD and BODY / FOLD / V[i] if k == "1.1" else 0. for i in (0, 1)], up)}
    near = e < 3; g = 1. if near else LOOSE
    r["soft"] = ([low(FOLD, i) for i in (0, 1)], [math.sqrt(W[i] * a / g) for i in (0, 1)])
    r["old"] = tuple(zip(*[both(low(WAY, i), r["soft"][1][i]) for i in (0, 1)])); r["later"] = ([0., 0.], r["soft"][1])
    if k[0] in PLANE: up = [[min(five(e, i, l), grain(l)[j]) for i, j in ((0, 0), (1, 1))] for l in ELL]
    else:
        sh = 1 / ((math.exp(e)) / (1 + (math.exp(e) - 1) / ways))
        up = [[min(xnear(l, i, sh, a, be), math.sqrt(W[i] * a) * math.exp(e)) for i in (0, 1)] for l in ELL]
    r["stiff"] = (r["soft"][0], up)
    return r


def o09():
    """the 24: which noes are noes for our own grains alone"""
    open_, edge = {}, {}
    for k in POS:
        r = room(k)
        if k[0] == "1": open_[k] = dict(own=True); continue
        q = {n: [lo < hi for lo, hi in zip(*r[n])] for n in ("soft", "old", "later")}
        for j in (0, 1): q["stiff%d" % j] = [r["stiff"][0][i] < r["stiff"][1][j][i] for i in (0, 1)]
        open_[k] = q
    shut = [k for k in POS if k[0] != "1" and not any(open_[k]["soft"] + open_[k]["old"])]; shut2 = [k for k in shut if not any(open_[k]["stiff0"] + open_[k]["stiff1"])]
    mend = [k for k in LOOK["no"] if k not in shut]; miss = room("7.3"); OUT["7.3"] = [miss["stiff"][0][i] / miss["stiff"][1][0][i] for i in (0, 1)]
    if m("24"): mend = mend[:1]
    look = (len(LOOK["yes"]), 24 - len(LOOK["yes"]) - len(LOOK["no"]) + len(mend), len(LOOK["no"]) - len(mend)); act_no = [k for k in ACT["no"] if k not in mend]
    OUT["tally"] = (look, (len(ACT["yes"]), 24 - len(ACT["yes"]) - len(act_no), len(act_no))); OUT["open"] = open_
    ok = mend == ["1.2", "2.3"] and shut == ["3.3", "4.3", "6.3", "7.3", "8.3"] and shut2 == shut and OUT["tally"] == ((3, 16, 5), (3, 13, 8)) and all(open_[k]["later"] == [True, True] for k in POS if k[0] != "1")
    return ok, "mended: %s; still shut if held or as old as our sky: %s; a body's look %s, behaviour %s; 7.3 misses by %.1f; %.1f" % (mend, shut, *OUT["tally"], *OUT["7.3"])


def o10():
    """which wall bites first doesn't hang on x: torn long before its growth's warmth, or a sky narrower than the body, does it"""
    h = [v / BODY for v in V]; warm = 2 * math.pi * KB * WARM / HB; narrow = C / BODY; r = (warm / h[1], narrow / h[1])
    if m("first"): r = (1 / r[0], r[1])
    return min(r) > 1e6, "growth's warmth after %.0e, a narrow sky after %.0e times more growth, at every x" % r


def o11():
    """a grain that would be a hole by itself: in our bulk 1e9 to 4e10 times a proton, and not 1e19"""
    a, b = grain(ELL[0]), grain(ELL[1]); four = math.sqrt(HB * C / G) / 1.67262192e-27
    if m("hole"): a = (four, four)
    OUT["grain"] = (a, b, four)
    return 2e10 < a[0] < 3e10 and 4e10 < a[1] < 5e10 and 8e8 < b[0] < 1.8e9 and 1.2e19 < four < 1.4e19, "%.1e to %.1e; %.1e to %.1e; by our far gravity alone %.1e" % (*a, *b, four)


# ---- 3. not in step ----------------------------------------------------------------------------------------------------
def gain(a, be, stiff=False): return (1.6 * math.log(a) + .9 * math.log(be)) if stiff else 2.5 * math.log(a) + 1.5 * math.log(be)


def o12():
    """electron and cores by unlike factors, light another: what it adds to the depth"""
    a, be, xc, g, h = sp.symbols("a be xc g h", positive=True)
    need = sp.solve(h - xc * a ** 2 * be ** sp.Rational(3, 2), xc)[0]; most = sp.sqrt(a / g)
    fit = sp.simplify(sp.log(most / need) - sp.log(a ** sp.Rational(5, 2) * be ** sp.Rational(3, 2) / (h * sp.sqrt(g)))) == 0
    lasts = lambda u: (1.29333 - 1.0 * (u - 1)) / .51099895                           # plain hydrogen's wall, electron over cores (1031)
    best = max((gain(u, lasts(u)), u) for u in np.linspace(1, 1.3, 61))
    r = dict(plain=best[0], heavyH=gain(1.25, 6.9), act=gain(1.06, 1.15), act_iron=gain(1.21, 1.15))
    if m("gain"): r["act"] = 3.
    near = abs(math.log(xnear(ELL[0], 0, 1, 1.25, 6.9) * 1.25 ** 2 * 6.9 ** 1.5 / xnear(ELL[0], 0)) - gain(1.25, 6.9, True)) < 1e-6
    T = [WARM * 1.25 ** 2 * 6.9 * math.sqrt(w * 1.25 / 1e15) for w in W]; OUT["gain"] = r; OUT["12warm"] = T
    return fit and near and abs(best[1] - 1.3) < 1e-9 and 1.6 < r["plain"] < 1.7 and 3.4 < r["heavyH"] < 3.5 and .3 < r["act"] < .4, \
        "folds deeper: %.1f with plain hydrogen (light 1.3, electron 1.94), %.1f with heavy; still acting like ours %.1f (%.1f without iodine); 1.2 under a sky of %.1f; %.1f K" % (r["plain"], r["heavyH"], r["act"], r["act_iron"], *T)


def o13():
    """our own charge past a wall: seen unless its electron weighs over 45.6 GeV as read here (1031: HEAVY)"""
    xe = 45.6 / .51099895e-3; y = lambda be: (xe / be) ** 2; r = {be: y(be) for be in (1., 1.15, 2.5, 6.9)}
    u = ROUND / xe / ELL[1]; p = np.linspace(1e-4, 80, 40001)              # close by our plane's own five-way pull adds
    w = -(1 / (2 * 1j * p * kv(1, 1j * p) / kv(2, 1j * p))).imag; w[p < 2e-3] = 0
    add = 8 / (3 * math.pi) * (np.trapezoid(p * w * np.exp(-p * u), p) + .5 * math.exp(-80 * u) / u)
    if m("charge"): r[6.9] = 1e12
    OUT["heavy"] = r; OUT["heavy near"] = (u, 1 + add)
    return abs(r[1.] / 8e9 - 1) < .01 and r[1.15] > W[1] and r[2.5] > W[1] and W[0] < r[6.9] * (1 + add) < W[1], "gravity felt: in step %.1e, acting alike %.1e, electron 2.5 %.1e, 6.9 %.1e; flesh bears %.1e to %.1e; at 10.607 um, %.2f reaches wide, %.1f times more" % (*r.values(), *W, *OUT["heavy near"])


# ---- 4. can n have such grains? ----------------------------------------------------------------------------------------
def strength(M):
    """one loop, our known kinds: one over the strong pull's strength, and one over light's, at M GeV (0.1179 and 1/127.95 at the Z; recalled)"""
    s = 1 / .1179 + 23 / (6 * math.pi) * math.log(172.7 / 91.19) + 7 / (2 * math.pi) * math.log(M / 172.7)
    return s, 127.95 - 22 / (6 * 2 * math.pi) * math.log(M / 91.19)


def one_room(M, t):
    """both forces' room made t times ours at M: the strong scale's factor, and light's strength as n's own atoms feel it"""
    s, l = strength(M); x = math.exp((1 - t) * s * 2 * math.pi / 7); return x, 137.036 / (t * l + 137.036 - strength(M / x)[1])


def o14():
    """the strong pull: a small change of strength is a large change of scale; with one room for both forces light goes along"""
    need = {x: 7 / (2 * math.pi) * math.log(x) for x in (5e3, 1 / 2e3)}; out = {}
    for M in (1e4, 5.8e6):
        s, l = strength(M); res = []
        for top in (1.3, 1.06):
            t = brentq(lambda u: one_room(M, u)[1] - top, .2, 1); res.append(one_room(M, t)[0])
        t = brentq(lambda u: one_room(M, u)[0] - 1e-3, 1, 4); out[M] = (s, l, res, one_room(M, t)[1], t)
    higgs = [30 ** z for z in (.25, .3)]                                               # READ hep-ph/9707380 p. 7
    if m("room"): out[1e4] = (*out[1e4][:2], [1e4, 1e4], *out[1e4][3:])
    OUT["room"] = (need, out)
    a, b = out[1e4], out[5.8e6]
    return 9 < need[5e3] < 10 and 13 < a[0] < 15 and 10 < a[2][0] < 40 and 1.5 < a[2][1] < 3 and b[2][0] < 1e4 and .5 < a[3] < .8 and 2.3 < higgs[0] < higgs[1] < 2.8, \
        "5,000 times: 1/strength down by %.1f of %.1f (10 TeV) or %.1f (5,800 TeV); one room for both: x to %.0f; %.0f (light 1.3), %.1f; %.1f (light 1.06); a thousandth: light %.2f; %.2f. Higgs alone 30 times: cores' scale %.1f to %.1f" % (
            need[5e3], a[0], b[0], a[2][0], b[2][0], a[2][1], b[2][1], a[3], b[3], *higgs)


# ---- what ground, time and energy say ----------------------------------------------------------------------------------
def o15():
    """on its feet, under air: gravity felt y = g x^2 from some 0.09 to 12 of ours; and its world has to hold against the growth. The print's runners stand on worlds that keep their air;
    a bare ball of rock two metres in radius that pulls as our ground does holds farther down"""
    top = (3.56 / BODY) ** (1 / .3); low = 1 / 3.4 ** 2                                # READ 0708.0573, p. 9; rock worlds to some 3.4 g (recalled)
    hold = lambda y: math.sqrt(4 * math.pi / 3 * G * 5500 * y)
    e = [math.log(hold(y) * math.sqrt(y / LOOSE) * t) for y, t in ((LOOSE, FOLD), (top, FOLD), (top, WAY))]
    bare = math.log(hold(1) * FOLD) + math.log(6.371e6 / 2 / math.sqrt(LOOSE)); OUT["bare"] = (bare, math.sqrt(6.371e6 / 2 / LOOSE))
    if m("ground"): top = 1e4
    OUT["ground"] = (low, top, e, [math.sqrt(y / LOOSE) for y in (low, top)])
    return 11 < top < 12.5 and 33.5 < e[0] < 34.5 and 36 < e[1] < 37 and 37 < e[2] < 38 and 48 < bare < 50, "y from %.2f to %.0f, x from %.2f to %.1f on a loose sheet; a world that keeps its air holds to %.1f folds at x = 1, %.1f; %.1f at the best x; a bare ball of rock two metres in radius to %.0f, at x = %.0f" % (low, top, *OUT["ground"][3], *e, *OUT["bare"])


def o16():
    """time by the body's own clock, and how deep stars have burnt out (3 million years over gravity, 1031)"""
    k, l = AGE * math.exp(-50), WAY * math.exp(-50); x = (BODY / V[0] * math.exp(50) / FOLD, BODY / V[1] * math.exp(50) / FOLD); xs = OUT["xsoft"]
    own = (k * x[1], l * xs[1]); at21 = [(3e6 * YEAR * .65 ** 2 / LOOSE / (t * math.exp(-13))) ** (1 / 3) for t in (WAY, WAY / 2)]
    star = [math.log(WAY * LOOSE * u ** 3 / (3e6 * YEAR)) for u in (1., *xs)]; feet = math.log(WAY * LOOSE * OUT["ground"][3][1] ** 3 / (3e6 * YEAR))
    if m("time"): own = (own[0] * 1e5, own[1] * 1e5)
    OUT["time"] = (own, at21, star, feet, x)
    return .1 < own[0] < .3 and 5 < own[1] < 12 and 2 < at21[0] < 2.2 and 2.5 < at21[1] < 2.8 and 9.5 < star[0] < 10.5 and 37 < star[1] < 38 and 40 < star[2] < 41.5, \
        "2.3: %.1f to %.0f s by own clock; 2.1: stars have ended for x from %.1f; %.1f; and so down to %.1f folds at x = 1, to %.1f; %.1f at most (with ground and air %.1f); 2.3 asks x from %.1e (firm %.1e)" % (*own, *at21, *star, feet, *x)


def o17():
    """the README stays as it is; its energy against a body whose joins and cores are x times as dear"""
    E = (1.5e19, 6.1e17); join, cores = 1.2e10, 6.2e16; r = [e / cores for e in E]; q = [e / join for e in E]
    x = OUT["time"][4][0]; short = [cores * x / e for e in E]; size = [BODY / u for u in (x, OUT["xsoft"][0])]; kg = [70 * u for u in (x, OUT["xsoft"][0])]
    if m("pay"): r = [1e9, 1e9]
    OUT["pay"] = (r, q, short, size, kg, [WARM * u for u in (x, OUT["xsoft"][0])])
    return 230 < r[0] < 250 and 9 < r[1] < 11 and q[1] > 1e7 and short[0] > 10, "new cores paid to x = %.0f; %.0f, joins to %.0e; %.0e; at 2.3 %.0f; %.0f times short for new cores; a body there %.2f to %.2f mm tall, %.0f to %.0f t, at %.1e to %.1e K" % (
        *r, *q, *short, *[1e3 * s for s in size], *[k / 1e3 for k in kg], *OUT["pay"][5])


def o18():
    """held stiffly, grains e^e times as heavy: our own sky told smaller, gravity, growth and all; till the bulk's own pull is felt"""
    e = sp.symbols("e", positive=True); x = sp.exp(e); ok = sp.simplify(sp.exp(-2 * e) * x ** 2) == 1 and sp.simplify(sp.exp(e) / x) == 1
    d = [[math.log(u) for u in OUT["xstiff"][j]] for j in (0, 1)]
    if m("twin"): d[0] = [40, 40]
    OUT["twin"] = d
    return ok and 15 < d[0][0] < 17 and 9.5 < d[1][0] < 11, "down to %.1f to %.1f; %.1f to %.1f folds" % (*d[0], *d[1])


def o19():
    """smaller things go deeper: growth and weight both ease with width, so two folds for each e in width"""
    def last(L, Y, rho):
        v = math.sqrt(8 * Y / rho); R = L * ROUND / BODY; w = Y / (2 * math.pi / 3 * G * rho ** 2 * R ** 2); return math.log(v / L * FOLD) + .5 * math.log(w / LOOSE)
    body = last(BODY, SOFT[0], RHO); ten = last(BODY / 10, SOFT[0], RHO) - body; cell = last(2e-5, SOFT[0], RHO); grain_ = last(1e-3, 1e8, 2650)
    if m("small"): ten *= 2
    OUT["small"] = (cell, grain_)
    return abs(ten - 2 * math.log(10)) < 1e-9 and abs(body - OUT["deep"]["soft"][0]) < 1e-9 and 72 < cell < 75, "%.1f folds for ten times less width; a cell to %.0f, a 1 mm grain of rock to %.0f" % (ten, cell, grain_)


def o20():
    """a shorter reach (898 has no lower end): what l would 7.3 and 8.3 ask, held stiffly; and the last fold at the theorem's least l"""
    sh = lambda k: 1 / (math.exp(POS[k][0]) / (1 + (math.exp(POS[k][0]) - 1) / POS[k][1]))
    def ask(k, i):
        x = BODY / V[i] * math.exp(POS[k][0]) / FOLD
        by_pull = math.exp(brentq(lambda u: math.log(xnear(math.exp(u), i, sh(k)) / x), -90, -10)); by_grain = ELL[0] * (grain(ELL[0])[1] / x) ** 3; return min(by_pull, by_grain)      # the grain goes as l^(-1/3)
    a, b = [ask("7.3", i) for i in (0, 1)], [ask("8.3", i) for i in (0, 1)]; least = 22.4 * LP
    end = OUT["edge"][0][1] + math.log(grain(least)[1])
    if m("least"): end += 10
    OUT["least"] = (a, b, end)
    return 1e-11 < a[0] < 1e-10 and 3e-10 < a[1] < 6.67e-10 and b[1] < 1e-24 and 84 < end < 87, "7.3: under %.0e; %.0e m; 8.3: under %.0e; %.0e m; the last fold of all, held stiffly at the least l: %.0f" % (*a, *b, end)


def o21():
    """the other edge of the old table: 2b, 2c, 2P as built stay shut whatever their grains weigh"""
    n = [C * t / LP for t in (4e-18, 6e-14)]
    if m("2b"): n[1] = 1e50
    return max(n) < 1e-7 * min(OUT["sky"][0]), "their skies are %.0e; %.0e own Planck lengths long" % tuple(n)


def least_x(k, z):
    """growth's wall, or the sky's warmth if that is higher: 2.7 K here, 1 K taken elsewhere (the frame: 1 K or less)"""
    a, be = POS[k][2:]; w = (2.7255 if k == "1.1" else 1.) / (WARM * a * a * be); return max(z, w)


def f2(z): return "-" if z is None else "0" if z == 0 else "%.1e" % z


def table():
    out = []
    say = {"1.1": ("its sky's warmth; but here x is 1, measured", "own weight"), "1.2": ("the warmth of its sky: shut at 1 K, open under 0.1 to 0.3 K", "own weight"), "1.3": ("the warmth of its sky", "the bulk's five-way pull")}
    for k in POS:
        r = room(k); e = POS[k][0]; r = {n: ([least_x(k, z) for z in v[0]], v[1]) for n, v in r.items()}
        if k[0] == "1":
            lo, up = r["own"]; u = up if k != "1.3" else up[0]
            out.append([k, "-", f2(lo[0]), f2(u[0]), f2(lo[1]), f2(u[1]), "-", "-", "-", "-" if k != "1.3" else "%s; %s" % (f2(up[1][0]), f2(up[1][1])), *say[k], {"1.1": "yes, measured", "1.2": "a no for our grains alone", "1.3": "as it was"}[k]]); continue
        q = OUT["open"][k]; st = r["stiff"][1]; was = k in LOOK["no"]
        now = "a no for our grains alone" if k == "2.3" else ("no x will do if held or as old as our sky; open if laid later" if was else "as it was: open to x = 1 and to these")
        if k in ("2.1", "5.1", "7.1"): now += "; behaviour: no x mends it, its pure numbers are off"
        out.append([k, "%.3g" % e, f2(r["soft"][0][0]), f2(r["soft"][1][0]), f2(r["soft"][0][1]), f2(r["soft"][1][1]), "%s; %s" % (f2(r["old"][0][0]), f2(r["old"][0][1])), "%s; %s" % (f2(st[0][0]), f2(st[0][1])), "%s; %s" % (f2(st[1][0]), f2(st[1][1])),
                    "-", "growth of its sky" if e > 31 else "warmth of its sky (1 K taken)", "own weight; held stiffly " + ("the bulk's grain" if k[0] in PLANE and e > 15 else "the bulk's own pull"), now])
    return out


HEAD = ["position", "folds", "least x, soft flesh, held", "most x, soft flesh, held softly or loose", "least x, firm flesh, held", "most x, firm flesh, held softly or loose", "least x if as old as our sky: soft; firm",
        "most x if held stiffly, 0.667 nm: soft; firm", "the same, 10.607 um", "other", "what closes it below", "what closes it above", "verdict for a body of its own grains"]


def o22():
    t = table(); ok = len(t) == 24 and all(len(r) == len(HEAD) for r in t); row = {r[0]: r for r in t}
    a, b = float(row["2.3"][2]), float(row["2.3"][3])
    if m("table"): a = b
    return ok and 5e3 < a < 6e3 and 9e3 < b < 9.3e3, "24 rows; 2.3: x from %.1e to %.1e (soft), %s to %s (firm)" % (a, b, row["2.3"][4], row["2.3"][5])


WORDS = [
    ("ANYN-1001.md", "only where something keeps n there or where n is as old as our sky (1031)*",
     "only where something keeps n there or where n is as old as our sky (1031). A body whose own grains are x times as heavy, in step, bears x times as much, and stands down to 50 to 53 (1037). On a sheet as old as our sky it is pressed together and not torn, for that sky slows*"),
    ("ANYN-1001.md", "its bonds: 1e13 to 2e14, for 70 kg", "its bonds: 1e13 to 2e14, for 70 kg; *for grains x times as heavy each over x squared (1037)*"),
    ("CHECK-ANYN-1001.md", "from 41 to 43 reaches down. Laid later, with a push that fits, it stands at any depth.*",
     "from 41 to 43 reaches down. Laid later, with a push that fits, it stands at any depth. A body of heavier grains, all in step, stands down to 50 to 53 in either case (1037).*"),
    ("CHECK-POSITIONS-X1.md", "Of the 24 one flat no is left, 1.2;", "Of the 24 one flat no is left, 1.2 *(1037: for grains as heavy as ours; with its own, 1.2 and 2.3 are open)*;"),
    ("CHECK-POSITIONS-X2.md", "*Only one no of all 24, 1.2's, needs no word about what holds a sheet.*",
     "*Only one no of all 24, 1.2's, needs no word about what holds a sheet; and it is a no for grains as heavy as ours (1037).*"),
    ("FRAME-1031.md", "one no is left that leans on none, 1.2.)*", "one no is left that leans on none, 1.2; 1037: and that for our own grains alone.)*"),
    ("CANSHARE-1030.md", "Gravity from nought to 2e8, where flesh gives way (estimate).", "Gravity from nought to 2e8, where flesh gives way (estimate); *for grains x times as heavy, over x squared (1037)*."),
    ("chainmap.html", "flesh to some hundred million times ours, bones to ten thousand million (estimate)",
     "for grains as heavy as ours: flesh to some hundred million times ours, bones to ten thousand million (estimate). For lighter grains more (1037)"),
    ("chainmap.html", "Where position n differs from us by its place on the wave alone, only gravity is left.",
     "Where position n differs from us by its place on the wave alone, two are left: gravity, and how fast its sky grows. Far down a plane that is held grows so fast that flesh like ours is torn, from some 41 to 43 reaches down; one as old as our sky presses it together as hard, a reach farther down (1031, 1037). "
     "A body whose own grains are heavier, all in step, is the same body, smaller and quicker, and stands down to some 50 to 53 (1037). Below that none does (at the very best below 59, if the plane is held very stiffly), unless its plane came there later and is left to itself."),
    ("M-RULINGS-2026-10-03.md", "a sheet as old as our sky grows so fast far down that flesh is torn, from 42 to 44 folds;", "a sheet as old as our sky can't bear flesh like ours far down, from 42 to 44 folds (1037: it presses it together and doesn't tear it; with grains of its own, from 51 to 53);"),
]


def words():
    bad = 0
    for f, old, new in WORDS:
        t = " ".join(open(os.path.join(DOCK, f), encoding="utf-8").read().replace("\n> ", "\n").split()); q = lambda s: " ".join(s.split()).replace("'", "&#x27;" if f.endswith("html") else "'")
        n = t.count(q(new)) or (t.count(q(old)) if f.startswith("M-RULINGS") else 0); bad += n != 1; print("%s %d  %s ..." % (f, n, old[:70]))
    print("words: %d new texts, %d not standing once" % (len(WORDS), bad)); return bad > 0


SOURCES = [
    ("READ", "hep-ph/9511221, pdf p. 4, 7", "the Higgs value 30 times ours and the strong pull much as here: nucleons some 1.5 times as heavy, electron 15 MeV, hydrogen 'the only stable nucleus', its orbit 30 times smaller"),
    ("READ", "hep-ph/9707380, pdf p. 7; abstract", "if only the Higgs value v moves, the strong scale goes as v to the 0.25 to 0.3; complex elements ask v under 5 times ours"),
    ("READ", "1607.06821, abstract", "many copies of our known law 'with varying values of the Higgs mass parameter'"),
    ("READ", "0708.0573, pdf p. 9", "the tallest runner under air: H = (electric over gravity's pull)^0.3 times an atom's radius, 3.56 m here"),
    ("READ", "gr-qc/0508052, abstract", "a bound system in a growing sky 'either completely follows the cosmological expansion, or -- after initial transients -- completely ignores it'"),
    ("record", "CHECK-POSITIONS-X1.md", "growth and time of a sheet that is held, old or laid later; flesh; bodies' pull on a loose sheet"),
    ("record", "VERDICTS-X2.tsv", "the 24 verdicts that are moved here"),
    ("record", "AXIS-866.md, 3", "one thickness for all three forces: light at 0.31 takes the strong scale to 2e-11; 2e-8"),
    ("recalled", "-", "0.1179 and 1/127.95 at the Z; rock worlds to some 3.4 of our ground's pull; the shortest star, 3 million years"),
]


def write():
    for f in CHECKS[:-1]: f()
    L = ["\t".join(HEAD)] + ["\t".join(map(str, r)) for r in table()] + ["", "check\tholds\twhat comes out"]
    L += ["%s\t%s\t%s" % (f.__name__, *f()) for f in CHECKS] + ["", "how known\twhere\twhat"] + ["\t".join(x) for x in SOURCES] + ["", "file\texact old text\tnew text, proposed"] + ["\t".join(x) for x in WORDS]
    open(os.path.join(BOX, "OWNBODY-1037.tsv"), "w", encoding="utf-8").write("\n".join(L) + "\n")


CHECKS = [o01, o02, o03, o04, o05, o06, o07, o08, o09, o10, o11, o12, o13, o14, o15, o16, o17, o18, o19, o20, o21, o22]
MUTANTS = [(o01, "law"), (o02, "step"), (o03, "hop"), (o04, "growth"), (o05, "window"), (o06, "near"), (o07, "deep"), (o08, "edge12"), (o09, "24"), (o10, "first"), (o11, "hole"), (o12, "gain"), (o13, "charge"),
           (o14, "room"), (o15, "ground"), (o16, "time"), (o17, "pay"), (o18, "twin"), (o19, "small"), (o20, "least"), (o21, "2b"), (o22, "table")]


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
        MUT = name; ok = f()[0]; MUT = ""; f(); caught += not ok; print("%s in %s: %s" % (name, f.__name__, "caught" if not ok else "MISSED"))
    print("%d of %d broken copies caught" % (caught, len(MUTANTS))); return caught != len(MUTANTS)


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]; bad = 0
    if "--table" in a:
        for f in CHECKS[:-1]: f()
        for r in [HEAD] + table(): print(" | ".join(r))
    if "--write" in a: write()
    if "--words" in a: bad |= words()
    if "--selftest" in a: bad |= selftest()
    if "--mutants" in a: bad |= mutants()
    sys.exit(bad)
