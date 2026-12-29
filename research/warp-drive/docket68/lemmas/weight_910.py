#!/usr/bin/env python3
"""WEIGHT-910: what rules the sharing at the README's hole once its weight is there (item 910).  Own code; no search.

One arrangement, held fixed for the sum: the hole of five directions, f = 1 - 1/r^2 (r in the hole's radius, one
clock = r/c, the clock's pull 1).  x = r + ln((r-1)/(r+1))/2 is light's own measure; a wave with turning number l obeys
psi'' (time) = psi'' (x) - V psi, V = f q(l, r)/r^2.  Rule: a half's state is exp(-sum weight x energy); 2 pi: a round.
Numbers in pairs: smallest; largest ell.
--selftest: one line a check;  --mutants: each check broken once must fail;  --numbers: the longer sums, to the .tsv;
nothing: selftest and what the page quotes.
"""
import cmath
import itertools
import json
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
MUT = None
OUT = {}
L2 = math.log(2)
HB, C, KB, EV, G = 1.054571817e-34, 2.99792458e8, 1.380649e-23, 1.602176634e-19, 6.67430e-11
ELL = (0.667e-9, 10.607e-6)
NBITS = 2.5e28
WRITE = (2.7e-7, 2.8e-4)                      # s, the record's quick write (EDGE-850, CHECK-EDGE-850)
LIFE = ((0.29e-6, 0.58e-6), (0.29e-3, 0.58e-3))   # s, the hole's life when nobody feeds it (the same)


def m(x):
    return MUT == x


def hole(ell):
    g5 = G * ell
    r = (NBITS * L2 * 4 * g5 * HB / C**3 / (2 * math.pi**2)) ** (1 / 3)
    l5 = (g5 * HB / C**3) ** (1 / 3)
    return dict(r=r, E=3 * math.pi * C**4 * r * r / (8 * g5), l5=l5, clock=r / C, T=HB * C / (2 * math.pi * r))


H = [hole(e) for e in ELL]


# ---------------------------------------------------------------- the hole's wave laws
def q(kind, l, r):
    """T: a plain wave, and gravity's own kind T;  V, S: gravity's other two (laws recalled, tried in w4)"""
    x = 1 / r**2
    if kind == "T":
        return l * (l + 2) + 0.75 + 2.25 * x
    if kind == "V":
        return l * (l + 2) + 0.75 - 6.75 * x
    mm = l * (l + 2) - 3
    b = mm + 6 * x
    return (1296 * x**3 + 12 * (52 * mm - 12) * x**2 - 36 * (12 - mm) * mm * x + 16 * mm**3 + 60 * mm**2) / (16 * b * b)


DEG = {"S": lambda l: (l + 1) ** 2, "V": lambda l: 2 * l * (l + 2), "T": lambda l: 2 * (l - 1) * (l + 3)}


def x_of_r(r):
    return r + 0.5 * math.log((r - 1) / (r + 1))


def r_of_x(x):
    """r and r - 1 from light's own measure"""
    x = np.asarray(x, float)
    y = np.where(x < 1, 2 * (x - 1), np.log(np.maximum(x, 1.0)))
    for _ in range(60):
        e = np.exp(np.minimum(y, 50))
        g = y - np.log(e + 2) + 2 * (1 + e) - 2 * x
        y = y - np.clip(g / (1 - e / (e + 2) + 2 * e), -3, 3)
    return 1 + np.exp(y), np.exp(y)


def push(kind, l, rho):
    """the same law on a level sheet: psi_tt = psi_yy - U psi, with rho^2 = y^2 - t^2 = exp(2x): U = V/rho^2"""
    r, _ = r_of_x(np.log(np.maximum(rho, 1e-12)))
    return (r + 1) ** 2 * np.exp(-2 * r) / r**4 * q(kind, l, r)


# ---------------------------------------------------------------- shares
def spreads(X, P):
    L = np.linalg.cholesky(X)
    return np.sqrt(np.clip(np.linalg.eigvalsh(L.T @ P @ L), 0.25, None))


def ent(X, P):
    nu = spreads(X, P)
    a, b = nu + 0.5, np.where(nu - 0.5 > 1e-15, nu - 0.5, 1e-300)
    return float(np.sum(a * np.log(a) - b * np.log(b))) / L2


def proper(X, P, n):
    """the usual mark of sharing proper (log-negativity, bits) between the first n sites and the rest"""
    s = np.r_[np.ones(n), -np.ones(len(X) - n)]
    L = np.linalg.cholesky(X)
    nu = np.sqrt(np.clip(np.linalg.eigvalsh(L.T @ (s[:, None] * P * s) @ L), 1e-30, None))
    return float(-np.sum(np.log(np.minimum(2 * nu, 1)))) / L2


def pair(xa, pa, xc, pc, xb, pb):
    X, P = np.block([[xa, xc], [xc.T, xb]]), np.block([[pa, pc], [pc.T, pb]])
    return ent(xa, pa) + ent(xb, pb) - ent(X, P), proper(X, P, len(xa))


def wave_bits(w):
    """bits that one wave shares across the face; w: its energy in hbar a clock"""
    n = 1 / math.expm1(2 * math.pi * w)
    return ((n + 1) * math.log(n + 1) - n * math.log(n)) / L2


# ---------------------------------------------------------------- 1. the hole and its clock
def w1():
    """the record's hole: E, r, its bits; wide against the walls' reach and the bulk's grain, narrow against ell: so the
    hole counts five directions (time and four), for both ell"""
    OUT["r m; E J; l5 m; clock s"] = [(h["r"], h["E"], h["l5"], h["clock"]) for h in H]
    OUT["heat GeV; a bit's weight GeV"] = [(h["T"] / EV / 1e9, h["T"] * L2 / EV / 1e9) for h in H]
    OUT["r/ell; 6 l5/r; r/l5"] = [(h["r"] / e, 6 * h["l5"] / h["r"], h["r"] / h["l5"]) for h, e in zip(H, ELL)]
    ok = abs(H[0]["r"] / 8.5e-18 - 1) < 0.01 and abs(H[1]["r"] / 2.1e-16 - 1) < 0.03
    ok &= abs(H[0]["E"] / 1.5e19 - 1) < 0.04 and abs(H[1]["E"] / 6.1e17 - 1) < 0.02
    wide = 1e-7 if not m("w1") else 1e-9
    return ok and all(6 * h["l5"] / h["r"] < wide and h["r"] / e < 1e-7 for h, e in zip(H, ELL))


def w2():
    """exact: the clock's pull at the face is 1/r; the same at every depth of the walls (one factor on all drops out),
    and on any still sheet that runs through the face, however it is bent: so planes, thin or made by a field, keep it"""
    r, F, b = sp.symbols("r F b", positive=True)
    f = 1 - 1 / r**2
    bare = sp.limit(sp.diff(f, r) / 2, r, 1)
    walls = sp.limit(sp.diff(f / F**2, r) / 2 / sp.sqrt((f / F**2) * (1 / (f * F**2))), r, 1)
    bend = b if not m("w2") else b / sp.sqrt(f)       # broken: a sheet that is torn at the face
    sheet = sp.limit(sp.diff(f, r) / 2 / sp.sqrt(f * (1 / f + r**2 * bend**2)), r, 1)
    return bare == 1 and sp.simplify(walls - 1) == 0 and sp.simplify(sheet - 1) == 0


def w3():
    """exact: on the level sheet the push hangs on y^2 - t^2 alone; a boost leaves such a law alone: what is left over is
    nought.  The hole's clock IS that boost.  A push that hangs on y (904's bent depth) leaves something over"""
    t, y = sp.symbols("t y")
    U, w = sp.Function("U"), sp.Function("w")(t, y)
    arg = y**2 - t**2 if not m("w3") else y
    law = lambda g: -sp.diff(g, t, 2) + sp.diff(g, y, 2) - U(arg) * g
    B = lambda g: y * sp.diff(g, t) + t * sp.diff(g, y)
    left = sp.simplify((B(law(w)) - law(B(w))).doit())
    # finite at the face: U(0) = 4 e^-2 q(l, 1)
    fin = [float(push(k, l, 1e-7)) / (4 * math.exp(-2) * q(k, l, 1.0)) for k, l in (("T", 0), ("S", 2), ("V", 2))]
    return left == 0 and all(abs(v - 1) < 1e-6 for v in fin)


def tone(kind, l, w):
    from scipy.integrate import solve_ivp

    def rhs(s, Y, a, b):
        r = a + (b - a) * s
        f = 1 - 1 / r**2
        return [(b - a) * Y[1] / f, (b - a) * (f / r**2 * q(kind, l, r) - w * w) * Y[0] / f]

    y, s = 1e-3, -1j * w / 2
    c = (2 * q(kind, l, 1.0) + 6 * s * s + 6 * s * (s + 1)) / (4 * (s + 1) ** 2 + w * w)
    near = [y**s * (1 + c * y), 2 * s * y**s - 3 * s * y ** (s + 1) + 2 * c * (s + 1) * y ** (s + 1)]
    A = solve_ivp(rhs, (0, 1), np.array(near, complex), args=(1 + y, 2.0), rtol=1e-8, atol=1e-13).y[:, -1]
    r = 2.0 + 25 * cmath.exp(0.6j)
    lam = l * (l + 2) + 0.75
    a1 = 1j * lam / (2 * w)
    a2 = (lam - 2) * a1 * 1j / (4 * w)
    ld = 1j * w + (-a1 / r**2 - 2 * a2 / r**3) / (1 + a1 / r + a2 / r**2)
    Z = solve_ivp(rhs, (0, 1), np.array([1.0, ld], complex), args=(r, 2.0), rtol=1e-8, atol=1e-13).y[:, -1]
    return A[1] / A[0] - Z[1] / Z[0]


def w4():
    """gravity's three laws round the hole of five are the right ones: their slowest tones come out as in print (1.5106 -
    0.3575i, 1.1340 - 0.3275i, 0.9477 - 0.2561i, recalled); and none has a push below nought from l = 2 on"""
    ok = True
    for k, z in (("T", 1.5106 - 0.3575j), ("V", 1.1340 - 0.3275j), ("S", 0.9477 - 0.2561j)):
        ll = 2
        a, b = z * 1.01, z * 0.995
        if m("w4") and k == "S":
            a, b, k = z * 1.01, z * 0.995, "V"            # broken: a wrong law for the third kind
        fa, fb = tone(k, ll, a), tone(k, ll, b)
        for _ in range(8):
            if abs(b - a) < 1e-6:
                break
            a, fa, b = b, fb, b - fb * (b - a) / (fb - fa)
            fb = tone(k, ll, b)
        ok &= abs(b - z) < 2e-4
    r = np.linspace(1, 60, 6000)
    return ok and all(np.min(q(k, l, r)) > 0 for k in "TVS" for l in range(2, 12))


def half_state(U, n, R=4.5):
    """the lowest, smooth state on the line t = 0 of a level sheet with a push U(rho): run in from far below in imaginary
    time, on a grid; no clock and no warmth is put in"""
    h = R / n
    ys = -R + h * (np.arange(2 * n) + 0.5)
    N = 2 * n
    D = (np.diag(np.full(N, 2.0)) - np.diag(np.ones(N - 1), 1) - np.diag(np.ones(N - 1), -1)) / h**2
    w, E = np.linalg.eigh(D)
    s, dy = np.sqrt(w), R / (2 * n)
    T, Ti = (E * (s * np.tanh(s * dy))) @ E.T, (E * (np.tanh(s * dy) / s)) @ E.T
    W, one = (E * s) @ E.T, np.eye(N)
    for i in range(2 * n):
        u = np.diag(U(np.sqrt(ys**2 + (-R + (i + 0.5) * dy) ** 2)) * dy / 2)
        W = W + u
        W = np.linalg.solve(one + W @ Ti, W + T)
        W = (W + W.T) / 2 + u
    return np.linalg.inv(W) / 2, W / 2, ys, h


def odds_clock(kind, l, n, turn=1.0):
    U = lambda rho: (push(kind, l, rho) if kind else 1.0 + 0 * rho) + 0.5 * rho**2    # a round bowl ends the grid
    X, P, ys, h = half_state(U, n)
    R = slice(n, None)
    N = 2 * math.pi * turn * h * (np.arange(n) + 0.5)
    b = 2 * math.pi * turn * np.arange(0, n + 1) / h
    M = np.diag(b[:-1] + b[1:] + N * U(ys[R])) - np.diag(b[1:-1], 1) - np.diag(b[1:-1], -1)
    r = np.sqrt(N)
    e = np.sqrt(np.clip(np.linalg.eigvalsh((r[:, None] * M) * r), 1e-30, None))
    lnz = -np.sum(e / 2 + np.log1p(-np.exp(-e)))
    X, P = X[R, R], P[R, R]
    return float(0.5 * np.sum(N * np.diag(P)) + 0.5 * np.sum(M * X) + lnz) / L2 - ent(X, P)


def w5():
    """computed: the smooth state's half on the hole, against the clock's rule, 2 pi: the odds go to nought with the
    grid, as on a level sheet; with a round of 1.1 x 2 pi they don't"""
    turn = 1.0 if not m("w5") else 1.1
    a = [odds_clock("S", 2, n, turn) for n in (50, 100)]
    b = [odds_clock(None, 0, n) for n in (50, 100)]
    c = odds_clock("S", 2, 100, 1.1)
    OUT["odds, bits: gravity's wave l = 2 on the hole; level sheet (grids 50, 100); wrong round"] = (a, b, c)
    return a[1] < 0.4 * a[0] and a[1] < 1.1 * b[1] and c > 2 * odds_clock("S", 2, 100) and a[1] < 0.6 * c


def w6():
    """how the rules go over.  Near the face: clock/boost = 1/sqrt(1 + s^2), s the way from the face (exact).  Far:
    light's pace squared beside a hole is off by 1 - N^2/psi^2, 3/2 (r/d)^2 and less.  On a line in the hole's
    heat, cut x off any spot: weight 2 pi (1 - e^-x), from boost to clock (exact)"""
    r, s = sp.symbols("r s", positive=True)
    way = sp.integrate(r / sp.sqrt(r**2 - 1), r)
    ok = sp.simplify(sp.diff(way, r) - 1 / sp.sqrt(1 - 1 / r**2)) == 0 and \
        sp.simplify((sp.sqrt(1 - 1 / r**2) / s).subs(r, sp.sqrt(1 + s**2)) - 1 / sp.sqrt(1 + s**2)) == 0
    near = [math.sqrt(1 / (1 - e) ** 2 - 1) for e in (0.01, 1e-6)]
    pace = lambda p: 1 - (1 - 1 / (4 * p * p)) ** 2 / (1 + 1 / (4 * p * p)) ** 2 / (1 + 1 / (4 * p * p)) ** (
        2 if not m("w6") else 0)
    far = []
    for e in (0.01, 1e-6, 1.5 * H[0]["r"] / ELL[0], 1.5 * H[1]["r"] / ELL[1]):
        a, b = 0.6, 1e8
        for _ in range(200):
            c = math.sqrt(a * b)
            a, b = (c, b) if pace(c) > e else (a, c)
        far.append(a)
    line = (-2 * math.log(1 - 0.01) , -math.log(0.01))
    OUT["near: way from the face, r, for 1 in 100; 1e-6"] = near
    OUT["far: distance, r, for 1 in 100; 1e-6; as good as the planes let it (2)"] = far
    OUT["a line in the hole's heat: boost to 1 in 100 within; clock to 1 in 100 from"] = line
    return ok and abs(near[0] - 0.1425) < 1e-3 and abs(near[1] - 1.414e-3) < 1e-5 and abs(far[0] - 12.2) < 0.2 and \
        abs(far[1] / math.sqrt(1.5e6) - 1) < 1e-3


# ---------------------------------------------------------------- 2. moves
def turns(n, two=2):
    """the turns of two time-like letters and n space-like ones"""
    eta = [-1] * two + [1] * n
    out = []
    for i, j in itertools.combinations(range(n + two), 2):
        A = np.zeros((n + two, n + two))
        A[i, j], A[j, i] = eta[j], -eta[i]
        out.append(A)
    return out


def keep_pair(alg, u, v):
    """how many moves take the sheet of the arrows u, v into itself"""
    N = len(alg[0])
    rest = [i for i in range(N) if i not in (u, v)]
    rows = [[A[i, k] for A in alg] for k in (u, v) for i in rest]
    return len(alg) - np.linalg.matrix_rank(np.array(rows))


def flat_moves(n=5):
    """shifts and turns of a level depth: letters t, x1, x2, x3, z; a move is a table (n x n | shift)"""
    out = []
    for i in range(n):
        A = np.zeros((n, n + 1))
        A[i, n] = 1
        out.append(A)
    for i, j in itertools.combinations(range(n), 2):
        A = np.zeros((n, n + 1))
        A[i, j], A[j, i] = (1, 1) if i == 0 else (1, -1)
        out.append(A)
    return out


def keepers(alg, rows):
    """basis of the moves for which the listed entries (rows of index pairs) are all nought"""
    M = np.array([[A[i, j] for A in alg] for i, j in rows])
    _, s, Vt = np.linalg.svd(M)
    r = int(np.sum(s > 1e-9))
    return [sum(c * A for c, A in zip(v, alg)) for v in Vt[r:]]


def bracket(A, B):
    n = A.shape[0]
    a, b = np.vstack([A, np.zeros(n + 1)]), np.vstack([B, np.zeros(n + 1)])
    return (a @ b - b @ a)[:n]


def w7():
    """exact counts.  A cut and a weight at rest keep equally many moves: 22 and 22 of the empty bulk's 36, 7 and 7 of
    the fifteen (three walls), 4 and 4 of our ten.  With both planes in, a weight between them keeps the clock
    and three turns. The clock leaves every other one of them alone.  In an empty level depth the boost and the
    clock make the step"""
    big = turns(7)
    mid = turns(4)
    # letters 0, 1 time-like; the cut is the sheet (0, 2), the weight's fall the sheet (0, 1)
    got = [(keep_pair(big, 0, 2), keep_pair(big, 0, 1)), (keep_pair(mid, 0, 2), keep_pair(mid, 0, 1))]
    alg = flat_moves()
    t, x, y, w_, z, one = range(6)
    planes = [(z, k) for k in range(6)]                                      # depth unchanged at every spot
    weight = [(i, k) for i in (x, y, w_, z) for k in (t, one)]               # the fall x = z = 0 stays
    cut_sky = [(i, k) for i in (t, x) for k in (y, w_, z, one)]
    cut_depth = [(i, k) for i in (t, z) for k in (x, y, w_, one)]
    got.append((len(keepers(alg, planes + cut_sky)), len(keepers(alg, planes + weight))))
    bare = keepers(alg, weight)
    clock = alg[0]
    alone = all(np.allclose(bracket(clock, B), 0) for B in bare)
    both = keepers(alg, planes + weight)
    no_depth = all(abs(B[z]).max() < 1e-9 for B in both)
    boost = alg[5 + 3]                                                       # t with z
    step = bracket(boost, clock) if not m("w7") else bracket(boost, boost)
    OUT["moves kept by a cut, by a weight: of 36; of 15; of 10"] = [tuple(int(v) for v in g_) for g_ in got]
    OUT["bare hole's moves; with both planes; cut in a level depth"] = (len(bare), len(both),
                                                                       len(keepers(alg, cut_depth)))
    leads = abs(step[z, one]) == 1 and np.count_nonzero(step) == 1
    return got == [(22, 22), (7, 7), (4, 4)] and len(bare) == 7 and len(both) == 4 and alone and no_depth and leads


def w8():
    """exact: half a turn round the hole, one way of our sky with the depth, takes our plane onto n's, hole and clock as
    they were; it turns that one way over, so our sky comes out as its mirror image; lines that ran in still run in.
    No smaller turn does.  So with 'in here, out there' it wants the poles' sign turned as well"""
    a, g = sp.symbols("a g", positive=True)
    R = sp.Matrix([[sp.cos(a), -sp.sin(a)], [sp.sin(a), sp.cos(a)]])         # on (x1, z)
    X = sp.symbols("X", real=True)
    ours = R * sp.Matrix([X, g / 2])
    half = ours.subs(a, sp.pi if not m("w8") else sp.pi / 2)
    onto = sp.simplify(half[1] + g / 2) == 0
    flips = sp.simplify(half[0] + X) == 0
    only = sp.solveset(sp.sin(a), a, sp.Interval.open(0, 2 * sp.pi)) == sp.FiniteSet(sp.pi)
    line = -sp.Matrix([X, g / 2])                                            # a pull toward the middle on ours
    still_in = sp.simplify(R.subs(a, sp.pi) * line + half) == sp.zeros(2, 1) if onto else False
    OUT["way round the face from our plane's edge to n's, r, at gaps 1.2, 1.6, 2.0"] = [
        round(math.pi - 2 * math.acos(g_ / 2), 3) for g_ in (1.2, 1.6, 2.0)]
    return bool(onto and flips and only and still_in)


def w9():
    """the hold between of 904 (R4) round the hole.  Exact: law of a plain wave >= f/r^2 (turning law + 1), for r^1/2 is
    a ground state; and for two sheets at angles a, pi - a from the poles a wave's squares there are at most a x (turning
    law + 1).  So planes with a pull 3/(2 ell) each take at most 1.5 a r/ell of the law of the hole's own waves"""
    r = sp.symbols("r", positive=True)
    f = 1 - 1 / r**2
    gs = sp.simplify(f * sp.diff(f * sp.diff(sp.sqrt(r), r), r) / sp.sqrt(r)
                     - f * (-1 / (4 * r**2) + sp.Rational(5, 4) / r**4))
    ok = gs == 0
    n = 1200
    h = math.pi / n
    A = (np.diag(np.full(n - 1, 2.0)) - np.diag(np.ones(n - 2), 1) - np.diag(np.ones(n - 2), -1)) / h
    rows = []
    for gap in (1.2, 2.0 * math.cos(0.05)):
        a = math.acos(gap / 2)
        i = int(round(a / h)) - 1
        inv = np.linalg.solve(A, np.eye(n - 1)[:, [i, n - 2 - i]])
        G2 = inv[[i, n - 2 - i], :]
        rows.append((np.linalg.eigvalsh(G2)[-1], (i + 1) * h * (1.0 if not m("w9") else 0.5)))
    ok &= all(abs(u / v - 1) < 1e-6 for u, v in rows)
    a = math.acos(0.6)
    OUT["planes' pull against the hole's own law, at most (gap 1.2 r)"] = [
        1.5 * a * h_["r"] / e for h_, e in zip(H, ELL)]
    OUT["the same for a wave of turning number l = 0, 2, 5, first order, at most"] = [
        [6 / math.pi * h_["r"] / e / (l + 1) ** 2 for l in (0, 2, 5)] for h_, e in zip(H, ELL)]
    return ok


# ---------------------------------------------------------------- 3. amounts
def grid(a, b, cells, lo, hi, grow=1.08, cap=0.6):
    h = (b - a) / cells
    L, w, tot = [], h, 0
    while tot < a - lo:
        w = min(w * grow, cap)
        L.append(w)
        tot += w
    R, w, tot = [], h, 0
    while tot < hi - b:
        w = min(w * grow, cap)
        R.append(w)
        tot += w
    wd = np.array(L[::-1] + [h] * cells + R)
    ed = a - sum(L) + np.r_[0, np.cumsum(wd)]
    return (ed[1:] + ed[:-1]) / 2, wd, slice(len(L), len(L) + cells)


def lap(wd):
    g = np.zeros(len(wd) + 1)
    g[1:-1] = 2 / (wd[1:] + wd[:-1])
    o = -g[1:-1] / np.sqrt(wd[1:] * wd[:-1])
    return np.diag((g[1:] + g[:-1]) / wd) + np.diag(o, 1) + np.diag(o, -1)


def warm(K, R):
    """places and pushes on one side, and across the face, of the smooth state: a law K, seen at sites R"""
    w, E = np.linalg.eigh(K)
    s, E = np.sqrt(np.clip(w, 1e-12, None)), E[R]
    e = np.exp(-math.pi * s)
    sh, ct = 2 * e / (1 - e * e), (1 + e * e) / (1 - e * e)
    fn = lambda g: (E * g) @ E.T
    return fn(ct / s / 2), fn(s * ct / 2), fn(sh / s / 2), fn(-s * sh / 2)


def face(kind, l, s0, r1, cells=40):
    """bits that a wave shares between: here, farther than s0 from the face and out to r1; and the like beyond"""
    a, b = x_of_r(math.sqrt(1 + s0 * s0)), x_of_r(r1)
    x, wd, R = grid(a, b, cells, -60, 60)
    r, rm = r_of_x(x)
    X, P, Xc, Pc = warm(lap(wd) + np.diag(rm * (r + 1) / r**4 * q(kind, l, r)), R)
    return pair(X, P, Xc, Pc, X, P)[0]


def gravity_across(s0, r1, top):
    return {k: sum(DEG[k](l) * face(k, l, s0, r1) for l in range(2, top + 1)) for k in "SVT"}


def w10():
    """computed: waves across the face.  First the code on a level sheet: a wave of weight k shares between two half
    lines a gap 1 apart 0.1157, 0.0215, 0.00204 bits at k = 0.4, 1, 2, as another code of mine without any clock
    has it"""
    ok = True
    for k, want in ((0.4, 0.11572), (1.0, 0.0215), (2.0, 0.00204)):
        a, b = math.log(0.5), math.log(0.5 + 8 / max(k, 0.7))
        x, wd, R = grid(a, b, 60, -40, b + 3)
        X, P, Xc, Pc = warm(lap(wd) + np.diag(k * k * np.exp(2 * x)), R)
        ok &= abs(pair(X, P, Xc if not m("w10") else 1.05 * Xc, Pc, X, P)[0] / want - 1) < 0.01
    rows = {s: gravity_across(s, 2.5, top) for s, top in ((0.1, 30), (0.3, 14), (0.6, 8), (1.0, 6))}
    OUT["gravity's five kinds across the face, farther than s, out to 2.5 r, bits"] = {
        s: round(sum(v.values()), 3) for s, v in rows.items()}
    level = 0.0095 * 2 * math.pi**2
    OUT["the same by the level law, area/gap^3"] = {s: round(level / (2 * s) ** 3, 3) for s in rows}
    OUT["one wave, bits, at 0.01, 0.1, 0.159 (the heat), 0.3, 1, 2 hbar a clock"] = [
        round(wave_bits(w), 5) for w in (0.01, 0.1, 0.159, 0.3, 1, 2)]
    return ok and abs(wave_bits(1) - 0.0197) < 2e-4 and 0.3 < sum(rows[0.6].values()) < 0.7


def angles(j, nt):
    h = math.pi / nt
    t = h * (np.arange(nt) + 0.5)
    A = np.diag(2 / h**2 + j * (j + 1) / np.sin(t) ** 2) - np.diag(np.ones(nt - 1), 1) / h**2 - \
        np.diag(np.ones(nt - 1), -1) / h**2
    if j == 0:
        A[0, 0] += 1 / h**2
        A[-1, -1] += 1 / h**2
    return t, np.linalg.eigh(A)


def midway(j, gap, s0, rmax, nt, cells, sky="hot"):
    """a plain wave that turns j times about the depth's axis.  Ours: deeper than our plane (z > gap/2); n's: z < -gap/2;
    out to rmax.  sky: hot (smooth, two outsides), cold (least motion by the clock), none (no hole).  Gives (bits in
    common, sharing proper): ours with n's; and if hot, ours with ours beyond the face, ours with n's beyond"""
    t, (lam, TH) = angles(j, nt)
    if sky == "none":
        h = rmax / cells
        x, wd, R = grid(0.0, rmax, cells, 0.0, 14, grow=1.15)
        r, V, ex = x, 1 / x**2, -0.25
        K0 = lap(wd)
        K0[0, 0] += 2 / h**2
    else:
        x, wd, R = grid(x_of_r(math.sqrt(1 + s0 * s0)), x_of_r(rmax), cells, -30, 20, grow=1.15)
        r, rm = r_of_x(x)
        V, ex, K0 = rm * (r + 1) / r**4, -0.25 + 9 / (4 * r * r), lap(wd)
    Z = r[R][:, None] * np.cos(t)[None, :]
    ia, ib = np.argwhere(Z > gap / 2), np.argwhere(Z < -gap / 2)
    S, n = np.r_[ia, ib], len(ia)
    TT, ii = TH[S[:, 1]], np.ix_(S[:, 0], S[:, 0])
    B = [np.zeros((len(S), len(S))) for _ in range(4)]
    for a in range(nt):
        K = K0 + np.diag(V * (lam[a] + ex))
        if sky == "hot":
            part = warm(K, R)
        else:
            w, E = np.linalg.eigh(K)
            s, E = np.sqrt(np.clip(w, 1e-10, None)), E[R]
            part = ((E / s) @ E.T / 2, (E * s) @ E.T / 2)
        tt = np.outer(TT[:, a], TT[:, a])
        for k, p in enumerate(part):
            B[k] += p[ii] * tt
    X, P, Xc, Pc = B
    A, N = slice(0, n), slice(n, None)
    out = [pair(X[A, A], P[A, A], X[A, N], P[A, N], X[N, N], P[N, N])]
    if sky == "hot":
        out += [pair(X[A, A], P[A, A], Xc[A, A], Pc[A, A], X[A, A], P[A, A]),
                pair(X[A, A], P[A, A], Xc[A, N], Pc[A, N], X[N, N], P[N, N])]
    return out


def w11():
    """computed, one plain kind, gap 1.2 r, sites farther than 0.6 r from the face and out to 2 r, all turnings about the
    axis: ours shares proper far more with its own going-on beyond the face than with n's in the same outside"""
    tot = np.zeros((3, 2))
    for j in range(4):
        tot += (2 * j + 1) * np.array(midway(j, 1.2, 0.6, 2.0, 24, 16))
    OUT["ours with n's; with ours beyond; with n's beyond (bits in common, sharing proper), one kind"] = \
        tot.round(5).tolist()
    a, b, c = tot[:, 1] if not m("w11") else tot[[1, 0, 2], 1]
    return b > 30 * a and b > 100 * c


def w12():
    """on the rule (one nat to four least areas): the face counts N, a flat patch as wide as the hole 2/(3 pi) of it; the
    round cut of the same size in the empty depth counts N too: the weight's coming changes no count.  Free waves alone
    reach N only 0.15 least lengths from the face.  A lane on a line: 1/12 nat a clock (integral)"""
    area = 2 * math.pi**2
    patch = (4 / 3) * math.pi / area
    s = (0.0095 * area / 8 / NBITS) ** (1 / 3) * H[0]["r"] / H[0]["l5"]
    w = np.linspace(1e-6, 12, 400001)
    n = 1 / np.expm1(2 * math.pi * w)
    y = (n + 1) * np.log(n + 1) - np.where(n > 1e-300, n * np.log(np.maximum(n, 1e-300)), 0)
    lane = float(np.sum((y[1:] + y[:-1]) / 2) * (w[1] - w[0]) / (2 * math.pi))
    OUT["patch/N; free waves count N from, least lengths; a lane, bits a clock"] = (patch, s, lane / L2)
    OUT["share of the 0.02 and of gravity's half bit in N"] = (0.023 / NBITS, 0.48 / NBITS)
    return abs(patch - 2 / (3 * math.pi)) < 1e-12 and \
        abs(lane * 12 - 1) < (1e-3 if not m("w12") else -1) and 0.1 < s < 0.2


# ---------------------------------------------------------------- 4. never at rest
def weight_now(kappa, end, n=200001):
    """for what leaves the face, any pace of change: the rule's weight now = 2 pi x integral over all later times of
    exp(-the pull summed up to then)"""
    u = np.linspace(0, end, n)
    k = kappa(u)
    s = np.r_[0, np.cumsum((k[1:] + k[:-1]) / 2)] * (u[1] - u[0])
    y = np.exp(-s)
    return float(np.sum((y[1:] + y[:-1]) / 2) * (u[1] - u[0]))


def w13():
    """exact form, run: a hole that shrinks as r^4 = 1 - u/T: the weight misses 2 pi x r by dr/du = 1/(4T), so 1e-19 and
    less for ours; it reaches 1 in 100 when the hole is down to a millionth.  From the opening: gone as e^-t"""
    miss = []
    for T in (200.0, 400.0, 800.0):
        w = weight_now(lambda u: (1 - u / T) ** -0.25, 45.0)
        miss.append((1 - w) * 4 * T)
    ok = all(abs(v - 1) < 0.03 for v in miss) and abs(miss[2] - 1) < abs(miss[0] - 1)
    clocks = [[t / h_["clock"] for t in L] for h_, L in zip(H, LIFE)]
    OUT["life unfed, clocks; the write, clocks"] = (clocks, [w / h_["clock"] for w, h_ in zip(WRITE, H)])
    worst = [1 / (4 * c[0]) for c in clocks]
    OUT["the rule's miss while it glows away unfed, at most"] = worst
    small = [(25 / c[0]) ** (1 / 3) if not m("w13") else 1.0 for c in clocks]
    OUT["size at which it misses by 1 in 100: of r, in least lengths"] = [(x, x * h_["r"] / h_["l5"]) for x, h_ in
                                                                       zip(small, H)]
    OUT["clocks until the opening is forgotten to 1e-8, 1e-19"] = (8 * math.log(10), 19 * math.log(10))
    return ok and all(1e-7 < x < 1e-5 for x in small)


def w14():
    """estimate: a bath as warm as the hole on our whole plane can't stand: it falls in, or drives our sky, within the
    time in which its own pull acts, under a write.  So the hole that has 'always been there' in its bath is no
    case of ours"""
    kinds = (80, 25)                                        # sorts of light stuff at 3.7; 0.15 GeV (estimate)
    out = []
    for h_, g_, w in zip(H, kinds, WRITE):
        rho = math.pi**2 / 30 * g_ * h_["T"] ** 4 / (HB * C) ** 3
        t = math.sqrt(3 * C**2 / (8 * math.pi * G * rho))
        out.append((rho, t, t / w if not m("w14") else w / t))
    OUT["bath J/m3; its own time, s; over a write"] = out
    return all(0.01 < o[2] < 0.5 for o in out)


def w15():
    """exact: one wave pair, a clock on each side.  Forward here and backward beyond: the state stays.  Forward on both:
    its pattern turns, its bits don't.  So what the two outsides share is motion, and the amount stays"""
    w = 0.4
    e = math.exp(-math.pi * w)
    ch, sh = (1 + e * e) / (1 - e * e) / 2, e / (1 - e * e)
    S = np.block([[ch * np.eye(2), sh * np.diag([1.0, -1.0])], [sh * np.diag([1.0, -1.0]), ch * np.eye(2)]])
    turn = lambda a: np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]])
    def after(a, b):
        T = np.block([[turn(a), np.zeros((2, 2))], [np.zeros((2, 2)), turn(b)]])
        return T @ S @ T.T
    still, moved = after(0.7, -0.7 if not m("w15") else 0.7), after(0.7, 0.7)
    bits = lambda A: math.sqrt(np.linalg.det(A[:2, :2]))
    return np.allclose(still, S) and not np.allclose(moved, S) and abs(bits(moved) - bits(S)) < 1e-12


def w16():
    """estimate: many arrangements at once, each with its own weight.  If the weight strays as a warm body's does, by
    one over the root of the nats it shares, the arrangements' clocks (pull as weight^-1/2) part after some 1e14
    clocks, long before a write is over: no one clock for the whole, one for each, and in each the rule holds"""
    e = sp.symbols("e", positive=True)
    part = -sp.diff(sp.log(e ** sp.Rational(-1, 2)), e).subs(e, 1)           # clock against weight: 1/2
    stray = 1 / math.sqrt(NBITS * L2)
    apart = 1 / (float(part) * stray)
    OUT["weight strays by; clocks part after, clocks"] = (stray, apart)
    return part == sp.Rational(1, 2) and 1e13 < apart * (1 if not m("w16") else 1e6) < 1e15


def w17():
    """exact: one picture.  For what leaves the face one formula holds before and after the opening: no pull before,
    the hole's pull after.  Then the weight is 2 pi (time left + one clock) before it, the straight boost of an
    empty cut, and 2 pi x one clock after it, the hole's.  The cut's boost runs over into the hole's clock
    without a break"""
    pull = lambda u0: (lambda u: np.where(u + u0 < 0, 0.0, 1.0))
    got = [weight_now(pull(-t), t + 45.0, 400001) for t in (0.0, 1.0, 5.0, 20.0)]
    want = [t + 1 for t in (0.0, 1.0, 5.0, 20.0)] if not m("w17") else [1.0] * 4
    return all(abs(x / y - 1) < 1e-3 for x, y in zip(got, want))


# ---------------------------------------------------------------- 5. amounts under a step
def w18():
    """a step changes no amount: the pull summed over a closed face round the weight is the same wherever the weight sits
    inside, and at any speed (five directions, 2 pi^2); so are charge and the count of lines.  At speed the energy goes
    up, the weight read at rest doesn't"""
    n = 4000
    th = (np.arange(n) + 0.5) * math.pi / n
    out = []
    for d, v in ((0.0, 0.0), (0.45, 0.0), (0.0, 0.6), (0.3, 0.9)):
        gam = 1 / math.sqrt(1 - v * v)
        z, p = np.cos(th) - d, np.sin(th)
        den = ((gam * z) ** 2 + p**2) ** 2 if not m("w18") else (z**2 + p**2) ** 1.5
        y = gam * (z * np.cos(th) + p * np.sin(th)) / den * 4 * math.pi * np.sin(th) ** 2
        out.append(float(np.sum(y) * math.pi / n))
    return all(abs(o / (2 * math.pi**2) - 1) < 1e-6 for o in out)


# ---------------------------------------------------------------- 6. a truly cold sky: only the face glows
def spreads_all(S):
    n = len(S) // 2
    O = np.block([[np.zeros((n, n)), np.eye(n)], [-np.eye(n), np.zeros((n, n))]])
    w, E = np.linalg.eigh(S)
    r = (E * np.sqrt(np.clip(w, 1e-14, None))) @ E.T
    return np.linalg.eigvalsh(1j * (r @ O @ r))[n:]


def pair_all(X, Q, P, n):
    """as pair(), for a state in which places and pushes go together too (something runs out)"""
    def ent_all(I):
        S = np.block([[X[np.ix_(I, I)], Q[np.ix_(I, I)]], [Q[np.ix_(I, I)].T, P[np.ix_(I, I)]]])
        nu = np.clip(spreads_all(S), 0.5, None)
        a, b = nu + 0.5, np.where(nu - 0.5 > 1e-15, nu - 0.5, 1e-300)
        return float(np.sum(a * np.log(a) - b * np.log(b))) / L2
    A, B = np.arange(n), np.arange(n, len(X))
    s = np.r_[np.ones(n), -np.ones(len(X) - n)]
    nu = spreads_all(np.block([[X, Q * s], [(Q * s).T, s[:, None] * P * s]]))
    return ent_all(A) + ent_all(B) - ent_all(np.arange(len(X))), float(-np.sum(np.log(np.minimum(2 * nu, 1)))) / L2


def from_face(lams, sites, top=1.8, nw=40, xf=45.0, xn=-12.0, h=0.02):
    """waves that start at the face with unit strength: run in from far off, where only outgoing light is.  Gives the
    energies, their weights, the waves at the sites, and the part of each that gets away"""
    from scipy.special import h1vp, hankel1
    t, wt = np.polynomial.legendre.leggauss(nw)
    om, wt = (t + 1) / 2 * top, wt / 2 * top
    W, La = np.meshgrid(om, lams, indexing="ij")
    nu, N = np.sqrt(La), int((xf - xn) / h)
    r, rm = r_of_x(xf - h / 2 * np.arange(2 * N + 1))
    V = rm * (r + 1) / r**4
    ex = V * (-0.25 + (2.25 if not m("w19") else -2.25) / r**2)
    z = W * r[0]
    a0, a1 = hankel1(nu, z), h1vp(nu, z)
    u, d = np.sqrt(z), W * (a0 / (2 * np.sqrt(z)) + np.sqrt(z) * a1) * (V[0] * r[0] ** 2)
    u = u * a0
    shut = ~(np.isfinite(u) & np.isfinite(d))       # too slow for their turning: none gets away
    u, d = np.where(shut, 1.0, u), np.where(shut, 0.0, d)
    u, d = u / np.abs(u), d / np.abs(u)
    out = np.zeros((N + 1,) + W.shape, complex)
    out[0] = u
    for i in range(N):
        a = [V[2 * i + k] * La + ex[2 * i + k] - W * W for k in range(3)]
        k1, l1 = d, a[0] * u
        k2, l2 = d - h / 2 * l1, a[1] * (u - h / 2 * k1)
        k3, l3 = d - h / 2 * l2, a[1] * (u - h / 2 * k2)
        k4, l4 = d - h * l3, a[2] * (u - h * k3)
        u, d = u - h / 6 * (k1 + 2 * k2 + 2 * k3 + k4), d - h / 6 * (l1 + 2 * l2 + 2 * l3 + l4)
        out[i + 1] = u
    A, B = (u + d / (1j * W)) / 2, (u - d / (1j * W)) / 2
    j = (xf - np.asarray(sites)) / h
    k = np.floor(j).astype(int)
    f = (j - k)[:, None, None]
    return om, wt, np.where(shut, 0.0, (out[k] * (1 - f) + out[k + 1] * f) / A[None]), \
        np.where(shut, 0.0, 1 - np.abs(B / A) ** 2)


def midway_glow(j, gap, s0, rmax, nt, cells):
    """as midway(), under a cold sky: least motion, and the face's own glow running out"""
    t, (lam, TH) = angles(j, nt)
    x, wd, R = grid(x_of_r(math.sqrt(1 + s0 * s0)), x_of_r(rmax), cells, -30, 20, grow=1.15)
    r, rm = r_of_x(x)
    V, ex, K0 = rm * (r + 1) / r**4, -0.25 + 9 / (4 * r * r), lap(wd)
    Z = r[R][:, None] * np.cos(t)[None, :]
    ia, ib = np.argwhere(Z > gap / 2), np.argwhere(Z < -gap / 2)
    S, n = np.r_[ia, ib], len(ia)
    TT, ii = TH[S[:, 1]], np.ix_(S[:, 0], S[:, 0])
    om, wt, U, _ = from_face(lam, x[R])
    occ = wt / np.expm1(2 * math.pi * om) / (2 * math.pi)
    X, P, Q = (np.zeros((len(S), len(S))) for _ in range(3))
    for a in range(nt):
        w, E = np.linalg.eigh(K0 + np.diag(V * (lam[a] + ex)))
        s, E = np.sqrt(np.clip(w, 1e-10, None)), E[R]
        u = U[:, :, a] * np.sqrt(wd[R])[:, None]
        tt = np.outer(TT[:, a], TT[:, a])
        X += ((E / s) @ E.T / 2 + ((u * (occ / om)) @ u.conj().T).real)[ii] * tt
        P += ((E * s) @ E.T / 2 + ((u * (occ * om)) @ u.conj().T).real)[ii] * tt
        Q -= ((u * occ) @ u.conj().T).imag[ii] * tt
    return pair_all(X, Q, P, n)


def w19():
    """computed: a cold sky, the face glowing.  The waves from the face are right: of long ones the hole lets through its
    own area's worth, pi/2 x energy^3 for l = 0 (known).  What ours and n's have in common lies between least motion and
    the hot sky; and the lanes hand out about N bits in one quick write"""
    om, _, _, gam = from_face(np.array([1.0]), np.array([0.0]), top=0.2, nw=8)
    ok = all(abs(g[0] / (math.pi / 2 * w**3) - 1) < 0.15 for w, g in zip(om[:4], gam[:4]))
    a, b, c = (midway(0, 1.2, 0.03, 3.0, 20, 20, "cold")[0], midway_glow(0, 1.2, 0.03, 3.0, 20, 20),
               midway(0, 1.2, 0.03, 3.0, 20, 20, "hot")[0])
    lanes = [[2 * n * k * 0.12023 * w / h_["clock"] / NBITS for n in ns] for ns, k, w, h_ in
             zip(((1.0e9, 1.9e9), (3.8e7, 7.6e7)), (8, 5), WRITE, H)]
    OUT["lanes on both planes hand out in one quick write, of N"] = lanes
    return ok and a[0] < b[0] < c[0] and c[1] < b[1] < a[1] and all(0.5 < v < 2 for u in lanes for v in u)


CHECKS = [w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19]


def numbers():
    """the longer sums: ours with n's, gap 1.2 r, out to 3 r: no hole; hole, least motion; its glow; its bath.  j to 5"""
    path, D = os.path.join(__import__("tempfile").gettempdir(), "weight_910_mid.json"), {}
    if os.path.exists(path):
        D = json.load(open(path))
    t0 = time.time()
    for nt in (24, 30, 36):
        for j in range(6):
            for sky in ("none", "cold", "glow", "hot"):
                k = f"{nt} {j} {sky}"
                if k not in D:
                    if time.time() - t0 > 45:
                        json.dump(D, open(path, "w"))
                        print("run again for the rest")
                        return
                    D[k] = midway_glow(j, 1.2, 0.03, 3.0, nt, nt) if sky == "glow" else \
                        midway(j, 1.2, 0.03, 3.0, nt, nt, sky)[0]
    json.dump(D, open(path, "w"))
    for nt in (24, 30, 36):
        print(nt, {s: [round(sum((2 * j + 1) * D[f"{nt} {j} {s}"][k] for j in range(6)), 5) for k in (0, 1)]
                   for s in ("none", "cold", "glow", "hot")})


def run(broken):
    global MUT
    bad = 0
    for c in CHECKS:
        MUT = c.__name__ if broken else None
        t = time.time()
        try:
            ok = bool(c())
        except Exception as e:                       # a broken copy may fall over; a true one may not
            ok = False
            if not broken:
                print("  !", repr(e))
        good = ok != broken
        bad += not good
        print(("ok  " if good else "BAD "), c.__name__, "caught" if broken and good else "",
              (c.__doc__ or "").strip().split("\n")[0][:92], f"{time.time() - t:.1f}s", flush=True)
    MUT = None
    print(f"{len(CHECKS) - bad} of {len(CHECKS)}" + (" broken copies caught" if broken else " hold"))
    return bad


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--numbers" in a:
        numbers()
        sys.exit(0)
    b = run("--mutants" in a)
    if not a:
        with open(os.path.join(__import__("tempfile").gettempdir(), "WEIGHT-910.tsv"), "w") as fh:
            fh.write("what\tnumbers (smallest; largest ell where in pairs)\n")
            for k, v in OUT.items():
                print(" ", k, "=", v)
                fh.write(f"{k}\t{v}\n")
    sys.exit(1 if b else 0)
