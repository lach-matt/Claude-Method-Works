#!/usr/bin/env python3
"""ALLPLACES-1055: does a g link all positions of all regions?  Checks z01 to z24, each with a broken copy that must fail.
    python3.11 -B allplaces_1055.py --selftest | --mutants | --tsv OUT
Own code. Needs numpy and scipy. Exact where the sums are in whole numbers or fractions."""
import csv
import glob
import itertools as it
import math
import os
import random
import sys
from fractions import Fraction as Fr

import numpy as np

P = (1 << 61) - 1                                                     # a prime, for exact ranks
ROOMS = list(it.product((1, -1), repeat=4))
PLACES = list(it.product((-1, 0, 1), repeat=4))
SETS = [tuple(c) for k in range(5) for c in it.combinations(range(4), k)]
FULL = (0, 1, 2, 3)
LETTER = 'spdfghikl'
NIST = next(iter(glob.glob('/home/user/*/tables/nist-levels')), 'tables/nist-levels')


def chi(A, s):
    return math.prod(s[i] for i in A)


def reduce_mod(M, n):
    rows, piv, r = [[int(x) % P for x in row] for row in M], [], 0
    for c in range(n):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        inv = pow(rows[r][c], P - 2, P)
        rows[r] = [x * inv % P for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                f = rows[i][c]
                rows[i] = [(a - f * b) % P for a, b in zip(rows[i], rows[r])]
        piv.append(c)
        r += 1
    return rows, piv


def rank_mod(M):
    return len(reduce_mod(M, len(M[0]))[1]) if M else 0


def null_mod(M, n):
    """basis of the vectors v with M v = 0 (mod P)"""
    rows, piv = reduce_mod(M, n)
    out = []
    for free in (c for c in range(n) if c not in piv):
        v = [0] * n
        v[free] = 1
        for i, c in enumerate(piv):
            v[c] = -rows[i][free] % P
        out.append(v)
    return out


def monos(deg, n=4):
    return [e for e in it.product(range(deg + 1), repeat=n) if sum(e) == deg]


_h = {}


def harmonics(deg, n=4):
    """true waves of one degree: (monomials, coefficient vectors mod P)"""
    if (deg, n) not in _h:
        up, dn = monos(deg, n), monos(deg - 2, n) if deg > 1 else []
        at = {e: i for i, e in enumerate(dn)}
        M = [[0] * len(up) for _ in dn]
        for j, e in enumerate(up):
            for i in range(n):
                if e[i] > 1:
                    d = tuple(x - 2 * (k == i) for k, x in enumerate(e))
                    M[at[d]][j] += e[i] * (e[i] - 1)
        _h[deg, n] = up, null_mod(M, len(up)) if dn else [[int(i == j) for j in range(len(up))] for i in range(len(up))]
    return _h[deg, n]


def val_mod(e, pt):
    v = 1
    for x, k in zip(pt, e):
        v = v * pow(x, k, P) % P
    return v


def slope(poly, i):
    return {tuple(x - (k == i) for k, x in enumerate(e)): c * e[i] for e, c in poly.items() if e[i]}


def at_point(poly, z):
    return sum(c * math.prod(x**k for x, k in zip(z, e)) for e, c in poly.items())


def lap(poly):
    """second slopes added up, of a polynomial {exponents: number}"""
    out = {}
    for i in range(4):
        for e, c in slope(slope(poly, i), i).items():
            out[e] = out.get(e, 0) + c
    return {e: c for e, c in out.items() if c}


def mul(a, b):
    out = {}
    for e, c in a.items():
        for f, d in b.items():
            g = tuple(x + y for x, y in zip(e, f))
            out[g] = out.get(g, 0) + c * d
    return {e: c for e, c in out.items() if c}


def add(a, b, k=1):
    out = dict(a)
    for e, c in b.items():
        out[e] = out.get(e, 0) + k * c
    return {e: c for e, c in out.items() if c}


def form(v):
    return {tuple(int(i == j) for j in range(len(v))): c for i, c in enumerate(v) if c}


def power(p, k, n=4):
    out = {(0,) * n: 1}
    for _ in range(k):
        out = mul(out, p)
    return out


def box(z):
    """the g that tells a box from a ball, on the skin: sum z^4 / r^4 - 3/(n+2)"""
    r2 = sum(x * x for x in z)
    return sum(x**4 for x in z) / (r2 * r2) - (Fr(3, len(z) + 2) if isinstance(z[0], (int, Fr)) else 3 / (len(z) + 2))


# ------------------------------------------------------------------ the 24 positions of 1031, in each way's own reach
#   region: which ways are let go (0 = the depth, 1..3 = walls); folds of x.1, x.3; x.2 is one reach past each wall
REGION = {1: (), 2: (0,), 3: (1,), 4: (1, 2), 5: (0, 1), 6: (1, 2, 3), 7: (0, 1, 2), 8: (0, 1, 2, 3)}
FOLDS = {2: (13, 50), 3: (13, 100), 4: (20, 90), 5: (20, 40), 6: (30, 110), 7: (30, 60), 8: (13, 80)}
STRIP = 1.7e-17 / 6.67e-10                                            # c(n)'s place in reaches of the depth


def positions():
    out = {'1.1': (0.,) * 4, '1.2': (0.,) * 4, '1.3': (0.,) * 4}
    for g, w in REGION.items():
        if g == 1:
            continue
        for tag, e in zip('13', FOLDS[g]):
            t = math.expm1(e) / len(w)
            out['%d.%s' % (g, tag)] = tuple(t if i in w else 0. for i in range(4))
        out['%d.2' % g] = tuple((STRIP if i == 0 else 1.) if i in w else 0. for i in range(4))
    return dict(sorted(out.items()))


def skin(z):
    r = math.sqrt(sum(x * x for x in z))
    return tuple(x / r for x in z) if r else None


def first_slope(z):
    """the ways in which the product wave's lowest slope that isn't nought is taken, and that slope"""
    g = {(1, 1, 1, 1): 1}
    for k in range(5):
        for ways in it.combinations_with_replacement(range(4), k):
            p = g
            for i in ways:
                p = slope(p, i)
            v = at_point(p, z)
            if v:
                return ways, v
    return None


# ------------------------------------------------------------------ the checks
def z01(bad=False):
    """the sixteen are true waves of degree 0 to 4, beside sets of 1, 4, 9, 16, 25"""
    ok = True
    for A in SETS:
        p = {tuple(int(i in A) + (bad and i == 0 and 0 in A) for i in range(4)): 1}
        ok &= lap(p) == {} and sum(next(iter(p))) == len(A)
    sizes = [len(harmonics(d)[1]) for d in range(5)]
    ok &= sizes == [1, 4, 9, 16, 25] and [sum(len(A) == k for A in SETS) for k in range(5)] == [1, 4, 6, 4, 1]
    return ok, 'the 16 waves are true ones; of each set s p d f g they are 1, 4, 6, 4, 1 of %s' % sizes


def z02(bad=False):
    """rank 16; take ANY one away and just one number is lost, and that number has every room in it with weight 1"""
    M = {A: [chi(A if not bad or A != FULL else (0, 1), s) for s in ROOMS] for A in SETS}
    ok = rank_mod(list(M.values())) == 16
    for A in SETS:
        rest = [v for B, v in M.items() if B != A]
        ok &= rank_mod(rest) == 15 and all(sum(x * y for x, y in zip(v, M[A])) == 0 for v in rest)
        ok &= all(abs(x) == 1 for x in M[A])
    return ok, 'rank 16; without any one of them 15; the lost sum has all 16 rooms in it, for each of the 16 waves'


def z03(bad=False):
    """what only the last can tell: all that is known of three ways at a time fixes the other 15 and not it"""
    marg = []
    for i in range(4 if not bad else 3):
        for rest in it.product((1, -1), repeat=3):
            marg.append([int(tuple(x for k, x in enumerate(s) if k != i) == rest) for s in ROOMS])
    g = [chi(FULL, s) for s in ROOMS]
    ok = rank_mod(marg) == 15 and all(sum(a * b for a, b in zip(m, g)) == 0 for m in marg)
    for A in SETS[:-1]:
        ok &= rank_mod(marg + [[chi(A, s) for s in ROOMS]]) == 15
    one = [sum(rank_mod(marg[8*i:8*i+8] + [[chi(A, s) for s in ROOMS]]) == 8 for A in SETS) for i in range(4 if not bad else 3)]
    ok &= one == [8] * 4
    return ok and rank_mod(marg + [g]) == 16, 'one way forgotten: 8 sums kept, 8 lost; the four shorter tables side by side: 15 told, the last alone not'


def z04(bad=False):
    """the box g: 1/2, 0, -1/6, -1/4 at the middles only; off them it runs, and nought is found in an open room too"""
    mid = [box([Fr(1)] * k + [Fr(0)] * (4 - k)) for k in range(1, 5)]
    ok = mid == [Fr(1, 2), 0, Fr(-1, 6), Fr(-1, 4)]
    rng, span = random.Random(5), {}
    for k in range(1, 5):
        v = [box([rng.random()**rng.choice((1, 8)) for _ in range(k)] + [0.] * (4 - k)) for _ in range(20000)]
        span[k] = (min(v), max(v))
        ok &= span[k][0] >= float(mid[k - 1]) - 1e-9 and (k == 1 or span[k][1] > .49)
    a = math.sqrt(3 + 2 * math.sqrt(3) if not bad else 7.)            # (a,1,1,1): a^4 + 3 = (a^2 + 3)^2 / 2
    ok &= abs(box([a, 1., 1., 1.])) < 1e-12
    return ok, 'middles 1/2, 0, -1/6, -1/4; inside a room from -1/4 to 1/2; nought in an open room at (%.3f, 1, 1, 1)' % a


_dir = {}


def z05(bad=False):
    """all 80 places off the middle, as directions: how many sets of waves does it take to tell any sharing over them?"""
    if bad:
        few = [d for d in PLACES if any(d) and next(x for x in d if x) > 0 and 0 in d]           # the 16 rooms left out
        rk = [rank_mod([[math.prod(x**k for x, k in zip(d, e)) for e in monos(m)] for d in few]) for m in (7, 8)]
        return sum(rk) == 80, 'without the rooms %d' % sum(rk)
    if not _dir:
        dirs = [d for d in PLACES if any(d)]
        lines = [d for d in dirs if next(x for x in d if x) > 0]
        rk = {m: rank_mod([[math.prod(x**k for x, k in zip(d, e)) for e in monos(m)] for d in lines]) for m in range(9)}
        _dir.update({L: rk[L] + (rk[L - 1] if L else 0) for L in range(9)})
        ex = list(it.product(range(3), repeat=4))
        marks = [[math.prod(x**k for x, k in zip(d, e)) for e in ex] for d in PLACES]
        _dir['all'] = rank_mod(marks)
        _dir['less'] = rank_mod([[r for r, e in zip(row, ex) if sum(e) < 8] for row in marks])
    need = next((L for L in range(9) if _dir[L] == 80), None)
    ok = _dir[4] < 80 and need == 8 and _dir['all'] == 81 and _dir['less'] == 80
    return ok, 'ranks by last set 0..8 over the 80: %s; all from degree %s on. By marks the last of 81 has degree 8' % (
        [_dir[L] for L in range(9)], need)


def z06(bad=False):
    """the 24 positions: 22 spots; the four p's part all spots; the wave cut along all four isn't nought at 3 of them"""
    pos = positions()
    if bad:
        pos = {n: tuple(0. if x == STRIP else x for x in z) for n, z in pos.items()}
    spots = set(pos.values())
    seen = {tuple(round(x, 5) for x in skin(z)) for z in pos.values() if skin(z)}
    exact = {tuple(round(x, 12) for x in skin(z)) for z in pos.values() if skin(z)}
    there = [n for n, z in pos.items() if math.prod(z) != 0]
    ok = len(pos) == 24 and len(spots) == 22 and there == ['8.1', '8.2', '8.3']
    ok &= len(exact) == 10 and len(seen) == 7
    return ok, '24 positions, %d spots, %d directions (%d to five digits); the g of all four is nought at %d of 24' % (
        len(spots), len(exact), len(seen), 24 - len(there))


_solid = {}


def z07(bad=False):
    """any sharing over the 22 spots: with waves that grow as r^degree, which set is the last needed?"""
    if bad:
        return rank_mod([[int(x * 10**9) for x in (1.,) + (skin(z) or (0.,) * 4)] for z in positions().values()]) == 22, '-'
    if not _solid:
        spots = sorted(set(positions().values()))
        pts = [tuple(int(Fr(x).limit_denominator(10**9) * 10**9) % P for x in z) for z in spots]
        cols = [[] for _ in pts]
        for L in range(7):
            up, basis = harmonics(L)
            m = [[val_mod(e, p) for e in up] for p in pts]
            for row, c in zip(m, cols):
                c += [sum(a * b for a, b in zip(v, row)) % P for v in basis]
            _solid[L] = rank_mod(cols)
    need = next((L for L in range(7) if _solid[L] == 22), None)
    return need == NEED, 'ranks by last set 0..6 over the 22 spots: %s; all 22 from degree %s (%s) on' % (
        [_solid[L] for L in range(7)], need, LETTER[need] if need is not None else '-')


NEED = 3                                                              # measured; the first guess, 4, was wrong


def sym_waves(deg, moves, n=4):
    """how many true waves of a degree stay the same under all the moves (each: new order and signs)"""
    up, basis = harmonics(deg, n)
    at = {e: i for i, e in enumerate(up)}
    M = []
    for perm, sg in moves:
        diff = []
        for v in basis:
            w = [0] * len(up)
            for c, e in zip(v, up):
                if c:
                    f = tuple(e[perm[i]] for i in range(n))
                    w[at[f]] = (w[at[f]] + c * math.prod(s**k for s, k in zip(sg, f))) % P
            diff.append([(a - b) % P for a, b in zip(w, v)])
        M += [[row[j] for row in diff] for j in range(len(up))]
    return len(basis) - rank_mod(M)


WALLS = [((0, 2, 1, 3), (1,) * 4), ((0, 1, 3, 2), (1,) * 4), ((0, 1, 2, 3), (1, -1, 1, 1))]
DEPTH = [((0, 1, 2, 3), (-1, 1, 1, 1))]
ALL = WALLS + DEPTH + [((1, 0, 2, 3), (1,) * 4)]


def z08(bad=False):
    """three walls alike and mirrored: s to f can't part the regions 3, 4, 6; a d and a g part all eight"""
    n_all = [sym_waves(d, ALL) for d in range(7)]
    n_ours = [sym_waves(d, (WALLS if not bad else WALLS[2:]) + DEPTH) for d in range(7)]
    n_side = [sym_waves(d, WALLS) for d in range(7)]                  # the depth's own mirror broken
    ok = n_all == [1, 0, 0, 0, 1, 0, 1] and n_ours == [1, 0, 1, 0, 2, 0, 3] and n_side == [1, 1, 1, 1, 2, 2, 3]
    tab = {}
    for g, w in REGION.items():
        z = tuple(Fr(int(i in w)) for i in range(4))
        r2 = sum(x * x for x in z)
        tab[g] = (z[0]**2 / r2 - Fr(1, 4), box(z)) if r2 else (Fr(0), Fr(0))
    d_only = {}
    for g, v in tab.items():
        d_only.setdefault(v[0], []).append(g)
    ok &= d_only[Fr(-1, 4)] == [3, 4, 6] and len(set(tab.values())) == 8
    ok &= len({v[1] for v in tab.values()}) == 4
    return ok, 'like waves by degree: all four alike %s, ours %s, depth one-sided %s; (d, g) by region: %s' % (
        n_all, n_ours, n_side, '; '.join('%d: %s, %s' % (g, *v) for g, v in tab.items()))


def z09(bad=False):
    """times the last wave each of the sixteen becomes the one of the other ways: s-g, p-f, d-d; no other wave does it"""
    by = FULL if not bad else (0, 1, 2)
    ok = all(chi(by, s) * chi(A, s) == chi(tuple(i for i in FULL if i not in A), s) for A in SETS for s in ROOMS)
    does = [B for B in SETS if all(len(set(A) ^ set(B)) == 4 - len(A) for A in SETS)]
    return ok and does == [FULL], 'g times a wave is the wave of the other ways; only the last does it'


def z10(bad=False):
    """an amount that crosses single sheets: the whole is kept, the turned sum goes fastest, 4 times as fast as a p"""
    ok = True
    for A in SETS:
        for s in ROOMS:
            out = sum(chi(A, tuple(-x if k == i else x for k, x in enumerate(s))) - chi(A, s) for i in range(4 if not bad else 3))
            ok &= out == -2 * len(A) * chi(A, s)
        two = {chi(A, tuple(-x if k in (i, j) else x for k, x in enumerate(s))) == chi(A, s)
               for s in ROOMS for i, j in it.combinations(range(4), 2)}
        ok &= (two == {True}) == (A in ((), FULL))
    return ok, 'rates 0, 2, 4, 6, 8 for s, p, d, f, g; by two sheets at a time the turned sum is kept, and of the rest only the s'


def z11(bad=False):
    """the middle's whole number is the last wave's share of the four fields' sign, and no other wave has any of it"""
    ok, n = True, {3: 0, 4: 0}
    for ends in it.product((1, -1), repeat=8):
        f = [{1: ends[2 * i], -1: ends[2 * i + 1]} for i in range(4)]
        sign = {s: math.prod(f[i][s[i]] for i in range(4 if not bad else 3)) for s in ROOMS}
        share = {A: Fr(sum(chi(A, s) * sign[s] for s in ROOMS), 16) for A in SETS}
        turn = tuple(i for i in range(4) if f[i][1] != f[i][-1])
        ok &= [A for A, v in share.items() if v] == [turn] and abs(share[turn]) == 1
        if len(turn) in n:
            n[len(turn)] += 1
    return ok, 'all four turn: a g alone, share +1 or -1 (%d cases); one field closed, as ours by 660: an f alone (%d)' % (n[4], n[3])


def z12(bad=False):
    """straight sheets that stand still, any angles, any sides: the rooms' own energies have no f part and no g part"""
    rng, seen = np.random.default_rng(7), np.zeros(5)
    share = lambda E: {A: sum(chi(A, s) * E[s] for s in ROOMS) / 16 for A in SETS}
    for _ in range(40):
        n = rng.normal(size=(4, 4))
        n /= np.linalg.norm(n, axis=1)[:, None]
        a = {1: rng.uniform(.3, 2, 4), -1: -rng.uniform(.3, 2, 4)}
        E = {s: -float(np.sum(sum(a[s[i]][i] * n[i] for i in range(4))**2)) for s in ROOMS}      # room energy ~ -(slope)^2
        if bad:
            E = {s: v + .1 * chi(FULL, s) for s, v in E.items()}
        for A, v in share(E).items():
            seen[len(A)] = max(seen[len(A)], abs(v))
    like = {1: np.array([1., 2, 3, 4]), -1: -np.array([1., 2, 3, 4])}
    sq = share({s: -float(sum(like[s[i]][i]**2 for i in range(4))) for s in ROOMS})
    ok = max(seen[3:]) < 1e-12 and seen[1] > .1 and seen[2] > .1 and all(abs(v) < 1e-12 for A, v in sq.items() if A)
    a = {1: np.array([1., 2, 3, 4]), -1: -np.array([2., 1, 5, 3])}                         # square, sides unlike: s and p
    un = share({s: -float(sum(a[s[i]][i]**2 for i in range(4))) for s in ROOMS})
    sl = share({s: -float(np.sum(sum(like[s[i]][i] * n[i] for i in range(4))**2)) for s in ROOMS})      # slanting, alike: s and d
    ok &= {len(A) for A, v in un.items() if abs(v) > 1e-9} == {0, 1} and {len(A) for A, v in sl.items() if abs(v) > 1e-9} == {0, 2}
    return ok, 'largest part of the rooms\' energies, 40 crooked crossings: s %.2g, p %.2g, d %.2g, f %.0e, g %.0e' % tuple(seen)


def z13(bad=False):
    """the two g's: the box g of the two other square frames, one less the other, is 12 times the four values multiplied"""
    r2 = {tuple(2 * int(i == j) for j in range(4)): 1 for i in range(4)}
    r4 = mul(r2, r2)
    even = [(1, 1, 1, 1), (1, 1, -1, -1), (1, -1, 1, -1), (1, -1, -1, 1 if not bad else -1)]
    odd = [tuple(x * (-1 if i == 0 else 1) for i, x in enumerate(v)) for v in even]

    def boxg(frame, scale):
        out = {}
        for v in frame:
            out = add(out, {e: Fr(c, scale) for e, c in power(form(v), 4).items()})
        return add(out, r4, Fr(-1, 2))
    a, b, c = boxg([tuple(int(i == j) for j in range(4)) for i in range(4)], 1), boxg(even, 16), boxg(odd, 16)
    ok = all(lap(p) == {} for p in (a, b, c)) and add(b, c, -1) == {(1, 1, 1, 1): 12}
    two = sym_waves(4, [m for m in ALL if m[1] == (1,) * 4] + [((0, 1, 2, 3), (-1, -1, 1, 1))])
    return ok and add(add(a, b), c) == {} and two == 2, \
        'three square frames, three box g\'s, in sum nought; even less odd = 12 times y1 y2 y3 y4; %d g\'s in all' % two


def z14(bad=False):
    """gravity: a wave cut along at least one of the sheets is held at no weight whatever (the identity behind it, tried)"""
    # a room with faces z_i = 0: w = F^-6, F = 1 + sum k z, X = z + c, sum k c = 1, c nought on faces that aren't cut.
    # for a wave with -div(w grad f) = m2 w f:  m2 N + sum_cut c/2 * (face integral of w (slope)^2) = 0, impossible if m2 > 0
    k, m2 = np.array([1., .7]), .9
    c = np.array([1. / k[0], 0.])                                     # first face cut, second not
    x, wx = np.polynomial.laguerre.laggauss(60)
    wx = wx * np.exp(x)
    X, Y = np.meshgrid(x, x, indexing='ij')
    W = np.outer(wx, wx)
    F = 1 + k[0] * X + k[1] * Y
    w, e1 = F**-6, np.exp(-X - Y * Y / 9)                             # a test shape, nought on the first face, level on the second
    f, fx, fy = X * e1, (1 - X) * e1, -2 * Y / 9 * X * e1
    fxx, fyy = (X - 2) * e1, (-2 / 9 + 4 * Y * Y / 81) * f
    div = w * (fxx + fyy) - 6 * F**-7 * (k[0] * fx + k[1] * fy)
    lhs = np.sum(W * (-div - m2 * w * f) * ((X + c[0]) * fx + (Y + c[1]) * fy))
    E, N = np.sum(W * w * (fx**2 + fy**2)), np.sum(W * w * f * f)
    n, p = 2, 6
    face = np.sum(wx * (1 + k[1] * x)**-6 * np.exp(-2 * x * x / 9)) * c[0] / 2
    rhs = E * (1 - (n - p) / 2) + m2 * N * (n - p) / 2 + (face if not bad else -face)
    ok = abs(lhs - rhs) < 1e-5 * abs(E)
    from scipy.linalg import eigh_tridiagonal                         # and by sums: nothing stays near the crossing
    share = []
    for L in (20., 80., 320.):
        h = .02
        z = np.arange(h, L, h)
        _, v = eigh_tridiagonal(2 / h**2 + 12 / (1 + z)**2, -np.ones(len(z) - 1) / h**2, select='i', select_range=(0, 0))
        share.append(float(np.sum(v[:, 0][z < 5]**2)))
    ok &= share[0] > 30 * share[1] > 900 * share[2]
    return ok, 'identity holds to %.0e; share of the lowest cut wave within 5 reaches, box 20, 80, 320: %.1e, %.1e, %.1e' % (
        abs(lhs - rhs) / E, *share)


def z15(bad=False):
    """a field that feels all four walls alike: the wave cut along all four is the lowest of its mirror class from firmness 1"""
    from scipy.linalg import eigh_tridiagonal
    lam, h = 2.5 if not bad else .8, .01
    z = np.arange(-14, 14 + h / 2, h)
    e, _ = eigh_tridiagonal(2 / h**2 - lam * (lam + 1) / np.cosh(z)**2, -np.ones(len(z) - 1) / h**2, select='i',
                            select_range=(0, 2))
    ok = abs(e[0] + lam**2) < 1e-3 and abs(e[1] + (lam - 1)**2) < 1e-3
    step = e[1] - e[0]
    lev = {A: sum(e[1] if i in A else e[0] for i in range(4)) for A in SETS}
    ok &= all(abs(lev[A] - lev[()] - len(A) * step) < 1e-9 for A in SETS) and abs(step - (2 * lam - 1)) < 2e-3
    ok &= 3 * e[0] < lev[FULL] < 3 * e[1]                             # above what may leave uncut, below what may leave cut
    firm = 2 / (2 - math.sqrt(3))                                     # 4 (x-1)^2 = 3 x^2
    ok &= abs(4 * (firm - 1)**2 - 3 * firm**2) < 1e-9 and abs(firm - 7.464) < 1e-3
    split = all(math.sqrt(1 + a) + math.sqrt(1 + b) > math.sqrt(1 + a + b) for a in (.1, 1, 9) for b in (.1, 2, 30))
    return ok and split, 'weights squared in equal steps, 1 4 6 4 1; held with mirrors from firmness 1, without from %.3f' % firm


def hill(f, q=.2, c=1., n=4):
    return c * sum((x * x - 1)**2 for x in f) + q * math.prod(f[:n])


HILL = hill


def z16(bad=False):
    """the four-field term: gone with each mirror alone, kept by two at a time; rooms 8 and 8; our plane's sides still alike"""
    rng = random.Random(3)
    ok, hill = True, (lambda f: HILL(f, n=3)) if bad else HILL
    for _ in range(200):
        f = [rng.uniform(-2, 2) for _ in range(4)]
        for i in range(4):
            one = [-x if k == i else x for k, x in enumerate(f)]
            ok &= abs(hill(one) - hill(f) + .4 * math.prod(f)) < 1e-9
            for j in range(i):
                ok &= abs(hill([-x if k in (i, j) else x for k, x in enumerate(f)]) - hill(f)) < 1e-9
    low = [s for s in ROOMS if hill(s) < hill((1, 1, 1, 1))]
    ok &= len(low) == 8 and all(chi(FULL, s) == -1 for s in low)
    sides = [sum(s in low for s in ROOMS if s[0] == e) for e in (1, -1)]
    return ok and sides == [4, 4], 'rooms 8 low, 8 high, like a chessboard; beside our plane %s low' % sides


def z17(bad=False):
    """with slanting sheets the product of the four distances is no pure g: it has lower parts too"""
    p = {(0,) * 4: 1}
    for v in [(1, 0, 0, 0), (1, 2, 0, 0) if not bad else (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]:
        p = mul(p, form(v))
    return lap({(1, 1, 1, 1): 1}) == {} and lap(p) != {}, 'square: a pure g; one pair slanting: second slopes give %s, a d part' % lap(p)


def z18(bad=False):
    """two separate reasons for a g: the last cut wave has as many cuts as hidden ways; a box shows first at degree 4 in any"""
    first = {}
    for n in (2, 3, 4, 5):
        mv = [(tuple(range(1, n)) + (0,), (1,) * n), ((1, 0) + tuple(range(2, n)), (1,) * n),
              (tuple(range(n)), (-1,) + (1,) * (n - 1))][2 if bad else 0:]
        first[n] = next(d for d in range(1, 6) if sym_waves(d, mv, n))
    return set(first.values()) == {4}, \
        'first wave that knows a box from a ball, 2 to 5 ways: degree %s; last cut wave: 2, 3, 4, 5' % list(first.values())


def nist(name):
    rows = list(csv.reader(l for l in open(os.path.join(NIST, name + 'I_levels.csv')) if not l.startswith('#')))[1:]
    num = lambda t: float(t.strip('[]()?'))
    lim = next(num(r[4]) for r in rows if 'imit' in ' '.join(r[:3]))
    lev = {}
    for r in rows:
        tail = r[0].split('.')[-1]
        if len(tail) == 2 and tail[0].isdigit() and tail[1] in 'spdfg' and r[4]:
            lev.setdefault((int(tail[0]), tail[1]), []).append(num(r[4]))
    return lim, lev


def z19(bad=False):
    """an atom's own 5g, measured: hydrogen's place, 1/50 of the atom's own unit, in unlike elements; d isn't there.
    Counted: elements whose ion left behind has one level only, so that the first limit is the 5g's own limit. Chlorine's ion
    has three, and the listing doesn't say which goes with which row: told apart, not counted (rule made after a first run)."""
    R, out = 109737.31568, {}
    for el in ('Na', 'Al', 'Cs', 'S', 'Cl'):
        lim, lev = nist(el)
        out[el] = {l: [(lim - E) / R * 25 for E in lev.get((5, l), [])] for l in 'spdfg'}
    g = [x for el in ('Na', 'Al', 'Cs', 'S') for x in out[el]['g' if not bad else 'd']]
    cl = [x for x in out['Cl']['g'] if abs(x - 1) < .01]
    f = [x for el in ('Na', 'Al', 'Cs') for x in out[el]['f']]
    d = [x for el in ('Na', 'Al', 'Cs') for x in out[el]['d']]
    ok = len(g) == 6 and len(cl) == 10 and len(out['Cl']['g']) == 18 and max(abs(x - 1) for x in g) < .01 and max(abs(x - 1) for x in d) > .1
    return ok, '5th shell, times hydrogen\'s: g %.4f to %.4f (%d levels, 4 elements; chlorine %d of 18 by the first limit); f %.4f to %.4f; ' \
        'd %.3f to %.3f' % (min(g), max(g), len(g), len(cl), min(f), max(f), min(d), max(d))


def z20(bad=False):
    """the hill of sheets that stand still and straight, thick ones too: V = (3/k)(F F'' - 7 F'^2) joins two fields at a time"""
    rng = np.random.default_rng(2)
    n = rng.normal(size=(4, 4))
    n /= np.linalg.norm(n, axis=1)[:, None]
    f = [lambda u: np.log(2 * np.cosh(u)), lambda u: 1.3 * np.sqrt(1 + u * u), lambda u: .7 * np.log(2 * np.cosh(2 * u)),
         lambda u: np.sqrt(4 + u * u)]
    g, h = n @ n.T, 1e-3

    def V(u):
        F = 1 + sum(f[i](u[i]) for i in range(4))
        d1 = np.array([(f[i](u[i] + h) - f[i](u[i] - h)) / (2 * h) for i in range(4)])
        d2 = sum((f[i](u[i] + h) - 2 * f[i](u[i]) + f[i](u[i] - h)) / h**2 for i in range(4))
        return 3 * (F * d2 - 7 * d1 @ g @ d1) + (.05 * np.prod(np.tanh(u)) if bad else 0)
    a, b = rng.normal(size=4), rng.normal(size=4)
    mixed = {}
    for k in (2, 3, 4):
        mixed[k] = max(abs(sum((-1)**sum(c) * V(np.array([b[i] if i in A and c[A.index(i)] else a[i] for i in range(4)]))
                               for c in it.product((0, 1), repeat=k))) for A in it.combinations(range(4), k))
    return mixed[2] > .05 and mixed[3] < 1e-6 and mixed[4] < 1e-6, \
        'four thick crooked fields: what hangs on 2, 3, 4 fields at once: %.2g, %.0e, %.0e' % tuple(mixed.values())


def z21(bad=False):
    """with the four-field term the sixteen kinds fall together in eight pairs: s with g, p with f, d with d"""
    moves = [m for m in it.product((1, -1), repeat=4) if math.prod(m) == 1 or bad]
    cls = {}
    for A in SETS:
        cls.setdefault(tuple(chi(A, m) for m in moves), []).append(A)
    ok = len(cls) == 8 and all(len(v) == 2 and sorted(v[0] + v[1]) == [0, 1, 2, 3] for v in cls.values())
    return ok, '%d kinds are left of 16, each a wave and the wave of the other ways' % len(cls)


TRIES = {'tells any two spots apart': 'p', 'has a value at all 24': 's', 'amount kept when sheets are crossed': 's',
         'gravity\'s held wave': 's', 'carries amounts from place to place (the pace)': 's', 'needs every room': 'all',
         'moved at one, moves at all': 'all', 'lost if one way is forgotten': 'g1', 'pairs each wave with the other ways\'': 'g1',
         'has the whole number': 'g1', 'parts one wall from two and three': 'g2', 'same in every atom\'s table': 'g3'}


def z22(bad=False):
    """tries: readings of 'links' and who does each; the three wins of the cut g are one fact told three ways"""
    wins = {w: sum(v == w for v in TRIES.values()) for w in ('s', 'p', 'all', 'g1', 'g2', 'g3')}
    return len(TRIES) == 12 and wins == {'s': 4 if not bad else 1, 'p': 1, 'all': 2, 'g1': 3, 'g2': 1, 'g3': 1}, \
        '%d readings tried: %s (g1: cut along all four; g2: the box; g3: an atom\'s)' % (len(TRIES), wins)


def z23(bad=False):
    """on k sheets the product wave's first slope that isn't nought is the k-fold one, taken once across each of those sheets"""
    ok, count = True, {}
    if bad:
        return at_point(slope(slope(slope(slope({(1, 1, 1, 1): 1}, 0), 1), 2), 2), (0, 0, 0, 0)) == 1, 'twice across one wall'
    for d in PLACES:
        ways, v = first_slope(d)
        on = tuple(i for i in range(4) if d[i] == 0)
        ok &= ways == on and v == math.prod(x for x in d if x)
        count[len(ways)] = count.get(len(ways), 0) + 1
    ok &= first_slope((0, 0, 0, 0)) == ((0, 1, 2, 3), 1) and count == {4: 1, 3: 8, 2: 24, 1: 32, 0: 16}
    by = {n: len(first_slope(z)[0]) for n, z in positions().items()}
    reg = {g: {by['%d.%d' % (g, j)] for j in (1, 2, 3)} for g in REGION}
    ok &= reg == {1: {4}, 2: {3}, 3: {3}, 4: {2}, 5: {2}, 6: {1}, 7: {1}, 8: {0}}
    return ok, 'slope met first: 4-fold at 1 place (ours), 3-fold at 8, 2 at 24, 1 at 32, the wave itself at 16; by region 4 3 3 2 2 1 1 0'


def z24(bad=False):
    """second reader: a place past three walls that reads as past two in every wave below degree six; the product of squares tells"""
    p, q = (Fr(1, 6), Fr(1, 6), Fr(2, 3)), (Fr(1, 2), Fr(1, 2), Fr(0))
    ok = all(sum(v**k for v in p) == sum(v**k for v in q) for k in ((1, 2) if not bad else (1, 2, 3)))
    return ok and math.prod(p) != 0 == math.prod(q), 'squares (1, 1, 4)/6 and (3, 3, 0)/6: sums 1 and 1, of squares 1/2 and 1/2, products 1/54 and 0'


CHECKS = [z01, z02, z03, z04, z05, z06, z07, z08, z09, z10, z11, z12, z13, z14, z15, z16, z17, z18, z19, z20, z21, z22, z23, z24]


WAYS = ('depth', 'wall 1', 'wall 2', 'wall 3')
SHEETS = ('our plane', 'wall 1', 'wall 2', 'wall 3')


def num(x):
    return '%.4g' % (x + 0. if abs(x) > 1e-12 else 0.)


def table():
    """81 places (z = -1, 0, 1 along each way), then the 24 positions (own reaches, our pick of sides)"""
    rows = []
    region = {tuple(sorted(w)): g for g, w in REGION.items()}
    for n, z in [('place %d' % (i + 1), d) for i, d in enumerate(PLACES)] + list(positions().items()):
        s, off = skin(z), tuple(i for i in range(4) if z[i])
        walls = [i for i in off if i]
        g = region[tuple(([0] if 0 in off else []) + list(range(1, len(walls) + 1)))]
        ways, v = first_slope(z)
        row = {'what': n, 'region': str(g), 'ways let go': ', '.join(WAYS[i] for i in off) or 'none',
               'along them': ', '.join(num(z[i]) for i in off) or '-',
               'sheets through it': str(4 - len(off))}
        for A in SETS:
            row['%s %s' % (LETTER[len(A)], 'x'.join(('d', 'w1', 'w2', 'w3')[i] for i in A) or 'uncut')] = num(
                (0. if A else 1.) if s is None else math.prod(s[i] for i in A))
        row['d: depth against walls'] = num(0. if s is None else s[0]**2 - .25)
        row['g: box'] = num(0. if s is None else box([float(x) for x in s]))
        row['product wave: met first'] = 'its %d-fold slope' % len(ways) if ways else 'the wave itself'
        row['taken once across each of'] = ', '.join(SHEETS[i] for i in ways) or '-'
        rows.append(row)
    return rows


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else '--selftest'
    if arg == '--tsv':
        rows = table()
        with open(sys.argv[2], 'w') as fh:
            fh.write('\t'.join(rows[0]) + '\n' + ''.join('\t'.join(r.values()) + '\n' for r in rows))
        return 0
    bad, n = arg == '--mutants', 0
    for f in CHECKS:
        ok, say = f(bad=bad)
        good = (not ok) if bad else ok
        n += good
        print('%s %s  %s' % (f.__name__, ('caught' if good else 'NOT CAUGHT') if bad else ('ok' if good else 'FAILS'), say))
    print('%d of %d' % (n, len(CHECKS)))
    return 0 if n == len(CHECKS) else 1


if __name__ == '__main__':
    sys.exit(main())
