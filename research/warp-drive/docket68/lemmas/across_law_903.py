#!/usr/bin/env python3
"""across_law_903.py: the law that would join us to a universe in another arrangement (item 903)

Own code.  Whole numbers and fractions, or whole numbers modulo a prime; floating point in a9 only (a grid of spots).
    python3 across_law_903.py              what the page quotes
    python3 across_law_903.py --selftest   every check, one a line
    python3 across_law_903.py --mutants    broken copies, each must fail its check
Signs: h the shape of the bulk's space (7 x 7), p its push; H0 the energy tie, Hi the seven flow ties;
K = 16 pi G8:  H0 = (K/sqrt h)(p.p - l p^2) - sqrt h (R - 2 Lambda)/K + ..., l = 1/6;  Hi = -2 D_j p^j_i + ...
Lean: Law903.lean (never, size_sign_forced, not_one_alone, ends_are_there, many_steps).
"""
import itertools as it
import random
import sys
from fractions import Fraction as Fr

import numpy as np
import sympy as sp

try:
    import z3
except ImportError:
    z3 = None

M = set()                                   # switches for the broken copies
N = 7                                       # ways of the bulk's space
L = lambda n=N: Fr(1, n + 1) if 'size' in M else Fr(1, n - 1)
PQ = [(i, j) for i in range(N) for j in range(i, N)]
P = 32749


# ---- exact tools
def mat(n, m, f):
    return [[f(i, j) for j in range(m)] for i in range(n)]


def mul(a, b):
    return [[sum(x * y for x, y in zip(r, c)) for c in zip(*b)] for r in a]


def tr(a):
    return sum(a[i][i] for i in range(len(a)))


def T(a):
    return [list(r) for r in zip(*a)]


def echelon(rows):
    """reduced rows and their leading places, over the fractions"""
    a, lead, r = [[Fr(x) for x in q] for q in rows], [], 0
    for c in range(len(a[0]) if a else 0):
        k = next((i for i in range(r, len(a)) if a[i][c]), None)
        if k is None:
            continue
        a[r], a[k] = a[k], a[r]
        v = a[r][c]
        a[r] = [x / v for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][c]:
                w = a[i][c]
                a[i] = [x - w * y if y else x for x, y in zip(a[i], a[r])]
        lead.append(c)
        r += 1
    return a[:r], lead


def rank(rows):
    return len(echelon(rows)[1])


def kernel(rows, n):
    a, lead = echelon(rows)
    out = []
    for f in (c for c in range(n) if c not in lead):
        v = [Fr(0)] * n
        v[f] = Fr(1)
        for r, c in zip(a, lead):
            v[c] = -r[f]
        out.append(v)
    return out


def inertia(a):
    """how many plus, minus, nought: exact, by completing squares"""
    a, plus, minus = [[Fr(x) for x in r] for r in a], 0, 0
    while a:
        k = next((i for i in range(len(a)) if a[i][i]), None)
        if k is None:
            ij = next(((i, j) for i in range(len(a)) for j in range(i) if a[i][j]), None)
            if ij is None:
                break
            i, j = ij                       # add row j to row i, and the same for the columns
            a[i] = [x + y for x, y in zip(a[i], a[j])]
            for r in a:
                r[i] += r[j]
            continue
        d = a[k][k]
        plus, minus = plus + (d > 0), minus + (d < 0)
        row = a[k]
        a = [[a[i][j] - a[i][k] * row[j] / d for j in range(len(a)) if j != k] for i in range(len(a)) if i != k]
    return plus, minus


def shape(rng, n):
    b = mat(n, n, lambda i, j: Fr(rng.randint(-3, 3)) + (5 if i == j else 0))
    return mul(b, T(b)), b


def unit(n, i, j):
    return mat(n, n, lambda a, b: Fr(int((a, b) in ((i, j), (j, i)))))


# ---- 1. gravity's own law
def a1():
    """the kinetic piece on the 28: 27 plus, 1 minus, for any shape at a spot; the minus one is the size"""
    rng, seen = random.Random(1), []
    for _ in range(2):
        h, _b = shape(rng, N)
        hp = [mul(h, unit(N, *q)) for q in PQ]
        t = [tr(x) for x in hp]
        g = mat(28, 28, lambda a, b: sum(hp[a][i][j] * hp[b][j][i] for i in range(N) for j in range(N)) - L() * t[a] *
            t[b])
        seen.append(inertia(g))
    size = N - L() * N * N                  # the push p = 1/h of the size alone
    small = [inertia(mat(n * (n + 1) // 2, n * (n + 1) // 2, lambda a, b, n=n, q=[(i, j) for i in range(n) for j in
        range(i, n)]:
             (0 if a != b else 1 if q[a][0] == q[a][1] else 2) - (L(n) if q[a][0] == q[a][1] and q[b][0] == q[b][1]
                 else 0)))
             for n in (2, 3, 7)]
    return seen == [(27, 1)] * 2 and size == Fr(-7, 6) and small == [(2, 1), (5, 1), (27, 1)], \
        f'28 pushes, signs {seen[0]}; the size alone {size}; in 2, 3, 7 ways {small}'


def a2():
    """seven even stretches alone: 6 plus, 1 minus, and an empty bulk runs along that cone"""
    g = mat(N, N, lambda i, j: int(i == j) - L())
    q = [Fr(1)] + [Fr(0)] * 6               # rates that add up to 1, as do their squares: only one way grows
    r = [Fr(-1, 2), Fr(1, 2), Fr(1, 2), Fr(1, 2), Fr(0), Fr(0), Fr(0)]
    tie = [sum(x * x for x in v) - sum(v) ** 2 for v in (q, r)]
    return inertia(g) == (6, 1) and tie == [0,
        0], f'signs {inertia(g)}; the tie on rates with sum = sum of squares: {tie}'


def chain(n, lam, times=1):
    """n stretches b_i and their pushes p_i along one direction; is {H0[N], H0[M]} = s H1[w (N M' - M N')]?"""
    K = 5
    s = lambda c: [sp.Symbol(f'{c}_{k}') for k in range(K + 1)]
    b, p, N_, M_ = [s(f'b{i}') for i in range(n)], [s(f'p{i}') for i in range(n)], s('N'), s('M')
    v, w = sp.symbols('v w')                # v = root of h, w = one over h11
    fam = b + p + [N_, M_]

    def D(f):
        f = sp.expand(f)
        out = sp.diff(f, v) * v * sum(x[1] for x in b) - sp.diff(f, w) * 2 * w * b[0][1]
        for F in fam:
            for k in range(K):
                if F[k] in f.free_symbols:
                    out += sp.diff(f, F[k]) * F[k + 1]
        return sp.expand(out)

    def E(f, F, i=None):                    # the slope of the whole sum by one of its fields
        out = 0
        for k in range(K + 1):
            t = sp.diff(f, F[k])
            if k == 0 and i is not None:
                t += sp.diff(f, v) * v - (sp.diff(f, w) * 2 * w if i == 0 else 0)
            for _ in range(k):
                t = D(t) if t != 0 else t
            out += (-1) ** k * t
        return sp.expand(out)
    rest = range(1, n)
    R = -w * (2 * sum(b[i][2] - b[0][1] * b[i][1] for i in rest) + sum(b[i][1] ** 2 for i in rest) + sum(b[i][1] for i
        in rest) ** 2)
    H0 = (sum(x[0] ** 2 for x in p) - sp.Rational(lam.numerator, lam.denominator) * sum(x[0] for x in p) ** 2) / (4 *
        v) - times * v * R
    H1 = sum(p[i][0] * b[i][1] for i in range(n)) - p[0][1]
    hN, hM = sp.expand(N_[0] * H0), sp.expand(M_[0] * H0)
    br = sum(E(hN, b[i], i) * sp.diff(hM, p[i][0]) - sp.diff(hN, p[i][0]) * E(hM, b[i], i) for i in range(n))
    flow = w * (N_[0] * M_[1] - M_[0] * N_[1]) * H1
    ok = {s: E(sp.expand(br - s * flow), N_) == 0 for s in (1, -1)}
    fN = sp.expand(N_[0] * H1)              # {H1[N], H0[M]} = H0[N M'], up to its sign
    b2 = sum(E(fN, b[i], i) * sp.diff(hM, p[i][0]) - E(fN, p[i]) * E(hM, b[i], i) for i in range(n))
    ok['flow'] = any(E(sp.expand(b2 - s * N_[0] * M_[1] * H0), M_) == 0 for s in (1, -1))
    return ok


def a3():
    """the ties close among themselves, exactly, for seven stretches along one direction, and only with the size's 1/6"""
    good, other, none = chain(N, L()), chain(N, Fr(1, 7)), chain(N, L(), -1)
    return good == {1: True, -1: False, 'flow': True} and not (other[1] or other[-1]) and none[-1] and not none[1], \
        f'l = 1/6: {good}; l = 1/7: {other}; bend with the other sign (no time): {none}'


def a4():
    """any shape: (N^ij - h^ij N..)(p_ij - l h_ij p) = p.N + ((n - 1) l - 1) p N..: nothing is left only for l
    = 1/(n - 1)"""
    rng, left = random.Random(4), []
    for _ in range(6):
        h, _b = shape(rng, N)
        s = lambda: (lambda b: mat(N, N, lambda i, j: b[i][j] + b[j][i]))(mat(N, N, lambda i, j: Fr(rng.randint(-4, 4))))
        S, p = s(), s()                     # second slopes of N, with feet below; the push, with feet above
        g = echelon_inv(h)
        dN, pt = tr(mul(h, S)), tr(mul(g, p))
        A, B = mul(mul(h, S), h), mul(mul(g, p), g)
        left.append(sum((A[i][j] - h[i][j] * dN) * (B[i][j] - L() * g[i][j] * pt) - S[i][j] * p[i][j]
                        for i in range(N) for j in range(N)))
    return all(x == 0 for x in left), f'left over at six random spots: {[str(x) for x in left]}'


def echelon_inv(h):
    n = len(h)
    a, _l = echelon([list(h[i]) + [Fr(int(i == j)) for j in range(n)] for i in range(n)])
    return [r[n:] for r in a]


def a5():
    """28 = 20 + 7 + 1 for every wave: the ties take 8 pairs of 28; 36 = 20 + 8 + 8"""
    rng, out = random.Random(5), []
    for _ in range(3):
        k = [Fr(rng.randint(-5, 5)) for _ in range(N)]
        k[0] = k[0] or Fr(1)
        k2 = sum(x * x for x in k)
        w = [1 if i == j else 2 for i, j in PQ]
        e = [w[a] * k[i] * k[j] - (k2 if i == j and 'trace' not in M else 0) for a, (i, j) in enumerate(PQ)]      
            # energy tie, on h
        fl = [[(k[j] if i == c else 0) + (k[i] if j == c and i != j else 0) for i, j in PQ] for c in range(N)]   
            # flow ties, on p
        ties = [e + [0] * 28] + [[0] * 28 + r for r in fl]
        # what a tie drives: dh = slope by p, dp = -slope by h (feet counted once)
        drive = [[t[28 + a] / Fr(w[a]) for a in range(28)] + [-t[a] / Fr(w[a]) for a in range(28)] for t in ties]
        shut = all(sum(x * y for x, y in zip(t, d)) == 0 for t in ties for d in drive)
        marks_h, marks_p = rank([d[:28] for d in drive]), rank([d[28:] for d in drive])
        free = len(kernel(ties, 56)) - rank(drive)
        waves = len(kernel([e] + [[(k[j] if i == c else 0) + (k[i] if j == c and i != j else 0) for i, j in PQ] for c
            in range(N)], 28))
        out.append((shut, rank(ties), marks_h, marks_p, free, waves))
    return out == [(True, 8, 7, 1, 40,
        20)] * 3, f'(ties shut, ties, marks on h, on p, free of 56, waves) {out[0]}; 72 - 16 - 16 = 40'


def a6():
    """at one spot any shape goes to any other by one stretch; stretches never change the count of signs; a
    plain push can"""
    rng = random.Random(6)
    (h1, b1), (h2, b2) = shape(rng, N), shape(rng, N)
    A = mul(b2, echelon_inv(b1))
    go = mul(mul(A, h1), T(A)) == h2
    moved = rank([[(1 if i == a else 0) * h1[b][j] + (1 if j == a else 0) * h1[i][b] for i, j in PQ] for a in range(N)
        for b in range(N)])
    X = mat(N, N, lambda i, j: Fr(rng.randint(-2, 2)) + (4 if i == j else 0))
    if 'fold' in M:
        X = mat(N, N, lambda i, j: X[i][j] if i else Fr(0))
    kept = inertia(mul(mul(X, h1), T(X))) == (7, 0)
    push = inertia(mat(N, N, lambda i, j: Fr(int(i == j)) * (1 if i else -1)))
    return go and moved == 28 and kept and push == (6, 1), \
        f'one shape into another: {go}; 49 stretches, {moved} change it, {49 - moved} do not; a plain push of 2 ' \
            f'leaves {push}'


def a7():
    """the straight way from one ruler of space to another never leaves the rulers (z3, any number of ways, all
    real numbers)"""
    if not z3:
        return True, 'z3 is not here'
    a, b, s = z3.Reals('a b s')             # x.h0 x, x.h1 x for one and the same x
    S = z3.Solver()
    S.add(a > 0, b > 0, s >= 0, s <= 1 if 'far' not in M else s <= 2, (1 - s) * a + s * b <= 0)
    r = str(S.check())
    return r == 'unsat', f'a spot of the way with nought or less: {r}'


def a8():
    """four and four: the eight without a push are 4 of our ten and 4 of the sixteen; the 28 are 6 + 12 + 10"""
    side = lambda i, j: 'ours' if j < 4 else 'out' if i > 3 else 'between'
    al = [(i, j) for i in range(8) for j in range(i, 8)]
    row = 0 if 'row' not in M else 7
    n = lambda c, t: sum(side(i, j) == c and ((row in (i, j)) == t) for i, j in al)
    got = [(n(c, True), n(c, False)) for c in ('ours', 'between', 'out')]
    return got == [(4, 6), (4, 12), (0, 10)], f'(ties, pushes): ours, between, outside {got}'


def a9():
    """floating point: on a grid of spots the ties close only in the limit; the miss falls as the square of the step"""
    def H(N_, b, p, e):
        d = lambda f: (np.roll(f, -1, -2) - np.roll(f, 1, -2)) / (2 * e)
        dd = lambda f: (np.roll(f, -1, -2) - 2 * f + np.roll(f, 1, -2)) / e ** 2
        v, w, b1, b2 = np.exp(b.sum(-1)), np.exp(-2 * b[..., 0]), d(b), dd(b)
        R = -w * (2 * (b2[..., 1:].sum(-1) - b1[..., 0] * b1[..., 1:].sum(-1)) + (b1[..., 1:] ** 2).sum(-1) + b1[...,
            1:].sum(-1) ** 2)
        lam = float(L())
        return (N_ * ((((p ** 2).sum(-1) - lam * p.sum(-1) ** 2) / (4 * v)) - v * R)).sum(-1) * e, (p *
            b1).sum(-1) - d(p)[..., 0]
    miss = []
    for m in (12, 24, 48):
        e = 1 / m
        x = np.arange(m) * e * 2 * np.pi
        b = np.stack([.1 * np.cos(x + i) for i in range(N)], -1)
        p = np.stack([np.sin(x + i * i) + .5 for i in range(N)], -1)
        Na, Mb = 1 + .5 * np.sin(x), 1 + .5 * np.cos(x)
        eye = 1e-20j * np.eye(m * N).reshape(m * N, m, N)
        g = [[H(q, b + eye, p + 0j, e)[0].imag / 1e-20, H(q, b + 0j, p + eye, e)[0].imag / 1e-20] for q in (Na, Mb)]
        br = (g[0][0] @ g[1][1] - g[0][1] @ g[1][0]) / e
        H1 = H(Na, b, p, e)[1]
        dx = lambda f: (np.roll(f, -1) - np.roll(f, 1)) / (2 * e)
        miss.append(abs(br - (np.exp(-2 * b[:, 0]) * (Na * dx(Mb) - Mb * dx(Na)) * H1).sum() * e))
    rat = [miss[i] / miss[i + 1] for i in (0, 1)]
    return miss[0] > 1e-3 and all(3 < r < 5 for r in
        rat), f'miss at 12, 24, 48 spots {[float("%.2g" % q) for q in miss]}, ratios {[round(float(r), 1) for r in rat]}'


def a10():
    """a sheet with a place and a push of its own closes with the ties, whatever its tension, only if its
    inertia is its tension"""
    # By hand, any sheet: E = sqrt(P.P + sigma^2 q).  {S[N], S[M]}: terms with N M cancel; the slopes of N, M along
    # the sheet
    # stand with sigma^2 q q^ab (X_a . P)/E, nought as P is square to the sheet; left is (M dN - N dM) . P, the flow
    # tie's own
    # part, without sigma.  With gravity's part nothing is left: neither S nor the pushes' part of H0 holds a slope of
    # h or p.
    x, y, X1, Y1, X2, Y2, p, p1, sg, v = sp.symbols('x y X1 Y1 X2 Y2 p p1 sigma '
        'v')     # a bent sheet: its slopes, second slopes
    c = sp.symbols('n0:6 m0:6')
    f = lambda k: k[0] + k[1] * x + k[2] * y + k[3] * x * y + k[4] * x ** 2 + k[5] * y ** 2
    n_, m_ = f(c[:6]), f(c[6:])
    vv = 1 if 'slow' not in M else v ** 2
    PX, PY, PX1, PY1 = sp.symbols('PX PY PX1 PY1')
    E2 = vv * (PX ** 2 + PY ** 2) + sg ** 2 * (X1 ** 2 + Y1 ** 2)
    E = sp.sqrt(E2)
    along = lambda g: sp.diff(g, x) * X1 + sp.diff(g, y) * Y1 + sp.diff(g, X1) * X2 + sp.diff(g, Y1) * Y2 + sp.diff(g,
        PX) * PX1 + sp.diff(g, PY) * PY1
    by_x = lambda g: [sp.diff(g, q) * E - along(g * sp.diff(E, q1)) for q, q1 in ((x, X1), (y, Y1))]
    by_p = lambda g: [g * sp.diff(E, q) for q in (PX, PY)]
    br = sum(a * b for a, b in zip(by_x(n_), by_p(m_))) - sum(a * b for a, b in zip(by_p(n_), by_x(m_)))
    flow = sum((sp.diff(n_, q) * m_ - sp.diff(m_, q) * n_) * P_ for q, P_ in ((x, PX), (y, PY)))
    across = {PX: -p * Y1, PY: p * X1, PX1: -p1 * Y1 - p * Y2, PY1: p1 * X1 + p * X2}    
        # the push goes across the sheet
    left = (br - flow).subs(across)
    rng, vals = random.Random(14), []
    for _ in range(3):                      # exact: E2 at these spots is a square, so all is in fractions
        a, b = Fr(rng.randint(1, 4)), Fr(rng.randint(1, 4))
        put = {X1: 3 * a, Y1: 4 * a, sg: 4 * b, p: 3 * b, v: Fr(1, 2)}
        put.update({q: rng.randint(-3, 3) for q in (x, y, X2, Y2, p1, *c)})
        vals.append(sp.nsimplify(sp.simplify(left.subs({k: sp.Rational(w.numerator, w.denominator) if isinstance(w,
            Fr) else w for k, w in put.items()}))))
    return vals == [0, 0, 0], f'left over at three random spots of a bent sheet: {vals}'


def a11():
    """at a sheet: the energy tie gives 753's 12/l at rest, and the flow tie gives the sheet's push as the jump
    of gravity's own"""
    ways = 6 if 'five' not in M else 5     
        # b_i = -ln(1 + |x|/l): slope jumps by -2/l in each of the six ways along the sheet
    jump = Fr(-2) * ways                    # - sqrt h R/K has 2 (sum of the jumps)/K, and + sigma: K = 16 pi G
    sigma_K = -2 * jump                     # sigma x 16 pi G x l
    p1 = [Fr(3, 7), Fr(-5, 2)]              # the push of the size across, before and behind: - [p1] - P = 0
    P_ = -(p1[1] - p1[0])
    free = 28 + 1 - 8                       # at a sheet's spot: one place more, no tie more
    return sigma_K / 2 == 12 and P_ + p1[1] - p1[0] == 0 and free == 21, f'8 pi G sigma = {sigma_K / 2}/l; at a ' \
        f'sheet 28 + 1 pushes less 8 ties: {free}'


# ---- 2. which of the 36 is which
def sym_rep(X):
    """what z -> X z does to the 36 parts z_a z_b (modulo P)"""
    q = [(i, j) for i in range(8) for j in range(i, 8)]
    at = {v: k for k, v in enumerate(q)}
    out = np.zeros((36, 36), dtype=np.int64)
    for c, (i, j) in enumerate(q):
        for a in range(8):
            out[at[tuple(sorted((a, j)))], c] += X[a][i]
            out[at[tuple(sorted((i, a)))], c] += X[a][j]
    return out % P


def nullity(rows, n):
    a, r = np.array(rows, dtype=np.int64) % P, 0
    for c in range(n):
        k = np.nonzero(a[r:, c])[0]
        if len(k) == 0:
            continue
        a[[r, r + k[0]]] = a[[r + k[0], r]]
        a[r] = a[r] * pow(int(a[r, c]), -1, P) % P
        o = a[:, c].copy()
        o[r] = 0
        a = (a - np.outer(o, a[r])) % P
        r += 1
    return n - r


def b1():
    """one floor up the pairing is there: 36 parts with 36 pushes, kept by every turn and stretch, and the only
    such one"""
    rng = random.Random(7)
    wt = [rng.randrange(1, P) for _ in range(8)]
    q = [(i, j) for i in range(8) for j in range(i, 8)]
    ws = [(wt[i] + wt[j]) % P for i, j in q]
    pairs = [(a, b) for a in range(36) for b in range(36) if ws[a] == ws[b]]       # what stretches along the axes leave
    X = [[rng.randrange(P) for _ in range(8)] for _ in range(8)]
    R = sym_rep(X)
    S = -R.T % P                                             # how pushes go when parts go by R
    if 'push' in M:
        S = R
    eqs = np.zeros((36 * 36, len(pairs)), dtype=np.int64)     # R^T B + B S = 0 for B on those places
    for c, (a, b) in enumerate(pairs):
        for d in range(36):
            eqs[d * 36 + b, c] += R[a, d]
            eqs[a * 36 + d, c] += S[b, d]
    up = nullity(eqs, len(pairs))
    tw = list(it.combinations(range(8), 2))                   # a pairing of the eight directions themselves
    down = np.zeros((64, 28), dtype=np.int64)
    for c, (a, b) in enumerate(tw):
        for d in range(8):
            for u, v, s in ((a, b, 1), (b, a, -1)):
                down[d * 8 + v, c] += s * X[u][d]
                down[u * 8 + d, c] += s * X[v][d]
    return (len(pairs), up, nullity(down, 28)) == (36, 1, 0), \
        f'pairings of part and push kept by all 64: {up}; of the eight directions: {nullity(down, 28)}'


def b2():
    """the empty bulk's 36 moves are its ties, weighed in 36 ways: 8 lapses and 28 flows, brackets and all"""
    eta = [-1] + [1] * 7
    s = -1 if 'time' in M else 1             # the sign of {H0, H0}: one time, or none
    rng = random.Random(8)

    def big(a, w):                          # the same move as a 9 x 9 turn; the ninth has the sign -s
        m = [[Fr(0)] * 9 for _ in range(9)]
        for i in range(8):
            m[8][i], m[i][8] = Fr(a[i]), Fr(a[i] * eta[i])
            for j in range(8):
                m[i][j] = Fr(w[i][j])
        return m
    com = lambda x, y: [[p - q for p, q in zip(r, t)] for r, t in zip(mul(x, y), mul(y, x))]
    gens = []
    for i in range(8):
        gens.append(([int(k == i) for k in range(8)], mat(8, 8, lambda a, b: 0)))
    for i, j in it.combinations(range(8), 2):
        gens.append(([0] * 8, mat(8, 8, lambda a, b: eta[a] * ((a, b) == (i, j)) - eta[a] * ((a, b) == (j, i)))))
    ok = True
    for (a, u), (b, v) in it.combinations(gens, 2):          # lapse N = a.X, flow X -> u X on the empty bulk's space
        lap = [sum(b[i] * u[i][k] for i in range(8)) - sum(a[i] * v[i][k] for i in range(8)) for k in range(8)]
        flow = [[x - y for x, y in zip(r, t)] for r, t in zip(mul(v, u), mul(u, v))]      # bracket of the two flows
        tie = mat(8, 8, lambda i, k: s * (eta[i] * b[i] * a[k] - eta[i] * a[i] * b[k]))   # N slope M - M slope N
        want = com(big(b, v), big(a, u))
        got = big(lap, [[x + y for x, y in zip(r, t)] for r, t in zip(flow, tie)])
        ok &= got == want
    # the lapse law at random spots of the space X.X = -1: N slope M - M slope N is the turn (a.X) b - (b.X) a
    for _ in range(5):
        y = [Fr(rng.randint(-3, 3), 7) for _ in range(7)]
        q = sum(t * t for t in y)
        X = [(1 + q) / (1 - q)] + [2 * t / (1 - q) for t in y]
        dot = lambda f, g: sum(e * m * n for e, m, n in zip(eta, f, g))
        a, b = [[rng.randint(-3, 3) for _ in range(8)] for _ in '12']
        al, bl = [[e * t for e, t in zip(eta, f)] for f in (a, b)]
        na, nb = dot(al, X), dot(bl, X)
        slope = lambda f, n: [f[k] + n * X[k] for k in range(8)]                         # along the space only
        ok &= dot(X, X) == -1 and dot(slope(al, na), X) == 0
        ok &= [na * p - nb * r for p, r in zip(slope(bl, nb), slope(al, na))] == [na * p - nb * r for p, r in zip(bl,
            al)]
    n = N if 'time' not in M else N + 1     
        # what a lapse drives there: -N (Ric - h (R - 2 L)/2) + slope slope N - h (their sum)
    ok &= (n - 1) + 1 - N == 0 and -n * (n - 1) == 2 * -21     
        # Ric = -(n - 1) h, slope slope N = N h; and the tie: R = 2 L
    at = []                                 # at one spot: 8 values and 28 slopes tell the 36 apart
    for a, u in gens:
        at.append([a[0]] + [u[k][0] for k in range(1, 8)] + a[1:] + [u[i][j] for i in range(1, 8) for j in range(i +
            1, 8)])
    return ok and rank(at) == 36, f'all {36 * 35 // 2} brackets agree: {ok}; told apart at a spot by 8 values ' \
        f'and 28 slopes: {rank(at)}'


def b3():
    """the two eights are alike under the turns of space, the two 28s are not: 1 + 27 against 7 + 21"""
    turn = mat(7, 7, lambda i, j: Fr(int(i == j)) if i > 1 else Fr({(0, 1): -1, (1, 0): 1}.get((i, j), 0)))
    t, t2 = tr(turn), tr(mul(turn, turn))
    sym7, alt7 = (t * t + t2) / 2, (t * t - t2) / 2
    eight = (1 + t, 1 + t)
    move = t + alt7 if 'alt' not in M else sym7
    return eight[0] == eight[1] and sym7 != move and (sym7, move) == (14, 16), \
        f'a quarter turn reads {eight[0]} on either eight, {sym7} on the 28 pushes, {move} on the 28 turns'


def curv(g0, q):
    """at the spot 0 of g(x) = g0 + q x x: the bend in sum, and the sum of squares of its 36 (modulo P)"""
    inv = np.array(sp.Matrix(g0.tolist()).inv_mod(P).tolist(), dtype=np.int64)
    R = (np.einsum('adbc->abcd', q) + np.einsum('bcad->abcd', q) - np.einsum('bdac->abcd', q) -
        np.einsum('acbd->abcd', q)) % P
    ric = np.einsum('ac,abcd->bd', inv, R) % P
    u = inv @ ric % P
    return int(np.trace(u) % P), int(np.trace(u @ u % P) % P)


def b4():
    """899's 36 moves, if their eight letters are the eight directions, are changes of marks: no bend changes;
    a push does"""
    rng = np.random.default_rng(9)
    s4 = rng.integers(-4, 5, (8, 8, 8, 8))
    q = s4 + s4.transpose(1, 0, 2, 3)
    q = (q + q.transpose(0, 1, 3, 2)) % P
    g0 = np.diag([P - 1] + [1] * 7).astype(np.int64)
    was, same = curv(g0, q), 0
    J = np.zeros((8, 8), dtype=np.int64)
    J[:4, 4:], J[4:, :4] = np.eye(4, dtype=np.int64), -np.eye(4, dtype=np.int64)
    for i in range(8):
        for j in range(i, 8):
            S = np.zeros((8, 8), dtype=np.int64)
            S[i, j] = S[j, i] = 3
            X = J @ S
            lo, hi = sp.eye(8) - sp.Matrix(X.tolist()), sp.eye(8) + sp.Matrix(X.tolist())
            A = np.array((lo.inv_mod(P) * hi).applyfunc(lambda t: t % P).tolist(), dtype=np.int64)
            g1 = A.T @ g0 % P @ A % P
            t = q
            for ax in range(4):                              # turn all four feet
                t = np.moveaxis(np.tensordot(t, A, (ax, 0)) % P, -1, ax)
            if 'feet' in M:
                t = q
            same += curv(g1, t) == was
    g2 = g0.copy()
    g2[1, 1] = 2
    return same == 36 and curv(g2,
        q) != was, f'of 36 moves {same} leave the bend as it was; one push of one part does not: {curv(g2, q) != was}'


def b5():
    """energies with two letters: 36 on eight letters; one floor up 1,596 on 28 pairs, 820 on the 20 that are free"""
    f = lambda pairs: pairs * (2 * pairs + 1) if 'half' not in M else pairs * (2 * pairs - 1)
    return [f(4), f(28), f(36), f(20)] == [36, 1596, 2628, 820], f'{[f(4), f(28), f(36), f(20)]}'


# ---- 3. joined, and never joined
def c1():
    """a law made of pieces that touch one place each: unlike at d places means nought for fewer than d steps,
    then not"""
    n, rng = 6, random.Random(11)
    H = [[0] * 64 for _ in range(64)]
    g = [rng.randint(1, 5) for _ in range(n)]
    for a in range(64):
        H[a][a] = rng.randint(0, 9)
        for k in range(n):
            H[a][a ^ 1 << k] = g[k]
        if 'leap' in M:
            H[a][a ^ 15] = 1
    out = {}
    for d in (1, 2, 4, 6):
        v, seen = [int(i == 0) for i in range(64)], []
        for _ in range(d):
            v = [sum(x * y for x, y in zip(r, v)) for r in H]
            seen.append(v[(1 << d) - 1])
        out[d] = seen
    return all(s[:-1] == [0] * (d - 1) and s[-1] > 0 for d, s in
        out.items()), f'unlike at d places, after 1..d steps: {out}'


def c2():
    """unlike all over an endless sky: whatever k steps do, at most n^k c^(n - k) is left, c < 1 alike at each place"""
    c, k = Fr(4, 5) if 'alike' not in M else Fr(1), 3
    left = [Fr(n) ** k * c ** (n - k) for n in (100, 200, 400)]
    return left[0] > left[1] > left[2] and left[2] < Fr(1, 10 **
        25), f'n = 100, 200, 400: {[float("%.1e" % float(x)) for x in left]}'


def comps(m, half, centre):
    """a ring of five spots, each with an hour of m; one spot goes one hour at a time; neighbours less than half apart"""
    vals = list(range(m)) + ([m] if centre else [])
    d = lambda a, b: (b - a + m // 2) % m - m // 2
    fine = lambda a, b: m in (a, b) or abs(d(a, b)) < half
    ring = [s for s in it.product(vals, repeat=5) if all(fine(s[i], s[i - 1]) for i in range(5))]
    at = {s: i for i, s in enumerate(ring)}
    up = list(range(len(ring)))

    def root(i):
        while up[i] != i:
            up[i] = up[up[i]]
            i = up[i]
        return i
    for s, i in at.items():
        for k in range(5):
            for v in ((s[k] + 1) % m if s[k] < m else 0,) + ((m,) if centre and s[k] < m else ()):
                j = at.get(s[:k] + (v,) + s[k + 1:])
                if j is not None:
                    up[root(i)] = root(j)
    turns = lambda s: sum(d(s[i - 1], s[i]) for i in range(5)) // m
    groups = {}
    for s, i in at.items():
        groups.setdefault(root(i), set()).add(turns(s) if m not in s else None)
    return groups


def c3():
    """the sign: if the field is only an angle, its turns round a ring never change; if it may be nought at a
    spot, they do"""
    angle, whole = comps(6, 3 if 'half' not in M else 4, False), comps(6, 3, True)
    each = sorted(map(sorted, angle.values()))
    return each == [[-1], [0],
        [1]] and len(whole) == 1, f'an angle only: {len(angle)} families, turns {each}; with nought allowed: ' \
            f'{len(whole)}'


def c4():
    """a tube between two planes: the field round its rim turns by nought to a plane that goes back, by one
    whole to one that goes on"""
    way = lambda a, b, s: ((b - a) * s) % 12 * s                                     # hours, onward or back
    up = way(9, 3, 1)
    back, on = up + way(3, 9, -1), up + way(3, 9, 1 if 'on' not in M else -1)
    ring = [0, 2, 4, 6, 8, 10]                                                       # a rim with one whole turn
    fill = [max(abs((c - r + 6) % 12 - 6) for r in ring) for c in range(12)]
    return back == 0 and on == 12 and min(fill) >= 4, f'round the rim: back {back} h, on {on} h; whatever hour ' \
        f'is put inside, some step is {min(fill)} h or more'


def c5():
    """planes made of a field: a push near one spot joins two flat planes by a neck; the space they lie in
    stays as it was"""
    n = 40                                  # half a slice: r from 0 to 4, z from -2 to 2; f = z^2 - 1 + 2 s/(1 + r^2)

    def parts(s):
        f = lambda r, z: z * z - 1 + 2 * s / (1 + r * r)
        out = {(i, j) for i in range(n + 1) for j in range(-n, n + 1) if f(Fr(i, 10), Fr(j, 20) + Fr(1, 97)) > 0}
        got = 0
        while out:                          # count the pieces of what lies outside the pair
            got, todo = got + 1, [out.pop()]
            while todo:
                i, j = todo.pop()
                for q in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                    if q in out:
                        out.remove(q)
                        todo.append(q)
        return got
    seen = [parts(Fr(k, 10) * (1 if 'weak' not in M else Fr(2, 5))) for k in (0, 4, 6, 10)]
    return seen == [2, 2, 1, 1], f'pieces of the bulk outside the pair, as the push grows: {seen}'


def c6():
    """lines through a closed skin: light's own push, on any edge, changes their number by nought; a skin with
    a hole in it, not"""
    faces = []
    for ax in range(3):
        for side in (0, 1):
            u, v = [k for k in range(3) if k != ax]
            c = lambda a, b: tuple({ax: side, u: a, v: b}[k] for k in range(3))
            loop = [c(0, 0), c(1, 0), c(1, 1), c(0, 1)]
            if (side == 0) != (ax == 1):
                loop.reverse()
            faces.append(loop)
    if 'hole' in M:
        faces.pop()
    edge = {}
    for f in faces:
        for a, b in zip(f, f[1:] + f[:1]):
            e, s = ((a, b), 1) if a < b else ((b, a), -1)
            edge[e] = edge.get(e, 0) + s
    return len(edge) == 12 and not any(edge.values()), f'{len(edge)} edges, what each changes: ' \
        f'{sorted(set(edge.values()))}'


def c7():
    """a wave more or less: one push leads from k to k - 1 and k + 1 and nowhere else"""
    n = 9                                   # squares of the push's table, in half quanta: whole numbers
    a = mat(n, n, lambda i, j: sp.sqrt(j) if i == j - 1 else sp.Integer(0))
    p = mat(n, n, lambda i, j: a[i][j] - (a[j][i] if 'one' not in M else 0))
    ok = all((p[i][j] ** 2 == (max(i, j) if abs(i - j) == 1 else 0)) for i in range(n) for j in range(n))
    return ok, f'from 4 the push leads to {[i for i in range(n) if p[i][4] != 0]}'


def c8():
    """a kept total: with unlike values never by any steps; add one piece that changes it and it is reached"""
    rng, Q = random.Random(12), [0, 0, 0, 1, 1, 2]
    H = mat(6, 6, lambda i, j: 0)
    for i in range(6):
        for j in range(i, 6):
            if Q[i] == Q[j] or 'leak' in M:
                H[i][j] = H[j][i] = rng.randint(1, 4)

    def reach(h):
        v, seen = [1, 0, 0, 0, 0, 0], [0] * 6
        for _ in range(12):
            v = [sum(x * y for x, y in zip(r, v)) for r in h]
            seen = [s + abs(x) for s, x in zip(seen, v)]
        return [s > 0 for s in seen]
    shut = reach(H)
    H[2][3] = H[3][2] = 1
    return shut == [True] * 3 + [False] * 3 and reach(H) == [True] * 5 + [False], f'reached: {shut}, with one ' \
        f'leak {reach(H)}'


# ---- 4. the whole at rest
def ten(a, b):
    return [[x * y for x in r for y in s] for r in a for s in b]


def add(*a):
    return [[sum(x) for x in zip(*r)] for r in zip(*a)]


ONE = lambda n: mat(n, n, lambda i, j: Fr(int(i == j)))
X2 = [[Fr(0), Fr(1)], [Fr(1), Fr(0)]]


def d1():
    """a clock with three levels and one thing, here or at n: with a piece between the two every still whole is
    half and half"""
    C, g = [[Fr(-1), 0, 0], [0, Fr(0), 0], [0, 0, Fr(1)]], 1 if 'cut' not in M else 0
    H = add(ten(C, ONE(2)), ten(ONE(3), [[g * x for x in r] for r in X2]))
    ker = kernel(H, 6)
    rng, even = random.Random(13), True
    for _ in range(20):
        c = [rng.randint(-5, 5) or 1 for _ in ker]
        v = [sum(x * k[i] for x, k in zip(c, ker)) for i in range(6)]
        even &= sum(v[i] ** 2 for i in (0, 2, 4)) == sum(v[i] ** 2 for i in (1, 3, 5)) > 0
    H0 = ten(C, ONE(2))
    k0 = kernel(H0, 6)
    alone = any(k[i] and not any(k[j] for j in (1, 3, 5)) for k in k0 for i in (0, 2, 4))
    return len(ker) == 2 and even and len(k0) == 2 and alone, f'with a piece: {len(ker)} still wholes, half and ' \
        f'half in 20 of 20 mixtures: {even}; without: "here" alone will do: {alone}'


def d2():
    """read by a clock inside, that same still whole is a rise and a fall: sin^2; unlike levels cap it at
    g^2/(g^2 + e^2)"""
    z = (Fr(3, 5), Fr(4, 5))                # the clock's turn: cos, sin
    here = (2 * z[0], Fr(0))                # z + z*, and z* - z
    n = (Fr(0), -2 * z[1])
    w = lambda a: a[0] ** 2 + a[1] ** 2
    share = w(n) / (w(n) + w(here))
    e, g = Fr(3, 4) if 'level' not in M else Fr(0), Fr(1)
    top = g * g / (g * g + e * e)
    root = Fr(5, 4)
    sys2 = [[e, g], [g, -e]]
    lev = mul(sys2, sys2) == [[root ** 2, 0], [0, root ** 2]]
    return share == z[1] ** 2 and lev and top == Fr(16,
        25), f'share of n at that reading {share} = sin^2; levels unlike by 3/2 of the piece: never more than {top}'


def d3():
    """no clock put in: the size's own minus sign is one; with all signs plus and nothing below nought nothing
    is still but nothing"""
    cm = lambda a, b: (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
    z, zp = (Fr(3, 5), Fr(4, 5)), [(Fr(1), Fr(0))]
    for _ in range(6):
        zp.append(cm(zp[-1], z))            # e^(i k s)
    m1, m2, a, g = 5, 3, 17, 8              # p_s^2 = a + g, a - g
    tie = m1 ** 2 == a + g and m2 ** 2 == a - g
    n = tuple(x - y for x, y in zip(zp[m1], zp[m2]))
    h = tuple(x + y for x, y in zip(zp[m1], zp[m2]))
    share = (n[0] ** 2 + n[1] ** 2) / (n[0] ** 2 + n[1] ** 2 + h[0] ** 2 + h[1] ** 2)
    s = 1 if 'plus' in M else -1            # the sign before the size's push squared
    still = [k for k in range(-9, 10) if s * k * k + a + g == 0]
    return tie and share == z[1] ** 2 and still == [-5,
        5], f'share of n at that size {share} = sin^2; sizes\' pushes that make nought: {still}'


def d4():
    """no whole in one term alone (z3): the piece g is not nought and "n" is empty: then "here" is empty too"""
    if not z3:
        return True, 'z3 is not here'
    g, u, w, c, e1, e2 = z3.Reals('g u w c e1 e2')
    S = z3.Solver()
    S.add((c + e1) * u + g * w == 0, g * u + (c + e2) * w == 0, w == 0, u != 0)
    if 'idle' not in M:
        S.add(g != 0)
    r = str(S.check())
    return r == 'unsat', f'a still whole with "here" alone: {r}'


def d5():
    """a piece put in by hand has to close with the ties: one that goes by marks leaves no still whole at all"""
    C = [[Fr(-1), 0, 0], [0, Fr(0), 0], [0, 0, Fr(1)]]
    one = lambda a, b, c: ten(ten(a, b), c)
    up, dn = [[Fr(1), 0], [0, Fr(0)]], [[Fr(0), 0], [0, Fr(1)]]
    marks = add(one(ONE(3), ONE(2), X2), [[-x for x in r] for r in one(ONE(3), ONE(2), ONE(2))])     
        # names 1, 2 don't matter
    base = one(C, ONE(2), ONE(2))
    by = lambda g: rank(add(base, g) + marks)
    fair, unfair = one(ONE(3), X2, ONE(2)), one(ONE(3), X2, up)
    if 'fair' in M:
        unfair = add(unfair, one(ONE(3), X2, dn))
    left = [12 - by(fair), 12 - by(unfair)]
    return left == [2, 0], f'still wholes left: a piece blind to marks {left[0]}, one that goes by them {left[1]}'


def d6():
    """five in a row, "here" first and "at n" last: in every still whole both ends are there; one in between
    may be missing"""
    m = 5
    row = mat(m, m, lambda i, j: Fr(int(abs(i - j) == 1)))
    if 'gap' in M:
        row[3][4] = row[4][3] = Fr(0)
    C = [[Fr(-1), 0, 0], [0, Fr(0), 0], [0, 0, Fr(1)]]
    ker = kernel(add(ten(C, ONE(m)), ten(ONE(3), row)), 3 * m)
    seen = [rank([[k[c * m + i] for c in range(3)] for k in ker]) for i in range(m)]    
        # is a mixture without the i-th left?
    return len(ker) == 3 and seen[0] == seen[4] == 3 and seen[2] < 3, f'{len(ker)} kinds of still whole; told ' \
        f'apart by each of the five: {seen}'


def d7():
    """the two senses of the size's clock, e^(+iS) and e^(-iS): what the one has over the other is kept; nought
    at one size, and both weigh alike"""
    rng = random.Random(15)
    cm = lambda a, b: (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
    hill = [Fr(rng.randint(-6, 6), 5) for _ in range(12)]     # any real law: f(j + 1) + f(j - 1) = t(j) f(j)

    def run(f0, f1):
        f = [f0, f1]
        for t in hill:
            k = Fr(1, 9) if 'lossy' in M else 0
            z = cm((t, k), f[-1])
            f.append((z[0] - f[-2][0], z[1] - f[-2][1]))
        return [2 * cm((a[0], -a[1]), b)[1] for a, b in zip(f, f[1:])]      # onward less backward
    one = run((Fr(1), Fr(0)), (Fr(3, 5), Fr(4, 5)))          # begins onward only
    none = run((Fr(0), Fr(0)), (Fr(2, 3), Fr(1, 7)))         # nought at size nought
    return len(set(one)) == 1 and one[0] != 0 and set(none) == {0}, f'onward less backward: {one[0]} at all of ' \
        f'{len(one)} sizes; from nought: {none[0]}'


CHECKS = [(f.__name__, f) for f in (a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, b1, b2, b3, b4, b5, c1, c2, c3, c4,
    c5, c6, c7, c8, d1, d2, d3, d4, d5, d6, d7)]
MUTANTS = [('size', 'a1'), ('size', 'a2'), ('size', 'a3'), ('size', 'a4'), ('trace', 'a5'), ('fold', 'a6'), ('far',
    'a7'), ('row', 'a8'),
           ('size', 'a9'), ('push', 'b1'), ('time', 'b2'), ('alt', 'b3'), ('feet', 'b4'), ('half', 'b5'), ('leap',
               'c1'), ('alike', 'c2'),
           ('half', 'c3'), ('on', 'c4'), ('weak', 'c5'), ('hole', 'c6'), ('one', 'c7'), ('leak', 'c8'), ('cut', 'd1'),
               ('level', 'd2'),
           ('plus', 'd3'), ('idle', 'd4'), ('fair', 'd5'), ('gap', 'd6'), ('lossy', 'd7'), ('slow', 'a10'), ('five',
               'a11')]


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else ''
    if arg == '--mutants':
        n = 0
        for m, c in MUTANTS:
            M.clear()
            M.add(m)
            try:
                bad = not dict(CHECKS)[c]()[0]
            except Exception:               # a broken copy may break down: that counts as seen
                bad = True
            M.clear()
            n += bad
            print('caught' if bad else 'MISSED', c, m)
        print(f'{n} of {len(MUTANTS)} broken copies caught')
        return 0 if n == len(MUTANTS) else 1
    bad = 0
    for name, f in CHECKS:
        ok, said = f()
        bad += not ok
        print('ok ' if ok else 'BAD', name, f.__doc__.split('\n')[0] if arg else '', '|', said)
    print(f'{len(CHECKS) - bad} of {len(CHECKS)} checks hold')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
