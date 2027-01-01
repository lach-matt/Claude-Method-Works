#!/usr/bin/env python3
"""anyn_1001.py -- item 1001: the theorem's rows for any position n; own code.
python3 anyn_1001.py --selftest | --mutants | --words | --lean
Each check returns (ok, text).  A mutant is the same check with one thing broken (MUT); it has to fail.
Each sum on the bulk takes one arrangement, held fixed for the sum (908).  SI units unless said."""
import contextlib, csv, glob, importlib.util, io, json, math, os, re, subprocess, sys
from fractions import Fraction as Fr
import numpy as np
import sympy as sp

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = sorted(glob.glob("/home/user/*/research/warp-drive/docket68/"))[0]
LEAN = "/root/sci/bin/lean/lean"
G, C, HB, LN2, PI, EV = 6.67430e-11, 299792458.0, 1.054571817e-34, math.log(2), math.pi, 1.602176634e-19
LP = math.sqrt(HB * G / C ** 3)
ELLS = (0.667e-9, 10.607e-6)                       # an example; the roof, at the top (996)
EXAMPLE, BODY, CAP, LEAST = 2742570311524972, 2.5e28, 1.3651e66, 7.12e9
GRAINS = 4.2e28                                     # protons and neutrons of 70 kg
H0 = 67.4e3 / 3.0857e22
OM, OL = 0.315, 0.685
LSKY = C / (H0 * math.sqrt(OL))                    # our sky's own radius once dark energy alone bends it, m
YEAR = 3.15576e7
MUT, OUT = set(), {}
m = lambda k: k in MUT


# ------------------------------------------------------------------ the hole, made here
def coef(D):
    """width x weight = coef x N ln2 x hbar c, for an empty hole at rest in D directions"""
    return (D - 2) / (4 * PI)


def small(N, l, r5=1.0):
    """five directions: width, weight; r5: the five-way gravity there over ours"""
    l5 = (LP * LP * l * r5) ** (1 / 3)
    r = (2 * N * LN2 / PI ** 2) ** (1 / 3) * l5
    return r, 3 * PI * HB * C * r * r / (8 * l5 ** 3)


def large(N, g=1.0):
    """four directions: width, weight; g: gravity there over ours"""
    lp = LP * math.sqrt(g)
    r = lp * math.sqrt(N * LN2 / PI)
    return r, HB * C * r / (2 * lp * lp)


def clocks(N, kinds=100.0):
    """a small white face's own end: ln(2E over one clock's glow); E r/hbar c and the glow are plain numbers"""
    e = coef(5) * N * LN2                          # E r / hbar c
    glow = kinds * PI ** 2 / 120 * 16 * PI / (2 * PI) ** 4
    return math.log(2 * e / glow)


# ------------------------------------------------------------------ 1. one law for every n
def n01():
    """bits are width times weight, whatever the strength of gravity: exact, 4 to 8 directions, two roads"""
    r, g = sp.symbols("r g", positive=True)
    ok, line = True, []
    for D in range(4, 9):
        om = 2 * sp.pi ** sp.Rational(D - 1, 2) / sp.gamma(sp.Rational(D - 1, 2))
        M = (D - 2) * om * r ** (D - 3) / (16 * sp.pi * g)
        S = om * r ** (D - 2) / (4 * g)            # road 1: a quarter of the face in least areas
        T = sp.Rational(D - 3, 1) / (4 * sp.pi * r)
        c1 = sp.simplify(S / (r * M))
        heat = sp.integrate(sp.diff(M, r) / T, (r, 0, r))  # road 2: heat's law and the warmth, no least area
        c2 = sp.simplify(heat / (r * M))
        want = 4 * sp.pi / (D - (3 if m("n01") else 2))
        ok &= sp.simplify(c1 - want) == 0 and sp.simplify(c2 - want) == 0 and not c1.free_symbols
        line.append(str(c1))
    OUT["factors"] = [coef(D) for D in range(4, 9)]
    return ok, "N ln2 = (" + ", ".join(line) + ") x width x weight / hbar c in 4 to 8; no G in it"


def n02():
    """the record's own example at three lengths l: three widths, three weights, one product"""
    rec = ((4.06417e-22, 3.53036e10), (9.07553e-21, 1.58096e9), (1.02198e-20, 1.40394e9))
    if m("n02"): rec = ((4.06417e-22, 3.63442e10),) + rec[1:]
    p = [a * b for a, b in rec]
    N = [x / (coef(5) * LN2 * HB * C) for x in p]
    ok = max(p) / min(p) - 1 < 2e-5 and all(abs(x / EXAMPLE - 1) < 1e-4 for x in N)
    return ok, "products " + ", ".join("%.5e" % x for x in p) + " J m; N = %.4e" % N[0]


def middle(N=24):
    """the record's computed family (GMID's members), weighed anew: dE = T dS from no hole at all on"""
    from scipy.interpolate import CubicSpline
    d = json.load(open(D68 + "lemmas/data/gmid_N%d.json" % N))
    a = np.array(sorted((float(k), v["R4"], v["AH"]) for k, v in d.items() if float(k) >= 0.12 - 1e-12))
    b, R, S = a[:, 0], a[:, 1], a[:, 2] / 4
    w = (2 * S / PI ** 2) ** (1 / 3)                 # the width that S has in five plain directions
    beta = (2 * b / w - 1) / w                       # its warmth there is 1/(2 pi w)/(1 + beta w): read off four members
    fit = np.polyfit(w[:4], beta[:4], 1)
    u = np.linspace(0, w[0], 4001); y = 3 * PI / 4 * u / (1 + np.polyval(fit, u) * u)
    E = [float(np.sum((y[1:] + y[:-1]) / 2 * np.diff(u)))]
    f = CubicSpline(np.log(b), np.log(S))
    for i in range(1, len(b)):
        u = np.linspace(math.log(b[i - 1]), math.log(b[i]), 2001); s = np.exp(f(u)); y = s * f(u, 1) / (4 * PI * np.exp(u))
        E.append(E[-1] + float(np.sum((y[1:] + y[:-1]) / 2 * np.diff(u))))
    return b, R, S, np.array(E), 3 * PI / 8 * w[0] ** 2


def n03():
    """through the middle, width over n's own l from 0 to 20: the factor falls evenly from 1.5 to 1"""
    ks = []
    for N in (20, 24):
        b, R, S, E, old = middle(N)
        k = 2 * PI * R * E / S                       # width x weight over (N ln2 hbar c / 2 pi)
        if m("n03"): k = k * R ** 0.2
        ks.append(k); end = E[-1] / math.sqrt(S[-1] / (4 * PI)) - 1
    ok = all(k.max() < 1.5 and k.min() > 0.995 and abs(k[-1] - 1) < 5e-3 and all(np.diff(k) < 2e-3) for k in ks)
    ok &= np.abs(ks[0] / ks[1] - 1).max() < 2e-2 and abs(end) < 2e-3
    OUT["middle"] = (float(ks[1][0]), float(ks[1][-1]), old / E[0] - 1, end)
    return ok, "1.5 at nought, %.2f at 0.2 l, %.3f at 20 l; GMID's first weight is %.0f in 100 over; the far end met to %.0e" % (
        ks[1][0], ks[1][-1], 100 * (old / E[0] - 1), end)


def n04():
    """lines, or a growing sky, move the product by a factor of two and of 1.5 at the most"""
    q = np.linspace(0, 1, 101)                      # charge squared over width squared, up to the coldest hole
    lined = 1 + q                                   # 4 directions; five: 1 + q^2/r^4, the same range
    u = np.linspace(0, 1 / 3, 101)                  # (width over the sky's radius) squared, up to the widest hole
    sky = 1 - u
    if m("n04"): lined = lined * 1.2
    ok = abs(lined.max() - 2) < 1e-12 and abs(1 / sky.min() - 1.5) < 1e-12
    e2 = (1.9e9) ** 2 / (8 * 7.2973525693e-3 * 0.2)  # lines' own energy x r/hbar c at light 0.2 of ours, 1.9e9 lines
    share = e2 / (coef(5) * BODY * LN2)
    OUT["lines' share"] = share
    return ok and share < 1e-6, "lines: 1 to 2; sky: 1 to 2/3; the one hole's lines at light 0.2: %.1e of E" % share


# ------------------------------------------------------------------ 2. n's own ruler
BUILT = {  # name: gravity, five-way gravity, l (each over ours), on our wave, push fits, atoms stand
    "x(n)": (1, 1, 1, True, True, True), "y(n)": (1, 1, 1, True, True, False), "z(n)": (1, 1, 1, True, True, True),
    "a(n)": (1, 1, 1, True, True, False), "b(n)": (1, 1, 1, True, True, True), "c(n)": (1, 1, 1, True, True, True),
    "e(n)": (1, 1, 1, True, True, True),
    "d(n), a bend of its own": (.5, 1, 2, False, True, True), "d(n), deeper": (.5, 1, 1, True, True, True),
    "d(n), lighter matter": (.5, .5 ** 1.5, 1, True, True, True),
    "2b, as built": (2, 2 ** .5, 2 ** -.5, False, False, True), "2c, as built": (2, 2 ** .5, 2 ** -.5, False, False, True),
    "2P, as built": (2, 2 ** 1.5, 2 ** .5, False, False, True)}


def life(name, l):
    """own seconds till n's sky has fallen in; None: no end.  Push left short as built: pi (l/c)/root(g^2 - 1)"""
    g, r5, kl, wave, fits, atoms = BUILT[name]
    return None if fits else PI * l / C / math.sqrt(g * g - 1)


def n05():
    """the built positions, small and wide hole: each with its own width and weight, one product for all"""
    ok, seen = True, {}
    for k, (g, r5, kl, wave, fits, atoms) in BUILT.items():
        for l in ELLS:
            r0, e0 = small(BODY, l); r, e = small(BODY, l, r5); R0, E0 = large(CAP); R, E = large(CAP, g)
            if m("n05"): e *= r5 ** 0.1
            ok &= abs(r * e / (r0 * e0) - 1) < 1e-9 and abs(R * E / (R0 * E0) - 1) < 1e-9
            ok &= abs(r / r0 - r5 ** (1 / 3)) < 1e-9 and abs(R / R0 - math.sqrt(g)) < 1e-9
            if k.startswith("2") or k.endswith("own"): ok &= abs(r5 / kl / g - 1) < 1e-9     # G = G5/l there
            seen[k] = (r / r0, e / e0, R / R0, E / E0)
    OUT["built"] = seen
    f = lambda v: "%.3f x %.3f" % v[:2] + "; %.3f x %.3f" % v[2:]
    return ok, "; ".join(k + ": " + f(v) for k, v in seen.items() if k[0] in "d2")


def n06():
    """one hole through a whole crooked depth, read in the sky at each depth: same bits, x wide, 1/x heavy"""
    rng = np.random.default_rng(1001); ok, worst = True, 0.0
    for _ in range(40):
        y = np.linspace(-6, 6, 4001)
        slope = np.where(y > 0, -1, 1) * (0.5 + 1.5 * rng.random()) + 0.3 * np.sin(y * rng.integers(1, 4)) * (abs(y) > 1)
        a = np.exp(np.cumsum(slope) * (y[1] - y[0])); a /= a[2000]
        trap = lambda f: float(np.sum((f[1:] + f[:-1]) / 2 * np.diff(y)))
        r0, G5 = 1.0, 1.0
        bits = 4 * PI * r0 ** 2 * trap(a ** 2) / (4 * G5)  # the whole face, cut by cut
        for i in rng.integers(0, 4001, 5):
            Gn = G5 / trap((a / a[i]) ** 2)        # own gravity: the bulk's over the own room
            Tn = 1 / (4 * PI * r0 * a[i])          # own warmth
            rn = a[i] * r0; En = 2 * bits * Tn     # Smarr's sum: E = 2 T S
            n = PI * rn ** 2 / Gn * (a[i] ** .1 if m("n06") else 1)
            worst = max(worst, abs(n / bits - 1), abs(En - rn / (2 * Gn)) / En, abs(rn * En * 2 * PI / bits - 1))
    OUT["one hole"] = worst
    return worst < 1e-9, "200 depths on 40 crooked ways: bits, weight and product off by %.0e at most" % worst


def n07():
    """both planes run into the one small hole: clocks there differ from ours by the gap over l, whatever n is"""
    off = [1 - math.exp(-(2 if not m("n07") else 2e6) * small(BODY, l)[0] / l) for l in ELLS]
    OUT["pace at the hole"] = off
    return off[0] < 2.6e-8 and off[1] < 4.1e-11, "%.1e; %.1e" % tuple(off)


# ------------------------------------------------------------------ 3. what can be kept
def kept(D, R, what):
    """gravities held apart, n's R times ours at the hole: width, weight, bits at n over ours, one of them alike"""
    if what == "width": r = 1.0
    elif what == "weight": r = R ** (1 / (D - 3))
    else: r = R ** (1 / (D - 2))
    return r, r ** (D - 3) / R, r ** (D - 2) / R


def n08():
    """two of width, weight and bits alike in metres, joules, counts: then all, and gravity is alike"""
    ok = True
    for D in range(4, 9):
        for R in (1e-12, .12, .5, 2., 1e6):
            for what in ("width", "weight", "bits"):
                v = kept(D, R, what); i = ("width", "weight", "bits").index(what)
                ok &= abs(v[i] - 1) < 1e-12 and abs(v[0] * v[1] / v[2] - (1 if not m("n08") else 2)) < 1e-9
                ok &= all(abs(v[j] - 1) > 1e-3 for j in range(3) if j != i)
    OUT["kept at half"] = {w: [tuple(round(x, 2) for x in kept(D, .5, w)) for D in (4, 5)] for w in ("bits", "weight", "width")}
    return ok, str(OUT["kept at half"])


def n09():
    """gravity's strength changed slowly while the hole stands: bits stay, by gravity's own law with a field for G"""
    out = []
    for T in (1e2, 1e4, 1e6, 1e8):                  # clocks GM/c^3 that the change to one half takes
        M, n = 1.0, 20000; lam = math.log(.5); k = 3 / (16 * PI)          # plain field phi = root(k) ln G
        h = T / n
        for i in range(n):                          # dM/dv = 4 pi r^2 phi'^2, r = 2M, a smooth change
            s = (i + .5) / n; rate = lam * 6 * s * (1 - s) / T
            M += h * 4 * PI * (2 * M) ** 2 * k * rate ** 2
        out.append(M ** 2 - 1)                       # bits over before, less one
    if m("n09"): out = [x + .1 for x in out]
    OUT["slow"] = out
    ok = out[2] < 1e-5 and all(5e-3 < b / a < 2e-2 for a, b in zip(out[1:], out[2:]))
    return ok, "gravity halved in 1e2, 1e4, 1e6, 1e8 clocks: bits up by " + ", ".join("%.0e" % x for x in out)


def n10():
    """apart, and the shape runs on: bits/R; a stronger n has room for fewer than N, a weaker for more"""
    t = {R: kept(4, R, "width")[2] for R in (.12, .5, 1., 2.)}
    if m("n10"): t = {R: 1 / v for R, v in t.items()}
    return t[2.] < 1 and t[.5] > 1 and abs(t[1.] - 1) < 1e-12, ", ".join("%g: %.2f N" % x for x in t.items())


# ------------------------------------------------------------------ 4. n's sky
def n11():
    """the widest hole a sky holds: width under root((D-3)/(D-1)) of the sky's radius; four directions: bits under a third"""
    ok, v = True, []
    for D in range(4, 9):
        x = sp.symbols("x", positive=True)
        mu = x ** (D - 3) * (1 - x ** 2)            # the hole's strength for a face at x, the sky's radius 1
        top = [s for s in sp.solve(sp.diff(mu, x), x) if s.is_positive][0]
        want = sp.sqrt(sp.Rational(D - 3, D - (1 if not m("n11") else 2)))
        ok &= sp.simplify(top - want) == 0; v.append(float(top))
    u = sp.symbols("u")
    ok &= sp.expand(4 - 27 * u * (1 - u) ** 2 - (4 - 3 * u) * (1 - 3 * u) ** 2) == 0 and abs(v[0] ** 2 - 1 / 3) < 1e-12
    OUT["width over sky"] = v
    return ok, ", ".join("%.3f" % a for a in v)


def n12():
    """on one wave n's sky over n's hole is ours over ours; a dipped plane: own sky l sinh(d/l), to the depth's end"""
    res = []
    for l in ELLS:
        end = l * math.asinh(LSKY / l); r = small(BODY, l)[0]
        R = np.logspace(-160, 19.4, 400)            # all of 845's range and far under it
        wide = LSKY * np.sqrt(R) / (r * np.sqrt(R))  # a hole read by the same ruler as its sky (wall, wide hole)
        dip = lambda d: l * math.sinh(d / l) / r     # a small hole where the planes meet, the sky at depth end - d
        lo, hi = 1e-30, end
        for _ in range(200):                         # where the sky there is just root 2 times as wide as the hole
            mid = math.sqrt(lo * hi)
            lo, hi = (mid, hi) if dip(mid) < math.sqrt(2) else (lo, mid)
        res.append((float(wide.min()), end / l, hi / r, (l * math.sinh(hi / l) / LSKY) ** 2))
    if m("n12"): res = [(a, b, c * 10, d) for a, b, c, d in res]
    ok = all(a > 1e41 and 72 < b < 83 and abs(c - math.sqrt(2)) < 1e-3 for a, b, c, d in res)
    OUT["sky"] = res
    return ok, "; ".join("sky %.0e holes wide; depth ends at %.0f l; fails within %.2f widths of it, gravity %.0e of ours" % x
                         for x in res)


LEAVE = (4e18, 4e18)                                 # clocks, the least that known law lets a README take (record)
SLOW = (623., 18.4 * 3600)                           # s, the rows' write, as long coming out


def n13():
    """own gravity, as built: 2b, 2c, 2P fall in before a README can be out, but long after the face's own end"""
    ok, v = True, {}
    for k in BUILT:
        for i, l in enumerate(ELLS):
            T = life(k, l)
            if m("n13") and T: T *= 1e12
            r = small(BODY, l, BUILT[k][1])[0]
            face, out = clocks(BODY) * r / C, LEAVE[i] * r / C
            bad = T is not None and T < out
            ok &= bad == k.startswith("2") and (T is None or T > 1e4 * face)
            if k.startswith("2b"): v[l] = (T, face, out)
    OUT["2b"] = list(v.values())
    return ok, "; ".join("2b lasts %.0e s, its face %.0e, the leaving %.0e" % x for x in v.values())


def n14():
    """own gravity, a push that misses by a hair as ours would: lasts 1/g as long; where the way out gets too long"""
    T1 = 37e9 * YEAR                                 # ours with the sign of the push turned (record)
    brk = []
    for i, l in enumerate(ELLS):
        r0 = small(BODY, l)[0]
        width = lambda g: max(r0, large(BODY, g)[0])  # one five-way gravity; wide once its own l is under the hole
        for t in (SLOW[i], LEAVE[i] * r0 / C):
            f = lambda g: T1 / g - t * width(g) / r0
            lo, hi = 1., 1e60
            for _ in range(300):
                mid = math.sqrt(lo * hi)
                lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
            w = large(BODY, 1.)[0] / r0
            byhand = (T1 / (t * w)) ** (2 / 3)        # closed form, and the bound: below it all last
            brk.append((lo, byhand * (1.5 if m("n14") else 1)))
    OUT["breaks"] = [b[0] for b in brk]
    ok = all(abs(a / b - 1) < 1e-6 for a, b in brk) and 2e12 < brk[0][0] < 7e12 and 1e12 < brk[2][0] < 4e12
    ok &= all(b[0] > 1e18 for b in brk[1::2])
    return ok, "slow write up to g = %.1e; %.1e; quickest leaving %.1e; %.1e" % (brk[0][0], brk[2][0], brk[1][0], brk[3][0])


def n15():
    """small here, wide there: with the bulk's one five-way gravity the hole outgrows n's own l at g = l over the width"""
    v = []
    for l in ELLS:
        r = small(BODY, l)[0]; g = l / r
        v.append(g * (1 if not m("n15") else 1e3))
        assert abs(large(BODY, 1)[0] / small(BODY, l)[0]) < 1
    OUT["outgrows"] = v
    return abs(v[0] / 7.9e7 - 1) < .02 and abs(v[1] / 5e10 - 1) < .02, "%.1e; %.1e times our gravity" % tuple(v)


def n16():
    """the face's own end in clocks is one number for every n; only n's kinds of light move it, by their logarithm"""
    base = clocks(BODY); ex = clocks(EXAMPLE); ok = abs(ex - 35.8) < .1 and 65.5 < base < 66
    for R in np.logspace(-60, 19, 80):               # made again from own width and weight
        r, e = small(BODY, ELLS[0], R)
        t = math.log(2 * e * r / (HB * C) / (100 * PI ** 2 / 120 * 16 * PI / (2 * PI) ** 4)) + (math.log(R) * .01 if m("n16") else 0)
        ok &= abs(t - base) < 1e-9
    OUT["clocks"] = (ex, base, clocks(BODY, 20), clocks(BODY, 1000))
    return ok and abs(clocks(BODY, 1000) - base + 2.303) < 1e-2, "%.1f; %.1f; with 20 kinds %.1f, with 1000 %.1f" % OUT["clocks"]


def n17():
    """how full a sky may be and leave the face quiet: one grain within reach; goes as one over x cubed"""
    mu, v = 1.67e-27, []
    for l in ELLS:
        reach = clocks(BODY) * small(BODY, l)[0]; v.append(mu / (4 * PI / 3 * reach ** 3))
    top = []
    for g in (4.5e16, 2.8e19):                       # the map's strongest; the hole is wide there, 133 clocks
        reach = 133 * large(BODY, g)[0]; top.append(mu / (4 * PI / 3 * reach ** 3))
    if m("n17"): v = [x / 1e4 for x in v]
    OUT["quiet"] = (v, top)
    ok = abs(math.log10(v[0]) - 18.3) < .2 and abs(math.log10(v[1]) - 14.15) < .2 and top[1] < 1.3
    return ok, "up to %.0e; %.0e kg/m3; at the strongest %.0e; %.1g" % (*v, *top)


# ------------------------------------------------------------------ 5. the other rows
def n18():
    """B6 for any n: gravity is the five-way one over the room, any two sides; the row's own words only for like sides"""
    k1, k2, g5 = sp.symbols("k1 k2 g5", positive=True); y = sp.symbols("y", positive=True)
    room = sum(sp.integrate(sp.exp(-2 * k * y), (y, 0, sp.oo)) for k in (k1, k2))
    like = sp.simplify((g5 / room).subs(k2, k1) / g5 - k1) == 0
    slanted = sp.simplify((g5 / room).subs(k2, k1 / 2) / (g5 * k1))
    ok = like and slanted == (sp.Rational(2, 3) if not m("n18") else 1)
    for k in ("d(n), a bend of its own", "2b, as built", "2P, as built"):
        g, r5, kl = BUILT[k][:3]; ok &= abs((1 / kl) / (g / r5) - 1) < 1e-9
    return ok, "like sides: bend = gravity; sides k and k/2: %s; d(n), 2b, 2P keep the row's words" % slanted


def n19():
    """B5: a ray across n's plane gathers push and matter; nought for a place with no plane; a push under nought breaks it"""
    K1, K2, ky, ks, rho, p = sp.symbols("k1 k2 k_y k_s rho p", real=True)
    h = sp.diag(-1, 1, 1, 1); jump = -h * (K1 + K2); tr = sum(h[i, i] * jump[i, i] for i in range(4))
    S = -(jump - tr * h) + sp.diag(rho, p, p, p)      # in units of 1/kappa^2
    ray = sp.Matrix([sp.sqrt(ky ** 2 + ks ** 2), ks, 0, 0])
    got = sp.expand((ray.T * S * ray)[0])
    want = sp.expand(3 * (K1 + K2) * ky ** 2 + rho * (ky ** 2 + ks ** 2) + p * ks ** 2)
    bare = got.subs({K1: 0, K2: 0, rho: 0, p: 0})
    under = got.subs({K1: 1, K2: -2, rho: 0, p: 0, ky: 1, ks: 0})
    ok = sp.simplify(got - want) == 0 and bare == (0 if not m("n19") else 1) and under < 0
    return ok, "3(k1+k2) ky^2 + rho k^2 + p ks^2; no plane: %s; sides 1 and -2: %s" % (bare, under)


def n20():
    """B7 within our own sky: how far light goes one way, and to and fro, while it grows"""
    n = 200000; u = (np.arange(n) + .5) / n             # u = 1 + z, from now (1) to the end of time (0)
    far = float(np.sum(1 / np.sqrt(OM * u ** 3 + OL)) / n) * C / H0 / (YEAR * C) / 1e9
    if m("n20"): far *= 2
    OUT["light"] = (far, far / 2)
    return 16 < far < 17.5, "one way %.1f, to and fro %.1f billion light-years" % (far, far / 2)


def binding(A, Z, s):
    """energy a grain is held by, MeV, the plain mass formula; s: light's strength over ours"""
    pair = 0 if A % 2 else (11.18 / math.sqrt(A) * (1 if Z % 2 == 0 else -1))
    return (15.75 * A - 17.8 * A ** (2 / 3) - .711 * s * Z * (Z - 1) / A ** (1 / 3) - 23.7 * (A - 2 * Z) ** 2 / A + pair) / A


def n21():
    """what a body can take up at any n with our strong force: never over 15.8 MeV a grain, whatever light and neutrons"""
    best = {}
    for s in (0, .2, .31, 1, 3, 9):
        best[s] = max(binding(A, Z, s * (1 if not m("n21") else -1)) for A in range(8, 1200) for Z in range(max(1, A // 4), A // 2 + 1))
    roof = 15.75 * 1e6 * EV * GRAINS
    OUT["binding"] = (best, roof)
    Es = [small(BODY, l)[1] for l in ELLS]
    OUT["E"] = Es
    ok = all(b < 15.75 for b in best.values()) and 8.4 < best[1] < 9 and roof < .2 * min(Es) and abs(Es[0] / 1.5e19 - 1) < .03
    return ok, "best held: " + ", ".join("%g: %.1f" % x for x in best.items()) + " MeV; roof %.2e J; E %.1e; %.1e" % (roof, *Es)


NEEDS = ("on the wave or bits kept", "sky lasts", "atoms stand")


def n22():
    """every built position against every sort of row: what breaks where"""
    t = {}
    for k, (g, r5, kl, wave, fits, atoms) in BUILT.items():
        hole = True                                   # n05, n16: width, weight, bits, clocks
        t[k] = dict(shape=hole, count="a theorem" if wave else "a premise", lasts=fits, body=atoms and fits)
    if m("n22"): t["2b, as built"]["lasts"] = True
    last = sorted(k[:2] for k, v in t.items() if not v["lasts"]); none = sorted(k for k, v in t.items() if not v["body"])
    prem = sorted(k for k, v in t.items() if v["count"] == "a premise")
    OUT["table"] = t
    ok = last == ["2P", "2b", "2c"] and none == ["2P, as built", "2b, as built", "2c, as built", "a(n)", "y(n)"] and len(prem) == 4
    return ok, "sky too short: %s; no body: %s; bits kept is a premise: %s" % (last, none, prem)


def n23():
    """a grid: gravity 1e-80 to 2.8e19 of ours, bits 7.12e9 to 1.365e66, both ways of lying on the wave, both l"""
    worst, cases = 0.0, 0
    for l in ELLS:
        for R in np.logspace(-80, math.log10(2.8e19), 120):
            x = math.sqrt(R)
            for N in np.logspace(math.log10(LEAST), math.log10(CAP), 30):
                wide = N > 1e3 * PI * l * l / (LP * LP * LN2); little = small(N, l)[0] < 1e-3 * l
                if not (wide or little): continue       # the middle: n03
                r, e = large(N) if wide else small(N, l)
                rn, en = large(N, R) if wide else small(N, l, x ** 3)
                if m("n23"): en *= 1 + 1e-6 * abs(math.log(R))
                worst = max(worst, abs(rn / r / x - 1), abs(en / e * x - 1), abs(rn * en / (r * e) - 1))
                worst = max(worst, 0 if LSKY * x / rn > 2 else 1); cases += 1
    OUT["grid"] = cases
    return worst < 1e-9 and cases > 5000, "%d cases, off by %.0e at most, each sky over twice as wide as the hole" % (cases, worst)


def register():
    with contextlib.redirect_stdout(io.StringIO()):
        s = importlib.util.spec_from_file_location("wt1001", D68 + "warptheorem.py"); w = importlib.util.module_from_spec(s)
        sys.modules["wt1001"] = w; s.loader.exec_module(w)
    return {r[1].split()[0]: r[1] for r in w.LEMMAS_NOW}


def n24():
    """the table has every row whose words name position 2 or n, word for word as the register has it"""
    reg = register(); rows = list(csv.DictReader(open(os.path.join(HERE, "..", "ANYN-1001.tsv"), encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))
    names = {k for k, v in reg.items() if re.search(r"osition (2|n)|d\(n\)|between universes", v)}
    have = {r["row"]: r for r in rows}
    if m("n24"): have.pop("B7")
    miss = sorted(names - set(have)); bad = [k for k, r in have.items() if k in reg and reg[k] != k + " " + r["old words"]]
    left = [k for k, r in have.items() if "position 2" in r["words for any n"]]
    pieces = [k for k in have if k not in reg]
    OUT["rows"] = (len(names), len([k for k in have if k in reg]), len(pieces))
    return not miss and not bad and not left and len(reg) == 99, "%d rows name it, %d in the table, %d pieces; missing %s, unlike %s" % (
        *OUT["rows"], miss, bad)


# ------------------------------------------------------------------ 6. where a body can stand at n (item 1003)
BODYMIX = {1: 62., 8: 24., 6: 12., 7: 1.1, 20: .22, 15: .22, 16: .038, 11: .037, 19: .03, 17: .024, 12: .015, 26: .0007}
SEEN = {1: (1, 2), 6: (12, 13), 7: (14, 15), 8: (16, 17, 18), 11: (23,), 12: (24, 25, 26), 15: (31,), 16: (32, 33, 34, 36),
        17: (35, 37), 19: (39, 41), 20: (40, 42, 43, 44, 46), 26: (54, 56, 57, 58)}   # what lasts here (recalled)
TABLE = D68 + "../../../public/data/nuclides.js"                                       # the 2020 mass table
_NUC = {}


def nuclei(s=1.0, d=0.0):
    """atoms' weights, MeV: the 2020 table; light s times ours (the charge's own share, and 1.00 MeV a proton), neutron d up"""
    if not _NUC:
        t = open(TABLE, encoding="utf-8").read(); j = json.loads(t[t.index("= {") + 2:].rstrip().rstrip(";"))
        _NUC.update({(z, n): me / 1000 for z, n, a, sy, me, q in j["rows"]})
    q = lambda z, a: .711 * z * (z - 1) / a ** (1 / 3) if z > 1 else 0.0
    return {(z, n): w + (s - 1) * (q(z, z + n) + 1.00 * z) + d * n for (z, n), w in _NUC.items()}


def lasting(X, z):
    """the isotopes of z that neither swallow an electron nor send one out, nor lose a proton, a neutron, a helium core"""
    out = []
    for (y, n), w in X.items():
        if y != z: continue
        ways = [X.get((z + 1, n - 1)), X.get((z - 1, n + 1))]
        if z > 1 and (z - 1, n) in X: ways.append(X[(z - 1, n)] + X[(1, 0)])
        if (z, n - 1) in X: ways.append(X[(z, n - 1)] + X[(0, 1)])
        if 2 < z <= 20 and (z - 2, n - 2) in X: ways.append(X[(z - 2, n - 2)] + X[(2, 2)])
        if all(v is None or v > w for v in ways): out.append(z + n)
    return tuple(sorted(out))


def n25():
    """an electron with 1/k of the proton's charge: whole atoms have k times as many electrons as protons"""
    tot = sum(BODYMIX.values()); lost = {}
    for k in (1, 2, 3):
        lost[k] = 100 * sum(v for z, v in BODYMIX.items() if z % (k if not m("n25") else 1)) / tot
    OUT["lost"] = lost
    return lost[1] == 0 and 63 < lost[2] < 65 and all(1 % k for k in (2, 3)), ", ".join("1/%d: %.0f in 100 lost" % x for x in lost.items())


def first_gap(grid, f, width=3):
    """the first value from which an element of the body has no lasting isotope for that many steps running"""
    run = 0
    for i, g in enumerate(grid):
        X = f(g); run = run + 1 if any(not lasting(X, z) for z in BODYMIX) else 0
        if run == width: return float(grid[i - width + 1])
    return None


def n26():
    """light's strength: the twelve elements of a body keep a lasting nucleus; first checked on what lasts here"""
    X = nuclei(); here = all(lasting(X, z) == SEEN[z] for z in SEEN)
    top = first_gap(np.arange(1, 3, .01), lambda s: nuclei(s=s))
    low = all(lasting(nuclei(s=s), z) for s in (.05, .1, .195, .2, .305, .31, .5) for z in BODYMIX)
    plain = 1 + (X[(0, 1)] - X[(1, 0)]) / 1.00       # from here on light hydrogen swallows its electron
    if m("n26"): top = top * 2
    OUT["light's top"] = (top, plain)
    return here and low and 2.1 < top < 2.35 and abs(plain - 1.78) < .01, "twelve come out as here: %s; to %.2f; light hydrogen to %.2f" % (here, top, plain)


def n27():
    """neutron less proton: over the electron's weight, or hydrogen goes; and the top from which an element is lost"""
    now = 1.2933; X = nuclei()
    low = now - (X[(0, 1)] - X[(1, 0)])
    top = now + first_gap(np.arange(0, 20, .05), lambda d: nuclei(d=d))
    if m("n27"): low += .3
    OUT["np"] = (low, top)
    return abs(low - .511) < 1e-3 and 12 < top < 14, "%.3f to %.1f MeV; ours 1.29" % (low, top)


def n28():
    """a body's own weight against what holds it: gravity over light; from a small bone's strength to water's stiffness"""
    R = (3 * 70 / (4 * PI * 1000)) ** (1 / 3); p = 3 * G * 70 ** 2 / (8 * PI * R ** 4)
    v = (1e8 / p, 2.2e9 / p)
    a = 7.2973525693e-3 * HB * C / (G * 1.67262e-27 * 9.10938e-31)   # inside an atom
    if m("n28"): v = tuple(x * 1e5 for x in v)
    OUT["own weight"] = v
    return 5e12 < v[0] < 5e13 and 1e14 < v[1] < 5e14 and a > 1e39, "under %.0e to %.0e times ours; inside an atom %.0e" % (*v, a)


def n29():
    """a shape needs cores far heavier than electrons: the swing of two hydrogens beside their distance, as the 4th root"""
    w = 2 * PI * C * 100 * 4401.2; mu = 1.00782503 * 1.66053906660e-27 / 2
    swing = math.sqrt(HB / (2 * mu * w)) / .7414e-10
    top = (1 / 3 / swing) ** (4 if not m("n29") else 2) / 1836.15
    OUT["shape"] = 1 / top
    warm = {k: 310 * s * s for k, s in (("e(n), y(n)", .31), ("b(n)", .2), ("a(n) with half cores", .25))}
    OUT["warm"] = warm
    return 25 < 1 / top < 35 and abs(swing - .118) < .003, "swing %.3f; electron under 1/%.0f of a proton; chemistry at work at %s K" % (
        swing, 1 / top, ", ".join("%.0f" % v for v in warm.values()))


def n30():
    """R3: how deep a bond is in steps of its swing hangs on the two weights' ratio only, so lighter matter alike keeps the list"""
    hb, D, a, mu = HB, 4.7446 * EV, 1.9426e10, 1.00782503 * 1.66053906660e-27 / 2
    lam = lambda f, g=1.0: math.sqrt(2 * mu * f * D * g) / (a * g * hb)       # f: cores' weight, g: electron's
    k = math.floor(lam(1) - .5); win = (((k + .5) / lam(1)) ** 2, ((k + 1.5) / lam(1)) ** 2)
    alike = lam(.71, .71 * (1 if not m("n30") else .9))
    OUT["R3"] = (lam(1), win)
    return abs(alike - lam(1)) < 1e-9 and win[0] < 1 < win[1], "%.2f deep, list the same from %.2f to %.2f of our cores' weight (the record, measured levels: 0.90 to 1.03)" % (lam(1), *win)


def n31():
    """a hole that weighs E in n's own joules: R times the room (wide), root R (small); on the wave that is another amount"""
    R = 7.0; r, e = large(BODY, 1.0)
    room = lambda E, g: 4 * PI * E * E / (HB * C) ** 2 * (LP * LP * g) / LN2
    wide = room(e, R) / BODY
    l = ELLS[0]; r5, e5 = small(BODY, l); s5 = small(BODY * R ** .5, l, R)[1] / e5
    wave = room(e / math.sqrt(R), R) / BODY            # the same hole: E/x by its clocks
    need = BODY ** (1 / 3)
    if m("n31"): wave = wide
    OUT["roomier"] = (need, need ** 2)
    return abs(wide - R) < 1e-9 and abs(s5 - 1) < 1e-9 and abs(wave - 1) < 1e-9, "own joules: %.0f; on the wave %.0f; N^(4/3) asks %.0e (wide), %.0e (small)" % (wide, wave, need, need ** 2)


def n32():
    """the kinds of light that the way out asks: they shorten the face's life too, so more than 1.5e27 (record) are wanted"""
    K0, t0 = 1.5e27, 64.0; lo, hi = K0, 2 * coef(5) * BODY * LN2 / (PI ** 2 / 120 * 16 * PI / (2 * PI) ** 4) / math.e
    f = lambda K: K * clocks(BODY, K) - K0 * t0
    for _ in range(200):
        mid = math.sqrt(lo * hi); lo, hi = (lo, mid) if f(mid) > 0 else (mid, hi)
    if m("n32"): lo = K0
    OUT["kinds"] = (lo, clocks(BODY, lo))
    return 1.5e28 < lo < 2.5e28, "%.1e kinds, and the face then lasts %.1f clocks" % OUT["kinds"]


SKYWARM = 2.725
STAND = {  # electron's share of the proton's charge as 1/k, light, gravity, sky lasts, names the README's elements itself
    "x": (1, 1, 1, True, True), "y": (1, .305, 1, True, False), "z": (1, 1, 1, True, True), "a": (2, 1, 1, True, True),
    "b": (1, .2, 1, True, True), "c": (1, 1, 1, True, True), "d": (1, 1, .5, True, True), "e": (1, .305, 1, True, True),
    "2b": (1, 1, 2, False, True), "2c": (1, 1, 2, False, True), "2P": (1, 1, 2, False, True)}


def n33():
    """the eleven against every condition that is a number"""
    fails = {}
    for k, (q, s, g, lasts, names) in STAND.items():
        f = []
        if q != 1: f.append("whole atoms")
        if not s < OUT["light's top"][1]: f.append("nuclei")
        if not SKYWARM < 310 * s * s: f.append("warmth")
        if not g / s < OUT["own weight"][0]: f.append("own weight")
        if not lasts: f.append("lasts")
        if not names: f.append("matter")
        if f: fails[k] = f
    if m("n33"): fails.pop("a")
    OUT["fails"] = fails
    want = {"a": ["whole atoms"], "y": ["matter"], "2b": ["lasts"], "2c": ["lasts"], "2P": ["lasts"]}
    return fails == want, "; ".join(k + ": " + ", ".join(v) for k, v in fails.items())


CHECKS = [n01, n02, n03, n04, n05, n06, n07, n08, n09, n10, n11, n12, n13, n14, n15, n16, n17, n18, n19, n20, n21, n22, n23, n24,
          n25, n26, n27, n28, n29, n30, n31, n32, n33]


def selftest():
    good = 0
    for f in CHECKS:
        ok, text = f(); good += bool(ok)
        print("%s %s  %s\n      %s" % ("ok  " if ok else "FAIL", f.__name__, f.__doc__, text))
    print("selftest: %d/%d" % (good, len(CHECKS)))
    return good == len(CHECKS)


def mutants():
    caught = 0
    for f in CHECKS:
        MUT.clear(); MUT.add(f.__name__)
        ok, _ = f(); MUT.clear(); caught += not ok
        print("  [%s] %s" % ("caught" if not ok else "MISSED", f.__name__))
    print("mutants: %d/%d" % (caught, len(CHECKS)))
    return caught == len(CHECKS)


FALSE = (("N = r * E := by", "N = r + E := by"), ("(hs : g < g')", "(hs : g' < g)"), ("x * E' = E := by", "E' = x * E := by"),
         ("27 * u * (q - u) * (q - u) ≤ 4 * q * q * q", "28 * u * (q - u) * (q - u) ≤ 4 * q * q * q"),
         ("c * (x * r) ≤ x * L", "c * (x * r) ≤ L"), ("(x * r) ^ (k + 1) := by", "(x * r) ^ k := by"),
         ("r = r' ∧ g = g' := by", "r = r' ∧ g = g' + 1 := by"))


def lean():
    src = open(os.path.join(HERE, "AnyN1001.lean"), encoding="utf-8").read()
    run = lambda t: subprocess.run([LEAN, "--stdin"], input=t.encode(), capture_output=True)
    a = run(src); clean = a.returncode == 0 and b"sorry" not in a.stdout and b"error" not in a.stdout
    n = sum(1 for o, w in FALSE if src.count(o) >= 1 and run(src.replace(o, w, 1)).returncode != 0)
    print("lean: %s, %d theorems; %d/%d false copies refused" % ("clean" if clean else "FAILS", src.count("\ntheorem "), n, len(FALSE)))
    return clean and n == len(FALSE)


def words():
    print("the changes of words have been carried (WORDS-1001.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    """the page: its numbers as made here, its form, and every old text standing once in its file"""
    for f in CHECKS: f()
    page = open(os.path.join(HERE, "ANYN-1001.md"), encoding="utf-8").read(); lines = page.split("\n"); ok = True
    def say(c, t):
        nonlocal ok
        ok &= bool(c); print("%s %s" % ("ok  " if c else "FAIL", t))
    body = [x for x in lines if not x.startswith("|")]
    say(len(body) <= 100, "%d lines beside the tables" % len(body)); say(max(map(len, body)) <= 121, "longest %d" % max(map(len, body)))
    flat = re.sub(r"\s+", " ", page.replace("> ", ""))
    mi, b = OUT["middle"], OUT["built"]
    num = lambda x: re.sub(r"e([+-])0*", lambda q: "e-" if q.group(1) == "-" else "e", "%.0e" % x)
    want = {"1.33 at 0.2 ℓ and 1.00 at 20 ℓ": "%.2f at 0.2 ℓ and %.2f at 20 ℓ" % mi[:2], "2.5e-8; 4e-11": "%.1e; " % OUT["pace at the hole"][0] + num(OUT["pace at the hole"][1]), "5,760 cases": "{:,} cases".format(OUT["grid"]),
            "17 in 100": "%.0f in 100" % (100 * mi[2]), "1.5e19; 6.1e17": "%.1e; %.1e" % tuple(OUT["E"]), "3e-6": num(OUT["slow"][2]),
            "up to 2e19": "up to " + num(OUT["breaks"][1]),
            "0.71 wide, 1.41 heavy": "%.2f wide, %.2f heavy" % b["d(n), a bend of its own"][2:],
            "1.12 wide, 0.89 heavy": "%.2f wide, %.2f heavy" % b["2b, as built"][:2],
            "1.41 wide, 0.71 heavy": "%.2f wide, %.2f heavy" % b["2P, as built"][:2],
            "8e7; 5e10": "; ".join(num(x) for x in OUT["outgrows"]), "4e-18; 6e-14 s": "; ".join(num(x[0]) for x in OUT["2b"]) + " s",
            "6e12; 2e12": num(OUT["breaks"][0]) + "; " + num(OUT["breaks"][2]), "35.8": "%.1f" % OUT["clocks"][0],
            "2.3 clocks": "%.1f clocks" % (OUT["clocks"][1] - OUT["clocks"][3]),
            "2e18; 1e14": "; ".join(num(x) for x in OUT["quiet"][0]),
            "16.7": "%.1f" % OUT["light"][0], "8.3": "%.1f" % OUT["light"][1], "1.06e17 J": "%.2e J" % OUT["binding"][1],
            "7.5e-8": "%.1e" % OUT["lines' share"],
            "64 in 100": "%.0f in 100" % OUT["lost"][2], "2.2 of ours": "%.1f of ours" % OUT["light's top"][0], "1.8 for plain": "%.1f for plain" % OUT["light's top"][1],
            "0.51 MeV": "%.2f MeV" % OUT["np"][0], "under 12.9": "under %.1f" % OUT["np"][1], "1e13 to 2e14": num(OUT["own weight"][0]) + " to " + num(OUT["own weight"][1]),
            "1 in 28": "1 in %.0f" % OUT["shape"], "30; 12 K": "%.0f; %.0f K" % (OUT["warm"]["e(n), y(n)"], OUT["warm"]["b(n)"]),
            "3e9; 9e18": num(OUT["roomier"][0]) + "; " + num(OUT["roomier"][1]), "2e28": num(OUT["kinds"][0]), "5 clocks": "%.0f clocks" % OUT["kinds"][1]}
    want = {k: re.sub(r"e([+-])0*", lambda q: "e-" if q.group(1) == "-" else "e", v) for k, v in want.items()}
    for k, v in want.items(): say(k == v and k in flat, "%s (made here: %s)" % (k, v))
    rows = re.findall(r"^\| \*\*In `([^`]+)`.*?:\*\* \| (.*) \|$", page, re.M); n = 0
    for f, cell in rows:
        t = open(D68 + f, encoding="utf-8").read()
        for o, w in re.findall(r"«([^«»]*)» → «([^«»]*)»", cell):
            n += 1
            if t.count(o) != 1: say(False, "%s: stands %d times: %s" % (f, t.count(o), o[:70]))
        say(cell.count("«") == cell.count("»") == 2 * len(re.findall(r"«([^«»]*)» → «([^«»]*)»", cell)), "%s: pairs whole" % f)
    say(n >= 20, "%d changes of words, each old text once in its file" % n)
    last = page[page.index("**For M, in plain words.**") + 26:].split(); say(len(last) <= 130 and "?" not in " ".join(last), "for M: %d words" % len(last))
    say("No second reader yet." in "\n".join(lines[:4]), "no second reader"); print("words:", "ok" if ok else "FAILS")
    return ok


if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    sys.exit(0 if {"--selftest": selftest, "--mutants": mutants, "--words": words, "--lean": lean}[a]() else 1)
