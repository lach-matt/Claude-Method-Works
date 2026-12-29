#!/usr/bin/env python3
"""CHECK-THREE-950 (items 950, 959, 961): second reader of THREE-950, own code.
Units: 8 pi G8 = 1 in a law; a wall's reach a = 1 in a shape; X: that reach in grains (l8, G8 = l8^6).
Law A: Om(u) = C + sum [q u + b2(u)], b2'' = b > 0, u = K y, fields' weight 6 b/Om, height sum K^2 (3 Om b - 21 (q +
b1)^2).
Law B: f^2 u' = 6 S'(u), height 18 S'^2/f^2 - 21 S^2, S' = k root(cos^2 u + e^2).
exact: k01, k02, k03 (tried), k05, k07, k08 (rational), k11, k14's law; computed: the rest.
READ in the record: 1.53 to 6 l5, 176 bits at 2.91 l5; 0.107 of 7.45 kinds; discs 0.10 to 0.26; pairs
(CHECK-NEXT-948, 2).
Every sum on the bulk takes one arrangement, held fixed for the sum.
Run: --selftest | --mutants | --words | --lean [FILE] | --lint PAGE | --quotes PAGE"""
import itertools
import math
import os
import re
import subprocess
import sys
import tempfile
import time
from fractions import Fraction as F

sys.dont_write_bytecode = True
import mpmath as mp
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq, linprog

HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
D68 = os.path.dirname(HERE[:-1]) + "/"
LP2, ELL, C8 = 1.616255e-35 ** 2, (0.667e-9, 10.607e-6), 7.5 ** (-1 / 3)      # a = C8 X^2 l5, l8 = C8 X l5
near = lambda a, b, tol: abs(a - b) <= tol * abs(b)


def k01(bad=False):
    """the bend squared: 4 x the squares of all plane bends.  Even bulk, three walls: 28 pairs at 3/X^2: 1008/X^4; the
    middle of three thick walls 108/(d^2 X^4); the room beyond place (k1, k2, k3): 112 (sum (2k+1)^2)^2/X^4"""
    pairs = list(itertools.combinations(range(8), 2))
    even = 4 * sum(9 for _ in pairs[: 27 if bad else 28])
    w = [0, 0, 0, 0, 0, 1, 1, 1]                             # second slope of Om across a wall, in 1/d
    mid = 4 * sum((w[i] + w[j]) ** 2 for i, j in pairs)
    room = lambda k: 4 * len(pairs) * sum((2 * abs(n) + 1) ** 2 for n in k) ** 2
    X = {k: room(k) ** .25 for k in ((0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 1, 1), (2, 0, 0))}
    return even == 1008 and mid == 108 and near(X[1, 1, 1], 16.90, .001) and near(X[1, 0, 0], 10.79, .001), \
        dict(even=even, mid=mid, X=X)


def k02(bad=False):
    """"under 1" is a choice: five fair marks give five least reaches.  The record's 1.53 l5 is one of them, bend
    length =
    one grain.  By counting loops gravity's own trembling is 2e-4 of its law at that reach"""
    m = dict(one_plane=3 ** .5, next_over_first=(1008 / 168) ** .5, ricci=21 ** .5, squared=1008 ** .25,
        scalar=168 ** .5)
    rec = [(d / C8) ** .5 for d in (1.53, 6)]
    loop = lambda X: 8 * math.pi * (3 ** .5 / X) ** 6 / ((4 * math.pi) ** (4 if not bad else 2) * math.gamma(4))
    lp = [loop(x) for x in rec]
    return near(rec[0], m["one_plane"], .002) and near(1008 / rec[0] ** 4, 112, .01) and near(1008 / rec[1] ** 4, 7.3,
        .01) \
        and lp[0] < 3e-4 and max(m.values()) / min(m.values()) > 7, dict(marks=m, record=rec, loops=lp)


def _law(K, q, C, al, be, kind, bad=False):
    """b: 'turns' al + be cos 2u, once a turn; 'lone' al sech^2 u, one bump and no more"""
    if kind == "turns":
        b = lambda x, i: al[i] + be[i] * mp.cos(2 * x)
        b1 = lambda x, i: al[i] * x + be[i] * mp.sin(2 * x) / 2
        b2 = lambda x, i: al[i] * x * x / 2 - be[i] * mp.cos(2 * x) / 4
    else:
        b = lambda x, i: al[i] / mp.cosh(x) ** 2
        b1 = lambda x, i: al[i] * mp.tanh(x)
        b2 = lambda x, i: al[i] * mp.log(mp.cosh(x))
    n = 21 if not bad else 20
    Om = lambda u: C + sum(q[i] * u[i] + b2(u[i], i) for i in range(4))
    H = lambda u, i: 6 * b(u[i], i) / Om(u)
    V = lambda u: sum(K[i] ** 2 * (3 * Om(u) * b(u[i], i) - n * (q[i] + b1(u[i], i)) ** 2) for i in range(4))
    return Om, H, V


def _ricci(g, x, h):
    n = len(x)
    shift = lambda k, p, s: [q + s if i == k else q for i, q in enumerate(p)]

    def gam(p):
        g0 = g(p)
        d = [[(a - b) / (2 * h) for a, b in zip(g(shift(k, p, h)), g(shift(k, p, -h)))] for k in range(n)]
        G = [[[mp.mpf(0)] * n for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for k in range(n):
                G[i][i][k] += d[k][i] / (2 * g0[i])
                G[i][k][i] += d[k][i] / (2 * g0[i])
                G[i][k][k] -= d[i][k] / (2 * g0[i])
        return G
    G, dG = gam(x), []
    for k in range(n):
        a, b = gam(shift(k, x, h)), gam(shift(k, x, -h))
        dG.append([[[(a[i][j][l] - b[i][j][l]) / (2 * h) for l in range(n)] for j in range(n)] for i in range(n)])
    r = range(n)
    return [[sum(dG[i][i][j][k] - dG[k][i][j][i] + sum(G[i][i][l] * G[l][j][k] - G[i][k][l] * G[l][j][i] for l in r)
                 for i in r) for k in r] for j in r]


def k03(bad=False):
    """law A by another road than the page's: Christoffel symbols at 60 digits, all 36 parts and the four field
    equations,
    unlike reaches.  And its rival: the same form with one bump to a field.  Just as exact, 638's shape far off, and no
    second place anywhere.  So neither rows nor like walls follow from the shape"""
    import random
    mp.mp.dps, rnd, worst = 60, random.Random(5), {}
    m = lambda a, b: [mp.mpf(rnd.uniform(a, b)) for _ in range(4)]
    for kind in ("turns", "lone"):
        K, q, al, be, C = m(.3, 2), m(-.4, .4), m(.6, 1), m(-.5, .5), mp.mpf(rnd.uniform(5, 9))
        Om, H, V = _law(K, q, C, al, be, kind, bad)
        h, x, eta = mp.mpf(10) ** -14, [mp.mpf(rnd.uniform(-1.2, 1.2)) for _ in range(8)], [-1] + [1] * 7
        U = lambda x: [K[i] * x[4 + i] for i in range(4)]
        g = lambda x: [e / Om(U(x)) ** 2 for e in eta]
        R, u, g0 = _ricci(g, x, h), U(x), g(x)
        off = max(abs(R[i][j] - ((g0[i] * V(u) / 3 + (H(u, i - 4) * K[i - 4] ** 2 if i > 3 else 0)) if i == j else 0))
                  for i in range(8) for j in range(8))
        put = lambda i, v: [v if j == i else u[j] for j in range(4)]
        for i in range(4):
            fl = lambda s: Om(put(i, u[i] + K[i] * s)) ** -6 * H(put(i, u[i] + K[i] * s), i) * K[i]
            P, M = put(i, u[i] + h), put(i, u[i] - h)
            rhs = sum((H(P, j) - H(M,
                j)) * K[j] ** 2 for j in range(4)) / (2 * h) * Om(u) ** 2 / 2 + (V(P) - V(M)) / (2 * h)
            off = max(off, abs((fl(h) - fl(-h)) / (2 * h) - Om(u) ** -8 * rhs))
        worst[kind] = float(off)
    # 1 + d ln cosh(w/d), d = .01
    lone = [1 + w + .01 * math.log((1 + math.exp(-2 * w / .01)) / 2) for w in (1, 5, 50)]
    return max(worst.values()) < 1e-20 and all(near(a, 1 + w, .01) for a, w in zip(lone, (1, 5, 50))), worst


def k04(bad=False):
    """in law A a way along a wall has an end: like turns at like steps make Om grow as the square, so the way's length,
    the sum of dy/Om, is finite, and the bend there has no limit: against 959.  In law B it goes on for ever"""
    out = {}
    for R in (.2, .15):
        s, L = R ** -.5 - 1, 0.
        for n in range(200000):
            c = 2 * n + 1 if not bad else 1
            lo = 1 + n * n * s if not bad else 1 + n * s
            L += math.log(1 + c * s / lo) / c
        out[R] = L
    # the same with a smooth bump, the page's b = 2 (1 + 0.8 cos 2u)/pi: half slope 1 at a turn's half
    om = lambda u, C: C + 2 / math.pi * (u * u / 2 - .8 * (math.cos(2 * u) - 1) / 4)
    C = brentq(lambda C: (C / om(math.pi, C)) ** 2 - .15, .1, 50)
    smooth = sum(quad(om_inv, a, b, args=(om, C), limit=200)[0] for a, b in ((0, 3), (3, 30), (30, 3000), (3000, 3e6)))
    turnB = [n * math.log(1 / .15) / 2 for n in (1, 10, 1000)]
    return near(out[.15], 1.767, .002) and near(out[.2], 1.595, .002) and near(smooth, 1.76, .15) and turnB[2] > 900, \
        dict(A=out, A_smooth=smooth, B=turnB)


def om_inv(u, om, C):
    return 1 / om(u, C)


def k05(bad=False):
    """law A's row isn't R^(n^2): the n-th place has 1/(1 + n^2 s)^2, and s hangs on the kept number C, so how far
    and how
    strong the next place is are states there.  Law B's is R^(n^2)"""
    s = .15 ** -.5 - 1
    A = [1 / (1 + n * n * s) ** 2 for n in (1, 2, 3)]
    B = [.15 ** (n * n if not bad else 2 * n - 1) for n in (1, 2, 3)]
    C = {c: (c / (c + math.pi)) ** 2 for c in (1., 2., 5.)}          # b's sum a turn 2, a turn pi: Om rises by pi
    return near(A[1], .0186, .01) and near(B[1], 5.06e-4, .01) and near(B[2], 3.8e-8, .02) and C[1.] < C[2.] < C[5.], \
        dict(A=A, B=B, R_by_C=C)


def k06(bad=False):
    """law B along a line, by its second-order equations: start in our wall's middle with the first-order speed only; the
    next turn comes with R = (e/4)^(4d), and the rooms bend as 1, 3, 5"""
    e, d = .0262, .0942
    I = quad(lambda u: math.sqrt(math.cos(u) ** 2 + e * e), 0, math.pi / 2)[0]
    k, f2 = 1 / I, 6 * d
    f2 *= k
    Sp = lambda u: k * math.sqrt(math.cos(u) ** 2 + e * e)
    Spp = lambda u: -k * math.cos(u) * math.sin(u) / math.sqrt(math.cos(u) ** 2 + e * e)

    def rhs(r, y):                                           # u, u', ln Om, its slope S
        u, p, L, S = y
        dv = 36 * Sp(u) * Spp(u) / f2 - 42 * S * Sp(u)
        return [p, 7 * S * p + dv / f2, S, f2 * p * p / (6 if not bad else 7)]
    hit = lambda r, y: y[0] - 2 * math.pi
    hit.terminal = True
    r = solve_ivp(rhs, (0, 9), [0, 6 * Sp(0) / f2, 0, 0], events=hit, method="DOP853", rtol=3e-14, atol=1e-16,
                  dense_output=True, max_step=.005)
    t = [brentq(lambda x: r.sol(x)[0] - n * math.pi / 2, 0, r.t[-1]) for n in (1, 2, 3)] + [r.t[-1]]
    R = [math.exp(-2 * r.sol(x)[2]) for x in (t[1], t[3])]
    S = [r.sol(x)[3] for x in (t[0], t[2])]
    return near(R[0], .15, .02) and near(R[0], (e / 4) ** (4 * d), .03) and near(R[1], R[0] ** 4, .03) and \
        near(S[0], 1, .01) and near(S[1], 3, .01), dict(R=R, bends=S)


def k07(bad=False):
    """a place along each of the three walls makes a corner beyond which the bulk bends 3, 3, 3: that asks 16.9 grains,
    not 11.  And no reach is enough for a row without end: the n-th room bends as 2n + 1"""
    good = lambda X: sum(112 * sum((2 * abs(i) + 1) ** 2 for i in k) ** 2 <= X ** 4
                         for k in itertools.product(range(-9, 10), repeat=3))
    line = lambda n: (112 * ((2 * n + 1) ** 2 + 2) ** 2) ** .25
    n = {X: good(X) for X in (11, 12, 16.8, 17, 17.8, 20.5)}
    corner = (112 * (27 if not bad else 11) ** 2) ** .25
    return n[11] == 7 and n[16.8] == 19 and n[17.8] == 33 and near(corner, 16.9, .001) and line(50) > 200, \
        dict(places=n, corner=corner, line=[line(i) for i in range(5)])


def _poly(p, x):
    return sum(c * x ** i for i, c in enumerate(p))


def _mul(a, b):
    r = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def k08(bad=False):
    """a counterexample to "never alone": one field, a height smooth to the fifth slope, with weight at every rest place;
    our wall climbs from -1 to 1 and stands by itself, and the next turn climbs too, from 1 to 3.  Its S isn't one smooth
    function, its height is.  And one smooth S whose law isn't alike at each turn gives a row of just three"""
    dS = [F(3, 2), F(0), F(-3, 2)]                           # S' on [-1, 1], in u;  f = 1
    left = [F(0), F(-3), F(-3, 2)]                           # the same about u = 1, x = u - 1
    V = lambda p: [18 * a - 21 * b for a, b in itertools.zip_longest(
        _mul(p, p), _mul([F(1)] + [c / (i + 1) for i, c in enumerate(p)], [F(1)] + [c / (i + 1) for i,
            c in enumerate(p)]),
        fillvalue=F(0))]
    VL, N = V(left), 5
    p = [F(0), F(7, 6) + 3 if not bad else F(3)]
    for m in range(2, N):                                    # the other branch, slope by slope
        v = [V(p + [F(t)])[m + 1] for t in (0, 1)]
        p.append((VL[m + 1] - v[0]) / (v[1] - v[0]))
    # go on with six more terms so that S' stays over nought (a linear search), the last two set exactly: S' = 0 at
    # x = 2 and S up by 2
    G, T = np.linspace(.01, 1.99, 199), range(N, N + 8)
    w = G * (2 - G)
    A = np.c_[-np.array([G ** i for i in T]).T / w[:, None], np.ones(len(G))]
    b = np.array([float(_poly(p, F(x))) for x in G]) / w
    Q = [[2. ** i for i in T] + [0], [2. ** (i + 1) / (i + 1) for i in T] + [0]]
    q = [-float(_poly(p, F(2))), 2 - float(sum(c * F(2) ** (i + 1) / (i + 1) for i, c in enumerate(p)))]
    z = linprog(np.r_[np.zeros(len(T)), -1], A, b, Q, q, bounds=[(-1e4, 1e4)] * len(T) + [(None, 1)], method="highs").x
    p += [F(c).limit_denominator(10 ** 6) for c in z[:-3]]
    n = len(p)
    a = _poly(p, F(2))
    g = sum(c * F(2) ** (i + 1) / (i + 1) for i, c in enumerate(p))
    M = [[F(2) ** n, F(2) ** (n + 1)], [F(2) ** (n + 1) / (n + 1), F(2) ** (n + 2) / (n + 2)]]
    det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    r = [-a, 2 - g]
    p += [(r[0] * M[1][1] - M[0][1] * r[1]) / det, (M[0][0] * r[1] - M[1][0] * r[0]) / det]
    VR = V(p)
    same = all(VR[i] == (VL[i] if i < len(VL) else 0) for i in range(N + 1))
    up = min(float(_poly(p, F(i, 100))) for i in range(1, 200))
    weight = [float(2 * VL[2]), float(2 * VR[2])]
    slope2 = float(sum(i * c * F(2) ** (i - 1) for i, c in enumerate(p) if i))
    end = 36 * slope2 ** 2 - 42 * 3 * slope2                 # weight at the far rest place
    # our wall alone, by its second-order equations
    v = lambda u: 18 * 2.25 * (1 - u * u) ** 2 - 21 * (1.5 * u - .5 * u ** 3) ** 2
    dv = lambda u: 81 * (1 - u * u) * -2 * u - 42 * (1.5 * u - .5 * u ** 3) * 1.5 * (1 - u * u)
    q = solve_ivp(lambda r, y: [y[1], 7 * y[2] * y[1] + dv(y[0]), y[1] ** 2 / 6], (0, .55), [0, 9., 0], rtol=1e-11,
                  atol=1e-13)
    stands = near(q.y[0][-1], 1, .001) and near(q.y[2][-1], 1, .001)
    three = lambda u: (1 - (u / 1.5) ** 2) * (math.cos(math.pi * u) ** 2 + .05)
    tops = sum(three(x) > three(x - 1e-3) and three(x) > three(x + 1e-3) for x in np.arange(-1.499, 1.5, 1e-3))
    return same and up > 0 and min(weight) > 0 and end > 0 and weight[0] == weight[1] and stands and tops == 3, \
        dict(slopes_agree=N, weight=weight + [end], least_slope=up, stands=float(q.y[0][-1]), row_of=tops)


def k09(bad=False):
    """light: nought once between like turns, so by cos^2 of every sheet's angle a light to each place.  Rivals: a floor
    under cos^2 gives one light for both and a heavy one; cos^2 of our plane's angle alone keeps our light too, (4/3) a^3
    over the walls, and gives all places one light"""
    def modes(fl):
        n, L = 4000, 2 * math.pi
        x = np.linspace(-math.pi / 2, 3 * math.pi / 2, n + 1)
        f = np.cos((x[1:] + x[:-1]) / 2) ** 2 + fl
        h, w = L / n, np.cos(x) ** 2 + fl + 1e-9
        D = np.r_[f[0], f[1:] + f[:-1], f[-1]] / h ** 2 / w
        E = -f / h ** 2 / np.sqrt(w[1:] * w[:-1])
        return eigh_tridiagonal(D, E, select="i", select_range=(0, 1))[0]
    two, one = modes(0.), modes(.05)
    walls = 8 * quad(lambda s: s * s / 2 * (1 + s) ** (-4 if not bad else -6), 0, math.inf)[0]
    nought = sum(math.cos(a) * math.cos(a + 1e-3) < 0 for a in np.arange(0.0005, math.pi, 1e-3))
    return two[1] < 2e-3 and one[1] > .02 and near(walls, 4 / 3, 1e-6) and nought == 1, dict(two=two, floor=one,
        walls=walls)


def k10(bad=False):
    """light at the next place beside ours, by own metre: 1.00 if every sheet keeps its thickness by the ruler at
    each spot,
    1.10 to 1.13; 1.17 to 1.23 if by the ruler at the place; the strong force's scale follows"""
    out = {}
    for X, d in ((12, .132), (17.8, .0942)):
        def go(e, start, p):
            I = quad(lambda u: math.sqrt(math.cos(u) ** 2 + e * e), 0, math.pi / 2)[0]
            w = lambda u: math.sqrt(math.cos(u) ** 2 + e * e)
            tot = 0
            for sg in (1, -1):
                T = quad(lambda u: d / w(u), 0, math.pi / 2)[0]
                s = solve_ivp(lambda r, y: [sg * w(y[0]) / d, sg * y[2], sg * w(y[0]) ** 2 / d / I], (0, T), [0, 0,
                    start],
                              rtol=1e-9, atol=1e-11, dense_output=True)
                tot += quad(lambda r: math.cos(s.sol(r)[0]) ** 2 * math.exp(-p * s.sol(r)[1]), 0, T)[0]
            return tot
        e = 4 * .15 ** (1 / (4 * d))
        out[X] = [go(e, 2, p) / go(e, 0, p) for p in ((0, 3) if not bad else (0, 6))]
    scale = {X: math.exp(-2 * math.pi * 25 * (v[1] - 1) / 7) for X, v in out.items()}
    return near(out[17.8][0], 1, 1e-6) and near(out[17.8][1], 1.11, .02) and near(out[12][1], 1.19, .03), \
        dict(light=out, strong=scale, A_strong=.15 ** -.5)


def k11(bad=False):
    """the light field's third: if a swap of two walls only turns it on, by whatever part, two swaps can't make a third
    (all parts of a turn in 6ths, and by hand for any).  With swaps that mirror it they do"""
    n = 6
    turns = [(a,
        b) for a in range(n) for b in range(n) if (2 * a) % n == 0 and (2 * b) % n == 0 and (a + b) % n in (2, 4)]
    mirrors = [(a, b) for a in range(n) for b in range(n) if (b - a) % n == (2 if not bad else 7)]
    sixth = [k for k in range(1, 13) if all(abs(math.cos(k * t) - 1) < 1e-9 for t in (2 * math.pi / 3, math.pi))]
    return not turns and len(mirrors) == 6 and sixth == [6, 12], dict(by_turns=turns, by_mirrors=len(mirrors),
        powers=sixth)


def k12(bad=False):
    """the row's weight on us, all as full as we: all of it, and the six nearest against merged pairs' limits at that
    R"""
    lim = {.2: (.09, .25), .15: (.05, .14), .12: (.03, .08)}
    out = {}
    for R in lim:
        om = lambda n: R ** (-n * n / 2)
        S = sum((1 + sum(om(i) - 1 for i in k)) ** -4 for k in itertools.product(range(-4, 5), repeat=3))
        S -= 1 if not bad else 0
        out[R] = dict(all=S, six=6 * R * R, pairs=lim[R], warm=(.107 / 7.45 / S) ** .25)
    near6 = [out[R]["six"] / lim[R][1] for R in lim]
    return near(out[.15]["all"], .182, .01) and near(out[.2]["all"], .339, .01) and min(near6) > .9, out


def k13(bad=False):
    """M's one-bit pixel and a second place don't shut each other out: at 1.44 grains one still shows under R = 0.014"""
    bits = lambda X: 2 / 15 * (4 / 3) ** 3 / (4 * math.log(2)) * X ** 6
    X = bits(1) ** (-1 / 6)
    d = (12 / (8 * math.pi * X)) ** (-1 / 7) / X             # strength one
    turn = quad(lambda u: 1 / math.sqrt(math.cos(u) ** 2 + 1), 0, math.pi)[0]
    R = math.exp(-2 * d * turn) if not bad else 0
    return near(X, 1.436, .005) and near(R, .0139, .03), dict(reach=X, R=R, l5=C8 * X * X, mark=1008 / X ** 4)


def k14(bad=False):
    """what the maps tell, at three reaches: a, grain, pixels in our l, strongest gravity over ours, narrowest in
    grains"""
    out = {}
    for X in (1.73, 3.43, 5.63, 17.8):
        a = [C8 * X * X * (e * LP2) ** (1 / 3) for e in ELL]
        out[X] = dict(a=a, grain=[q / X for q in a], pixels=[e * 3 ** .5 / 2 / q for e, q in zip(ELL, a)],
                      strongest=[9 * e / 16 / q * (1 if not bad else 2) for e, q in zip(ELL, a)],
                          narrowest=2 * X / 3 ** .5)
    return near(out[1.73]["strongest"][0], 4.4e16, .02) and near(out[17.8]["strongest"][1], 2.6e17, .02) and \
        near(out[3.43]["grain"][1], 2.46e-25, .01), out


def k15(bad=False):
    """the last hole by the record's own rule (its bend squared reaches one in grains): 72^(1/4) = 2.91 l5 with 176
    bits in
    five; in eight 1260^(1/4) = 5.96 grains, 5e5 bits, once the walls reach farther than that"""
    K = lambda D: (D - 1) * (D - 2) ** 2 * (D - 3)
    ball = lambda n: 2 * math.pi ** ((n + 1) / 2) / math.gamma((n + 1) / 2)
    r5, r8 = K(5) ** .25, K(8 if not bad else 7) ** .25
    b5, b8 = ball(3) * r5 ** 3 / 4 / math.log(2), ball(6) * r8 ** 6 / 4 / math.log(2)
    return near(r5, 2.913, .001) and near(b5, 176, .01) and near(r8, 5.96, .001) and near(b8, 5.3e5, .02), \
        dict(five=(r5, b5), eight=(r8, b8))


CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15]


def show(x):
    if isinstance(x, dict):
        return "{" + ", ".join("%s: %s" % (k, show(v)) for k, v in x.items()) + "}"
    if isinstance(x, (list, tuple, np.ndarray)):
        return "(" + "; ".join(show(v) for v in x) + ")"
    return "%.4g" % x if isinstance(x, (float, np.floating)) else str(x)


def lint(path):
    bad, L = 0, open(path, encoding="utf8").read().rstrip("\n").split("\n")
    for i, l in enumerate(L, 1):
        if len(l) > 121 and not l.startswith("|"):
            print("line %d: %d" % (i, len(l))); bad += 1
        if not l.startswith("|") and re.search(r"(?i)brought near|moved from afar|the dial\b|\bdevice\b|bulk (is "
                                               r")?(at rest"
                                               r"|still|static|quiet|motionless)", l):
            print("word, line %d: %s" % (i, l[:90])); bad += 1
    m = re.search(r"\*\*For M, in plain words\.?\*\*(.*)", "\n".join(L), re.S)
    n = len(m.group(1).split()) if m else 999
    print("%d lines, %d words for M, %d faults" % (len(L), n, bad))
    return bad == 0 and n <= 130 and len(L) <= 125


def quotes(path):
    """seated: every new text stands once in the page it names (rulings get notes; the register and both maps go
    their own way)"""
    flat = lambda q: " ".join(re.sub(r"(^|\n)> ?", "\n", q).split()).replace("|", "¦")
    ok = k = 0
    for page, cell in re.findall(r"\| \*\*In `([^`]+)`:\*\* \| (.*?) \|\n", open(path, encoding="utf8").read()):
        if page.startswith(("M-RULINGS", "WARPTHEOREM")) or page.endswith(".html"):
            continue
        t = flat(open(D68 + page, encoding="utf8").read())
        for _, new in re.findall(r"«(.*?)» → «(.*?)»", cell):
            n = t.count(flat(new))
            k += 1
            ok += n == 1
            if n != 1:
                print("%-28s %2d  %s" % (page, n, new[:90]))
    print("new texts that stand once: %d of %d" % (ok, k))
    return ok == k


def lean(path):
    exe, src = "/root/sci/bin/lean/lean", open(path, encoding="utf8").read()

    def run(t):
        f = tempfile.NamedTemporaryFile("w", suffix=".lean", delete=False, dir=HERE)
        f.write(t); f.close()
        r = subprocess.run([exe, f.name], capture_output=True, text=True, timeout=55)
        os.unlink(f.name)
        return r
    good = run(src)
    print("file:", "accepted" if good.returncode == 0 else good.stdout + good.stderr)
    bad = re.findall(r"^--BAD (.*)$", src.replace("\n--+ ", " "), re.M)
    base = src.split("/- broken copies")[0]
    ref = sum(run(base + "\n" + b + "\n").returncode != 0 for b in bad)
    print("broken copies refused: %d of %d" % (ref, len(bad)))
    return good.returncode == 0 and ref == len(bad) and "sorry" not in base


def main():
    a = sys.argv[1:] or ["--selftest"]
    if a[0] == "--words":
        for f in CHECKS:
            print(f.__name__, show(f()[1]))
        return 0
    if a[0] in ("--lean", "--lint", "--quotes"):
        f = {"--lean": lean, "--lint": lint, "--quotes": quotes}[a[0]]
        own = HERE + "CheckThree950.lean" if a[0] == "--lean" else D68 + "CHECK-THREE-950.md"
        return 0 if f(a[1] if len(a) > 1 else own) else 1
    n, t0 = 0, time.time()
    for f in CHECKS:
        if a[0] == "--mutants":
            try:
                got = not f(True)[0]
            except (ValueError, ZeroDivisionError, OverflowError, IndexError):
                got = True
            print("broken copy of %s %s" % (f.__name__, "caught" if got else "MISSED"))
        else:
            got = bool(f()[0])
            print(("ok   " if got else "FAIL ") + f.__name__ + "  " + " ".join(f.__doc__.split())[:140])
        n += got
    print("%s: %d of %d, %.0f s" % (a[0][2:], n, len(CHECKS), time.time() - t0))
    return 0 if n == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
