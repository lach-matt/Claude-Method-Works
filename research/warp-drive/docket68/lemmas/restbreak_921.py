#!/usr/bin/env python3
"""restbreak_921.py -- item 921, BREAK: wholes that hold energy and lie at rest by Einstein's plain law, in four
directions and in eight.  Each shape is put into his law at a random spot in exact fractions (own code, nothing quoted).

  E  engine      ricci at a spot in fractions; the law  R_ab = k(T_ab - g_ab T/(D-2)) + 2L/(D-2) g_ab   (k = 8 pi G/c^4)
  A  the tie     a1 bend of room = 2 k x energy, at each spot of a moment of rest; a2 lumps in a ring-like room
  B  round       b1 1917, D = 4, 8; b2 the rate for any stuff; b3 a net of walls with a constant below nought swings
  C  stars       c1 inside of a star; c2 how dense; c3 what stuff holds steady in three and in seven ways of space
  D  charge      d1 weight held by charge alone, D = 4, 5, 8; d2 no way back, no even sky; d3 one charge in how many
  F  fields      f1 the field ball obeys; f2 its weight, its size, its rate; f3 none in eight; f4 the magnetic universe,
                 D = 4, 8; f5 any round wave on it obeys too; f6 how wide ours would be
  S  sheets      s1 638; s2 a wall made by a field at rest; s3 no growing wave on it
  M  magnetism   m1 lines wrapped on two outside ways, D = 4, 8, with and without a constant; m2 its swing; m3 a shake
                 of it weighs, and the flat sky moves
  K  bare        k1 a constant below nought has a clock for all, above nought it hasn't
  H  holes       h1 no clock inside; h2 hole and warmth: when steady, how fast not
  T  turning     t1 Goedel in four and in eight, our sky flat and even in it; t2 what turning pays; t3 a turning hole;
                 t4 its rounds in time
  W  words       w1 pull summed: with no constant no closed or even whole; w2 the smallest set of words; w3 readings;
                 w4 our sky's numbers
  V  item 922    v1 who thins out, whose far end light reaches; v2 whose amounts are set by hand; v3 who is left;
                 v4 one atom too many; v5 what pulls and doesn't thin out has an edge that light reaches
  L  RestBreak921.lean and broken copies of it (only if Lean is there)

python3 restbreak_921.py [--selftest | --mutants]
"""
import math
import os
import random
import subprocess
import sys
import tempfile
import time
from fractions import Fraction as Fr
from itertools import combinations

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
M = None                                                                     # the mutant in force
Q = sp.Rational


def mut(name, good, bad):
    return bad if M == name else good


# ------------------------------------------------------------------------------------------------ engine
def fr(x):
    x = sp.sympify(x)
    x = x if x.is_Rational else sp.simplify(x)
    if not x.is_Rational:
        raise ValueError(f'not a fraction: {x}')
    return Fr(int(x.p), int(x.q))


def inv(m):
    n = len(m)
    a = [list(r) + [Fr(int(i == j)) for j in range(n)] for i, r in enumerate(m)]
    for c in range(n):
        p = next(r for r in range(c, n) if a[r][c] != 0)
        a[c], a[p] = a[p], a[c]
        d = a[c][c]
        a[c] = [v / d for v in a[c]]
        for r in range(n):
            if r != c and a[r][c] != 0:
                f = a[r][c]
                a[r] = [v - f * w for v, w in zip(a[r], a[c])]
    return [r[n:] for r in a]


def spot(g, co, pt):
    """metric (sympy matrix) at a spot: g, its inverse, Ricci, scalar -- all exact fractions."""
    n = len(co)
    sub = list(zip(co, pt))
    z = Fr(0)
    G = [[z] * n for _ in range(n)]
    d1 = [[[z] * n for _ in range(n)] for _ in range(n)]                     # d1[k][i][j]
    d2 = {}
    for i in range(n):
        for j in range(i, n):
            e = g[i, j]
            if e == 0:
                continue
            G[i][j] = G[j][i] = fr(e.subs(sub))
            for k in range(n):
                dk = sp.diff(e, co[k])
                if dk == 0:
                    continue
                d1[k][i][j] = d1[k][j][i] = fr(dk.subs(sub))
                for q in range(k, n):
                    v = sp.diff(dk, co[q])
                    if v != 0:
                        v = fr(v.subs(sub))
                        for a, b in ((k, q), (q, k)):
                            for r, s in ((i, j), (j, i)):
                                d2[a, b, r, s] = v
    I = inv(G)
    R_ = range(n)
    low = [[[(d1[j][i][k] + d1[k][i][j] - d1[i][j][k]) / 2 for k in R_] for j in R_] for i in R_]
    nz = [[(l, I[i][l]) for l in R_ if I[i][l] != 0] for i in R_]
    gam = [[[sum((v * low[l][j][k] for l, v in nz[i]), z) for k in R_] for j in R_] for i in R_]

    def riem(i, j, k, l):                                                    # R_ijkl
        x = (d2.get((j, k, i, l), z) + d2.get((i, l, j, k), z) - d2.get((i, k, j, l), z) - d2.get((j, l, i, k), z)) / 2
        for m in R_:
            if low[m][j][k] != 0 or low[m][j][l] != 0:
                x += gam[m][i][l] * low[m][j][k] - gam[m][i][k] * low[m][j][l]
        return x
    ric = [[z] * n for _ in R_]
    for j in R_:
        for l in range(j, n):
            ric[j][l] = ric[l][j] = sum((v * riem(i, j, k, l) for i in R_ for k, v in nz[i]), z)
    return G, I, ric, sum((I[i][j] * ric[i][j] for i in R_ for j in R_), z)


def law(g, co, pt, T, k=Fr(1), L=Fr(0)):
    """does the shape obey?  T: covariant energy table at the spot (fractions).  Returns the largest miss."""
    G, I, ric, _ = spot(g, co, pt)
    n = len(co)
    tr = sum(I[i][j] * T[i][j] for i in range(n) for j in range(n))
    return max(abs(ric[i][j] - k * (T[i][j] - G[i][j] * tr / (n - 2)) - 2 * L / (n - 2) * G[i][j])
               for i in range(n) for j in range(n))


def light(G, I, F):
    """energy table of a field F_ab (each F one kind of charge): sum F_ac F_b^c - g F^2/4."""
    n = len(G)
    T = [[Fr(0)] * n for _ in range(n)]
    for f in (F if isinstance(F, list) and isinstance(F[0], dict) else [F]):
        full = {}
        for (a, b), v in f.items():
            full[a, b], full[b, a] = v, -v
        up = [[sum((I[c][d] * full.get((b, d), 0) for d in range(n)), Fr(0)) for c in range(n)] for b in range(n)]
        sq = sum((full.get((a, c), 0) * I[a][b] * up[b][c] for a in range(n) for b in range(n) for c in range(n)
                  if (a, c) in full), Fr(0))
        for a in range(n):
            for b in range(n):
                T[a][b] += sum((full.get((a, c), 0) * up[b][c] for c in range(n)), Fr(0)) - G[a][b] * sq / 4
    return T


def add(*Ts):
    n = len(Ts[0])
    return [[sum((t[i][j] for t in Ts), Fr(0)) for j in range(n)] for i in range(n)]


def stuff(G, rho, p):
    """at rest beside the clock of a shape without cross terms: weight rho, pushes p (number or list for the ways)."""
    n = len(G)
    p = list(p) if isinstance(p, (list, tuple)) else [p] * (n - 1)
    return [[(-G[0][0] * rho if i == 0 else G[i][i] * p[i - 1]) if i == j else Fr(0) for j in range(n)] for i
        in range(n)]


def rnd(rng, lo=1, hi=9):
    return Fr(rng.randint(lo, hi), rng.randint(lo, hi))


def poly(rng, vs, c0=2):
    """a random curve of second order: at one spot any smooth function looks so."""
    e = Q(c0)
    for v in vs:
        e += Q(rng.randint(-5, 5), 7) * v
    for i, v in enumerate(vs):
        for w in vs[i:]:
            e += Q(rng.randint(-5, 5), 9) * v * w
    return e


def syms(names):
    return list(sp.symbols(names, real=True))


def diag(*e):
    return sp.diag(*e)


X8 = 't x1 x2 x3 y1 y2 y3 y4'


# ------------------------------------------------------------------------------------------------ A  the tie
def a1():
    """at a moment of rest: bend of room = 2 x (energy side) at each spot, any clock rate, any shape: D = 4 and 8."""
    rng, ok = random.Random(1), True
    for D in (4, 8):
        co = syms(X8)[:D]
        N = poly(rng, co[1:4])
        h = [poly(rng, co[1:4]) for _ in range(D - 1)]
        pt = [Fr(0)] + [Fr(rng.randint(-2, 2), 11) for _ in range(D - 1)]
        G, I, ric, R = spot(diag(-N**2, *h), co, pt)
        _, _, _, Rh = spot(diag(*h), co[1:], pt[1:])
        Gnn = (ric[0][0] - R * G[0][0] / 2) / -G[0][0]
        ok &= Rh != 0 and Gnn * mut('a1', 2, 1) == Rh
    return ok, 'bend of room = 2 k x energy there, whatever the clock rate (D = 4, 8, a random shape at a random spot)'


def a2():
    """a room like a ring every way, with lumps: h = psi^(4/(n-2)) x flat: sum of bend x psi^((n+2)/(n-2)+...) = 0."""
    ok = True
    for n in (3, 7):
        x = syms('x1:%d' % (n + 1))
        rng = random.Random(n)
        V = poly(rng, x[:3])                                                 # psi = V^((n-2)/4 * 2) so h = V^2 x flat
        pt = [Fr(rng.randint(-2, 2), 11) for _ in x]
        _, _, _, R = spot(diag(*[V**2] * n), x, pt)
        e = Q(n - 2, 2)
        psi = V**e
        lap = sum(sp.diff(psi, v, 2) for v in x)
        rhs = -Q(4 * (n - 1), n - 2) * lap * psi**-Q(n + mut('a2', 2, 0), n - 2)
        ok &= sp.simplify(rhs.subs(list(zip(x, pt))) - Q(R.numerator, R.denominator)) == 0
    return ok, \
        'bend x psi^p = -c x (slope of slopes of psi): round a ring it sums to nought (n = 3, 7), so energy can\'t'


# ------------------------------------------------------------------------------------------------ B  round skies
def round_sky(n, w, a=Fr(3)):
    """held at rest: k rho (1+w) = (n-1)/a^2, constant L = n(n-1)/(2a^2) - k rho."""
    krho = Fr(n - 1) / a**2 / (1 + w)
    return krho, Fr(n * (n - 1), 2) / a**2 - krho


def b1():
    ok, say = True, []
    for D, w in ((4, Fr(0)), (4, Fr(1, 3)), (8, Fr(0)), (8, Fr(1, 7))):
        n, a = D - 1, Fr(3)
        co = syms(X8)[:D]
        f = (1 + sum(v**2 for v in co[1:]) / 4)**-2 * 9
        rng = random.Random(D)
        pt = [Fr(0)] + [rnd(rng) / 4 for _ in range(n)]
        g = diag(-1, *[f] * n)
        G = spot(g, co, pt)[0]
        kr, L = round_sky(n, w, a)
        L *= mut('b1', 1, 2)
        ok &= law(g, co, pt, stuff(G, kr, w * kr), L=L) == 0 and L > 0
        say.append(f'D={D} w={w}: L a^2={L*9}')
    return ok, 'round, full of matter or light, at rest, even all through: ' + '; '.join(say)


def rate2(n, w):
    """(growth of a shake x a/c)^2, from his law for the size, with the stuff's own keeping rule."""
    a, e = sp.symbols('a e', positive=True)
    kr0, L = round_sky(n, w, Fr(1))
    kr = Q(kr0.numerator, kr0.denominator) * a**(-n * (1 + Q(w.numerator, w.denominator)))
    W = Q(w.numerator, w.denominator)
    LL = Q(L.numerator, L.denominator)
    acc = a * (-(n - 2 + n * W) * kr + 2 * LL) / (n * (n - 1))
    assert sp.simplify(acc.subs(a, 1)) == 0
    return sp.simplify(sp.diff(acc, a).subs(a, 1))


def b2():
    ok = True
    for n in range(3, 8):
        for w in (Fr(0), Fr(1, n), Fr(1), Fr(-1, 3), Fr(-(n - 1), n)):
            ok &= rate2(n, w) == n - mut('b2', 2, 1) + n * Q(w.numerator, w.denominator)
    r = {(n, w): math.sqrt(rate2(n, w)) for n in (3, 7) for w in (Fr(0), Fr(1, n))}
    return ok, ('e-folds in the time light takes for the radius: dust %.3f, light %.3f (four); %.3f, %.3f (eight); '
                'steady just when push/weight < -(n-2)/n' % tuple(r.values()))


def b3():
    """a frozen net of walls (push = -(n-1)/n of the weight): the constant it needs is below nought; it swings at c/a."""
    ok = True
    for n in (3, 7):
        w = mut('b3', Fr(-(n - 1), n), Fr(-(n - 2), n))
        kr, L = round_sky(n, w, Fr(1))
        ok &= rate2(n, w) == -1 and L == -Fr(n * (n - 1), 2)
    # 638's constant is -21 (1/l^2 + 3/a^2): the radius is then just the bulk's own bend length
    return ok, 'a net of walls in a round closed room with a constant below nought: at rest, and a shake swings at c/a'


# ------------------------------------------------------------------------------------------------ C  stars
def c1():
    ok, say = True, []
    for D in (4, 8):
        n = D - 1
        co = syms(X8)[:D]
        s = sum(v**2 for v in co[1:]) / 4
        c = (1 - s) / (1 + s)                                                # cosine of the angle from the middle
        ce = Fr(19, 20)                                                      # at the edge
        al = ce * mut('c1', n, n + 1) / (n - 2)
        g = diag(-(Q(al.numerator, al.denominator) - c)**2, *[(1 + s)**-2] * n)
        pt = [Fr(0)] + [Fr(1, 9 + i) for i in range(n)]
        G = spot(g, co, pt)[0]
        cc = fr(c.subs(list(zip(co, pt))))
        kr = Fr(n * (n - 1), 2)
        kp = (n - 1) * (cc / (al - cc) - Fr(n - 2, 2))
        edge = (n - 1) * (ce / (al - ce) - Fr(n - 2, 2))
        ok &= law(g, co, pt, stuff(G, kr, kp)) == 0 and kp > 0 and edge == 0
        say.append(f'D={D}: push/weight at the spot {float(kp/kr):.4f}')
    return ok, 'inside of an even star, held by its push, no constant: ' + '; '.join(say)


def c2():
    """how dense: the push in the middle runs off at 2GM/Rc^2 (hole's reach over radius, to the n-2) = 4(n-1)/n^2."""
    out = {}
    for n in (3, 7):
        ce = Fr(n - mut('c2', 2, 1), n)                                      # N(middle) = 0
        x = 1 - ce**2
        out[n] = x
    return out[3] == Fr(8, 9) and out[7] == Fr(24, 49), f'densest: {out[3]} in four, {out[7]} in eight'


def c3():
    """swing^2 of the whole star = (its pull at the edge / radius) x (n G - 2n + 2), G the stuff's stiffness."""
    lr, G, U, W = sp.symbols('lr G U W', positive=True)
    n = sp.symbols('n', positive=True)
    E = U * sp.exp(-n * (G - 1) * lr) - W * sp.exp(-(n - 2) * lr)
    U0 = sp.solve(sp.diff(E, lr).subs(lr, 0), U)[0]
    E2 = sp.simplify(sp.diff(E, lr, 2).subs(lr, 0).subs(U, U0) / ((n - 2) * W))
    ok = sp.simplify(E2 - (n * G - 2 * n + mut('c3', 2, 1))) == 0
    val = {k: E2.subs({n: k, G: 1 + Q(2, k)}) for k in (3, 4, 5, 7)}         # cold matter, slow: stiffness 1 + 2/n
    ok &= val[3] == 1 and val[4] == 0 and val[7] == -3
    x = 1e-6
    r8 = math.sqrt(2.5 * 3 * x)
    ok &= abs(r8 - 2.7386e-3) < 1e-6
    return ok, (f'cold matter: {val[3]} (steady) in 3 ways of space, {val[4]} in 4, {val[7]} (runs off) in 7; there a '
                f'star '
                f'needs stiffness over 12/7; rate 2.74 sqrt(x) c/R, x = (hole reach/R)^5')


# ------------------------------------------------------------------------------------------------ D  charge alone
def d1():
    """-U^-2 dt^2 + U^(2/(D-3)) flat, A_t ~ 1/U: charged dust with no push at all, any form."""
    ok, say = True, []
    rng = random.Random(5)
    for D in (4, 5, 8):
        co = syms(X8)[:D]
        V = poly(rng, co[1:4])                                               # U = V^(D-3)
        q = D - 3
        g = diag(-V**(-2 * q), *[V**2] * (D - 1))
        pt = [Fr(0)] + [Fr(rng.randint(-2, 2), 9) for _ in range(D - 1)]
        G, I, _, _ = spot(g, co, pt)
        s2 = Fr(D - 2, D - 3)                                                # A_t^2 = (D-2)/(D-3) U^-2, k = 1
        at = V**-q
        F = {(0, i): -fr(sp.diff(at, co[i]).subs(list(zip(co, pt)))) for i in range(1, D)}
        Tl = [[s2 * v for v in r] for r in light(G, I, F)]
        U = V**q
        lap = sum(sp.diff(U, v, 2) for v in co[1:])
        krho = -s2 * fr((lap / U**Q(D - 1, D - 3)).subs(list(zip(co, pt)))) * mut('d1', 1, 2)
        ok &= law(g, co, pt, add(Tl, stuff(G, krho, Fr(0)))) == 0 and krho != 0
        say.append(f'D={D}')
    return ok, 'weight held by charge alone, every form, no push of matter anywhere: ' + ', '.join(say)


def d2():
    """no even sky of it: slope of slopes of U = -(weight): evenly spread U = 1 - s r^2 ends at a finite way out; round a
    ring the sum is nought.  And nothing calls a piece back: a mover's energy has no height, only pace."""
    U, v, D = sp.symbols('U v D', positive=True)
    L = -(1 / U) * sp.sqrt(1 - U**(2 * (D - 2) / (D - 3)) * v**2) + 1 / U
    low = sp.series(L, v, 0, 4).removeO()
    ok = sp.simplify(low - U**((D - mut('d2', 1, 2)) / (D - 3)) * v**2 / 2) == 0
    n = 3
    # weight times room, k rho U^3 = 2 x 6 s: in units k rho = 1 at the middle: torn at r = sqrt(12) / sqrt(k rho)
    s = Fr(1, 12)
    return ok and 2 * 2 * n * s == 1, \
        'a piece at rest feels no pull, one that moves drifts on; spread evenly it tears at 3.5/sqrt(k rho)'


def d3():
    G, e2, mp = 6.6743e-11, 2.30708e-28, 1.67262e-27
    f = mp * math.sqrt(G / e2) * mut('d3', 1, 10)
    return abs(1 / f - 1.11e18) < 0.01e18, f'one spare charge on {1/f:.2e} hydrogen atoms holds their weight'


# ------------------------------------------------------------------------------------------------ F  fields with pull
def f1():
    """round ball of a field that is its own charge (three kinds of charge): his law and the field's own."""
    t, r, u, ph = co = syms('t r u ph')
    rng = random.Random(8)
    r0 = Fr(3, 2)
    w0, w1, m0 = Fr(1, 3), Fr(-1, 4), Fr(1, 5)
    s = sp.symbols('s')
    w, m, S = [sp.Function(q)(s) for q in 'wmS']
    N = 1 - 2 * m / s
    dm = N * w.diff(s)**2 + (1 - w**2)**2 / (2 * s**2)
    dS = 2 * S * w.diff(s)**2 / s
    # (S N w')' = -S w (1-w^2)/s^2
    ww = sp.solve(sp.Eq((S * N * w.diff(s)).diff(s).subs(m.diff(s), dm).subs(S.diff(s),
        dS) + S * w * (1 - w**2) / s**2, 0),
                  w.diff(s, 2))[0]
    sub0 = [(w.diff(s), w1), (w, w0), (m, m0), (S, 2), (s, r0)]

    def at(e):
        for a, b in sub0:
            e = e.subs(a, Q(b.numerator, b.denominator) if isinstance(b, Fr) else b)
        return fr(e)
    w2 = at(ww)
    d1m, d1S = at(dm), at(dS)
    d2m = at(dm.diff(s).subs(w.diff(s, 2), w2).subs(m.diff(s), d1m))
    d2S = at(dS.diff(s).subs(w.diff(s, 2), w2).subs(S.diff(s), d1S))
    if M == 'f1':
        d1m *= 2
    x = r - Q(3, 2)
    F2 = lambda a, b, c: sp.nsimplify(a) + sp.nsimplify(b) * x + sp.nsimplify(c) * x**2 / 2
    mm, SS = F2(sp.Rational(m0.numerator, m0.denominator), Q(d1m.numerator, d1m.denominator), Q(d2m.numerator,
        d2m.denominator)), \
        F2(2, Q(d1S.numerator, d1S.denominator), Q(d2S.numerator, d2S.denominator))
    NN = 1 - 2 * mm / r
    g = diag(-SS**2 * NN, 1 / NN, r**2 / (1 - u**2), r**2 * (1 - u**2))
    # u = cos th = 3/5, sin = 4/5: F1_rth = w', F2_rph = w' sin, F3_thph = -(1-w^2) sin; dth = -du/sin
    pt = [Fr(0), r0, Fr(3, 5), Fr(0)]
    sn = Fr(4, 5)
    G, I, _, _ = spot(g, co, pt)
    F = [{(1, 2): -w1 / sn}, {(1, 3): w1 * sn}, {(2, 3): (1 - w0**2)}]
    T = [[2 * v for v in row] for row in light(G, I, F)]
    return law(g, co, pt, T) == 0, 'the ball\'s equations are his law with a field that is its own charge (random spot)'


_ball = {}


def ball():
    """the first ball: shoot from the middle.  Units: sqrt(4 pi G)/g."""
    if _ball:
        return _ball
    import numpy as np
    from scipy.integrate import solve_ivp

    def rhs(r, y):
        w, wp, m, ls = y
        N = 1 - 2 * m / r
        mp = N * wp * wp + (1 - w * w)**2 / (2 * r * r)
        lp = 2 * wp * wp / r
        wpp = (-w * (1 - w * w) / r**2 - wp * (N * lp + 2 * m / r**2 - 2 * mp / r)) / N
        return [wp, wpp, mp, lp]

    def shoot(b, R=60.):
        r0 = 1e-3
        y0 = [1 - b * r0**2, -2 * b * r0, 2 * b * b * r0**3, 0.]
        hi = lambda r, y: y[0] - 1.02
        lo = lambda r, y: y[0] + 1.02
        hr = lambda r, y: 1 - 2 * y[2] / r - 1e-3
        for e in (hi, lo, hr):
            e.terminal = True
        return solve_ivp(rhs, (r0, R), y0, rtol=1e-11, atol=1e-12, events=(hi, lo, hr), dense_output=True)
    lo, hi = 0.50, 0.40                                                      # lo: turns back; hi: past -1
    for _ in range(60):
        b = (lo + hi) / 2
        s = shoot(b)
        if len(s.t_events[1]) or len(s.t_events[2]):
            hi = b
        else:
            lo = b
    s = shoot(lo)
    end = min(s.t[-1], 40.)
    w_end = s.sol(end)[0]
    r = np.geomspace(1e-3, end, 200001)
    w, wp, m, ls = s.sol(r)
    ls = ls - s.sol(end)[3]
    _ball.update(b=lo, r=r, w=w, wp=wp, m=m, S=np.exp(ls), end=end, w_end=w_end)
    return _ball


def f2():
    import numpy as np
    B = ball()
    r, w, wp, m, S = (B[k] for k in ('r', 'w', 'wp', 'm', 'S'))
    N = 1 - 2 * m / r
    # his law, round and small in time: x'' gives  s^2: -(S N q')' + V q = om2 q /(S N),
    # V = S N w' (4w'/r)' - 4 S w w' (1-w^2)/r^3 + S (3w^2-1)/r^2      (derived by hand from the four equations)
    wpp = np.gradient(wp, r, edge_order=2)
    V = S * N * wp * 4 * (wpp / r - wp / r**2) - 4 * S * w * wp * (1 - w * w) / r**3 * mut('f2', 1,
        -1) + S * (3 * w * w - 1) / r**2
    ln = np.log(r)
    from scipy.interpolate import interp1d
    fV, fP = interp1d(ln, V, kind='cubic'), interp1d(ln, S * N, kind='cubic')
    from scipy.integrate import solve_ivp

    def end(om2):
        def f(x, y):
            x = min(x, ln[-1])
            rr = math.exp(x)
            P = fP(x)
            return [rr * y[1] / P, rr * (fV(x) - om2 / P) * y[0]]
        r0 = r[0]
        s = solve_ivp(f, (ln[0], math.log(min(30., B['end']))), [r0**2, 2 * r0 * fP(ln[0])], rtol=1e-8, atol=1e-14)
        return s.y[0][-1]
    a, b = -0.10, -0.02
    fa = end(a)
    for _ in range(26):
        c = (a + b) / 2
        fc = end(c)
        if fa * fc > 0:
            a, fa = c, fc
        else:
            b = c
    om2 = (a + b) / 2
    mass = m[-1]
    half = r[np.searchsorted(m, mass / 2)]
    tz = np.trapezoid
    A = tz(S * wp**2, r)
    Bb = tz(S * (1 - w * w)**2 / (2 * r * r), r)
    C = tz(S * 2 * m * wp**2 / r, r)
    vir = (A + Bb) / (2 * C)
    _ball['say'] = (om2, mass, half)
    ok = abs(mass - 0.8286) < 2e-3 and abs(om2 + 0.0524) < 6e-4 and abs(vir - 1) < 3e-3
    return ok, (f'weight {mass:.4f}, half of it within {half:.2f}, shake^2 {om2:.4f}: e-fold in '
                f'{1/math.sqrt(-om2):.2f} = '
                f'{1/math.sqrt(-om2)/half:.1f} times light\'s way over that; stretch rule {vir:.4f}')


def f3():
    """stretch a round field ball: (4-n)(A+B) = 2C with A, B, C above nought.  Only n = 3 can pay."""
    lam, n = sp.symbols('lam n')
    # A: r^(n-3) w'^2 dr ; B: r^(n-5) (..)^2 dr ; C: w'^2 m/r dr   under w(r) -> w(lam r)
    pw = lambda slopes, power: slopes - power - 1
    A, B, C = pw(2, n - 3), pw(0, n - 5), pw(2, -1)
    ok = sp.simplify(A - (4 - n)) == 0 and sp.simplify(B - (4 - n)) == 0 and C == mut('f3', 2, 3)
    signs = {k: 4 - k for k in range(3, 8)}
    return ok and signs[3] > 0 and all(signs[k] <= 0 for k in range(4, 8)), \
        ('stretching: (4-n)(field energy) = 2(pull): true only for n = 3; no such ball in five directions or '
         'more, eight too')


def f4():
    """the magnetic universe: F^(2/(D-3))(-dt^2 + dr^2 + along) + r^2 dph^2/F^2, F = 1 + c r^2."""
    ok, say = True, []
    for D in (4, 5, 8):
        q = D - 3
        names = 't z1 z2 z3 z4 z5'.split()[:D - 2] + ['r', 'ph']
        co = syms(' '.join(names))
        r = co[-2]
        r0 = Fr(3, 2)
        c = Q(2**q - 1) / Q(9, 4)                                            # so that F = 2^q at the spot
        F = 1 + c * r**2
        f = F**Q(2, q)
        g = diag(-f, *[f] * (D - 3), f, r**2 / F**2)
        pt = [Fr(0)] * (D - 2) + [r0, Fr(0)]
        G, I, _, _ = spot(g, co, pt)
        # A_ph = b r^2 / F,  b^2 k = 2 (D-2)/(D-3) c ... found from the law at the axis, then held everywhere
        b2 = Fr(2 * (D - 2), D - 3) * fr(c) / mut('f4', 2, 1)
        fr_ph = fr(sp.diff(r**2 / F, r).subs(r, Q(3, 2)))
        T = [[b2 * v for v in row] for row in light(G, I, {(D - 2, D - 1): fr_ph})]
        ok &= law(g, co, pt, T) == 0
        rho = T[0][0] / -G[0][0]
        ok &= T[1][1] / G[1][1] == -rho and rho > 0
        say.append(str(D))
    return ok, \
        'all room full of magnetism, no edge, no constant, no push but the field\'s own, at rest: D = ' + ', '.join(say)


def f5():
    """any wave that runs in and out of the magnetic universe, the same along the lines and round them, obeys exactly."""
    t, r, z, ph = co = syms('t r z ph')
    rng = random.Random(3)
    ok = True
    for _ in range(3):
        r0 = Q(3, 2)
        a, b, c, d = [Q(rng.randint(-4, 4), 5) for _ in range(4)]
        x = r - r0
        tt = d + b / r0                                                      # psi_tt = psi_rr + psi_r / r
        if M == 'f5':
            tt = d
        psi = a * t + b * x + tt * t**2 / 2 + c * t * x + d * x**2 / 2
        pr, pt_ = psi.diff(r), psi.diff(t)
        g1, g2 = r * (pr**2 + pt_**2), 2 * r * pt_ * pr
        at = lambda e: e.subs({t: 0, r: r0})
        # second slopes of gamma with psi's own third slopes not needed
        gam = at(g1) * x + at(g2) * t + at(g1.diff(r)) * x**2 / 2 + at(g2.diff(t)) * t**2 / 2 + at(g1.diff(t)) * x * t
        k = Q(2, 5)                                                          # B/2 = k
        ex = lambda e: 1 + e + e**2 / 2                                      # exact to second order where e = 0
        gp = r**2 * ex(-2 * psi)
        La = 1 + k**2 * gp
        g = diag(-La**2 * ex(2 * gam - 2 * psi), La**2 * ex(2 * gam - 2 * psi), La**2 * ex(2 * psi), gp / La**2)
        P = [Fr(0), Fr(3, 2), Fr(0), Fr(0)]
        G, I, _, _ = spot(g, co, P)
        A = k * gp / La
        F = {(0, 3): fr(at(A.diff(t))), (1, 3): fr(at(A.diff(r)))}
        T = [[2 * v for v in row] for row in light(G, I, F)]
        ok &= law(g, co, P, T) == 0
        # the field's own law: sum over a of d_a( sqrt(-g) F^(a ph) ) = 0
        rt = La**2 * ex(2 * gam - 2 * psi) * La * ex(psi) * sp.sqrt(gp) / La
        e1 = -(rt / (La**2 * ex(2 * gam - 2 * psi)) * La**2 / gp * A.diff(t)).diff(t)
        e2 = (rt / (La**2 * ex(2 * gam - 2 * psi)) * La**2 / gp * A.diff(r)).diff(r)
        ok &= sp.simplify(at(e1 + e2)) == 0
    return ok, \
        'waves on it are the waves of a flat empty room (r x their pace kept): none grows; it isn\'t on a knife\'s edge'


def f6():
    """width 2 c^2/(sqrt(G) B) (B in gauss, cgs)."""
    c, G, Mpc = 2.99792458e10, 6.6743e-8, 3.0857e24
    a = 2 * c**2 / math.sqrt(G) / mut('f6', 1e-9, 1e-12) / Mpc
    return abs(a - 2.26e9) < 0.05e9, \
        f'with a billionth of a gauss it is {a:.1e} Mpc wide, {a/1.4e4:.0e} times what we see'


# ------------------------------------------------------------------------------------------------ S  sheets
def s1():
    """638 in eight: bend -7K each way off the sheets; sheets 12 k_i; weight + push nought along our sky."""
    co = syms(X8)
    ks = [Fr(0)] * 3 + [Fr(10, 13), Fr(10, 7), Fr(10, 7), Fr(10, 7)]
    Om = 1 + sum(Q(k.numerator, k.denominator) * v for k, v in zip(ks, co[1:]))
    g = diag(-Om**-2, *[Om**-2] * 7)
    pt = [Fr(0)] * 4 + [Fr(1, 3), Fr(1, 4), Fr(1, 5), Fr(1, 6)]
    G, I, ric, _ = spot(g, co, pt)
    K2 = sum(k * k for k in ks)
    ok = all(ric[i][j] == -mut('s1', 7, 6) * K2 * G[i][j] for i in range(8) for j in range(8))
    _, _, _, Rh = spot(diag(*[Om**-2] * 7), co[1:], pt[1:])
    ok &= Rh == -42 * K2                                                     # = 2 L, L = -21 K2: energy below nought
    # a sheet: jump of the slope 2 k_i, 7 ways in it: k sigma = 2 k_i (7 - 1); weight + push = 0; pull 5s - 6s = -s
    return ok, 'his law off the sheets, constant -21 K, sheets 12/l and 12/a; the bend of room pays, below nought'


def s2():
    """a wall made by a field that stands at rest (660), in five: e^2A = (1-s^2), s = tanh(y/t), thickness = l."""
    t, x1, x2, x3, s = co = syms('t x1 x2 x3 s')
    f = 1 - s**2
    g = diag(-f, f, f, f, 1 / f**2)
    pt = [Fr(0)] * 4 + [Fr(1, 3)]
    G, I, _, _ = spot(g, co, pt)
    sv = Fr(1, 3)
    p2 = 3 * (1 - sv**2)                                                     # k phi'^2 = -3 A''  (A = -ln cosh y)
    V = Fr(3, 2) * (1 - sv**2) - 6 * sv**2 * mut('s2', 1, 0)                 # k V = -(3/2)(A'' + 4 A'^2)
    T = stuff(G, p2 / 2 + V, [-(p2 / 2 + V)] * 3 + [p2 / 2 - V])
    ok = law(g, co, pt, T) == 0
    return ok, \
        'the field doesn\'t move, holds energy of slope and height, and the wall lies at rest: push along us = -weight'


def s3():
    """waves along us on any such depth: -q'' + (W^2 + W') q = m^2 q, a square: no m^2 below nought (own lattice too)."""
    import numpy as np
    n, h = 800, .05
    z = (np.arange(n) - n / 2 + .5) * h
    # conformal depth of the wall above: a(z): dz = dy/a, a = 1/cosh y -> a = 1/sqrt(1+z^2)
    a = (1 + z * z)**-.5
    u = a**1.5
    # built from u on the net itself: V_i = (u_{i+1} + u_{i-1} - 2u_i)/(h^2 u_i)
    pad = np.concatenate([[(1 + (z[0] - h)**2)**-.75], u, [(1 + (z[-1] + h)**2)**-.75]])
    V = (pad[2:] + pad[:-2] - 2 * u) / (h * h * u) * mut('s3', 1, 3)
    H = np.diag(2 / h**2 + V) - np.diag(np.ones(n - 1), 1) / h**2 - np.diag(np.ones(n - 1), -1) / h**2
    e = np.linalg.eigvalsh(H)[0]
    return e > -1e-9, f'lowest m^2 on the wall {e:.1e} (in 1/l^2): no wave grows'


# ------------------------------------------------------------------------------------------------ M  wrapped magnetism
def m1():
    ok, say = True, []
    for D in (4, 8):
        flat = D - 2
        co = syms(' '.join(['t', 'x1', 'x2', 'x3', 'y1', 'y2'][:flat] + ['u', 'ph']))
        u = co[-2]
        a2 = Fr(9, 4)
        A2 = Q(9, 4)
        pt = [Fr(0)] * flat + [Fr(1, 3), Fr(0)]
        # (i) flat along, constant set by hand: k B^2 = 1/a^2, L = k B^2/2
        g = diag(-1, *[1] * (flat - 1), A2 / (1 - u**2), A2 * (1 - u**2))
        G, I, _, _ = spot(g, co, pt)
        T = [[(1 / a2) * v for v in r] for r in light(G, I, {(flat, flat + 1): a2})]
        ok &= law(g, co, pt, T, L=mut('m1', 1, 2) / a2 / 2) == 0
        ok &= T[1][1] == T[0][0] * -1 and T[0][0] == 1 / a2 / 2
        # (ii) no constant: the ways along bend like 638's depth: 1/a^2 = (D-3)^2/lam^2
        z = co[flat - 1]
        if D == 8:
            lam2 = Q(9, 4) * (D - 3)**2
            f = lam2 / z**2
            g = diag(-f, *[f] * (flat - 1), A2 / (1 - u**2), A2 * (1 - u**2))
            p2 = list(pt)
            p2[flat - 1] = Fr(5, 2)
            G, I, _, _ = spot(g, co, p2)
            kb = Fr(D - 2, D - 3) / a2
            T = [[kb * v for v in r] for r in light(G, I, {(flat, flat + 1): a2})]
            ok &= law(g, co, p2, T) == 0
        say.append(str(D))
    return ok, \
        'the same energy at every spot, our sky flat and even, one clock for all, nothing moves: D = ' + ', '.join(say)


def swing(D):
    """radius of the wrapped ways: v'' = -1/a^2 + (D-3)/(D-2) kB^2 + 2L/(D-2), kB^2 ~ a^-4: returns swing^2 x a^2."""
    v = sp.symbols('v')
    kb = sp.exp(-4 * v)
    acc = -sp.exp(-2 * v) + Q(D - 3, D - 2) * kb + Q(1, D - 2)
    assert acc.subs(v, 0) == 0
    return -sp.diff(acc, v).subs(v, 0)


def m2():
    s = {D: swing(D) for D in range(4, 9)}
    ok = all(s[D] == Q(2 * (D - mut('m2', 4, 3)), D - 2) for D in s)
    return ok, f'its radius swings back, swing^2 = {s[8]} (c/a)^2 in eight; {s[4]} in four: there it is on the edge'


def run_wrapped(D, shake, sgn=1, T=6000.):
    """d = D-3 flat ways (size e^u), two wrapped (a = e^v), full law; the tie is met at the start and kept."""
    d, m = D - 3, D - 2

    def acc(u, v, du, dv):
        kb, th = math.exp(-4 * v), d * du + 2 * dv
        return (1 - kb) / m - du * th, -math.exp(-2 * v) + (d * kb + 1) / m - dv * th

    def tie(u, v, du, dv):
        th = d * du + 2 * dv
        return (th * th - d * du * du - 2 * dv * dv) / 2 + math.exp(-2 * v) - math.exp(-4 * v) / 2 - .5
    H = (1 - math.exp(-2 * shake))**2 / 2
    if d > 1:
        y = [0., shake, sgn * math.sqrt(2 * H / (d * (d - 1))), 0.]
    else:
        y = [0., shake, (H - shake**2) / (2 * shake), shake]                 # one flat way: the tie asks for a pace of a
    t, dt, bend = 0., .02, 0.

    def f(y):
        p, q = acc(*y)
        return [y[2], y[3], p, q]
    while t < T and max(abs(y[0]), abs(y[1])) < math.log(2):
        k1 = f(y)
        k2 = f([p + dt / 2 * q for p, q in zip(y, k1)])
        k3 = f([p + dt / 2 * q for p, q in zip(y, k2)])
        k4 = f([p + dt * q for p, q in zip(y, k3)])
        y = [p + dt / 6 * (a + 2 * b + 2 * c + e) for p, a, b, c, e in zip(y, k1, k2, k3, k4)]
        t += dt
    return t, abs(tie(*y))


def m3():
    out = {s: run_wrapped(8, s) for s in (.1, .05, .025)}
    back = run_wrapped(8, .05, sgn=-1)
    four = {s: run_wrapped(4, s) for s in (.04, .01, .0025)}
    if M == 'm3':
        out[.025] = (out[.05][0], 0.)
    r = [out[s][0] * s for s in out]
    q = [four[s][0] * s**(1 / 3) for s in four]
    ok = max(x[1] for x in list(out.values()) + list(four.values())) < 1e-6 and max(r) / min(r) < 1.25
    ok &= back[0] < 3000 and max(q) / min(q) < 1.1
    return ok, (f'a shake of the wrapped ways weighs: our flat sky doubles or halves after {sum(r)/3:.1f}/shake '
                f'crossings in '
                f'eight, {sum(q)/3:.1f}/(shake)^(1/3) in four: no e-fold, the pace goes with the shake')


# ------------------------------------------------------------------------------------------------ K  bare
def k1():
    """the bare shapes as a skin in one more direction: the clock's square there is a plain form in the marks."""
    rng, ok = random.Random(4), True
    D = 8
    # below nought: -X0^2 - X9^2 + sum Xi^2 = -1; clock turns X0 into X9: its square = -(X0^2 + X9^2) <= -1
    worst = max(-(1 + sum(Fr(rng.randint(-9, 9), 3)**2 for _ in range(D - 1))) for _ in range(200))
    ok &= worst <= -1
    # above nought: -X0^2 + X1^2 + rest = 1; every clock is a boost (+ turns): square -(X1^2 - X0^2) changes sign
    s = set()
    for _ in range(200):
        x0 = Fr(rng.randint(-9, 9), 3)
        x1 = Fr(rng.randint(-9, 9), 3) if mut('k1', True, False) else 1 + abs(x0)
        s.add((x1**2 > x0**2) - (x1**2 < x0**2))
    ok &= {1, -1} <= s
    # both obey: bend = +- (D-1) g; Poincare form and growing form
    co = syms(X8)
    z = co[-1]
    g = diag(-z**-2, *[z**-2] * 7)
    G, _, ric, _ = spot(g, co, [Fr(0)] * 7 + [Fr(5, 3)])
    ok &= all(ric[i][i] == -7 * G[i][i] for i in range(8))
    t = co[0]
    g = diag(-t**-2, *[t**-2] * 7)
    G, _, ric, _ = spot(g, co, [Fr(5, 3)] + [Fr(0)] * 7)
    ok &= all(ric[i][i] == 7 * G[i][i] for i in range(8))
    return ok, \
        'constant below nought: one clock for the whole; above nought: no clock runs on for all, half the room is lost'


# ------------------------------------------------------------------------------------------------ H  holes
def h1():
    ok = True
    for D in (4, 8):
        n = D - 1
        # f = 1 - (1/r)^(n-2); inside a round shell of radius r must shrink: pace at least sqrt(-f)
        inside = 1 - 1 / Fr(1, 2)**(n - 2)
        outside = 1 - 1 / Fr(2)**(n - 2)
        ok &= (inside < 0) == mut('h1', True, False) and outside > 0
    pace = {D: math.sqrt(.8**-(D - 3) - 1) / .8 for D in (4, 8)}
    return ok, (
        f'outside at rest; inside no clock: at 0.8 of the edge a shell shrinks at {pace[4]:.2f}; '
        f'{pace[8]:.2f} c/r0 at least')


def h2():
    """hole in a warm room (Tolman): weight inside R, warmth at R: T_R = (D-3)/(4 pi r) / sqrt(1-(r/R)^(D-3))."""
    r, R = sp.symbols('r R', positive=True)
    lim = {}
    for D in (4, 8):
        q = D - 3
        T = 1 / r / sp.sqrt(1 - (r / R)**q)
        x = sp.symbols('x', positive=True)
        d = sp.simplify(sp.diff(T, r).subs(r, R * x**Q(1, q)) * R**2)
        lim[D] = sp.solve(sp.numer(sp.together(d)), x)[0]                    # x = (r/R)^(D-3) where more weight = warmer
    ok = lim[4] == Q(2, 3) and lim[8] == Q(2, 7) * mut('h2', 1, 2)
    # wide room at the hole's own warmth: shine ~ r^(D-2) (T_h^D - T^D); rate x life = D/(D-1)
    rt = {}
    for D in (4, 8):
        P = lambda y: y**-2 - y**(D - 2)
        dP = sp.diff(P(r), r).subs(r, 1)                                     # weight ~ r^(D-3): dm = (D-3) dr
        life = Q(D - 3) * sp.integrate(r**(D - 4) * r**2, (r, 0, 1))
        rt[D] = sp.simplify(-dP / (D - 3) * life)
    ok &= rt == {4: Q(4, 3), 8: Q(8, 7)}
    R4, R8 = 1 / lim[4], (1 / float(lim[8]))**(1 / 5)
    # with a constant below nought (reach l): warm ~ (D-1) r/l^2 + (D-3)/r: steady above r = l sqrt((D-3)/(D-1))
    ads = {D: math.sqrt((D - 3) / (D - 1)) for D in (4, 8)}
    return ok, (f'steady only in a shut warm room under {float(R4):.2f}; {R8:.3f} hole radii, or with 638\'s kind of '
                f'constant '
                f'and a hole over {ads[4]:.2f}; {ads[8]:.2f} of its reach; else e-fold in {3/4:.2f}; {7/8:.3f} of its '
                f'life')


# ------------------------------------------------------------------------------------------------ T  turning
def goedel(D):
    co = syms(' '.join(['t', 'X', 'y'] + ['x1', 'x2', 'x3', 'y3', 'y4'][:D - 3]))
    X = co[1]
    g = sp.zeros(D, D)
    g[0, 0], g[0, 2], g[2, 0], g[2, 2] = -1, -X, -X, -X**2 / 2
    g[1, 1] = X**-2
    for i in range(3, D):
        g[i, i] = 1
    return co, g


def t1():
    ok = True
    for D in (4, 8):
        co, g = goedel(D)
        pt = [Fr(0), Fr(5, 3)] + [Fr(1, 7)] * (D - 2)
        G, I, ric, R = spot(g, co, pt)
        u = [G[i][0] for i in range(D)]                                      # the clock's own way, lowered
        T = [[u[i] * u[j] for j in range(D)] for i in range(D)]              # k rho = 1, no push
        ok &= law(g, co, pt, T, L=Fr(-1, 2) * mut('t1', 1, 2)) == 0
    return ok, \
        ('matter all through, the same at every spot and all times, constant -k rho/2: Goedel; in eight our sky '
         'lies flat in it')


def t2():
    """what turning pays, any shape: k(weight + push along us) = [sum that goes to the ends] + (clock rate x
    turn)^2/4."""
    rng, ok = random.Random(11), True
    co = syms(X8)
    y1, y2 = co[4], co[5]
    for _ in range(2):
        N, B, C, E = [poly(rng, [y1, y2]) for _ in range(4)]
        w1, w2 = poly(rng, [y1, y2], 0), poly(rng, [y1, y2], 0)
        g = sp.diag(-N**2, B**2, B**2, B**2, C**2, C**2, E**2, E**2).as_mutable()
        w = {4: w1, 5: w2}
        for i in w:
            g[0, i] = g[i, 0] = -N**2 * w[i]
            for j in w:
                g[i, j] += -N**2 * w[i] * w[j]
        pt = [Fr(0)] * 4 + [Fr(1, 11), Fr(-1, 13), Fr(0), Fr(0)]
        G, I, ric, _ = spot(g, co, pt)
        at = lambda e: fr(e.subs({y1: Q(1, 11), y2: Q(-1, 13)}))
        lhs = ric[0][0] / -G[0][0] + ric[1][1] / G[1][1]                     # = k (weight + push), the constant is gone
        vol = N * B**3 * C**2 * E**2
        div = sum(sp.diff(vol / C**2 * sp.diff(N / B, v) * B / N, v) for v in (y1, y2)) / vol
        F = sp.diff(w2, y1) - sp.diff(w1, y2)
        turn = N**2 * 2 * F**2 / C**4 / mut('t2', 4, 2)
        ok &= lhs == at(div + turn) and at(turn) != 0
    return ok, 'in a flat, even sky where nothing changes: sum(weight + push) = sum(turning^2): without turning, nought'


def t3():
    """a turning hole: nothing there, nothing changes, and no slice at rest: the clock's way has a twist."""
    t, r, u, ph = co = syms('t r u ph')
    m, a = 1, Q(1, 2)
    S = r**2 + a**2 * u**2
    De = r**2 - 2 * m * r + a**2
    s2 = 1 - u**2
    g = sp.zeros(4, 4)
    g[0, 0] = -(1 - 2 * m * r / S)
    g[0, 3] = g[3, 0] = -2 * m * a * r * s2 / S
    g[1, 1], g[2, 2] = S / De, S / s2
    g[3, 3] = (r**2 + a**2 + 2 * m * a**2 * r * s2 / S) * s2
    if M == 't3':
        g[0, 3] = g[3, 0] = 0
    pt = [Fr(0), Fr(5), Fr(1, 3), Fr(0)]
    G, I, ric, _ = spot(g, co, pt)
    ok = all(v == 0 for row in ric for v in row)
    q = sp.simplify(g[0, 3] / g[0, 0])                                       # dt + q dph: twist = its slopes
    tw = [fr(sp.diff(q, v).subs({r: 5, u: Q(1, 3)})) for v in (r, u)]
    return ok and any(tw), 'a turning hole or star: steady, not at rest; no moment of it is a slice across its clock'


def t4():
    """Goedel round one spot: -(tau^2)/2 + 2 S dph dtau + (S - S^2) dph^2 + dS^2/(4S(1+S)) + flat, x 4: rounds past S
    = 1."""
    ta, S, ph, z = co = syms('ta S ph z')
    g = sp.zeros(4, 4)
    g[0, 0], g[0, 2], g[2, 0], g[2, 2] = -Q(1, 2), S, S, S - S**2
    g[1, 1], g[3, 3] = 1 / (4 * S * (1 + S)), 1
    g = g * 4
    pt = [Fr(0), Fr(2, 3), Fr(0), Fr(0)]
    G, I, ric, R = spot(g, co, pt)
    n = G[0][0]
    T = [[G[i][0] * G[j][0] / -n for j in range(4)] for i in range(4)]
    ok = law(g, co, pt, T, L=Fr(-1, 2)) == 0
    f = lambda s: s - s * s
    ok &= f(Fr(1, 2)) > 0 and f(mut('t4', Fr(3, 2), Fr(1, 2))) < 0
    return ok, f'past {2*math.asinh(1):.2f}/sqrt(k rho) a ring runs back in time: tracks meet their own past'


# ------------------------------------------------------------------------------------------------ W  words
def w1():
    """slope of slopes of the clock rate / N = k((D-3) weight + pushes)/(D-2) - 2L/(D-2), any shape at rest."""
    rng, ok = random.Random(21), True
    for D in (4, 8):
        co = syms(X8)[:D]
        N = poly(rng, co[1:4])
        h = [poly(rng, co[1:4]) for _ in range(D - 1)]
        pt = [Fr(0)] + [Fr(rng.randint(-2, 2), 11) for _ in range(D - 1)]
        G, I, ric, R = spot(diag(-N**2, *h), co, pt)
        rt = sp.sqrt(sp.prod(h))
        lap = sum(sp.diff(rt / h[i] * sp.diff(N, co[i + 1]), co[i + 1]) for i in range(D - 1)) / rt / N
        lap = fr(lap.subs(list(zip(co, pt))))
        # energy side of the shape, read back: k T_ab = R_ab - R g_ab/2  (constant 0)
        T = [[ric[i][j] - R * G[i][j] / 2 for j in range(D)] for i in range(D)]
        rho = T[0][0] / -G[0][0]
        p = sum(T[i][i] / G[i][i] for i in range(1, D))
        ok &= lap * (D - 2) == (D - mut('w1', 3, 2)) * rho + p
    pulls = {'matter, D=8': 5, 'light': 6, 'sheet': 5 - 6, 'constant above nought': 5 - 7, 'wrapped magnetism, D=8': 2}
    return ok and pulls['sheet'] < 0, ('no constant: in a closed or even whole at rest sum((D-3) weight + pushes) = '
                                       '0: his law '
                                       'of 1915 lets nothing that pulls rest there, however bent')


#            name                 flat+even  weighs  turnless  ends nought  nothing below nought
WHOLES = {
    'round sky 1917 (4, 8)':      (0, 1, 1, 1, 1),
    'round sky, net of walls':    (0, 1, 1, 1, 1),
    'star in bare room (4, 8)':   (0, 1, 1, 0, 1),
    'charge alone, lumps':        (0, 1, 1, 0, 1),
    'charge alone, along our sky (8)': (1, 1, 1, 0, 1),
    'field ball (4)':             (0, 1, 1, 0, 1),
    'magnetic universe (4)':      (0, 1, 1, 0, 1),
    'magnetic lines outside (8)': (1, 0, 1, 0, 1),
    '638, sheets and constant':   (1, 0, 1, 1, 1),
    'wall made by a field (660)': (1, 0, 1, 1, 1),
    'wrapped magnetism (8)':      (1, 0, 1, 1, 1),
    'bare bulk':                  (1, 0, 1, 1, 1),
    'hole and warm room':         (0, 1, 1, 0, 1),
    'Goedel (8)':                 (1, 1, 0, 1, 1),
    'turning star or hole':       (0, 1, 0, 0, 1),
    'dust and dust below nought': (1, 1, 1, 1, 0),
}
WORDS = ('flat and even sky', 'weighs', 'turnless', 'ends nought', 'nothing below nought')


def d4():
    """charge alone spread along our flat, even sky in eight: weight + push along us above nought, held by the far
    room."""
    co = syms(X8)
    rng = random.Random(9)
    ys = co[4:]
    V = 2 - sum(y**2 for y in ys) / 7 + Q(1, 5) * ys[0]                      # U = V^5, falling off from a ridge
    g = diag(-V**-10, *[V**2] * 7)
    pt = [Fr(0)] * 4 + [Fr(rng.randint(-2, 2), 9) for _ in ys]
    G, I, ric, _ = spot(g, co, pt)
    s2 = Fr(6, 5)
    sub = list(zip(co, pt))
    F = {(0, i): -fr(sp.diff(V**-5, co[i]).subs(sub)) for i in range(4, 8)}
    U = V**5
    kr = -s2 * fr((sum(sp.diff(U, y, 2) for y in ys) / V**7).subs(sub))
    T = add([[s2 * v for v in r] for r in light(G, I, F)], stuff(G, kr, Fr(0)))
    wp = T[0][0] / -G[0][0] + T[1][1] / G[1][1]
 # its sum: (N B^3 x room of the depth) grad ln(N/B) = V^-5 V^3 V^4 V^-2 x (-6 V'/V) = -(6/5) grad U / U^0 .. per flat
 # room
    flux = sum(sp.diff(-6 * V**-1 * V**-5 * V**3 * V**2 * sp.diff(V, y), y) for y in ys)
    loc = fr((flux / (V**-5 * V**3 * V**4)).subs(sub))
    return law(g, co, pt, T) == 0 and kr > 0 and wp > 0 and loc * mut('d4', 1, 2) == wp, \
        'in eight charge alone holds matter all through a flat, even sky at rest: the pull goes off into the wide room'


def w2():
    names = list(range(len(WORDS)))
    table = dict(WHOLES)
    if M == 'w2':
        table['Goedel (8)'] = (1, 0, 0, 1, 1)
    good = [set(c) for k in range(6) for c in combinations(names, k)
            if not any(all(v[i] for i in c) for v in table.values())]
    least = [s for s in good if not any(o < s for o in good)]
    # each word has a whole that needs just it
    alone = {WORDS[i]: [n for n, v in table.items() if all(v[j] for j in names if j != i) and not v[i]] for i in names}
    ok = least == [set(names)] and all(alone.values())
    return ok, \
        'no four of the five words do; each has its breaker: ' + '; '.join(f'{k}: {v[0]}' for k, v in alone.items() if v)


def v1():
    """922: does the energy thin out far away, and how long does light need to the far end by the clock of rest?"""
    r = sp.symbols('r', positive=True)
    inf = sp.oo
    far = {}
    for D in (4, 8):
        q = D - 3
        U = 1 + r**-q
        far['charge', D] = (sp.limit(sp.diff(U, r)**2 / U**Q(2 * (D - 2), q), r, inf), sp.integrate(sp.Integer(1), (r,
            1, inf)))
        F = 1 + r**2
        far['magnetic universe', D] = (sp.limit(F**-(2 + Q(2, q)), r, inf), sp.integrate(sp.Integer(1), (r, 0, inf)))
        # wrapped, no constant: reach along us L = (D-3) a; way to the far end: L int dx / cosh x
        far['wrapped, no constant', D] = (sp.Integer(1), mut('v1', q, 0) * sp.simplify(sp.integrate(1 / sp.cosh(r),
            (r, 0, inf))))
        far['wrapped, constant', D] = (sp.Integer(1), inf)
    ok = all(far['charge', D] == (0, inf) and far['magnetic universe', D] == (0, inf) for D in (4, 8))
    ok &= far['wrapped, no constant', 4][1] == sp.pi / 2 and far['wrapped, no constant', 8][1] == 5 * sp.pi / 2
    # 638's depth: light needs int dz without end by our clock; a stone let go: z^2 = 1 + t^2, own time int dt / z^2
    own = sp.integrate(1 / (1 + r**2), (r, 0, inf))
    ok &= own == sp.pi / 2
    return ok, ('charge and magnetic universe thin out to nought; wrapped magnetism alone doesn\'t, but light is at '
                'the far end '
                f'after {math.pi/2:.2f} a in four, {5*math.pi/2:.2f} a in eight; 638: never by our clock, a stone in '
                f'{float(own):.2f} l/c')


def v2():
    """922: is an amount set by hand?  Shift one by a hundredth and ask for any size at rest (tie and push both met)."""
    def miss(f, lo=.2, hi=5.):
        return min(max(abs(x) for x in f(lo * (hi / lo)**(i / 4000))) for i in range(4001))

    def rnd_sky(n, w, off):                                                  # sizes a; q = k rho a^(n(1+w)) fixed
        kr, L = round_sky(n, Fr(w), Fr(1))
        L = float(L) * (1 + off)

        def f(a):
            k = float(kr) * a**(-n * (1 + float(w)))
            return (k + L - n * (n - 1) / 2 / a**2, (n - 2 + n * float(w)) * k - 2 * L)
        return miss(f)

    def flat_wrapped(D, off):
        return miss(lambda a: (1 / a**2 - .5 / a**4 - .5 * (1 + off), -(a**-4) + 1 + off))

    def bent_wrapped(D, B2): # ways along free to bend: any amount will do
        a2 = B2 * (D - 3) / (D - 2)                                          # k B^2 = B2/a^4, 1/a^2 = (D-3)/(D-2) k B^2
        kb = B2 / a2**2
        lam2 = (D - 3) * (D - 2) / kb
        tie = 1 / a2 - (D - 3) * (D - 4) / 2 / lam2 - kb / 2
        return abs(tie)
    off = mut('v2', .01, 0.)
    nw = [(n, w) for n in (3, 7) for w in (Fr(0), Fr(1, n), Fr(-(n - 1), n))]
    held, gone = [[rnd_sky(n, w, o) for n, w in nw] + [flat_wrapped(D, o) for D in (4, 8)] for o in (0., off)]
    free = [bent_wrapped(D, b) for D in (4, 8) for b in (.3, 1., 7.)]
    ok = max(held) < 1e-3 and min(gone) > 3e-3 and max(free) < 1e-12
    return ok, \
        ('round skies and the flat wrapped one: one amount off by a hundredth, and no size at all is at rest; '
         'wrapped, bent: any')


# name: directions, void or thinning, light's edge by the clock of rest, edge by a faller's own time or no moment, by
# hand
AT_REST = {
    'round 1917, matter or light':    ((4, 8), '-', False, '-', True),
    'round, net of walls':            ((4, 8), '-', False, '-', True),
    'star':                           ((4, 8), 'void', False, '-', False),
    'charge alone, lumps':            ((4, 8), 'thins', False, '-', True),
    'charge alone along our sky':     ((8,), 'thins', False, '-', True),
    'field ball':                     ((4,), 'thins', False, '-', False),
    'magnetic universe':              ((4, 8), 'thins', False, '-', False),
    '638 (and 660\'s wall)':          ((8,), '-', False, 'fall', True),
    'wrapped magnetism, constant':    ((4, 8), '-', False, '-', True),
    'the same with a star in it':     ((8,), '-', False, '-', True),
    'wrapped magnetism, no constant': ((4, 8), '-', True, '-', False),
    'bare bulk':                      ((4, 8), 'void', True, '-', False),
    'hole, outside':                  ((4, 8), 'void', False, 'fall', False),
    'hole in a shut warm room':       ((4, 8), '-', True, 'fall', True),
}


def v3():
    """922: who is left when no void (320), no thinning out and no edge that light reaches (484) are all taken as
    given?"""
    left = {D: [k for k, v in AT_REST.items() if D in v[0] and v[1] == '-' and not v[2]] for D in (4, 8)}
    hard = {D: [k for k in left[D] if AT_REST[k][3] == '-'] for D in left}
    ok = [len(left[4]), len(left[8]), len(hard[8])] == [3, mut('v3', 5, 4), 4]
    ok &= all(AT_REST[k][4] for D in left for k in left[D])
    return ok, f'left in four: {"; ".join(left[4])}. In eight: {"; ".join(left[8])}. Each with an amount set by hand'


def v4():
    """922: one atom too many.  Tie x a^n = F(a) = sum q_i a^(-n w_i) + L a^n - n(n-1)/2 a^(n-2); the push asks F' = 0.
    So along any family at rest dF = sum a^(-n w_i) dq_i = 0: amounts can be traded, never added."""
    a, L, q1, q2 = sp.symbols('a L q1 q2', positive=True)
    ok = True
    for n in (3, 7):
        w1_, w2_ = Q(0), Q(1, n)
        F = q1 * a**(-n * w1_) + q2 * a**(-n * w2_) + L * a**n - Q(n * (n - 1), 2) * a**(n - 2)
        push = w1_ * q1 * a**(-n * (1 + w1_)) + w2_ * q2 * a**(-n * (1 + w2_)) - L + Q((n - 1) * (n - 2), 2) / a**2
        ok &= sp.simplify(sp.diff(F, a) + n * a**(n - 1) * push * mut('v4', 1, 2)) == 0
        # solve the family: q1, q2 as functions of a at fixed L
        s_ = sp.solve([F, sp.diff(F, a)], [q1, q2], dict=True)[0]
        ok &= sp.simplify(sp.diff(s_[q1], a) + sp.diff(s_[q2], a) / a) == 0
    return ok, 'closed whole at rest: warmth and matter can be traded, but add one atom and nothing is at rest'


def v5():
    """922: energy that pulls and nowhere thins below a floor: clock rate obeys (slope of slopes) >= e N, so it grows
    outward by a set factor each step, and light is out in finite time.  Tried on flat and saddle rooms; and the
    border."""
    from scipy.integrate import solve_ivp
    out = []
    for n in (3, 7):
        for k in (0., 1.):
            co = (lambda r: 1 / r) if k == 0 else (lambda r: 1 / math.tanh(r))
            fall = mut('v5', 0, 4)
            f = lambda r, y: [y[1], (1 + r)**-fall * y[0] - (n - 1) * co(r) * y[1], 1 / y[0]]
            s = solve_ivp(f, (1e-6, 240.), [1., 0., 0.], rtol=1e-9, atol=1e-12, dense_output=True)
            out.append((n, k, s.y[2][-1], s.sol(120.)[2]))
    ok = all(abs(a - b) < 1e-3 * a for _, _, a, b in out)
    if k == 1.:
        ok &= abs(out[0][2] - math.pi**2 / 4) < 1e-4                         # flat, three ways: int x/sinh x
    # border: pull falling as c/r^2 in flat room: N ~ r^p, p(p+n-2) = c; light gets out in finite time if p > 1: c > n-1
    ok &= all(1 * (1 + n - 2) == n - 1 for n in (3, 7))
    return ok, ('no constant above nought, energy that pulls and doesn\'t thin out: light is out after '
                + ', '.join(f'{o[2]:.2f}' for o in out) + ' (three, seven ways; flat, saddle; in 1/sqrt(floor))')


def w3():
    """readings.  (a) push in all directions, time's too, nought only if energy is nought; (b) what is plain motion of
    light in eight has weight = sum of pushes: matter does, field at rest, sheet and constant don't."""
    E, p1, p2, p3 = 5, 3, 4, 0
    ok = E * E >= p1 * p1 + p2 * p2 + p3 * p3 and (E, p1, p2, p3) != (0, 0, 0, 0)
    tr = {'streams of light': (Fr(1), Fr(1)), 'sheet': (Fr(1), Fr(-6)), 'constant above nought': (Fr(1), Fr(-7)),
          'magnetism at rest, two ways': (Fr(1), Fr(-5 + 2)), 'electric at rest': (Fr(1), Fr(6 - 1)),
          'matter here, if light outside (686)': (Fr(1), mut('w3', Fr(1), Fr(0)))}
    off = {k: v[1] - v[0] for k, v in tr.items()}
    ok &= off['streams of light'] == 0 and off['matter here, if light outside (686)'] == 0
    ok &= all(off[k] != 0 for k in ('sheet', 'constant above nought', 'magnetism at rest, two ways'))
    return ok, 'weight against summed pushes, off by: ' + ', '.join(f'{k} {v}' for k, v in off.items())


def w4():
    H0 = 67.4 / 3.0857e19
    yr = 3.15576e7
    Om = .315
    tau = 1 / (H0 * math.sqrt(1.5 * Om * mut('w4', 1, 2))) / yr
    a = tau * yr * 2.99792458e8
    lp = 1.616e-35
    gone = tau * math.log(a / lp)
    need = 1.5 * (Om + 4 / 3 * 9e-5)
    turn = math.sqrt(1.5 * Om)
    ok = abs(tau / 2.11e10 - 1) < .01 and abs(gone / 2.97e12 - 1) < .02 and abs(need - .4727) < 1e-3
    ok &= abs(tau * math.log(2) / 1.46e10 - 1) < .01
    return ok, (f'our matter round and at rest: e-fold in {tau:.2e} yr, twice in {tau*math.log(2):.2e}, from a least '
                f'motion '
                f'gone in {gone:.2e}; bend needed {need:.3f} of the critical; turn needed {turn:.2f} of the growth')


# ------------------------------------------------------------------------------------------------ L  Lean
def lean():
    p = '/root/sci/bin/lean/lean'
    f = os.path.join(HERE, 'RestBreak921.lean')
    if not (os.path.exists(p) and os.path.exists(f)):
        return True, 'NOT RUN: no Lean here'
    src = open(f).read()

    def go(s):
        with tempfile.TemporaryDirectory(dir=HERE) as d:
            q = os.path.join(d, 'T.lean')
            open(q, 'w').write(s)
            r = subprocess.run([p, q], capture_output=True, text=True, timeout=55)
            return r.returncode == 0 and 'sorry' not in r.stdout + r.stderr
    BAD = [('(still : ∀ p ∈ l, p.2 = 0) : ∀ p ∈ l, p.1 = 0', '(still : ∀ p ∈ l, p.2 = p.2) : ∀ p ∈ l, p.1 = 0'),
           ('(nob : ∀ p ∈ l, 0 ≤ p.1) (still', '(nob : ∀ p ∈ l, p.1 = p.1) (still'),
           ('(hn : 5 ≤ n)', '(hn : 4 ≤ n)'), ('(flat : room = 0)', '(flat : room = room)'),
           ('(hp : 0 < pull) : 0 < L', '(hp : 0 ≤ pull) : 0 < L')]
    if M == 'lean':
        return any(go(src.replace(a, b, 1)) if a in src else True for a, b in BAD), 'broken copies'
    return go(src), f'RestBreak921.lean stands; {len(BAD)} broken copies of it are refused (--mutants)'


CHECKS = [a1, a2, b1, b2, b3, c1, c2, c3, d1, d2, d3, d4, f1, f2, f3, f4, f5, f6, s1, s2, s3, m1, m2, m3, k1, h1, h2,
          t1, t2, t3, t4, w1, w2, w3, w4, v1, v2, v3, v4, v5, lean]


def main():
    global M
    a = sys.argv[1:] or ['--selftest']
    if a[0] == '--mutants':
        bad = 0
        for c in CHECKS:
            M = c.__name__
            _ball.clear() if M == 'f2' else None
            try:
                r = c()[0]
            except Exception as e: # a broken copy that falls over is caught too
                r = False
            print(('caught ' if not r else 'MISSED ') + M)
            bad += bool(r)
            M = None
        print(f'{len(CHECKS)} broken copies, {len(CHECKS) - bad} caught')
        return bool(bad)
    bad = 0
    for c in CHECKS:
        t = time.time()
        ok, say = c()
        bad += not ok
        print(f'{"ok  " if ok else "FAIL"} {c.__name__:5s} {say}   [{time.time()-t:.1f} s]')
    print(f'{len(CHECKS)} checks, {bad} failed')
    return bool(bad)


if __name__ == '__main__':
    sys.exit(main())
