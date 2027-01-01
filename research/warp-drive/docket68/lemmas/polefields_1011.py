#!/usr/bin/env python3
"""POLEFIELDS-1011: is a magnetic charge two or more of the bulk's fields acting together (item 1011)?  Own code; numpy,
scipy.  Page: POLEFIELDS-1011.md.

Words: pointer, a field whose parts point somewhere at each place; turning, a light-like field that turns such parts into
one another; carrier, a turning that has charge itself; step, one line h/e; K = 1/g^2 of the lines' light; H = 2 pi x lines
on an area; b, how dense the lines are, a volume with lines weighs (1 + b^2/2) s.
exact:    p01, p02, p04, p05, p06, p14, p16 (but its weight), p17 (but its weight), p18, p20
computed: p03, p07, p08's strengths, p10, p15, p19      estimate: p08's weights, p09, p11, p12, p13, p21
READ:     f at stiff 1.787 (hep-th/0609055, p. 17); W_R over 5.0 TeV (2112.03949, abstract); quark-lepton carriers over
          38 TeV (1210.3697, eq. 17); from the record 32,100; 260 TeV, K 7.17; 7.59, root H 683; 5.34 TeV (CHARGES-1005)
Run: --selftest, --mutants, --lean (PoleFields1011.lean and its false copies), --words; no argument: the first three.
"""
import csv
import math
import os
import re
import subprocess
import sys
import tempfile
import time
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations, product

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad, solve_bvp
from scipy.optimize import brentq
from scipy.special import ive, zeta

PI = math.pi
CL, GN, HB, QE = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.602176634e-19
AL = 1 / 137.035999
LP = math.sqrt(HB * GN / CL**3)
TEV = QE * 1e12
HC = HB * CL / TEV                                                  # m TeV
EP = math.sqrt(HB * CL**5 / GN) / TEV                               # TeV
ELL = (0.667e-9, 10.607e-6)
SIZE = (8.5e-18, 2.1e-16)
PUSH = [3 * CL**4 / (8 * PI * GN * e * e) for e in ELL]             # s, half a lone plane's push, J/m^3
S4 = [s / TEV * HC**3 for s in PUSH]                                # TeV^4
NEED = (84.0, 81.0)                                                 # what a write asks for (CHARGES-1005)
MZ, MW, SIN2, A3 = 0.09119, 0.08038, 0.23122, 0.1180
FLOOR_R, FLOOR_X = 5.0, 38.0                                        # TeV, READ
HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.environ.get("DOCKET", os.path.dirname(HERE))               # where the pages are; --words needs it
LEAN = "/root/sci/bin/lean/lean"


def near(a, b, t):
    return abs(a - b) <= t * max(abs(a), abs(b), 1e-300)


def j2(v, f="%.3g"):
    return "; ".join(f % x for x in v)


# ------------------------------------------------------------------------------------------------- the number on a skin
GAUSS = np.polynomial.legendre.leggauss(48)


def skin_number(field):
    """how often three parts point every way round a skin in three directions; field: points (3, n) -> parts (3, n)"""
    z, w = GAUSS
    ph = (np.arange(96) + 0.5) * 2 * PI / 96
    Z, F = np.meshgrid(z, ph, indexing="ij")
    W = np.repeat(w[:, None], 96, 1).ravel() * 2 * PI / 96
    s = np.sqrt(1 - Z**2)
    x = np.stack([s * np.cos(F), s * np.sin(F), Z]).reshape(3, -1)
    th = np.stack([Z * np.cos(F), Z * np.sin(F), -s]).reshape(3, -1)
    fi = np.stack([-np.sin(F), np.cos(F), 0 * F]).reshape(3, -1)
    e = 1e-5
    d = lambda v: (field(x + e * v) - field(x - e * v)) / (2 * e)
    n, a, b = field(x), d(th), d(fi)
    dens = np.einsum("in,in->n", n, np.cross(a.T, b.T).T) / (n**2).sum(0) ** 1.5
    return float((dens * W).sum() / (4 * PI))


def p01(mut=False):
    """three parts that point outward on a skin in three directions carry a whole number, and with it two steps of lines"""
    rng = np.random.default_rng(11)
    worst, signs = 0, []
    for _ in range(12):
        M = rng.normal(size=(3, 3))
        while abs(np.linalg.det(M)) < 0.6:
            M = rng.normal(size=(3, 3))
        lo = np.linalg.svd(M)[1][-1]
        B = rng.normal(size=(3, 3)) * 0.2 * lo
        f = lambda x: M @ x + B @ (x[[1, 2, 0]] * x[[2, 0, 1]])     # bent, but never all nought on the skin
        if mut:
            f = lambda x: np.vstack([(M @ x)[:2], 0 * x[:1] + 1e-9])   # two parts only
        k = skin_number(f)
        worst = max(worst, abs(k - np.sign(np.linalg.det(M))))
        signs.append(round(k))
    M = np.diag([1.0, 1, 1])
    one = skin_number(lambda x: M @ x)
    swap = skin_number(lambda x: (M @ x)[[1, 0, 2]])
    turn = skin_number(lambda x: -(M @ x))
    two = skin_number(lambda x: np.diag([-1.0, -1, 1]) @ x)
    ok = worst < 1e-3 and near(one, 1, 1e-6) and near(swap, -1, 1e-6) and near(turn, -1, 1e-6) and near(two, 1, 1e-6)
    return ok, "12 crooked fields: %s, off a whole number by %.0e at most; two parts swapped %+.0f, all three turned %+.0f, two " \
        "turned %+.0f; lines: 4 pi x number over the carrier's charge, two steps if that is one" % (signs, worst, swap, turn, two)


def p02(mut=False):
    """four fields across, three along: seven parts, all the bulk's directions of space; the numbers multiply"""
    rng = np.random.default_rng(2)
    bad = 0
    for _ in range(400):
        A, B = rng.normal(size=(4, 4)), rng.normal(size=(3, 3))
        M = np.zeros((7, 7))
        M[:4, :4], M[4:, 4:], M[4:, :4] = A, B, rng.normal(size=(3, 4))    # the three may lean on the hidden ways
        if mut:
            M[:4, 4:] = 3 * rng.normal(size=(4, 3))
        bad += np.sign(np.linalg.det(M)) != np.sign(np.linalg.det(A)) * np.sign(np.linalg.det(B))
    return bad == 0 and 4 + 3 == 8 - 1, "400 draws, %d fail; 4 + 3 = 7 = 8 less the one time" % bad


def p03(mut=False):
    """what a spot with three parts costs inside R: three sheets R^2; parts that turn alike R; light one of the turnings: finite"""
    r, K, k, h, g = stiff_profile()
    R = np.array([6.0, 12.0, 24.0])
    sheets = 3 * PI * R**2
    bare = 4 * PI * R                                               # (1/2)(2/r^2) v^2 over the ball
    dens = k**2 + (1 - K**2) ** 2 / (2 * r**2) + (K**2 if not mut else 1 + 0 * K)
    inside = np.array([np.trapezoid(np.where(r <= x, dens, 0), r) for x in R])
    slope = lambda v: math.log(v[2] / v[1]) / math.log(2)
    s = [slope(sheets), slope(bare), slope(inside)]
    return near(s[0], 2, 1e-9) and near(s[1], 1, 1e-9) and abs(s[2]) < 0.04, \
        "cost grows as R^%.2f, R^%.2f, R^%.3f" % tuple(s)


def p04(mut=False):
    """a round trip of light shrinks to nothing among three turnings, and can't on a circle of its own"""
    sx, sz = np.array([[0, 1], [1, 0]], complex), np.diag([1.0 + 0j, -1])
    ex = lambda a, m: math.cos(a) * np.eye(2) + 1j * math.sin(a) * m
    t = np.linspace(0, 2 * PI, 361)
    gap = leave = 0.0
    for s in np.linspace(0, 1, 21):
        U = ex(s * PI / 2, sx if not mut else sz)
        L = [U @ ex(x / 2, sz) @ U.conj().T @ ex(x / 2, sz) for x in t]
        gap = max(gap, abs(L[0] - np.eye(2)).max(), abs(L[-1] - np.eye(2)).max())
        leave = max(leave, max(abs(m @ m.conj().T - np.eye(2)).max() for m in L))
        jump = max(abs(a - b).max() for a, b in zip(L, L[1:]))
    end = max(abs(m - np.eye(2)).max() for m in L)
    rng = np.random.default_rng(4)
    wind = []
    for _ in range(200):                                            # bends of a round trip on a circle keep its count
        c = rng.normal(size=5)
        ang = t + sum(c[i] * np.sin((i + 1) * t) for i in range(5))
        z = np.exp(1j * ang)
        wind.append(round(float(np.angle(z[1:] / z[:-1]).sum() / (2 * PI))))
    return gap < 1e-12 and leave < 1e-12 and end < 1e-12 and jump < 0.05 and set(wind) == {1}, \
        "closed at every stage to %.0e, still a turning to %.0e, at the last stage away from rest by %.0e; on a circle 200 " \
        "bends keep the count %s" % (gap, leave, end, sorted(set(wind)))


SETS = {                                                            # light's charge on the plainest row of each part; c: colour
    "known forces": ([("c", "c", "c")], [Q(1, 2), Q(-1, 2)], Q(1, 6)),
    "left-right, with a circle": ([("c", "c", "c")], [Q(1, 2), Q(-1, 2)], [Q(1, 2), Q(-1, 2)], Q(1, 6)),
    "one set of five": ([Q(-1, 3)] * 3 + [Q(1), Q(0)],),
    "four, two, two": ([Q(1, 6)] * 3 + [Q(-1, 2)], [Q(1, 2), Q(-1, 2)], [Q(1, 2), Q(-1, 2)]),
    "three, three, three": ([Q(2, 3), Q(-1, 3), Q(-1, 3)], [Q(2, 3), Q(-1, 3), Q(-1, 3)]),
}
COLOUR = {"one set of five": 3, "four, two, two": 3}


def least_steps(name, sets=SETS):
    """smallest a > 0 for which a x light + lines of colour is a whole round trip of every part that shrinks (None: never)"""
    own = [p for p in sets[name] if isinstance(p, Q) and p != 0]
    if own:
        return None
    rows = [p for p in sets[name] if isinstance(p, list) and not isinstance(p[0], tuple)]
    assert all(sum(p) == 0 for p in rows), name
    for a in range(1, 30):
        ok = True
        for i, p in enumerate(rows):
            n = COLOUR.get(name, 0) if i == 0 else 0
            ok &= all((a * x).denominator == 1 for x in p[n:]) and (a * sum(p[:n], Q(0))).denominator == 1
        if ok:
            return a
    return None


def p05(mut=False):
    """which sets must have magnetic charges, and of how many steps the least is"""
    sets = dict(SETS)
    if mut:
        sets["four, two, two"] = ([Q(1, 3)] * 3 + [Q(-1)], [Q(1), Q(-1)], [Q(1), Q(-1)])
    got = {n: least_steps(n, sets) for n in sets}
    want = {"known forces": None, "left-right, with a circle": None, "one set of five": 1, "four, two, two": 2, "three, three, three": 3}
    return got == want, ", ".join("%s: %s" % (n, v or "none") for n, v in got.items())


FAMILY = Counter({Q(1, 6): 6, Q(-2, 3): 3, Q(1, 3): 3, Q(-1, 2): 2, Q(1): 1})      # hypercharge of a family's left hands


def p06(mut=False):
    """a family's charges: nought in sum, no fit for three turnings, a fit for five with no hand more, for 4-2-2 with one"""
    total = sum(n * y for y, n in FAMILY.items())
    lop = {y: (n, FAMILY.get(-y, 0)) for y, n in FAMILY.items() if n != FAMILY.get(-y, 0)}
    five = [Q(1, 3)] * 3 + [Q(-1, 2)] * 2                           # the row of five; then pairs of its opposites
    ten = [-(a + b) for i, a in enumerate(five) for b in five[i + 1:]]
    four, two = [Q(1, 6)] * 3 + [Q(-1, 2)], [Q(1, 2), Q(-1, 2)]
    left = [x for x in four for _ in two]
    right = [-x + t for x in four for t in two]
    extra = Counter(left + right) - FAMILY
    short = FAMILY - Counter(left + right)
    third = Q(1) / 3                                                # 3 x + (-1) = 0 on the row of four
    thirds = third if not mut else Q(1, 4)
    ok = total == 0 and len(lop) == 5 and Counter(five + ten) == FAMILY and extra == Counter({Q(0): 1}) and not short
    ok &= 3 * thirds - 1 == 0 and FAMILY[Q(1, 6)] * Q(1, 6) != 0
    return ok, "sum %s; up and down unlike for %d of 5 values, so three turnings can't hold it; five and ten give the family as " \
        "it is; 4-2-2 gives it and one more of charge %s, the neutrino's other hand; a quark has %s of a lepton's count" % (
            total, len(lop), list(extra)[0], third)


# ------------------------------------------------------------------------------------------------- how heavy the pole is
@lru_cache(maxsize=None)
def stiff_profile():
    rhs = lambda r, y: np.vstack([y[1], y[0] * (y[0] ** 2 - 1) / r**2 + y[0]])
    e, L = 1e-4, 26.0
    r = np.geomspace(e, L, 500)
    s = solve_bvp(rhs, lambda a, b: np.array([a[0] - 1 - a[1] * e / 2, b[0]]), r, np.vstack([np.exp(-r), -np.exp(-r)]), tol=1e-7, max_nodes=100000)
    return s.x, s.y[0], s.y[1], 1 + 0 * s.x, 0 * s.x


def weight(beta, c=0.5):
    """a pole's weight over 4 pi K x the carrier's, pointer's lump beta times as heavy as the carrier"""
    L, e = 40.0 if beta == 0 else 22.0, 1e-3

    def rhs(r, y):
        K, k, h, g = y
        return np.vstack([k, K * (K * K - 1) / r**2 + K * h * h, g, -2 * g / r + 2 * K * K * h / r**2 + beta**2 / 2 * h * (h * h - 1)])
    last = (lambda b: b[2] - 1 + b[3] * L) if beta == 0 else (lambda b: b[2] - 1)
    r = np.geomspace(e, L, 400)
    K0, h0 = r / np.sinh(r), 1 / np.tanh(r) - 1 / r
    s = solve_bvp(rhs, lambda a, b: np.array([a[0] - 1 - a[1] * e / 2, a[2] - a[3] * e, b[0], last(b)]), r,
                  np.vstack([K0, np.gradient(K0, r), h0, np.gradient(h0, r)]), tol=1e-6, max_nodes=100000)
    r, (K, k, h, g) = s.x, s.y
    d = k**2 + (1 - K * K) ** 2 * c / r**2 + K * K * h * h + r * r * g * g / 2 + beta**2 / 8 * r * r * (h * h - 1) ** 2
    return float(np.trapezoid(d, r)) + 1 / (2 * L) + (L**3 * g[-1] ** 2 / 2 if beta == 0 else 0)


def p07(mut=False):
    """the pole of three parts and three turnings: 1, 1.238, 1.787 times 4 pi K carriers, soft to stiff"""
    c = 0.5 if not mut else 0.25
    soft, mid = weight(0, c), weight(1, c)
    r, K, k, _, _ = stiff_profile()
    stiff = float(np.trapezoid(k**2 + (1 - K * K) ** 2 / (2 * r**2) + K**2, r)) + 1 / (2 * r[-1])
    return near(soft, 1, 2e-3) and near(mid, 1.238, 2e-3) and near(stiff, 1.787, 2e-3), \
        "soft %.4f, as heavy as the carrier %.4f, stiff %.4f (READ 1 and 1.787); field outside one carrier's length alone: 0.5" % (soft, mid, stiff)


CD = math.log(2) - 1 + 12 * (-0.1654211437004509)                   # constants beside the logarithm, spin half
WEYL = [(6, 1 / 6), (3, 2 / 3), (3, 1 / 3), (2, 1 / 2), (1, 1.0)] * 3
BETA = sum(n * y * y for n, y in WEYL) / (24 * PI**2) + 2 * 0.25 / (48 * PI**2)


def strength(h):
    """K of hypercharge's lines at H (TeV^2), one loop, all known kinds"""
    k = 127.95 * (1 - SIN2) / (4 * PI) - BETA * math.log(h / MZ**2)
    return k - sum(n * y * y * (math.log(y) + CD) for n, y in WEYL) / (24 * PI**2)


def at_b(b, s):
    h = b * math.sqrt(s / 7.5)
    for _ in range(40):
        h = b * math.sqrt(s / strength(h))
    return h, strength(h)


HK = [at_b(1, s) for s in S4]
ROOT = [math.sqrt(h) for h, _ in HK]
KB = [k for _, k in HK]


def lightest(i, n, power=2):
    """least weight of a pole of n steps that lets lines of b = 1 last a write (law for points), TeV"""
    h, k = HK[i]
    return math.sqrt(2 * n * k * h * (NEED[i] + PI**2 * n**power * k))


def p08(mut=False):
    """one step over 32,000; 260, two over 70,000; 570, three over 120,000; 990"""
    w = {n: [lightest(i, n, 2 if not mut else 1) for i in (0, 1)] for n in (1, 2, 3)}
    ok = near(KB[0], 7.17, 0.006) and near(KB[1], 7.59, 0.006) and near(ROOT[0], 683, 0.01) and near(ROOT[1], 5.34, 0.01)
    ok &= near(w[1][0], 32100, 0.01) and near(w[1][1], 260, 0.01) and near(w[2][0], 70000, 0.02) and near(w[2][1], 570, 0.02)
    return ok, "K %s, root H %s TeV; %s" % (j2(KB), j2(ROOT), ", ".join("%d: %s" % (n, j2(v, "%.4g")) for n, v in w.items()))


def a3(mu):
    return 1 / (1 / A3 + 7 / (2 * PI) * math.log(mu / MZ))


def p09(mut=False):
    """4-2-2's pole of two steps: what its carriers must weigh, and what today's floors make it weigh"""
    out, now = [], []
    for i in (0, 1):
        need = lightest(i, 2)
        low = 2 * PI * KB[i] * (1 if not mut else 2)                # field outside one carrier's length alone, n = 2
        high = 4 * PI * KB[i] * 1.787
        out.append((max(need / high, ROOT[i]), need / low, need / high))
        k4 = (2 / 3) / (4 * PI * a3(ROOT[i]))
        now.append(2 * PI * ((KB[i] - k4) * FLOOR_R + k4 * FLOOR_X))
    # the upper ends, 1,550 and 12, are this first rule's; the second reader solved 4-2-2's end: 683 to 1,430; 5.3 to 10.9
    ok = near(out[0][1], 1550, 0.03) and near(out[1][1], 12, 0.03) and near(out[0][0], 683, 0.01) and near(out[1][0], 5.34, 0.01) and near(now[1], 380, 0.04)
    return ok, "carriers from %s to %s TeV (stiff would do from %s, but lighter ones grow); by the floors %.1f and %.0f TeV it " \
        "weighs over %.0f TeV; strength of the right-hand weak part %.3f" % (
            j2([v[0] for v in out]), j2([v[1] for v in out]), j2([v[2] for v in out]), FLOOR_R, FLOOR_X, now[1],
            1 / math.sqrt(KB[1] - (2 / 3) / (4 * PI * a3(ROOT[1]))))


def loop_carrier(a, moment=2):
    """what one charged carrier of spin 1 adds to a volume's weight over H^2; a = weight^2/H"""
    def f(x):
        if x < 0.03:
            return (29 / 40 if moment == 2 else 7 / 120) * x * math.exp(-a * x)
        big = 2 * x * sum(math.exp(-(a + 1 - m) * x) for m in (0, moment, -moment)) / (1 - math.exp(-2 * x))
        return (big - (3 + (3.5 if moment == 2 else -0.5) * x * x) * math.exp(-a * x)) / x**3
    return -(quad(f, 0, 0.03)[0] + quad(f, 0.03, 5)[0] + quad(f, 5, 60 / max(a - 1, 0.02), limit=800)[0]) / (16 * PI**2)


def p10(mut=False):
    """such carriers leave light plain: lines at b = 1 weigh under 2 in 1,000 less, down to where carriers grow"""
    m = (1.02, 1.25, 2, 2.25)
    v = [[2 * loop_carrier(x * x, 2 if not mut else 0) / k for x in m] for k in KB]
    ok = all(-0.002 < y < 0 for r in v for y in r) and v[1][0] < -0.0015
    return ok, "carrier at 1.02, 1.25, 2, 2.25 root H: %s; lowest wave's weight squared is m^2 - H, so under root H it grows" % j2(v[1], "%.1e")


def p11(mut=False):
    """the pointer's own lump has no charge and is tied to light by the carriers: how heavy it must be for light to stay plain"""
    out = []
    for i, tie in ((0, 1100.0), (1, 8.9)):
        reach = 8 * PI**2 * KB[i] ** 1.5 / (7 if not mut else 0.07)  # scale of the tie over the carrier's weight
        out.append((tie**2 / (reach * ROOT[i] ** 2), tie**2 / (reach * ROOT[i]), reach))
    ok = near(out[0][0], 0.0120, 0.03) and near(out[1][0], 0.0120, 0.03) and out[1][1] < 0.07
    return ok, "over %s of the carriers' weight, %s TeV at the lightest carriers (tie's scale %s carriers)" % (
        j2([v[0] for v in out], "%.4f"), j2([v[1] for v in out]), j2([v[2] for v in out], "%.0f"))


def p12(mut=False):
    """light made of gravity and a closed hidden way: its strength, the way it asks for, its pole"""
    al = [4 * (LP / e) ** 2 for e in ELL]
    ring = 2 * LP / math.sqrt(AL if not mut else AL**2)
    pole = EP / (4 * math.sqrt(AL))
    return near(ring, 23.4 * LP, 0.01) and near(pole, 3.57e16, 0.01) and max(al) < 1e-50, \
        "a way as long as l gives strength %s; 1/137 asks for a ring %.1f Planck lengths in radius, %.1e m; its pole %.2e TeV" % (
            j2(al, "%.0e"), ring / LP, ring, pole)


def p13(mut=False):
    """the pointer as the hidden part of the light-like field itself: the closed or bounded way must be this short"""
    way = [PI * HC / m * (1 if not mut else 1e6) for m in ROOT]
    return near(way[0], 9.1e-22, 0.02) and near(way[1], 1.16e-19, 0.02) and way[1] < SIZE[1] / 1000, \
        "under %s m; l is %s m" % (j2(way, "%.1e"), j2(ELL, "%.1e"))


def p14(mut=False):
    """six copies that trade places: into which sorts they fall, and that no three parts are among them"""
    G = []
    for p in permutations(range(3)):
        for f in (0, 1):
            fix = sum(1 for w in range(3) for s in (0, 1) if p[w] == w and (s + f) % 2 == s)
            odd = sum(1 for i in range(3) for j in range(i) if p[j] > p[i]) % 2
            fixed = sum(1 for w in range(3) if p[w] == w)
            G.append((fix, odd, fixed, f))
    chars = {}
    for name, c in (("1", lambda o, x: 1), ("1'", lambda o, x: -1 if o else 1), ("2", lambda o, x: x - 1)):
        for e in (1, -1):
            chars[name + ("+" if e > 0 else "-")] = [c(o, x) * (e if f else 1) for _, o, x, f in G]
    mult = {k: sum(a * g[0] for a, g in zip(v, G)) / len(G) for k, v in chars.items()}
    sizes = [int(k[0]) for k, n in mult.items() for _ in range(round(n))]
    th = np.linspace(0, 2 * PI, 400)
    pat = np.array([np.cos(th + 2 * PI * k / 6) for k in range(6)])
    parts = np.linalg.matrix_rank(pat, tol=1e-9)
    return sum(sizes) == 6 and max(sizes) < (3 if not mut else 2) and parts == 2 and sum(s * s for s in (1, 1, 2)) * 2 == len(G), \
        "%d moves; six copies are %s parts; the shared angle moves %d parts, a round: a line, and no point" % (len(G), sorted(sizes), parts)


def p15(mut=False):
    """a sheet needs places of rest that are parted, a point with lines places that are joined: one field can't do both"""
    def cost(L, joined):
        x = np.linspace(-L / 2, L / 2, 4001)
        if joined:                                                  # turn along the round of rest places, length 1
            return float(np.trapezoid(np.full_like(x, (PI / L) ** 2 / 2), x))
        y = np.tanh(x)                                              # two places of rest
        return float(np.trapezoid(np.gradient(y, x) ** 2 / 2 + (1 - y * y) ** 2 / 2, x))
    j = [cost(L, not mut) for L in (20, 40, 80)]
    s = [cost(L, False) for L in (20, 40, 80)]
    return near(j[0] / j[2], 4, 1e-3) and near(s[0], 4 / 3, 2e-3) and near(s[2], 4 / 3, 2e-3), \
        "20, 40, 80 wide: joined %s, so it spreads away; parted %s, so it stays" % (j2(j), j2(s))


def p16(mut=False):
    """an angle tied to light gives a pole an electric part and no end: half a turn, half an electron's charge"""
    part = {t: Q(t, 360) for t in (0, 180, 360)}                    # in electron charges, for a turn of t degrees
    heavier = [math.sqrt(1 + (0.5 * 1 / (2 * PI * k * (1 if not mut else 1e-3))) ** 2) - 1 for k in KB]
    rng = np.random.default_rng(3)
    net = cube_net(rng.normal(size=12))
    return part[180] == Q(1, 2) and part[360] == 1 and max(heavier) < 3e-4 and abs(net) < 1e-12, \
        "no turn 0, half a turn 1/2, a full one 1, and one electron's charge for each line through a sheet where it turns " \
        "full; the pole is heavier by %s; lines out of a closed skin %.0e" % (j2(heavier, "%.0e"), net)


CUBE = [(0, 1, -2, -3), (-4, -5, 6, 7), (4, 8, 0, -9), (5, 10, -1, -8), (2, 11, -10, -6), (3, 9, -7, -11)]


def cube_net(a, closes=None):
    """lines out of a cube whose twelve edges hold light's own field a; closes: a whole turn counts as none"""
    faces = ((a[0] + a[1] - a[2] - a[3]), (-a[4] - a[5] + a[6] + a[7]), (a[4] + a[8] - a[0] - a[9]),
             (a[5] + a[10] - a[1] - a[8]), (a[2] + a[11] - a[10] - a[6]), (a[3] + a[9] - a[7] - a[11]))
    if closes:
        faces = [(f + closes / 2) % closes - closes / 2 for f in faces]
    return sum(faces)


def p17(mut=False):
    """a light of its own never ends, whatever it is tied to; if its turning closes and space has a grain it does, in whole steps"""
    rng = np.random.default_rng(7)
    own = max(abs(cube_net(rng.normal(size=12) * 9 * np.exp(rng.normal(size=12)), 2 * PI if mut else None)) for _ in range(500))
    c = [cube_net(rng.uniform(-PI, PI, 12), 2 * PI) / (2 * PI) for _ in range(500)]
    whole = max(abs(x - round(x)) for x in c)
    some = sum(1 for x in c if abs(x) > 0.5) / 500
    G0 = quad(lambda t: ive(0, 2 * t) ** 3, 0, np.inf, limit=500)[0]
    w = [2 * PI**2 * k * G0 for k in KB]
    grain = [x * HC / lightest(i, 1) for i, x in enumerate(w)]
    return own < 1e-9 and whole < 1e-9 and 0.2 < some < 0.8 and near(G0, 0.252731, 1e-5), \
        "500 cubes: own light out of a closed skin %.0e; closing light whole to %.0e, %.0f in 100 with an end; on a grain of a " \
        "it weighs %s/a, so one step is heavy enough for a under %s m" % (own, whole, 100 * some, j2(w, "%.1f"), j2(grain, "%.1e"))


def p18(mut=False):
    """known law: how much of light is a turning already, and the end that a Z-string has"""
    s = SIN2 if not mut else 0.5
    share, end = s, 2 * s                                           # 1/e^2 = 1/g^2 + 1/g'^2; 4 pi s/e over 2 pi/e
    return near(share, 0.231, 2e-3) and near(end, 0.462, 2e-3) and near(1 / (AL * 4 * PI) * s + 1 / (AL * 4 * PI) * (1 - s), 1 / (4 * PI * AL), 1e-12), \
        "%.1f in 100 of light is one of the weak force's three turnings, %.1f a circle of its own; a Z-string ends in %.3f of a " \
        "step (READ hep-ph/9904229, eq. 97)" % (100 * share, 100 - 100 * share, end)


def p19(mut=False):
    """what would be seen past the carriers: hypercharge's strength stops rising and falls"""
    known = -Q(41, 6)
    weyl2 = 3 * 4 * Q(1, 3)                                         # right-hand doublets of three families
    right = Q(22, 3) - weyl2
    four = Q(44, 3) - Q(1, 3) * 12 * (1 if not mut else 4)          # twelve fours and anti-fours, by halves each
    past = right + Q(2, 3) * four
    return known < 0 < past and past == Q(94, 9), "K's slope per e-fold of weight, x 8 pi^2: %s now, %s past them, less their " \
        "pointers" % (known, past)


def p20(mut=False):
    """in eight: a magnetic charge of a light of the bulk fills five of the eight, and is a point in our sky"""
    D = 8 if not mut else 7
    fills = D - 3                                                   # its skin has two directions, one more leads off
    return fills == 5 and fills - 1 == 4 and (D - 4) - (fills - 1) == 0, "%d of %d: time and the %d hidden ways; left in our sky: a point" % (
        fills, D, fills - 1)


def p21(mut=False):
    """a hole that keeps one line, and a line's end in our own sheet"""
    fold = math.sqrt(2) * 2**-0.25 - 2**-0.75 / 3 + 2**0.25 / 2
    thin = math.gamma(0.25) ** 2 / (6 * math.sqrt(PI))
    w = [[4 * PI * f * (math.sqrt(k) / 2) ** (1.5 if not mut else 1) * s**0.25 for k, s in zip(KB, S4)] for f in (thin, 1.18 * thin, fold)]
    ok = near(w[2][0], 34500, 0.01) and near(w[2][1], 285, 0.01) and near(w[0][1], 223, 0.01) and near(w[1][1], 263, 0.01)
    return ok, "one line kept: %s TeV; ends in our own sheet %s to %s TeV" % (j2(w[2], "%.4g"), j2(w[0], "%.4g"), j2(w[1], "%.4g"))


CHECKS = [p01, p02, p03, p04, p05, p06, p07, p08, p09, p10, p11, p12, p13, p14, p15, p16, p17, p18, p19, p20, p21]


def selftest():
    bad = 0
    for f in CHECKS:
        ok, txt = f()
        bad += not ok
        print("%s %s  %s: %s" % ("ok  " if ok else "FAIL", f.__name__, f.__doc__.split("\n")[0], txt))
    print("selftest: %d of %d" % (len(CHECKS) - bad, len(CHECKS)))
    return bad == 0


def mutants():
    live = []
    for f in CHECKS:
        try:
            ok = f(True)[0]
        except Exception:                                           # a broken copy that falls over is caught
            ok = False
        if ok:
            live.append(f.__name__)
    print("mutants: %d of %d caught%s" % (len(CHECKS) - len(live), len(CHECKS), "" if not live else "; alive " + ", ".join(live)))
    return not live


FALSE = [("x + y = 0 := by", "x + y = 1 := by"), ("∃ s : Int, out = N * s", "out = 0"), ("dsum n (fun i j => comm n a b i j) = 0", "dsum n (fun i j => comm n a b i j) = 1"),
         ("6 * 1 + 3 * (-4) + 3 * 2 + 2 * (-3) + 1 * 6 = (0 : Int)", "6 * 1 + 3 * (-4) + 3 * 2 + 2 * (-3) + 1 * 5 = (0 : Int)"),
         ("a % 2 = 0", "a % 4 = 0"), ("a % 3 = 0", "a % 6 = 0"), ("fills = 5", "fills = 4"), ("= -(a * b * c)", "= a * b * c"),
         ("merge (fourtwotwo) = merge (0 :: family)", "merge (fourtwotwo) = merge (family)"),
         ("∃ w : World, w.ends = true ∧ w.turned = false", "∃ w : World, w.turned = true ∧ w.ends = false")]


def lean():
    path = os.path.join(HERE, "PoleFields1011.lean")
    src = open(path, encoding="utf-8").read()
    run = lambda p: subprocess.run([LEAN, p], capture_output=True, text=True, timeout=300)
    r = run(path)
    ok = r.returncode == 0 and "sorry" not in src and "error" not in r.stdout
    n = len(re.findall(r"^theorem ", src, re.M))
    refused = 0
    with tempfile.TemporaryDirectory(dir=HERE) as d:
        for i, (a, b) in enumerate(FALSE):
            assert src.count(a) >= 1, a
            p = os.path.join(d, "f%d.lean" % i)
            open(p, "w", encoding="utf-8").write(src.replace(a, b, 1))
            refused += run(p).returncode != 0
    print("lean: %s, %d theorems; %d of %d false copies refused%s" % ("good" if ok else "BAD", n, refused, len(FALSE), "" if ok else "\n" + r.stdout[:1500]))
    return ok and refused == len(FALSE)


def own(name):
    """the page and its table stand beside this file, or one up once it is in lemmas"""
    return next(p for p in (os.path.join(HERE, name), os.path.join(DOC, name)) if os.path.exists(p))


def words():
    print("the changes of words have been carried (WORDS-1011.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    """the page's form, and that each old text stands once in its file"""
    t = open(own("POLEFIELDS-1011.md"), encoding="utf-8").read()
    L = t.rstrip("\n").split("\n")
    plain = [x for x in L if not x.startswith("|")]
    long = [i + 1 for i, x in enumerate(L) if not x.startswith("|") and len(x) > 121]
    last = t.split("**For M, in plain words.**")[1]
    ok = len(plain) <= 90 and not long and len(last.split()) <= 130 and "?" not in last and "No second reader yet." in t
    pairs = found = 0
    for m in re.finditer(r"^\| \*\*In `([^`]+)`[^|]*\| (.*) \|$", t, re.M):
        src = open(os.path.join(DOC, m.group(1)), encoding="utf-8").read()
        for o in re.findall(r"«([^«»]*)» → «[^«»]*»", m.group(2)):
            pairs += 1
            c = src.count(o)
            if c == 0:                                              # a text that runs over a line's end
                c = len(re.findall(r"\s+".join(map(re.escape, o.split())), src))
            found += c == 1
            if c != 1:
                print("  stands %d times in %s: %s" % (c, m.group(1), o[:70]))
    with open(own("POLEFIELDS-1011.tsv"), encoding="utf-8") as h:
        rows = list(csv.reader(h, delimiter="\t"))
    ok &= pairs == found and len({len(r) for r in rows}) == 1
    used = {c for r in rows[1:] for c in re.findall(r"p\d\d", r[4])}
    ok &= used <= {f.__name__ for f in CHECKS}
    print("words: %d lines besides tables, too long %s, last paragraph %d words, %d of %d old texts stand once, %d table rows: %s" % (
        len(plain), long, len(last.split()), found, pairs, len(rows) - 1, "good" if ok else "BAD"))
    return ok


if __name__ == "__main__":
    a = sys.argv[1:]
    t0 = time.time()
    todo = [f for k, f in (("--selftest", selftest), ("--mutants", mutants), ("--lean", lean), ("--words", words)) if k in a] or [selftest, mutants, lean]
    good = all([f() for f in todo])
    print("%.0f s" % (time.time() - t0))
    sys.exit(0 if good else 1)
