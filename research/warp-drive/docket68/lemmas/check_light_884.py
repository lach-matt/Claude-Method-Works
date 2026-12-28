"""Second reader B on items 884, 885, 888: own sums on a light of the count (heavies less lights).
python3, numpy, scipy, mpmath.  [--selftest | --mutants | --words]   Pairs: smallest; largest l (0.667 nm; 10.607 um).
k1  exact     the sums of a count's light: which counts, what the hand mends, what a turned plane or the bulk can pay
k2  exact     how many unseen kinds mend them, in whole numbers
k3  exact     whole spin goes with an even count, for every colourless bunch of known kinds
k4  exact     poles: which carry lines of the count; when two fillings can stand in one bulk
k5  exact     nets: when lines have to end; the least weight of its own, or one open way out, undoes the need
k6  computed  strengths; what the measured limit leaves; the limit itself by another road
k7  computed  a third shape: whole, but its lines are drawn off by the depth; how strong it may be
k8  computed  what the weak shape owes: the other half of print's belief; a chain of lights as its cause; it stays weak
k9  computed  the heat that our plane pours into the light's own waves in the depth: the least weight of its quantum
k10 estimate  broken in the bulk: its touch, the seas of hands, its value and its energy, the cloud round a neutron
k11 exact     what three lights of like strength say of a fourth
k12 computed  germanium, xenon, tellurium; what silence can decide
k13 computed  the program: hide and find in the table of fields, and in worlds where who feels what is drawn by lot
"""
import itertools as it
import math
import os
import random
import sys
from fractions import Fraction as F

import mpmath as mp
import numpy as np
from scipy.integrate import quad
from scipy.special import kv

HERE = os.path.dirname(os.path.abspath(__file__))
HBC = 1.973269804e-16                                                 # GeV m
MR, MP, MN = 2.435e18, 1.2209e19, 0.93957                             # GeV
ELL = (0.667e-9, 10.607e-6)                                           # m
G = [x / HBC for x in ELL]                                            # 1/GeV
M5 = [(MR ** 2 / g) ** (1 / 3) for g in G]                            # the bulk's own scale, GeV
LIM = 1.57e-13                                                        # of gravity, count on count (READ, 866)
MUT = None


def rel(g2):
    """count on count against gravity on two neutrons"""
    return 2 * g2 * MR ** 2 / MN ** 2


def k1():
    # one family, left-handed kinds minus right-handed: (how many, charge); ties to a Higgs without a charge
    def sums(a, b, hand, turn=1):
        q, l = F(a, 3), F(b)
        left, right = [(6, q), (2, l)], [(3, q), (3, q), (1, l)] + ([(1, l)] if hand else [])
        weak = 3 * q + l
        grav = sum(n * x for n, x in left) - sum(n * x for n, x in right)
        cube = sum(n * x ** 3 for n, x in left) - sum(n * x ** 3 for n, x in right)
        light = 6 * q * F(1, 36) + 2 * l * F(1, 4) - 3 * q * (F(4, 9) + F(1, 9)) - l     # with Y twice
        return tuple(3 * turn * s for s in (weak, light, grav, cube))
    box = [(a, b) for a in range(-4, 5) for b in range(-4, 5) if (a, b) != (0, 0)]
    home = {x for x in box if sums(*x, 1)[:2] == (0, 0)}
    if MUT == "k1":
        home.add((1, 0))
    only = home == {(a, -a) for a in range(-4, 5) if a} and all(sums(*x, 1) == (0, 0, 0, 0) for x in home)
    short = sums(1, -1, 0)
    pay = [x + y for x, y in zip(short, sums(1, -1, 0, -1))]
    same = [2 * x for x in short]
    ok = only and short == (0, 0, -3, -3) and pay == [0, 0, 0, 0] and same[2:] == [-6, -6]
    return ok, "alone on our plane: only heavies less lights, and only with the hand; without it short by 3 in " \
    "itself and " \
        "with gravity, by nought with weak force and light. A plane turned round is short by 3 the other way: " \
        "together " \
        "nought, no hand; a plane like ours adds up to 6"


def k2():
    n = 60 if MUT != "k2" else 3
    one = [x for x in range(-n, n + 1) if x == -3 and x ** 3 == -3]
    disc = F(9) - 4 * F(8, 3)                                         # two kinds: x + y = -3, xy = 8/3
    three = {tuple(sorted((x, y, -3 - x - y))) for x in range(-n, n + 1) for y in range(-n, n + 1)
             if x ** 3 + y ** 3 + (-3 - x - y) ** 3 == -3}
    return not one and disc < 0 and three == {(-1, -1, -1), (-4, -4,
        5)}, "one kind never, two never (no real answer), " \
        "three: %s" % sorted(three)


def k3():
    bad = n = 0
    for q, aq, l, al in it.product(range(8), repeat=4):
        if (q - aq) % 3 == 0:
            n += 1
            count = (q - aq) // 3 - (l - al)
            spin = (q + aq + l + al) % 2 if MUT != "k3" else (q + l) % 2
            bad += (count % 2 == 0) != (spin == 0)
    return bad == 0 and n > 1000, "%d colourless bunches: whole spin if and only if the count is even; so nothing " \
    "known " \
        "fills by threes" % n


def k4():
    kinds = [(F(2, 3), F(1, 3), 1), (F(-1, 3), F(1, 3), 1), (F(-1), F(-1), 0), (F(0), F(-1), 0)]   
        # charge, count, colour
    def fits(m, n, k):
        return all((e * m + c * n + F(k, 3) * t).denominator == 1 for e, c, t in kinds)
    poles = {(m, n): [k for k in range(3) if fits(m, n, k)] for m in range(4) for n in range(4)}
    want = {(1, 0): [1], (0, 1): [2], (1, 1): [0], (1, 3): [1], (0, 3): [0], (3, 0): [0]}
    if MUT == "k4":
        want[(1, 0)] = [0]
    # a filling of count q (no charge, no colour) and a filling of poles (m, n): both stand if neither feels the other
    both = {(q, n): q * n == 0 for q in (3, 4) for n in range(4)}
    ok = all(poles[x] == want[x] for x in want) and all(v == (n == 0) for (q, n), v in both.items())
    return ok, "light's least pole carries colour, with no line of the count or with three; with one line it " \
    "carries none. " \
        "Magnetism's filling and the count's stand together only if every pole that fills has no line of the count"


def k5():
    rng, ok = random.Random(3), True
    for _ in range(40):
        n = rng.randint(3, 7)
        L = np.zeros((n, n))
        for i in range(n):
            for j in range(i):
                if j == i - 1 or rng.random() < .4:
                    w = rng.randint(1, 5)
                    L[i, i] += w
                    L[j, j] += w
                    L[i, j] -= w
                    L[j, i] -= w
        s = np.array([rng.randint(-3, 3) for _ in range(n)], float)
        s[0] += 1 - (s.sum() == -1) * 0 if s.sum() == 0 else 0
        x = np.linalg.lstsq(L, s, rcond=None)[0]
        whole_bad = np.abs(L @ x - s).max() > 1e-9                   
            # closed and whole: no answer unless the sum is nought
        z = s.copy()
        z[-1] -= z.sum()
        y = np.linalg.lstsq(L, z, rcond=None)[0]
        whole_ok = np.abs(L @ y - z).max() < 1e-9
        for hair in (1., 1e-6):                                      
            # its own weight at one place, or an open way out there
            M = L.copy()
            M[1, 1] += hair if MUT != "k5" else 0
            u = np.linalg.lstsq(M, s, rcond=None)[0]
            ok &= np.abs(M @ u - s).max() < 1e-6 and abs(hair * u[1] - s.sum()) < 1e-5
        ok &= whole_bad and whole_ok
    return bool(ok), "40 nets: closed and whole, an answer only for a sum of nought; with the least weight of its " \
    "own (down to " \
        "1e-6) or one way out at a single place, any sum has one, and that place takes all of it"


def k6():
    out = []
    for i in (0, 1):
        g2 = 1 / (M5[i] * G[i])
        run = 2 * (math.log(2e7 / ELL[i]))
        out.append((M5[i], math.sqrt(g2), rel(g2), rel(g2) / run / LIM, rel(1 / (MR * G[i]) ** 2)))
    glim = math.sqrt(LIM * MN ** 2 / 2) / MR
    # MICROSCOPE by the metals: neutrons for each unit of weight (weights recalled)
    ti = .9 * (47.867 - 22) / 47.867 + .06 * 14 / 26.982 + .04 * 28 / 50.94
    pt = .9 * (195.084 - 78) / 195.084 + .1 * 58 / 102.906
    earth = .32 * 29.9 / 55.85 + .68 * .5025
    mine = 2 * 2.7e-15 / ((pt - ti) * earth)
    if MUT == "k6":
        mine *= 10
    ok = 3e20 < out[0][2] < 4e20 and 5e17 < out[1][2] < 6e17 and .5 < mine / LIM < 2 and 1e-25 < glim < 1.2e-25
    return ok, "strength one at the bulk's own scale (%.1e; %.1e GeV) is %.0e; %.0e here, %.1e; %.1e of gravity, " \
    "over the " \
        "limit by %.0e; %.0e; the limit is a strength of %.2e; my own from the metals %.1e; by the bend %.1e; %.1e" % (
            out[0][0], out[1][0], out[0][1], out[1][1], out[0][2], out[1][2], out[0][3], out[1][3], glim, mine,
            out[0][4], out[1][4])


def drawn(r, b):
    """pull at r (in l) of a whole light whose room grows as depth^b, over one of that strength without a depth"""
    nu = mp.mpf(2 - b) / 2

    def f(m):
        p = mp.mpc(0, -m)
        return 2 * m * abs(mp.im(mp.besselk(nu, p) / (2 * p * mp.besselk(nu - 1, p)))) / mp.pi * mp.e ** (-m * r)
    return float(mp.quad(f, [0, .1 / r, 1 / r, 4 / r, 30 / r]))


STAR = 8e13                                                           # of gravity, small supernovae (READ, 866)
AT = ((39e-6, 4.), (1e-2, 4e-4), (5e-2, 1.4e-7), (7.08e6, 1.6e-13))   # m, of gravity (READ, 866)


def third(b, i):
    """how much of strength one squared is left to it: by the star, by the balances"""
    star = STAR / rel(.1 / (math.pi * M5[i]))                         # waves up to 0.1 GeV
    far, base = [], drawn(mp.mpf(300), b) if b else 0
    for r, a in AT:
        x = r / ELL[i]
        v = drawn(mp.mpf(x), b) if x < 300 else base * (300 / x) ** b
        far.append(a / (rel(1 / (M5[i] * G[i])) * v * (1 + b)))
    return star, min(far)


def k7():
    exact = abs(drawn(mp.mpf(300), 2) * 2 * 300 ** 2 - 1) < .02 if MUT != "k7" else False     # b = 2: 1 / (2 r^2)
    t = {(b, i): third(b, i) for b in (1, 2, 2.5, 3) for i in (0, 1)}
    s = {k: min(v) for k, v in t.items()}
    ok = exact and s[1, 0] < 1e-18 and 1e-12 < s[2, 0] < 3e-12 and 1e-18 < s[2, 1] < 1e-17 and 1e-16 < s[2.5, 1] < 3e-16
    return ok, "strength left to it, of one at the bulk's scale: falls as 1/r more %.0e; %.0e; 1/r^2 more %.1e; %.0e; " \
        "1/r^2.5 more %.1e; %.0e; 1/r^3 more %.1e; %.0e (star alone %.1e; %.0e)" % (
            *[math.sqrt(s[b, i]) for b in (1, 2, 2.5, 3) for i in (0, 1)], math.sqrt(t[3, 0][0]), math.sqrt(t[3, 1][0]))


def k8():
    glim = math.sqrt(LIM * MN ** 2 / 2) / MR
    plane = glim * MR * 1e9                                           # eV
    deep = [plane * math.sqrt(2 * math.log(2e7 / x)) for x in ELL]
    links = [math.log(1 / math.sqrt(M5[i] * G[i] * 2 * math.log(2e7 / ELL[i])) / glim, 3) for i in (0, 1)]
    shift = 2 / 3 * 16 / (8 * math.pi ** 2) * math.log(MR / 1e-3)     # one loop: 1/g^2 moves by this, whatever g is
    if MUT == "k8":
        shift *= 1 / glim ** 2
    third_ = [math.sqrt(min(third(b, i))) * M5[i] for b, i in ((2, 0), (2.5, 1))]
    ok = 250 < plane < 280 and 1.5e3 < min(deep) and max(deep) < 3e3 and shift * glim ** 2 < 1e-45 and 28 < links[1] < 36
    return ok, "new nature at the latest at %.0f eV on a plane (%.2f nm), %.1f; %.1f keV in the depth; third shape " \
    "%.0e; %.0f " \
        "GeV; a chain broken by threes needs %.0f; %.0f lights; quantum corrections move 1/g^2 = %.1e by %.0f" % (
            plane, HBC * 1e9 / plane * 1e9, deep[0] / 1e3, deep[1] / 1e3, *third_, *links, 1 / glim ** 2, shift)


def pour(T, m, m5, S, gs, plane_mass=0.):
    """share of our plane's heat that goes into the light's own waves in one growth of the sky"""
    def f(u):                                                         # M = m + u^2
        M = m + u * u
        if plane_mass:                                               
            # whole in the bulk, held off by a value on the plane
            sp = 4 * M * u / math.pi * (2 * M * m5) / (plane_mass ** 4 + 4 * M * M * m5 * m5)
        else:
            sp = 4 * M / math.sqrt(2 * m + u * u) / (2 * math.pi) / m5
        return sp * 3 * S * M / (12 * math.pi) * M * M * M * T * kv(2, M / T) / (2 * math.pi ** 2)
    e = quad(f, 1e-9, math.sqrt(60 * T), limit=300)[0]
    return e / (math.pi ** 2 / 30 * gs * T ** 4) / (1.66 * math.sqrt(gs) * T * T / MP)


def k9():
    res = []
    for i in (0, 1):
        free = pour(130., 1e-6, M5[i], 6.5, 106.75)
        x = next(x for x in np.arange(5, 60, .1) if pour(130., 130. * x, M5[i], 6.5, 106.75) < .107 / 2.86)
        T = next(T for T in np.geomspace(2e-3, 1, 500) if pour(T, .44, M5[i], 2.5, 10.75) > .107 * 1.75 / 10.75)
        v = next(v for v in np.geomspace(1e3, 1e12, 700) if pour(130., 1e-6, M5[i], 6.5, 106.75, v) < .107 / 2.86)
        res.append((free, x, T * 1e3, 130 * x / 1e3, v / 4 / math.sqrt(2), min(third(2.5, i)) * free,
                    free * LIM / rel(1 / (M5[i] * G[i])) * 2 * math.log(2e7 / ELL[i])))
    if MUT == "k9":
        res[0] = (1e-9,) + res[0][1:]
    a, b = res
    ok = a[0] > 1e5 and b[0] > 1e6 and 24 < a[1] < 30 and 28 < b[1] < 34 and 10 < b[2] < a[2] < 20 and a[5] < 1e-5
    return ok, "strength one: %.0e; %.0e times all our heat in one growth; so the quantum over %.0f; %.0f times the " \
    "first " \
        "heat; for 130 GeV %.1f; %.1f TeV; one of 0.44 GeV allows a first heat of %.0f; %.0f MeV; broken on our " \
        "plane only, " \
        "a value over %.0e; %.0e GeV; or a push fainter by %.0e; %.0e; third shape loses %.0e; %.0e, " \
        "the weak one %.0e; %.0e" % (
            a[0], b[0], a[1], b[1], a[3], b[3], a[2], b[2], a[4], b[4], a[0] * 26.7, b[0] * 26.7, a[5], b[5], a[6], b[6])


def k10():
    out = []
    for i, m in ((0, 3470.), (1, 3970.)):
        touch = 1 / (2 * M5[i] * m)
        old = 1 / (2 * M5[i] * .443)
        v = (m * m * M5[i] / 32) ** (1 / 3)
        deep = m * m * v ** 3 / 4 / (6 * M5[i] ** 3 / G[i] ** 2)
        pole = 4.54e5 ** 5 / (6 * M5[i] ** 3 / G[i] ** 2)             # magnetism's filling by its poles' weight (677)
        T = 130.
        sea = .63 * touch ** 2 * T ** 5 / (1.66 * math.sqrt(106.75) * T * T / MP)
        out.append((touch / 1.166e-5, old / 1.166e-5, v, deep, pole, sea, 2 * .443 * G[i]))
    # the cloud that takes up a point's lines: share within x reaches, three directions; four (with the depth, flat)
    three = lambda x: 1 - (1 + x) * math.exp(-x)
    four = lambda x: 1 - x * x * kv(2, x) / 2
    half = [next(x for x in np.arange(.1, 9, .01) if f(x) > .5) for f in (three, four)]
    most = [next(x for x in np.arange(.1, 9, .01) if f(x) > .9) for f in (three, four)]
    fm = HBC / .443 * 1e15
    if MUT == "k10":
        out[1] = (1.,) * 7
    a, b = out
    ok = 7e-6 < a[1] < 9e-6 and 1.8e-4 < b[1] < 2.2e-4 and b[0] < 1e-7 and b[5] < .2 and .15 < four(1) < three(1) < .3
    return ok, "touch %.0e; %.0e of the weak force's (at 0.44 GeV %.0e; %.0e); value %.0f; %.0f TeV; its energy " \
    "%.0e; %.0e of " \
        "the bulk's constant (magnetism's %.0e; %.0e); a sea of hands filled to %.0e; %.0e; within one reach %.2f, " \
        "%.2f of the " \
        "cloud, half within %.1f to %.1f fm, 9 in 10 within %.1f to %.1f; its unrest at l: e^-%.0e; e^-%.0e" % (
            a[0], b[0], a[1], b[1], a[2] / 1e3, b[2] / 1e3, a[3], b[3], a[4], b[4], a[5], b[5], three(1), four(1),
            half[0] * fm, half[1] * fm, most[0] * fm, most[1] * fm, a[6], b[6])


def k11():
    orders = list(it.permutations(range(4)))
    low = F(sum(o.index(3) == 0 for o in orders), len(orders))        # the fourth below all three
    if MUT == "k11":
        low = F(1, 100)
    return low == F(1, 4), "four draws of one kind: the fourth lies below the other three in %s of all orders (1/2 " \
    "if the " \
        "three are one fact); how far below, the three don't say" % low


def k12():
    A, ln2 = 6.02214076e26, math.log(2)
    legend = 10.9 * .495 + 4.2 * .561 + 7.8 * .476 + 38.2 * .599     
        # kg yr times share seen (READ, 2505.10440, table I)
    ge = legend + 127.2 * .55 + 64.5 * .88 * .78                      # GERDA's and MAJORANA's shares: about, recalled
    n = lambda T: ln2 * A / 75.92 * ge / T
    xe = ln2 * A / 135.9 * 2097 / 3.8e26
    te = ln2 * A / 129.9 * 567 / 5.7e23
    m2, m3, s12, s13 = math.sqrt(7.5e-5), math.sqrt(2.5e-3), .307, .022
    a, b = s12 * (1 - s13) * m2 * 1e3, s13 * m3 * 1e3
    low, high = abs(a - b), a + b
    rev = m3 * (1 - 2 * s12) * (1 - s13) * 1e3
    if MUT == "k12":
        ge *= .01
    ok = 60 < n(1.19e25) < 78 and 4 < n(1.9e26) < 5 and 16 < xe < 18
    ok = ok and 3000 < te < 3400 and 1.3 < low < 1.7 and 18 < rev < 19.5
    return ok, "germanium's claim of 2004 asks %.0f decays, of 2006 %.0f, the joint limit leaves %.1f; xenon leaves " \
    "%.0f; " \
        "tellurium's claim asks %.0f; weights: normal order %.1f to %.1f meV, reversed at least %.1f" % (
            n(1.19e25), n(2.23e25), n(1.9e26), xe, te, low, high, rev)


KIND = {"uL": (1, 2, 0), "dL": (1, -1, 0), "uR": (1, 2, 1), "dR": (1, -1, 1), "eL": (0, -3, 0), "vL": (0, 0, 0),
        "eR": (0, -3, 1)}


def fields(hv, hg):
    return {"light": ((1, 1, 0), [k for k in KIND if KIND[k][1]]), "Z": ((1, 0, 0), list(KIND)),
            "W": ((1, 0, 1), ["uL", "dL", "eL", "vL"]), "gluon": ((1, hg, 1), [k for k in KIND if KIND[k][0]]),
            "gravity": ((2, 1, 0), list(KIND)), "Higgs": ((0, 0, 0), [k for k in KIND if KIND[k][1] or hv])}


def between(P, q):
    """q in the hull of the flat points P"""
    S = sorted(P)
    if q in P:
        return True
    cr = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    for a, b in it.combinations(S, 2):
        if cr(a, b, q) == 0 and min(a[0], b[0]) <= q[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= q[1] <= max(a[1],
            b[1]):
            return True

    def half(S):
        h = []
        for p in S:
            while len(h) > 1 and cr(h[-2], h[-1], p) <= 0:
                h.pop()
            h.append(p)
        return h[:-1]
    H = half(S) + half(S[::-1])
    return len(H) > 2 and all(cr(H[i], H[(i + 1) % len(H)], q) >= 0 for i in range(len(H)))


def asked(X):
    """what geometry asks for in the box of the values seen"""
    X = sorted(X)
    vals = [sorted({x[i] for x in X}) for i in range(len(X[0]))]
    R = [tuple(v.index(c) for v, c in zip(vals, x)) for x in X]
    good = {}
    for i, j in it.combinations(range(len(vals)), 2):
        P = {(r[i], r[j]) for r in R}
        good[i, j] = {q for q in it.product(range(len(vals[i])), range(len(vals[j]))) if between(P, q)}
    out, n = set(), 0
    for c in it.product(*[range(len(v)) for v in vals]):
        n += 1
        if all((c[i], c[j]) in g for (i, j), g in good.items()):
            out.add(tuple(v[a] for v, a in zip(vals, c)))
    return out, n


def hidefind(X):
    could = found = 0
    luck = 0.
    for h in sorted(X):
        Y = X - {h}
        if all(h[i] in {y[i] for y in Y} for i in range(len(h))):
            g, n = asked(Y)
            could, found, luck = could + 1, found + (h in g), luck + len(g - Y) / (n - len(Y))
    return could, found, luck


def k13():
    rows = lambda T: {s + KIND[k] for s, ks in T.values() for k in ks}
    real, cand = [], (1, 1, 0) + KIND["vL"]
    for hv, hg in it.product((0, 1), repeat=2):
        X = rows(fields(hv, hg))
        real.append(hidefind(X) + (cand in asked(X)[0],))
    rng, lot = random.Random(884), []
    for _ in range(60):
        X = rows({f: (s, rng.sample(sorted(KIND), len(ks))) for f, (s, ks) in fields(0, 0).items()})
        c, f, _l = hidefind(X)
        lot.append(f / c if MUT != "k13" else 0)
    share = sum(f for _, f, _, _ in real) / sum(c for c, _, _, _ in real)
    ok = all(c == f + 1 and w for c, f, _, w in real) and np.mean(lot) > .9 and min(lot) >= .85
    return ok, "hidden boxes found by geometry %s, by luck %s; asks for the candidate in all four; where who feels " \
    "what is drawn " \
        "by lot it finds %.0f in 100 on average, %.0f at worst (the real one %.0f)" % (
            ", ".join("%d of %d" % (f, c) for c, f, _, _ in real), ", ".join("%.0f" % l for *_, l, _ in real),
            100 * np.mean(lot), 100 * min(lot), 100 * share)


ALL = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13]


def run(show=True):
    good = True
    for f in ALL:
        ok, s = f()
        good &= bool(ok)
        if show:
            print("%-4s %s %s" % (f.__name__, "ok  " if ok else "FAIL", s))
    return good


def mutants():
    global MUT
    caught = 0
    for f in ALL:
        MUT = f.__name__
        ok, _ = f()
        caught += not ok
        print("%-4s broken copy %s" % (f.__name__, "caught" if not ok else "NOT CAUGHT"))
    MUT = None
    print("%d of %d caught" % (caught, len(ALL)))
    return caught == len(ALL)


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--mutants" in a:
        sys.exit(not mutants())
    good = run()
    print("all hold" if good else "SOMETHING FAILS")
    sys.exit(not good)
