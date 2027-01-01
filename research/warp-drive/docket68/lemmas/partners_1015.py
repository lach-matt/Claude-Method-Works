#!/usr/bin/env python3
"""PARTNERS-1015: light's heavy partners, set by set (item 1015).  Own code; numpy, scipy.  Page: PARTNERS-1015.md.
Second reader: CHECK-PARTNERS-1015.md; its corrections are worked in (p10, p12, p14, p17, p19).

Words: set, a closed set of turnings with light one of them; partner, a turning that isn't light, colour or the weak
force; circle, a turning that the others don't touch; step, one line h/e; X, the partner that turns a quark into a lepton;
R, the charged right-hand one; Z, the neutral one; floor, what measurement leaves as the least weight.
exact:    p01 to p05, p21, p22        computed: p06 to p13, p15, p16       estimate: p14, p17 to p20
READ (opened at arxiv.org, page): X 86 TeV (1801.02895, 7), 90 (2210.00347, 7); W 60 to 80 GeV, 81(5) (2307.02921, 1, 3); X 4.3, R 1.8, Z 5.6 TeV (2512.11113, 17); R 6.4 TeV (2304.09553,
24); foretold X 4,600 and 15,000 TeV and its rates (2610.33152, 1, 8); proton 2.4e34 years (2010.16098, abstract), rule for
it (hep-ph/0601023, 22); mirrored 4-2-2 5e10 TeV (2504.01893, 4); 3.75 TeV (hep-ph/0201148, 2); the running with hidden
ways (hep-ph/9806292, 14, 15).  From the record: root H 683; 5.34 TeV and K (CHECK-POLEFIELDS-1011), sheet 4e-22; 4e-20 m
(FIELDS-885).  Recalled: 127.93, 0.23122, 0.1180 at 91.19 GeV, Fermi's constant.
Run: --selftest, --mutants, --lean, --words; no argument: the first three.
"""
import itertools
import math
import os
import subprocess
import sys
import tempfile
import time
from fractions import Fraction as Q

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

PI = math.pi
HERE = os.path.dirname(os.path.abspath(__file__))
LEAN = "/root/sci/bin/lean/lean"
MZ, AEM, S2W, A3 = 91.1876, 1 / 127.93, 0.23122, 0.1180                   # GeV; at MZ
GF, AL0 = 1.1663788e-5, 1 / 137.035999
START = np.array([0.6 * (1 - S2W) / AEM, S2W / AEM, 1 / A3])              # one over the strengths: 1 (its five-form), 2, 3
B1 = np.array([41 / 10, -19 / 6, -7.0])                                   # slopes, known kinds, one loop
B2 = np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12], [11 / 10, 9 / 2, -26]])
CT = np.array([17 / 10, 3 / 2, 2.0])                                      # the top's share at two loops
ELL = (0.667e-9, 10.607e-6)
HC = 1.973269804e-19                                                      # m TeV
MPR = 2.435e15                                                            # TeV, gravity's weight over root 8 pi
ROOTH = (683.0, 5.34)                                                     # TeV: where a carrier of whole hypercharge grows
SHEET = (4e-22, 4e-20)                                                    # m
YEAR, HBAR = 3.15576e7, 6.582119569e-25                                   # s, GeV s


def near(a, b, t):
    return abs(a - b) <= t * max(abs(a), abs(b), 1e-300)


# ------------------------------------------------------------------------------------- the sets, by charges of their parts
H, T = Q(1, 2), Q(1, 3)
S = Q(1, 6)
# each simple piece: (kind, electric charge of each part of its smallest array, which parts carry colour)
SETS = {
    "three turnings alone": [("A", [H, -H], [0, 0])],
    "five parts": [("A", [-T, -T, -T, Q(1), Q(0)], [1, 1, 1, 0, 0])],
    "ten parts": [("D", [T, T, T, Q(0), Q(1)], [1, 1, 1, 0, 0])],
    "4-2-2": [("A", [S, S, S, -H], [1, 1, 1, 0]), ("A", [H, -H], [0, 0]), ("A", [H, -H], [0, 0])],
    "three sets of three": [("A", [Q(0)] * 3, [1, 1, 1]), ("A", [2 * T, -T, -T], [0] * 3), ("A", [2 * T, -T, -T], [0] * 3)],
    "twelve-2-2": [("A", [S] * 9 + [-H] * 3, [1] * 9 + [0] * 3), ("A", [H, -H], [0, 0]), ("A", [H, -H], [0, 0])],
    "4-six-six": [("A", [S, S, S, -H], [1, 1, 1, 0]), ("C", [H] * 3, [0] * 3), ("C", [H] * 3, [0] * 3)],
}


def turnings(kind, q):
    """electric charges of a piece's turnings: differences (A), sums and differences (C with doubles, D without)"""
    n = len(q)
    if kind == "A":
        return [a - b for i, a in enumerate(q) for j, b in enumerate(q) if i != j] + [Q(0)] * (n - 1)
    out = [Q(0)] * n
    for i, j in itertools.combinations(range(n), 2):
        out += [q[i] - q[j], q[j] - q[i], q[i] + q[j], -q[i] - q[j]]
    return out + ([2 * a for a in q] + [-2 * a for a in q] if kind == "C" else [])


def size(kind, n):
    return {"A": n * n - 1, "C": n * (2 * n + 1), "D": n * (2 * n - 1)}[kind]


KNOWN = [Q(0)] * 10 + [Q(1), Q(-1)]                                       # eight of colour, light, Z; W and W


def partners(name):
    """the charges left when colour, the weak force and light are taken out"""
    got = [c for kind, q, _ in SETS[name] for c in turnings(kind, q)]
    take = KNOWN if name != "three turnings alone" else [Q(0)]
    for c in take:
        got.remove(c)
    return sorted(got)


def p01(mut=False):
    want = {"three turnings alone": 2, "five parts": 12, "ten parts": 33, "4-2-2": 9, "three sets of three": 12, "twelve-2-2": 137, "4-six-six": 45}
    ok, out = True, []
    for k, n in want.items():
        p = partners(k)
        dim = sum(size(a, len(q)) for a, q, _ in SETS[k]) - (12 if k != "three turnings alone" else 1)
        ok &= len(p) == n == dim - (1 if mut else 0) and sum(p) == 0
        out.append("%s %d" % (k, len(p)))
    return ok, "partners: " + ", ".join(out)


def p02(mut=False):
    """their charges"""
    c = lambda n: {abs(x) for x in partners(n) if x}
    ok = c("five parts") == {T, 4 * T} and c("4-2-2") == {2 * T, Q(1)} and c("three sets of three") == ({Q(1)} if not mut else {Q(1), T})
    ok &= c("ten parts") == {T, 2 * T, 4 * T, Q(1)} and partners("4-2-2").count(2 * T) == 3 and partners("4-2-2").count(Q(0)) == 1
    return ok, "five: 1/3, 4/3; ten: 1/3, 2/3, 4/3, 1; 4-2-2: 2/3 (six), 1 (two), none (one); three of three: 1 and none"


def steps(name, mut=False):
    """least number of whole steps of an end: n light-turns, helped by colour's three-way turn, come round on every smallest
    array at once (the set's own round trips then shrink to nothing)"""
    for n in range(1, 13):
        for c in range(3):
            good = True
            for kind, q, col in SETS[name]:
                arr = [q] if kind != "D" else [[sum(s * x for s, x in zip(z, q)) / 2 for z in itertools.product((1, -1), repeat=5) if np.prod(z) == e] for e in (1, -1)]
                if kind == "D":                                            # the smallest array of the ten that isn't a vector
                    tri = [[sum(z[:3]) for z in itertools.product((1, -1), repeat=5) if np.prod(z) == e] for e in (1, -1)]
                    for a, t in zip(arr, tri):
                        good &= all((n * x + Q(c * (s % 6 - 3) // 2, 3)).denominator == 1 for x, s in zip(a, t))
                    continue
                for a in arr:
                    good &= all((n * x + (Q(c, 3) if k and not mut else 0)).denominator == 1 for x, k in zip(a, col))
            if good:
                return n
    return 0


def p03(mut=False):
    want = {"three turnings alone": 2, "five parts": 1, "ten parts": 1, "4-2-2": 2, "three sets of three": 3, "twelve-2-2": 2, "4-six-six": 2}
    got = {k: steps(k, mut) for k in want}
    return got == want, "least steps of an end: " + ", ".join("%s %d" % kv for kv in got.items())


# ------------------------------------------------------------------------------------- the weights tied by the pointer
def masses(g4, gr, gb=0.0, v=1.0, triplet=False):
    """squares of the weights in the 4 times right-hand set, from a pointer that has one lepton part: R, X, Z (by matrices)"""
    def gen(n):
        out = []
        for i, j in itertools.combinations(range(n), 2):
            a = np.zeros((n, n), complex); a[i, j] = a[j, i] = 0.5; out.append(a)
            b = np.zeros((n, n), complex); b[i, j], b[j, i] = -0.5j, 0.5j; out.append(b)
        for k in range(1, n):
            d = np.diag([1.0] * k + [-k] + [0] * (n - k - 1)).astype(complex); out.append(d / math.sqrt(2 * k * (k + 1)))
        return out
    f, t = gen(4), gen(2)
    if triplet:                                                            # two like arrays side by side
        up = lambda a, n: np.kron(a, np.eye(n)) + np.kron(np.eye(n), a)
        f, t, nf, nt = [up(a, 4) for a in f], [up(a, 2) for a in t], 16, 4
    else:
        nf, nt = 4, 2
    ops = [g4 * np.kron(a, np.eye(nt)) for a in f] + [gr * np.kron(np.eye(nf), a) for a in t]
    e = np.zeros(nf * nt); e[(15 if triplet else 3) * nt] = v
    w = np.array([o @ e for o in ops])
    m = 2 * np.real(w.conj() @ w.T)
    ev = np.linalg.eigvalsh(m)
    return ev


def p04(mut=False):
    """X over R is the ratio of the strengths; Z^2 = R^2 + 3/2 X^2 (one pointer), 2 R^2 + 3 X^2 (a doubled one)"""
    ok = True
    for g4, gr in ((1.0, 0.4), (0.9, 0.65), (1.2, 1.2)):
        for tri in (False, True):
            ev = masses(g4, gr, triplet=tri)
            k = 2 if tri else 1
            r2, x2 = k * gr * gr / 2, k * g4 * g4 / 2
            z2 = k * r2 + (1.5 if not mut else 1.0) * k * x2
            want = np.sort(np.array([0] * 9 + [r2] * 2 + [x2] * 6 + [z2]))
            ok &= np.allclose(np.sort(ev), want, atol=1e-9)
    return ok, "18 turnings: nine stay light (colour, hypercharge), R twice, X six times, Z once; X/R = g4/gR; Z^2 = R^2 + 3/2 X^2"


def p05(mut=False):
    """which sets hold colour and the weak force strictly inside something larger (what a locked bulk asks for)"""
    host = {"five parts": (24, 24), "ten parts": (45, 45), "4-2-2": (15, 3), "three sets of three": (8, 8), "twelve-2-2": (143, 3), "4-six-six": (15, 21)}
    good = {k for k, (c, w) in host.items() if c > 8 and w > (3 if not mut else 2)}
    dims = {k: {size(a, len(q)) for a, q, _ in SETS[k]} for k in host}
    ok = good == {"five parts", "ten parts", "4-six-six"} and all(set(h) <= dims[k] for k, h in host.items())
    return ok, "both held: " + ", ".join(sorted(good)) + "; 4-2-2 and twelve-2-2 leave the weak force as it is, three of three colour"


# ------------------------------------------------------------------------------------- how the strengths run
def one(mu, b=B1, a=START, m0=MZ):
    return a - b / (2 * PI) * math.log(mu / m0)


def two(mu, n=400):
    """two loops with the top's pull, from MZ to mu (GeV)"""
    def f(t, y):
        al = 1 / y[:3]
        yt = y[3]
        g = 4 * PI * al
        da = -(B1 + (B2 @ al) / (4 * PI) - CT * yt * yt / (16 * PI**2)) / (2 * PI)
        dy = yt / (16 * PI**2) * (4.5 * yt * yt - 17 / 20 * g[0] - 9 / 4 * g[1] - 8 * g[2])
        return np.concatenate([da, [dy]])
    s = solve_ivp(f, (0, math.log(mu / MZ)), np.concatenate([START, [0.967]]), rtol=1e-9, atol=1e-10)
    return s.y[:3, -1]


def cross(i, j, run=one, hi=1e19):
    return brentq(lambda x: float(np.subtract(run(10**x)[i], run(10**x)[j])), 2.1, math.log10(hi))


def p06(mut=False):
    """the plain road: pairs meet at three places, far apart"""
    x = [cross(0, 1), cross(0, 2), cross(1, 2)]
    y = [cross(0, 1, two), cross(0, 2, two), cross(1, 2, two)]
    byhand = math.log10(MZ) + 2 * PI * (START[0] - START[1]) / (B1[0] - B1[1]) / math.log(10)
    ok = near(x[0], byhand, 1e-9) and near(x[0], 13.01, 0.003) and near(x[2], 16.99, 0.003) and x[0] < x[1] < x[2]
    ok &= abs(y[0] - x[0]) < 0.3 and abs(y[2] - x[2]) < (0.7 if not mut else 0.01)
    return ok, "pairs meet at 10^%.1f, %.1f, %.1f GeV (one loop), %.1f, %.1f, %.1f (two)" % (*x, *y)


def p07(mut=False):
    """the set of five from light's strength and colour's: the mixing it foretells, its weight, the proton's life"""
    ae = 1 / AEM
    # at M all are equal to u: a2 = u + b2 L, a1 = u + b1 L, a3 = u + b3 L, L = ln(M/MZ)/2pi; ae = 5/3 a1 + a2
    b = B1 if not mut else np.array([4.1, -7.0, -7.0])
    L = (ae - 8 / 3 * START[2]) / (5 / 3 * b[0] + b[1] - 8 / 3 * b[2])
    u = START[2] - b[2] * L
    s2 = (u + b[1] * L) / ae
    M = MZ * math.exp(2 * PI * L)
    tau = lambda m, a: m**4 / (a * a * 0.938272**5) * HBAR / YEAR          # READ: rule of hep-ph/0601023, eq. 33
    life = tau(M, 1 / u)
    floor = brentq(lambda x: tau(10**x, 1 / 40) - 2.4e34, 12, 18)
    ok = near(s2, 0.2076, 0.01) and 14.5 < math.log10(M) < 15.1 and life < 2.4e34 and near(10**floor, 4.8e15, 0.02)
    return ok, "foretells 0.%d for 0.2312, carriers of %.1e GeV and a proton's life of %.0e years; 2.4e34 asks for %.1e GeV" % (round(s2 * 1e4), M, life, 10**floor)


def tie(mu, run=one):
    a = run(mu)
    return a[0] - 0.6 * a[1] - 0.4 * a[2]


def p08(mut=False):
    """4-2-2 with left and right alike: three strengths give one weight"""
    w1 = MZ * math.exp(2 * PI * tie(MZ) / (B1[0] - 0.6 * B1[1] - 0.4 * B1[2]))
    w1b = 10 ** brentq(lambda x: tie(10**x), 3, 18)
    w2 = 10 ** brentq(lambda x: tie(10**x, two), 3, 18)
    ok = near(w1, w1b, 1e-6) and near(w1 if not mut else w1 * 2, 5e13, 0.15) and 1e13 < w2 < 1e14
    return ok, "one loop %.1e GeV (print 5e13), two loops %.1e" % (w1, w2)


def right(mu, run=two):
    """one over the right-hand strength that 4-2-2 foretells at mu (GeV), and one over colour's, the weak force's"""
    a = run(mu)
    return 5 / 3 * a[0] - 2 / 3 * a[2], a[2], a[1]


def p09(mut=False):
    """what 4-2-2 foretells at a low weight: the right hand's strength, and how R, X, Z lie"""
    out = []
    for mu in (4.3e3, 3.7e4, 4.6e6, 1.5e7):
        r, c, w = right(mu)
        gg = math.sqrt(r / c)
        out.append((math.sqrt(w / r), gg, math.sqrt(1 + 1.5 * r / c)))
    x = 4.3
    ok = near(x / out[0][1], 1.8, 0.1) and near(x / out[0][1] * out[0][2], 5.6 if not mut else 5.0, 0.02) and near(out[1][0], 0.63, 0.03)
    g = right(4.3e3)
    gy2, g32 = 4 * PI / (5 / 3 * two(4.3e3)[0]), 4 * PI / g[1]
    ok &= near(3 * gy2 * g32 / (3 * g32 - 2 * gy2), 4 * PI / g[0], 1e-9)   # the same by print's own formula (2512.11113, eq. 2.76)
    return ok, "right over left %.2f to %.2f; X over R %.2f, %.2f, %.2f, %.2f; print's 4.3, 1.8, 5.6 come out as 4.3, %.2f, %.2f" % (
        out[0][0], out[3][0], *[o[1] for o in out], x / out[0][1], x / out[0][1] * out[0][2])


def p10(mut=False):
    """floors of plain 4-2-2 (three families, nothing more): X over 90 TeV gives R and Z"""
    def solve(x):
        r, c, w = right(x * 1e3)
        q = math.sqrt(r / c)
        return x / q, x / q * math.sqrt(1 + 1.5 * q * q)
    R, Z = solve(90.0 if not mut else 38.0)
    R2, Z2 = solve(4600.0)
    R3, Z3 = solve(15000.0)
    ell = [ELL[1] * (ROOTH[1] / f) ** 2 for f in (6.4, R)]                 # where the README's need is the floor
    ok = near(R, 41, 0.02) and near(Z, 117.5, 0.02) and near(ell[1], 1.8e-7, 0.05) and near(ROOTH[1] * math.sqrt(ELL[1] / ELL[0]), ROOTH[0], 0.03)
    FLOOR[:] = [R, Z, R2, Z2, R3, Z3]
    return ok, "R over %.0f, Z over %.0f TeV; foretold X 4,600 and 15,000: R %.0f and %.0f, Z %.0f and %.0f; need = floor at ell %.1e m (6.4 TeV), %.1e (4-2-2)" % (
        R, Z, R2, R3, Z2, Z3, *ell)


FLOOR = []


def p11(mut=False):
    """weak force as one of three turnings with leptons: mixing of 1/4"""
    f = lambda run: 10 ** brentq(lambda x: 5 / 3 * run(10**x)[0] / run(10**x)[1] - (3 if not mut else 3.3), 2.05, 6)
    a, b = f(one), f(two)
    return near(a, 3750, 0.06) and near(b, 3750, 0.1), "mixing reaches 1/4 at %.1f TeV (one loop), %.1f (two); print 3.75" % (a / 1e3, b / 1e3)


def p12(mut=False):
    """the known case: the W's weight out of numbers measured without it"""
    bare = math.sqrt(PI * AL0 / (math.sqrt(2) * GF))
    run = math.sqrt(PI * AEM / (math.sqrt(2) * GF))
    w0, w1 = bare / math.sqrt(S2W), run / math.sqrt(S2W)
    off = (80360.2 - 80353) / math.hypot(9.9, 6) if not mut else (80360.2 - 80353) / 6
    old = [(bare / m) ** 2 for m in (80, 60)]                              # the mixing behind the 60 to 80 GeV of the 1970s (READ)
    ok = near(w0, 77.5, 0.002) and near(w1, 80.2, 0.003) and off < 1 and old[0] < S2W < old[1]
    return ok, "60 to 80 GeV before 1983 is a mixing of %.2f to %.2f; with today's %.1f with light's far strength, %.1f with its strength there; today foretold 80,353(6), measured 80,360.2(99): %.1f of the error" % (old[1], old[0], w0, w1, off)


def chain(parity):
    """ten parts with a stop at 4-2-2: two weights out of three strengths, one loop"""
    fam = Q(4)
    b4 = -Q(44, 3) + fam + Q(3) * (2 if parity else 1)                     # scalars: one pair of pairs; one tenfold with a right-hand three
    bl = -Q(22, 3) + fam + Q(1, 3) + (Q(20, 3) if parity else 0)
    br = -Q(22, 3) + fam + Q(1, 3) + Q(20, 3)
    b = np.array([float(0.6 * br + 0.4 * b4), float(bl), float(b4)])
    # START - B1 x - b y = u (1,1,1)
    m = np.array([[B1[i], b[i], 1.0] for i in range(3)])
    x, y, u = np.linalg.solve(m, START)
    return MZ * math.exp(2 * PI * x), MZ * math.exp(2 * PI * (x + y)), u, (bl, br, b4)


def p13(mut=False):
    a, b = chain(False), chain(True if not mut else False)
    life = lambda c: c[1] ** 4 * c[2] ** 2 / 0.938272**5 * HBAR / YEAR
    ok = a[3] == (Q(-3), Q(11, 3), Q(-23, 3)) and b[3] == (Q(11, 3), Q(11, 3), Q(-14, 3))
    ok &= near(b[0], MZ * math.exp(2 * PI * tie(MZ) / (B1[0] - 0.6 * B1[1] - 0.4 * B1[2])), 1e-6)
    ok &= life(a) > 2.4e34 > life(b)
    return ok, "stop at %.1e GeV, all one at %.1e, proton %.0e years (right unlike left); %.1e, %.1e, %.0e (alike)" % (
        a[0], a[1], life(a), b[0], b[1], life(b))


def hidden(mu, mu0, d, bt):
    """strengths with d hidden ways open over mu0 (READ: hep-ph/9806292, eq. 3.13)"""
    x = PI ** (d / 2) / math.gamma(1 + d / 2)
    r = mu / mu0
    return START - B1 / (2 * PI) * math.log(mu / MZ) + bt / (2 * PI) * math.log(r) - bt * x / (2 * PI * d) * (r**d - 1)


def slopes(d, mut=False):
    """a heavy copy of a light field in d hidden ways: three parts and d - 1 plain ones; the Higgs with it"""
    g = lambda c: -c * (Q(11, 3) - Q(1, 6) - Q(d - 1, 6) * (1 if not mut else -1))
    return np.array([0.1, float(g(2) + Q(1, 6)), float(g(3))])


def p14(mut=False):
    """do they meet if light, the weak force and colour get our sheet's inside as room? and the mirrored 4-2-2 there"""
    out, txt = [], []
    ok = np.allclose(slopes(1), [0.1, -41 / 6, -21 / 2])                    # the known case of one way
    for d in (1, 2, 4):
        for k in (0, 1):
            mu0 = HC / SHEET[k] * 1e3
            f = lambda r: hidden(mu0 * r, mu0, d, slopes(d, mut))
            c = [brentq(lambda r: f(r)[i] - f(r)[j], 1.0001, 200) for i, j in ((0, 1), (0, 2), (1, 2))]
            m = brentq(lambda r: f(r)[0] - 0.6 * f(r)[1] - 0.4 * f(r)[2], 1.0001, 200)
            out.append((d, k, c, m, f(c[0])))
            if k:
                txt.append("%d ways: %.1f, %.1f, %.1f times, mirrored 4-2-2 %.1f times" % (d, *c, m))
    ok &= all(o[2][0] < o[2][1] < o[2][2] and o[2][2] / o[2][0] < 1.5 for o in out) and all(min(o[4]) > 1 for o in out)
    lo, hi = min(o[3] for o in out if o[1]), max(o[3] for o in out if o[1])
    w = [HC / SHEET[1] * lo, HC / SHEET[1] * hi, HC / SHEET[0] * min(o[3] for o in out if not o[1]), HC / SHEET[0] * max(o[3] for o in out if not o[1])]
    ok &= near(w[0], 11.0, 0.02) and near(w[1], 64, 0.02)
    gone = [ELL[1] * (x / 90) ** 2 for x in w[:2]]                          # both go as one over root ell
    ok &= near(HC / SHEET[0] / (HC / SHEET[1]), math.sqrt(ELL[1] / ELL[0]), 0.3)
    return ok, "; ".join(txt) + "; that is %.0f to %.0f TeV at the largest ell, %.0f to %.0f at the smallest; under 90 TeV for ell over %.1e to %.1e m" % (*w, *gone)


def p15(mut=False):
    """a pull toward meeting that doesn't depend on ways or weights: the miss is the same in the sheet as plain"""
    ratio = lambda b: (b[1] - b[2]) / (b[0] - b[1])
    need = (START[1] - START[2]) / (START[0] - START[1])
    vals = [ratio(B1)] + [ratio(slopes(d)) for d in (1, 2, 4)]
    ok = near(need, 0.717, 0.01) and all(near(v, 0.53 if not mut else 0.7, 0.01) for v in vals)
    return ok, "to meet, the slopes' ratio has to be %.3f; plain %.3f, with 1, 2, 4 ways %.3f, %.3f, %.3f" % (need, *vals)


def bulk(i):
    return (MPR**2 * HC / ELL[i]) ** (1 / 3)


def p16(mut=False):
    """the bulk's own scale against what the proton asks of the sets of five and ten"""
    top = [bulk(0), bulk(1)] if not mut else [(MPR**2 * HC / e) ** 0.3 for e in ELL]
    x = 4.8e12                                                             # TeV, p07
    ell = MPR**2 * HC / x**3
    wide = [math.sqrt(4 / 3 * math.log((x / t) ** 2)) for t in top]         # quarks and leptons apart, in widths (READ: hep-ph/9903417, 13)
    xs = [math.sqrt(4 / 3 * math.log((x / (HC / s)) ** 2)) for s in SHEET]
    ok = near(top[0], 1.2e7, 0.02) and near(top[1], 4.8e5, 0.02) and ell < 1.1e-26
    ok &= near(wide[1], 6.6, 0.02) and near(xs[1], 8.6, 0.02)
    return ok, "bulk's scale %.1e; %.1e TeV, the set of five %.0e; %.0e times over it; it would fit for ell under %.0e m; or quarks and leptons lie %.1f; %.1f widths apart (against the bulk's scale), %.1f; %.1f (against carriers as light as the sheet's inside)" % (
        *top, x / top[0], x / top[1], ell, *wide, *xs)


def p17(mut=False):
    """the foretold X of 4,600 and 15,000 TeV: needs, ceiling, and who will see it (rates READ: 2610.33152, 8)"""
    conv = lambda m: 2.8e-17 * (1e4 / m) ** 4
    kl = lambda m: 1.7e-14 * (1e4 / m) ** (4 if not mut else 2)
    reach = lambda lim: 1e4 * (2.8e-17 / lim) ** 0.25
    if not FLOOR:
        p10()
    low = 1e4 * (1.7e-14 / 4.7e-12) ** 0.25
    ok = all(ROOTH[i] < r < bulk(i) for i in (0, 1) for r in (FLOOR[2], FLOOR[4], 4600, 15000)) and near(reach(6.2e-16), 4610, 0.01) and near(low, 2450, 0.01)
    ok &= reach(2.5e-14) < low and near(reach(8.4e-17), 7600, 0.01)
    ok &= near(kl(4600), 3.8e-13, 0.02)
    return ok, "turning muons to electrons: %.1e, %.1e; kaons: %.1e, %.1e (limit 4.7e-12, so X over %.0f TeV there); first run's 2.5e-14 reaches %.0f TeV, the whole run's 8.4e-17 %.0f" % (
        conv(4600), conv(15000), kl(4600), kl(15000), low, reach(2.5e-14), reach(8.4e-17))


def p18(mut=False):
    """colliders' 6.4 TeV is for a right hand as strong as the left; at 0.63 of it"""
    def slope(a, b, m=6.4, rs=13.0):
        u = lambda x: x**-0.5 * (1 - x) ** a
        d = lambda x: x**-1.2 * (1 - x) ** b
        L = lambda mm: quad(lambda y: u(math.sqrt(t(mm)) * math.exp(y)) * d(math.sqrt(t(mm)) * math.exp(-y)), math.log(t(mm)) / 2 * 0.999999, -math.log(t(mm)) / 2 * 0.999999, limit=200)[0]
        t = lambda mm: (mm / rs) ** 2
        return -(math.log(L(m + 0.01) / (m + 0.01) ** 2) - math.log(L(m - 0.01) / (m - 0.01) ** 2)) / 0.02
    s = [slope(a, b) for a, b in ((3, 6), (3.5, 8), (4, 10))]
    drop = [-2 * math.log(0.63 if not mut else 0.1) / x for x in s]
    return all(0.2 < x < 0.9 for x in drop) and min(drop) < 0.5, "a right hand of 0.63: limit lower by %.1f to %.1f TeV, so some %.1f" % (min(drop), max(drop), 6.4 - sum(drop) / 3)


def p19(mut=False):
    """weight of an end at today's floors, with the record's 120 to 215 carriers for 4-2-2 and ten breaking weights for three of three"""
    if not FLOOR:
        p10()
    lo, hi = 120 * FLOOR[0], 215 * FLOOR[0]
    need = (70000, 570)
    ok = near(lo, 4886, 0.02) and lo > need[1] and lo < need[0] and near(120 * FLOOR[2] if not mut else 120, 3.0e5, 0.05)
    ell = ELL[1] * (need[1] / lo) ** 2
    return ok, "4-2-2's end over %.0f to %.0f TeV (need 70,000; 570; so met for ell over %.1e m); with X of 4,600 TeV %.1e to %.1e" % (lo, hi, ell, 120 * FLOOR[2], 215 * FLOOR[2])


def p20(mut=False):
    """our sheet's inside starts where colliders look now"""
    inside = [HC / s * (2 * PI if mut else 1) for s in SHEET]
    ok = near(inside[1], 4.93, 0.01) and inside[1] < 5.9 < inside[0]
    return ok, "one over the sheet's thickness: %.0f; %.1f TeV; light's heavy likes are shut out to 5.9 TeV (full strength)" % tuple(inside)


def p21(mut=False):
    """does a set's own law keep the proton? n counts quarks and leptons alike; an array of k alike parts counts by k"""
    ends = [(3, -1), (9, -3)] if not mut else [(3, 3), (9, -3)]            # proton to opposite electron; three nucleons to three of them
    by = {4: [], 12: []}
    for k in by:
        by[k] = [(a - b) % k == 0 for a, b in ends]
    light = [(1 - 0, 0 - (-1))]                                            # count of matter less leptons, before and after
    ok = by[4] == [True, True] and by[12] == [False, True] and all(a == b for a, b in light)
    return ok, "by fours (4-2-2, 4-six-six) a proton may fall; by twelves it may not, and three nucleons together may; the count's light lets it"


def p22(mut=False):
    """a second pointer, one that only tells colour from leptons, lifts X alone: then R's floor is the colliders' own"""
    lam = []
    for i, j in itertools.combinations(range(4), 2):
        a = np.zeros((4, 4), complex); a[i, j] = a[j, i] = 0.5; lam.append(a)
        b = np.zeros((4, 4), complex); b[i, j], b[j, i] = -0.5j, 0.5j; lam.append(b)
    for k in (1, 2, 3):
        lam.append(np.diag([1.0] * k + [-k] + [0] * (3 - k)).astype(complex) / math.sqrt(2 * k * (k + 1)))
    way = lam[-1] if not mut else lam[-2]
    c = [a @ way - way @ a for a in lam]
    m = np.real(np.array([[2 * np.trace(x.conj().T @ y) for y in c] for x in c]))
    ev = np.round(np.linalg.eigvalsh(m), 9)
    ell = ELL[1] * (ROOTH[1] / 6.0) ** 2
    lift = sorted(ev[ev > 1e-6])
    return len(lift) == 6 and near(lift[0], lift[-1], 1e-9) and (ev == 0).sum() == 9, "lifts %d turnings, all alike, and none of the right hand's; R then over 6.0, the README's need met for ell over %.1e m" % (len(lift), ell)


CHECKS = [p01, p02, p03, p04, p05, p06, p07, p08, p09, p10, p11, p12, p13, p14, p15, p16, p17, p18, p19, p20, p21, p22]


def selftest():
    t0, ok = time.time(), 0
    for f in CHECKS:
        good, txt = f()
        ok += good
        print("%s %s  %s" % ("ok  " if good else "FAIL", f.__name__, txt))
    print("%d of %d, %.1f s" % (ok, len(CHECKS), time.time() - t0))
    return ok == len(CHECKS)


def mutants():
    t0, caught = time.time(), 0
    for f in CHECKS:
        try:
            good = f(True)[0]
        except (ValueError, ArithmeticError):
            good = False
        caught += not good
        if good:
            print("NOT CAUGHT", f.__name__)
    print("%d of %d broken copies caught, %.1f s" % (caught, len(CHECKS), time.time() - t0))
    return caught == len(CHECKS)


FALSE = [("(3, 0) ≠ (0, -1)", "(3, 0) ≠ (2, 1)"), ("(3 - (-1) : Int) % 4 = 0", "(3 - (-1) : Int) % 4 = 1"), ("(3 - s) % 18 ≠ 0", "(3 - s) % 6 ≠ 0"),
         ("(3 - (-1) : Int) % 12 ≠ 0", "(3 - (-1) : Int) % 2 ≠ 0"), ("2 * Z = 2 * R + 3 * X", "2 * Z = 2 * R + 2 * X"), ("m % 2 = 0", "m % 3 = 0"),
         ("143 + 3 + 3 - 12 = 137", "143 + 3 + 3 - 12 = 138"), ("= p.1 + p.2 := by\n  cases", "= p.1 - p.2 := by\n  cases")]


def lean():
    src = open(os.path.join(HERE, "Partners1015.lean"), encoding="utf-8").read()
    def run(t):
        with tempfile.TemporaryDirectory() as d:
            f = os.path.join(d, "P.lean")
            open(f, "w", encoding="utf-8").write(t)
            return subprocess.run([LEAN, f], capture_output=True, text=True).returncode == 0
    good, n = run(src) and "sorry" not in src, 0
    for a, b in FALSE:
        if src.count(a) < 1:
            print("no such text", a)
            return False
        n += not run(src.replace(a, b, 1))
    print("Lean %s, %d theorems; %d of %d false copies refused" % ("good" if good else "BAD", src.count("theorem "), n, len(FALSE)))
    return good and n == len(FALSE)


def words():
    print("the changes of words have been carried (WORDS-1015.tsv); --words belongs to the page as first written")
    return True


def words_first():
    """the page keeps the form (the words to change stand in the second reader's list, and check_partners.py counts them)"""
    body = open(os.path.join(os.path.dirname(HERE), "PARTNERS-1015.md"), encoding="utf-8").read()
    lines = body.splitlines()
    long = [i for i, x in enumerate(lines, 1) if len(x) > 121 and not x.startswith("|")]
    last = body.split("**For M, in plain words.**", 1)[1].split()
    plain = sum(not x.startswith("|") for x in lines)
    print("lines over 121: %s, lines %d (%d without tables), last words %d" % (long, len(lines), plain, len(last)))
    return not long and plain <= 110 and len(last) <= 130 and "?" not in " ".join(last)


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest", "--mutants", "--lean"]
    good = True
    for k, f in (("--selftest", selftest), ("--mutants", mutants), ("--lean", lean), ("--words", words)):
        if k in a:
            good &= bool(f())
    sys.exit(0 if good else 1)
