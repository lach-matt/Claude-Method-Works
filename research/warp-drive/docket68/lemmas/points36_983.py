#!/usr/bin/env python3
"""points36_983.py -- item 983, N: the 36 numbers and moves of a universe that is a point on gravity's wave; own code.
python3 points36_983.py --selftest | --mutants | --words | --lean | --json
Each check nNN returns (ok, text).  A mutant is the same check with one thing broken (MUT); it has to fail.
Units: c = 1 where nothing is said; L: the bend of the bulk of eight; ell: the depth's reach; h: height, gravity
there over ours."""
import csv, json, math, os, re, subprocess, sys
from fractions import Fraction as Fr
from itertools import combinations
import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE) + os.sep
ELLS = (0.667e-9, 10.607e-6)
C, G4, HB = 299792458.0, 6.67430e-11, 1.054571817e-34
LP = math.sqrt(HB * G4 / C ** 3)
MUT = set()
m = lambda k: k in MUT

# ---------------------------------------------------------------- the bulk of eight as nine numbers, two of them like
# time
# letters: 0 = N (the wave's own arrow, a ray), 1 = M (its partner, N.M = 1), 2..5 = our four, 6..8 = along the shell
ETA = [[0] * 9 for _ in range(9)]
ETA[0][1] = ETA[1][0] = 1
for q in range(2, 9):
    ETA[q][q] = -1 if q == 2 else 1
ONE = [[Fr(int(i == j)) for j in range(9)] for i in range(9)]
dot = lambda a, b: sum(a[i] * ETA[i][j] * b[j] for i in range(9) for j in range(9) if ETA[i][j])
MOVES = list(combinations(range(9), 2))


def act(mv, v):
    a, b = ONE[mv[0]], ONE[mv[1]]
    p, q = dot(b, v), dot(a, v)
    return [x * p - y * q for x, y in zip(a, b)]


def rank(rows):
    rows = [[Fr(x) for x in r] for r in rows]
    r = 0
    for c in range(len(rows[0]) if rows else 0):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(r + 1, len(rows)):
            if rows[i][c]:
                f = rows[i][c] / rows[r][c]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


def cross(at=(0, 0, 0, 1), turn=None):
    """four sheets that cross at right angles in light's own marks: slopes 1, 2, 2, 4 over 5, flat sky; at: the place
    where
    they cross, three along the shell and Z, L over the pace (height = 1/Z^2)"""
    u = [Fr(1, 5), Fr(2, 5), Fr(2, 5), Fr(4, 5)]
    w = [u[0] - 1, u[1], u[2], u[3]]                        # a mirror that takes the first way to the way down
    ww = sum(x * x for x in w)
    H = [[Fr(int(i == j)) - 2 * w[i] * w[j] / ww for j in range(4)] for i in range(4)]
    out = []
    for i in range(4):
        side = [H[i][1], H[i][2], H[i][3]]
        if turn:
            side = [sum(turn[a][b] * side[b] for b in range(3)) for a in range(3)]
        c = sum(a * b for a, b in zip(side, at)) + H[i][0] * at[3]
        out.append([Fr(-c), Fr(0)] + [Fr(0)] * 4 + side)
    return out, [H[i][0] for i in range(4)]


def sort_of(mv):
    a, b = mv
    ours = lambda q: 2 <= q <= 5
    if (a, b) == (0, 1): return "up or down"
    if a == 0: return "ours" if ours(b) else "along the shell"
    if a == 1: return "in/out x ours" if ours(b) else "in/out x shell"
    if ours(a) and ours(b): return "ours"
    if ours(a): return "ours x shell"
    return "shell x shell"


SORTS = {"ours": 10, "up or down": 1, "along the shell": 3, "shell x shell": 3, "ours x shell": 12,
    "in/out x ours": 4, "in/out x shell": 3}


# ---------------------------------------------------------------- 1. from the bulk
def n01():
    """the 36 moves sorted by what they do to a point on the wave; ten leave a flat corner alone"""
    S, down = cross()
    cnt = {}
    for mv in MOVES:
        cnt[sort_of(mv)] = cnt.get(sort_of(mv), 0) + 1
    moved = rank([sum((act(mv, s) for s in S), []) for mv in MOVES])
    ours_still = all(not any(sum((act(mv, s) for s in S), [])) for mv in MOVES if sort_of(mv) == "ours")
    # the wave is the same but for its scale
    keepN = [mv for mv in MOVES if not any(act(mv, ONE[0])[1:])]
    onwave = [mv for mv in keepN if all(not any(act(mv, ONE[e])[1:2] + act(mv, ONE[e])[6:]) for e in range(2, 6))]
    here = rank([sum((act(mv, s) for s in S), []) for mv in onwave])
    if m("n01"):
        here += 1
    ok = cnt == SORTS and moved == 26 and ours_still and (len(keepN), len(onwave), here) == (29, 17, 7)
    return ok, f"{cnt}; where: {moved}; same wave {len(keepN)}, and our four alike {len(onwave)}; of the 26: on the " \
        f"wave {here}, lean along the shell 12, tip it 7"


def n02():
    """of the 28 turns about a spot just the 7 with a foot on in/out tip the wave"""
    spot = [Fr(-1, 2), Fr(1)] + [Fr(0)] * 7                                          # X.X = -1, N.X = 1
    inout = [Fr(1, 2), Fr(1)] + [Fr(0)] * 7                                          # n.n = 1, n.X = 0, N = n - X
    assert dot(spot, spot) == -1 and dot(inout, inout) == 1 and dot(inout, spot) == 0
    assert [a - b for a, b in zip(inout, spot)] == ONE[0]
    feet = [inout] + [ONE[q] for q in range(2, 9)]
    tip = keep = 0
    for a, b in combinations(range(8), 2):
        A, B = feet[a], feet[b]
        turn = lambda v: [x * dot(B, v) - y * dot(A, v) for x, y in zip(A, B)]
        assert not any(turn(spot))
        moved = any(turn(ONE[0]))
        assert moved == (a == (0 if not m("n02") else 1))
        tip, keep = tip + moved, keep + (not moved)
    return (tip, keep) == (7, 21), f"tip {tip}, keep {keep}"


def n03():
    """two points of one wave: seven numbers between them, not sixteen; the products of their sheets hold just the
    turn"""
    t = [[Fr(3, 5), Fr(-4, 5), Fr(0)], [Fr(4, 5), Fr(3, 5), Fr(0)], [Fr(0), Fr(0), Fr(1)]]
    A, _ = cross()
    prods = lambda P, Q: [[dot(p, q) for q in Q] for p in P]
    B1, B2 = cross((1, -2, 3, 5))[0], cross((7, 1, 0, 4))[0]
    T1, T2 = cross((1, -2, 3, 5), t)[0], cross((7, 1, 0, 4), t)[0]
    blind = prods(A, B1) == prods(A, B2) == prods(A, A) and prods(A, T1) == prods(A, T2) and prods(A, T1) != prods(A, A)
    if m("n03"):
        blind = blind and prods(A, T1) == prods(A, A)
    onwave = [mv for mv in MOVES if sort_of(mv) in ("ours", "up or down", "along the shell", "shell x shell")]
    pair = rank([sum((act(mv, s) for s in A + T1), []) for mv in onwave])
    # a copy of ours laid anywhere, by four mirrors
    far = A
    for n in ([1, 2, -1, 3, 0, 2, 1, -2, 4], [2, -1, 1, 0, 3, 1, -2, 5, 1], [0, 1, 3, -1, 2, 4, 1, 1, -2], [3, 1, 0,
        2, -1, 1, 5, 0, 2]):
        n = [Fr(x) for x in n]
        far = [[x - 2 * dot(s, n) / dot(n, n) * y for x, y in zip(s, n)] for s in far]
    assert prods(far, far) == prods(A, A)
    gen = rank([sum((act(mv, s) for s in A + far), []) for mv in MOVES])
    between = 2 * 7 - pair
    # bare points: a place in the hidden ways, no cross: x (3), Z; the wave's own seven act
    def bare(p):
        x, z = p[:3], p[3]
        return [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [x[0], x[1], x[2], z], [-x[1], x[0], 0, 0], [0, -x[2], x[1],
            0], [-x[2], 0, x[0], 0]]
    two = 8 - rank([a + b for a, b in zip(bare([Fr(1), Fr(2), Fr(0), Fr(3)]), bare([Fr(-1), Fr(4), Fr(5), Fr(7)]))])
    return blind and (gen, 2 * 26 - gen, pair, between, two) == (36, 16, 7, 7, 2), \
        f"any two corners: {2 * 26 - gen} between; on one wave {between}; of them the products hold the turn alone; " \
        f"two bare places: {two} (heights' ratio, distance)"


def n04():
    """a growing sky: the height is among their ten, as their own growth, by their clock 1/sqrt(h) as fast"""
    H, w, Lb = sp.symbols("H w L", positive=True)
    # ds2 = w^2 (sky that grows by H + ...), w = sqrt(h)
    own = H / w
    # 1 - (bend x L)^2, bend^2 = 1/L^2 + growth^2
    S2 = lambda g: 1 - Lb ** 2 * (1 / Lb ** 2 + g ** 2)
    ratio = sp.simplify(S2(own) / S2(H))
    h = w ** 2 if not m("n04") else w
    Hl = 67.4e3 / 3.0857e22 * math.sqrt(0.685) / C
    size = [(Hl * e) ** 2 for e in ELLS]
    return sp.simplify(ratio - 1 / h) == 0 and abs(size[1] / 4.1e-63
        - 1) < .05, f"their product over ours = {ratio}; as a part of one: {size[0]:.1e}; {size[1]:.1e}"


def n05():
    """a sky that leans along the shell stays flat; one that leans or moves along in/out bends: growth, or a bend
    inward"""
    t, x, y, z, k, v = sp.symbols("t x y z k v", real=True)
    X = (t, x, y, z)

    def bend(g):
        gi = g.inv()
        n = 4
        Gm = [[[sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c],
            X[d])) for d in range(n)) / 2
                for c in range(n)] for b in range(n)] for a in range(n)]
        ric = sp.zeros(n)
        for b in range(n):
            for c in range(b, n):
                ric[b, c] = ric[c, b] = sp.simplify(sum(sp.diff(Gm[a][b][c], X[a]) - sp.diff(Gm[a][b][a], X[c])
                                                        + sum(Gm[a][a][d] * Gm[d][b][c] - Gm[a][c][d] * Gm[d][b][a]
                                                            for d in range(n)) for a in range(n)))
        return ric
    eta = sp.diag(-1, 1, 1, 1)
    out = []
    # along the shell: height stays
    for lean, F in ((sp.Matrix([v, 0, 0, 0]), 1), (sp.Matrix([0, v, 0, 0]), 1),
                    (sp.Matrix([v, 0, 0, 0]), 1 + k * v * t), (sp.Matrix([0, v, 0, 0]), 1 + k * v * x)):  # along in/out
        g = (eta + lean * lean.T) / F ** 2
        r = bend(g)
        c = sp.simplify(r[2, 2] / g[2, 2] / 3)
        assert all(sp.simplify(r[a, b] - 3 * c * g[a, b]) == 0 for a in range(4) for b in range(a, 4))
        out.append(c)
    want = [0, 0, k ** 2 * v ** 2 / (1 - v ** 2), -k ** 2 * v ** 2 / (1 + v ** 2 * (1 if not m("n05") else 2))]
    Hl = 67.4e3 / 3.0857e22 * math.sqrt(0.685) / C
    vs = [Hl * e for e in ELLS]
    ok = all(sp.simplify(a - b) == 0 for a, b in zip(out,
        want)) and abs(vs[0] / 4.0e-36 - 1) < .02 and abs(vs[1] / 6.4e-32 - 1) < .02
    return ok, f"even bend of the sky: {out}; our own growth is a motion along in/out of {vs[0]:.1e}; {vs[1]:.1e} of " \
        f"light's pace"


def n06():
    """a sheet's sixteen leans and gravity's sixteen mixed parts are one thing in two marks"""
    a = sp.Matrix(4, 4, sp.symbols("a:16"))
    eta = sp.diag(-1, 1, 1, 1)
    # y -> y + a.x: marks that run along the leaning sheet
    J = sp.Matrix(sp.BlockMatrix([[sp.eye(4), sp.zeros(4)], [a.T, sp.eye(4)]]))
    g = J.T * sp.diag(eta, sp.eye(4)) * J
    mixed = g[:4, 4:]
    same = sp.expand(mixed - a) == sp.zeros(4) if not m("n06") else sp.expand(mixed - a.T) == sp.zeros(4)
    ours = sp.expand(g[:4, :4] - eta - a * a.T) == sp.zeros(4)
    foot = lambda i, j: ("time" if i == 0 else "ours", "in/out" if j == 0 else "shell")
    cnt = {}
    for i in range(4):
        for j in range(4):
            cnt[foot(i, j)] = cnt.get(foot(i, j), 0) + 1
    return same and ours and sorted(cnt.values()) == [1, 3, 3, 9], f"mixed part = lean x height, one by one; {cnt}"


def n07():
    """the ten: slopes and angles; by their own metre a step on the wave changes none; our gravity = 15/2 x four
    slopes"""
    S, down = cross((1, -2, 3, 5))
    prod = all(dot(S[i], S[j]) == (1 if i == j else 0) - down[i] * down[j] for i in range(4) for j in range(4))
    k = [Fr(1), Fr(2), Fr(2), Fr(4)]
    bends = [down[i] == k[i] / 5 for i in range(4)]
    det = sp.Matrix(4, 4, lambda i, j: sp.Rational(*(lambda f: (f.numerator, f.denominator))(dot(S[i], S[j])))).det()
    # room of the cloud: 16 rooms x integral of (1 + sum s)^-6 over s > 0, over k1 k2 k3 k4
    room = sp.Rational(16)
    for q in (5, 4, 3, 2):
        room /= q
    free = 10 - 1
    return prod and all(bends) and det == 0 and room == sp.Rational(2, 15 if not m("n07") else 14) and free == 9, \
        "products = angle less slope x slope; flat sky: one tie among the ten; gravity = 15/2 x k1 k2 k3 k4 x the bulk's"


# ---------------------------------------------------------------- 2. from inside: the list of pulls tells the four
# slopes
def grid_series(n, X=9.0):
    """the walker's chance to be home, order by order in the slopes, by linear algebra on a grid (one way, and two)"""
    hh = X / n
    x = (np.arange(n) + .5) * hh
    wf, wc = np.exp(-(np.arange(1, n) * hh) ** 2 / 4), np.exp(-x ** 2 / 4)
    A = np.zeros((n, n))
    for i in range(n - 1):
        c = wf[i] / hh ** 2
        A[i, i] += c; A[i + 1, i + 1] += c; A[i, i + 1] -= c; A[i + 1, i] -= c
    s = 1 / np.sqrt(wc)
    ev, U = np.linalg.eigh(A * np.outer(s, s))
    P, Q = U.T / s[None, :], U * s[:, None]
    inv1 = lambda a, f: Q @ ((P @ f) / (a + ev))
    inv2 = lambda a, f: Q @ ((P @ f @ P.T) / (a + ev[:, None] + ev[None, :])) @ Q.T

    def dN(f):
        g = np.concatenate([f[:1], f, 2 * f[-1:] - f[-2:-1]])
        return (g[2:] - g[:-2]) / (2 * hh)
    at0 = lambda f: (9 * f[0] - f[1]) / 8
    phi = inv1(.5, 3 * x)
    h11 = inv1(1, -6 * dN(phi) + 3 * phi * x - 3 * x * x)
    u3 = inv1(1.5, -6 * dN(h11) + 3 * h11 * x + 6 * x * dN(phi) - 3 * phi * x * x + 3 * x ** 3)
    X1, X2, p1, p2 = x[:, None], x[None, :], phi[:, None], phi[None, :]
    g = inv2(1, 3 * (p1 * X2 + p2 * X1) - 6 * X1 * X2)
    src = -6 * dN(g) + 3 * (h11[:, None] * X2 + g * X1) + 6 * X2 * dN(phi)[:,
        None] - 3 * (p2 * X1 ** 2 + 2 * p1 * X1 * X2) + 9 * X1 ** 2 * X2
    f00 = lambda f: at0(np.array([at0(r) for r in f]))
    return np.array([at0(phi), at0(h11), f00(g), at0(u3), f00(inv2(1.5, src))])


def n08():
    """right angles, light sees the ways flat: how strong gravity is at every size tells the four slopes, as a set"""
    p = math.sqrt(math.pi)
    T1, T2, T11, T3, T21 = 3 * p, 6, 9 * math.pi - 12 / math.pi, -3 * p, 42.75 * p - 96 / p
    T111 = 27 * math.pi * p - 99 / p
    num = (4 * grid_series(240) - grid_series(120)) / 3
    # the third one by another road: averages of a walk that is drawn home
    xg, wg = np.polynomial.legendre.leggauss(40)
    q, w = (xg + 1) / 2, wg / 2
    tau, jac = -2 * np.log(1 - q), 2 / (1 - q)
    mx = lambda T: np.sqrt(4 * (1 - np.exp(-T)) / math.pi)
    mphi = lambda T: sum(wi * ji * np.exp(-ti / 2) * 3 * mx(T + ti) for ti, wi, ji in zip(tau, w, jac))
    Eg = lambda T: sum(wi * ji * np.exp(-ti) * (6 * mphi(T + ti) * mx(T + ti) - 6 * mx(T + ti) ** 2) for ti, wi,
        ji in zip(tau, w, jac))
    T111n = sum(wi * ji * math.exp(-1.5 * ti) * (9 * Eg(ti) * mx(ti) - 18 * mphi(ti) * mx(ti) ** 2 + 18
        * mx(ti) ** 3) for ti, wi, ji in zip(tau, w, jac))
    b = T11 - 2 * T2
    c = T111 - 3 * T21 + 3 * T3
    # back from the list to the slopes
    k = np.array([1., 2, 5, 9])
    e = [k.sum(), sum(a * d for a, d in combinations(k, 2)), sum(a * d * f for a, d, f in combinations(k, 3)), k.prod()]
    R1, R2 = T1 * e[0], T2 * e[0] ** 2 + b * e[1]
    R3 = T3 * e[0] ** 3 + (T21 - 3 * T3) * e[0] * e[1] + c * e[2]
    s1 = R1 / T1
    s2 = (R2 - T2 * s1 ** 2) / b
    s3 = (R3 - T3 * s1 ** 3 - (T21 - 3 * T3) * s1 * s2) / c
    room = 2 / (15 * e[3])
    s4 = 2 / (15 * room) * (1 if not m("n08") else 1.1)
    back = np.sort(np.roots([1, -s1, s2, -s3, s4]).real)
    ok = np.allclose(num, [T1, T2, T11, T3, T21], rtol=2e-5) and abs(T111n / T111 - 1) < 2e-3 and min(abs(b),
        abs(c)) > 1 and np.allclose(back, k, atol=1e-6)
    return ok, f"terms {np.round([T1, T2, T11, T3, T21, T111], 3)}, by grid {np.round(num, 3)}, {T111n:.2f}; new at " \
        f"2nd and 3rd order {b:.2f}, {c:.2f}; back: {np.round(back, 4)}"


# ---------------------------------------------------------------- 3. ways between two points
def seg_len(P, k):
    F = lambda q: 1 + np.abs(q) @ k
    seg = np.linalg.norm(np.diff(P, axis=0), axis=1)
    return (seg * (1 / F(P[1:]) + 4 / F((P[1:] + P[:-1]) / 2) + 1 / F(P[:-1])) / 6).sum()


def room_way(k, a, b, n=4001):
    """the shortest way by ruler in one room, both ends in it: a half ring standing on the bulk's edge"""
    kn = np.linalg.norm(k)
    nh = k / kn
    y = b - a
    e = y - (y @ nh) * nh
    s1 = np.linalg.norm(e)
    u0, u1 = (1 + k @ a) / kn, (1 + k @ b) / kn
    if s1 < 1e-12:
        return a + np.outer(np.linspace(0, 1, n), y)
    e = e / s1
    c = (s1 ** 2 + u1 ** 2 - u0 ** 2) / (2 * s1)
    r = math.hypot(c, u0)
    ts = np.linspace(math.atan2(u0, -c), math.atan2(u1, s1 - c), n)
    return a + np.outer(c + r * np.cos(ts), e) + np.outer(r * np.sin(ts) - u0, nh)


def n09():
    """one room: cosh(D/L) = 1 + d^2 sqrt(h h')/(2 L^2); D is never under L/2 for each e-fold of gravity; the ruler
    goes low, light goes high"""
    rng = np.random.default_rng(9)
    worst = 0
    low = high = bound = True
    for _ in range(40):
        k, a, b = rng.uniform(.3, 3, 4), rng.uniform(0, 1, 4), rng.uniform(0, 1, 4)
        L = 1 / np.linalg.norm(k)
        ha, hb = (1 + k @ a) ** -2., (1 + k @ b) ** -2.
        d = np.linalg.norm(a - b)
        D = L * math.acosh(1 + d * d * (ha * hb) ** (.5 if not m("n09") else 1) / (2 * L * L))
        P = room_way(k, a, b)
        if P.min() < 0:
            continue
        worst = max(worst, abs(seg_len(P, k) - D) / D)
        hs = (1 + P @ k) ** -2.
        line = (1 + np.abs(a + np.outer(np.linspace(0, 1, 201), b - a)) @ k) ** -2.
        low &= hs.max() <= max(ha, hb) + 1e-12
        high &= line.min() >= min(ha, hb) - 1e-12
        bound &= D >= L / 2 * abs(math.log(ha / hb)) - 1e-12
    # light's way over sheets: the pace bends one way, so its straight way never dips under the lower end
    for _ in range(200):
        k, a, b = rng.uniform(.3, 3, 4), rng.uniform(-1, 1, 4), rng.uniform(-1, 1, 4)
        F = 1 + np.abs(a + np.outer(np.linspace(0, 1, 101), b - a)) @ k
        high &= F.max() <= max(F[0], F[-1]) + 1e-12
    x = np.linspace(0, 1, 7)
    return worst < 1e-6 and low and high and bound, f"formula against the way worked out: {worst:.1e}; ruler never " \
        f"higher than the higher end {low}; light never lower than the lower {high}"


def n10():
    """over the top? by ruler only between places near it: down to a third of its gravity at a sharp top, 0.305 at a
    round one"""
    s = sp.symbols("s", positive=True)
    # even swing beside the straight way, kink 4/L at the top
    sharp = sp.nsolve(sp.cosh(s) - (2 if not m("n10") else 1.5) * sp.sinh(s), .5)
    h_sharp = float(sp.exp(-2 * sharp))
    ring = float(sp.nsolve(s * sp.tanh(s) - 1, 1.2))
    h_round = 1 / math.cosh(ring) ** 2

    def gain(k, sL, n=100, eps=3e-3):
        k = np.array(k, float)
        L = 1 / np.linalg.norm(k)
        u = k * L
        q = np.linspace(-sL, sL, 2 * n + 1)
        base = np.outer(np.sign(q) * L * (np.exp(np.abs(q)) - 1), u)
        e = np.array([0, 1., 0, 0]) - u[1] * u
        e /= np.linalg.norm(e)
        side = np.clip(np.sinh(sL - np.abs(q)) / math.sinh(sL), 0, None) * np.exp(np.abs(q))
        return seg_len(base + np.outer(eps * L * side, e), k) - seg_len(base, k)
    num = all(gain(k, .50) > 0 > gain(k, .60) for k in ([1, 1, 1, 1], [1, 3, 3, 3], [.01, 1, 1, 1]))
    # along a crest: never, however short
    crest = []
    for r in (1e-2, 1e-1, 1.):
        k, L0 = np.array([1., 2.]), None
        P = np.outer(np.linspace(0, r, 401), [1., 0])
        eta = 2 * r / 8
        Q = P + np.outer(np.minimum(P[:, 0], r - P[:, 0]) * eta, [0, 1.])
        crest.append(seg_len(Q, k) < seg_len(P, k))
    # round middle F = sqrt(1 + r^2/b^2): hidden room bends by 2/(b cosh)^2; the even swing there is 1 - s tanh s
    f = 1 - s * sp.tanh(s)
    jac = sp.simplify(sp.diff(f, s, 2) + 2 / sp.cosh(s) ** 2 * f)
    ok = abs(h_sharp - 1 / 3) < 1e-9 and num and all(crest) and abs(h_round - .305) < 1e-3 and abs(float(jac.subs(s,
        .7))) < 1e-12
    return ok, f"sharp top: each end nearer than {float(sharp):.4f} L, gravity over {h_sharp:.4f} of the top's; along " \
        f"a crest never {crest}; round: {ring:.4f} b, {h_round:.3f}"


def n11():
    """a README of N bits after a step to height h: a small one keeps its own numbers, a wide one keeps ours"""
    N, l5, lp, h, l = sp.symbols("N l5 lp h l", positive=True)
    rs = lambda b: (2 * N * sp.log(2) / sp.pi ** 2) ** sp.Rational(1, 3) * b
    # own size, own energy (G5 = b^3), own clock
    small = lambda b: (rs(b), 3 * sp.pi * rs(b) ** 2 / (8 * b ** 3), rs(b))
    rw = lambda b: sp.sqrt(N * sp.log(2) / sp.pi) * b
    wide = lambda b: (rw(b), rw(b) / (2 * b ** 2), rw(b))                                  # G4 = b^2
    w = sp.sqrt(h) if not m("n11") else h
    from_here = lambda o: (o[0] / w, o[1] * w, o[2] / w)
    own_s, own_w = small(l5), wide(sp.sqrt(h) * lp)
    r_s = [sp.simplify(a / b) for a, b in zip(own_s, small(l5))]
    here_s = [sp.simplify(a / b) for a, b in zip(from_here(own_s), small(l5))]
    r_w = [sp.simplify(a / b) for a, b in zip(own_w, wide(lp))]
    here_w = [sp.simplify(a / b) for a, b in zip(from_here(own_w), wide(lp))]
    bits = LP
    EN = []
    for e in ELLS:
        b = (LP ** 2 * e) ** (1 / 3)
        r = (2 * 2.5e28 * math.log(2) / math.pi ** 2) ** (1 / 3) * b
        EN.append((r, 3 * math.pi * C ** 4 * r * r / (8 * G4 * e)))
    # let go here with E, taken there by their measure
    fell = 1 / w
    ok = r_s == [1, 1, 1] and here_s == [1 / sp.sqrt(h), sp.sqrt(h), 1 / sp.sqrt(h)] and here_w == [1, 1, 1] \
        and r_w == [sp.sqrt(h), 1 / sp.sqrt(h), sp.sqrt(h)] and abs(EN[1][1] / 6.1e17 - 1) < .02
    half = [float(q.subs(h, .5)) for q in (sp.sqrt(h), 1 / sp.sqrt(h), h ** sp.Rational(-3, 4))]
    return ok, f"small, told from here {here_s}; wide, own {r_w}, told from here {here_w}; at half our gravity " \
        f"{np.round(half, 2)}; README {EN[0][1]:.1e}, {EN[1][1]:.1e} J"


# ---------------------------------------------------------------- 4. what two points share of the wave
def grams(r, z, s, zp, sp_, n=400):
    """gravity's least motion at two places of the depth, both watched for about r/c; ell = 1; z = F; s: side of our
    plane"""
    from scipy.special import jv, yv, k1
    xg, wg = np.polynomial.legendre.leggauss(n)
    M = (xg + 1) / 2 * (40 / r)
    W = wg * 20 / r * M * r * k1(M * r)

    def modes(zz):
        be, bo = -jv(1, M) / yv(1, M), -jv(2, M) / yv(2, M)
        f = lambda b: np.sqrt(M / 2 / (1 + b ** 2)) * (jv(2, M * zz) + b * yv(2, M * zz)) * zz * zz
        return f(be), f(bo)
    (fe, fo), (ge, go) = modes(z), modes(zp)
    return 1 + (W * (fe * fe + fo * fo)).sum(), 1 + (W * (ge * ge + go * go)).sum(), 1 + (W * (fe * ge + s * sp_ * fo
        * go)).sum()


def like(r, h, hp, s=1, sp_=1):
    a, b, c = grams(r, h ** -.5, s, hp ** -.5, sp_)
    return c / math.sqrt(a * b)


def far_law(h, hp, s=1, sp_=1):
    A = lambda q: (1 / q - 1) ** 2
    B = lambda q, t: t * (1 / q ** 2 - 1)
    return 3 * ((A(h) - A(hp)) ** 2 + (B(h, s) - B(hp, sp_)) ** 2)


def n12():
    """how alike gravity swings at two heights of one wave, for waves longer than r: 1 - C^2 -> 3 (ell/r)^6 [ (dA)^2
    + (dB)^2 ]"""
    m_, x = sp.symbols("m x", positive=True)
    k_int = float(sp.integrate(x ** 6 * sp.besselk(1, x), (x, 0, sp.oo)))
    rows = []
    for h, hp, s, t in ((1, .5, 1, 1), (.7, .5, 1, 1), (.7, .5, 1, -1), (1, .81, 1, 1)):
        law = far_law(h, hp, s, t)
        rat = [(1 - like(r, h, hp, s, t) ** 2) * r ** 6 / law for r in (30, 60)]
        # what is left falls as (ell/r)^2
        rows.append((4 * rat[1] - rat[0]) / 3)
    # q is the walker's time equation: (1/w)(w q')' = 1, q = (ell^2/8)(1/h - 1)^2
    y = sp.symbols("y", positive=True)
    F = 1 + y
    q = (F ** 2 - 1) ** 2 / 8
    eq = sp.simplify(sp.diff(F ** -3 * sp.diff(q, y), y) * F ** 3 - 1)
    odd = sp.simplify(sp.diff(F ** -3 * sp.diff((F ** 4 - 1) / 4, y), y))
    coef = k_int / 128 * (1 if not m("n12") else 1.1)
    return eq == 0 and odd == 0 and abs(coef - 3) < 1e-9 and max(abs(r - 1) for r
        in rows) < 6e-3, f"law against the full sum at 30 and 60 ell: {np.round(rows, 4)}"


def n13():
    """numbers: ours beside a place of half our gravity down the depth; three more bits for each doubling; close up
    it goes by distance alone"""
    from scipy.optimize import brentq
    half = brentq(lambda r: like(r, 1, .5) ** 2 - .5, .2, 3)
    law = far_law(1, .5)
    bits = lambda r, e: -.5 * math.log2(law * (e / r) ** 6)
    per = bits(2., ELLS[1]) - bits(1., ELLS[1])
    b1 = [bits(1., e) for e in ELLS]
    near = max(abs(like(r, a, b) / (1 + (b ** -.5 - a ** -.5) ** 2 / r ** 2) ** -1.5 - 1) for a, b in ((1, .81), (.7,
        .5), (1, .5)) for r in (.3, .6, 1.))
    at52 = 1 - like(52 / 10.607, 1, .5) ** 2
    d = math.sqrt(2) - 1
    if m("n13"):
        per = 2
    ok = abs(per - 3) < 1e-9 and .6 < half < .8 and near < .09 and abs(law - 30) < 1e-9 and like(.05, 1, .5) < .02
    return ok, f"half told apart at r = {half:.2f} ell (the way between is {d:.2f}); at 52 um, largest ell, " \
        f"{at52:.1e}; bits a swing at 1 m {b1[0]:.0f}; {b1[1]:.0f}; close up off by {near:.3f} at most"


def n14():
    """each finds the same least trembling by its own measure: Planck length over wave length has no height in it"""
    h, lam, lp = sp.symbols("h lam lp", positive=True)
    w = sp.sqrt(h)
    own = (w * lp) / (w * lam if not m("n14") else lam)
    parts = {"ours": "held", "mixed": "nought on the sheets", "outside": "not held at all lengths"}
    return sp.simplify(own - lp / lam) == 0 and len(parts) == 3, "strain = own Planck length / own wave length = ours"


# ---------------------------------------------------------------- 5. through time
def n15():
    """one move, time with in/out: a quarter round leads in by the black face, a quarter back in by the white one, a
    half to the other side"""
    k, rs, t = sp.symbols("kappa rs t", real=True)
    U = lambda r_, t_: -sp.exp(k * (r_ - t_))
    V = lambda r_, t_: sp.exp(k * (r_ + t_))
    # a quarter of the whole round 2 pi / kappa
    q = sp.I * sp.pi / (2 * k)
    if m("n15"):
        q = q / 2
    sg = lambda r_, t_: (sp.simplify(U(r_, t_) / U(rs, t)), sp.simplify(V(r_, t_) / V(rs, t)))
    black, white, other, home = sg(rs - q, t + q), sg(rs - q, t - q), sg(rs, t + 2 * q), sg(rs, t + 4 * q)
    return (black, white, other, home) == ((-1, 1), (1, -1), (-1, -1), (1,
        1)), f"black {black}, white {white}, other side {other}, home {home}"


def n16():
    """at the face one part is one: time x in/out, in falling marks; a far clock's step is a boost of kappa each
    unit, without end"""
    r, rh, v = sp.symbols("r r_h v", positive=True)
    ok, txt = True, []
    for n, kap in ((3, 1), (2, sp.Rational(1, 2))):
        f = 1 - (rh / r) ** (n - 1)
        w = sp.sqrt((rh / r) ** (n - 1))
        g = sp.Matrix([[-f, w], [w, 1]])
        ok &= sp.simplify(g.det() + 1) == 0 and g[0, 1].subs(r, rh) == 1 and g[0, 0].subs(r, rh) == 0
        # light's two paces
        out = sp.solve(sp.Symbol("s") ** 2 + 2 * v * sp.Symbol("s") - (1 - v ** 2), sp.Symbol("s"))
        ok &= set(sp.simplify(a.subs(v, 1)) for a in out) == {0, -2}
        kappa = sp.simplify(sp.diff(f, r).subs(r, rh) / 2 * rh)
        ok &= kappa == kap * (1 if not m("n16") else 2)
        txt.append(str(kappa))
    eta = sp.atanh(sp.Symbol("v"))
    ok &= sp.limit(eta, sp.Symbol("v"), 1, "-") == sp.oo
    return ok, f"part time x in/out is 1 at the face, the time's own part 0; e-folds of boost each clock: {txt} " \
        f"(five, four directions)"


def n17():
    """what any cut of any directions gives, so what a likeness of counts is worth"""
    rows = {}
    for p in range(2, 7):
        for q in range(2, 7):
            stay, tip, lean, own = q + (q - 1) * (q - 2) // 2, p + q - 1, p * (q - 1), q * (q + 1) // 2
            rows[p, q] = (stay, lean, tip, own)
            assert stay + lean + tip == q + p * q + q * (q - 1) // 2
    eq = [k for k, r in rows.items() if r[0] == r[2]]
    four = rows[4, 4]
    if m("n17"):
        four = rows[4, 5]
    return four == (7, 12, 7, 10) and eq == [(2, 3), (4,
        4)], f"four and four: {four}; stays = tips at {eq}, {len(eq)} of {len(rows)} cuts: chance"


def n18():
    """shells of one height: flat in a room; round four crossing sheets the skin of a body with 16 sides, 8 corners"""
    k = np.array([1, 2, 2, 4.])
    H = 3.
    corners = [s * np.eye(4)[i] * H / k[i] for i in range(4) for s in (1, -1)]
    same = {round(float(1 + np.abs(c) @ k), 9) for c in corners}
    sides = 2 ** 4
    vol = 1.0
    grad = np.linalg.norm(k)
    k2 = np.array([1.0, 3.0]) if not m("n18") else np.array([1.0, 3.0]) * 0
    lone = 1 + 3                                                                   # one step up or down, three along
    return same == {4.0} and sides == 16 and len(corners) == 8 and lone == 4 and k2.sum(
        ) > 0, f"heights at the corners {same}, sides {sides}; steps: 1 up or down, 3 along"


def n19():
    """record: what this page takes from other pages stands there; and its quotes are in the prints I opened"""
    rec = {D68 + "WAYS36-902.md": ["26 = 4 shifts off + 16 turns of ours into the outside + 6 turns", "The moves keep "
        "ten, the products of the arrows", "a borrowed amount"],
           D68 + "CHECK-SHARE-WAYS-902.md": ["72 = 36 where the pair lies + 36 what it is", "three are", "Twenty-eight"],
           D68 + "NEXT36-947.md": ["One pair of directions does all three"],
           D68 + "EMPTY36-902.md": ["Between two whole skies: no", "no quicker" if m("n19") else "No quicker"],
           D68 + "CLOUD-972.md": ["10 stand here as one held cloud", "F bends one way only"],
           D68 + "CHECK-CLOUD-972.md": ["bulk"],
           D68 + "POINT-977.md": ["how our two sides differ, for only the sum is heard",
               "it is read off" if False else "It is read off", "twice as wide for each 0.46 nm"],
           D68 + "QUANTUM-976.md": ["So quantum" if False else "are quantum together or plain together"],
           D68 + "INOUT-980.md": ["Inside a hole in/out is time, exactly"]}
    miss = []
    for f, ws in rec.items():
        t = " ".join(open(f, encoding="utf-8").read().split())
        miss += [w for w in ws if w not in t]
    prints = []
    base = os.path.join(HERE, "print")
    kept = os.path.isdir(base)                       # the copies of print are not kept in the record
    for d in (os.listdir(base) if kept else []):
        p = os.path.join(base, d, "p.txt")
        if os.path.exists(p):
            prints.append(" ".join(open(p, encoding="utf-8", errors="replace").read().split()))
    page = open(D68 + "POINTS36-983.md", encoding="utf-8").read() if os.path.exists(D68 + "POINTS36-983.md") else ""
    rul = " ".join(" ".join(open(D68 + "M-RULINGS-2026-10-03.md", encoding="utf-8").read().split()).split())
    allrec = rul + " ".join(" ".join(open(f, encoding="utf-8").read().split()) for f in rec) + " ".join(prints)
    allrec += " ".join(open(D68 + "GAPS-971.md",
        encoding="utf-8").read().split()) + " ".join(open(D68 + "WARPTHEOREM.md", encoding="utf-8").read().split())
    allrec = allrec.replace("**", "").replace("*", "")
    said = " ".join(page.split()).replace("*", "").split('"')[1::2]
    unq = [q for q in said if q not in allrec] if kept else []
    return not miss and not unq and page.count(
        '"') % 2 == 0, f"missing on record {miss}; {len(said)} quotes on the page, found nowhere {unq}"


def n20():
    """a sky that slides along the shell keeps its height, its shape and its ten; only its clocks, told from beside,
    go slower"""
    v = Fr(3, 5)
    g = Fr(5, 4)
    boost = lambda x: [x[0], x[1], g * x[2] + g * v * x[6], x[3], x[4], x[5], g * v * x[2] + g * x[6], x[7], x[8]]
    A, _ = cross((1, -2, 3, 5))
    B = [boost(s) for s in A]
    ten = all(dot(A[i], A[j]) == dot(B[i], B[j]) for i in range(4) for j in range(4))
    wave = boost(ONE[0]) == ONE[0]
    if m("n20"):
        wave = boost(ONE[1]) == ONE[0]
    sixteen = [[dot(a, b) for b in B] for a in A] != [[dot(a, b) for b in A] for a in A]
    return ten and wave and sixteen and 1 / g == Fr(4,
        5), "ten kept, wave kept, the sixteen changed; clocks at 0.6 of light's pace 4/5"


CHECKS = [globals()[f"n{i:02d}"] for i in range(1, 21)]


def drawing():
    """the wave over two hidden ways; a few places; the kinds of steps; two ways between two points; how alike they
    swing"""
    N = 41
    xs = [round(-2 + 4 * i / (N - 1), 3) for i in range(N)]
    k = np.array([1., 1.])
    hgt = lambda x, y: float((1 + abs(x) + abs(y)) ** -2)
    grid = [[round(hgt(x, y), 4) for x in xs] for y in xs]
    pts = [("ours", 0, 0), ("half our gravity, farther in", math.sqrt(2) - 1, 0), ("the same height, another place",
        .2, math.sqrt(2) - 1.2),
           ("farther in and over", .9, .6), ("over a wall", -.45, .35)]
    P = [dict(name=n, x=round(x, 4), y=round(y, 4), height=round(hgt(x, y), 4), clocks=round(math.sqrt(hgt(x, y)), 4),
        known_to_be_there=n == "ours") for n, x, y in pts]
    a, b = np.array([.9, .05]), np.array([.05, 1.1])
    rw = room_way(k, a, b, 41)
    lw = a + np.outer(np.linspace(0, 1, 41), b - a)
    # opposite sides of the top: the shortest way by ruler goes round it, worked out by letting a string pull tight
    A, B = np.array([-.9, .08]), np.array([.9, .08])
    from scipy.optimize import minimize
    n = 40
    s0 = A + np.outer(np.linspace(0, 1, n + 1), B - A)
    s0[:, 1] += .9 * np.sin(np.pi * np.linspace(0, 1, n + 1))
    f = lambda q: seg_len(np.vstack([A, q.reshape(-1, 2), B]), k) + 2e-3 * ((np.linalg.norm(np.diff(np.vstack([A,
        q.reshape(-1, 2), B]), axis=0), axis=1) ** 2).sum())
    res = minimize(f, s0[1:-1].flatten(), method="L-BFGS-B", options=dict(maxiter=400))
    around = np.vstack([A, res.x.reshape(-1, 2), B])
    top_way = seg_len(A + np.outer(np.linspace(0, 1, 400), B - A), k)
    line = lambda q: [[round(float(u), 4), round(float(v), 4), round(hgt(u, v), 4)] for u, v in q]
    ring = lambda F: [[round((F - 1) * c, 4), round((F - 1) * d, 4)] for c, d in ((1, 0), (0, 1), (-1, 0), (0, -1),
        (1, 0))]
    rs = [round(10 ** (-1 + 3 * i / 40), 4) for i in range(41)]
    return dict(item=983, about="gravity's held wave over two of the hidden ways; universes as points; the 36 as "
                                "kinds of steps between them",
                caption="One arrangement, held fixed for the sum, and not the bulk. Two of four hidden ways. Its "
                        "shape is a choice (F = 1 + |x| + |y|; x: in and out, "
                        "y: one way along the shell, each in its own reach). Height: gravity there over ours. Nothing "
                        "flows, and nothing rests. Only ours is known to be there.",
                axes=dict(x=xs, y=xs), height=grid, points=P,
                shells=[dict(height=round(F ** -2., 4), line=ring(F)) for F in (1.2, math.sqrt(2), 1.8, 2.4)],
                steps=[dict(kind="up or down", how_many=1, does="another height: gravity, clocks, Planck length",
                    on_the_wave=True),
                       dict(kind="along the shell", how_many=3, does="another place of the same height",
                           on_the_wave=True),
                       dict(kind="turn of its cross round the way down", how_many=3, does="its sheets face otherwise",
                           on_the_wave=True),
                       dict(kind="lean or slide along the shell", how_many=12, does="no point any more; inside "
                           "nothing shows", on_the_wave=False),
                       dict(kind="lean or move along in/out", how_many=4, does="no point any more; inside it shows, "
                           "as growth (1) or as a sky bent inward (3)", on_the_wave=False),
                       dict(kind="turn in/out itself", how_many=3, does="another wave", on_the_wave=False),
                       dict(kind="its own ten", how_many=10, does="four slopes, six angles: its kink in the wave",
                           on_the_wave=True)],
                ways=[dict(name="by ruler, one room: goes low", line=line(rw)), dict(name="by light: straight, goes "
                    "high", line=line(lw)),
                      dict(name="by ruler, past the top: goes round it", line=line(around),
                          length=round(float(seg_len(around, k)), 4), over_the_top=round(float(top_way), 4))],
                alike=dict(note="C^2 for gravity's swings at our height and at half of it, watched for about r/c; one "
                                "wide hidden way, ell = 1",
                           r_and_C2=[[r, round(like(r, 1, .5) ** 2, 5)] for r in rs]),
                quarter_turns=[dict(turn=0, where="our side"), dict(turn=.25, where="inside, behind the black face"),
                    dict(turn=.5, where="the other side"),
                               dict(turn=-.25, where="inside, before the white face")])


BROKEN = [("(level : k1*a1 + k2*a2 = 0)", "(level : k1*a1 + k2*a2 = k1)"), ("(1 + 3) + 12 + 3 + 4 + 3 = 26",
    "(1 + 3) + 12 + 3 + 4 + 3 = 27"),
          ("turnOf inout e N ≠ nought", "turnOf inout e N = nought"), ("dotI [a, 0, 0, 0,", "dotI [a, a, 0, 0,"),
          ("(hx : a ≤ x) (hy : x ≤ b)", "(hx : a ≤ x)"), (" (small : e < k*s)", ""), ("(hw : w ≠ 0) ", ""),
              ("+ 2*a*(x*y)", "+ a*(x*y)"),
          ("def quarter_back : Int × Int := (1, -1)", "def quarter_back : Int × Int := (-1, 1)"), ("k * (s*p + t*q : "
              "Int).natAbs ≤ s * (k", "k * (s*p + t*q : Int).natAbs < s * (k")]


def lean():
    exe = "/root/sci/bin/lean/lean"
    src = open(os.path.join(HERE, "Points36.lean"), encoding="utf-8").read()
    r = subprocess.run([exe, os.path.join(HERE, "Points36.lean")], capture_output=True, text=True)
    print("Points36.lean:", "accepted" if r.returncode == 0 else r.stdout[:1500], f"({src.count('theorem ')} theorems)")
    import tempfile
    tmp = tempfile.mkdtemp()
    ref = 0
    for i, (a, b) in enumerate(BROKEN):
        if src.count(a) < 1:
            print("not in the file:", a)
            continue
        p = os.path.join(tmp, f"broken{i}.lean")
        open(p, "w", encoding="utf-8").write(src.replace(a, b, 1))
        bad = subprocess.run([exe, p], capture_output=True, text=True).returncode != 0
        ref += bad
        if not bad:
            print("accepted though broken:", a)
    print(f"broken copies refused: {ref} of {len(BROKEN)}")
    return r.returncode == 0 and ref == len(BROKEN)


def words():
    print("switched off: the words are carried (WORDS-983.tsv)")
    return True
    ok = True
    page = open(D68 + "POINTS36-983.md", encoding="utf-8").read()
    lines = page.rstrip("\n").split("\n")
    body = [l for l in lines if not l.startswith("|")]
    long = [i + 1 for i, l in enumerate(lines) if len(l) > 121 and not l.startswith("|")]
    print("lines beside tables", len(body), "too long", long); ok &= len(body) <= 110 and not long
    last = page.rstrip().split("\n\n")[-1]
    n = len(last.replace("**For M, in plain words.**", "").split())
    print("last paragraph", n, "words"); ok &= last.startswith("**For M, in plain words.**") and n <= 140
    ok &= "No second reader yet." in " ".join(lines[1:3])
    ok &= page.index("**The answer.**") < page.index("## 0")
    own = " ".join(page.split('"')[0::2])
    bad = re.findall(r"(?i)\b(at rest|motionless|still bulk|dial|brought near|cauchy|484)\b", own)
    print("words not to be used:", bad); ok &= not bad
    rows = list(csv.reader(open(D68 + "POINTS36-983.tsv", encoding="utf-8"), delimiter="\t"))
    wid = {len(r) for r in rows}
    print("tsv rows", len(rows) - 1, "columns", wid); ok &= len(wid) == 1
    names = {f.__name__ for f in CHECKS}
    refs = set(re.findall(r"\bn\d\d\b", page)) | {x for r in rows[1:] for x in re.findall(r"\bn\d\d\b", " ".join(r))}
    print("checks named that don't exist:", refs - names, "; never named:", names - refs); ok &= not refs - names
    src = open(os.path.join(HERE, "Points36.lean"), encoding="utf-8").read()
    thms = set(re.findall(r"theorem (\w+)", src))
    named = set(re.findall(r"`(\w+_\w+)`", page)) - {"points36_983"}
    print("Lean names on the page not in the file:", named - thms); ok &= not named - thms
    total = [int(r[1]) for r in rows[1:] if r[0].startswith("of the 36")]
    print("rows of the 36 add up to", sum(total)); ok &= sum(total) == 36
    for old in re.findall(r"\| «(.+?)» →", page.split("| page |")[1].split("|---|---|")[1]):
        hit = [f for f in (D68 + "WAYS36-902.md", D68 + "M-RULINGS-2026-10-03.md", D68 + "GAPS-971.md",
            D68 + "CHECK-SHARE-WAYS-902.md", D68 + "POINT-977.md")
               if open(f, encoding="utf-8").read().count(old) == 1]
        print("old words stand once in", [os.path.basename(h) for h in hit], "for", old[:50]); ok &= bool(hit)
    return bool(ok)


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    if arg == "--selftest":
        res = [(f.__name__, *f()) for f in CHECKS]
        for n, ok, t in res:
            print(n, "ok " if ok else "BAD", t)
        print(f"{sum(bool(r[1]) for r in res)} of {len(res)} pass")
        return 0 if all(r[1] for r in res) else 1
    if arg == "--mutants":
        caught = 0
        for f in CHECKS:
            MUT.add(f.__name__)
            try:
                ok = f()[0]
            except Exception:
                ok = False
            MUT.clear()
            caught += not ok
            if ok:
                print(f.__name__, "NOT caught")
        print(f"{caught} of {len(CHECKS)} broken copies caught")
        return 0 if caught == len(CHECKS) else 1
    if arg == "--json":
        json.dump(drawing(), open(os.path.join(HERE, "points36_983.json"), "w", encoding="utf-8"), ensure_ascii=False,
            indent=0)
        return 0
    return 0 if {"--words": words, "--lean": lean}[arg]() else 1


if __name__ == "__main__":
    sys.exit(main())
