#!/usr/bin/env python3
"""match_938.py -- item 938 C: our dark energy with a second plane near, the match of the leaks, and what rests the two.
Page: MATCH-938.md.  Own code; nothing of the record's scripts is imported.
  exact:    m04 (free fields), m08 (series), m10's two rates, m14, m16, m17.   computed: m01 to m03, m05 to m07, m11
  to m13
  estimate: m06's heat, m09, m12, m15.
  read:     l, r; the mean leak and mass^2 that go with each swing (702's table; for the swings 0.003 and 1.369 the
            record's own solver, lemmas/inside_alike.py, was run once: FIT); the heavy field's 1,100; 8.9 and 1.9 TeV;
            a write of up to 0.5 us; ms; the 39 um under which gravity is unseen; M's field: leak 2.0 to 3.9, weight 0.1.
  recalled: 5.25e-10 J/m^3 of dark energy.
  assumed:  six copies, three a side; thin flat planes, half a push each; the strip not bent; M^2 goes with each side's
            own bend (656).
Units: lengths in l, heights in hbar c/(16 pi^2 l^4).  c = cos(3 x the light field's angle).  Pairs: smallest; largest l.
Three copies whose leaks go as z_k = cos(angle + 120 k):  prod (X + z_k) = (T3(X) + c)/4, T3 = 4X^3 - 3X (exact), and
prod (a0 + a1 z + a2 z^2) = P0 + P1 c + P2 c^2 (exact, m04 tries it).  Odd in c is the bill, even is our own height.
Run: python3 match_938.py [--selftest | --mutants | --words]      (numpy, scipy, sympy; under a minute each)
"""
import math
import re
import sys
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.optimize import brentq, minimize_scalar
from scipy.sparse import identity, kron, csr_matrix
from scipy.sparse.linalg import eigsh
from scipy.special import kve, zeta

PI, C, G, HB = math.pi, 299792458.0, 6.6743e-11, 1.054571817e-34
HC, EV = HB * C, 1.602176634e-19
ELL, RH, RHO = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16), 5.25e-10
UNIT = [HC / (16 * PI ** 2 * x ** 4) for x in ELL]
DARK = [RHO / u for u in UNIT]
TAB = {.5: (3.23931, -2.74, 1.4e-5), .8: (2.85395, -2.9526, 3.9e-4), 1.: (2.63757, -2.9806, .0022),
       # swing: mean leak, mass^2, height (READ)
       1.2: (2.4624, -2.94654, .0095)}
FIT = ((3.56083, -2.45238), (2.3255, -2.903))                                    # the same at the swings that fit us
GAPS = (1.2, 1.6, 2.0)
DD = [1.6 * RH[i] / ELL[i] for i in (0, 1)]
PUSH = [3 * C ** 4 / (4 * PI * G * x * x) for x in ELL]                           # a whole push, J/m^3
NEED = [p / x for p, x in zip(PUSH, ELL)]                                        # J/m^4
THICK = [HC / EV / m for m in (1100e12, 8.9e12)]                                 # our plane's thickness, m
ZET = 6 * zeta(5) / 16                                                           # one swing thrown back whole: ZET/D^4
OUT, KEEP = {}, {}
two = lambda v, s="%.1e": "; ".join(s % x for x in v)
near = lambda a, b, t: abs(a / b - 1) < t
_X, _W = np.polynomial.legendre.leggauss(24)
T3 = lambda X: 4 * X ** 3 - 3 * X


def say(name, *vals):
    OUT[name] = vals
    return vals if len(vals) > 1 else vals[0]


def grid(lo, hi, n):
    c = np.r_[0, np.geomspace(lo, hi, n)]; a, b = c[:-1, None], c[1:, None]
    return ((b - a) / 2 * _X + (a + b) / 2).ravel(), ((b - a) / 2 * _W).ravel()


def face(p, m2, k=1.):
    """what a bent outside of bend k adds to the leak m, for a wave p"""
    nu, x = math.sqrt(4 + m2), np.minimum(p / k, 300.)
    return k * (np.where(p / k > 300, p / k + (m2 + 3.75) / (2 * p / k), x * kve(abs(nu - 1), x) / kve(nu, x) + nu - .5)
                - 1.5)


def lone(A, m, m2):
    p, w = grid(1e-3, 3000, 110)
    return float((w * p ** 3 * -np.log1p(-1 / T3((face(p, m2) + m) / A) ** 2)).sum())


def three(a0, a1, a2):
    return (a0 ** 3 + 1.5 * a0 * a0 * a2 - .75 * a0 * a1 ** 2 + 9 / 16 * a0 * a2 ** 2,
            a1 ** 3 / 4 - .75 * a0 * a1 * a2 - 3 / 16 * a1 * a2 ** 2, a2 ** 3 / 16)


def strip(p, D, m2, b1, A, like, eps=0., db=0.):
    """the strip's copies: leaks b1 - A z on ours, b1 + db -/+ A(1 - eps) z on theirs (like / turned)"""
    q = np.sqrt((p * p + m2).astype(complex)); E = np.exp(-2 * q * D); n = -np.expm1(-2 * q * D); b2 = b1 + db
    s = A * (2 - eps) if like else A * eps
    x = A * (b2 + b1 * (1 - eps)) if like else A * (db + b1 * eps)
    return ((n / q * (q * q + b1 * b2) + (1 + E) * (b1 + b2)).real, -(n / q * x + (1 + E) * s).real,
            (n / q * (1 if like else -1) * A * A * (1 - eps)).real)


def odd(A, m, m2, D, like, eps=0., db=0., k2=1., k1=1., ms=None):
    """the bill: half of (height at c = 1 less height at c = -1); twice it is the whole swing"""
    p, w = grid(1e-4, 1e3 / D, 150); s = 1 if like else -1
    X1, X2 = (face(p, m2, k1) + m) / A, (face(p, m2, k2) + m + db) / (A * (1 - eps))
    P0, P1, P2 = three(*strip(p, D, m2 if ms is None else ms, m - 1.5, A, like, eps, db)); x = P1 / (P0 + P2)
    if (abs(x) >= 1).any():
        return float("nan")
    return float((w * p ** 3 * (np.arctanh(1 / T3(X1)) + s * np.arctanh(1 / T3(X2)) + np.arctanh(x))).sum())


def fit(i):
    """the swing that gives the dark energy we see, on a lone plane, the light field at its top"""
    if i not in KEEP:
        lo, hi = ((1e-3, 1e-2), (1.2, 1.372))[i]
        KEEP[i] = brentq(lambda a: math.log(lone(a, *FIT[i]) / DARK[i]), lo, hi, xtol=1e-9)
    return KEEP[i]


# --------------------------------------------------------------------------------------------- 1: the bill
def m01(mut=False):
    h = {a: lone(a, m, m2 if not mut else m2 + .5) for a, (m, m2, _) in TAB.items()}
    return all(near(h[a], TAB[a][2], .04) for a in TAB), "a lone plane: 702's heights again, " + ", ".join(
        "%.2g" % v for v in h.values())


def m02(mut=False):
    s = say("swing", fit(0), fit(1)); big = say("lone1", lone(1., *TAB[1.][:2]) / DARK[0])
    return near(s[0], .003, .05) and near(s[1], 1.37, .01) and near(big, 4.1e15, .05 if not mut else 1e-9), (
        "the swing that gives the dark energy we see: %s (READ 0.003; 1.37).  With a swing of one a lone plane at the "
        "smallest l would give %.1e times ours" % (two(s, "%.4g"), big))


def m03(mut=False):
    m, m2, _ = TAB[1.]; L = lone(1., m, m2)
    rec = [2 * abs(odd(1., m, m2, D, True)) / L for D in DD]
    c = 2 * abs(odd(1., m, m2, DD[0], True)) * DD[0] ** 2
    ours = {g: 2 * abs(odd(fit(0), *FIT[0], g * RH[0] / ELL[0], True if not mut else False)) / DARK[0] for g in GAPS}
    j = say("billJ", ours[1.6] * RHO); say("bill", ours[1.2], ours[1.6], ours[2.0]); say("rec", *rec)
    big = math.isnan(odd(fit(1), *FIT[1], DD[1], True)); low = FIT[1][0] - 1.5 - fit(1)
    t = say("off", ELL[1] * math.sqrt(DD[1] / 2 / abs(low)) / C); say("offlen", C * t * PI / 2)
    ok = near(rec[0], 5e17, .2) and near(rec[1], 2e23, .2) and near(c, .497, .01) and near(ours[1.6], 3.2e25, .05)
    return ok and big and low < 0, (
        "like leaks at 1.6 r: %.3f/gap^2 at a swing of one, %s times a lone plane's (READ 5e17; 2e23).  At the swing "
        "that "
        "fits us, smallest l: %s times our dark energy at 1.2, 1.6, 2.0 r (%.1e J/m^3).  Largest l: the least copy's "
        "leak "
        "is %.2f, it runs off in %.1e s" % (c, two(rec), two(ours.values()), j, low, t))


# --------------------------------------------------------------------------------------------- 2: the match by law
def m04(mut=False):
    rng = np.random.default_rng(938); worst = 0.
    for _ in range(12):                                                          # the closed product against brute force
        a0, a1, a2, t = *rng.uniform(-1, 1, 3), rng.uniform(0, 2 * PI)
        z = np.cos(t + 2 * PI * np.arange(3) / 3); P = three(a0, a1, a2)
        worst = max(worst, abs(np.prod(a0 + a1 * z + a2 * z * z) - P[0] - P[1] * math.cos(3 * t)
                               - P[2] * math.cos(3 * t) ** 2))
    turned, like = 0., 9e9
    for _ in range(8):                                # any leaks, outer bends, gaps; the strip filled with anything (ms)
        A = rng.uniform(.1, 1.); m = rng.uniform(2.7, 4); m2 = rng.uniform(-3, 1); k = rng.uniform(.6, 1.2)
        D, ms = 10 ** rng.uniform(-6, 0), rng.uniform(0, 5)
        turned = max(turned, abs(odd(A, m, m2, D, False, k1=k, k2=k if not mut else 1.1 * k, ms=ms)))
        like = min(like, abs(odd(A, m, m2, D, True, k1=k, k2=k, ms=ms)))
    extra = say("extra", *[float((lambda p, w: (w * p ** 3 * -np.log1p((lambda P: P[2] / P[0])(three(*strip(
        p, DD[i], FIT[i][1], FIT[i][0] - 1.5, fit(i), False))))).sum())(*grid(1e-4, 1e3 / DD[i], 150))) / DARK[i]
        for i in (0, 1)])
    return worst < 1e-14 and turned < 1e-12 and like > 1e-9, (
        "carried into itself with the swing turned the pair has no bill at all: %.0e at most in 8 random pairs, our own "
        "two sides unlike in each; like leaks have one in all.  What the strip adds to our own height: %s of it" % (
            turned, two(extra)))


def toy(theta, turn, lam, n=4, A=.9, hop=.6):
    """three copies on two planes, pushing on one another as hard as they swing (no small number): lowest energy"""
    a = np.diag(np.sqrt(np.arange(1, n)), 1); x = (a + a.T) / math.sqrt(2); num = np.diag(np.arange(n) + .5)
    one = lambda M, j: csr_matrix(kron(kron(identity(n ** j), csr_matrix(M)), identity(n ** (5 - j))))
    X = [one(x, j) for j in range(6)]; H = sum(one(num, j) for j in range(6)); sq = 0
    for k in range(3):
        z = A * math.cos(theta + 2 * PI * k / 3); u, v = X[2 * k], X[2 * k + 1]
        H = H + (.5 - z / 2) * u @ u + (.5 - (z if not turn else -z) / 2) * v @ v - hop * u @ v
        sq = sq + u @ u + v @ v
    return float(eigsh(H + lam * sq @ sq, k=1, which="SA", v0=np.ones(n ** 6), tol=1e-12)[0][0])


def m05(mut=False):
    """at every order: strongly pushing copies, solved whole"""
    rows = [(toy(.2, t, l) - toy(.2 + (PI if not mut else .9 * PI), t, l)) for t in (True, False) for l in (0., .3)]
    six = toy(0., True, .3) - toy(PI / 6, True, .3)
    return max(abs(r) for r in rows[:2]) < 1e-9 and min(abs(r) for r in rows[2:]) > 1e-5 and abs(six) > 1e-9, (
        "three copies on two planes that push on one another hard: half a turn on, the lowest energy moves by %.0e with "
        "the swing turned and by %.1e with it alike; six times a turn is left (%.0e)" % (
            max(abs(r) for r in rows[:2]), abs(rows[3]), abs(six)))


def m06(mut=False):
    """how good a match by luck must be, whole swing against our height; and what unlike sides or matter spoil"""
    r, e = {}, 1e-6 if not mut else -1.
    for i, A in ((0, 1.), (1, 1.), (0, fit(0)), (1, fit(1))):
        m, m2 = TAB[1.][:2] if A == 1. else FIT[i]; h = lone(A, m, m2) if A == 1. else DARK[i]
        r[i, A == 1.] = (h / 2 / abs(odd(A, m, m2, DD[i], False, eps=e) / e),
                         h / 2 / abs(odd(A, m, m2, DD[i], False, db=e) / e) / m)
    un, hot = [], []
    for i in (0, 1):
        A, (m, m2) = fit(i), FIT[i]; p, w = grid(1e-4, ELL[i] / THICK[i], 190)
        side = lambda k: float((w * p ** 3 * (np.arctanh(1 / T3((face(p, m2) + m) / A))
                                              - np.arctanh(1 / T3((face(p, m2, k) + m) / A)))).sum())
        tol = DARK[i] / 2 / abs(side(.999) / .001); un.append((tol, 2 * side(.91) / DARK[i], 2 * side(.48) / DARK[i]))
        hot.append((tol * PUSH[i] / (EV * 1e9) ** 4 * HC ** 3 / (PI ** 2 / 30 * 106.75)) ** .25)
    say("swing1", r[0, True][0], r[1, True][0]); say("mean1", r[0, True][1], r[1, True][1])
    say("tolswing", r[0, False][0], r[1, False][0]); say("tolmean", r[0, False][1], r[1, False][1])
    say("tolside", un[0][0], un[1][0]); say("side91", un[0][1], un[1][1]); say("side48", un[0][2], un[1][2])
    say("hot", *hot)
    ok = 2e-12 < r[0, True][0] < 2e-11 and 2e-15 < r[1, True][0] < 2e-14 and 5e-5 < r[0, True][1] < 3e-4
    return ok and near(un[0][0], 3.1e-13, .1), (
        "by luck: at a swing of one the swings must match to %s, the mean leaks to %s (READ 1e-11; 1e-14 and 2; 1 in "
        "10,000).  At the swings that fit us %s and %s.  Our own two sides (or our outer side and theirs) alike to %s; "
        "at t = 0.91 a lone plane's bill is %s, at 0.48 %s times our dark energy.  Matter wholly unlike does no harm "
        "under %s GeV" % (two([r[0, True][0], r[1, True][0]]), two([r[0, True][1], r[1, True][1]]), two(OUT["tolswing"]),
                          two(OUT["tolmean"]), two(OUT["tolside"]), two(OUT["side91"], "%.0e"),
                          two(OUT["side48"], "%.0e"), two(hot, "%.0f")))


def m07(mut=False):
    """gravity's own part and the copies' even part: no leak in the first, no light field in either"""
    g, k, j = [], [], []
    for i, D in enumerate(DD):
        p, w = grid(1e-4, 60 / D, 150); y = np.minimum(p, 300)
        R = np.where(p > 300, p - (1.5 if not mut else 1.) + 15 / (8 * p), y * kve(1, y) / kve(2, y))   # own bend 3/2
        g.append(5 * float((w * p ** 3 * np.log1p(-((p - R) / (p + R)) ** 2 * np.exp(-2 * p * D))).sum()))
        A, (m, m2) = fit(i), FIT[i]; q = np.sqrt((p * p + m2).astype(complex)); s = 0.
        for t in range(3):
            a, b = m - 1.5 - A * math.cos(.3 + 2 * PI * t / 3), m - 1.5 + A * math.cos(.3 + 2 * PI * t / 3)
            s += float((w * p ** 3 * np.log(1 - (q - a) * (q - b) / (q + a) / (q + b) * np.exp(-2 * q * D)).real).sum())
        k.append(s)
    ok = all(near(g[i] * DD[i] ** 2, -45 / 64, 1e-4) and near(k[i] * DD[i] ** 4, -3 * ZET, 2e-3) for i in (0, 1))
    say("grav", *[abs(g[i]) * UNIT[i] for i in (0, 1)]); say("gravdark", *[abs(g[i]) / DARK[i] for i in (0, 1)])
    say("copies", *[abs(k[i]) * UNIT[i] for i in (0, 1)])
    thick = [2 * r * ELL[i] / (DD[i] * ELL[i]) ** 2 for r in (2.4e-34, 5e-30) for i in (0, 1)]
    say("thick", *thick)
    return ok, ("gravity's own part between the planes: -%.3f/gap^2, a pull, %s J/m^3, %s times our dark energy (exact "
                "45/64); the three shut-in copies' even part -%.3f/gap^4, a pull, %s J/m^3.  673's own term on our "
                "plane "
                "adds %s of gravity's part, matter's share at most %s" % (
                    45 / 64, two(OUT["grav"]), two(OUT["gravdark"]), 3 * ZET, two(OUT["copies"]), two(thick[:2], "%.0e"),
                    two(thick[2:], "%.0e")))


def m08(mut=False):
    """654's first demand, alike for every witness: the logarithm, on a lone plane and with a second plane near"""
    e, b, nu, L, M = sp.symbols("e b nu L M")

    def hat(n):
        t, s = sp.Integer(1), sp.Integer(1)
        for k in range(1, 7):
            t = t * (4 * n ** 2 - (2 * k - 1) ** 2) / (8 * k); s += t * e ** k
        return s

    def log4(x):
        return sp.expand(sp.series(sp.log(x), e, 0, 5).removeO()).coeff(e, 4)

    S = lambda n: sp.expand(sp.series(hat(n - 1) / hat(n), e, 0, 6).removeO() + (n - 2) * e)
    g = sp.Integer(2); lone_, pair = log4(S(g)) + 2 * log4(hat(g)), 2 * log4((1 + S(g)) / 2) + 2 * log4(hat(g))
    f = sp.lambdify((b, nu), log4(S(nu) + b * e) + log4(hat(nu)))
    flat = lambda l, m: -(l ** 4) / 4 + l * l * m / 2 - m * m / 4
    r = []
    for i in (0, 1):
        A, (m, m2) = fit(i), FIT[i]; z = m + A * np.cos(PI * np.arange(6) / 3); n = math.sqrt(4 + m2)
        s = sum(f(v, n) for v in z)
        r.append((s + 6 * float(lone_), s + 6 * float(pair) + sum(flat(v - 1.5, m2) for v in z)))
    say("log", *[abs(v[1]) for v in r])
    return max(abs(v[0]) for v in r) < (1e-2 if not mut else 1e-9) and near(r[0][1], -66, .01), (
        "gravity and six copies on a lone plane: %s left of 0.84, so 654's demand holds.  With a second plane near it "
        "is "
        "%s for each e, no leak chosen turns it: it asks another mean leak and mass" % (
            two([v[0] for v in r], "%.0e"), two([v[1] for v in r], "%.0f")))


def m09(mut=False):
    """(A): what the bill does in a write, if the planes were near all over the sky for that long"""
    H = [2 * abs(odd(fit(0), *FIT[0], DD[0], True)) * UNIT[0], 2 * abs(odd(1., *TAB[1.][:2], DD[1], True)) * UNIT[1]]
    run = say("run", *[1 / math.sqrt(8 * PI * G / 3 * h) * C for h in H]); T = (.5e-6, .5e-3)
    if mut:
        T = (5e4, 5e6)
    sh = say("shift", *[2.25 * (T[i] / run[i]) ** 2 for i in (0, 1)])
    wave = say("wave", *[ELL[i] * math.sqrt(DD[i] / 2 / (FIT[i][0] - 1.5)) for i in (0, 1)])
    vol = 4 / 3 * PI * 1000
    cost = say("cost", *[3 * ZET / DD[i] ** 4 * UNIT[i] * vol * RH[i] ** 3 for i in (0, 1)])
    return max(sh) < 1e-15 and near(run[0], 1e5, .1), (
        "the light field needs %s s to run down (a day; 52 days).  In a write of 0.5 us; ms it turns by %s of a radian, "
        "were the planes near all over the sky.  The bill is made by waves %s m long; a near place narrower than that "
        "has "
        "next to none.  All unrest within 10 r: %s J" % (two(run), two(sh), two(wave), two(cost, "%.0e")))


# --------------------------------------------------------------------------------------------- 3: what rests them
def rate2(W2, i=None):
    """(rate x l/c)^2 of the gap's own shake; W2: second slope of the fields' energy, in needs per l"""
    return 4 * W2


def m10(mut=False):
    D, k, m = sp.symbols("D k m", positive=True); v = sp.symbols("v", positive=True)
    W = 2 * v ** 2 / D + k * D; at = sp.solve(sp.diff(W, D), D)[0]
    turned = sp.simplify(4 * sp.diff(W, D, 2).subs(D, at) - 8 * k / at)
    p = 1 / sp.cosh(m * D / 2) ** 2; like = sp.simplify((4 * sp.diff(p, D) / p + (4 if not mut else 2) * m * sp.tanh(
        m * D / 2)).rewrite(sp.exp))
    fall = say("fall", *[math.sqrt(DD[i]) * ELL[i] / C for i in (0, 1)])
    free = say("free", *[ELL[i] * math.sqrt(.15 * DD[i]) for i in (0, 1)]); say("freer",
        *[free[i] / RH[i] for i in (0, 1)])
    say("need", *NEED)
    return turned == 0 and like == 0 and near(NEED[0], 9.7e70, .01), (
        "rate^2 = 4 W''/(need x l): it gives the record's 8k/(l D) for a turned field and -4 m tanh(mD/2)/l for a "
        "like one "
        "(both exact).  Need %s J/m^4.  Unheld they part in %s s.  A near place under %s m (%s r) needs no field: the "
        "planes' own push keeps them flat to a tenth of the gap" % (two(NEED), two(fall), two(free), two(OUT["freer"],
            "%.0e")))


def m11(mut=False):
    """a steep short push and a pull that reaches farther: at rest where pull = need + push, steady if n P/D >
    softness"""
    good = 0; rng = np.random.default_rng(11)
    for _ in range(40):
        M, m, P = rng.uniform(.5, 5), rng.uniform(.05, 5), 10 ** rng.uniform(-2, 1); D = 1.
        F = lambda d: (1 + P) * math.exp(-m * (d - D)) - P * math.exp(-M * (d - D)) - 1   # W'(d), in needs
        slope = (F(D + 1e-5) - F(D - 1e-5)) / 2e-5
        law = M * P > m * (1 + P) if not mut else M > m
        good += (slope > 0) == law and abs(F(D)) < 1e-12
    least = say("least", *[DD[i] * ELL[i] ** 2 / (20 * (39e-6) ** 2) for i in (0, 1)])
    return good == 40, ("push P of reach 1/M, pull 1 + P of reach 1/m: steady just if M P > m (1 + P) (40 random "
                        "cases).  A "
                        "pull alone is a hilltop, a push alone never rests.  With a push as 1/gap^5 and a pull that "
                        "doesn't "
                        "fade, a push of %s needs hides the gap's own wave under 39 um" % two(least))


def m12(mut=False):
    """each field's hand on the planes at 1.6 r, in needs"""
    u = [UNIT[i] / ELL[i] / NEED[i] for i in (0, 1)]
    g = say("Fgrav", *[2 * 45 / 64 / DD[i] ** 3 * u[i] for i in (0, 1)])
    k = say("Fcop", *[4 * 3 * ZET / DD[i] ** 5 * u[i] for i in (0, 1)])
    h = say("Fhand", *[4 * 4 * ZET / DD[i] ** 5 * u[i] for i in (0, 1)])
    net = say("Fnet", *[4 * ZET / DD[i] ** 5 * u[i] for i in (0, 1)])
    t = [HC / EV / 1.9e12] * 2 if not mut else [1e-17] * 2
    s = [math.log10(2 * ELL[i] / t[i]) - DD[i] * ELL[i] / t[i] / math.log(10) for i in (0, 1)]; say("Fheavy",
        *[-x for x in s])
    reach = t[0] * math.log(2 * ELL[0] / t[0]), t[1] * math.log(2 * ELL[1] / t[1])
    like = say("Flike", .1 * 7 / 12, .24 * 7 / 12)
    ok = near(reach[0], 2.4e-18, .05) and near(reach[1], 3.3e-18, .08) and max(s) < -40 and max(k) < 1e-7
    return ok, ("in needs, at 1.6 r: gravity's own %s, pull; the three shut-in copies %s, pull; one hand shut in %s, "
                "push "
                "for c(n), 15/16 of it a pull for x(n); net %s; the heavy field's turn 10^-(%s); a like field of mass^2 "
                "+7, weight 0.1 to 0.24: %.2f to %.2f, pull" % (two(g), two(k), two(h), two(net), two(OUT["Fheavy"],
                    "%.0f"), *like))


def m13(mut=False):
    """M's own field, v on ours and -v on theirs, its leak counting from each one's own value"""
    rng = np.random.default_rng(13); ok = True
    for _ in range(6):
        b, eps, D = rng.uniform(2, 3.9), rng.uniform(-.99, -.75), 10 ** rng.uniform(-3, -1)
        E = lambda f, D: 2 * (b * (f - 1) ** 2 - 2 * eps * f + .5 * eps * f * f + f * f / D)
        W = lambda D: minimize_scalar(E, bracket=(0, 1), args=(D,), tol=1e-14).fun
        K = 2 * b + eps; P = 2 * (b + eps) ** 2 / (1 + K * D / 2) ** 2 * (1 if not mut else .9)
        ok &= near(-(W(D * 1.001) - W(D * .999)) / (.002 * D), P, 2e-3)
    P = say("P649", *[(b + e) ** 2 * .1 / 3 for b, e in ((2.0, -.75), (3.9, -.95))])
    K = [2 * 2.0 - .75, 2 * 3.9 - .95]; w = [1 / math.sqrt(rate2(P[j] * K[j])) for j in (0, 1)]
    say("w649", max(w) * ELL[0], max(w) * ELL[1]); say("r649", 2 / K[1], 2 / K[0])
    return ok and max(w) * ELL[1] < 39e-6, (
        "it pushes with %.2f to %.2f of the need at a weight of 0.1, the same at every gap up to %.1f to %.1f l; the "
        "gap's "
        "wave then reaches at most %s m, hidden.  Its rest place is some l, not r; both values are drawn to nought" % (
            *P, *OUT["r649"], two(OUT["w649"])))


def m14(mut=False):
    """729: a strip's own height is -(number/ours)^2 needs-from-nought, so no number stands over nought"""
    # the mutant: a plain field's sign (729, L3)
    N, sign = 8, (-1 if not mut else 1)
    h = [1 + sign * sp.Rational(n, N) ** 2 for n in range(-2 * N, 2 * N + 1)]    # over the bulk's, in needs
    top = max(h)
    return top == 1 and h.count(1) == 1, ("a cell of number n fills the strip with 1 - (n/N)^2 needs: at most one, at "
                                          "n = 0 "
                                          "alone.  It pays the need exactly and has nothing left for any push")


# --------------------------------------------------------------------------------------------- 4: 934 and the rest
def m15(mut=False):
    s = [4 / (3 * PI) / D for D in DD]; say("strong", *s); say("planck", *[math.sqrt(x) for x in s])
    lp2 = HB * G / C ** 3; run = say("loop", *[ELL[i] * lp2 / (DD[i] * ELL[i]) ** 3 for i in (0, 1)])
    near_ = say("small", *[RHO * (DD[i] * ELL[i]) ** 3 for i in (0, 1)])
    A, (m, m2) = 1., TAB[1.][:2]; h = [abs(odd(A, m, m2, D, True)) for D in (1e-6, 1e-7)]
    power = math.log10(h[1] / h[0]) if not mut else 4.
    return near(power, 2, 1e-3) and max(run) < 1e-27, (
        "at 1.6 r gravity is %s times ours, its Planck length %s times.  The bill goes as 1/(l x gap)^2 (power %.4f), "
        "half "
        "of it still l's; the copies' even part as 1/gap^4, no l in it.  Gravity's strength there shifts a leak by "
        "%s.  Our "
        "dark energy in a cube of the gap: %s J" % (two(s), two(OUT["planck"]), power, two(run), two(near_)))


def m16(mut=False):
    """each copy's leak on ours, on a wall that goes on (c(n)) and on one that turns back (x(n)): mean as cos^2 u,
    swing as
    cos^2 u (the law as written) or as cos^3 u (turned with the up and down)"""
    s = sp.symbols("s", real=True); wall = {"ours": (1, 1), "on": (-1, -1), "back": (-1, 1)}; got = {}
    for name, (a, c) in wall.items():                                             # signs of sin u and cos u against ours
        for copy, e in (("above", 1), ("below", -1)):
            room = ((1 + e * a * s) / 2) ** 2; f = c * sp.sqrt(1 - s * s)
            got[name, copy] = [sp.integrate(sp.expand(room * x), (s, -1, 1)) for x in (sp.Integer(1),)] + [
                sp.simplify(sp.integrate(room * (f if not mut else 1), (s, -1, 1)))]
    mean = {k: v[0] for k, v in got.items()}; sw = {k: v[1] for k, v in got.items()}
    ok = len(set(mean.values())) == 1 and sw["on", "above"] == -sw["ours", "above"] and sw["back", "above"] == sw[
        "ours", "above"] and sw["ours", "above"] == sw["ours", "below"] == 5 * sp.pi / 32
    return bool(ok), ("the mean leak is the same on all three walls.  A swing that goes with cos u is turned on "
                      "c(n)'s wall and "
                      "as ours on x(n)'s; on a lone plane both faces keep their size (5 pi/32 each), so no lone plane "
                      "can tell "
                      "that law from the one as written")


def m17(mut=False):
    """turns of the light field in sixths: which periods a pair keeps"""
    def left(moves):
        return [n for n in range(1, 13) if all((n * j) % 6 == 0 for j in moves)]    # waves cos(n x angle) that survive
    walls, half = 2, 3
    a, b = left([walls, half if not mut else 0]), left([walls])
    return a[0] == 6 and b[0] == 3, ("the walls' exchange alone lets through %d waves a turn (the bill); with a move "
                                     "that swaps "
                                     "the planes and puts the light field half a turn on, %d (our own height)" % (b[
                                         0], a[0]))


CHECKS = [(n, f) for n, f in sorted(globals().items()) if re.fullmatch(r"m\d\d", n)]


def words():
    """every number of the page's sums, as printed there, against this run"""
    text = " ".join((Path(__file__).resolve().parent.parent / "MATCH-938.md").read_text().split())
    for _, f in CHECKS:
        f()
    o, bad = OUT, 0
    P = lambda v, s="%.0e": "; ".join(re.sub(r"e([+-])0*(\d+)", lambda q: "e" + q[1].replace("+", "") + q[2],
        s % x) for x in v)
    want = {
        "bill small": P([o["bill"][1]]) + " times", "record": P(o["rec"]), "lone at one": P([o["lone1"]]),
        "tol swing": P(o["tolswing"]), "tol mean": P(o["tolmean"]), "tol side": P(o["tolside"]),
        "side 0.91": P(o["side91"]), "side 0.48": P(o["side48"]), "hot": "%.0f; %.0f GeV" % tuple(round(x,
            -1) for x in o["hot"]),
        "gravity": P(o["grav"]), "gravity over dark": P(o["gravdark"]), "copies": P(o["copies"]),
        "extra": P(o["extra"]), "log": "%.0f; -%.0f" % o["log"], "shift": P(o["shift"]),
        "runs off": P([o["off"]]) + " s", "wave": P(o["wave"]), "free": P(o["free"]), "freer": P(o["freer"]),
        "need": P(o["need"], "%.1e"), "least push": P(o["least"]), "F gravity": P(o["Fgrav"]), "F copies": P(o["Fcop"]),
        "F hand": P(o["Fhand"]), "F net": P(o["Fnet"]), "F heavy": "10^-%.0f; 10^-%.0f" % o["Fheavy"],
        "like": "%.2f to %.2f" % o["Flike"], "649": "%.2f to %.2f" % o["P649"], "649 wave": P(o["w649"]),
        "strength": P(o["strong"]), "loop": P(o["loop"]), "small": P(o["small"]), "off length": P([o["offlen"]]) + " m",
        "cost": P(o["cost"])}
    for k, v in want.items():
        hit = v in text; bad += not hit
        print("%-18s %-26s %s" % (k, v, "on the page" if hit else "NOT ON THE PAGE"))
    print("%d of %d numbers stand on the page" % (len(want) - bad, len(want)))
    return int(bad > 0)


def main():
    if "--words" in sys.argv:
        return words()
    mut, good = "--mutants" in sys.argv, 0
    for n, f in CHECKS:
        try:
            ok, text = f(mut)
        except (ValueError, ZeroDivisionError) as x:                             # a crash is no catch
            ok, text = mut, "CRASH %s" % x
        hit = bool(ok) != mut; good += hit
        print("%s %-6s %s" % (n, ("caught" if hit else "MISSED") if mut else ("ok" if hit else "BAD"),
            "" if mut else text))
    print("%d of %d %s" % (good, len(CHECKS), "broken copies caught" if mut else "checks pass"))
    return int(good != len(CHECKS))


if __name__ == "__main__":
    sys.exit(main())
