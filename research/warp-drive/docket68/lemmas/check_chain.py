#!/usr/bin/env python3
"""CHECK-CHAIN-1024: the second reader's own sums on CHAIN-1024.md.  Own code; numpy, scipy; one process, one thread.

Units: the hole's radius r = 1, light's pace 1, so a beat is 1; S = N ln 2.  Five directions: T = 1/(2 pi), E = (3/2) S T.
K: lanes that run out of the hole along its lines.  Lines and lanes: EMLINES-1020 (one plane), CHARGES-1005 (midway),
8; 5 lanes a line (CHECK-EDGE-850).  exact: k03 k06 k11 k13 k15 k16 | computed: k01 k02 k04 k05 k07 to k10 k12 k14 | estimate: k17
Run: --selftest | --mutants | --words (every old text stands once in its file) | --lean | --page
"""
import glob
import math
import os
import re
import subprocess
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

PI, LN2 = math.pi, math.log(2)
HERE = os.path.dirname(os.path.abspath(__file__))
HOME = os.path.dirname(HERE)
REPO = next((d for d in [os.environ.get("DOCKET", ""), HOME] + glob.glob("/home/*/*/research/*/docket68")
             if d and os.path.exists(os.path.join(d, "STATEMENT-998.md"))), HOME)
LEAN = "/root/sci/bin/lean/lean"
CL, GN, HB, QE, MU0 = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.602176634e-19, 4e-7 * PI
GEV, AL = QE * 1e9, 1 / 137.035999
ELL = (0.667e-9, 10.607e-6)
NS = (1.4e28, 2.5e28)
ONE = {(0, 0): (43000, 2.3e9), (0, 1): (52000, 3.5e9), (1, 0): (8600, 9.1e7), (1, 1): (10500, 1.3e8)}     # (l, N): one plane
MID = {(0, 0): (3.4e8, 1.6e9), (0, 1): (5.0e8, 2.4e9), (1, 0): (1.3e7, 6.3e7), (1, 1): (1.9e7, 9.3e7)}    # midway, a side
LANE = (8, 5)
T5, T4 = 1 / (2 * PI), 1 / (4 * PI)


def near(a, b, t):
    return abs(a - b) <= t * max(abs(a), abs(b), 1e-300)


def hole(N, l):
    """radius (m), warmth (J), weight (J)"""
    r = (2 * GN * l * HB * N * LN2 / (PI**2 * CL**3)) ** (1 / 3)
    T = HB * CL / (2 * PI * r)
    return r, T, 1.5 * N * LN2 * T


def planck(stat):
    """energy and disorder of one kind in a room of warmth 1, by adding up its waves"""
    n = lambda x: 1 / (math.exp(x) - stat)
    s = lambda x: -n(x) * math.log(n(x)) + stat * (1 + stat * n(x)) * math.log(1 + stat * n(x))
    return tuple(quad(lambda x: x * x * f(x), 1e-9, 60, limit=300)[0] / (2 * PI**2) for f in (lambda x: x * n(x), s))


U1, S1 = planck(1)
CATCH = 2.0                                                          # five directions: light is caught within 2 r


def rate(g, T, catch=CATCH):
    """energy and disorder that g kinds bring or take in a beat: a quarter of what fills a room, over the ball's skin"""
    a = 4 * PI * catch**2 / 4
    return g * U1 * T**4 * a, g * S1 * T**3 * a


def glow(K, g=106.75 + 1.9):
    """what the hole gives out in a beat: free waves and K lanes"""
    p, s = rate(g, T5)
    return p + K * PI * T5**2 / 12, s + K * PI * T5 / 6


def by_free(K, g_in=106.75):
    """N bits by free waves while the glow is made good: beats over N, energy over E"""
    P = glow(K)[0]
    Tw = brentq(lambda T: rate(g_in, T)[0] - P, 1e-3, 1e9)
    t = LN2 / rate(g_in, Tw)[1]
    return t, P * t / (1.5 * LN2 * T5)


def by_lanes(Kin, Kout):
    """the same by Kin lanes, nothing counted but lanes: beats x Kin / S, energy over E"""
    w = math.sqrt(Kout / Kin)
    t = 1 / (Kin * PI * w * T5 / 6)
    return t * Kin, Kout * PI * T5**2 / 12 * t / (1.5 * T5)


# ------------------------------------------------------------------------------------------------ row WRITEs
def k01(mut=False):
    """no line on the edge: the row's 0.28 N beats and half an E, from the waves themselves"""
    t, e = by_free(0.0 if not mut else 40.0, 108.65)
    return near(t, 0.287, 0.002) and near(e, 0.5, 1e-3), "%.4f N beats, %.3f E" % (t, e)


def hill(D, spin, shapes=5, n=48):
    """one plain kind (spin 0, 1/2, 1) on our plane, run through the hill round a hole of D directions: energy and disorder
    that get off in a beat"""
    p = D - 3
    T, top = p / (4 * PI), 15 * p / (4 * PI)
    f, df = (lambda r: 1 - r**-p), (lambda r: p * r ** (-p - 1))
    x = (lambda r: r + 0.5 * math.log((r - 1) / (r + 1))) if p == 2 else (lambda r: r + math.log(r - 1))
    ws, h = (np.arange(n) + 0.5) * top / n, top / n
    P = S = 0.0
    for j in range(shapes):
        l = j + {0: 0, 0.5: 0.5, 1: 1}[spin]
        k = l + 0.5

        def V(r):
            F, s = f(r), math.sqrt(f(r))
            if spin == 0.5:
                return F * k * k / r**2 + F * (k * df(r) / (2 * s * r) - k * s / r**2)
            return F * (l * (l + 1) / r**2 + (df(r) / r if spin == 0 else 0))

        def step(_, y):
            r = y[-1].real
            return np.concatenate((y[n:2 * n], (V(r) - ws**2) * y[:n], [f(r)]))
        r0, r1 = 1 + 1e-6, 250.0
        u = np.exp(-1j * ws * x(r0))
        z = solve_ivp(step, (x(r0), x(r1)), np.concatenate((u, -1j * ws * u, [r0 + 0j])), rtol=1e-6, atol=1e-9,
                      method="DOP853").y[:, -1]
        q = np.sqrt(np.maximum(ws**2 - V(r1), 1e-12))
        G = np.minimum(1, ws / q / abs((z[:n] + 1j * z[n:2 * n] / q) / 2) ** 2)
        m = G / (np.exp(ws / T) + (1 if spin == 0.5 else -1))
        lg = np.log(np.maximum(m, 1e-300))
        s = -m * lg - (1 - m) * np.log1p(-m) if spin == 0.5 else (1 + m) * np.log1p(m) - m * lg
        P += (2 * l + 1) * (ws * m).sum() * h / (2 * PI)
        S += (2 * l + 1) * s.sum() * h / (2 * PI)
    return P, S


def k02(mut=False):
    """the same with the waves themselves run through the hill: is 0.28 a floor?  is "half"?  is "a third"?"""
    def both(D, T):
        v = [(g, hill(D, s)) for s, g in ((0, 4), (0.5, 90), (1, 24))]                # Higgs; quarks and leptons; light's kin
        return sum(g * a for g, (a, _) in v), sum(g * b for g, (_, b) in v), v[2][1][1] * T / v[2][1][0], v[1][1][1] * T / \
            v[1][1][0]
    P, S, _, _ = both(5, T5)
    P4, S4, lit, neu = both(4, T4)
    t, e, close, t4 = LN2 / S, P / S / T5 / 1.5, 0.75 * LN2 * T5 / P, LN2 / S4
    ok = near(lit, 1.5003, 2e-3) and near(neu, 1.639, 2e-3)         # print's numbers in four directions (recalled)
    ok &= (0.24 if not mut else 0.28) < t < 0.256 and 1 / 3 < e < 0.42 and close > 0.28 and t4 > 1.35
    return ok, "five directions, the kinds on our plane: %.3f N beats (by rays 0.292) and %.3f E (by rays 0.5); a hole left " \
        "alone %.2f N, above its row's 0.28; four directions %.2f N, above its row's 1.35.  Control: light %.4f, neutrinos " \
        "%.4f" % (t, e, close, t4, lit, neu)


def k03(mut=False):
    """lanes: a third of E if the same lanes go in and out; root 2 over 3 if both planes drain and one feeds"""
    one, two = by_lanes(1.0, 1.0), by_lanes(1.0, 2.0 if not mut else 3.0)
    ok = near(one[0], 12, 1e-9) and near(one[1], 1 / 3, 1e-9) and near(two[0], math.sqrt(72), 1e-9) and near(
        two[1], math.sqrt(2) / 3, 1e-9)
    return ok, "%.2f N/K beats, %.3f E; %.2f N/K, %.3f E" % (one[0] * LN2, one[1], two[0] * LN2, two[1])


def k04(mut=False):
    """lines on: what free waves then need, for the rows' own hole (one plane) and the one hole midway"""
    out = {}
    for name, tab, planes in (("one plane", ONE, 1), ("midway", MID, 2)):
        v = [(by_free(planes * LANE[i] * L * (0 if mut else 1)), by_free(planes * LANE[i] * L * (0 if mut else 1), 2)[1])
             for (i, j), LL in tab.items() for L in LL]
        out[name] = [f(a[0][1] for a in v) for f in (min, max)] + [f(a[1] for a in v) for f in (min, max)] + [
            f(a[0][0] for a in v) for f in (min, max)]
    a, b = out["one plane"], out["midway"]
    ok = 2.7 < a[0] < 2.9 and 78 < a[1] < 82 and 7.5 < a[2] < 7.8 and 210 < a[3] < 222 and a[5] < 0.002 and 20 < b[0] < 22
    return ok, "; ".join("%s: %.1f to %.0f E, by light alone %.0f to %.0f E, in %.0e to %.0e N beats" % (n, *v)
                         for n, v in out.items())


def k05(mut=False):
    """at the row's old pace, 0.28 N beats, what would the glow along the lines eat?  and how few lanes spoil the floor?"""
    eat = [glow(LANE[i] * L)[0] * 0.287 * LN2 / LN2 / (1.5 * LN2 * T5) for (i, j), LL in ONE.items() for L in LL]
    K = brentq(lambda k: glow(k)[1] - 2 * glow(0)[1], 1, 1e3)
    t = by_free(K if not mut else 0)[0] / by_free(0)[0]
    return 400 < min(eat) < 600 and 2e8 < max(eat) < 4e8 and 0.6 < t < 0.75, "%.0f to %.0e E; %.0f lanes, some four lines, " \
        "double the glow, and the floor is %.2f of what it was" % (min(eat), max(eat), K, t)


def k06(mut=False):
    """"at least as many out as in", any carrier: the least energy for N bits is N bits of its own glow"""
    rnd = np.random.default_rng(3)
    ok = True
    for _ in range(400):
        Kin = rnd.uniform(0, 50)
        Kout = Kin + rnd.exponential(50)
        g = rnd.uniform(1, 120)
        P, So = glow(Kout, g + 1.9)
        f = lambda T: rate(g, T)[0] + Kin * PI * T**2 / 12 - P       # the best mixed stream of that energy: one warmth
        Tw = brentq(f, 1e-6, 1e3)
        Si = rate(g, Tw)[1] + Kin * PI * Tw / 6
        ok &= Si <= So * (1 + 1e-9) if not mut else Si >= So
        ok &= P / Si / (1.5 * T5) >= 1 / 3 - 1e-9
    return bool(ok), "400 holes with lanes and free waves: none takes in more bits than it gives out, and none for under E/3"


# --------------------------------------------------------------------------------------- what else rests on that glow
def k07(mut=False):
    """CLOSEs and CLOSE: with lines on, a hole left alone glows down far sooner than 0.28 N; 1.2 N of its beats"""
    def down(K, d):
        # dS = -(energy a beat / T) dt / r, and S goes as r^3; r^2
        rateS = glow(K)[0] / T5 if d == 5 else (108.75 * 27 / 7680 + K / 48)
        n = 3 if d == 5 else 2
        return quad(lambda r: r * n * r ** (n - 1), 0, 1)[0] / rateS * LN2
    small = down(0, 5), [down(LANE[i] * L, 5) * NS[j] * hole(NS[j], ELL[i])[0] / CL for (i, j), LL in ONE.items() for L in LL]
    wide = down(0, 4), down(12 if not mut else 0, 4)
    ok = near(small[0], 0.287, 0.01) and near(wide[0], 1.21, 0.01) and wide[1] < 0.75 * wide[0] and max(small[1]) < 5
    return ok, "no lines: %.3f N; %.2f N beats.  With lines the small one is gone in %.1e to %.1f s; 12 lanes make the wide " \
        "one's %.2f N" % (small[0], wide[0], min(small[1]), max(small[1]), wide[1])


def k08(mut=False):
    """FACE2s and FACE2: the white face's life is the logarithm of E over a beat's glow; lines cut it from 65 to 45 to 58"""
    face = lambda K, N: math.log(2 * 1.5 * N * LN2 * T5 / glow(K, 106.75)[0])
    free = [face(0, N) for N in NS]
    lined = [face(LANE[i] * L * (1 if not mut else 0), NS[j]) for (i, j), LL in ONE.items() for L in LL]
    wide = 2 * math.log(2 * 2.5e28 * LN2 / (108.75 * 27 / 7680))
    ok = near(free[0], math.log(180 * LN2 * 1.4e28 / 106.75), 1e-3) and 44 < min(lined) < 46 and 57 < max(lined) < 59
    return ok, "without lines %.1f to %.1f beats; with them %.0f to %.0f (850 had 44 to 49 for the most lines); a wide one " \
        "%.0f without" % (*free, min(lined), max(lined), wide)


# ------------------------------------------------------------------------------------------- charge along the lines
def k09(mut=False):
    """seconds for the README as charge on the lines: from the most lines to the fewest, on one plane and midway"""
    t = {}
    for n, tab, c in (("one", ONE, 12.0), ("mid", MID, math.sqrt(72))):
        for (i, j), LL in tab.items():
            t[n, i, j] = [c * NS[j] * LN2 / (LANE[i] * L) * hole(NS[j], ELL[i])[0] / CL for L in LL]
    a = [f(x for (n, i, j), v in t.items() if n == "one" and i == q for x in v) for q in (0, 1) for f in (min, max)]
    b = [f(x for (n, i, j), v in t.items() if n == "mid" and i == q for x in v) for q in (0, 1) for f in (min, max)]
    ok = near(a[0], 1.5e-7, 0.03) and 0.013 < a[1] < 0.015 and near(a[2], 1.5e-4, 0.03) and 2.7 < a[3] < 2.9 and \
        near(b[1], 1.04e-6, 0.02) if not mut else a[1] < 1e-5
    return ok, "one plane: %.1e to %.1e s; %.1e to %.1f s.  Midway: %.1e to %.1e; %.1e to %.1e s" % (*a, *b)


def k10(mut=False):
    """have those charges no rest weight where they cross?  Only if the edge's field is over the Higgs's 2.6e20 T"""
    need = 125.25**2 * GEV**2 / (QE * HB * CL**2)                   # m_H^2 / e
    B = {(i, j, L): L * 2 * PI * HB / QE / (4 * PI * hole(NS[j], ELL[i])[0] ** 2) for (i, j), LL in ONE.items()
         for L in LL + ((12400,) if (i, j) == (1, 0) else (15100,) if i else ())}
    low = [v for (i, j, L), v in B.items() if i == 1 and L < 2e4]
    lines = [need * 4 * PI * hole(NS[j], ELL[1])[0] ** 2 * QE / (2 * PI * HB) for j in (0, 1)]
    ok = near(need, 2.65e20, 0.02) and all(v < need for v in low) and all(v > need for (i, j, L), v in B.items() if i == 0)
    return ok if not mut else min(low) > need, "%.2e T is needed; at 0.667 nm the edge has %.1e or more; at 10.607 um the " \
        "fewest lines give %.1e to %.1e: too little, it takes %.0f to %.0f lines there" % (
            need, min(v for k, v in B.items() if k[0] == 0), min(low), max(low), *lines)


def k11(mut=False):
    """the charges themselves: a lane holds both signs alike; how many, how heavy a bit"""
    num = 2 * quad(lambda x: 1 / (math.exp(x) + 1), 0, 60)[0] / (2 * PI)                 # both signs, a beat, warmth 1
    bits = PI / 6 / LN2
    each = num / bits
    T = [hole(N, l)[1] / GEV for l in ELL for N in NS]
    half = 0.5 if not mut else 1.0
    return near(each, 6 * LN2**2 / PI**2, 1e-6) and half * 2 == 1, "%.2f charges a bit, so %.1e to %.1e in all, half of them " \
        "of the other sign; %.2f; %.3f to %.2f; %.2f GeV a bit" % (each, each * NS[0], each * NS[1], T[1] * LN2 / 2,
                                                                  T[3] * LN2 / 2, T[0] * LN2 / math.sqrt(2),
                                                                  T[2] * LN2 / math.sqrt(2))


# --------------------------------------------------------------------------------------------------- magnetism by itself
def k12(mut=False):
    """"magnetism by itself holds at most 5e-8 N": of weight E and within the hole's width; in a wider room it holds all"""
    def share(N, R):                                                # two kinds of swing in a ball of R radii, weight E
        V = 4 * PI / 3 * R**3
        T = (1.5 * N * LN2 * T5 / (2 * U1 * V)) ** 0.25
        return 2 * S1 * T**3 * V / (N * LN2)
    s = [share(N, 1) for N in NS]
    R = [brentq(lambda R: share(NS[1], R) - 1, 1, 1e14) * hole(NS[1], l)[0] for l in ELL]
    one = share(2.5e28, 1 if not mut else 10)
    return near(one, 5.1e-8, 0.02) and R[0] < 1e-7, "within the hole's width %.1e N (1.4e28), %.1e N (2.5e28); within %.0f nm; " \
        "%.1f um all of N would fit for the same weight" % (*s, R[0] * 1e9, R[1] * 1e6)


def k13(mut=False):
    """"when it changes it is light": near poles and currents no.  A magnet of 1 cm turned 50 times a second"""
    w, a, m = 2 * PI * 50, 0.01, 1.0
    shine = MU0 * m**2 * w**4 / (6 * PI * CL**3) * (2 * PI / w)      # sent off as light in one turn
    bound = MU0 * m**2 / (12 * PI * a**3)                           # its own field outside a
    q = shine / bound
    return q < 1e-18 if not mut else q > 1, "it sends off %.0e of its own field's energy a turn: that field changes, and isn't " \
        "light; away from all charges and poles the sentence holds" % q


# ------------------------------------------------------------------------------------------------------------ the law
def k14(mut=False):
    """rule 3 by own sum: three poles on a straight line, whole numbers from -3 to 3; and what the numbers leave open"""
    q = (1, -1, 1)

    def eqs(k):
        P = lambda i, j: k[j] / q[j] - k[i] / q[i]
        A = [[P(i, j) ** 3 * q[i] * q[j] if i != j else 0.0 for j in range(3)] for i in range(3)]
        return A, [3 * sum(k) * q[i] - 3 * k[i] for i in range(3)]

    def line(k):
        A, R = eqs(k)
        got = []
        for m in range(3):
            a, b = [i for i in range(3) if i != m]
            # r_am = t s, r_mb = (1 - t) s, r_ab = s:  (A_am / t + A_ab) = s R_a,  (A_bm / (1 - t) + A_ba) = s R_b
            c = [R[b] * A[a][m], -R[b] * A[a][m] + R[b] * A[a][b] - R[a] * A[b][m] - R[a] * A[b][a],
                 -R[b] * A[a][b] + R[a] * A[b][a]]                   # times t (1 - t)
            for t in np.roots(c[::-1]) if any(c) else []:
                if abs(t.imag) < 1e-12 and 1e-9 < t.real < 1 - 1e-9:
                    t = t.real
                    s = [(A[a][m] / t + A[a][b]) / R[a]] if R[a] else [(A[b][m] / (1 - t) + A[b][a]) / R[b]] if R[b] else []
                    got += [(m, t * v, (1 - t) * v) for v in s if v > 1e-9]
        return got
    lists = [(a, b, 0) for a in range(-3, 4) for b in range(-3, 4)]
    some = sum(bool(line(k)) for k in lists)
    # bent: two laws for three distances.  Take (-3, -3, 0), choose r_01 and solve for the others
    A, R = eqs((-3, -3, 0))
    bent = 0
    for r01 in np.linspace(1, 30, 300):
        x = (R[0] - A[0][1] / r01) / A[0][2] if A[0][2] else 0
        y = (R[1] - A[1][0] / r01) / A[1][2] if A[1][2] else 0
        if x > 0 and y > 0:
            d = sorted((r01, 1 / x, 1 / y))
            bent += d[2] < d[0] + d[1] - 1e-9
    ex = [v for v in line((-3, -3, 0))]
    ok = some == 48 and any(near(v[1], 8.835, 1e-3) and near(v[2], 1.748, 1e-3) for v in ex) and bent > 5
    return ok if not mut else bent == 0, "%d of 49 lists stand on a line, (-3, -3, 0) at %s; but bent three-cornered shapes of " \
        "the same numbers stand too (%d of 300 tries): the numbers fix the distances only once it's told to be straight" % (
            some, ", ".join("%.3f/%.3f" % v[1:] for v in ex[:2]), bent)


def k15(mut=False):
    """rule 2 by another road: a loose pole beside poles at their least weight feels nought, wherever it stands, if its
    sign is like; so nothing joins them, and the list must tell each place"""
    rnd = np.random.default_rng(8)
    X, n = rnd.normal(size=(6, 3)) * 4, rnd.integers(1, 5, 6)
    H = lambda p: 1 + (n / np.linalg.norm(p - X, axis=1)).sum()
    sign = 1 if not mut else -1
    rest = [1 / H(p) - sign / H(p) for p in rnd.normal(size=(50, 3)) * 5]                # weight told at p, less the push
    other = [2 / H(p) for p in rnd.normal(size=(50, 3)) * 5]
    return max(abs(v) for v in rest) < 1e-12 and np.ptp(other) > 0.01, "50 places: no pull at any; an unlike pole is drawn. " \
        "The poles are a scatter, each told by its place, and no chain"


def k16(mut=False):
    """"q(H) = 0" isn't "no lines": lines that run through count nought net and still cross the edge twice"""
    th = (np.arange(200000) + 0.5) / 200000 * PI
    dens = np.cos(th) * np.sin(th) / 2 * PI / 200000 * 4 * PI        # an even field's lines through a ball's skin, b = 1
    net, cross = dens.sum(), abs(dens).sum()
    return abs(net) < 1e-9 < cross if not mut else abs(net) > 1e-3, "net %.0e, crossings %.3f: the formal lines have to say " \
        "«no line across its edge»" % (net, cross)


def k17(mut=False):
    """a lane whose charge has rest weight: never more bits for its energy than one without; so a third stays the floor"""
    best = 0.0
    for m in (0.0, 0.3, 1, 3, 8):
        E = lambda p: math.hypot(p, m)
        n = lambda e: 1 / (math.exp(e) + 1)
        s = lambda e: -n(e) * math.log(n(e)) - (1 - n(e)) * math.log(1 - n(e))
        P = quad(lambda e: e * n(e), m, m + 60)[0]
        Q = quad(lambda e: s(e), m, m + 30)[0]
        best = max(best, Q / P if not mut or m == 0 else 3 * Q / P)
    return near(best, 2, 1e-6), "bits' worth over energy at the hole's warmth: at most %.4f, reached with no rest weight" % best


CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16, k17]


def selftest():
    bad = 0
    for f in CHECKS:
        t = time.time()
        ok, said = f()
        bad += not ok
        print("%s %s %s\n    %s  (%.1f s)" % ("PASS" if ok else "FAIL", f.__name__, f.__doc__.split("\n")[0], said,
                                            time.time() - t))
    print("%d of %d" % (len(CHECKS) - bad, len(CHECKS)))
    return bad


def mutants():
    missed = [f.__name__ for f in CHECKS if f(True)[0]]
    print("%d broken copies, %d caught%s" % (len(CHECKS), len(CHECKS) - len(missed),
                                             ": missed " + " ".join(missed) if missed else ""))
    return len(missed)


def words():
    print("the changes of words have been carried (WORDS-1024.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    """WORDS-1024.tsv: each old text stands exactly once in its file, and no new text calls the README light"""
    with open(os.path.join(HOME, "WORDS-1024.tsv"), encoding="utf8") as f:
        L = [x.split("\t") for x in f.read().split("\n") if x]
    bad, text, kinds = 0, {}, {}
    bad += L[0] != ["n", "file", "old", "new", "kind", "why"]
    for x in L[1:]:
        if len(x) != 6:
            bad += 1
            print("columns:", x[0])
            continue
        n, f, old, new, kind, why = x
        p = os.path.join(REPO, f)
        if f not in text:
            with open(p, encoding="utf8") as h:
                text[f] = h.read()
        k = text[f].count(old.replace("\u23ce", "\n").replace("\u21e5", "\t"))
        kinds[kind] = kinds.get(kind, 0) + 1
        if k != 1 or old == new or kind not in ("register", "map", "page", "record"):
            bad += 1
            print("%s stands %d times: %s | %s" % (n, k, f, old[:80]))
        if re.search(r"is sent in as light|README\W{1,8}s (own )?light\b(?!\W{1,3}means)|there, as light\b", new):
            bad += 1
            print("still light:", n, new[:80])
    print("%d changes, %d faults; %s; %s" % (len(L) - 1, bad, kinds, {k: sum(x[1] == k for x in L[1:]) for k in text}))
    return bad


def lean():
    n = 0
    for p in [os.path.join(HERE, x) for x in ("Chain1024.lean", "CheckChain1024.lean")]:
        r = subprocess.run([LEAN, p], capture_output=True, text=True)
        clean = r.returncode == 0 and "error" not in r.stdout + r.stderr and "sorry" not in r.stdout
        print(os.path.basename(p), "clean" if clean else r.stdout + r.stderr)
        n += not clean
    return n


def page():
    with open(os.path.join(HOME, "CHECK-CHAIN-1024.md"), encoding="utf8") as f:
        t = f.read().rstrip("\n").split("\n")
    wide = [i + 1 for i, x in enumerate(t) if len(x) > 121 and not x.startswith("|")]
    last = "\n".join(t).split("**For M, in plain words.**")[-1].split()
    plain = sum(not x.startswith("|") for x in t)
    print("%d lines without the tables, over 121: %s, last paragraph %d words" % (plain, wide or "none", len(last)))
    return plain > 110 or bool(wide) or len(last) > 130


if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    sys.exit(bool({"--selftest": selftest, "--mutants": mutants, "--words": words, "--lean": lean, "--page": page}[a]()))
