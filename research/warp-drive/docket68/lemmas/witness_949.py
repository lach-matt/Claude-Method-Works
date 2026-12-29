#!/usr/bin/env python3
"""WITNESS-949 (items 949, 948): the places that one hole lies on together: marks that fix a place, and witnesses?

Own code; nothing imported from the record.  Holds for any number of places and any gravities; 3, 7, 26 and a crowd
come after.
exact:    a01 (closed form, tried on paths), a02 to a04, a06 to a08, a10 to a13, a17;  computed: a05, a16;  estimate:
a09, a14, a15
READ:     r, E, clocks (SHARE-873, STATE-938); N = 2.5e28, 1.4e28 (CODE-939); three alike or none, 3e-13; 2e-4, R/3
(STEP-943, MATCH-938,
          CHECK-NEXT-948); 0.33 and 0.47 E of glow (CHECK-EDGE-850, STATE-938); one second left: 15; 1.35 GeV, least
          weights (HOLES-948);
          330 to 53,000 places under one hole (CHECK-NEXT-948); 1 - 2f, 1 - f (quant-ph/9701015, p. 2); h/4E
          (quant-ph/9710043).
Every sum on the bulk takes one arrangement, held fixed for the sum.
Closed here: how a side finds, picks or reads its partner; what couples the sides; what could send the stream to one
place.
Run: --selftest | --mutants | --words | --lint PAGE | --quotes PAGE | --lean FILE"""
import itertools
import math
import os
import random
import re
import subprocess
import sys
import tempfile
import time
from collections import Counter
from fractions import Fraction as Fr

for _k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ.setdefault(_k, "1")
import numpy as np
from scipy.optimize import minimize
from scipy.spatial import cKDTree

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
DOC = os.path.dirname(HERE[:-1]) + "/"
H, HB, C, KB, GEV, LP = 6.62607015e-34, 1.054571817e-34, 299792458.0, 1.380649e-23, 1.602176634e-10, 1.616255e-35
HCG = 1.973269804e-16                                                                    # hbar c, GeV m
# the README's hole (pair): width, energy, r/c
RH, E_J, CLOCK = (8.49e-18, 2.135e-16), (1.5e19, 6.1e17), (2.8e-26, 7.1e-25)
# l; a wall's reach at 12 grains, m (STEP-943)
ELL, REACH = (0.667e-9, 10.607e-6), (4e-25, 1e-23)
N_OLD, N_NEW = 2.5e28, 1.4e28
RS, KS, CROWD = (.2, .15, .12), (2, 4, 8, 27), (330, 2650, 6500, 53000)                  # places in all, ours with them
PAIR = lambda q, f="%.2g": "; ".join(f % x for x in q)


def near(a, b, tol):
    return abs(a - b) <= tol * abs(b)


def ent(p):
    p = np.asarray(p, float).ravel()
    p = p[p > 1e-14]
    return float(-(p * np.log2(p)).sum())


# ------------------------------------------------------------------ 1. marks.  Room of 638: lengths dx/Om, Om = 1 +
# g.|x| (a = 1)
def cc(x, y, g, k2=None):
    """cosh(k d) - 1 for two spots of one room, k^2 = g.g"""
    return (g @ g if k2 is None else k2) * ((x - y) ** 2).sum(-1) / (2 * (1 + x @ g) * (1 + y @ g))


def dist(x, y, g):
    return np.arccosh(1 + cc(x, y, g)) / math.sqrt(g @ g)


def stretch(x, s, how):
    """Om along a path: our own room and, past a step s on each of the three walls, a next wall: straight (the
    constant steps, slopes 1, 3)
    or leaning (one constant: slope 1.2 along, the two others alike)"""
    y = np.abs(x)
    own = 1 + y.sum(1)
    if how == "none":
        return own
    if how == "straight":
        return own + 2 * np.maximum(y - s, 0).sum(1)
    h2, h = 1.2, math.sqrt((3 - 1.44) / 2)
    return np.max([own] + [1 - s * (h2 - 1) + h2 * y[:, i] + h * (own - 1 - y[:, i]) for i in range(3)], 0)


def a01(bad=False):
    """the closed length in a room against the shortest of all paths, tried; over a wall's sheet; and with next
    walls, straight or leaning"""
    g, s = np.ones(3), 1.582
    P = [(np.zeros(3), np.array([s, 0, 0])), (np.array([s, 0, 0]), np.array([0, s, 0])), (np.array([s, 0, 0]),
        np.array([.3, .9, .4]))]

    def path(m, q, how="none", n=14, bow=0.):
        t, u = np.linspace(0, 1, n + 1)[:, None], ((np.arange(6) + .5) / 6)[None, :, None]

        # each piece summed at six spots, or a path cheats at a sheet
        def f(v):
            x = np.vstack([m, v.reshape(n - 1, 3), q])
            at = (x[:-1, None] * (1 - u) + x[1:, None] * u).reshape(-1, 3)
            return (np.linalg.norm(np.diff(x, axis=0), axis=1) * (1 / stretch(at, s, how)).reshape(n, 6).mean(1)).sum()
        x0 = m + (q - m) * t + bow * np.sin(math.pi * t) * np.ones(3)
        return float(minimize(f, x0[1:-1].ravel() + 1e-3, method="L-BFGS-B", options=dict(maxiter=600,
            maxfun=10 ** 5)).fun)
    law = [float(np.arccosh(1 + cc(m, q, g, 1. if bad else None)) / math.sqrt(3)) for m, q in P]
    got = [path(m, q) for m, q in P]
    # the same spot, but on the wall's other side
    q = np.array([.7, .4, .2])
    over = path(P[0][1], q * [-1, 1, 1]), float(across(P[0][1], q[None], 0)[0]) / math.sqrt(3)
    nxt = {h: [min(path(m, q, h, bow=b) for b in (0, .7)) for m, q in P[:2]] for h in ("straight", "leaning")}
    return all(near(a, b, 2e-3) for a, b in zip(got, law)) and near(*over, 2e-3) and all(near(a, b,
        2e-3) for v in nxt.values() for a, b in zip(v, law)), \
        dict(got=got, law=law, over=over, nxt=nxt)


def rows(marks, g):
    """a spot is told by v = (|x|^2, x, 1)/Om; its length to a mark is one straight equation in v, and g.v + v_last =
    1 is one more"""
    return [[Fr(1)] + [-2 * c for c in m] + [sum(c * c for c in m)] for m in marks] + [[Fr(0)] + list(g) + [Fr(1)]]


def det(A):
    A, d = [r[:] for r in A], Fr(1)
    for i in range(len(A)):
        p = next((j for j in range(i, len(A)) if A[j][i] != 0), None)
        if p is None:
            return Fr(0)
        if p != i:
            A[i], A[p], d = A[p], A[i], -d
        d *= A[i][i]
        for j in range(i + 1, len(A)):
            f = A[j][i] / A[i][i]
            A[j] = [x - f * y for x, y in zip(A[j], A[i])]
    return d


def a02(bad=False):
    """us and one place along each of W directions: W + 1 marks, never on one straight sheet, for any steps t and any
    bend g:
    det = prod(-2 t_j) (1 + sum g_j t_j / 2), never nought.  With one mark fewer there is a twin at the same lengths"""
    rnd, ok = random.Random(1), True
    F = lambda: Fr(rnd.randint(1, 60), rnd.randint(1, 60))
    for W in (1, 2, 3, 4, 7) * 6:
        t, g = [F() for _ in range(W)], [F() for _ in range(W)]
        marks = [[Fr(0)] * W] + [[t[j] if i == j else Fr(0) for i in range(W)] for j in range(W)]
        want = math.prod([-2 * x for x in t]) * (1 + sum(a * b for a, b in zip(g, t)) / (2 if not bad else 1))
        ok &= det(rows(marks, g)) == want != 0
    # three marks: us, walls 2 and 3; the twin by inversion
    g, s = np.ones(3), 1.582
    c, r2 = np.array([-(1 + s), s / 2, s / 2]), (1 + s) ** 2 + s * s / 2
    p = np.array([.15, .8, .7])
    q = c + (p - c) * r2 / ((p - c) @ (p - c))
    M = [np.zeros(3), np.array([0, s, 0]), np.array([0, 0, s]), np.array([s, 0, 0])]
    d = [float(dist(p, m, g) - dist(q, m, g)) for m in M]
    return ok and max(map(abs, d[:3])) < 1e-12 and abs(d[3]) > 1e-3 and min(q) > 0, dict(twin=(p, q), d=d)


def a03(bad=False):
    """the depth in: four marks on our own plane tell all but the side.  Second root in the same room only under 3
    s^2/(4 l (2 + 3 s))"""
    # l = 50 reaches here, to see it at all
    s, L = 1.582, 50.
    g = np.array([1, 1, 1, 1 / L])
    M = [np.zeros(4)] + [np.eye(4)[i] * s for i in range(3)]
    # their straight sheet: |x|^2 - s (x1+x2+x3) + beta z = 0
    beta = L * (2 + 3 * s)
    c, r2 = np.array([s / 2, s / 2, s / 2, -beta / 2]), 3 * s * s / 4 + beta ** 2 / 4
    cap = math.sqrt(r2) - beta / 2
    p = np.array([.6, .3, .5, 1.7])
    # the one other root: beyond our plane, not in the room
    q = c + (p - c) * r2 / ((p - c) @ (p - c))
    same = max(abs(float(dist(p, m, g) - np.arccosh(1 + cc(q, m, g)) / math.sqrt(g @ g))) for m in M)
    five = np.array([0, 0, 0, 2. if not bad else 0.])                                    # a fifth mark, down the depth
    # to the mirror spot the way goes by our plane
    side = 1e9
    for w in itertools.product(np.linspace(0, 1.5, 7), repeat=3):
        m = np.array([*w, 0.])
        side = min(side, float(dist(p, m, g) + dist(m, five, g)))
    real = [3 * (s * a) ** 2 / (4 * l * (2 + 3 * s)) for a, l in zip(REACH, ELL)]
    return same < 1e-10 and q[3] < 0 and near(cap, 3 * s * s / (4 * beta), .01) and side - float(dist(p, five,
        g)) > .01 and max(real) < 1e-39, \
        dict(q=q, cap=cap, real=real, longer=side - float(dist(p, five, g)))


def a04(bad=False):
    """of the 70 sets of four among the eight corners 58 fix a place, 12 don't (faces and slanting planes), at any
    bend and unlike steps"""
    rnd, out = random.Random(4), []
    for _ in range(4):
        t, g = [Fr(rnd.randint(1, 40), 7) for _ in range(3)], [Fr(rnd.randint(1, 40), 9) for _ in range(3)]
        K = [[c * x for c, x in zip(q, t)] for q in itertools.product((0, 1), repeat=3)]
        if bad:
            K[7] = K[6]
        out.append(sum(det(rows(m, g)) != 0 for m in itertools.combinations(K, 4)))
    return out == [58] * 4 and math.comb(8, 4) == 70, dict(out=out)


def across(m, q, i):
    """k times the shortest way from mark m to spots q (folded) that lie beyond sheet i: the least over the crossing
    spot"""
    j, n = [a for a in range(3) if a != i], len(q)

    def f(c):
        z = np.zeros((n, 3)); z[:, j] = np.abs(c)
        return np.arccosh(1 + 3 * ((z - m) ** 2).sum(1) / (2 * (1 + z.sum(1)) * (1 + m.sum()))) + \
            np.arccosh(1 + 3 * ((z - q) ** 2).sum(1) / (2 * (1 + z.sum(1)) * (1 + q.sum(1))))
    best, cb = np.full(n, np.inf), np.zeros((n, 2))
    for t in itertools.product(np.linspace(0, 1.2, 9), repeat=2):
        v = f(q[:, j] * t); k = v < best; best[k] = v[k]; cb[k] = (q[:, j] * t)[k]
    h = (q[:, j].max(1) + .01) * .1
    for _ in range(45):
        moved = np.zeros(n, bool)
        for dx in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)):
            c = cb + h[:, None] * np.array(dx); v = f(c); k = v < best - 1e-15
            best[k] = v[k]; cb[k] = np.abs(c[k]); moved |= k
        h = np.where(moved, h, h * .5)
    return best


def closest(s, n, drop=False):
    """all eight rooms round us: lengths of a grid of spots to the four marks; least (lengths apart)/(spots apart)
    among near-alike ones"""
    ax = np.r_[0, np.geomspace(.02, 8, n - 1)] * max(1, s / 2)
    X = np.array(list(itertools.product(ax, repeat=3)))
    e = np.array([s, 0, 0.])
    ch = lambda m: np.arccosh(1 + 3 * ((X - m) ** 2).sum(1) / (2 * (1 + X.sum(1)) * (1 + m.sum())))
    d0, dp, dm = ch(np.zeros(3)), [ch(np.roll(e, i)) for i in range(3)], across(e, X, 0)
    I, J, K = (v.ravel() for v in np.meshgrid(range(n), range(n), range(n), indexing="ij"))
    ix = lambda i, j, k: i * n * n + j * n + k
    dms = [dm, dm[ix(J, I, K)], dm[ix(K, J, I)]]
    P, L = [], []
    for F in itertools.product((1, -1), repeat=3):
        k = np.all([(X[:, a] > 0) | (F[a] > 0) for a in range(3)], 0)
        P.append((X * F)[k]); L.append(np.stack([d0] + [dp[a] if F[a] > 0 else dms[a] for a in range(1 if drop else 0,
            3)], 1)[k])
    P, L = np.vstack(P), np.vstack(L)
    d, i = cKDTree(L).query(L, k=7)
    q, r = P[:, None], P[i]
    D = np.arccosh(1 + 3 * ((q - r) ** 2).sum(-1) / (2 * (1 + np.abs(q).sum(-1)) * (1 + np.abs(r).sum(-1))))
    return len(P), float((d[:, 1:] / np.maximum(D[:, 1:], 1e-12)).min())


def a05(bad=False):
    """no two spots in all eight rooms round us have alike lengths to the four marks: the least ratio doesn't shrink
    on a finer grid"""
    out = {(s, n): closest(s, n, bad) for s, n in ((.3, 16), (.3, 26), (1.236, 26), (1.582, 16), (1.582, 26), (3., 26))}
    return all(out[s, 26][1] > .03 for s in (.3, 1.236, 1.582, 3.)) and out[.3, 26][1] > .9 * out[.3,
        16][1] and out[1.582, 26][1] > .9 * out[1.582, 16][1], dict(out=out)


def a06(bad=False):
    """gravity's strength there (1/Om^2) is worth one mark, a mark endlessly far off: with it, us and places along
    two walls do"""
    rnd, ok = random.Random(6), True
    for _ in range(20):
        t, g = [Fr(rnd.randint(1, 30), 7) for _ in range(3)], [Fr(rnd.randint(1, 30), 11) for _ in range(3)]
        if bad:
            # a third wall that doesn't bend: the strength is blind to it
            g[2] = Fr(0)
        A = rows([[Fr(0)] * 3, [t[0], 0, 0], [0, t[1], 0]], g) + [[Fr(0)] * 4 + [Fr(1)]]
        ok &= det(A) == 4 * t[0] * t[1] * g[2] != 0
    return ok, {}


def a07(bad=False):
    """lengths between the marks, in a wall's reach: us to a place along a wall; two such places; they are nearer to
    each other under a quarter"""
    g, out = np.ones(3), {}
    for R in (.5, .3, .25) + RS + (.01, 1e-12):
        s = R ** -.5 - 1
        e = np.eye(3) * s
        out[R] = (.5 * math.log(1 / R), float(dist(np.zeros(3), e[0], g)), float(dist(e[0], e[1], g)))
    lim = math.acosh(4) / math.sqrt(3)
    q = .25 if not bad else .4
    return near(out[.25][1], out[.25][2], 1e-9) and all((v[2] < v[1]) == (R < q) for R,
        v in out.items() if R != .25) and near(out[1e-12][2], lim, 1e-5) \
        and out[.15][2] < lim, dict(out=out, lim=lim)


def a08(bad=False):
    """marks without names: six spots, three or one; and how many bits of 'which place' lengths alone can't tell"""
    orb = {p: len(set(itertools.permutations(p))) for p in ((1, 2, 3), (1, 1, 3), (1, 1, 1), (1, 0, 0), (1, 1, 0))}
    hand = {p: len({p[i:] + p[:i] for i in range(3)}) for p in orb}
    out = {}
    sets = {4: [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)], 8: list(itertools.product((0, 1), repeat=3)),
        27: list(itertools.product((-1, 0, 1), repeat=3))}
    for k, P in sets.items():
        kinds = Counter(tuple(sorted(map(abs, p))) for p in P)
        told = ent([v / k for v in kinds.values()]) if not bad else math.log2(len(kinds))
        out[k] = (math.log2(k), told, math.log2(k) - told, sorted(kinds.values()))
    ok = list(orb.values()) == [6, 3, 1, 3, 3] and hand[(1, 2, 3)] == 3 and hand[(1, 0, 0)] == 3
    return ok and near(out[8][2], .75 * math.log2(3), 1e-12) and near(out[4][2], .75 * math.log2(3),
        1e-12), dict(orb=orb, hand=hand, out=out)


def a09(bad=False):
    """how unlike the three steps may be: a copy's room may differ by 3e-13; 2e-4 (READ), and a step takes R/3 of it
    (READ)"""
    R, out = .15, []
    for x, a in zip((3e-13, 2e-4), REACH):
        dR = 3 * x * (1 if not bad else 1e30)
        out.append((dR / R, dR / (2 * R) * a, dR / (2 * R) * a / LP))
    return out[0][2] < 1 < out[1][2], dict(out=out)


# ------------------------------------------------------------------ 2. the witness
def reduced(psi, dims, keep):
    t = np.moveaxis(psi.reshape(dims), keep, range(len(keep)))
    m = t.reshape(int(np.prod([dims[i] for i in keep])), -1)
    s = np.linalg.svd(m, compute_uv=False) ** 2
    return ent(s)


def a10(bad=False):
    """the README goes as one whole, x keeps the partners (2 bits), k = 3 places, each looks at its own light only. 
    Exact states:
    all looks together know H(p), one place h(p_j); none has anything of x; x and the places keep all, looks lost for
    good"""
    p, d = np.array([.5, .3, .2]), 4
    # x; what lies in each place (nought: nothing); each place's look
    dims = [d, d + 1, d + 1, d + 1, 2, 2, 2]
    psi = np.zeros(dims)
    for j in range(3):
        for a in range(d):
            at = [0, 0, 0]; at[j] = a + 1
            look = [int(i == j) for i in range(3)]
            if bad:
                # a look that also tells one bit of the list
                look[(j + 1) % 3] = a & 1
            psi[(a, *at, *look)] = math.sqrt(p[j] / d)
    S = lambda *k: reduced(psi, dims, list(k))
    know = S(0) + S(4, 5, 6) - S(0, 4, 5, 6)
    # usable share of x with the places
    keeps = S(1, 2, 3) - S(0, 1, 2, 3)
    one = [S(4 + j) for j in range(3)]
    h = lambda q: ent([q, 1 - q])
    return abs(know) < 1e-9 and near(keeps, 2, 1e-9) and near(S(4, 5, 6), ent(p), 1e-9) and all(near(a, h(q),
        1e-9) for a, q in zip(one, p)), \
        dict(know=know, keeps=keeps, H=ent(p), one={k: (math.log2(k), h(1 / k)) for k in KS + CROWD},
            cost={k: math.log2(k) / N_OLD for k in KS + CROWD})


def a11(bad=False):
    """in pieces: each bit goes to one of k places by itself.  A place shares 1/k of the list; the shares add up to
    the whole;
    usable without a word back 2/k - 1, so nought; and 'where' is log2 k for every piece.  Exact states, one bit, k =
    2, 3, 4"""
    ok, out = True, {}
    for k in (2, 3, 4):
        dims = [2] + [3] * k
        psi = np.zeros(dims)
        for j in range(k):
            for a in (0, 1):
                at = [0] * k; at[j] = a + 1
                psi[(a, *at)] = math.sqrt(1 / k / 2)
        S = lambda *q: reduced(psi, dims, list(q))
        com = S(0) + S(1) - S(0, 1)                                                      # 2/k
        use = S(1) - S(0, 1)                                                             # 2/k - 1
        ok &= near(com / 2, 1 / k if not bad else 1 / k ** 2,
            1e-9) and abs(use - (2 / k - 1)) < 1e-9 and near(k * com / 2, 1, 1e-9)
        out[k] = (com / 2, use)
    B = {k: N_OLD * math.log2(k) for k in KS}
    # of its part, against that part, in single bits
    spread = {k: math.sqrt((1 - 1 / k) * k / N_OLD) for k in KS}
    return ok, dict(out=out, where=B, spread=spread)


def a12(bad=False):
    """a write that keeps the hole's size, with k places that have as many lanes as ours: the glow is root k/3 of E
    and root k of N;
    the hole alone keeps 1/(1 + root k) of N with n at the most and 1 - root k/2 at the end: nought from k = 4. 
    Exact states agree"""
    glowE = {k: math.sqrt(k) / 3 for k in (1,) + KS + CROWD}
    left = lambda t, k: max(0., (t + min(1., (1 + math.sqrt(k)) * t) - math.sqrt(k) * t) / 2)
    top = {k: max(left(t / 5000, k) for t in range(5001)) for k in (1,) + KS}
    end = {k: left(1, k) for k in (1,) + KS}
    # the part of the write after which nothing is left in the hole
    gone = {k: 1 / (math.sqrt(k) - 1) for k in KS if k > 4}
    row = {}
    e = lambda M: ent(np.linalg.svd(M, compute_uv=False) ** 2)
    # hole of n bits, n bits in, 2 bits of glow for each: k = 4
    for n in (3, 4, 5):
        rng, psi, row[n] = np.random.default_rng(12), np.zeros((1, 1, 2 ** n), complex), []
        psi[0, 0, 0] = 1
        for i in range(n):
            a, b, m = psi.shape
            big = np.zeros((2 * a, b, m * 4), complex)
            for x in (0, 1):
                big[x::2, :, 2 * x::4] = psi / math.sqrt(2)
            Q, T = np.linalg.qr(rng.normal(size=(4 * m, 4 * m)) + 1j * rng.normal(size=(4 * m, 4 * m)))
            psi = (big @ (Q * (np.diag(T) / abs(np.diag(T))))).reshape(2 * a, b, 4, m).reshape(2 * a, 4 * b, m)
            A, G_, M = psi.shape
            sn, sg, sh = e(psi.reshape(A, -1)), e(psi.transpose(1, 0, 2).reshape(G_, -1)), e(psi.reshape(-1, M))
            row[n].append(((sn + sh - sg) / 2, n * left((i + 1) / n, 4 if not bad else 1)))
    # a bit's half, whatever the size
    worst = max(abs(x - y) for r in row.values() for x, y in r)
    return worst < .62 and near(glowE[2], .47, .01) and near(glowE[1], .33, .02) and near(end[2], 1 - 2 ** -.5,
        1e-9) and end[4] == 0 < end[2], \
        dict(glowE=glowE, top=top, end=end, gone=gone, row=row)


def a13(bad=False):
    """what a k-th for n means: usable, with a word back, without; the size and energy of a hole whose k-th is still
    a whole N; the short code's spare"""
    out = {k: (1 / k, max(0, 2 / k - 1), k ** (1 / 3), k ** (2 / 3), k ** (-1 / 3), 1 / k ** 2) for k in KS + CROWD}
    r = N_NEW / N_OLD if not bad else 1.
    spare = (1 - r, (1 - r) / 2)
    reads = {(k, R): R ** -.5 / k for k in KS for R in RS}
    return near(out[8][2], 2, 1e-9) and near(out[8][3], 4, 1e-9) and near(spare[0], .44, 1e-6) and near(spare[1], .22,
        1e-6) and max(o[1] for o in out.values()) == 0, \
        dict(out=out, spare=spare, reads=reads, one=1 / N_OLD)


def a17(bad=False):
    """a settled list can be had by all: 4 signs coded into 32, any 4 of them give it back (tried on 8 places); a
    share by one at most"""
    q, k, m = 257, 8, 4
    msg = [200, 3, 77, 145]
    val = lambda x: sum(c * pow(x, i, q) for i, c in enumerate(msg)) % q
    sent = [(x, val(x)) for x in range(1, k * m + 1)]
    ok = True
    for j in range(k):
        got = sent[j::k][:m if not bad else m - 1]
        A = [[pow(x, i, q) for i in range(m)] + [y] for x, y in got]
        while len(A) < m:
            A.append([0] * (m + 1))
        for i in range(m):
            p = next((r for r in range(i, m) if A[r][i] % q), None)
            if p is None:
                ok = False; break
            A[i], A[p] = A[p], A[i]
            v = pow(A[i][i], -1, q); A[i] = [c * v % q for c in A[i]]
            A = [r if n == i else [(c - r[i] * d) % q for c, d in zip(r, A[i])] for n, r in enumerate(A)]
        else:
            ok &= [r[-1] for r in A] == msg
    return ok, {}


def a14(bad=False):
    """marks: clocks to the first quantum that says 'a hole is here' (hot sky 0.261 of energy a clock in all, a light
    state 1.83e-3, READ HOLES-948);
    its energy; the least energy that can mark one yes-or-no within a time t, h/4t; and in their sky's warmth"""
    T = [HCG / (2 * math.pi * r) for r in RH]                                            # GeV
    # a quantum's mean energy (4.5 T), in quanta of the clock
    mean = 4.5 / (2 * math.pi)
    first = (mean / (2 * 1.83e-3), mean / .261)
    q = [4.5 * t * GEV for t in T]
    write = (.27e-6, .28e-3)
    least = [H / (4 * t) for t in write] if not bad else [H * 1e30 / t for t in write]
    cold = KB * 2.725 * .346 * math.log(2)
    # part of the README that is out after one clock
    out = [1 / x for x in (5e18, 2e20)]
    return near(T[0], 3.7, .01) and near(T[1], .147, .01) and least[0] < 1e-20 and max(a / b for a, b in zip(q,
        E_J)) < 1e-26, \
        dict(T=T, first=first, sec=[[f * c for c in CLOCK] for f in first], q=q, part=[a / b for a, b in zip(q, E_J)],
            least=least,
             lp=[a / b for a, b in zip(least, E_J)], cold=cold, out=out)


KINDS = [(2, 0, 1), (6, 0, -1)] + [(4, m, -1) for m in (.000511, .1057, 1.777)] + [(6, 80.4, 1), (3, 91.2, 1), (1,
    125.2, 1)]
COL = [(16, 0, 1)] + [(12, m, -1) for m in (.002, .005, .093, 1.27, 4.18, 172.7)]
HAD = [(3, .138, 1), (4, .495, 1), (1, .548, 1), (9, .775, 1), (3, .783, 1), (8, .939, -1)]


def heat(T, root=1.0):
    """power of a sky's kinds at warmth T (ours), rest energies root times ours; ray law, thin sheet; one light state
    = 1"""
    x = np.linspace(1e-4, 40, 4000)

    def f(m, st):
        e = np.sqrt(x * x + (m / T) ** 2)
        return np.trapezoid(x ** 3 / (np.exp(np.minimum(e, 600)) - st), x) / (math.pi ** 4 / 15)
    return sum(g * f(root * m, st) for g, m, st in KINDS + (COL if T > .155 * root else HAD))


def a15(bad=False):
    """'each gets as much': exact where all kinds are light; with rest energies a weaker sky, whose kinds read root R
    of ours, takes more"""
    T = [HCG / (2 * math.pi * r) for r in RH]
    big = heat(1e5) / heat(1e5, .4)
    out = {R: [heat(t, math.sqrt(R) if not bad else 1 / math.sqrt(R)) / heat(t) for t in T] for R in RS}
    us = [1 / (1 + 3 * out[.15][i] + 3 * heat(t, .24) / heat(t) + heat(t, .174) / heat(t)) for i, t in enumerate(T)]
    return near(big, 1, 1e-3) and all(1 < a < 1.3 and b > 1.5 for a, b in out.values()), dict(big=big, out=out, us=us)


# ------------------------------------------------------------------ 3. a dying hole counts them
def a16(bad=False):
    """(Q2: 4.9 is one sky's whole rise from 50 MeV to 1 GeV; at the step itself 3.2 to 3.7, check_witness_949.py k17)
    a small hole that dies over k places alike in kinds: warmth at one time left as k^(-1/4), our light 1/k, least
    weight left today root k;
    each place's quark step comes at root R of our warmth: heights count the places, warmths give their gravity"""
    one = {k: (k ** -.25, 1 / k, math.sqrt(k)) for k in (1, 4, 8, 27)}
    T1, W1 = (15., 1.35), (2.5e12, 1.7e10)
    tab = {k: ([t * v[0] for t in T1], 100 * v[1], [w * v[2] for w in W1]) for k, v in one.items()}
    step, lad, when = 4.9, {}, {}
    R = [(1 + n * (.15 ** -.5 - 1)) ** -2 for n in range(4)]
    # alone 155 MeV is met 13 years; 7 hours before the end (READ)
    alone = (13 * 3.156e7, 7 * 3600.)
    for name, m in (("4", (1, 3, 0, 0)), ("8", (1, 3, 3, 1)), ("27", (1, 6, 12, 8))):
        c, L, cnt = float(sum(m)), [], []
        for n in (3, 2, 1, 0):
            if m[n]:
                new = c + m[n] * (step - 1)
                L.append((155 * (math.sqrt(R[n]) if not bad else 1), m[n], new / c)); c = new; cnt.append(c)
        r4 = [(155 / q[0]) ** 4 for q in L] + [0.]                                       # width^4 falls as the count
        lad[name] = L
        when[name] = [[t * a for a in alone] for t in (sum((r4[n] - r4[n + 1]) / (cnt[n] / step) for n in range(i,
            len(L))) for i in range(len(L)))]
    top = [HCG / (2 * math.pi * .9486 * a) for a in REACH]
    left = [(T1[i] * 8 ** -.25 / top[i]) ** 4 for i in (0, 1)]
    hot = [q[0] for q in lad["8"]]
    return hot == sorted(hot) and hot[0] < hot[-1] and [q[1] for q in lad["8"]] == [1, 3, 3, 1] and near(tab[8][0][0],
        8.9, .01) and max(left) < 1e-20, \
        dict(tab=tab, lad=lad, when=when, R=R, top=top, left=left)


CHECKS = [a01, a02, a03, a04, a05, a06, a07, a08, a09, a10, a11, a12, a13, a14, a15, a16, a17]


def words():
    v = {f.__name__: f()[1] for f in CHECKS}
    q = v["a01"]
    print("closed form against paths:", ["%.4f %.4f" % x for x in zip(q["law"], q["got"])],
        "over a wall %.4f %.4f" % q["over"], "with next walls:", {k: PAIR(x, "%.4f") for k, x in q["nxt"].items()})
    print("three marks' twins:", v["a02"]["twin"], "length differences", ["%.0e" % x for x in v["a02"]["d"]])
    print("depth: second spot on our side only nearer than %s m; to the mirror spot a fifth mark's way is %.2f longer "
          "(toy)" % (PAIR(v["a03"]["real"]), v["a03"]["longer"]))
    print("corners:", v["a04"]["out"], "of 70")
    print("eight rooms:", {k: "%d spots, %.3f" % q for k, q in v["a05"]["out"].items()})
    print("lengths in reaches (ruler; us to it; two of them):", {R: "%.2f %.2f %.2f" % q for R,
        q in v["a07"]["out"].items()}, "never over %.2f" % v["a07"]["lim"])
    print("names:", v["a08"]["orb"], "with a hand:", v["a08"]["hand"])
    print("bits of which place (all; told by lengths; not told; kinds):", {k: "%.2f %.2f %.2f %s" % q for k,
        q in v["a08"]["out"].items()})
    print("how unlike (dR/R; step, m; in Planck lengths):", ["%.1g %.1g %.1g" % q for q in v["a09"]["out"]])
    q = v["a10"]
    print("whole: looks have %.1g of x; x keeps %.3f of 2 bits; know %.3f; k -> (all; one place):" % (q["know"],
        q["keeps"], q["H"]), {k: "%.2f %.3f" % x for k, x in q["one"].items()}, "of N:", {k: "%.1e" % x for k,
            x in q["cost"].items()})
    print("pieces: share, usable:", {k: "%.3f %.3f" % x for k, x in v["a11"]["out"].items()}, "where, bits:",
        {k: "%.1e" % x for k, x in v["a11"]["where"].items()}, "spread", {k: "%.0e" % x for k,
            x in v["a11"]["spread"].items()})
    q = v["a12"]
    for n in ("glowE", "top", "end", "gone"):
        print("write,", n, {k: "%.3f" % x for k, x in q[n].items()})
    print("states (found, law), k = 4:", {n: ["%.2f %.2f" % x for x in r] for n, r in q["row"].items()})
    q = v["a13"]
    print("k: share; usable; r x; E x; what a k-th of that E is; R under which a k-th reads as E:", {k: PAIR(x,
        "%.3g") for k, x in q["out"].items()})
    print("short code in the old hole: may lose %.2f with a word back, %.2f without; one bit of N %.0e" % (
        *q["spare"], q["one"]))
    print("a k-th of E reads there:", {"%d, %.2f" % k: "%.2f" % x for k, x in q["reads"].items()})
    q = v["a14"]
    print("warmth GeV", PAIR(q["T"]), "first quantum, clocks (light; any kind): %.0f; %.1f =" % q["first"],
        [PAIR(x) for x in q["sec"]], "s; J", PAIR(q["q"]), "of E", PAIR(q["part"]))
    print("least for a yes or no in a write: J", PAIR(q["least"]), "of E", PAIR(q["lp"]), "; one bit in a sky of 0.94 "
        "K %.1e J; out after a clock" % q["cold"], PAIR(q["out"]))
    q = v["a15"]
    print("n's take over ours (pair):", {R: PAIR(x, "%.2f") for R, x in q["out"].items()},
        "ours of all eight, in 100:", PAIR([100 * x for x in q["us"]], "%.1f"))
    q = v["a16"]
    print("dying hole, k: warmth at 1 s left; our light, in 100; least weight today, g:", {k: (PAIR(a), "%.3g" % b,
        PAIR(c)) for k, (a, b, c) in q["tab"].items()})
    print("steps (MeV, places, pace x, with 4.9 a sky; Q2 has the pace at the step itself):",
        {k: ["%.0f %d %.2f" % x for x in L] for k, L in q["lad"].items()}, "R at 0 to 3 steps", PAIR(q["R"]))
    print("met before the end:", {k: ["%.3g y; %.3g h" % (a / 3.156e7, b / 3600) for a, b in L] for k,
        L in q["when"].items()})
    print("lets go of them at GeV", PAIR(q["top"]), "with s left", PAIR(q["left"]))


def lint(path):
    bad = 0
    L = open(path, encoding="utf8").read().split("\n")
    for i, l in enumerate(L, 1):
        if len(l) > 121 and not l.startswith("|"):
            print("line %d: %d" % (i, len(l))); bad += 1
        if re.search(r"(?i)brought near|moved from afar|the dial\b|\bdevice\b|bulk (is )?(at "
                     r"rest|still|static|quiet|motionless)", l):
            print("word, line %d: %s" % (i, l[:90])); bad += 1
    m = re.search(r"\*\*For M, in plain words\.?\*\*(.*)", "\n".join(L), re.S)
    n = len(m.group(1).split()) if m else 999
    print("%d lines, %d words for M, %d faults" % (len(L) - (L[-1] == ""), n, bad))
    return bad == 0 and n <= 190 and len(L) <= 145


def quotes(path):
    """seated: every new text its table gives stands once in the page it names (rulings are never edited: a note
    there says it)"""
    ok, t = True, open(path, encoding="utf8").read()
    for page, cell in re.findall(r"\| \*\*In `([^`]+)`:\*\* \| (.*?) \|\n", t):
        if page.startswith("M-RULINGS"):
            continue
        body = " ".join(open(DOC + page, encoding="utf8").read().split())
        for old, new in re.findall(r"«(.*?)» → «(.*?)»(?= ·| \||$)", cell):
            n = body.count(new)
            print("%-28s %2d  %s" % (page, n, new[:80])); ok &= n == 1
    return ok


def lean(path):
    exe, here = "/root/sci/bin/lean/lean", os.path.dirname(os.path.abspath(path))
    src = open(path, encoding="utf8").read()

    def run(t):
        with tempfile.NamedTemporaryFile("w", suffix=".lean", prefix="tmpw", delete=False, dir=here) as f:
            f.write(t)
        try:
            return subprocess.run([exe, "-j1", f.name], capture_output=True, text=True, timeout=55)
        finally:
            os.unlink(f.name)
    good = run(src)
    print("file:", "accepted" if good.returncode == 0 else good.stdout + good.stderr)
    bad = re.findall(r"--BAD (.*?)--END", src, re.S)
    base = src.split("/-- **Four marks")[0]
    defs = src.split("/-! ### the eight corners")[1].split("/-- of the 70")[0]
    ref = 0
    for b in bad:
        r = run(base + "/-! ### corners" + defs + "\n" + b + "\nend Witness949\n").returncode != 0
        ref += r
        if not r:
            print("ACCEPTED:", b[:90])
    print("broken copies refused: %d of %d" % (ref, len(bad)))
    return good.returncode == 0 and ref == len(bad)


def main():
    a = sys.argv[1:] or ["--selftest"]
    if a[0] == "--words":
        words(); return 0
    if a[0] in ("--lint", "--quotes", "--lean"):
        own = {"--lint": DOC + "WITNESS-949.md", "--quotes": DOC + "WITNESS-949.md",
            "--lean": HERE + "Witness949.lean"}[a[0]]
        return 0 if {"--lint": lint, "--quotes": quotes, "--lean": lean}[a[0]](a[1] if len(a) > 1 else own) else 1
    n, t0 = 0, time.time()
    for f in CHECKS:
        if a[0] == "--mutants":
            try:
                got = not f(True)[0]
            except (ValueError, FloatingPointError, ZeroDivisionError):
                got = True
            print("broken copy of %s %s" % (f.__name__, "caught" if got else "MISSED"))
        else:
            got = bool(f()[0]); print(("ok   " if got else "FAIL ") + f.__name__ + "  "
                + " ".join(f.__doc__.split())[:150])
        n += got
    print("%s: %d of %d, %.0f s" % (a[0][2:], n, len(CHECKS), time.time() - t0))
    return 0 if n == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
