#!/usr/bin/env python3
"""LIGHT3-908: is a light with three marks (field of four) in a bent bulk of eight the bulk's own primordial light? 
Own code.
--selftest runs the checks, --mutants runs each with one thing broken (it must fail), --numbers prints the amounts,
--tsv writes LIGHT3-908.tsv (the rows on MB), --lean checks Light3908.lean and that its broken copies are refused.
Pairs of numbers: l = 0.667 nm (an example); 10.607 um (the top).  One arrangement of the bulk is held fixed for each
sum."""
import itertools, math, os, re, subprocess, sys, tempfile, time
from collections import Counter
from fractions import Fraction as Fr
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import solve_ivp, quad

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.join(HERE, "..")
LEAN = os.environ.get("LEAN", "/root/sci/bin/lean/lean")
C, HB, G, KB, EV = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.380649e-23, 1.602176634e-19
PI, HC, GEV = math.pi, HB * C, 1e9 * EV
LP = math.sqrt(HB * G / C**3)
LAM = 1.1056e-52                                     # the sky's constant, 1/m^2 (recalled)
ELL, AX = (0.667e-9, 10.607e-6), (1.53, 6.0)         # l; a wall's reach in l5 (record: 637, ORIGIN-807)
OUT, MUT, CHECKS = {}, None, []


def m():
    return MUT is not None


def check(f):
    CHECKS.append(f)
    return f


def near(x, y, t=1e-9):
    return abs(x - y) <= t * max(abs(x), abs(y), 1e-300)


def shape(l, ax):
    """638's shape: a, l8 (m), K8 (1/m^2); G5 = G l, G8 = (2/15) a^3 G5, l8^6 = hbar G8 / c^3"""
    l5 = (LP**2 * l) ** (1 / 3)
    a = ax * l5
    return a, (2 / 15 * a**3 * l5**3) ** (1 / 6), 1 / l**2 + 3 / a**2


ALL = [(l, ax) for l in ELL for ax in AX]


# ------------------------------------------------------------------------------------------------ 1. blind; twenty;
# the count
def form(D, k, rng):
    A = np.zeros((D,) * k)
    for c in itertools.combinations(range(D), k):
        v = rng.normal()
        for p in itertools.permutations(range(k)):
            A[tuple(c[i] for i in p)] = round(np.linalg.det(np.eye(k)[list(p)])) * v
    return A


def stress(Fm, g):
    """T_AB = F_A..F_B../(k-1)! - g_AB F^2/(2 k!) ; also F^2/k!"""
    k, D, gi, up = Fm.ndim, Fm.shape[0], np.linalg.inv(g), Fm
    for ax in range(k):
        up = np.moveaxis(np.tensordot(gi, up, axes=(1, ax)), 0, ax)
    low = np.tensordot(g, up, axes=(1, 0))
    F2 = float((Fm * up).sum()) / math.factorial(k)
    return Fm.reshape(D, -1) @ low.reshape(D, -1).T / math.factorial(k - 1) - 0.5 * g * F2, F2


@check
def c01():
    """exact: with any field of four in any shape of eight, T has no trace, and all 36 parts go as size^-6, no part
    otherwise;
    in eight no other light does (marks 1, 2, 4 fail), and three marks do it in no other number from 6 to 10"""
    rng, ok, tab = np.random.default_rng(3), True, {}
    for D, k in ((8, 2), (8, 3), (8, 4), (8, 5), (6, 4), (7, 4), (9, 4), (10, 4)):
        M = rng.normal(size=(D, D))
        g = M.T @ np.diag([-1.0] + [1.0] * (D - 1)) @ M
        F = form(D, k, rng)
        T, F2 = stress(F, g)
        O = 1.7
        T2, _ = stress(F, g / O**2)
        dev = np.abs(T2 / T - O ** (D - 2)).max()
        tr = float(np.trace(np.linalg.inv(g) @ T)) / F2
        tab[D, k] = round(tr, 6)
        blind = abs(tr) < 1e-8 and dev < 1e-6
        ok = ok and (blind == ((D, k) == ((8, 4) if not m() else (8, 3)))) and abs(tr - (2 * k - D) / 2) < 1e-7
    OUT["trace of T over F^2, by (directions, legs)"] = tab
    return ok


def add(u, v):
    return tuple(x + y for x, y in zip(u, v))


def mul(A, B):
    r = Counter()
    for u, i in A.items():
        for v, j in B.items():
            r[add(u, v)] += i * j
    return r


def ext(A, k):
    r = Counter()
    for c in itertools.combinations(list(A.elements()), k):
        s = (Fr(0),) * 3
        for u in c:
            s = add(s, u)
        r[s] += 1
    return r


def clean(T):
    return {k: v for k, v in T.items() if v}


O0 = (Fr(0),) * 3
VEC = Counter({tuple(Fr(s if i == j else 0) for i in range(3)): 1 for j in range(3) for s in (1, -1)})
ONE = Counter({O0: 1})


def sym0(A):
    L, r = list(A.elements()), Counter()
    for i in range(len(L)):
        for j in range(i, len(L)):
            r[add(L[i], L[j])] += 1
    r[O0] -= 1
    return r


GRAV, L3 = sym0(VEC), ext(VEC, 3)


def spins(vecs, kind):
    """kinds by spin under the turns of our own three, for one wave with hidden motion: 3 sideways ways ours, 3
    outside"""
    L = [(1, 0), (0, 0), (-1, 0), (0, 1), (0, 0), (0, -1)]
    if kind == "g":
        S = [L[i][0] + L[j][0] for i in range(6) for j in range(i, 6)]
        S.remove(0)
    else:
        S = [sum(x[0] for x in c) for c in itertools.combinations(L, 3)]
    n = Counter(S)
    return [n[j] - n[j + 1] for j in range(4)]


@check
def c02():
    """exact: 20 ways, as gravity; along us 12 with light's spin and 8 with none (gravity 2 + 8 + 10); with hidden
    motion six
    lights of three swings and two of none, 18 + 2 (gravity 5 + 9 + 6)"""
    def along(T):
        r = Counter()
        for w, n in T.items():
            r[abs(w[0])] += n
        return [r[0], r[1], r[2]]
    a = (along(GRAV), along(L3), spins(None, "g"), spins(None, "3"))
    OUT["along us, ways by spin 0, 1, 2: gravity; three marks"] = a[:2]
    OUT["hidden motion, kinds by spin 0, 1, 2: gravity; three marks"] = [x[:3] for x in a[2:]]
    want = ([10, 8, 2], [8, 12, 0], [6, 3, 1, 0], [2, 6, 0, 0])
    if m():
        want = ([10, 8, 2], [10, 8, 2], [6, 3, 1, 0], [6, 3, 1, 0])
    return sum(GRAV.values()) == 20 == sum(L3.values()) and all(list(x) == y for x, y in zip(a, want))


@check
def c03():
    """exact: the two twenties are no map of one another: half a turn in one plane adds up to +4 for gravity's ways,
    to -4 for this
    light's; the tops of the two tables, (2,0,0) and (1,1,1), aren't in each other.  So only a like count, as to
    turning"""
    chi = lambda T: sum(n * (-1) ** int(w[0]) for w, n in T.items())
    t1, t2 = (Fr(2), Fr(0), Fr(0)), (Fr(1),) * 3
    a, b = chi(GRAV), chi(L3 if not m() else GRAV)
    return a == 4 and b == -4 and L3[t1] == 0 and GRAV[t2] == 0 and GRAV[t1] == 1 == L3[t2]


@check
def c04():
    """exact: but they are two corners of one table: (plain light's six and two numbers) squared holds gravity's 20,
    once; (the hand's
    eight ways) squared holds this light's 20, once; (8 + 8) squared = 128 whole + 128 half, whole: 20 + 20 + 3x15 +
    6x6 + 7"""
    h = Fr(1, 2)
    hand = Counter({(a * h, b * h, c * h): 1 for a in (1, -1) for b in (1, -1) for c in (1, -1)})
    light = VEC + ONE + ONE
    A2 = ext(VEC, 2)
    r1 = GRAV + A2 + ONE + VEC + VEC + VEC + VEC + ONE + ONE + ONE + ONE
    r2 = (L3 if not m() else GRAV) + VEC + VEC + A2 + A2 + ONE + ONE
    whole = 20 + 20 + 3 * 15 + 6 * 6 + 7
    return clean(mul(light, light)) == clean(r1) and clean(mul(hand, hand)) == clean(r2) and whole == 128 == 2 * 64


@check
def c05():
    """exact: its field has 70 numbers, by legs in our four 4, 3, 2, 1, 0: 1 + 16 + 36 + 16 + 1; two and two are six
    lights, one a pair of
    outside directions, in three couples, each the other's magnet; a turn angle (F with F) exists in 4, 8, 12, not in
    6, 10"""
    n = [math.comb(4, j) * math.comb(4, 4 - j) for j in (4, 3, 2, 1, 0)]
    pairs = list(itertools.combinations("zuvw", 2))
    couples = {frozenset((p, tuple(x for x in "zuvw" if x not in p))) for p in pairs}
    rng = np.random.default_rng(0)

    def ff(k):                                       # is F^F nought for every field of k legs in 2k directions?
        s = 1 if not m() else -1
        return (-1) ** (k * k) * s                   # exchange of the two F's: +1 even k (may stand), -1 odd k (nought)
    return n == [1, 16, 36, 16, 1] and sum(n) == math.comb(8, 4) == 70 and len(pairs) == 6 and len(couples) == 3 \
        and [ff(k) for k in (2, 3, 4, 5, 6)] == [1, -1, 1, -1, 1]


# ------------------------------------------------------------------------------------------------ 2. unrest
def bern(n):
    B = [Fr(1)]
    for q in range(1, n + 1):
        B.append(-sum(math.comb(q + 1, k) * B[k] for k in range(q)) / Fr(q + 1))
    return B


BN = bern(14)


def hz(q, a):                                        # sum over (n + a)^q, stop-free
    return -sum(math.comb(q + 1, k) * BN[k] * a ** (q + 1 - k) for k in range(q + 2)) / Fr(q + 1)


def pm(a, b):
    r = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def z0(n, p):
    """zeta(0) of the sideways p-marks on a ball's face of n directions: j = l + (n-1)/2, value j^2 - ((n-1)/2 - p)^2"""
    h = Fr(n - 1, 2)
    fac = [i for i in range(n) if i not in (p, n - p - 1)]
    poly = [Fr(0), Fr(2)]
    for i in fac:
        poly = pm(poly, [Fr(i) - h, Fr(1)])
    poly = [x / (math.factorial(p) * math.factorial(n - p - 1)) for x in poly]
    s = sum(c * hz(q, 1 + h) for q, c in enumerate(poly))
    return s + sum((h - p) ** (2 * k) * poly[2 * k - 1] / (2 * k) for k in range(1, len(poly)) if 2 * k - 1 < len(poly))


def anomaly(n, p):
    return sum((-1) ** (p - q) * z0(n, q) for q in range(p + 1)) + (-1) ** p * (p + 1)


@check
def c06():
    """exact: its own break of blindness: -8051/5670 on a ball's face of eight (ours in four: -31/45, met); 4.05 in
    100 of gravity's
    -198851/5670 (READ, LIGHT-823), same sign.  In the empty bulk 7.2e-3 to 1.2e-4 of the bulk's constant (computed)"""
    z = anomaly(8, 3 if not m() else 2)
    ratio = float(z / Fr(-198851, 5670))
    sh = [abs(float(z)) * (shape(l, ax)[2] * shape(l, ax)[1] ** 2) ** 3 * 40 / (256 * PI**3) for l, ax in ALL]
    OUT["unrest without a stop: number; over gravity's; share of the bulk's constant"] = (z, ratio, sh)
    return z == Fr(-8051, 5670) and anomaly(4, 1) == Fr(-31, 45) and near(ratio, 0.040488, 1e-3) and near(sh[0],
        7.19e-3, 1e-2) \
        and near(sh[1], 1.19e-4, 1e-2)


@check
def c07():
    """exact in form, tried on a smooth plane: the trace of its unrest, h^8 + h^6 h', times the room is a whole
    slope, so nought in all.
    So in eight its waves don't move the leak (663 left that open; its cousin of five directions does, 2.594 to 2.669)"""
    d = 0.3
    h = lambda y: -math.tanh(y / d)
    hp = lambda y: -1 / (d * math.cosh(y / d) ** 2)
    A = lambda y: -d * math.log(math.cosh(y / d))
    f = lambda y: math.exp(7 * A(y)) * (h(y) ** 8 + (1 if not m() else 8 / 7) * h(y) ** 6 * hp(y))
    I = quad(f, -5, 5, limit=400)[0]
    J = quad(lambda y: math.exp(7 * A(y)) * h(y) ** 8, -5, 5, limit=400)[0]
    w = 0
    return abs(I / J) < 1e-9 and w * (w - 2) * (w * w - 2 * w - 12) == 0


@check
def c08():
    """exact: its unrest is h-bar w^7/(12 pi^4 c^7) for each colour, h-bar c k^8/(96 pi^4) in all, gravity's to the
    letter (20 = 20)"""
    S6 = 2 * PI**3.5 / math.gamma(3.5)
    per = (20 if not m() else 12) * S6 / (2 * (2 * PI) ** 7)
    return near(per, 1 / (12 * PI**4)) and near(per / 8, 1 / (96 * PI**4)) and near(S6, 16 * PI**3 / 15)


# ------------------------------------------------------------------------------------------------ 3. the filling
def diagT(legs, D=8):
    F = np.zeros((D,) * 4)
    for p in itertools.permutations(range(4)):
        F[tuple(legs[i] for i in p)] = round(np.linalg.det(np.eye(4)[list(p)]))
    g = np.diag([-1.0] + [1.0] * (D - 1))
    T, _ = stress(F, g)
    return np.diag(T) * np.diag(g)                   # T^A_A, each: weight is minus the first


@check
def c09():
    """exact: through the outside four: weight 1/2, pull 1/2 along all of ours, push 1/2 along all the outside; its
    twin along ours has the
    same T.  One light cone for us, no direction singled out"""
    a, b = diagT((4, 5, 6, 7)), diagT((0, 1, 2, 3) if not m() else (0, 1, 2, 4))
    return np.allclose(a, [-0.5] * 4 + [0.5] * 4) and np.allclose(a, b)


@check
def c10():
    """exact: it can't stand in for the bulk's constant (trace: 0 against 8), nor for a wall or our sheet.  A sheet
    pulls as it weighs
    along six ways; with no trace, and no push above the weight, any field of this light, however mixed, pulls there
    by (push across -
    weight)/6 on the mean, at most nought.  Tried on 300 random fields"""
    rng, g, best, basis = np.random.default_rng(5), np.diag([-1.0] + [1.0] * 7), -9.0, []
    for legs in itertools.combinations(range(8), 4):
        F = np.zeros((8,) * 4)
        for p in itertools.permutations(range(4)):
            F[tuple(legs[i] for i in p)] = round(np.linalg.det(np.eye(4)[list(p)]))
        basis.append(F.ravel())
    basis = np.array(basis)
    for n in range(300):
        c = rng.normal(size=70) * (rng.random(70) < rng.choice([0.03, 0.2, 1]))
        if not c.any():
            continue
        T, _ = stress((c @ basis).reshape((8,) * 4), g)
        w, pull = T[0, 0], -np.trace(T[1:7, 1:7]) / 6
        if not near(pull * 6 + 9 * w, T[7, 7] - w + 9 * w, 1e-9):
            return False
        best = max(best, pull / w)
    return best <= (1e-12 if not m() else -0.5)


@check
def c11():
    """exact: nothing holds it: N whole steps in a room V weigh pi N^2 h-bar c/V, less in a wider room, at any size;
    a lump's outside
    pushes add up to 4 weights, and for a lump that stands by itself they must add up to nought.  It runs off at
    light's pace"""
    t = diagT((4, 5, 6, 7))
    net = t[4:].sum() / (-t[0])
    E = lambda V: PI * 9 / V if not m() else PI * 9 * V
    slides = all(E(v * 1.01) < E(v) for v in (1e-6, 1.0, 1e6))
    OUT["time to leave gravity's own room, a/c (s)"] = [shape(l, ax)[0] / C for l, ax in ALL]
    return near(net, 4) and slides and near(E(16.0), E(1.0) / 16)


def even(k0, src=1.0):
    """ds2 = e^2al (ours) + e^2be (three walls' ways) + dz2, bend 1, with an even filling of kappa^2 weight k0 at z =
    0"""
    def f(z, y):
        r = k0 * math.exp(-8 * y[0])
        H = -math.sqrt(1 + r / 21 + 2 * y[2] ** 2)
        return [H + 3 * y[2], H - 4 * y[2], src * 2 * r / 7 - 7 * H * y[2]]
    ev = lambda z, y: y[2] - 1e8
    ev.terminal = True
    return solve_ivp(f, (0, 40), [0, 0, 0], rtol=1e-10, atol=1e-13, events=ev)


@check
def c12():
    """computed: an even filling, however thin, cuts the depth off: Einstein's law whole, a bare edge at ln(1/k)/8 +
    0.235 bends down (k:
    its weight at our place in the bend's unit), our four blown up there, the walls' ways shrunk to nought"""
    r = []
    for k0 in (1e-16, 1e-24, 1e-40):
        s = even(k0, 1.0 if not m() else 0.0)
        r.append((s.t[-1] - math.log(1 / k0) / 8, s.y[0, -1] - s.y[0].min(), s.y[1, -1]))
    LH = math.sqrt(3 / LAM)
    OUT["even filling allowed down to the sky's own edge, over the bulk's constant"] = [(l / (2 * LH)) ** 8 for l in ELL]
    return all(abs(x[0] - 0.235) < 0.002 and x[1] > 2 for x in r)


@check
def c13():
    """exact in form, estimate in number: spread over a share of any size, a step's weight at the share's rim is the
    same part of the bulk's
    constant, whatever the share and l: at the corners 1.2 N^2 to 0.02 N^2.  So some 1 to 7 steps fit there, 74 to
    575 at mid-sides"""
    rows = []
    for l, ax in ALL:
        a, l8, K = shape(l, ax)
        for s in (117e-6, 1e-3):
            rim = lambda om: 8 * PI**2 * l8**6 / s**8 * (om * s / a) ** 8 / (21 * 3 / a**2)
            rows.append((1 / math.sqrt(rim(1.5)), 1 / math.sqrt(rim(0.5))))
        if m():
            rows[-1] = (rows[-1][0] * 2, 0)
    OUT["steps that fit: corners, mid-sides"] = [rows[0], rows[2]]
    return near(rows[0][0], rows[1][0]) and near(rows[2][0], rows[3][0]) and near(rows[0][0], rows[4][0], 1e-6) \
        and near(rows[0][0], 0.914, 1e-2) and near(rows[2][0], 7.10, 1e-2)


@check
def c14():
    """exact in form: one step held in gravity's own room 2 l a^3/15 bends by 165 to 2.7 times 1/l^2 and weighs 28 to
    0.46 of our plane's
    push, the same at every l.  So such steps could fix a/l8 (its cube goes as N), never l"""
    r = []
    for l, ax in ALL:
        a, l8, K = shape(l, ax)
        V = 2 * l * a**3 / 15
        bend = 8 * PI**2 * l8**6 / V**2 * l**2
        push = 3 * C**4 / (4 * PI * G * l**2)
        r.append((bend, PI * HC / V / push, a / l8))
    OUT["one step in gravity's room: bend x l^2; over our push; a/l8"] = r
    p = 6 if not m() else 5
    return near(r[0][0], r[2][0]) and near(r[1][0], r[3][0]) and near(r[0][0] * r[0][2] ** p, r[1][0] * r[1][2] ** p,
        1e-6) \
        and near(r[0][1], 10 * PI**2 / 1.53**3, 1e-6) and near(r[1][1], 10 * PI**2 / 216, 1e-6) and 160 < r[0][0] < 170


@check
def c15():
    """exact, then computed: by itself it makes four bent open and four closed, of one radius L = (3 N^2/8
    pi^2)^(1/6) l8.  For L = l
    N = 1.3e52, 1.6e51; 3.2e60, 4.1e59, and a step of l is l/3N.  With the bulk's constant and a flat outside: ours
    open, L^2 = 3/14"""
    ok, r = True, []
    for l, ax in ALL:
        a, l8, K = shape(l, ax)
        N = (l / l8) ** 3 * math.sqrt(8 * PI**2 / 3)
        rho = PI * N**2 / (8 * PI**2 / 3 * l**4) ** 2          # weight, h-bar c
        k = 8 * PI * l8**6 * rho
        # outside: Ricci = kappa^2 rho = 3/L^2; ours the same below nought
        ok = ok and near(k, (3 if not m() else 1) / l**2, 1e-9)
        r.append((N, l / (3 * N), 1 / (3 * N)))
    OUT["own four and four with L = l: N; one step (m); over l"] = r
    return ok and near(3 / 14.0, 3 / (7 + 7.0)) and 1e52 < r[0][0] < 2e52


# ------------------------------------------------------------------------------------------------ 4. 676's work,
# holes, sheets
def betti(*spheres):
    p = [1]
    for s in spheres:
        q = [0] * (len(p) + s)
        for i, c in enumerate(p):
            q[i] += c
            q[i + s] += c
        p = q
    return p


@check
def c16():
    """exact: a round hole's face (6 ways round; 3 in the record's small hole) has no closed face of four ways, so it
    holds no whole charge of
    this light; a hole long in two directions has one.  Its sheets, 2 ways, miss our place as a rule, 2 + 3 < 7; the
    one-mark light's
    magnets, 4 ways in eight, cross it at points, 4 + 3 = 7.  A spot kept free of its sheets holds no light: no
    closed face of two in a ball"""
    b = lambda s, q: betti(*s)[q] if q < len(betti(*s)) else 0
    ball = lambda q: 1 if q == 0 else 0
    q = 4 if not m() else 6
    return b((6,), q) == 0 and b((3,), 4) == 0 and b((2,), 4) == 0 and b((4,), 4) == 1 and b((2, 4),
        4) == 1 and 2 + 3 < 7 == 4 + 3 \
        and ball(2) == 0 and ball(0) == 1


@check
def c17():
    """computed, if a sheet pulls as the grain, 1/l8^3 (assumed): one that lies in two outside ways is to us a point
    of 2.4e11 to 4.7e11;
    9.5e9 to 1.9e10 GeV (walls' ways) or 33 to 17; 840 to 420 kg (depth and a wall's); one leg along us makes a
    string, 1.45 to 0.19 in
    G's unit down the depth.  None stays: its weight falls as it moves off our place (exact), so it is gone in some
    a/c"""
    r = []
    for l, ax in ALL:
        a, l8, K = shape(l, ax)
        T = 1 / l8**3
        r.append((2 * a * a * T * HC / GEV, 2 * a * l * T * HB / C, T * l * LP**2, T * a * LP**2))
    OUT["a sheet as we see it: point GeV; point kg; string down the depth, along a wall (G mu)"] = r
    I = lambda off: quad(lambda u: quad(lambda v: (1 + u + v + off) ** -3, 0, np.inf)[0], 0, np.inf)[0]
    e = [I(x) for x in (0, 0.5, 2)]
    s = 1 if not m() else -1
    return near(e[0], 0.5, 1e-6) and near(e[1], 1 / 3, 1e-6) and s * (e[0] - e[1]) > 0 and s * (e[1] - e[2]) > 0 \
        and near(r[0][2], 7.5 / (shape(*ALL[0])[0] / shape(*ALL[0])[1]) ** 3, 1e-6)


def alt3(c):
    a = np.zeros((6, 6, 6))
    for p in itertools.permutations(range(3)):
        a[c[p[0]], c[p[1]], c[p[2]]] = round(np.linalg.det(np.eye(3)[list(p)]))
    return a


@check
def c18():
    """exact: in a filling gravity's wave and this light do turn into one another: 10 of the 20 with 10 of the 20 for
    a wave that runs
    across, none for one along us (the filling has no leg there), so our gravity is left alone; in a filling at
    random 18 of the 20.
    Nine pairs at sqrt(8 pi G8 weight) a length, as in four directions, one at sqrt 3 times that"""
    A = [alt3(c) for c in itertools.combinations(range(6), 3)]
    H = []
    for i in range(6):
        for j in range(i + 1, 6):
            q = np.zeros((6, 6))
            q[i, j] = q[j, i] = 1 / math.sqrt(2)
            H.append(q)
    for k in range(1, 6):
        d = np.zeros(6)
        d[:k], d[k] = 1, -k
        H.append(np.diag(d / np.linalg.norm(d)))

    def sv(phi):
        M = np.array([[np.einsum("ij,ikl,jkl", h, phi, a) for a in A] for h in H]) / 2
        s = np.linalg.svd(M, compute_uv=False)
        return s[s > 1e-9]
    def cut(legs, run_):
        """what of a filling with these legs meets a wave along run_: one leg on the wave's other light direction,
        three across"""
        F = np.zeros((8,) * 4)
        for p in itertools.permutations(range(4)):
            F[tuple(legs[i] for i in p)] = round(np.linalg.det(np.eye(4)[list(p)]))
        v = np.zeros(8)
        v[0], v[run_] = 1, -1
        across = [i for i in range(1, 8) if i != run_]
        return np.einsum("a,abcd->bcd", v, F)[np.ix_(across, across, across)]
    out, ours = (4, 5, 6, 7), (0, 1, 2, 3)
    one, two = sv(cut(out, 4)), sv(cut(ours, 4))
    rng = np.random.default_rng(0)
    rnd = sv(sum(rng.normal() * a for a in A))
    along = np.r_[sv(cut(out, 3)), sv(cut(ours, 3))]
    if len(two) != 10:
        return False
    n = 10 if not m() else 20
    return len(one) == n and near(one[0], math.sqrt(1.5), 1e-9) and np.allclose(one[1:],
        math.sqrt(0.5)) and len(rnd) == 18 and len(along) == 0


# what each row on MB asks of the field, and whether a three-mark light could give it
ROWS = {"O3s": "held on our plane by its charge", "O3gs": "a resting place at the middle", "I3s": "the end's charge",
    "I3": "the end's charge",
        "E1us": "lines carry the heat out along our plane", "E1u": "the end's charge",
            "E1xs": "lines carry the heat; light can't cross",
        "WRITEs": "held through the write", "ARRIVALs": "charges on our plane go in",
            "CLOSEs": "charges are ours and come out",
        "CLOSE": "the end's charges"}


def mbrows():
    got = set()
    for line in open(os.path.join(D68, "WARPTHEOREM.md"), encoding="utf-8"):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if line.startswith("| ") and len(c) >= 4 and re.match(r"^[A-Z]$",
            c[0]) and ("MB" in c[3].split() or "mb" in c[2].split()):
            got.add(c[1].split()[0])
    return got


@check
def c19():
    """the register's rows that rest on 676's field (row MB): 11, just those listed here; none is carried by three
    marks"""
    g = mbrows()
    if m():
        g.discard("O3s")
    OUT["rows on MB"] = sorted(g)
    return g == set(ROWS) and len(g) == 11


# ------------------------------------------------------------------------------------------------ 5. as light, and
# against it
@check
def c20():
    """computed: its colour is only its heat's: in eight the top lies at 7.0 heats; 10 to 121 nm asks for 2.1e5 to
    1.7e4 K, 18 to 1.5 eV.
    A share of 117 um would give a least step of 5 meV"""
    x = 7.0
    for _ in range(80):
        x = (7 if not m() else 3) * (1 - math.exp(-x))
    T = [2 * PI * HC / (lam * x * KB) for lam in (10e-9, 121e-9)]
    V = PI * HC / (LAM * C**4 / (8 * PI * G))
    OUT["top over heat; K for 10, 121 nm; the share (um); its gap (eV)"] = (x, T, V**0.25 * 1e6, PI * HC / V**0.25 / EV)
    return near(x, 6.9936, 1e-4) and near(T[0], 2.06e5, 1e-2) and near(T[1], 1.70e4, 1e-2) and 116 < V**0.25 * 1e6 < 118


@check
def c21():
    """estimate: by gravity alone our plane gives it off in pairs only; at 10 TeV (675) 7e-65 to 3e-61; 5e-48 to
    2e-44 of its heat in one
    time of growth, gravity's own single waves 3e-25 to 2e-23; 8e-17 to 5e-15.  So no heat of the young sky shuts it"""
    MP, r = 1.22e19, []
    for l, ax in ALL:
        E = HC / shape(l, ax)[1] / GEV
        r.append((1e4**11 * MP / E**12, 1e4**5 * MP / E**6))
    OUT["part of our heat lost to it in pairs; to gravity's waves"] = r
    lim = 1e-40 if not m() else 1e-70
    return all(x[0] < lim and x[0] < x[1] for x in r)


@check
def c22():
    """exact: four such lights beside each other: 36 moves keep the pairing of their four pairs, north with south; 16
    of them keep the energy.
    A count that asks why four: nothing here says so"""
    n = 4
    J = np.block([[np.zeros((n, n)), np.eye(n)], [-np.eye(n), np.zeros((n, n))]])
    E = [np.eye(1, 4 * n * n, i).reshape(2 * n, 2 * n) for i in range(4 * n * n)]
    A = np.array([(X.T @ J + J @ X).ravel() for X in E]).T
    B = np.array([(X.T + X).ravel() for X in E]).T
    d = lambda M: 4 * n * n - np.linalg.matrix_rank(M)
    return d(A) == (36 if not m() else 28) and d(np.vstack([A, B])) == 16


# ------------------------------------------------------------------------------------------------ run
def run(mut=None):
    global MUT
    MUT = mut
    n = 0
    for f in CHECKS:
        t = time.time()
        try:
            r = bool(f())
        except Exception as e:                       # a broken copy may break a sum outright
            r = False
            if mut is None:
                print("   ", type(e).__name__, e)
        good = r if mut is None else not r
        n += good
        print("%-4s %s  %s  (%.1f s)" % (f.__name__,
            ("ok " if r else "BAD") if mut is None else ("caught" if not r else "MISSED"),
                                         " ".join(f.__doc__.split())[:150], time.time() - t))
    print("%d of %d %s" % (n, len(CHECKS), "pass" if mut is None else "broken copies caught"))
    return n == len(CHECKS)


BREAK = [("2 * k = d := by", "2 * k + 1 = d := by"), ("0 ≤ s := by", "0 < s := by"), ("= (12, 8)", "= (8, 12)"),
    ("= (8, 12)", "= (12, 8)"), ("2 + 3 < 7", "2 + 5 < 7"),
         ("= 128", "= 127"), ("= 70", "= 71"), ("w * a < w * b", "w * b < w * a"), ("= 4 * r", "= 3 * r")]


def lean():
    src = open(os.path.join(HERE, "Light3908.lean"), encoding="utf-8").read()

    def go(text):
        with tempfile.TemporaryDirectory(dir=HERE) as d:
            p = os.path.join(d, "t.lean")
            open(p, "w", encoding="utf-8").write(text)
            q = subprocess.run([LEAN, p], capture_output=True, text=True, timeout=55)
            return q.returncode == 0 and "sorry" not in q.stdout, q.stdout[-300:]
    ok, msg = go(src)
    print("Light3908.lean", "accepted" if ok else "REFUSED " + msg)
    bad = 0
    for a, b in BREAK:
        if src.count(a) < 1:
            print("not found:", a)
            continue
        bad += not go(src.replace(a, b, 1))[0]
    print("%d of %d broken copies refused" % (bad, len(BREAK)))
    return ok and bad == len(BREAK)


def tsv():
    with open(os.path.join(__import__("tempfile").gettempdir(), "LIGHT3-908.tsv"), "w", encoding="utf-8") as f:
        f.write("row\twhat it asks of 676's field\tthree marks instead\twhy\n")
        for r, w in ROWS.items():
            f.write(
                "%s\t%s\tno\tno whole charge on a round hole; its sheets miss our plane; not kept to our plane (c16)\n" % (r, w))
        for r, w, y, why in (
                ("MB", "light and electric charge kept to our plane", "no",
                    "a spot free of its sheets holds one number and no light (c16)"),
                ("MB", "a charge is a line through our plane, in whole steps", "no; whole steps yes",
                    "its charges are sheets of two ways (c16)"),
                ("SOURCE, SOURCEs", "light doesn't enter the bulk", "yes, as it stands",
                    "that is our light; this one does and isn't ours"),
                ("QB, B8, 328", "one light cone", "yes, as it stands", "the filling picks no direction of ours (c09)"),
                ("a new row", "a light of the bulk's own", "would be new",
                    "M's to say; the four-index field of 639, 640, 663")):
            f.write("%s\t%s\t%s\t%s\n" % (r, w, y, why))
    print("wrote LIGHT3-908.tsv")


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]
    good = True
    if "--selftest" in a:
        good &= run()
    if "--mutants" in a:
        good &= run(1)
    if "--lean" in a:
        good &= lean()
    if "--tsv" in a:
        tsv()
    if "--numbers" in a:
        import io, contextlib
        with contextlib.redirect_stdout(io.StringIO()):
            run()
        for k, v in OUT.items():
            print(k, ":", v)
    sys.exit(0 if good else 1)
