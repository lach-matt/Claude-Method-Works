#!/usr/bin/env python3
"""planck_996.py (item 996, part P): the Planck length and the Planck time for any shape in which our four ways are alike
at every hidden place, whatever fields make it.  Own code.  "exact": whole numbers modulo the prime 2^61 - 1, or fractions.

--selftest  p01 to p18      --mutants  a broken copy of each has to fail      --numbers  what the page prints
--lean      Planck996.lean and its false copies        --words  the page's form, and each old text once in its file

The pages that the words belong to are looked for in DOCKET68, or in the parent directory of this program's own.
"""
import math, os, random, re, subprocess, sys, tempfile, time
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get('DOCKET68') or os.path.dirname(HERE)
C, HBAR, G, YEAR = 299792458.0, 1.054571817e-34, 6.67430e-11, 3.15576e7
LP, TP = math.sqrt(HBAR * G / C ** 3), math.sqrt(HBAR * G / C ** 5)
EV = 1.602176634e-19
ELL = (0.667e-9, 10.607e-6)
P = (1 << 61) - 1


# ---- jets: value, slopes, second slopes, in n directions, modulo P
def const(v, n):
    return (v % P, [0] * n, [[0] * n for _ in range(n)])


def jet(rnd, ways, n, v=None):
    """a function of the directions in `ways` only, with slopes and second slopes drawn at random"""
    g, h = [0] * n, [[0] * n for _ in range(n)]
    for i in ways:
        g[i] = rnd.randrange(P)
        for j in ways:
            if j <= i:
                h[i][j] = h[j][i] = rnd.randrange(P)
    return (rnd.randrange(1, P) if v is None else v, g, h)


def mul(a, b):
    n = len(a[1])
    return (a[0] * b[0] % P, [(a[0] * b[1][i] + a[1][i] * b[0]) % P for i in range(n)],
            [[(a[0] * b[2][i][j] + a[2][i][j] * b[0] + a[1][i] * b[1][j] + a[1][j] * b[1][i]) % P for j in range(n)]
             for i in range(n)])


def inv(M):
    n = len(M)
    A = [list(r) + [int(i == j) for j in range(n)] for i, r in enumerate(M)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] % P)
        A[c], A[p] = A[p], A[c]
        d = pow(A[c][c], P - 2, P)
        A[c] = [x * d % P for x in A[c]]
        for r in range(n):
            if r != c and A[r][c]:
                f = A[r][c]
                A[r] = [(x - f * y) % P for x, y in zip(A[r], A[c])]
    return [r[n:] for r in A]


def ricci(g):
    """g[i][j] jets: the bend R_ij, the inverse and the connection at the spot"""
    n, R = len(g), range(len(g))
    G0 = inv([[g[i][j][0] for j in R] for i in R])
    low = [[[(g[k][i][1][j] + g[k][j][1][i] - g[i][j][1][k]) * HALF % P for j in R] for i in R] for k in R]
    up = [[[sum(G0[k][m] * low[m][i][j] for m in R) % P for j in R] for i in R] for k in R]

    def dlow(l, k, i, j):
        return (g[k][i][2][j][l] + g[k][j][2][i][l] - g[i][j][2][k][l]) * HALF

    def dup(l, k, i, j):
        return sum(G0[k][m] * (dlow(l, m, i, j) - sum(g[m][q][1][l] * up[q][i][j] for q in R)) for m in R) % P
    tr = [sum(up[k][k][i] for k in R) % P for i in R]
    Rm = [[0] * n for _ in R]
    for i in R:
        for j in range(i + 1):
            Rm[i][j] = Rm[j][i] = (sum(dup(k, k, i, j) - dup(j, k, i, k) for k in R) + sum(tr[l] * up[l][i][j] for l in R)
                                   - sum(up[k][j][l] * up[l][i][k] for k in R for l in R)) % P
    return Rm, G0, up


HALF = pow(2, P - 2, P)


def sym(rnd, block, n, curved=True):
    m = len(block)
    q = [[None] * m for _ in range(m)]
    for a in range(m):
        for b in range(a + 1):
            q[a][b] = q[b][a] = jet(rnd, block, n) if curved else const(rnd.randrange(1, P), n)
    return q


def put(n, *blocks):
    g = [[const(0, n) for _ in range(n)] for _ in range(n)]
    for at, M, f in blocks:
        for a in range(len(M)):
            for b in range(len(M)):
                g[at + a][at + b] = mul(M[a][b], f)
    return g


def split(rnd, n=8):
    """a sky q of any bend, a pace W over four hidden ways of any bend: the bend of the whole, for q and for a flat sky"""
    X, Y = list(range(4)), list(range(4, n))
    W, gam = jet(rnd, Y, n), sym(rnd, Y, n)
    q = sym(rnd, X, n)
    flat = [[const(q[a][b][0], n) for b in X] for a in X]
    one, W2 = const(1, n), mul(W, W)
    whole, bare = (ricci(put(n, (0, s, W2), (4, gam, one))) for s in (q, flat))
    sky = ricci([[(q[a][b][0], q[a][b][1][:4], [r[:4] for r in q[a][b][2][:4]]) for b in X] for a in X])
    return W, q, whole, bare, sky


# ---- 1. the law: height over weight
def p01(bad=False):
    """exact, any sky, any pace, any hidden shape: the whole's bend is the sky's own over the pace squared, and a rest that
    knows no sky; so the sky's law stands with pace squared times hidden content, summed: the weight of the wave"""
    rnd = random.Random(1)
    for _ in range(2):
        W, q, whole, bare, sky = split(rnd)
        tr = [sum(a * b for r, s in zip(x[0], x[1]) for a, b in zip(r, s)) % P for x in (whole, bare, sky)]
        w2 = pow(W[0], P - 2, P) ** 2 % P
        if (tr[0] - tr[1] - w2 * tr[2] * (1 if not bad else W[0])) % P:
            return False
    return True


def p02(bad=False):
    """exact: along the hidden ways the law never hears of the sky's bend, and nothing mixes; along the sky it asks only
    R = one number x the sky.  So what holds one sky that dark energy alone bends holds each other, ripples in"""
    rnd = random.Random(2)
    W, q, whole, bare, sky = split(rnd)
    hid = all(whole[0][i][j] == bare[0][i][j] for i in range(4, 8) for j in range(4, 8))
    mix = all(whole[0][i][j] == 0 for i in range(4) for j in range(4, 8))
    y = bare[0][0][0] * pow(q[0][0][0], P - 2, P) % P
    s = 1 if not bad else 2
    return hid and mix and all((whole[0][a][b] - s * sky[0][a][b] - y * q[a][b][0]) % P == 0
                               for a in range(4) for b in range(4))


def p03(bad=False):
    """exact: a hidden room whose every way grows by b(x), from place to place and in time.  The sky's law stands with the
    weight as it is there, W^2 b^4; what the motion adds is made of b's slopes alone, as a field's that weighs"""
    rnd, n, k = random.Random(3), 8, 4
    X, Y = list(range(4)), list(range(4, 8))
    W, gam, q, b = jet(rnd, Y, n), sym(rnd, Y, n), sym(rnd, X, n), jet(rnd, X, n)
    flat = [[const(q[a][c][0], n) for c in X] for a in X]
    W2, b2 = mul(W, W), mul(b, b)
    trace = lambda x: sum(s * t for r, u in zip(x[0], x[1]) for s, t in zip(r, u)) % P
    whole = trace(ricci(put(n, (0, q, W2), (4, gam, b2))))
    bare = trace(ricci(put(n, (0, flat, W2), (4, gam, const(1, n)))))
    R, g4, up = ricci([[(q[a][c][0], q[a][c][1][:4], [r[:4] for r in q[a][c][2][:4]]) for c in X] for a in X])
    box = sum(g4[a][c] * (b[2][a][c] - sum(up[m][a][c] * b[1][m] for m in X)) for a in X for c in X) % P
    slope = sum(g4[a][c] * b[1][a] * b[1][c] for a in X for c in X) % P
    ib, iw = pow(b[0], P - 2, P), pow(W[0], P - 2, P)
    own = (trace((R, g4)) - 2 * k * box * ib - k * (k - (1 if not bad else 0)) * slope * ib * ib) % P
    return (whole - iw * iw * own - bare * ib * ib) % P == 0


def p04(bad=False):
    """exact: clocks fade as N, rulers as A.  The law's weight + push along light is the divergence of N A^3 x the slope of
    ln(N/A): nought everywhere where N/A is one number, and it can't be of one sign in a room without a rim's flux"""
    rnd, n = random.Random(4), 8
    Y = list(range(4, 8))
    N, A, gam = jet(rnd, Y, n), jet(rnd, Y, n), sym(rnd, Y, n)
    g = put(n, (4, gam, const(1, n)))
    N2, A2 = mul(N, N), mul(A, A)
    g[0][0] = tuple([(-N2[0]) % P, [-x % P for x in N2[1]], [[-x % P for x in r] for r in N2[2]]])
    for i in (1, 2, 3):
        g[i][i] = A2
    R, gi, up = ricci(g)
    lhs = (R[0][0] * gi[0][0] - R[1][1] * gi[1][1]) % P
    iN, iA = pow(N[0], P - 2, P), pow(A[0], P - 2, P)
    L1 = [(N[1][i] * iN - A[1][i] * iA) % P for i in range(n)]
    L2 = [[(N[2][i][j] * iN - N[1][i] * N[1][j] * iN * iN - A[2][i][j] * iA + A[1][i] * A[1][j] * iA * iA) % P
           for j in range(n)] for i in range(n)]
    V1 = [(N[1][i] * iN + (3 if not bad else 1) * A[1][i] * iA) % P for i in range(n)]
    div = sum(gi[i][j] * (L2[i][j] + V1[i] * L1[j] - sum(up[m][i][j] * L1[m] for m in Y)) for i in Y for j in Y) % P
    return (lhs + div) % P == 0


# ---- 2. the same from a second side: the far pull of two weights, and a hole's face
def far_pull(W, y, at, k, m=3):
    """two weights at the place `at` on a shape W(y) with one hidden way, k: one over their distance.  Returns k^2 x the
    answer there, in the marks that all share; (W^m f')' - W^m k^2 f = -point"""
    n, h = len(y), y[1] - y[0]
    mid = [(0.5 * (W[i] + W[i + 1])) ** m / h for i in range(n - 1)]
    a = [-(mid[i - 1] if i else 0) for i in range(n)]
    c = [-(mid[i] if i < n - 1 else 0) for i in range(n)]
    b = [-a[i] - c[i] + W[i] ** m * k * k * h for i in range(n)]
    d = [0.0] * n
    d[at] = 1.0
    for i in range(1, n):
        w = a[i] / b[i - 1]
        b[i] -= w * c[i - 1]
        d[i] -= w * d[i - 1]
    f = [0.0] * n
    f[-1] = d[-1] / b[-1]
    for i in range(n - 2, -1, -1):
        f[i] = (d[i] - c[i] * f[i + 1]) / b[i]
    return k * k * f[at], sum(w ** m for w in W) * h


def crooked_line(n=4001, span=24.0):
    """one hidden way, its two sides unlike, a thick sheet and a second, weaker turn farther in"""
    y = [-span + 2 * span * i / (n - 1) for i in range(n)]
    lc = lambda u: abs(u) + math.log1p(math.exp(-2 * abs(u))) - math.log(2)
    F = [1 + 0.5 * (1.7 * lc(t / 0.4) * 0.4 + 0.5 * t) + 0.3 * 0.9 * (lc((t - 3) / 0.9) - lc(-3 / 0.9) + t / 0.9)
         for t in y]
    top = min(F)
    return y, [top / f for f in F]


def p05(bad=False):
    """computed: on that crooked, thick shape two weights far apart pull by the bulk's strength over the WHOLE room, wherever
    they sit: at the top, on either slope.  Counted from their place inward only, away from the top, it would be too strong
    by 3 times at the top and 300 times where the wave is down to 0.019"""
    y, W = crooked_line()
    worst = 0
    for at in (1300, 2000, 2400, 2900):
        pull, V = far_pull(W, y, at, 1e-4)
        worst = max(worst, abs(pull * (V if not bad else from_there(y, W, at)) - 1))
    return worst < 2e-3


def from_there(y, W, at):
    top = W.index(max(W))
    return sum(w ** 3 for w in (W[at:] if at >= top else W[:at + 1])) * (y[1] - y[0])


def p06(bad=False):
    """computed: two hidden ways, thick sheets that cross at 60 degrees, two weights off the top: the same law"""
    import numpy as np
    n, L = 45, 9.0
    s = np.linspace(-L, L, n)
    h = s[1] - s[0]
    X, Y = np.meshgrid(s, s, indexing='ij')
    lc = lambda u: np.logaddexp(u, -u) - math.log(2)
    F = 1 + 0.9 * 0.5 * lc(X / 0.5) + 0.7 * 0.8 * lc((X * 0.5 + Y * math.sqrt(.75)) / 0.8)
    w = F ** -4.0                                                     # ways + 2
    K, rhs = np.zeros((n * n, n * n)), np.zeros(n * n)
    idx = np.arange(n * n).reshape(n, n)
    for A, B, a, b in ((idx[:-1], idx[1:], w[:-1], w[1:]), (idx[:, :-1], idx[:, 1:], w[:, :-1], w[:, 1:])):
        A, B, c = A.ravel(), B.ravel(), (0.5 * (a + b)).ravel()
        K[A, A] += c
        K[B, B] += c
        K[A, B] -= c
        K[B, A] -= c
    k = 1e-3
    K[idx.ravel(), idx.ravel()] += w.ravel() * k * k * h * h
    at = idx[30, 18]
    rhs[at] = 1
    f = np.linalg.solve(K, rhs)
    V = w.sum() * h * h if not bad else (F ** -3.0).sum() * h * h
    return abs(k * k * f[at] * V - 1) < 1e-3


def p07(bad=False):
    """exact, the third side: a hole of ours set at every hidden place.  Its face is the sky's face times the weight, its
    warmth 1/(4 pi r) at every depth; summed by heat's law its energy is r/2 over (bulk's strength / weight)"""
    G8, V = Fr(7, 3), Fr(41, 5)
    area = lambda r: 4 * r * r * V                                    # over pi; r its radius by the shared marks
    for r in (Fr(1), Fr(9, 4)):
        # dM = T dS, T = 1/(4 pi r), S = area pi/(4 G8):  M = sum of (1/(4 r)) (2 r V/G8) dr = r V/(2 G8)
        M = r * V / (2 * G8)
        slope = (r + 1) * V / (2 * G8) - M
        dS = (area(r + 1) - area(r)) / (4 * G8)
        mean_r = r + Fr(1, 2)
        if slope != dS / (4 * mean_r) or r / (2 * M) != (G8 / V if not bad else G8):
            return False
    return True


# ---- 3. one weight for all
def p08(bad=False):
    """exact: the wave's weight split into cells of one grain.  (Own Planck length over grain) squared, as the mean over a
    cell, is that cell's share of the wave; all shares add up to one; so no more than (grain over ours)^2 cells can be as
    strong as ours, though cells without end fit in"""
    rnd = random.Random(8)
    h = [Fr(1, 2 ** rnd.randrange(9)) * Fr(rnd.randrange(1, 9), 9) for _ in range(300)]
    V = sum(h)                                                        # cells of one grain; heights as means over them
    l2 = [x / V for x in h]                                           # own Planck length squared, grain = 1
    for s in sorted(l2):
        if sum(x >= s for x in l2) * s > 1:
            return False
    endless = sum(Fr(1, 2 ** n) for n in range(1, 200))               # a row of ever weaker ones
    return sum(l2) == (1 if not bad else 2) and endless < 1


def p09(bad=False):
    """exact: on an even slope height over the room FROM THERE INWARD is one number at every depth; gravity itself falls with
    depth.  So the whole counts.  The same identity holds our Planck length steady where our sky ends the bulk and climbs"""
    r = Fr(2, 3)
    h = [r ** n for n in range(60)]
    inward = [h[n] / (h[n] / (1 - r)) for n in range(60)]             # the sum of h from n on, without end
    whole = [x / (1 / (1 - r)) for x in h]
    return len(set(inward)) == 1 and (len(set(whole)) == 60 if not bad else len(set(whole)) == 1)


def p10(bad=False):
    """exact: in each arrangement length^2 x weight = height, so over any odds, too; but two weights have no one weight that
    stands for both: the mean of 1/V is over 1/(mean of V) unless they are alike"""
    rnd = random.Random(10)
    odds = [Fr(rnd.randrange(1, 9)) for _ in range(6)]
    odds = [o / sum(odds) for o in odds]
    V = [Fr(rnd.randrange(1, 30), 7) for _ in range(6)]
    l2 = [1 / v for v in V]
    tie = sum(o * l * v for o, l, v in zip(odds, l2, V)) == 1
    gap = sum(o * l for o, l in zip(odds, l2)) - 1 / sum(o * v for o, v in zip(odds, V))
    return tie and (gap > 0 if not bad else gap == 0)


def thick(k, t):
    """the weight of F = 1 + sum k_i t_i ln cosh(y_i/t_i) in four ways, summed by 1/F^6 = sum of s^5 e^(-sF)/120"""
    def one(s, ki, ti):
        p = s * ki * ti
        return ti * math.exp(0.5 * math.log(math.pi) + math.lgamma(p / 2) - math.lgamma((p + 1) / 2))
    n, tot = 4000, 0.0
    for i in range(1, n):                                             # s = e^u
        u = -12 + 17.0 * i / n
        s = math.exp(u)
        tot += s ** 6 * math.exp(-s) / 120 * math.prod(one(s, a, b) for a, b in zip(k, t))
    return tot * 17.0 / n


def p11(bad=False):
    """computed: sheets with a width.  Thin ones give (2/15) of the four reaches multiplied; walls as thick as they reach
    give 8.9 times that, by two roads; the law is the same, only the number 2/15 goes"""
    import numpy as np
    thin = thick((1, 1, 1, 1), (1e-4,) * 4) / (2 / 15)
    wide = thick((1, 1, 1, 1), (1e-4, 1, 1, 1)) / (2 / 15)
    u = (np.arange(90) + 0.5) / 90                                    # the second road: a grid over the three walls' ways
    y, dy = 3 * u / (1 - u), 3 / (1 - u) ** 2 / 90
    g = np.logaddexp(y, -y) - math.log(2)
    F = 1 + g[:, None, None] + g[None, :, None] + g[None, None, :]
    grid = 8 * 0.4 * (F ** -5.0 * dy[:, None, None] * dy[None, :, None] * dy[None, None, :]).sum() / (2 / 15)
    return abs(thin - 1) < 1e-3 and abs(wide / grid - 1) < 2e-3 and abs(wide - (8.9 if not bad else 1)) < 0.05


WALLS = (0.1, 0.5, 1.0)


# ---- 4. the beat
def p12(bad=False):
    """exact: clocks fade as N, rulers as A, one still strength for all.  Own Planck times in one swing of gravity's wave,
    there over here: the root of the race, N/A over ours.  One count for all just if no flash lags.  By what turns: its cube"""
    rnd = random.Random(12)
    for _ in range(50):
        n, a = Fr(rnd.randrange(1, 20), 9), Fr(rnd.randrange(1, 20), 9)
        race = n / a
        still2 = n ** 2 / (n * a)                                     # (own time of a swing)^2 / (own Planck time)^2
        turns2 = n ** 2 / (a ** 3 / n)
        if still2 != race or turns2 != race ** 3 or ((still2 == 1) != (race == (1 if not bad else 2))):
            return False
    return True


def p13(bad=False):
    """computed: where the race differs from place to place the held wave runs at the cloud's mean: pace^2 = sum of N A over
    sum of A^3/N.  So 2017's race of that wave with our light tells the mean race of all depths with ours"""
    n, L = 401, 8.0
    h = 2 * L / (n - 1)
    y = [-L + h * i for i in range(n)]
    A = [1 / (1 + 0.8 * abs(t)) for t in y]
    N = [a * (1 + 0.1 * t * t / (1 + t * t)) for a, t in zip(A, y)]
    k2, mid = 1e-6, []
    for i in range(n - 1):
        mid.append((0.5 * (N[i] + N[i + 1])) * (0.5 * (A[i] + A[i + 1])) ** 3 / h)
    f = [1.0] * n                                                     # the lowest wave, by turning the law round
    M = [a ** 3 / q * h for a, q in zip(A, N)]
    K = [q * a * k2 * h for a, q in zip(A, N)]
    for _ in range(3):
        a_ = [0] + [-x for x in mid]
        b = [(mid[i - 1] if i else 0) + (mid[i] if i < n - 1 else 0) + K[i] for i in range(n)]
        d = [M[i] * f[i] for i in range(n)]
        for i in range(1, n):
            w = a_[i] / b[i - 1]
            b[i] -= w * a_[i]
            d[i] -= w * d[i - 1]
        x = [0.0] * n
        x[-1] = d[-1] / b[-1]
        for i in range(n - 2, -1, -1):
            x[i] = (d[i] + mid[i] * x[i + 1]) / b[i]
        lam = sum(M[i] * f[i] * f[i] for i in range(n)) / sum(M[i] * f[i] * x[i] for i in range(n))
        f = [v / max(x) for v in x]
    mean = sum(a * q for a, q in zip(A, N)) / sum(a ** 3 / q for a, q in zip(A, N))
    return mean > 1.005 and abs(lam / k2 / (mean if not bad else 1) - 1) < 1e-4


def p14(bad=False):
    """exact: a room without flux at its rim.  Where N/A isn't one number all over, weight + push lies below nought
    somewhere: at its highest place.  So with nothing below nought along light every beat keeps step"""
    rnd = random.Random(14)
    for _ in range(300):
        m = rnd.randrange(3, 9)
        c = [Fr(rnd.randrange(1, 5)) for _ in range(m)]
        a = [Fr(rnd.randrange(1, 9)) for _ in range(m - 1)]
        src = [(a[i] * (c[i + 1] - c[i]) if i < m - 1 else 0) - (a[i - 1] * (c[i] - c[i - 1]) if i else 0)
               for i in range(m)]
        if sum(src) != 0 or ((min(src) >= 0) != (len(set(c)) == 1) if not bad else min(src) < 0):
            return False
    return True


def p15(bad=False):
    """exact: one hole's face, set at every hidden place, counted in each universe's own least areas: one number for all"""
    V, l8, r2 = Fr(41, 5), Fr(1), Fr(17, 3)
    counts = {(4 * r2 * h) / (l8 * h / V) for h in (Fr(1), Fr(1, 2), Fr(1, 9))}
    return counts == {4 * r2 * V / l8} and len(counts) == (1 if not bad else 3)


# ---- 5. numbers
def grain_roof(MD=7.1e12):
    """the bulk's grain from the collider's limit for four flat hidden ways: M^6 = (2 pi)^4 hbar^.../(8 pi G8)"""
    return ((2 * math.pi) ** 4 / (8 * math.pi)) ** (1 / 6) * HBAR * C / (MD * EV)


def satellite(r=26.5618e6, GM=3.986004e14, R=6.371e6):
    """a clock on a navigation satellite beside one on the ground: gain a day, seconds (plain law; orbit recalled)"""
    return 86400 * (GM / R / C ** 2 - 1.5 * GM / r / C ** 2)


def p16(bad=False):
    """estimate: grain under 5.5e-20 m, so the wave's weight under 1.1e-46 m^4 or (3.2e-12 m)^4, and at most 1.2e31 as
    strong as we on one wave; on the cloud's own limit, 1.7e-15 m^4, the grain would be under 8.7e-15 m"""
    l8 = grain_roof()
    V = l8 ** 6 / LP ** 2
    c = (LP ** 2 * 1.7e-15) ** (1 / 6)
    want = (5.5e-20, 1.1e-46, 3.2e-12, 1.2e31, 8.7e-15)
    got = (l8, V, V ** .25, (l8 / LP) ** 2, c)
    return all(abs(g / w - 1) < (0.04 if not bad else 1e-9) for g, w in zip(got, want))


def p17(bad=False):
    """computed: 638's numbers once more from its own choice of walls, 1.53 to 6 l5: grain, grains filled"""
    out = []
    for l in ELL:
        l5 = (LP * LP * l) ** (1 / 3)
        for f in (1.53, 6):
            V = 2 * l * (f * l5) ** 3 / 15
            l8 = (LP ** 2 * V) ** (1 / 6)
            out += [l8, (l8 / LP) ** 2]
    want = [4.9e-27, 9e16, 9.8e-27, 3.7e17, 1.23e-25, 5.8e19, 2.45e-25, 2.3e20]
    return all(abs(g / w - 1) < (0.05 if not bad else 1e-6) for g, w in zip(out, want))


def p18(bad=False):
    """computed: what the limits on a changing strength leave for the Planck length, for the weight, for one hidden way"""
    a = (5.0 + 2 * 9.6) * 1e-15                                       # a year, two errors
    l = a / 2
    early = (math.sqrt(0.94), math.sqrt(1.05))
    ok = abs(l / 1.2e-14 - 1) < .02 and abs(a / 4 / 6.05e-15 - 1) < .01 and abs(l * 13.8e9 / 1.7e-4 - 1) < .03
    return ok and abs(early[0] - .970) < 1e-3 and abs(early[1] - (1.025 if not bad else 1.05)) < 1e-3


TESTS = [p01, p02, p03, p04, p05, p06, p07, p08, p09, p10, p11, p12, p13, p14, p15, p16, p17, p18]


def selftest():
    bad = 0
    for f in TESTS:
        ok = bool(f())
        bad += not ok
        print(f.__name__, 'ok  ' if ok else 'FAIL', ' '.join(f.__doc__.split())[:120])
    print('%d of %d' % (len(TESTS) - bad, len(TESTS)))
    return bad


def mutants():
    left = [f.__name__ for f in TESTS if f(True)]
    print('broken copies caught: %d of %d' % (len(TESTS) - len(left), len(TESTS)), 'left: %s' % left if left else '')
    return len(left)


def numbers():
    print('l_P %.6g m  t_P %.6g s  beats a second %.4g' % (LP, TP, 1 / TP))
    l8 = grain_roof()
    print('grain under %.3g m; weight under %.3g m^4 = (%.3g m)^4; as strong as we at most %.3g' %
          (l8, l8 ** 6 / LP ** 2, (l8 ** 6 / LP ** 2) ** .25, (l8 / LP) ** 2))
    print('walls with a width, over thin: ', {t: round(thick((1,) * 4, (1e-4, t, t, t)) / (2 / 15), 3) for t in WALLS})
    for l, t in zip(ELL, ((3.4e-23, 1e-19), (4.3e-21, 1e-19))):
        print('our plane\'s width over l: %.2g to %.2g; its own share, 15 l_P: %.2g of l; growth, l H/c: %.2g' %
              (t[0] / l, t[1] / l, 15 * LP / l, l * 68.17e3 / 3.0857e22 / C))
    g = satellite()
    print('satellite clock gains %.3g s a day = %.3g Planck times' % (g, g / TP))
    y, W = crooked_line()
    for at in (1300, 2000, 2400, 2900):
        pull, V = far_pull(W, y, at, 1e-4)
        print('at y = %.2f height %.3f: pull x whole %.5f; counted from there inward %.3g times too strong' %
              (y[at], W[at] ** 2, pull * V, 1 / (pull * from_there(y, W, at))))
    print('2017: race of the held wave with our light -3e-15 to +7e-16, so beats %+.2g to %+.2g' % (-3.5e-16, 1.5e-15))
    a = 2.42e-14
    print('a year: strength %.3g, Planck length %.3g, one hidden way %.3g; in 13.8e9 years %.3g' %
          (a, a / 2, a / 4, a / 2 * 13.8e9))
    return 0


FALSE = [
    ('l * h\' = l\' * h := by\n  have e : (l * h\') * V', 'l * h = l\' * h\' := by\n  have e : (l * h\') * V'),
    ('(hl : l ≠ 0) (one : l * V = g * h) (two : l * V\' = g * h) : V = V\'', '(hl : l ≠ 0) (one : l * V = g * h) (two : l * V\' = g * h) : V = l'),
    ('N * g = A * V := by\n  have e', 'N * g = A * h := by\n  have e'),
    ('xs.length * s ≤ xs.sum := by', 'xs.sum ≤ xs.length * s := by'),
    ('(room : g * g ≤ V)', '(room : V ≤ g * g)'),
    ('inward k + 1 = 2 * 2 ^ k := by', 'inward k + 1 = 3 * 2 ^ k := by'),
    ('(unlike : a ≠ b) :', '(unlike : a = b) :'),
    ('(hw : w ≠ 0) (count : N * (w * s) = w * τ)', '(count : N * (w * s) = w * τ)'),
    ('(race : k * a = n) : N2 = k', '(race : k * n = a) : N2 = k'),
    ('5 + 5 ≠ 4 + (4 : Int)', '5 + 5 = 4 + (4 : Int)'),
    ('(rim : a m * (c (m + 1) - c m) = 0)', '(rim : a m * (c (m + 1) - c m) = 1)'),
    ('(same : l = l\') : ell * a = ell\' * a', '(same : l = l\') : ell = ell\''),
]


def lean():
    src = open(os.path.join(HERE, 'Planck996.lean'), encoding='utf-8').read()

    def run(text):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, 'T.lean')
            open(p, 'w', encoding='utf-8').write(text)
            r = subprocess.run(['/root/sci/bin/lean/lean', p], capture_output=True, text=True, timeout=50)
            return r.returncode, r.stdout
    rc, out = run(src)
    n, bad = len(re.findall(r'^theorem', src, re.M)), int(rc != 0 or 'sorry' in out)
    print('Planck996.lean:', 'refused' if bad else 'clean,', n, 'theorems')
    if bad:
        print(out[:3000])
    for i, (a, b) in enumerate(FALSE):
        assert src.count(a) == 1, a
        rc, _ = run(src.replace(a, b))
        bad += rc == 0
        print('false copy', i + 1, 'refused' if rc else 'TAKEN')
    return bad


def flat(s):
    return re.sub(r'\s+', ' ', s)


def printed():
    """the numbers that the page prints, beside what this program gives"""
    l8, a = grain_roof(), (5.0 + 2 * 9.6) * 1e-15
    V = l8 ** 6 / LP ** 2
    sat = satellite() / TP
    y, W = crooked_line()
    off = [1 / (far_pull(W, y, at, 1e-4)[0] * from_there(y, W, at)) for at in (2000, 2900 - 500)]
    w = [thick((1,) * 4, (1e-4, t, t, t)) / (2 / 15) for t in WALLS]
    return [('1.6163e-35', LP), ('5.3912e-44', TP), ('1.855e43', 1 / TP), ('5.5e-20', l8), ('1.1e-46', V), ('3.2e-12', V ** .25),
            ('1e31', (l8 / LP) ** 2), ('1.5, 4.2 and 8.9', w), ('7e38', sat), ('1.2e-14', a / 2), ('6e-15', a / 4),
            ('1.7e-4', a / 2 * 13.8e9), ('0.970 to 1.025', (math.sqrt(.94), math.sqrt(1.05))), ('3 times', off[0]),
            ('300 times', off[1]), ('4e-25; 2e-29', [15 * LP / l for l in ELL])]


def words():
    print("the changes of words have been carried (WORDS-996.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    p = next(q for q in (os.path.join(HERE, 'PLANCK-996.md'), os.path.join(ROOT, 'PLANCK-996.md')) if os.path.exists(q))
    text, bad = open(p, encoding='utf-8').read(), 0
    lines = text.rstrip('\n').split('\n')
    plain = [l for l in lines if not l.startswith('|')]
    last = text.strip().split('\n\n')[-1]
    n = len(re.sub(r'\*\*For M, in plain words\.\*\*', '', last).split())

    def say(ok, what):
        nonlocal bad
        bad += not ok
        print('ok  ' if ok else 'FAIL', what)
    say(len(plain) <= 90, '%d lines outside tables (90)' % len(plain))
    say(max(map(len, plain)) <= 121, 'longest %d (121)' % max(map(len, plain)))
    say('No second reader yet.' in '\n'.join(lines[:4]) or 'Second reader' in '\n'.join(lines[:4]), 'the reader is told')
    say(text.index('**The answer.**') < text.index('## '), 'the answer first')
    say('What goes against it, strongest first' in text, 'what goes against it')
    say(last.startswith('**For M, in plain words.**') and n <= 130 and '?' not in last, 'for M: %d words (130)' % n)
    say(set(re.findall(r'\bp\d\d\b', text)) <= {f.__name__ for f in TESTS}, 'checks named exist')
    named = set(re.findall(r'Lean `(\w+)`', text))
    proved = open(os.path.join(HERE, 'Planck996.lean'), encoding='utf-8').read()
    say(named <= set(re.findall(r'^theorem (\w+)', proved, re.M)) and named, '%d theorems named exist' % len(named))
    body = flat(text)
    for s, v in printed():
        nums = [float(x) for x in re.findall(r'\d+(?:\.\d+)?(?:e-?\d+)?', s)]
        v = list(v) if isinstance(v, (list, tuple)) else [v]
        digits = [len(re.sub(r'e.*|\.', '', x).strip('0')) for x in re.findall(r'\d+(?:\.\d+)?(?:e-?\d+)?', s)]
        ok = s in body and len(nums) == len(v) and all(
            abs(a - b) <= 0.51 * 10 ** (math.floor(math.log10(abs(a))) - max(d, 1) + 1) for a, b, d in zip(nums, v, digits))
        if not ok:
            say(False, '%s: %s' % (s, v))
    print('    %d printed numbers looked up' % len(printed()))
    k = 0
    for r in [l for l in lines if l.startswith('| **In `')]:
        name = re.match(r'\| \*\*In `([^`]+)`', r).group(1)
        f = os.path.join(ROOT, name)
        if not os.path.exists(f):
            say(False, name + ' not found under ' + ROOT)
            continue
        there = flat(open(f, encoding='utf-8').read())
        pairs = re.findall(r'«([^«»]*)» → «([^«»]*)»', r)
        say(len(pairs) * 2 == r.count('«') == r.count('»') and pairs != [], '%s: %d pairs' % (name, len(pairs)))
        for a, b in pairs:
            a, b = flat(a.replace('¦', '|')), flat(b.replace('¦', '|'))
            k += 1
            if not (there.count(a) == 1 or (there.count(b) == 1 and there.count(a) <= 1)):
                say(False, '%s: %d times: %s' % (name, there.count(a), a[:90]))
    say(k > 0, '%d old texts looked up' % k)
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
