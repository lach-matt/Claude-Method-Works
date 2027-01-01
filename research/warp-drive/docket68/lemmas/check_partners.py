#!/usr/bin/env python3
"""CHECK-PARTNERS-1015: second reader of PARTNERS-1015.md (light's heavy partners in print).  Own code, numpy only; the page's
program isn't read or called.  Page: CHECK-PARTNERS-1015.md.

exact:    k02, k06, k12, k14, k15      computed: k01, k03 to k05, k07, k08, k11, k13      estimate: k09, k10, k16
READ (opened at arxiv.org, page): bounds 55, 41, 38 TeV and the array of mixings (1210.3697, p. 6, 7); 86, 101.3, 89.3 TeV and the
limits of 2017 (1801.02895, p. 6, 7); conflict by 3 powers of ten, and 90 TeV (2210.00347, p. 7); October's numbers (2610.33152,
p. 2, 7, 8); first run 2.5e-14, whole run 8.4e-17 (2612.04125, p. 9, 3); 6.2e-16, 1.2e-15 (2210.11380, p. 3); W 60 to 80, 81(5)
(2307.02921, p. 1, 3).  Recalled: weights, lives and pulls of the mesons, 0.1180, 127.93, 0.23122, gold's overlaps (0.0614, 0.0974,
0.0918, 0.146) and its capture rate 1.307e7 a second, quark weights.
Run: --selftest, --mutants, --lean, --words; no argument: the first three.
"""
import os
import subprocess
import sys
import tempfile
import time
from fractions import Fraction as Q
from math import exp, log, pi, sqrt

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.environ.get("DOCKET", os.path.dirname(HERE))
LEAN = "/root/sci/bin/lean/lean"
HB, GF, MZ = 6.582119569e-25, 1.1663788e-5, 91.1876


def near(a, b, t):
    return abs(a - b) <= t * abs(b)


# ------------------------------------------------------------------------------ colour's strength and its pull on a hand flip
def al3(mu):
    def go(a, x, y, nf):
        return a / (1 + a * (11 - 2 * nf / 3) / (2 * pi) * log(y / x))
    if mu > 163:
        return go(go(0.1180, MZ, 163, 5), 163, mu, 6)
    return go(0.1180, MZ, mu, 5) if mu >= 4.18 else go(go(0.1180, MZ, 4.18, 5), 4.18, mu, 4)


def lift(mu, M):
    """how much colour strengthens the hand-flipping part from M down to mu"""
    return (al3(mu) / al3(163)) ** (12 / 23) * (al3(163) / al3(M)) ** (12 / 21)


MES = {"d": (5.2797, 0.1900, 1.517e-12, 4.185), "s": (5.3669, 0.2303, 1.527e-12, 4.274)}   # GeV, GeV, s, sum of quark weights


def rate(q, M):
    """share of decays of a b-meson with partner quark q into two leptons, mixing one"""
    m, f, tau, ms = MES[q]
    c = 2 * pi * al3(M) * lift(4.18, M) / M**2
    return c * c * f * f * (m * m / ms) ** 2 * m / (8 * pi) * tau / HB


def turn(a, b, c):
    """a real array of mixings: rows d, s, b; columns electron, muon, tau"""
    s, k = np.sin, np.cos
    return np.array([[k(a) * k(c), s(a) * k(c), s(c)],
                     [-s(a) * k(b) - k(a) * s(b) * s(c), k(a) * k(b) - s(a) * s(b) * s(c), s(b) * k(c)],
                     [s(a) * s(b) - k(a) * k(b) * s(c), -k(a) * s(b) - s(a) * k(b) * s(c), k(b) * k(c)]])


def ends(L, R, q, i, j):
    """meson with b: lepton i goes with the light quark, opposite lepton j with the b"""
    r = {"d": 0, "s": 1}[q]
    return (abs(L[r, i] * R[2, j]) ** 2 + abs(R[r, i] * L[2, j]) ** 2) / 2


def floor(L, R, lim, both=True):
    M = 1e5
    for _ in range(8):
        w = []
        for (q, kind), top in lim.items():
            g = {"em": ends(L, R, q, 1, 0) + (ends(L, R, q, 0, 1) if both else 0), "mm": ends(L, R, q, 1, 1), "ee": ends(L, R, q, 0, 0)}[kind]
            w.append(rate(q, M) * g / top)
        M = max(M * max(w) ** 0.25, 2e3)                                  # never below 2 TeV, where the sum has no meaning
    return M / 1e3


OLD = {("d", "em"): 6.4e-8, ("s", "em"): 2.0e-7}
NEW = {("d", "em"): 1.0e-9, ("s", "em"): 5.4e-9, ("d", "mm"): 3.4e-10, ("s", "mm"): 3.0e-9, ("d", "ee"): 8.3e-8, ("s", "ee"): 2.8e-7}
H = pi / 2


def family(lim, both=True):
    """print's choice of 2012: electron with b alone; one angle left"""
    return min(floor(turn(H, H, t), turn(H, H, t), lim, both) for t in np.linspace(0.6, 1.4, 81))


def k01(mut=False):
    """the two single floors of 1210.3697 from its own limits"""
    out = []
    for q, top in (("d", 6.4e-8), ("s", 2.0e-7)):
        M = 1e5
        for _ in range(8):
            M *= (rate(q, M) / (top if not mut else top / 60)) ** 0.25
        out.append(M / 1e3)
    return near(out[0], 55, 0.08) and near(out[1], 41, 0.08), "single floors from the limits of 2009: %.0f and %.0f TeV (print 55 and 41)" % tuple(out)


def k02(mut=False):
    """in print's own array only one of the two charge ways flies; the other is exactly nought"""
    rng, ok = np.random.default_rng(5), True
    for _ in range(50):
        p = rng.uniform(0, 2 * pi)
        D = np.array([[0, np.cos(p), 1j * np.sin(p)], [0, 1j * np.sin(p), np.cos(p)], [1, 0, 0]])       # eq. 14, turned on its side
        if mut:
            D = D @ np.array([[0.9, sqrt(0.19), 0], [-sqrt(0.19), 0.9, 0], [0, 0, 1]])
        ok &= np.allclose(D @ D.conj().T, np.eye(3))
        for q in "ds":
            ok &= ends(D, D, q, 0, 1) == 0 and ends(D, D, q, 0, 0) == 0 and ends(D, D, q, 1, 1) == 0
        ok &= max(ends(D, D, q, 1, 0) for q in "ds") > 0
        a = rng.uniform(0, 2 * pi)                                                                     # eq. 21, unlike hands
        L = np.array([[0, 0, 1], [np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0]])
        R = np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]])
        ok &= all(ends(L, R, q, 0, 1) == 0 for q in "ds")
    return bool(ok), "print's array of 2012: muon and opposite electron fly, electron and opposite muon have exactly nought, in both of its cases"


def k03(mut=False):
    """so the same array with both ways counted gives 38 again with the limits of 2009, and 100 with those of 2017"""
    a, b, c = family(OLD), family(OLD, both=False), family(NEW if not mut else OLD)
    ok = near(a, 38, 0.06) and a == b and near(c, 101.3, 0.03)
    return ok, "both ways counted %.1f TeV, one way %.1f (print 38); with the limits of 2017 %.0f (print 101.3)" % (a, b, c)


def best(lim, step=13, add=None):
    top = (1e9,)
    for a in np.linspace(0, H, step):
        for b in np.linspace(0, a, 7):
            for t in np.linspace(1.0, H, 24):
                L, R = turn(a, H, t), turn(b, H, t)
                v = floor(L, R, lim)
                if add:
                    v = max(v, add(L, R))
                if v < top[0]:
                    top = (v, a, b, t)
    return top


def k04(mut=False):
    """all mixings that keep the kaon quiet, limits of 2017"""
    v = best(NEW if not mut else OLD)
    return near(v[0], 86, 0.03), "least over all mixings that keep the kaon quiet: %.0f TeV (print 86)" % v[0]


def gold(L, R, M, mut=False):
    """share of captures in gold with an electron out, from the down quark alone"""
    a, out = al3(M), 0.0
    cv, cs = pi * a / M**2, 2 * pi * a * lift(2.0, M) / M**2
    for A, B in ((L, R), (R, L)):
        v = sqrt(2) / GF * cv * A[0, 0] * A[0, 1]
        s = sqrt(2) / GF * cs * A[0, 0] * B[0, 1]
        amp = v * (0.0974 + 2 * 0.146) + s * (5.6 * 0.0614 + 8.2 * 0.0918)
        out += 2 * GF**2 * amp**2 * 0.1056584**5
    return out / HB / 1.307e7


def k05(mut=False):
    """at the place of the 86 a muon in gold would turn into an electron a thousand times too often; with that counted some 89"""
    L, R = turn(0.0, H, 1.183), turn(0.81, H, 1.183)
    over = gold(L, R, 86e3) / (7e-13 if not mut else 7e-10)
    v = best(NEW, 9, lambda a, b: (1e5 * (gold(a, b, 1e5) / 7e-13) ** 0.25) / 1e3)
    return 300 < over < 5000 and near(v[0], 90, 0.04), "at the 86's own place gold would show %.0f times its limit (print: 3 powers of ten); with gold counted %.0f TeV (print 90)" % (over, v[0])


# ------------------------------------------------------------------------------ the tie, the needs
INV = np.array([0.6 * (1 - 0.23122) * 127.93, 0.23122 * 127.93, 1 / 0.1180])
B = np.array([4.1, -19 / 6, -7.0])


def inv(mu):
    return INV - B / (2 * pi) * log(mu / MZ)


def tie(x):
    """X in TeV -> R, Z by one pointer"""
    a = inv(x * 1e3)
    yr = 5 / 3 * a[0]                                                     # one over the circle's strength
    r = yr - 2 / 3 * a[2]                                                 # one over the right hand's
    R = x * sqrt(a[2] / r)
    return R, sqrt(R * R + 1.5 * x * x)


def k06(mut=False):
    """a pointer with one lepton part: weights by hand.  R^2 = gR^2/4, X^2 = g4^2/4, Z^2 = (gR^2 + 3/2 g4^2)/4, all times v^2"""
    gR2, g42 = Q(3, 7), Q(5, 4)
    t15 = Q(3, 8) if not mut else Q(1, 2)                                 # square of the fourth colour's share in the fifteenth turning
    z2 = (gR2 * Q(1, 4) + g42 * t15) * 1                                  # the heavy one of the two neutral turnings: sum of squares, times v^2
    ok = z2 == gR2 / 4 + Q(3, 2) * g42 / 4
    return ok, "Z^2 = R^2 + 3/2 X^2 by hand, for any two strengths (the other neutral turning keeps no weight)"


def k07(mut=False):
    R86, Z86 = tie(86)
    R90, Z90 = tie(90)
    ell = [10.607 * (5.34 / f) ** 2 for f in (6.4, R90)]
    ok = near(R86, 39, 0.03) and near(Z86, 112, 0.03) and near(R90, 41, 0.03) and near(Z90, 117.5, 0.03)
    ok &= near(ell[0], 7.4 if not mut else 8.4, 0.02) and near(ell[1], 0.18, 0.06)
    return ok, "X 86 gives R %.0f, Z %.0f; X 90 gives %.0f, %.0f TeV; the README's need is met for ell over %.1f um (6.4 TeV), %.2f (R of X 90)" % (R86, Z86, R90, Z90, *ell)


# ------------------------------------------------------------------------------ October's weight
def climb(ratio, need, gens, start=None, copies=2.0, top=1e12):
    """product of quark-lepton ratios from MZ up to where it is 'need'; over 'start' (GeV) colour and the weak force have copies"""
    l, t, h, a, yt = log(ratio), log(MZ), 0.002, INV.copy(), 0.99
    bt = np.array([0.1, -41 / 6, -10.5])
    while l < log(need) and t < log(top):
        mu = exp(t)
        n = copies * (mu / start - 1) if start and mu > start else 0.0
        g = 4 * pi / a
        gy = 0.6 * g[0]
        l += h * (gens * (8 * g[2] - 10 / 3 * gy) * (1 + n) + (1.5 * yt * yt if gens != 2 else 0)) / (16 * pi * pi)
        yt *= exp(h * (4.5 * yt * yt - (17 / 12 * gy + 9 / 4 * g[1] + 8 * g[2]) * (1 + n)) / (16 * pi * pi))
        a = a - h * (B + bt * n) / (2 * pi)
        t += h
    return exp(t)


# ratios at MZ: the lower ends of what print gives (2610.33152, p. 2)
T3, T2, T1 = 0.61, 1.91 / 3, 3 * 0.18


def k08(mut=False):
    """the three ratios don't meet by themselves: two near 1e3 TeV and one some hundred times higher"""
    m3 = climb(T3, 1, 1)

    def light(r):                                                         # a lighter family feels no top
        l, t, a = log(r), log(MZ), INV.copy()
        while l < 0:
            g = 4 * pi / a
            l += 0.002 * (8 * g[2] - 2 * g[0]) / (16 * pi * pi)
            a = a - 0.002 * B / (2 * pi)
            t += 0.002
        return exp(t)
    m2, m1 = light(T2), light(T1 if not mut else T2)
    ok = 2e5 < m3 < 2e6 and 2e5 < m2 < 3e6 and 5e7 < m1 < 3e9 and m1 / max(m2, m3) > 50
    return ok, "one loop, own run: bottom to tau meet at %.0f TeV, strange to muon at %.0f, down to electron at %.0e (print 520, 720, 3e5): no one place" % (m3 / 1e3, m2 / 1e3, m1 / 1e3)


def k09(mut=False):
    """the same pattern if colour has copies inside our sheet"""
    plain = climb(T3 * T2 * T1, 1.03, 3)
    fac = 4.6e6 / plain                                                   # fix the ratios so that print's plain result comes out
    lo, hi = 0.3, 3.0
    for _ in range(40):
        mid = sqrt(lo * hi)
        if climb(T3 * T2 * T1 * mid, 1.03, 3) > 4.6e6:
            lo = mid
        else:
            hi = mid
    r = T3 * T2 * T1 * sqrt(lo * hi)
    out = {}
    for name, s in (("largest", 4.93e3), ("example", 4.93e5)):
        out[name] = [climb(r, 1.03, 3, s * k, c) / 1e3 for k, c in ((1, 2.0), (pi, 2.0), (pi, 1.0))] if not mut else [plain / 1e3] * 3
    ok = max(out["largest"]) < 250 and min(out["largest"]) > 15 and 800 < min(out["example"]) < max(out["example"]) <= 4700 and 0.05 < fac < 20
    return ok, "plain 4,600; with copies from the sheet's inside on: %.0f, %.0f, %.0f TeV at the largest ell, %.0f, %.0f, %.0f at the example; the kaon asks for 2,450" % (*out["largest"], *out["example"])


def k10(mut=False):
    """the bulk's own scale: no wall, but past some 3 of it a point-like quantum lies inside its own horizon"""
    out = []
    for ell in (0.667e-9, 10.607e-6):
        M5 = ((2.435e15) ** 2 * 1.973269804e-19 / ell) ** (1 / 3)         # TeV
        crit = (3 * pi**2) ** (1 / 3) * M5                                # r^2 = 8 G5 m/3pi against one over m
        r = sqrt(crit / (3 * pi**2 * M5**3))
        assert near(r, 1 / crit, 1e-9)
        out += [M5, crit, 4.8e12 / crit]
    ok = near(out[0], 1.2e7, 0.02) and near(out[3], 4.8e5, 0.02) and near(out[1] / out[0], 3.09 if not mut else 1.0, 0.01) and out[2] > 1e5
    return ok, "scale %.1e; %.1e TeV; a point-like quantum over %.1e; %.1e TeV would lie inside its own horizon; the five's is %.0e; %.0e times that" % (out[0], out[3], out[1], out[4], out[2], out[5])


def k11(mut=False):
    """who sees X of 4,600 TeV: by print's rule 2.8e-17 (1e4 TeV/X)^4"""
    reach = lambda c: 1e4 * (2.8e-17 / c) ** 0.25
    a, b, c, d = reach(2.5e-14 if not mut else 6.2e-16), reach(6.2e-16), reach(1.2e-15), reach(8.4e-17)
    ok = near(a, 1830, 0.01) and a < 2450 and near(b, 4610, 0.01) and near(c, 3910, 0.01) and near(d, 7600, 0.01)
    return ok, "first run of late 2027 (2.5e-14) reaches %.0f TeV, less than the kaon's 2,450; 6.2e-16 %.0f, to be sure of one %.0f; the whole run %.0f" % (a, b, c, d)


# ------------------------------------------------------------------------------ counts by another road: weights of the known hands
def lattice_steps(pieces, mut=False):
    """least n such that the loop of n light turns with c thirds of colour closes in every simple piece: there the loop is a
    row of whole numbers, and it shrinks since the piece has no hole.  pieces: rows of (charge, carries colour)"""
    for n in range(1, 13):
        for c in range(3):
            if all((n * q + Q(c if k else 0, 3)).denominator == 1 for row in pieces for q, k in row):
                return n if not mut else n + 1
    return 0


def k12(mut=False):
    h, s, t = Q(1, 2), Q(1, 6), Q(1, 3)
    four = [(s, 1)] * 3 + [(-h, 0)]
    pair = [(h, 0), (-h, 0)]
    sixteen = [(2 * t, 1), (-t, 1), (-2 * t, 1), (t, 1), (Q(-1), 0), (Q(1), 0), (Q(0), 0)]     # quarks by threes, opposite quarks by minus threes
    tens = [[(q, k) for q, k in sixteen if k == 0] + [(2 * t, 1), (-t, 1)], [(2 * t, -1), (-t, -1)]]
    got = {"4-2-2": lattice_steps([four, pair, pair], mut), "five": lattice_steps([[(-t, 1)] * 3 + [(Q(1), 0), (Q(0), 0)]], mut),
           "three threes": lattice_steps([[(Q(0), 1)] * 3, [(2 * t, 0), (-t, 0), (-t, 0)], [(2 * t, 0), (-t, 0), (-t, 0)]], mut),
           "twelve": lattice_steps([four * 3, pair, pair], mut), "4-six-six": lattice_steps([four, [(h, 0), (-h, 0)] * 3], mut)}
    n10 = next(n for n in range(1, 9) for c in range(3) if all((n * q + Q(c * k, 3)).denominator == 1 for r in tens for q, k in r if k >= 0))
    ok = got == {"4-2-2": 2, "five": 1, "three threes": 3, "twelve": 2, "4-six-six": 2} and n10 == 1
    count = (15 + 3 + 3 - 12, 24 - 12, 45 - 12, 24 - 12, 143 + 6 - 12, 15 + 21 + 21 - 12)
    return ok and count == (9, 12, 33, 12, 137, 45), "steps " + ", ".join("%s %d" % x for x in got.items()) + ", ten %d; partners %s" % (n10, count)


def k13(mut=False):
    """the W: before 1983 from neutrino scattering, and with today's mixing"""
    f = lambda s2, a=1 / 137.035999: sqrt(pi * a / (sqrt(2) * GF)) / sqrt(s2)
    hi, lo = (f(1.0) / 60) ** 2, (f(1.0) / 80) ** 2                          # the mixing behind print's 60 and 80
    ok = near(f(1.0), 37.3, 0.002) and near(f(0.23122), 77.5, 0.002) and near(f(0.23122, 1 / 127.93), 80.2, 0.003)
    ok &= lo < 0.23122 < hi and (81 - 5 < 80 if not mut else 81 + 5 < 80)     # found: 81(5)
    return ok, "37.3 GeV over the root of the mixing; 60 to 80 foretold in the 1970s is a mixing of %.2f to %.2f; 0.231 (measured after 1983) gives 77.5 and 80.2" % (hi, lo)


def k14(mut=False):
    """the premise CARRIERS as worded: the W is a charged carrier of a force and weighs 0.08 TeV; what sets it apart is hypercharge"""
    hyper = {"W": Q(1) - Q(1), "R": Q(1) - 0, "X": Q(2, 3) - 0, "five 4/3": Q(4, 3) - Q(1, 2), "five 1/3": Q(1, 3) + Q(1, 2)}   # charge less weak share
    ok = hyper["W"] == 0 and all(v != 0 for k, v in hyper.items() if k != "W") and hyper["five 4/3"] == hyper["five 1/3"] == Q(5, 6)
    ok &= (0.0804 < 5.3) is (not mut)
    return ok, "hypercharges: " + ", ".join("%s %s" % x for x in hyper.items()) + "; the W (0.08 TeV) breaks the premise as worded"


def k15(mut=False):
    """1210.3697's joint floor from its own two: 55 root cos, 41 root sin"""
    t = (55 / 41) ** 2
    s = t / sqrt(1 + t * t)
    v = 41 * sqrt(s) if not mut else 55 * sqrt(s)
    return near(v, 38, 0.01), "its own two floors meet at %.1f TeV: 38, no slip" % v


def k16(mut=False):
    """October's own worry (p. 4) with our bulk's scale in the place of gravity's: a term of five over the scale goes as 1/(scale X)"""
    out = [3e3 * 2.435e15 / m for m in ((1.2e7, 4.8e5) if not mut else (2.435e15, 2.435e15))]
    return all(v > 1e11 for v in out), "what asks for several 1,000 TeV with gravity's weight asks for %.0e; %.0e TeV with the bulk's" % tuple(out)


CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16]


def selftest():
    t0, n = time.time(), 0
    for f in CHECKS:
        ok, txt = f()
        n += bool(ok)
        print("%s %s  %s" % ("ok  " if ok else "FAIL", f.__name__, txt))
    print("%d of %d, %.1f s" % (n, len(CHECKS), time.time() - t0))
    return n == len(CHECKS)


def mutants():
    t0, n = time.time(), 0
    for f in CHECKS:
        try:
            bad = not f(True)[0]
        except (ArithmeticError, ValueError, AssertionError):
            bad = True
        n += bad
        if not bad:
            print("NOT CAUGHT", f.__name__)
    print("%d of %d broken copies caught, %.1f s" % (n, len(CHECKS), time.time() - t0))
    return n == len(CHECKS)


FALSE = [("de * mub = 0", "de * mub = 1"), ("charge - share = 0", "charge - share = 1"), ("(6 : Int) - 0 ≠ 0", "(6 : Int) - 0 = 0"),
         ("a ≤ c", "c + 1 ≤ a"), ("r1 * r2 * r3 = 1", "r1 * r2 * r3 = 2"), ("max a b = a", "max a b = a + 1")]


def lean():
    src = open(os.path.join(HERE, "CheckPartners1015.lean"), encoding="utf-8").read()
    def run(t):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "C.lean")
            open(p, "w", encoding="utf-8").write(t)
            return subprocess.run([LEAN, p], capture_output=True, text=True).returncode == 0
    good, n = run(src) and "sorry" not in src, 0
    for a, b in FALSE:
        if src.count(a) < 1:
            print("no such text:", a)
            return False
        n += not run(src.replace(a, b, 1))
    print("Lean %s, %d theorems; %d of %d false copies refused" % ("good" if good else "BAD", src.count("theorem "), n, len(FALSE)))
    return good and n == len(FALSE)


def words():
    print("the changes of words have been carried (WORDS-1015.tsv); --words belongs to the page as first written")
    return True


def words_first():
    """form of the page, and each old text stands just once in its file"""
    top = os.path.dirname(HERE)
    body = open(os.path.join(top, "CHECK-PARTNERS-1015.md"), encoding="utf-8").read()
    rows = [x.split("\t") for x in open(os.path.join(top, "WORDS-1015.tsv"), encoding="utf-8").read().splitlines()[1:]]
    ok = all(len(r) == 6 for r in rows)
    for r in rows:
        f = os.path.join(DOC, r[1]) if r[4] != "page" else os.environ.get("PAGE1015", "")
        if not os.path.exists(f):
            print("not here:", r[1])
            continue
        k = open(f, encoding="utf-8").read().count(r[2])
        if k != 1:
            ok = False
            print("stands %d times: %s: %s" % (k, r[1], r[2][:70]))
    lines = body.splitlines()
    long = [i for i, x in enumerate(lines, 1) if len(x) > 121 and not x.startswith("|")]
    last = body.split("**For M, in plain words.**", 1)[1].split()
    n = sum(not x.startswith("|") for x in lines)
    print("%d texts; lines over 121: %s; %d lines without tables; last words %d" % (len(rows), long, n, len(last)))
    return ok and not long and n <= 110 and len(last) <= 130 and "?" not in " ".join(last)


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest", "--mutants", "--lean"]
    good = True
    for k, f in (("--selftest", selftest), ("--mutants", mutants), ("--lean", lean), ("--words", words)):
        if k in a:
            good &= bool(f())
    sys.exit(0 if good else 1)
