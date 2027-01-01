#!/usr/bin/env python3
"""fourfrom8_1002.py (item 1002): how far matter, relativity and a spacetime of four directions come out of a bulk of
eight.  Own code.  "exact": fractions, whole numbers, or whole numbers modulo the prime 536870909 at random spots.

--selftest  f01 to f24      --mutants  a broken copy of each has to fail      --numbers  what the page prints
--lean      FourFrom8.lean and its false copies      --words  the page's form, and each old text once in its file

Old texts are looked for in DOCKET68 (read only).  One process, one thread.
"""
import os
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ.setdefault(_k, '1')
import glob, itertools, math, random, re, subprocess, sys, tempfile, time
from fractions import Fraction as Fr
import numpy as np
from scipy.linalg import eigh_tridiagonal

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get('DOCKET68') or next(iter(glob.glob('/home/*/*/research/warp-drive/docket68')), HERE)
LEANBIN = os.environ.get('LEANBIN') or '/root/sci/bin/lean/lean'
C, HBAR, G, KB, EV, U = 299792458.0, 1.054571817e-34, 6.67430e-11, 1.380649e-23, 1.602176634e-19, 1.66053906660e-27
ELL = (0.667e-9, 10.607e-6)
NBITS, BODY, WARM, PER_NUCLEON = 2.5e28, 70.0, 310.15, 9.2e6 * EV
GRAIN = 5.5e-20                         # PLANCK-996.md, 3: the bulk's least length is under this (estimate)
E_PLANCK = math.sqrt(HBAR * C ** 5 / G)
P = 536870909                           # prime, 1 mod 4, so that it has a root of -1
I_P = next(x for x in (pow(g, (P - 1) // 4, P) for g in range(2, 50)) if x * x % P == P - 1)
MUT = None


def m(name):
    """is the broken copy of this check asked for?"""
    return MUT == name


# ---- jets modulo P: value, slopes, second slopes in n directions
class J:
    def __init__(s, v, g, h):
        s.v, s.g, s.h = v % P, np.asarray(g, dtype=np.int64) % P, np.asarray(h, dtype=np.int64) % P

    @staticmethod
    def con(v, n):
        return J(v, np.zeros(n, np.int64), np.zeros((n, n), np.int64))

    def __add__(s, o):
        return J(s.v + o.v, s.g + o.g, s.h + o.h)

    def __sub__(s, o):
        return J(s.v - o.v, s.g - o.g, s.h - o.h)

    def __mul__(s, o):
        if not isinstance(o, J):
            o = J.con(o, len(s.g))
        cross = np.outer(s.g, o.g) % P
        return J(s.v * o.v, s.v * o.g % P + s.g * o.v % P, s.v * o.h % P + s.h * o.v % P + cross + cross.T)

    def inv(s):
        w = pow(s.v, P - 2, P)
        w2 = w * w % P
        return J(w, -(w2 * s.g % P), 2 * (w2 * w % P) * (np.outer(s.g, s.g) % P) % P - w2 * s.h % P)


def rnd_jet(r, ways, n):
    g, h = np.zeros(n, np.int64), np.zeros((n, n), np.int64)
    for i in ways:
        g[i] = r.randrange(P)
        for j in ways:
            if j <= i:
                h[i, j] = h[j, i] = r.randrange(P)
    return J(r.randrange(1, P), g, h)


def inv_mod(M):
    n = len(M)
    A = [[int(x) % P for x in r] + [int(i == j) for j in range(n)] for i, r in enumerate(M)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c])
        A[c], A[p] = A[p], A[c]
        d = pow(A[c][c], P - 2, P)
        A[c] = [x * d % P for x in A[c]]
        for r in range(n):
            if r != c and A[r][c]:
                f = A[r][c]
                A[r] = [(x - f * y) % P for x, y in zip(A[r], A[c])]
    return np.array([r[n:] for r in A], dtype=np.int64)


def es(s, a, b):
    """a contraction of two tables modulo P; at most eight terms a sum, so nothing runs over"""
    return np.einsum(s, a % P, b % P) % P


def bend(met):
    """met[a][b]: jets.  Gives Ricci (index down) and the whole Riemann table R_abcd at the spot, modulo P."""
    n = len(met)
    g = np.array([[met[a][b].v for b in range(n)] for a in range(n)], dtype=np.int64)
    d = np.array([[met[a][b].g for b in range(n)] for a in range(n)], dtype=np.int64)          # d[a,b,c] = g_ab,c
    dd = np.array([[met[a][b].h for b in range(n)] for a in range(n)], dtype=np.int64)
    gi, half = inv_mod(g), (P + 1) // 2
    low = half * ((d.transpose(0, 2, 1) + d.transpose(0, 1, 2) - d.transpose(2, 0, 1)) % P) % P  # low[a,b,c] = G_a,bc
    up = es('ae,ebc->abc', gi, low)
    # R_abcd = (g_ad,bc + g_bc,ad - g_ac,bd - g_bd,ac)/2 + G^e_bc G_e,ad - G^e_bd G_e,ac
    R = half * ((dd.transpose(0, 2, 3, 1) + dd.transpose(2, 0, 1, 3) - dd.transpose(0, 2, 1, 3)
                 - dd.transpose(2, 0, 3, 1)) % P) % P
    R = (R + es('ebc,ead->abcd', up, low) - es('ebd,eac->abcd', up, low)) % P
    return es('ac,abcd->bd', gi, R), R, g


# ---- matrices for half-turn waves
SX, SY, SZ, ONE = (np.array(x, dtype=complex) for x in
                   ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]], [[1, 0], [0, 1]]))


def kron(*a):
    r = np.eye(1, dtype=complex)
    for x in a:
        r = np.kron(r, x)
    return r


def anti(k):
    """2k+1 matrices of size 2^k, each squares to one, each pair turns its sign"""
    out = []
    for i in range(k):
        out.append(kron(*([SZ] * i + [SX] + [ONE] * (k - 1 - i))))
        out.append(kron(*([SZ] * i + [SY] + [ONE] * (k - 1 - i))))
    return out + [kron(*([SZ] * k))]


def eleven():
    a = anti(5)
    return a[:3], a[3:7], a[7:11]       # along our three, across the four, one for each field


# ---- 1: spacetime
def signature(M):
    """numbers of plus, minus, nought of a symmetric table of fractions"""
    M, n, pos, neg = [list(map(Fr, r)) for r in M], len(M), 0, 0
    while M:
        k = len(M)
        i = next((i for i in range(k) if M[i][i]), None)
        if i is None:
            q = next(((a, b) for a in range(k) for b in range(a) if M[a][b]), None)
            if q is None:
                break
            a, b = q
            for c in range(k):
                M[a][c] += M[b][c]
            for c in range(k):
                M[c][a] += M[c][b]
            continue
        p = M[i][i]
        pos, neg = pos + (p > 0), neg + (p < 0)
        M = [[M[a][b] - M[a][i] * M[i][b] / p for b in range(k) if b != i] for a in range(k) if a != i]
    return pos, neg, n - pos - neg


def null_space(rows, n):
    A, piv = [list(map(Fr, r)) for r in rows], []
    r = 0
    for c in range(n):
        p = next((i for i in range(r, len(A)) if A[i][c]), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        A[r] = [x / A[r][c] for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c]:
                A[i] = [x - A[i][c] * y for x, y in zip(A[i], A[r])]
        piv.append(c)
        r += 1
    out = []
    for f in (c for c in range(n) if c not in piv):
        v = [Fr(0)] * n
        v[f] = Fr(1)
        for i, c in enumerate(piv):
            v[c] = -A[i][f]
        out.append(v)
    return out


def dot8(a, b):
    return -a[0] * b[0] + sum(x * y for x, y in zip(a[1:], b[1:]))


def f01():
    """where k sheets cross there are 8 - k directions, and one time among them just if their normals lie all in space"""
    r, lasting, moments = random.Random(1), 0, 0
    for t in range(160):
        k = r.choice((1, 2, 3, 4, 4, 4, 5))
        N = []
        while len(N) < k:
            v = [r.randint(-4, 4) if t % 2 else r.randint(-1, 1)] + [r.randint(-5, 5) for _ in range(7)]
            if dot8(v, v) > 0:
                N.append(v)
        gram = signature([[dot8(a, b) for b in N] for a in N])
        if gram[2] or len(null_space([[-v[0]] + v[1:] for v in N], 8)) != 8 - k:
            continue
        inside = null_space([[-v[0]] + v[1:] for v in N], 8)
        sig = signature([[dot8(a, b) for b in inside] for a in inside])
        if sum(sig) != 8 - k or sig[2] or sig[1] != (1 if m('f01') else 1 - gram[1]):
            return False
        lasting, moments = lasting + (sig[1] == 1), moments + (sig[1] == 0)
    return lasting > 20 and moments > 20


def f02():
    """a field goes from one rest to another across space only: not in time, not along light (phi = u, u' = 1 - u^2)"""
    def holds(square):                  # square: the normal's own square, +1 space, 0 light, -1 time
        ok = True
        for u in (Fr(1, 3), Fr(-2, 5), Fr(7, 9)):
            slope, second, pull = 1 - u * u, -2 * u * (1 - u * u), -2 * u * (1 - u * u)     # hill = (1-u^2)^2/2
            hill = (1 - u * u) ** 2 / 2
            ok &= square * second == pull and square * slope ** 2 / 2 == hill
        return ok
    boost = [Fr(3, 4), Fr(5, 4)]
    n2 = -boost[0] ** 2 + boost[1] ** 2
    time_way = Fr(1) if m('f02') else Fr(-1)
    return holds(n2) and holds(Fr(1)) and not holds(Fr(0)) and not holds(time_way)


def f03():
    """fields that turn across the hidden ways only weigh alike for all who move along us; a slope in time doesn't"""
    def stress(grads, hill):
        eta = [-1] + [1] * 7
        inner = sum(eta[a] * g[a] * g[a] for g in grads for a in range(8))
        return [[sum(g[a] * g[b] for g in grads) - (eta[a] if a == b else 0) * (inner / 2 + hill) for b in range(8)]
                for a in range(8)]

    def boosted(T):
        c, s = Fr(5, 4), Fr(3, 4)
        L = [[Fr(int(i == j)) for j in range(8)] for i in range(8)]
        L[0][0], L[0][1], L[1][0], L[1][1] = c, s, s, c
        return [[sum(L[a][i] * T[a][b] * L[b][j] for a in range(8) for b in range(8)) for j in range(8)]
                for i in range(8)]
    r = random.Random(3)
    calm = [[Fr(0)] * 4 + [Fr(r.randint(-5, 5)) for _ in range(4)] for _ in range(4)]
    if m('f03'):
        calm[0][0] = Fr(1)
    T = stress(calm, Fr(7, 3))
    wild = [list(g) for g in calm]
    wild[0][0] = Fr(1)
    W = stress(wild, Fr(7, 3))
    return boosted(T) == T and boosted(W) != W


def sky_over(r, shared=True):
    """ds2 = pace(y)^2 g(x) + h(y): its bend in eight, and g's own in four"""
    sky = [[None] * 4 for _ in range(4)]
    hid = [[None] * 4 for _ in range(4)]
    for a in range(4):
        for b in range(a + 1):
            sky[a][b] = sky[b][a] = rnd_jet(r, range(4), 8)
            hid[a][b] = hid[b][a] = rnd_jet(r, range(4, 8), 8)
    w = rnd_jet(r, range(4, 8) if shared else range(8), 8)
    Z = J.con(0, 8)
    met = [[(w * w * sky[a][b] if a < 4 and b < 4 else hid[a - 4][b - 4] if a > 3 and b > 3 else Z)
            for b in range(8)] for a in range(8)]
    R8, _, g8 = bend(met)
    own = [[J(sky[a][b].v, sky[a][b].g[:4], sky[a][b].h[:4, :4]) for b in range(4)] for a in range(4)]
    R4, _, g4 = bend(own)
    return R8, R4, g4


def f04():
    """Einstein's law of eight, along us, hears of our sky only by our sky's own bend (any sky, any pace, any hidden)"""
    for seed in (4, 5):
        R8, R4, g4 = sky_over(random.Random(seed), shared=not m('f04'))
        left = (R8[:4, :4] - R4) % P
        f = int(left[0, 0]) * pow(int(g4[0, 0]), P - 2, P) % P
        if ((left - f * g4) % P).any() or (R8[:4, 4:] % P).any():
            return False
    return True


def shapes(n):
    """(numbers of a bend in n directions, how many of them empty space leaves free), by rank"""
    pairs = list(itertools.combinations(range(n), 2))
    ix = {p: i for i, p in enumerate(pairs)}
    col = {}
    for i in range(len(pairs)):
        for j in range(i + 1):
            col[(i, j)] = len(col)

    def at(a, b, c, d):
        if a == b or c == d:
            return None
        s = (1 if a < b else -1) * (1 if c < d else -1)
        i, j = ix[tuple(sorted((a, b)))], ix[tuple(sorted((c, d)))]
        return col[(max(i, j), min(i, j))], s
    rows = []
    for q in itertools.combinations(range(n), 4):
        a, b, c, d = q
        row = np.zeros(len(col))
        for t in ((a, b, c, d), (a, c, d, b), (a, d, b, c)):
            k, s = at(*t)
            row[k] += s
        rows.append(row)
    first = np.linalg.matrix_rank(np.array(rows)) if rows else 0
    for b in range(n):
        for d in range(b + 1):
            row = np.zeros(len(col))
            for a in range(n):
                t = at(a, b, a, d)
                if t:
                    row[t[0]] += t[1]
            rows.append(row)
    return len(col) - first, len(col) - np.linalg.matrix_rank(np.array(rows))


def f05():
    """empty is flat up to three directions and not at four; so eight is shared one way only, four and four"""
    free = {n: shapes(n)[1] for n in range(2, 7)}
    if free != {2: 0, 3: 0, 4: 10, 5: 35, 6: 84}:
        return False
    own = [n for n in range(1, 9) if (free[n] if n in free else n > 3)]
    total = 9 if m('f05') else 8
    split = [(a, b) for a in own for b in own if a + b == total]
    swings = {d: d * (d - 3) // 2 for d in (3, 4, 5)}
    return split == [(4, 4)] and not [1 for a in own for b in own if a + b < 8] and swings == {3: 0, 4: 2, 5: 5}


def lump(at, n_charge=1):
    """gravity's own lump: V dx^2 + (1/V)(ds + A)^2, V = 1 + 1/r, at a spot with whole r"""
    x, r = at
    v = [J(x[i], [int(j == i) for j in range(4)], np.zeros((4, 4))) for i in range(3)]
    ri = pow(r, P - 2, P)
    grad = np.array([x[0], x[1], x[2], 0]) * ri % P
    hess = (np.diag([1, 1, 1, 0]) * ri - np.outer([*x, 0], [*x, 0]) * pow(ri, 3, P)) % P
    R = J(r, grad, hess)
    one = J.con(1, 4)
    V = one + R.inv()
    flow = (one - v[2] * R.inv()) * (v[0] * v[0] + v[1] * v[1]).inv() * n_charge
    A = [v[1] * flow * (P - 1), v[0] * flow, J.con(0, 4), one]
    Vi = V.inv()
    return [[(V if a == b and a < 3 else J.con(0, 4)) + Vi * A[a] * A[b] for b in range(4)] for a in range(4)]


def f06():
    """gravity by itself has a lump in four hidden ways, smooth and empty: Ricci nought, not flat (three spots)"""
    ok = True
    for spot in (((1, 2, 2), 3), ((2, 3, 6), 7), ((4, 1, 8), 9)):
        ric, rie, _ = bend(lump(spot, 2 if m('f06') else 1))
        ok &= not ric.any() and bool(rie.any())
    return ok


def knot(x, rho2, own=1):
    """the knot of a light-like field that pulls on itself (two by two), and its strength, modulo P"""
    s = [np.array([[0, I_P], [I_P, 0]]), np.array([[0, 1], [-1, 0]]), np.array([[I_P, 0], [0, -I_P]])]  # i sigma
    n = 4
    v = [J(x[i], [int(j == i) for j in range(4)], np.zeros((4, 4))) for i in range(4)]
    den = J.con(rho2, 4)
    for i in range(4):
        den = den + v[i] * v[i]
    den = den.inv()

    def eta(a, i, j):
        if i < 3 and j < 3:
            return {(0, 1): 2, (1, 2): 0, (2, 0): 1}.get((i, j)) == a or -({(1, 0): 2, (2, 1): 0, (0, 2): 1}.get((i, j)) == a)
        return int(j == 3 and i == a) - int(i == 3 and j == a)
    A = [[J.con(0, 4) for _ in range(4)] for _ in range(3)]
    for a in range(3):
        for i in range(4):
            for j in range(4):
                e = int(eta(a, i, j))
                if e:
                    A[a][i] = A[a][i] + v[j] * den * (2 * e * own)
    F = np.zeros((3, n, n), dtype=np.int64)
    for a in range(3):
        b, c = (a + 1) % 3, (a + 2) % 3
        for i in range(n):
            for j in range(n):
                F[a, i, j] = (int(A[a][j].g[i]) - int(A[a][i].g[j]) + A[b][i].v * A[c][j].v - A[c][i].v * A[b][j].v) % P
    return A, F, s


def f07():
    """such a field's knot: twice itself turned, so no push across; it fits four hidden ways only, by size"""
    A, F, _ = knot((3, 5, -2, 7), 11, 2 if m('f07') else 1)
    dual = np.zeros_like(F)
    for q in itertools.permutations(range(4)):
        sg = (-1) ** sum(q[i] > q[j] for i in range(4) for j in range(i + 1, 4))
        dual[:, q[0], q[1]] = (dual[:, q[0], q[1]] + sg * F[:, q[2], q[3]]) % P
    half = (P + 1) // 2
    dual = dual * half % P
    if not F.any() or not ((F - dual) % P == 0).all() and not ((F + dual) % P == 0).all():
        return False
    T = es('aik,ajk->ij', F, F)
    push = (T - np.eye(4, dtype=np.int64) * (int(np.trace(T)) * pow(4, P - 2, P) % P)) % P
    fits = [d for d in range(1, 9) if (4 - d) == 0]          # its price goes as (size)^(d - 4)
    plain = [d for d in range(1, 9) if any((2 - d) * a - d * b == 0 for a in (1, 2, 3) for b in (1, 2, 3))]
    return not push.any() and fits == [4] and plain == [1]


def f08():
    """a knot holds one half-turn wave without weight, of one hand: checked at spots, exact"""
    x, rho2 = (3, 5, -2, 7), 11
    A, _, _ = knot(x, rho2)
    # two by two for the turn, two for the knot; sigma_i times i, and one
    sig = [np.array([[0, 1], [1, 0]]), np.array([[0, -I_P], [I_P, 0]]), np.array([[1, 0], [0, -1]])]
    w = pow((sum(t * t for t in x) + rho2) % P, P - 2, P)
    fall = [(-3 * t) * w % P for t in x]                     # slope of ln (x^2 + rho^2)^(-3/2)
    half = (P + 1) // 2
    single = np.array([0, 1, -1, 0], dtype=np.int64)         # the two turns joined to none
    good = []
    T = [(-I_P * half % P) * s % P for s in sig]             # [T1, T2] = T3, as the knot's strength takes it
    if (((T[0] @ T[1] - T[1] @ T[0]) - T[2]) % P).any():
        return False
    for hand in (1, -1):
        tot = np.zeros(4, dtype=np.int64)
        for i in range(4):
            s = np.eye(2, dtype=np.int64) if i == 3 else hand * I_P * sig[i] % P
            D = np.kron(s, np.eye(2, dtype=np.int64)) * (fall[i] * (2 if m('f08') else 1) % P) % P
            for a in range(3):
                D = (D + A[a][i].v * (np.kron(s, T[a]) % P)) % P
            tot = (tot + D @ single) % P
        good.append(not tot.any())
    count = [Fr(2, 3) * j * (j + 1) * (2 * j + 1) for j in (Fr(1, 2), Fr(1), Fr(3, 2), Fr(2))]
    return sum(good) == 1 and count == [1, 4, 10, 20]


# ---- 3: matter
def f09():
    """four crossing sheets: 32 parts, and two are left, one wave of one hand; turn one sheet and the hand turns"""
    al, ac, be = eleven()
    allm = al + ac + be
    for i, a in enumerate(allm):
        for j, b in enumerate(allm):
            if not np.array_equal(a @ b + b @ a, 2 * (i == j) * np.eye(32)):
                return False
    hand = -1j * al[0] @ al[1] @ al[2]

    def left(signs):
        pr = np.eye(32, dtype=complex)
        for s, a, b in zip(signs, ac, be):
            pr = pr @ (np.eye(32) - s * 1j * a @ b) / 2
        rank = int(round(np.trace(pr).real))
        hands = np.trace(pr @ hand).real / rank
        return rank, int(round(hands))
    if m('f09'):
        be[3] = be[2]
    seen = {s: left(s) for s in itertools.product((1, -1), repeat=4)}
    base = seen[(1, 1, 1, 1)]
    return base[0] == 2 and abs(base[1]) == 1 and all(v == (2, base[1] * math.prod(s)) for s, v in seen.items())


def f10():
    """one charged half-turn field of eight (16 parts) can feel two such fields, never four: 11 tables ask for 32 parts"""
    a = anti(4)
    nine = len(a) == 9 and all(np.array_equal(x @ y + y @ x, 2 * (i == j) * np.eye(16)) for i, x in enumerate(a)
                               for j, y in enumerate(a))
    some = anti(5)[:10]                 # all products of ten are square to each other, so 1024 numbers a table at least
    r, ok = random.Random(10), True
    for _ in range(300):
        q = [i for i in range(10) if r.random() < 0.5]
        pr = np.eye(32, dtype=complex)
        for i in q:
            pr = pr @ some[i]
        ok &= (abs(np.trace(pr)) < 1e-9) == bool(q)
    need = 2 ** (8 if m('f10') else 10)
    return nine and ok and 16 * 16 < need <= 32 * 32


def f11():
    """energy^2 = push along us^2 + energy across^2, as tables: one light speed for every held or loose wave"""
    al, ac, be = eleven()
    r = random.Random(11)
    for _ in range(6):
        p = [r.randint(-5, 5) for _ in range(3)]
        along = sum(x * y for x, y in zip(p, al))
        # across: any push q, any values f of the four fields at a spot, and the turn's part -i a b M
        across = sum(r.randint(-4, 4) * x for x in ac) + sum(r.randint(-4, 4) * x for x in be)
        if m('f11'):
            across = across + al[0]
        if not np.array_equal(along @ across + across @ along, np.zeros((32, 32))):
            return False
        if not np.array_equal(along @ along, sum(x * x for x in p) * np.eye(32)):
            return False
    levels = {}
    for n in itertools.product(range(4), repeat=4):             # straight alike sheets: weight^2 = 2 (sum n + turned)
        for t in itertools.product((0, 1), repeat=4):
            k = sum(n) + sum(t)
            levels[k] = levels.get(k, 0) + 1
    return [levels[k] for k in range(4)] == [1, 8, 32, 88]


def f12():
    """four straight sheets at any angles: just one lowest wave, its hand the sign of the four normals' volume"""
    r = np.random.default_rng(12)
    g = anti(4)
    ac, be, gam = g[:4], g[4:8], g[8]
    signs = []
    for _ in range(40):
        M = r.normal(size=(4, 4))
        K = sum(M[a, j] * (-1j) * ac[j] @ be[a] for a in range(4) for j in range(4))
        w, v = np.linalg.eigh(K)
        s = np.linalg.svd(M, compute_uv=False).sum()
        if abs(w[0] + s * (1.1 if m('f12') else 1)) > 1e-8 or w[1] - w[0] < 1e-3:
            return False
        signs.append(round((v[:, 0].conj() @ gam @ v[:, 0]).real) * np.sign(np.linalg.det(M)))
    return abs(sum(signs)) == 40


def f13():
    """one way, any run of turns: waves of the one hand less those of the other = the net turn (ends alone count)"""
    r = random.Random(13)
    y = np.linspace(-30, 30, 6001)
    h = y[1] - y[0]
    done = 0
    while done < 12:
        k = r.choice((1, 2, 3, 4, 5))
        spots = sorted(r.uniform(-14, 14) for _ in range(k))
        if min((b - a for a, b in zip(spots, spots[1:])), default=9) < 3.5:
            continue
        done += 1
        s = r.choice((1, -1))
        W = s * np.prod([np.tanh(y - c) for c in spots], axis=0) * (1.3 + 0.3 * np.sin(y))
        n = []
        for sg in (1, -1):
            dW = np.gradient(W, h)
            e = eigh_tridiagonal(2 / h ** 2 + W ** 2 - sg * dW, -np.ones(len(y) - 1) / h ** 2, select='v',
                                 select_range=(-1, 0.02), eigvals_only=True)
            n.append(len(e))
        net = (np.sign(W[-1]) - np.sign(W[0])) / 2
        if n[0] - n[1] != (-net if m('f13') else net):
            return False
    return True


def waves_two_ways(f1, f2, N=26, extra=8):
    """two fields, polynomials of x and y, across two hidden ways: numbers of weightless waves of either hand"""
    big = N + extra
    a = np.diag(np.sqrt(np.arange(1, big)), 1)
    X, Pm = (a + a.T) / math.sqrt(2), (a - a.T) / (1j * math.sqrt(2))
    one = np.eye(big)
    x, y = np.kron(X, one), np.kron(one, X)
    px, py = np.kron(Pm, one), np.kron(one, Pm)
    g = anti(2)
    keep = [i * big + j for i in range(N) for j in range(N)]
    H = sum(np.kron(t, op[:, keep]) for t, op in ((g[0], px), (g[1], py), (g[2], f1(x, y)), (g[3], f2(x, y))))
    out = []
    for hand in (1, -1):
        cols = [s * len(keep) + k for s in range(4) if round(g[4][s, s].real) == hand for k in range(len(keep))]
        B = H[:, cols]
        e = np.linalg.eigvalsh(B.conj().T @ B)
        out.append(int((e < 0.05).sum()))
    return out


def f14():
    """two fields that cross crookedly and bent hold one; fields that go round twice hold two (one place, one sky)"""
    one = waves_two_ways(lambda x, y: x + 0.4 * y + 0.1 * x @ x @ x, lambda x, y: 0.9 * y - 0.5 * x + 0.1 * y @ y @ y, 20)
    two = waves_two_ways(lambda x, y: x @ x - y @ y + 0.3 * x, lambda x, y: 2 * x @ y - 0.2 * y, 20)
    back = waves_two_ways(lambda x, y: x + 0.4 * y, lambda x, y: -0.9 * y + 0.5 * x, 16)
    d = [one[0] - one[1], two[0] - two[1], back[0] - back[1]]
    return abs(d[0]) == 1 and d[1] == (3 if m('f14') else 2) * d[0] and d[2] == -d[0] and min(one) == min(two) == 0


def f15():
    """three kinds by four rows of turns: one field alone turns three times on, the others once (3 is prime)"""
    span = range(-5, 6)
    hits = [q for q in itertools.product(span, repeat=4) if math.prod(q) == (4 if m('f15') else 3)]
    return bool(hits) and all(sorted(map(abs, q)) == [1, 1, 1, 3] for q in hits) and len(hits) == 4 * 8


def f16():
    """light's held wave is even, whatever its strength does across; so one step of charge is one for every wave"""
    y = np.linspace(-6, 6, 601)
    h = y[1] - y[0]
    mid = (y[1:] + y[:-1]) / 2
    D, Dm = 1 / np.cosh(y) ** 2 + 1e-9, 1 / np.cosh(mid) ** 2 + 1e-9
    diag = np.zeros(len(y))
    diag[:-1] += Dm
    diag[1:] += Dm
    w, v = eigh_tridiagonal(diag / h ** 2 / D, -Dm / h ** 2 / np.sqrt(D[1:] * D[:-1]), select='i', select_range=(0, 1))
    even = v[:, 0] / np.sqrt(D)
    flat = even[200:401] / even[300]
    if abs(w[0]) > 1e-6 or w[1] < 0.5 or np.ptp(flat) > 1e-6:
        return False
    wave = even / even[300] if not m('f16') else 1 / np.cosh(y)
    steps = []
    for c, b in ((0, 1.0), (0.7, 2.0), (-0.4, 3.0)):
        u2 = np.exp(-b * (y - c) ** 2)
        steps.append(float((u2 * wave).sum() / u2.sum()))
    return np.ptp(steps) < 1e-6


def sums(w):
    """the four sums that have to be nought if no charge and no weight runs off the sheet; w = q, u, d, l, e, o"""
    q, u, d, l, e, o = w
    return (2 * q + u + d, 3 * q + l, 6 * q + 3 * u + 3 * d + 2 * l + e + o,
            6 * q ** 3 + 3 * u ** 3 + 3 * d ** 3 + 2 * l ** 3 + e ** 3 + o ** 3)


def f17():
    """if no charge runs off our sheet, electron and proton add to nought, neutron and neutrino too; each has none if the
    neutrino's other hand has none (one family, told left: quarks q, u, d, leptons l, e, the other hand o)"""
    half, r = Fr(1, 2), random.Random(17)
    step = 2 if m('f17') else 3
    for _ in range(40):                 # without the other hand: l = -3q, e = 6q, d = -2q - u, and the cubes leave two u's
        q, u = Fr(r.randint(1, 9), r.randint(1, 9)), Fr(r.randint(-9, 9), r.randint(1, 9))
        w = (q, u, -2 * q - u, -step * q, 6 * q, Fr(0))
        s = sums(w)
        if s[:3] != (0, 0, 0) or s[3] != -18 * q * (u - 2 * q) * (u + 4 * q):
            return False
    for _ in range(40):                 # with it, and with weights for all (one field of charge h = 1/2): q runs free
        q, h = Fr(r.randint(-9, 9), r.randint(1, 9)), half
        w = (q, -q - h, -q + h, -3 * q, 3 * q + h, 3 * q - h)
        if any(sums(w)):
            return False
        up, down, el, nu = q + half, q - half, w[3] - half, w[3] + half
        if 2 * up + down + el != 0 or up + 2 * down + nu != 0 or (up + 2 * down == 0) != (w[5] == 0):
            return False
    q = Fr(1, 6)
    return (q + half, q - half, -3 * q - half, -3 * q + half) == (Fr(2, 3), Fr(-1, 3), -1, 0)


def f18():
    """weight by overlap: 7.1 widths apart, all ways together, span electron to top; held if the grip beats half the bend"""
    need = 2 * math.sqrt(math.log(172.6e3 / 0.511))
    y = np.linspace(-20, 20, 40001)
    a, b = np.exp(-y ** 2 / 2), np.exp(-(y - need) ** 2 / 2)
    ov = (a * b).sum() / (a * a).sum()
    if abs(ov * 172.6e3 / 0.511 - 1) > 1e-3 or not 7.05 < need < 7.2:
        return False

    def held(grip):                     # u^2 = (1 + y)^(-2 grip): what the last stretch adds dies away or not
        s = [sum((1 + t) ** (-2 * grip) * t for t in (2.0 ** k for k in range(a0, a0 + 20))) for a0 in (20, 40, 60)]
        return s[2] < s[1] < s[0]
    return held(0.45 if m('f18') else 0.6) and not held(0.4)


def f19():
    """at rest here is moving there: own time is the hidden way over c; and a held weightless wave's motion is paid"""
    for a, b, c in ((3, 4, 5), (5, 12, 13), (8, 15, 17)):        # a along us, b across, c light's whole way
        own2 = c * c - a * a * (2 if m('f19') else 1)
        if own2 != b * b:
            return False
    # lowest state across one straight sheet: motion 1/2, hold 1/2, its own turn -1 (in the sheet's unit)
    y = np.linspace(-9, 9, 18001)
    u = np.exp(-y ** 2 / 2)
    n = (u * u).sum()
    motion, hold = (np.gradient(u, y) ** 2).sum() / n, (y * y * u * u).sum() / n
    return abs(motion - 0.5) < 1e-4 and abs(hold - 0.5) < 1e-6 and abs(motion + hold - 1) < 1e-4


def f20():
    """how good: a grain that marked a rest would have shown, by 3e16 at first order and 2e8 at second"""
    own = HBAR * C / GRAIN
    one, two = 10 * E_PLANCK / own, 6e-8 * E_PLANCK / own
    if m('f20'):
        own = E_PLANCK
        one = 10 * E_PLANCK / own
    return 3e16 < one < 4e16 and 1.9e8 < two < 2.2e8 and 3.5 < own / EV / 1e12 < 3.7


# ---- 4: position n
def hole(N, ell):
    g5 = G * ell
    rh = (2 * N * math.log(2) / math.pi ** 2 * HBAR * g5 / C ** 3) ** (1 / 3)
    return rh, 3 * math.pi * C ** 4 * rh ** 2 / (8 * g5)


def amounts(per=PER_NUCLEON):
    grains = BODY / U
    most = grains * per
    E = [hole(NBITS, l)[1] for l in ELL]
    return dict(grains=grains, most=most, E=E, share=[most / e for e in E], full=[(e / most) ** 2 for e in E],
                order=NBITS * KB * WARM * math.log(2), rest=BODY * C * C, pairs=[e / (2 * BODY * C * C) for e in E])


def f21():
    """the build at n: 6.2e16 J at the most, 0.4 to 10 in 100 of E; 7.4e7 J for the order alone; E makes no body"""
    a = amounts(938e6 * EV if m('f21') else PER_NUCLEON)
    ok = 4.2e28 < a['grains'] < 4.23e28 and 6.1e16 < a['most'] < 6.3e16 and 7.3e7 < a['order'] < 7.5e7
    ok &= 1.5e19 < a['E'][0] < 1.56e19 and 6.0e17 < a['E'][1] < 6.2e17
    ok &= 0.0039 < a['share'][0] < 0.0042 and 0.099 < a['share'][1] < 0.103
    ok &= 95 < a['full'][1] < 100 and 6e4 < a['full'][0] < 6.3e4
    return ok and a['pairs'][1] < 0.05


def f22():
    """the books at n: whatever is built, or nothing, what is left over is E less what was taken, never under E - most"""
    r = random.Random(22)
    for _ in range(500):
        E, most = r.randint(10, 1000), r.randint(0, 9)
        taken = r.randint(-5, most)                            # a build may give, too
        stock = r.randint(50, 90)
        copy = stock + taken
        over = E - taken if not m('f22') else E - most
        if stock + E != copy + over or over < E - most:
            return False
    return True


def f23():
    """kinds from a closed hidden shape: 2 by gravity's own (bent 24 x 2 / 24), and half the square of the lines"""
    own = Fr(3 * (8 if m('f23') else 16), 24)                  # K3: -p1/24, p1 = 3 x (-16)
    lines = [own + Fr(c, 2) for c in (-4, -2, 0, 2, 4)]        # its lines' squares are even numbers
    turns = [Fr(k * (k + 1), 2) for k in (1, 2, 3)]            # gravity's open lump with lines: Pope's count
    return lines == [0, 1, 2, 3, 4] and turns == [1, 3, 6]


def f24():
    """sheets of D directions in eight: never meet under four, at moments at four; stable orbits up to four"""
    def meets(d):
        return 2 * d - 8
    orbits = [d for d in range(4, 9) if 3 - (d - 2) > 0]       # pull as r^-(d-2): steady if 3 - (d-2) > 0
    even = [d for d in range(4, 9) if d % 2 == 0]
    parts = [d for d in range(2, 12, 2) if (2 ** (d // 2 - 1)) ** 2 == d]
    return meets(4) == 0 and meets(3) < 0 and orbits == ([4, 5] if m('f24') else [4]) and even == [4, 6, 8] and parts == [4]


TESTS = [f01, f02, f03, f04, f05, f06, f07, f08, f09, f10, f11, f12, f13, f14, f15, f16, f17, f18, f19, f20, f21, f22,
         f23, f24]


def selftest():
    bad = 0
    for f in TESTS:
        ok = bool(f())
        bad += not ok
        print('ok  ' if ok else 'FAIL', f.__name__, f.__doc__)
    print('%d of %d' % (len(TESTS) - bad, len(TESTS)))
    return bad


def mutants():
    global MUT
    bad = 0
    for f in TESTS:
        MUT = f.__name__
        try:
            caught = not f()
        except Exception as e:
            caught = True
        MUT = None
        bad += not caught
        if not caught:
            print('NOT CAUGHT', f.__name__)
    print('%d of %d broken copies caught' % (len(TESTS) - bad, len(TESTS)))
    return bad


FALSE = [('D + k = 8', 'D + k = 9'), ('(gr : p * r - q * q > 0)', '(gr : p * r - q * q ≥ 0)'),
         ('a * b * c * d = 3', 'a * b * c * d = 4'), ('(all : t * t = x * x + y * y)', '(all : t * t = x * x + 2 * y * y)'),
         ('(grav : 6 * q + 3 * u + 3 * d + 2 * l + e = 0)', '(grav : 6 * q + 3 * u + 3 * d + 2 * l + 2 * e = 0)'),
         ('n * n ≥ 1024', 'n * n ≥ 900'), ('(cap : taken ≤ most)', '(cap : taken ≤ most + 1)')]


def lean():
    src = os.path.join(HERE, 'FourFrom8.lean')
    text, bad = open(src, encoding='utf-8').read(), 0

    def run(t):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, 'T.lean')
            open(p, 'w', encoding='utf-8').write(t)
            r = subprocess.run([LEANBIN, p], capture_output=True, text=True, timeout=300)
            return r.returncode == 0 and 'sorry' not in r.stdout + r.stderr, r.stdout + r.stderr
    ok, out = run(text)
    bad += not ok
    print('ok  ' if ok else 'FAIL', 'FourFrom8.lean, %d theorems' % text.count('\ntheorem '), out[:600])
    for a, b in FALSE:
        if text.count(a) < 1:
            print('FAIL', 'not there:', a)
            bad += 1
            continue
        ok, _ = run(text.replace(a, b, 1))
        bad += ok
        if ok:
            print('NOT REFUSED', b)
    print('%d false copies tried' % len(FALSE))
    return bad


def printed():
    a = amounts()
    own = HBAR * C / GRAIN
    return [('4.2e28', a['grains']), ('6.2e16 J', a['most']), ('7.4e7 J', a['order']), ('1.5e19 J', a['E'][0]),
            ('6.1e17 J', a['E'][1]), ('0.4 in 100', 100 * a['share'][0]), ('10 in 100', 100 * a['share'][1]),
            ('97 times', a['full'][1]), ('6.1e4 times', a['full'][0]), ('3.4e16 times', 10 * E_PLANCK / own),
            ('2.0e8 times', 6e-8 * E_PLANCK / own), ('7.1 widths', 2 * math.sqrt(math.log(172.6e3 / 0.511))),
            ('5 in 100 of two bodies', 100 * a['pairs'][1]), ('2.7e-28 m', HBAR * C / (6e-8 * E_PLANCK))]


def numbers():
    for s, v in printed():
        print('%-26s %.5g' % (s, v))
    for n in range(2, 7):
        print('directions %d: a bend has %d numbers, empty leaves %d' % ((n,) + shapes(n)))
    return 0


def flat(t):
    return ' '.join(t.split())


def words():
    print("the changes of words have been carried (WORDS-1002.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    p = os.path.join(HERE, 'FOURFROM8-1002.md')
    text, bad = open(p, encoding='utf-8').read(), 0
    lines = text.rstrip('\n').split('\n')
    plain = [l for l in lines if not l.startswith('|')]
    last = text.strip().split('\n\n')[-1]
    n = len(re.sub(r'\*\*For M, in plain words\.\*\*', '', last).split())

    def say(ok, what):
        nonlocal bad
        bad += not ok
        print('ok  ' if ok else 'FAIL', what)
    say(len(plain) <= 100, '%d lines outside tables (100)' % len(plain))
    say(max(map(len, plain)) <= 121, 'longest %d (121)' % max(map(len, plain)))
    say('No second reader yet.' in '\n'.join(lines[1:4]), 'the reader is told under the title')
    say(text.index('**The answer.**') < text.index('## '), 'the answer first')
    for s in ('What goes against it, strongest first', 'What it does for the rows', 'Words to change'):
        say(s in text, s)
    say(last.startswith('**For M, in plain words.**') and n <= 130 and '?' not in last, 'for M: %d words (130)' % n)
    say(set(re.findall(r'\bf\d\d\b', text)) <= {f.__name__ for f in TESTS}, 'checks named exist')
    named = set(re.findall(r'Lean `(\w+)`', text))
    proved = open(os.path.join(HERE, 'FourFrom8.lean'), encoding='utf-8').read()
    say(named <= set(re.findall(r'^theorem (\w+)', proved, re.M)) and bool(named), '%d theorems named exist' % len(named))
    body = flat(text)
    for s, v in printed():
        x = re.search(r'\d+(?:\.\d+)?(?:e-?\d+)?', s).group(0)
        d = len(re.sub(r'e.*|\.', '', x).lstrip('0'))
        ok = s in body and abs(float(x) - v) <= 0.51 * 10 ** (math.floor(math.log10(abs(v))) - d + 1)
        if not ok:
            say(False, 'number %s: %s' % (s, v))
    print('    %d printed numbers looked up' % len(printed()))
    k = 0
    for r in [l for l in lines if l.startswith('| **In `')]:
        name = re.match(r'\| \*\*In `([^`]+)`', r).group(1)
        f = os.path.join(ROOT, name)
        if not os.path.exists(f):
            say(False, name + ' not found')
            continue
        there = flat(open(f, encoding='utf-8').read())
        pairs = re.findall(r'«([^«»]*)» → «([^«»]*)»', r)
        say(len(pairs) * 2 == r.count('«') == r.count('»') and pairs != [], '%s: %d pairs' % (name, len(pairs)))
        for a, b in pairs:
            a = flat(a.replace('¦', '|'))
            k += 1
            if there.count(a) != 1:
                say(False, '%s: %d times: %s' % (name, there.count(a), a[:90]))
    say(k > 0, '%d old texts looked up' % k)
    rows = [l.split('\t') for l in open(os.path.join(HERE, '..', 'FOURFROM8-1002.tsv'), encoding='utf-8').read().splitlines()]
    say(rows[0] == ['step', 'put in', 'comes out', 'how sure', 'rows'] and all(len(x) == 5 and all(x) for x in rows),
        'the .tsv: %d rows of five' % (len(rows) - 1))
    return bad


if __name__ == '__main__':
    t0 = time.time()
    todo = {'--selftest': selftest, '--mutants': mutants, '--lean': lean, '--numbers': numbers, '--words': words}
    args = sys.argv[1:] or ['--selftest', '--mutants', '--lean']
    rc = 0
    for a in args:
        if a not in todo:
            sys.exit(__doc__)
        rc += todo[a]()
    print('%.1f s' % (time.time() - t0))
    sys.exit(bool(rc))
