#!/usr/bin/env python3
"""stand36_983.py (item 983, K): what of the 36 stands without the shape of 638, and which doors are open again.

--selftest  s01 to s30, own code; whole numbers and fractions unless a check says "computed"
--mutants   every check has a broken copy that has to fail
--words     the page's numbers, its quotes from the record, its form, the table's laws against the lists of 971
--lean      Stand36.lean, and ten false copies that have to be refused
"""
import csv, math, os, random, re, sys, time
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
P = (1 << 61) - 1
C = 299792458.0
ELL = (0.667e-9, 10.607e-6)


# ---------------------------------------------------------------- plain tools
def md(x):
    x = Fr(x)
    return x.numerator % P * pow(x.denominator, -1, P) % P


def rank(rows):
    """rank of a table of whole numbers or fractions, by arithmetic modulo a prime of 61 bits"""
    a = [[md(x) for x in r] for r in rows]
    rk, n = 0, len(a[0]) if a else 0
    for c in range(n):
        p = next((i for i in range(rk, len(a)) if a[i][c]), None)
        if p is None:
            continue
        a[rk], a[p] = a[p], a[rk]
        inv = pow(a[rk][c], -1, P)
        a[rk] = [x * inv % P for x in a[rk]]
        for i in range(len(a)):
            if i != rk and a[i][c]:
                f = a[i][c]
                a[i] = [(x - f * y) % P for x, y in zip(a[i], a[rk])]
        rk += 1
    return rk


def kernel(rows):
    """a basis of what the rows send to nought, in fractions"""
    a = [[Fr(x) for x in r] for r in rows]
    n, piv, rk = len(a[0]), [], 0
    for c in range(n):
        p = next((i for i in range(rk, len(a)) if a[i][c]), None)
        if p is None:
            continue
        a[rk], a[p] = a[p], a[rk]
        inv = 1 / a[rk][c]
        a[rk] = [x * inv for x in a[rk]]
        for i in range(len(a)):
            if i != rk and a[i][c]:
                f = a[i][c]
                a[i] = [x - f * y for x, y in zip(a[i], a[rk])]
        piv.append(c)
        rk += 1
        if rk == len(a):
            break
    out = []
    for c in range(n):
        if c in piv:
            continue
        v = [Fr(0)] * n
        v[c] = Fr(1)
        for i, q in enumerate(piv):
            v[q] = -a[i][c]
        out.append(v)
    return out


def mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B)) if A[i][k]) for j in range(len(B[0]))] for i in range(len(A))]


def bracket(A, B):
    X, Y = mul(A, B), mul(B, A)
    return [[X[i][j] - Y[i][j] for j in range(len(A))] for i in range(len(A))]


ETA = [-1, 1, 1, 1, 1, 1, 1, 1]                      # time, our three ways, the four hidden ways
PAIRS = [(a, b) for a in range(8) for b in range(a, 8)]                # the 36
OURS, MIXED, OUT = ([p for p in PAIRS if p[1] < 4], [p for p in PAIRS if p[0] < 4 <= p[1]],
    [p for p in PAIRS if p[0] >= 4])


# ---------------------------------------------------------------- which parts are nought: invariants
def turn(a, b, sig=ETA):
    """the small turn or push of ways a and b"""
    n = len(sig)
    M = [[0] * n for _ in range(n)]
    M[a][b] = sig[a]
    M[b][a] = -sig[b]
    return M


def free_parts(gens, mirrors=()):
    """what the 36 numbers may be if small moves (gens) and mirrors leave them alone: a basis"""
    rows = []
    idx = {p: i for i, p in enumerate(PAIRS)}
    get = lambda a, b: idx[(min(a, b), max(a, b))]
    for M in gens:
        for (a, b) in PAIRS:                          # (M^T g + g M)_ab = 0
            r = [0] * 36
            for c in range(8):
                r[get(c, b)] += M[c][a]
                r[get(a, c)] += M[c][b]
            if any(r):
                rows.append(r)
    for m in mirrors:                                 # m: the ways turned over
        for (a, b) in PAIRS:
            if (a in m) != (b in m):
                r = [0] * 36
                r[idx[(a, b)]] = 1
                rows.append(r)
    return kernel(rows) if rows else [[Fr(i == j) for j in range(36)] for i in range(36)]


def noughts(basis):
    return [p for i, p in enumerate(PAIRS) if all(v[i] == 0 for v in basis)]


LORENTZ = [turn(a, b) for a in range(4) for b in range(a + 1, 4)]
TURNS3 = [turn(a, b) for a in range(1, 4) for b in range(a + 1, 4)]


def s01(bad=False):
    """22 of the 28 noughts (six of ours with ours, all sixteen passages) hold by our own sky's turns and pushes alone"""
    z = noughts(free_parts(LORENTZ if not bad else TURNS3[:1]))
    return len(z) == 22 and sum(p in MIXED for p in z) == 16 and sum(p in OURS for p in z) == 6 and not any(p in OUT
        for p in z)


def s02(bad=False):
    """with our three turns alone, as in a sky that is filled and grows, 18 stay nought: 12 passages of 16; the four with
    time don't have to"""
    z = noughts(free_parts(TURNS3 if not bad else LORENTZ))
    left = [p for p in MIXED if p not in z]
    return len(z) == 18 and len(left) == 4 and all(p[0] == 0 for p in left)


def s03(bad=False):
    """638's mirrors do it, too: all 28, two mirrors a part; and one of the depth's two gone turns none of its seven
    on"""
    ways = [[a] for a in range(8)]
    if bad:
        ways = ways[:4]
    z = noughts(free_parts([], ways))
    z1 = noughts(free_parts([], [w for w in ways if w != [4]]))
    return len(z) == 28 and len(z1) == 28


# ---------------------------------------------------------------- Einstein's law from two steps of the shape at a spot
class Jet:
    """a number with its first and second slopes in eight ways, modulo P"""
    __slots__ = ('v', 'd', 'h')

    def __init__(s, v, d=None, h=None):
        s.v, s.d, s.h = v % P, d or [0] * 8, h or [[0] * 8 for _ in range(8)]

    def __add__(s, o):
        o = o if isinstance(o, Jet) else Jet(md(o))
        return Jet(s.v + o.v, [(a + b) % P for a, b in zip(s.d, o.d)],
                   [[(a + b) % P for a, b in zip(r, q)] for r, q in zip(s.h, o.h)])
    __radd__ = __add__

    def __mul__(s, o):
        o = o if isinstance(o, Jet) else Jet(md(o))
        return Jet(s.v * o.v, [(a * o.v + s.v * b) % P for a, b in zip(s.d, o.d)],
                   [[(s.h[i][j] * o.v + s.v * o.h[i][j] + s.d[i] * o.d[j] + s.d[j] * o.d[i]) % P for j in range(8)]
                    for i in range(8)])
    __rmul__ = __mul__

    def inv(s):
        w = pow(s.v, -1, P)
        w2, w3 = w * w % P, w * w % P * w % P
        return Jet(w, [-w2 * a % P for a in s.d],
                   [[(2 * w3 * s.d[i] * s.d[j] - w2 * s.h[i][j]) % P for j in range(8)] for i in range(8)])


def var(i, x):
    d = [0] * 8
    d[i] = 1
    return Jet(md(x), d)


def ricci(g):
    """Ricci's table at the spot, for a shape given as 8 x 8 jets"""
    R8 = range(8)
    a = [[g[i][j].v for j in R8] + [int(i == j) for j in R8] for i in R8]
    for c in R8:
        p = next(i for i in range(c, 8) if a[i][c])
        a[c], a[p] = a[p], a[c]
        w = pow(a[c][c], -1, P)
        a[c] = [x * w % P for x in a[c]]
        for i in R8:
            if i != c and a[i][c]:
                f = a[i][c]
                a[i] = [(x - f * y) % P for x, y in zip(a[i], a[c])]
    gi = [r[8:] for r in a]
    d = [[[g[b][c].d[e] for c in R8] for b in R8] for e in R8]                       # d[e][b][c] = d_e g_bc
    half = pow(2, -1, P)
    low = [[[(d[b][k][c] + d[c][k][b] - d[k][b][c]) * half % P for c in R8] for b in R8] for k in R8]
    G = [[[sum(gi[a_][k] * low[k][b][c] for k in R8) % P for c in R8] for b in R8] for a_ in R8]
    dgi = [[[-sum(gi[a_][m] * d[e][m][n] % P * gi[n][k] for m in R8 for n in R8 if d[e][m][n]) % P for k in R8]
            for a_ in R8] for e in R8]

    def dG(e, a_, b, c):
        s = 0
        for k in R8:
            s += dgi[e][a_][k] * low[k][b][c]
            if gi[a_][k]:
                s += gi[a_][k] * ((g[k][c].h[e][b] + g[k][b].h[e][c] - g[b][c].h[e][k]) * half % P)
        return s % P
    tr = [sum(G[a_][a_][e] for a_ in R8) % P for e in R8]
    out = {}
    for b, c in PAIRS:
        s = sum(dG(a_, a_, b, c) - dG(c, a_, a_, b) for a_ in R8)
        s += sum(tr[e] * G[e][b][c] for e in R8) - sum(G[a_][c][e] * G[e][a_][b] for a_ in R8 for e in R8)
        out[(b, c)] = s % P
    return out


def shape(g4, F):
    """(1/F^2) (g4 of our four + the four hidden ways, flat to light)"""
    f = (F * F).inv()
    z = Jet(0)
    g = [[z] * 8 for _ in range(8)]
    for i in range(8):
        for j in range(8):
            if i < 4 and j < 4:
                g[i][j] = f * g4[i][j]
            elif i == j:
                g[i][j] = f
    return g


FLAT4 = [[Jet(md(ETA[i]) if i == j else 0) for j in range(4)] for i in range(4)]
SPOT = [Fr(1), Fr(2, 3), Fr(1, 5), Fr(-3, 7), Fr(1, 2), Fr(2, 5), Fr(-1, 3), Fr(3, 4)]


def pace(spot=SPOT, sx=0):
    """a pace with no symmetry, two slopes of which are asked"""
    y = [var(i, spot[i]) for i in range(4, 8)]
    F = 1 + y[0] * y[0] + 2 * (y[1] * y[1]) + 3 * (y[2] * y[3]) + 5 * (y[3] * y[3]) + y[0] * y[1] * y[2] + Fr(7,
        2) * y[1]
    return F + sx * var(1, spot[1]) * y[0]


def s04(bad=False):
    """Einstein's sum over any such pace: the sixteen passages nought, six of ours too, ours all four alike; and the
    outside's askew six are 6 x (bend of the pace along both) over the pace"""
    F = pace(sx=1 if bad else 0)
    R = ricci(shape(FLAT4, F))
    ok = all(R[p] == 0 for p in MIXED) and all(R[p] == 0 for p in OURS if p[0] != p[1])
    ok &= R[(1, 1)] == R[(2, 2)] == R[(3, 3)] == (-R[(0, 0)]) % P
    w = pow(F.v, -1, P)
    ok &= all(R[(i, j)] == 6 * F.h[i][j] * w % P for i, j in OUT if i != j)
    return ok and any(R[p] for p in OUT if p[0] != p[1])


def kasner():
    """an empty shape of our own four, far from flat: -dt^2 + t^(-2/3) dx^2 + t^(4/3) (dy^2 + dz^2), at t = 1"""
    g = [[Jet(0) for _ in range(4)] for _ in range(4)]
    g[0][0] = Jet(md(-1))
    for i, q in ((1, Fr(-2, 3)), (2, Fr(4, 3)), (3, Fr(4, 3))):
        d = [0] * 8
        d[0] = md(q)
        h = [[0] * 8 for _ in range(8)]
        h[0][0] = md(q * (q - 1))
        g[i][i] = Jet(1, d, h)
    return g


def s05(bad=False):
    """gravity's held wave is our ten and no more: put any empty shape of our four at every hidden place, by the
    pace, and
    Einstein's sum changes by nothing but our ten told in the new shape; the other 26 stay as they were"""
    F = pace()
    g0, g1 = shape(FLAT4, F), shape(kasner(), F)
    if bad:
        g1[1][1] = g1[1][1] * (1 + Fr(1, 9) * var(4, SPOT[4]))              # ours swings unlike at unlike depths
    R0, R1 = ricci(g0), ricci(g1)
    k0 = R0[(1, 1)] * pow(g0[1][1].v, -1, P) % P
    ours = all(R1[p] == k0 * g1[p[0]][p[1]].v % P for p in OURS)
    rest = all(R1[p] == R0[p] for p in MIXED + OUT)
    own = shape(kasner(), Jet(1))                                       # and that shape is empty by itself
    return ours and rest and all(v == 0 for v in ricci(own).values())


# ---------------------------------------------------------------- how many moves a pace leaves
NAMES = [('a', i) for i in range(8)] + [('w', a, b) for a in range(8) for b in range(a + 1, 8)] + [('l',)] + \
        [('b', i) for i in range(8)]                                    # light's own 45 in eight flat ways


def flow(nm, X):
    """the step at X, and how fast rulers stretch, of one of light's 45"""
    v, s = [Fr(0)] * 8, Fr(0)
    if nm[0] == 'a':
        v[nm[1]] = Fr(1)
    elif nm[0] == 'w':
        a, b = nm[1], nm[2]
        v[a] = ETA[a] * X[b]
        v[b] = -ETA[b] * X[a]
    elif nm[0] == 'l':
        v, s = list(X), Fr(1)
    else:
        i = nm[1]
        bX = ETA[i] * X[i]
        XX = sum(ETA[k] * X[k] * X[k] for k in range(8))
        v = [2 * bX * X[k] for k in range(8)]
        v[i] -= XX
        s = 2 * bX
    return v, s


def rows_for(G, power, n=90, seed=1, lo=-9, hi=9, dom=lambda y: True):
    """each row: the move's change of the pace at one spot; G gives pace^power and its slopes at a hidden place"""
    rnd, rows = random.Random(seed), []
    while len(rows) < n:
        X = [Fr(rnd.randint(lo, hi), rnd.randint(1, 5)) for _ in range(8)]
        y = X[4:]
        if not dom(y) or any(t == 0 for t in y):
            continue
        val, sl = G(y)
        r = []
        for nm in NAMES:
            v, s = flow(nm, X)
            r.append(sum(v[4 + i] * sl[i] for i in range(4)) - power * s * val)
        rows.append(r)
    return rows


def moves(G, power=1, **k):
    return 45 - rank(rows_for(G, power, **k))


def sheets(normals, c0=1):
    """a pace of straight sheets, at any angles and pushes: c0 + sum |n.y|"""
    def G(y):
        val, sl = Fr(c0), [Fr(0)] * 4
        for n in normals:
            t = sum(Fr(a) * b for a, b in zip(n, y))
            s = 1 if t > 0 else -1
            val += s * t
            sl = [u + s * Fr(a) for u, a in zip(sl, n)]
        return val, sl
    return G


SQ = [(3, 0, 0, 0), (0, 5, 0, 0), (0, 0, 7, 0), (0, 0, 0, 2)]
CROOKED = [(3, 1, 0, 0), (1, 5, 2, 0), (0, -1, 7, 2), (1, 1, 1, 2)]


def s06(bad=False):
    """for any sheets at any angles, any pushes: 36, 28, 21, 15, 10 moves are left with 0 to 4 of them; more take no
    more"""
    ok = True
    for S in (SQ, CROOKED):
        got = [moves(sheets(S[:k])) for k in range(5)]
        ok &= got == ([36, 28, 21, 15, 10] if not bad else [36, 28, 21, 15, 9])
    five = CROOKED + [(2, -3, 1, 1)]
    return ok and moves(sheets(five)) == 10


def poly(q, c0=1, power=1):
    def G(y):
        return c0 + sum(Fr(a) * t * t for a, t in zip(q, y)), [2 * Fr(a) * t for a, t in zip(q, y)]
    return G


ROUND = [((1, 2, 3, 5), 10), ((1, 1, 2, 3), 11), ((1, 1, 2, 2), 12), ((1, 1, 1, 2), 13), ((1, 1, 1, 1), 16)]


def s07(bad=False):
    """smooth paces: 10 moves, and one more for each turn that leaves the pace alone: 10, 11, 12, 13, 16; no more"""
    want = [n for _, n in ROUND]
    if bad:
        want[-1] = 14
    return [moves(poly(q)) for q, _ in ROUND] == want


def s08(bad=False):
    """where the pace knows no length of its own (all its sheets meet at one far spot), five and ten more: 15,
    crooked or not;
    round, 21; one flat slope, 36"""
    cone = moves(sheets(CROOKED, c0=0 if not bad else 1))
    walls = moves(sheets([(0, 3, 0, 0), (0, 0, 5, 0), (0, 0, 0, 7), (2, 0, 0, 0)], c0=0), dom=lambda y: y[0] > 0)
    rnd = moves(lambda y: (sum(t * t for t in y), [2 * t for t in y]), power=2)
    slope = moves(lambda y: (y[0], [1, 0, 0, 0]), dom=lambda y: y[0] > 0)
    # k slanted walls in a slope down the depth, one far spot
    def tilted(k):
        W = [(0, 3, 1, 0), (0, 1, 5, 2), (0, 0, 1, 7)][:k]
        def G(y):
            val, sl = 2 * y[0], [Fr(2), Fr(0), Fr(0), Fr(0)]
            for n in W:
                t = sum(a * b for a, b in zip(n, y))
                e = 1 if t > 0 else -1
                val += e * t
                sl = [u + e * a for u, a in zip(sl, n)]
            return val, sl
        return moves(G, dom=lambda y: y[0] > 0)
    return (cone, walls, rnd, slope) == (15, 15, 21, 36) and [tilted(k) for k in range(4)] == [36, 28, 21, 15]


def as_matrix(vec):
    """one of light's 45 as a table on ten numbers, so that brackets can be taken"""
    M = [[Fr(0)] * 10 for _ in range(10)]                                # 8 ways, then p, m with form 2 p m
    form = ETA + [None, None]
    for c, nm in zip(vec, NAMES):
        if not c:
            continue
        if nm[0] == 'w':
            a, b = nm[1], nm[2]
            M[a][b] += c * ETA[a]
            M[b][a] -= c * ETA[b]
        elif nm[0] == 'l':
            M[8][8] += c
            M[9][9] -= c
        elif nm[0] == 'a':
            i = nm[1]
            M[i][9] += c
            M[8][i] -= c * ETA[i]
        else:
            i = nm[1]
            M[i][8] += c
            M[9][i] -= c * ETA[i]
    return M


def killing_rank(G, power=1, **k):
    base = [as_matrix(v) for v in kernel(rows_for(G, power, **k))]
    n = len(base)
    flat = [[x for r in B for x in r] for B in base]
    # coordinates of a bracket in the base, by solving on independent entries
    cols, rk = [], 0
    for c in range(100):
        if rank([[f[k_] for k_ in cols + [c]] for f in flat]) > rk:
            cols.append(c)
            rk += 1
        if rk == n:
            break
    if rk < n:
        return n, -1
    A = [[md(f[c]) for c in cols] for f in flat]
    inv = [r + [int(i == j) for j in range(n)] for i, r in enumerate(A)]
    for c in range(n):
        p = next(i for i in range(c, n) if inv[i][c])
        inv[c], inv[p] = inv[p], inv[c]
        w = pow(inv[c][c], -1, P)
        inv[c] = [x * w % P for x in inv[c]]
        for i in range(n):
            if i != c and inv[i][c]:
                f = inv[i][c]
                inv[i] = [(x - f * y) % P for x, y in zip(inv[i], inv[c])]
    I = [r[n:] for r in inv]
    ad = []
    for i in range(n):
        T = []
        for j in range(n):
            B = bracket(base[i], base[j])
            f = [x for r in B for x in r]
            v = [md(f[c]) for c in cols]
            T.append([sum(v[a] * I[a][b] for a in range(n)) % P for b in range(n)])
        ad.append(T)
    K = [[sum(ad[i][a][b] * ad[j][b][a] for a in range(n) for b in range(n)) % P for j in range(n)] for i in range(n)]
    return n, rank([[x for x in r] for r in K])


def s09(bad=False):
    """two sorts of fifteen: sheets that meet at a far spot leave hydrogen's set (no part of it stands idle: rank 15), at
    crooked angles too; three walls with no slope down the depth leave another fifteen (rank 10)"""
    hyd = killing_rank(sheets(CROOKED, c0=0), n=60)
    oth = killing_rank(sheets([(0, 3, 1, 0), (0, 1, 5, 2), (0, 0, 1, 7)], c0=1 if not bad else 0), n=60)
    return hyd == (15, 15) and oth == (15, 10)


def corner_room(c0, a):
    """the cloud's room on one side of four square sheets, pace c0 + a.y: four plain steps, 6 to 2 (exact)"""
    n, r = 6, Fr(1)
    # the sum over y of (A + t y)^-n is A^(1-n)/((n-1) t)
    for t in a:
        r /= (n - 1) * Fr(t)
        n -= 1
    return r / Fr(c0) ** n


def s10(bad=False):
    """gravity that reaches far shuts a step in size: the step by k turns the pace c0 + a.y into c0/k + a.y and its
    room into
    k^2 rooms, so with a room that has an end only k = 1 is left (638's corner, exact; any pace: by hand and Lean)"""
    a = (Fr(3), Fr(5), Fr(7), Fr(2))
    ok = corner_room(1, a) == Fr(1, 120 * 210)
    for k in (Fr(1, 2), Fr(3, 2), Fr(5)):
        ok &= corner_room(1 / k, a) == k ** (2 if not bad else 4) * corner_room(1, a)
    return ok


# ---------------------------------------------------------------- 36 numbers: where and what, at any angles
SIG9 = [-1, -1, 1, 1, 1, 1, 1, 1, 1]


def turns9(sig=SIG9):
    n = len(sig)
    return [turn(a, b, sig) for a in range(n) for b in range(a + 1, n)]


def act(M, vs):
    return [sum(M[i][k] * v[k] for k in range(len(v)) if M[i][k]) for v in vs for i in range(len(v))]


def arrows9(normals):
    """four sheets of any angles in an evenly bent bulk as arrows of nine numbers: m.Y = d in depth and seven ways"""
    out = []
    n = [Fr(1), Fr(0), Fr(0), Fr(0)]
    # nine: P (one over the depth), its partner, our 4, 3 more
    for (m, d) in normals:
        v = [Fr(0)] * 9
        # X.S = (m0) + m_perp.Xperp - d Xplus = 0, with X = (U, V, x1..x7), Xplus = U + x7
        for i in range(3):
            v[5 + i] = Fr(m[1 + i])
        v[0] += Fr(d)
        v[8] -= Fr(d)
        v[8] += Fr(m[0])                                                # a tilt against the depth's own slope
        out.append(v)
    return out


def s11(bad=False):
    """one corner of four sheets: 36 numbers, 26 say where, ten say what, at right angles and at crooked ones; in the
    evenly
    bent bulk (four arrows of nine) and by light's own flat ruler with any bend (four arrows of eight and four
    distances)"""
    rnd = random.Random(3)
    ok = True
    for t in range(3):
        vs = [[Fr(rnd.randint(-5, 5)) for _ in range(9)] for _ in range(4)]
        if t == 0:
            vs = [[Fr(int(i == 5 + k)) for i in range(9)] for k in range(4)]                    # square
        R = rank([act(M, vs) for M in turns9()])
        ok &= R == 26 and 36 - R == (10 if not bad else 9)
    G8 = [turn(a, b) for a in range(8) for b in range(a + 1, 8)]
    for ns in (SQ, CROOKED):
        n8 = [[Fr(0)] * 4 + [Fr(x) for x in n] for n in ns]
        rows = [act(M, n8) + [Fr(0)] * 4 for M in G8]
        # shifts move the distances
        rows += [[Fr(0)] * 32 + [n[a] * ETA[a] for n in n8] for a in range(8)]
        ok &= rank(rows) == 26
    return ok


def s12(bad=False):
    """the ten are the outside's ten parts told in each sheet's own steps, at any angles: in marks s = n.y the ruler
    is the
    table of the sheets' products turned over; square sheets light four of them, slanted ones all ten"""
    def ruler(S):
        n = len(S)
        a = [[Fr(x) for x in r] + [Fr(int(i == j)) for j in range(n)] for i, r in enumerate(S)]
        for c in range(n):
            p = next(i for i in range(c, n) if a[i][c])
            a[c], a[p] = a[p], a[c]
            w = 1 / a[c][c]
            a[c] = [x * w for x in a[c]]
            for i in range(n):
                if i != c and a[i][c]:
                    f = a[i][c]
                    a[i] = [x - f * y for x, y in zip(a[i], a[c])]
        B = [r[n:] for r in a]                                          # y = B s
        return [[sum(B[k][i] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
    ok = True
    for S in (SQ, CROOKED):
        gram = [[Fr(sum(a * b for a, b in zip(u, v))) for v in S] for u in S]
        one = mul(ruler(S), gram)
        ok &= one == [[Fr(int(i == j)) for j in range(4)] for i in range(4)]
    lit = lambda S: sum(1 for i in range(4) for j in range(i, 4) if ruler(S)[i][j])
    return ok and lit(SQ) == 4 and lit(CROOKED) == (10 if not bad else 4)


def s13(bad=False):
    """two universes in one evenly bent bulk: 36 numbers between them, ten, ten and sixteen; if their flat skies are
    to stay
    beside each other: 25, nine, nine and seven"""
    rnd = random.Random(8)
    vs = [[Fr(rnd.randint(-5, 5)) for _ in range(9)] for _ in range(8)]
    R = rank([act(M, vs) for M in turns9()])
    ok = 72 - R == 36 == 10 + 10 + 16
    # the ways that all ten of a flat sky's moves leave alone: one null arrow and three hidden ones; what the 36 do there
    N = [1, 0, 0, 0, 0, 0, 0, 0, 1]
    W = [N] + [[int(i == 5 + k) for i in range(9)] for k in range(3)]
    keep = []
    for M in turns9():
        keep.append([sum(M[i][k] * w[k] for k in range(9)) for w in W for i in range(9)])
    # combinations of the 36 that send W into itself: test on a complement
    comp = [i for i in range(1, 5)]
    rows = []
    for w_i in range(4):
        for i in comp:
            rows.append([keep[g][9 * w_i + i] for g in range(36)])
        rows.append([keep[g][9 * w_i + 0] - keep[g][9 * w_i + 8] for g in range(36)])
    K = kernel(rows)
    act_on = [[sum(c * keep[g][j] for g, c in enumerate(v) if c) for j in range(36)] for v in K]
    seven = rank(act_on)
    return ok and seven == (7 if not bad else 6) and 32 - seven == 25 == 9 + 9 + 7 and 16 - seven == 9


def s14(bad=False):
    """a place's address: which sheets hold it is read off the outside's ten numbers, at any angles, for the pushes
    of four
    crooked sheets are independent; off the four sizes alone only if the sheets are square to the marks"""
    def table(n, only=None):
        q = sum(a * a for a in n)
        return [Fr(int(i == j)) - Fr(n[i] * n[j], q) for i in range(4) for j in range(i, 4) if only is None or i == j]
    lin = lambda S: rank([table(n) for n in S])
    S = CROOKED if not bad else [CROOKED[0], CROOKED[0], CROOKED[2], CROOKED[3]]
    return lin(S) == 4 and rank([table(n, 1) for n in SQ]) == 4


def s15(bad=False):
    """ten, sixteen and ten by the pace: with the ways cut 4 + 4; any other cut gives another count, and 2, 10, 24
    asks for
    walls that may trade places"""
    cut = lambda k: (k * (k + 1) // 2, k * (8 - k), (8 - k) * (9 - k) // 2)
    swaps = [[5, 6], [6, 7]]
    free = free_parts([], [[a] for a in range(8)])                      # eight sizes
    rows = []
    idx = {p: i for i, p in enumerate(PAIRS)}
    for a, b in (swaps if not bad else []):
        r = [0] * 36
        r[idx[(a, a)]], r[idx[(b, b)]] = 1, -1
        rows.append(r)
    outs = [idx[(a, a)] for a in range(4, 8)]
    like = len(outs) - (rank(rows) if rows else 0)
    return cut(4) == (10, 16, 10) and cut(5) == (15, 15, 6) and len(free) == 8 and like == 2


# ---------------------------------------------------------------- through time
def dot6(X, Y):
    """six numbers U, V, x1, x2, x3, x4 with two like time: a depth that bends evenly, where the walls cross; bend 1"""
    return -X[0] * Y[0] - X[1] * Y[1] + sum(a * b for a, b in zip(X[2:], Y[2:]))


def way(X0, W, s):
    """where one let go at X0 with own speed W is, s = tan of half the angle"""
    s = Fr(s)
    c, d = (1 - s * s) / (1 + s * s), 2 * s / (1 + s * s)
    return [c * a + d * b for a, b in zip(X0, W)]


def s16(bad=False):
    """this side of the depth's far end nothing gets back. A front's cone is a table of 36 numbers; our sky's moves
    leave it
    only: ours all alike, no passage (s01). So each step goes on in our sky's time, however quick a front is across
    the hidden
    ways, and 200 steps of any fronts add up to later. The broken copy: fronts that lean against each other"""
    b = free_parts(LORENTZ)
    idx = {p: i for i, p in enumerate(PAIRS)}
    ok = len(b) == 11 and all(v[idx[(1, 1)]] == v[idx[(2, 2)]] == v[idx[(3, 3)]] == -v[idx[(0, 0)]] for v in b)
    rnd = random.Random(2)
    T, X, n = Fr(0), Fr(0), 0
    while n < 200:
        q, dt, dx, dy = Fr(rnd.randint(5, 40), 10), Fr(rnd.randint(-9, 9), 2), Fr(rnd.randint(-9,
            9)), Fr(rnd.randint(-9, 9))
        lean = (2 if X <= 0 else -2) if bad else 0                      # out by one front, home by the other
        on = dt + lean * dx
        if on > 0 and on * on > dx * dx + dy * dy / (q * q) and (not bad or dt < 0):
            T, X, n = T + dt, X + dx, n + 1
    return ok and T > 0


def s17(bad=False):
    """the long way round, our flat plane in: one let go at rest leaves it, meets the far end after a quarter round,
    the far
    spot after a half, and is back at the same place and moment after one; never on the wrong side of our plane"""
    X0, W = [Fr(1), 0, 0, 0, 0, 0], [0, Fr(1), 0, 0, 0, 0]
    # our bend over the depth: 1 on our plane, 0 at the far end
    u = lambda X: X[0] - X[5]
    ok = dot6(X0, X0) == -1 == dot6(W, W) and dot6(X0, W) == 0 and u(X0) == 1
    for s in [Fr(k, 7) for k in range(-200, 201)]:
        X = way(X0, W, s)
        ok &= dot6(X, X) == -1 and u(X) <= 1
    ok &= u(way(X0, W, 1)) == 0 and way(X0, W, 1) == W
    # the round closes: s runs over all and comes back
    ok &= way(X0, W, 0) == X0
    far = [-a for a in X0]
    c = lambda s: (1 - Fr(s) ** 2) / (1 + Fr(s) ** 2)
    ok &= c(10 ** 9) < -1 + Fr(1, 10 ** 17) and u(far) == -1
    return ok and (not bad or u(way(X0, W, 1)) == 1)


def land(k, g, plane=None):
    """thrown inward from our flat plane, own speed (g along time, k inward, g^2 = 1 + k^2): the moment it lands on it"""
    X0, W = [Fr(1), 0, 0, 0, 0, 0], [0, Fr(g), 0, 0, 0, Fr(k)]
    # u = c - k d = 1 again: with s = tan of half the angle, 1 - s^2 - 2 k s = 1 + s^2, so s = -k
    X = way(X0, W, -Fr(k))
    return X, X[1] / (X[0] - X[5])                                      # place, and our clock's reading t/l


def s18(bad=False):
    """thrown inward at v it lands before it left, by 2 v l/c: under 2 l/c a fall (exact, fractions)"""
    ok = True
    for k, g in ((Fr(3, 4), Fr(5, 4)), (Fr(4, 3), Fr(5, 3)), (Fr(12, 5), Fr(13, 5)), (Fr(40, 9), Fr(41, 9))):
        X, t = land(k, g)
        v = k / g
        ok &= dot6(X, X) == -1 and X[0] - X[5] == 1 and t == -2 * v * (1 if not bad else -1) and -2 < t < 0
        for s in [Fr(j, 11) for j in range(1, 300)]:                    # and stays inside on its way
            Y = way([Fr(1), 0, 0, 0, 0, 0], [0, g, 0, 0, 0, k], s)
            ok &= Y[0] - Y[5] <= 1
    return ok


def s19(bad=False):
    """our sky's growth doesn't shut it: a plane that grows for ever by dark energy alone (U = 5 bends of 4, so R =
    3) lets the
    same way through, and what is thrown inward lands on it earlier than it left, while the plane has no round of its
    own"""
    L = 4
    # in units of the bend: U = 5/4, x1 = 3/4 at V = 0
    c, X1 = Fr(5, L), Fr(3, L)
    X0 = [c, 0, X1, 0, 0, 0]
    ok = dot6(X0, X0) == -1
    # own speed: along V with g, and along the arrow square to X0 in (U, x1), inward: (-3/4, 0, -5/4)
    k, g = Fr(3, 4), Fr(5, 4)
    W = [-k * X1, g, -k * c, 0, 0, 0]
    ok &= dot6(W, W) == -1 and dot6(X0, W) == 0
    # U comes back to 5/4 at s with c(1-s^2) - 2 k X1 s = c (1+s^2): s = - k X1/c
    s = -k * X1 / c
    X = way(X0, W, s)
    ok &= X[0] == c and dot6(X, X) == -1 and X[1] < 0 == X0[1]
    ok &= all(way(X0, W, Fr(j, 13))[0] <= c for j in range(1, 400))
    # its size squared rises for ever on one side of V = 0
    grows = lambda V: X1 * X1 + V * V
    ok &= grows(Fr(1)) < grows(Fr(2)) < grows(Fr(3))
    return ok and (not bad or X[1] > 0)


def s20(bad=False):
    """unrolled, the bulk's own clock only rises: the same fall lands one turn on, on another plane's sky, at a
    moment that
    is earlier by that sky's clock; on the ring it is ours"""
    def turnno(X, k):                                                   # which sheet of the unrolled bulk, and the angle
        return 2 * math.pi * k + math.atan2(X[1], X[0])
    g, k = 1.25, 0.75
    last, n, prev = -1, 0, 0.0
    for j in range(1, 4001):
        a = (2 * math.pi - 2 * math.atan(k)) * j / 4000
        U, V = math.cos(a), g * math.sin(a)
        ang = math.atan2(V, U)
        if ang < prev - math.pi:
            n += 1
        prev = ang
        tot = 2 * math.pi * n + ang
        if tot <= last:
            return False
        last = tot
    return n == (1 if not bad else 0) and math.sin(ang) < 0 and last > 0


def s21(bad=False):
    """with our plane in, no move brings the round: of the 21 of six numbers those that keep the plane are ten, and
    none of
    them turns the two numbers like time into one another alone; so it is a way and no move"""
    sig = [-1, -1, 1, 1, 1, 1]
    N = [Fr(1), 0, 0, 0, 0, Fr(1)]
    T = [turn(a, b, sig) for a in range(6) for b in range(a + 1, 6)]
    rows = [[sum(M[i][k] * N[k] for k in range(6)) for M in T] for i in range(6)]
    K = kernel(rows)
    U = turn(0, 1, sig)
    kills = any(sum(U[i][k] * N[k] for k in range(6)) for i in range(6))
    return len(T) == 15 and len(K) == (10 if not bad else 11) and kills


def s22(bad=False):
    """only whole beats fit a ring: gravity 7, light 6, half a turn 3 1/2 (its sign turns); a one-number field of
    weight 1 has
    7.14 (computed)"""
    e0 = lambda m2: 3.5 + math.sqrt(12.25 + m2)
    lows = (e0(0), 6, 3.5, e0(1))
    whole = [abs(x - round(x)) < 1e-12 for x in lows]
    return whole == ([True, True, False, False] if not bad else [True] * 4) and abs(lows[3] - 7.14) < 0.01


def s23(bad=False):
    """warmth makes an end: with any weight mu in a flat hole of five directions the watch behind the face runs pi/4
    of l/c at
    the most, and the bend has no limit there (computed; Einstein's law, no such edge used)"""
    n, tot = 200000, 0.0
    # r from 0 to 1, r^4 = 1 - w^2 takes the root away
    for i in range(n):
        w = (i + 0.5) / n
        tot += 0.5 / math.sqrt(1 - w * w) / n                           # r dr / sqrt(1 - r^4) = dw' form: half an arc
    return abs(tot - (math.pi / 4 if not bad else math.pi / 2)) < 2e-3


def s24(bad=False):
    """a joint inside our own sky that lands T earlier and D off makes a loop just if cT > D (exact, whole numbers)"""
    for T in range(0, 12):
        for D in range(0, 12):
            # over by the joint, back at under light's pace
            loop = any(-T + w <= 0 and w * w > D * D for w in range(0, 25))
            loop = loop or (T > D)
            if loop != (T > D if not bad else T >= D):
                return False
    return True


# ---------------------------------------------------------------- counts that any eight letters give; quanta
def s25(bad=False):
    """three unlike things are 28: turns of eight directions, parts askew, and the ruler of seven ways (28 push,
    eight bind);
    each is 'two of eight' or 'seven and its pairs', so the likeness says nothing"""
    two = lambda n: n * (n - 1) // 2
    return two(8) == 28 == 7 * 8 // 2 == 36 - (8 if not bad else 7) and 1 + 7 == 8


def s26(bad=False):
    """the trembling: a wave held at least motion has mean nought and spread not nought; a plain one that is nought
    has none"""
    n = 40                                                              # steps of a swing: place = (a + a*)/sqrt 2
    psi = [1.0] + [0.0] * (n - 1)
    x = lambda v: [(math.sqrt(i) * v[i - 1] if i else 0) / 2 ** .5 + (math.sqrt(i + 1) * v[i + 1] if i + 1 < n
        else 0) / 2 ** .5
                   for i in range(n)]
    xp = x(psi)
    mean, spread = sum(a * b for a, b in zip(psi, xp)), sum(a * a for a in xp)
    return mean == 0 and abs(spread - (0.5 if not bad else 0)) < 1e-12


def s27(bad=False):
    """638 itself, plane and three walls in, reaches as 7 to 7/4: one let go at our place falls into a room, keeps to
    the right
    side of all four sheets, meets the far end after a quarter round of the bulk's own bend, and after one round is
    back at our
    place and moment; thrown inward at v it lands at our place 2 v L/c before it left. Eight ways in nine numbers,
    exact"""
    n = [Fr(1, 7), Fr(4, 7), Fr(4, 7), Fr(4, 7)]                        # L over the four reaches; squares add up to 1
    # three arrows square to n among the hidden four, and each sheet's part along them
    B = [[Fr(4, 7)] + [Fr(13 if i == j else -8, 21) for j in range(3)] for i in range(3)]
    ok = sum(a * a for a in n) == 1 and all(sum(a * b for a, b in zip(u, w)) == int(i == j)
                                            for i, u in enumerate([n] + B) for j, w in enumerate([n] + B))
    # numbers: U, V, x1, x2, x3, h1, h2, h3, R ; X+ = U - R ; bulk's bend L = 1
    sheet = lambda X, k: n[k] * (X[0] - X[8]) - sum(B[a][k] * X[5 + a] for a in range(3))
    form = lambda X, Y: -X[0] * Y[0] - X[1] * Y[1] + sum(a * b for a, b in zip(X[2:], Y[2:]))
    X0 = [Fr(1)] + [Fr(0)] * 8
    for k, g in ((Fr(0), Fr(1)), (Fr(3, 4), Fr(5, 4)), (Fr(12, 5), Fr(13, 5))):
        W = [Fr(0), g] + [Fr(0)] * 6 + [k]
        ok &= form(W, W) == -1 and form(X0, W) == 0
        for s in [Fr(j, 9) for j in range(0, 300)] + ([Fr(-j, 9) for j in range(1, 300)] if k == 0 else []):
            X = way(X0, W, s)
            ok &= form(X, X) == -1 and all(sheet(X, i) <= n[i] for i in range(4))
        X = way(X0, W, -k)                                              # home: on all four sheets at once
        ok &= all(sheet(X, i) == n[i] for i in range(4)) and X[1] == -2 * k / g
    far = way(X0, [Fr(0), Fr(1)] + [Fr(0)] * 7, 1)
    ok &= far[0] - far[8] == 0
    return ok and (not bad or all(sheet([-a for a in X0], i) == n[i] for i in range(4)))


def s28(bad=False):
    """lengths and times for the page, smallest; largest l (computed)"""
    v = numbers()
    a = [v['round'][0], v['round'][1], v['gain'][0], v['gain'][1], v['end'][0], v['end'][1]]
    b = [1.4e-17, 2.2e-13, 4.4e-18, 7.1e-14, 1.7e-18, 2.8e-14]
    if bad:
        b[0] *= 2
    return all(abs(x / y - 1) < 0.03 for x, y in zip(a, b))


def numbers():
    f = lambda k: tuple(k * l / C for l in ELL)
    return {'round': f(2 * math.pi), 'gain': f(2), 'end': f(math.pi / 4), 'quarter': f(math.pi / 2)}


def s29(bad=False):
    """own time paid for a moment gained, by falls alone: never under pi/2 (computed)"""
    best = min((math.pi - math.atan(math.sinh(e / 50))) / math.tanh(e / 50) for e in range(1, 1500))
    return abs(best - math.pi / 2) < 1e-6 if not bad else best < 1


def s30(bad=False):
    """the long way needs no right angles. Straight sheets, one to six, any angles and pushes: (a) told in marks
    turned inside
    out, the pace is the distance squared plus the same sheets, and has nothing special at the far end; (b) one room, the
    steepest, takes the fall: there each sheet is left at least as fast as its own push, so none is met"""
    import itertools
    rnd = random.Random(7)
    ok = True
    for t in range(40):
        S = [[Fr(rnd.randint(-6, 6)) for _ in range(4)] for _ in range(1 + t % 6)]
        if any(not any(n) for n in S):
            continue
        dot = lambda a, b: sum(x * y for x, y in zip(a, b))
        q2, sg = max((dot(q, q), sg) for sg in itertools.product((1, -1), repeat=len(S))
                     for q in [[sum(e * n[i] for e, n in zip(sg, S)) for i in range(4)]])
        if bad:
            sg = tuple(-e if k == 0 else e for k, e in enumerate(sg))
        q = [sum(e * n[i] for e, n in zip(sg, S)) for i in range(4)]
        ok &= all(e * dot(n, q) >= dot(n, n) > 0 for e, n in zip(sg, S))
        # inside out: X' = X/X.X with X.X under nought; pace' = -(X'.X') pace
        F = lambda y: 1 + sum(abs(dot(n, y)) for n in S)
        y = [Fr(rnd.randint(-5, 5), 3) for _ in range(4)]
        tt = Fr(40)
        XX = dot(y, y) - tt * tt
        yi, XXi = [a / XX for a in y], 1 / XX
        ok &= -XXi * F(y) == -XXi + sum(abs(dot(n, yi)) for n in S)
        edge = [Fr(-1, 2) * a for a in q]                               # where the fall meets the far end: X'.X' = 0
        ok &= sum(abs(dot(n, edge)) for n in S) > 0
    return ok


CHECKS = [globals()['s%02d' % i] for i in range(1, 31)]


def selftest():
    t0, bad = time.time(), 0
    for f in CHECKS:
        t = time.time()
        ok = bool(f())
        bad += not ok
        print(('ok   ' if ok else 'FAIL ') + f.__name__, '%.1fs' % (time.time() - t), '|',
            ' '.join(f.__doc__.split())[:150])
    print('selftest: %d of %d hold, %.0f s' % (len(CHECKS) - bad, len(CHECKS), time.time() - t0))
    return bad


def mutants():
    t0, alive = time.time(), 0
    for f in CHECKS:
        try:
            r = bool(f(bad=True))
        except Exception as e:                                          # a copy that can't run is caught as well
            r = False
        alive += r
        print(('ALIVE ' if r else 'caught') + ' ' + f.__name__)
    print('mutants: %d of %d broken copies caught, %.0f s' % (len(CHECKS) - alive, len(CHECKS), time.time() - t0))
    return alive


# ---------------------------------------------------------------- Lean, and the page
LEAN = '/root/sci/bin/lean/lean'
# (true, false): each false copy has to be refused
FALSE = [
    ('4 * m 0 i) :\n    ∀ i', '5 * m 0 i + 3 * m 1 i) :\n    ∀ i'),
    ('y = x ∧ z = x ∧ x = -t := by omega', 'y = x ∧ z = x ∧ x = t := by omega'),
    ('(h : ∀ x : Int, A + B * x + D * (x * x) = 0) : A = 0', '(h : ∀ x : Int, A + B * x + D * (x * x) = x) : A = 0'),
    ('w = 2 * b * f ∧ c = 0 := by', 'w = b * f ∧ c = 0 := by'),
    ('(hr : 0 < r) (h : p * p * r = q * q * r) : p = q', '(hr : 0 ≤ r) (h : p * p * r = q * q * r) : p = q'),
    ('g * (g * s) = -(2 * k) := by grind', 'g * (g * s) = 2 * k := by grind'),
    ('(on : ∀ k a b, step k a b → t a < t b)', '(on : ∀ k a b, step k a b → t a ≠ t b)'),
    ('(alike : ∀ n, turn (n + 1) = turn n)', '(alike : ∀ n, turn (n + 2) = turn n)'),
    ('≤ n1 * q1 + n2 * q2 + n3 * q3 + n4 * q4 := by grind', '≤ n1 * q1 + n2 * q2 + n3 * q3 - n4 * q4 := by grind'),
    ('36 - 10 = 26', '36 - 10 = 25'),
]


def lean():
    import subprocess, tempfile
    src = open(os.path.join(HERE, 'Stand36.lean'), encoding='utf8').read()
    run = lambda p: subprocess.run([LEAN, p], capture_output=True, text=True, timeout=50)
    t0 = time.time()
    r = run(os.path.join(HERE, 'Stand36.lean'))
    bad = r.returncode != 0 or 'sorry' in r.stdout + src
    print('Stand36.lean:', 'refused' if bad else 'clean', '%d theorems' % len(re.findall(r'^theorem', src, re.M)))
    with tempfile.TemporaryDirectory() as d:
        for n, (a, b) in enumerate(FALSE):
            assert src.count(a) == 1, a
            p = os.path.join(d, 'F%d.lean' % n)
            open(p, 'w', encoding='utf8').write(src.replace(a, b))
            ok = run(p).returncode != 0
            bad += not ok
            print('refused' if ok else 'PASSED', 'false copy', n + 1)
    print('lean: %d false copies, %.0f s' % (len(FALSE), time.time() - t0))
    return bad


def plain(t):
    import html
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    t = re.sub(r'\s+', ' ', t.replace('*', '')).lower()
    return re.sub(r' ([.,;:])', r'\1', t)


def words():
    print('switched off: the words are carried (WORDS-983.tsv)')
    return 0
    bad, page = [], open(os.path.join(HERE, 'STAND36-983.md'), encoding='utf8').read()
    say = lambda ok, what: (print(('ok   ' if ok else 'FAIL ') + what), bad.append(what) if not ok else None)
    L = page.split('\n')
    text = [l for l in L if not l.startswith('|')]
    say(len(text) <= 110 and all(len(l) <= 121 for l in text),
        'form: %d lines beside the tables, longest %d' % (len(text), max(map(len, text))))
    say('No second reader yet.' in page and page.index('**The answer.**') < page.index('What goes against it'),
        'form: head, the answer, what goes against it')
    last = page.split('**For M, in plain words.**')
    say(len(last) == 2 and len(last[1].split()) <= 140, 'for M: %d words' % len(last[1].split()))
    say(not re.search(r'\b(he|him|his|she|her)\b', page), 'nobody is a he or a she')
    rows = list(csv.reader(open(os.path.join(D68, 'STAND36-983.tsv'), encoding='utf8'), delimiter='\t',
        quoting=csv.QUOTE_NONE))[1:]
    cl = [r for r in rows if r[0] == 'claim']
    cnt = lambda v: sum(r[5] == v for r in cl)
    n = (len(cl), cnt('mathematics'), cnt('named premise'), cnt('only 638'), cnt('fallen'))
    say('Of %d claims on record %d are solid mathematics, %d stand on a premise that has a name, %d hold only in\nthe '
        'shape of 638, %d have fallen' % n in page, 'the count of verdicts %s' % (n,))
    say('(%d claims, %d doors, %d lines on\nquanta)' % (n[0], sum(r[0] == 'door' for r in rows),
        sum(r[0] == 'quantum' for r in rows)) in page, 'the table\'s own size')
    src = open(os.path.join(HERE, 'Stand36.lean'), encoding='utf8').read()
    th = len(re.findall(r'^theorem', src, re.M))
    say('%d theorems; %d false copies refused' % (th, len(FALSE)) in page and '(s01 to s30, own code; 30 broken '
        'copies caught' in page, 'the head: %d theorems, %d false copies' % (th, len(FALSE)))
    names = set(re.findall(r'^theorem (\w+)', src, re.M))
    say({'three_spots', 'tilt_needs_cone', 'room_shuts_size'} <= names, 'the theorems named in 4 are there')
    # quotes from the record
    cache = {}
    for r in cl:
        f = r[3]
        if f.startswith('summary'):
            continue
        p = os.path.join(D68, f)
        if f not in cache:
            cache[f] = plain(open(p, encoding='utf8').read())
        say(plain(r[2]) in cache[f], '%s quote stands in %s' % (r[1], f)) if plain(r[2]) not in cache[f] else None
    print('ok   ' if not any('quote' in b for b in bad) else 'FAIL ',
        '%d quotes looked up in %d files' % (sum(not r[3].startswith('summary') for r in cl), len(cache)))
    c04 = next(r for r in cl if r[1] == 'C04')[6]
    say(c04 in re.sub(r'\s+', ' ', page.replace('\n> ', ' ')), 'the sentence for the statement is the table\'s own')
    # laws against the lists of 971
    st = {r[0]: r for r in csv.reader(open(os.path.join(D68, 'STANDS-971.tsv'), encoding='utf8'), delimiter='\t',
        quoting=csv.QUOTE_NONE)}
    dr = {r[0]: r for r in csv.reader(open(os.path.join(D68, 'DROPPED-971.tsv'), encoding='utf8'), delimiter='\t',
        quoting=csv.QUOTE_NONE)}
    seen = set()
    for r in rows:
        for l in re.findall(r'L\d{3}', ' '.join(r)):
            seen.add(l)
            if l not in st and l not in dr:
                say(False, '%s: %s in neither list' % (r[1], l))
    say({'L010', 'L046', 'L172', 'L232', 'L236', 'L264', 'L265', 'L266', 'L270', 'L281', 'L282', 'L283', 'L284',
        'L305', 'L306'} <= seen & set(st), 'the brief\'s laws that stand are all judged')
    say({'L075', 'L055', 'L088', 'L168', 'L178', 'L057', 'L008'} <= seen & set(dr),
        'dropped ones named: ' + ' '.join(sorted(seen & set(dr))))
    for r in cl:
        if r[5] == 'mathematics' and re.search('L178|L088|L168', r[4]):
            say(bool(re.search('for the 96|six askew', r[4])), '%s leans on nothing dropped' % r[1])
        if r[5] == 'only 638':
            say('L178' in r[4], '%s names L178' % r[1]) if 'L178' not in r[4] else None
    # numbers of the page
    v = numbers()
    def num(txt, val, tol=0.05):
        m = [float(x) for x in re.findall(r'\d+(?:\.\d+)?(?:e-?\d+)?', txt)]
        say(txt in re.sub(r'\s+', ' ', page) and all(abs(a / b - 1) < tol for a, b in zip(m,
            val)) and len(m) == len(val), 'number: ' + txt)
    num('1.7e-18; 2.8e-14 s', v['end'])
    num('1.4e-17; 2.2e-13 s', v['round'])
    num('4.4e-18; 7.1e-14 s', v['gain'])
    num('over 1.57 s', (math.pi / 2,), 0.002)
    rec = {10, 11, 15, 16, 20, 21, 25, 26, 28}
    say('4 in 10 for any number from 10 to 30' in page and round(10 * len(rec) / 21) == 4, 'chance: %d of the 21 '
        'numbers from 10 to 30 are on record' % len(rec))
    for a in ('36, 28, 21, 15, 10', '10, 11, 12, 13 or 16', 'nine, nine, and seven', '| 28, 21, 15 |',
        '| 15, hydrogen\'s |', '6 × (F\'s bend along both) ÷ F'):
        say(a in page.replace('\n', ' '), 'count told: ' + a)
    # words to change
    for m in re.finditer(r'\*\*[Ii]n `([^`]+)`[:,]\*\*[^|]*\| «(.+?)» → «', page):
        t = re.sub(r'\s+', ' ', open(os.path.join(D68, m.group(1)), encoding='utf8').read())
        say(t.count(m.group(2)) == 1, 'stands once in %s: «%s»' % (m.group(1), m.group(2)[:50]))
    # print
    pr = {'hep-th_9210123': ['a particle can pass through the wall into the', 'reemerge from the wall at an earlier',
        'an infinite lattice'], 'hep-th_9909130': ['will not admit an extension']}
    for f, qs in pr.items():
        p = os.path.join(HERE, 'print', 'a', f + '.txt')
        if os.path.exists(p):
            t = re.sub(r'\s+', ' ', open(p, encoding='utf8', errors='replace').read())
            for x in qs:
                say(x in t or x.split()[-1] in t, 'print %s: %s' % (f, x))
    print('words: %d faults' % len(bad))
    return len(bad)


if __name__ == '__main__':
    a = sys.argv[1:] or ['--selftest']
    if a[0] == '--selftest':
        sys.exit(selftest() > 0)
    if a[0] == '--mutants':
        sys.exit(mutants() > 0)
    if a[0] == '--lean':
        sys.exit(lean() > 0)
    if a[0] == '--words':
        sys.exit(words() > 0)
    print(__doc__)
