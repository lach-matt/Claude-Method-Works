#!/usr/bin/env python3
"""FOURWAYS-961 (item 961): second reader of the four pages A (gravity), B (charge), C (symmetry), D (print); own code.
Units: kappa = 8 pi G8 = 1 in a law, a wall's reach a = 1 in a shape, where nothing else is said.
exact: q01, q04 to q08, q12 to q14, the algebra of q03; computed: the rest.  Recalled: our sky's far growth, 1.65e26 m.
Every sum on the bulk takes one arrangement, held fixed for the sum.
Run: --selftest | --mutants | --words | --lean [FILE] | --lint [PAGE] | --quotes [PAGE] | --read"""
import itertools
import math
import os
import random
import re
import subprocess
import sys
import tempfile
import time
from fractions import Fraction as F
from functools import lru_cache

sys.dont_write_bytecode = True
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
D68 = os.path.dirname(HERE[:-1]) + "/"
ELL, WALL = (0.667e-9, 10.607e-6), (8.5e-27, 8.4e-25)          # l; a wall's reach (READ, THREE-950, 3), metres
SIGNS = lambda n: list(itertools.product((1, -1), repeat=n))
near = lambda a, b, tol: abs(a - b) <= tol * abs(b)


# ------------------------------------------------------------------------------------------------ A: gravity
def ricci(Om, d1, d2):
    """by Christoffel symbols and their slopes, metric eta/Om^2 in eight directions, exact fractions"""
    n, eta = 8, [-1] + [1] * 7
    w = [x / Om for x in d1]
    dw = [[d2[a][b] / Om - d1[a] * d1[b] / Om ** 2 for b in range(n)] for a in range(n)]
    G = lambda a, b, c: -((a == b) * w[c] + (a == c) * w[b] - (b == c) * eta[b] * eta[a] * w[a])
    dG = lambda e, a, b, c: -((a == b) * dw[e][c] + (a == c) * dw[e][b] - (b == c) * eta[b] * eta[a] * dw[e][a])
    R = [[sum(dG(a, a, b, c) - dG(c, a, b, a) + sum(G(a, a, e) * G(e, b, c) - G(a, c, e) * G(e, b, a)
              for e in range(n)) for a in range(n)) for c in range(n)] for b in range(n)]
    return R, eta


def q01(bad=False):
    """A's 36 parts, by Christoffel symbols at random rational spots of a random valley: weight = 6 Om lap - 21 slope^2,
    push along us = - weight, weight + push_ij = 6 Om Om_ij"""
    rnd, ok = random.Random(5), True
    for _ in range(3):
        r = lambda: F(rnd.randint(-9, 9), rnd.randint(1, 7))
        Om, d1, d2 = F(rnd.randint(3, 9)), [F(0)] * 4 + [r() for _ in range(4)], [[F(0)] * 8 for _ in range(8)]
        for i in range(4, 8):
            for j in range(i, 8):
                d2[i][j] = d2[j][i] = r()
        R, eta = ricci(Om, d1, d2)
        S = sum(eta[a] * R[a][a] for a in range(8)) * Om ** 2
        weight = 6 * Om * sum(d2[i][i] for i in range(4, 8)) - (20 if bad else 21) * sum(x * x for x in d1)
        ok &= all(R[a][b] * Om ** 2 - (a == b) * eta[a] * S / 2 == 6 * Om * d2[a][b] - (a == b) * eta[a] * weight
                  for a in range(8) for b in range(8))
    return ok, {}


def rounded(ell=1.3, a=.7, d=.25, seed=3):
    """a rounding of 638 that is no sum over the four ways: log of a sum over the sixteen rooms, unlike weights"""
    S = np.array(SIGNS(4)) * np.array([1 / ell, 1 / a, 1 / a, 1 / a])
    lw = np.random.default_rng(seed).normal(size=16)

    def hess(Y):
        E = (S @ Y) / d + lw[:, None]
        E -= E.max(0); p = np.exp(E); p /= p.sum(0)
        m = S.T @ p
        return (np.einsum("sk,si,sj->kij", p, S, S) - np.einsum("ik,jk->kij", m, m)) / d
    return hess, 16 / (ell * a ** 3)


def q02(bad=False):
    """A's sheet law on a lopsided thick sheet: (weight + push across) summed through it = 6 x the turn of the slope; and
    A's crossing law on a rounding that isn't a sum over the ways: sum of det = 16/(l a^3)"""
    s1, s2, d = -1., .4, .3
    f1 = lambda y: s1 + (s2 - s1) * (1 + math.tanh(y / d) + .5 / math.cosh(y / d) ** 2) / 2     # climbs, not evenly
    f2 = lambda y: (f1(y + 1e-5) - f1(y - 1e-5)) / 2e-5
    Om = lambda y: 5 + quad(f1, 0, y)[0]
    push = quad(lambda y: 6 * Om(y) * f2(y) / Om(y), -6, 6, limit=200)[0]                       # dl = dy/Om
    hess, want = rounded()
    ax = np.linspace(-3, 3, 27); h = ax[1] - ax[0]
    A = np.array(np.meshgrid(ax, ax, ax, indexing="ij")).reshape(3, -1)
    got = sum(np.linalg.det(hess(np.vstack([np.full(A.shape[1], z), A]))).sum() for z in ax) * h ** 4
    return near(push, 6 * (s2 - s1), 1e-4) and near(got, want * (1.1 if bad else 1), 5e-3), dict(push=push, det=got,
        want=want)


@lru_cache(None)
def bern(n):
    return F(1) if n == 0 else -sum(math.comb(n + 1, k) * bern(k) for k in range(n)) / (n + 1)


def heat0(D, s, x0, c):
    """what is left at time nought of the sum of dims x exp(-t(x^2 - c)), x = x0, x0 + 1, ..; dims: the ways of a field
    with s marks on a round D (Weyl's formula)"""
    mul = lambda a, b: [sum(a[i] * b[k - i] for i in range(len(a)) if 0 <= k - i < len(b)) for k in range(len(a)
        + len(b) - 1)]
    r = D // 2; rho = [F(2 * (r - i) - 1, 2) for i in range(r)]
    l, p, k = [None, F(s) + rho[1]] + rho[2:], [F(0), F(1)], 1 / rho[0]
    for i in range(1, r):
        k *= l[i] / rho[i]
    for j in range(1, r):
        p = mul(p, [-l[j] ** 2, F(0), F(1)]); k /= rho[0] ** 2 - rho[j] ** 2
        for q in range(j + 1, r):
            k *= (l[j] ** 2 - l[q] ** 2) / (rho[j] ** 2 - rho[q] ** 2)
    zeta = lambda m, x: -sum(math.comb(m + 1, i) * bern(i) * x ** (m + 1 - i) for i in range(m + 2)) / (m + 1)
    return sum(k * v * (zeta(m, x0) + c ** ((m + 1) // 2) / F(m + 1)) for m, v in enumerate(p) if v)


def quantum(D, bad=False):
    """gravity's first quantum number on a round D: two-marked waves, less the marks' own, less what stays home"""
    h = F(D - 1, 2)
    return heat0(D, 2, 2 + h, h * h) - heat0(D, 1, 1 + h, h * h + (D if not bad else 0)) - F(D * (D + 1),
        2) + 1 - (D + 1)


def q03(bad=False):
    """A's -198851/5670 by another road, the waves on a round eight; print's -571/45 and -3181/140 in four and six come
    out as well.  Its share of a room's law: 4.77/(reach in grains)^6; the reach asked for, by three marks"""
    n = {D: quantum(D, bad) for D in (4, 6, 8)}
    c = float(-n[8]) / 2 / (2 * math.pi ** 4.5 / math.gamma(4.5)) * 16 * math.pi / 168
    ask = lambda K: [(c * K ** 3 / x) ** (1 / 6) for x in (1, .1, .01)]
    return n == {4: F(-571, 45), 6: F(-3181, 140), 8: F(-198851, 5670)} and near(27 * c, 4.77, .001), \
        dict(share=27 * c, us=ask(3), behind_one=ask(11), behind_each=ask(27), at=[27 * c / a ** 6 for a in (1.73,
            3.43)])


def q04(bad=False):
    """makers that are fields, by laws with first slopes only: k of them push in k directions at most, so the crossing of
    n sheets, whose push det is over nought, takes n.  One field: two crossing sheets already are too many"""
    rng, hess = np.random.default_rng(1), rounded()[0]
    H = hess(np.zeros((4, 1)))[0]
    full = np.linalg.det(H) > 1e-3 and np.linalg.det(H[:2, :2]) > 1e-3
    few = max(abs(np.linalg.det(sum(np.outer(v, v) for v in rng.normal(size=(k, 4))))) for k in (1, 2, 3))
    four = abs(np.linalg.det(sum(np.outer(v, v) for v in rng.normal(size=(3 if bad else 4, 4)))))
    return full and few < 1e-12 and four > 1e-6, dict(det=np.linalg.det(H))


# ------------------------------------------------------------------------------------------------ one lemma, B, D
def rank(rows):
    M, r = [list(map(F, x)) for x in rows], 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        for i in range(r + 1, len(M)):
            if M[i][c]:
                q = M[i][c] / M[r][c]; M[i] = [x - q * y for x, y in zip(M[i], M[r])]
        r += 1
    return r


def q05(bad=False):
    """one lemma under four pages: |c + half the sum of +- arrows|^2 alike in all sixteen rooms fixes ten unknowns, all
    nought, so the arrows stand square: slopes (A), charges (B), names (C), print's numbers (D).  But square isn't
    "each its own sort": four sheets, each charged in all four sorts, pass as well"""
    rows = [list(s) + [x * y for x, y in itertools.combinations(s, 2)] for s in SIGNS(4)]
    ten = rank([[x - y for x, y in zip(r, rows[0])] for r in rows[1:]])
    H = [[1, 1, 1, 1], [1, -1, 1, -1], [1, 1, -1, -1], [1, -1, -1, 1 if not bad else 2]]
    en = {sum(F(sum(s[i] * H[i][k] for i in range(4)), 2) ** 2 for k in range(4)) for s in SIGNS(4)}
    return ten == 10 and len(en) == 1 and all(x for r in H for x in r), dict(unknowns=ten, rooms=len(en))


def q06(bad=False):
    """D's "pull = step" alone asks for two numbers and not four: an arrow on a circle, turned by each sheet, meets every
    step to the letter.  What brings four is that the crossing holds: no sheet between opposite rooms may be cheaper than
    root(p1^2 + p2^2), and by the law of four spots only a box does that"""
    p = np.array([1 / 7., 1, 1, 1]); K = np.linalg.norm(p); al = 2 * np.arcsin(p / K)
    W = {s: K * np.exp(1j * np.dot(s, al) / 2) for s in SIGNS(4)}
    flip = lambda s, *i: tuple(-x if k in i else x for k, x in enumerate(s))
    miss = max(abs(abs(W[s] - W[flip(s, i)]) - 2 * p[i]) for s in W for i in range(4))
    weak = {(i, j): min(abs(W[s] - W[flip(s, i, j)]) for s in W) / (2 * math.hypot(p[i], p[j])) for i, j in ((0, 1),
        (1, 2))}
    box = lambda s: np.array(s) * p
    good = min(np.linalg.norm(box(s) - box(flip(s, i, j))) / (2 * math.hypot(p[i], p[j]))
               for s in W for i, j in itertools.combinations(range(4), 2))
    rng = np.random.default_rng(2)
    A, B, C, D = rng.normal(size=(4, 5))
    n2 = lambda v: float(v @ v)
    law = n2(A - C) + n2(B - D) + n2(A - B + C - D) - n2(A - B) - n2(B - C) - n2(C - D) - (0 if bad else n2(D - A))
    return 2 * math.sqrt(2) < 4 and miss < 1e-12 and max(weak.values()) < .95 and near(good, 1,
        1e-9) and abs(law) < 1e-9, dict(miss=miss, weak=weak)


def q07(bad=False):
    """like sheets on one line by the plain law, any other sorts of sheet between them: slope^2 climbs by 2h x mean
    slope at each, mean slopes grow outward, so number^2 has to fall faster and faster.  Tried on all steps and starts:
    never three; two only opposite, one each side of the top (mean slopes alike but turned)"""
    three = two = 0
    turned = True
    for e in itertools.product((1, -1), repeat=3):
        for k in range(-240, 241):
            n, x = F(k, 24), []
            for q in e:
                x.append((n + q) ** 2 - n ** 2); n += q                  # = - 2 h (mean slope)/b, to fall strictly
            if bad:
                x = [-v for v in x][::-1]; x = [x[0], x[1] - 9, x[2] - 18]
            three += x[0] > x[1] > x[2]
            if e[2] == 1 and x[0] > x[1]:
                two += 1; turned &= e[0] == -e[1] and x[0] == -x[1]
    return three == 0 and two > 0 and turned, dict(three=three, two=two)


def q08(bad=False):
    """the hole in B's "no weaker place": the plain law, a fifth sort of charge, alike in all sixteen home rooms, one
    unit
    less past a sheet behind our wall.  Every room's books agree, the sheet rests, it is heavier than the least (no
    jump), and any step d will do, so any R under 1"""
    h, q, a = F(1), F(1), F(1)                                       # its push/6, its unit, a wall's reach
    c = (21 * h * (2 / a + h) * 2 + q * q) / (2 * q)
    s = [-(1 / a + h), -1 / a, 1 / a, 1 / a + h]                     # slopes along the line
    five, own = [c - q, c, c, c - q if not bad else c + q], [F(-1, 2), F(-1, 2), F(1, 2), F(1, 2)]
    books = {21 * x * x + (m * m + w * w) / 2 for x, m, w in zip(s, five, own)}
    force = 7 * 6 * h * (s[2] + s[3]) / 2 - (five[2] ** 2 - five[3] ** 2) / 2
    least = math.sqrt(2 + float(1 / a + h) ** 2) - math.sqrt(3)
    R = lambda d: (1 + d) ** -2
    return len(books) == 1 and force == 0 and least < h and R(.95) < .27, dict(strength=c, least=least,
        R=[R(d) for d in (.5, 1.58)])


# ------------------------------------------------------------------------------------------------ light, ends
def q09(bad=False):
    """light doesn't feel size in our four directions, so if it fills m hidden ways its sum weighs Om^-m.  638: each
    factor e of depth adds 2^m/(m-1)! for m = 1 to 4, with no end: A's light (4) and print's (3) leak by one law. 
    For one
    way the sum IS the way's own length; where the way ends (Om = 1 + y^2) light is held"""
    I = lambda m, L: 2 ** m * quad(lambda t: math.exp(m * t) / math.factorial(m - 1) * (1 + math.exp(t)) ** -(m
        if not bad else m + 1),
                                   -30, math.log(L), limit=500)[0]
    add = {m: (I(m, 1e9) - I(m, 1e5)) / math.log(1e4) for m in (1, 2, 3, 4)}
    ok = all(near(add[m], 2 ** m / math.factorial(m - 1), 1e-3) for m in add)
    held = [quad(lambda y: 1 / (1 + y * y), 0, L, limit=400)[0] for L in (1e2, 1e4)]
    k3 = {m: 2 ** m * F(math.factorial(3 - m), 6) for m in (1, 2, 3)}      # light in all eight, m sheets: 2/3, 2/3, 4/3
    return ok and abs(held[1] - held[0]) < .011 and k3 == {1: F(2, 3), 2: F(2, 3), 3: F(4, 3)}, dict(add=add)


def q10(bad=False):
    """if gravity alone held light, the electric pull would drift at a metre by one over ln(metre/l) for each factor e;
    under our sky, that grows, a ruler finds the depth's end at l ln(2 x 1.65e26 m/l) (as CLOSED-956 has it)"""
    drift = [1 / math.log(1 / l) for l in ELL]
    foot = [math.log((2 if not bad else 200) * 1.65e26 / l) for l in ELL]
    return near(drift[0], .047, .01) and near(drift[1], .087, .01) and near(foot[0], 82, .01) and near(foot[1], 73,
        .01), \
        dict(drift=drift, foot=foot)


def q11(bad=False):
    """D's bar b^2 <= 1/3 asks for a way that light never ends; by a ruler the way ends (and there the bend has no limit,
    print's "null singularity") for every b but nought.  Its length: the sum of (1 + kz)^p, p = 1/(3(Delta + 2))"""
    p = lambda b2: F(1) / (3 * (b2 - F(7, 3) + 2))
    clock = [b2 for b2 in (F(0), F(1, 10), F(3, 10), F(2, 5)) if b2 < F(1, 3)]
    ruler = [b2 for b2 in clock if p(b2) >= (-1 if not bad else -2)]
    return ruler == [0] and len(clock) == 3, dict(ends_after=[float(1 / (-p(b) - 1)) for b in clock if p(b) < -1])


def q12(bad=False):
    """"not outward" needs a top, and it is our gravity's reach that gives one.  A valley with an outward push, bend
    under
    a limit, nothing below nought, and no top: slopes -1, -1/2.  Outward it has no end (its sum of dy/Om is a log) and
    its room no bound; so there no gravity reaches far.  638: all its weight is 2/15"""
    Om = lambda y: 1 - y if y < 0 else 1 - y / 2
    L = [quad(lambda y: 1 / Om(y), 0, 2 - e, limit=400)[0] for e in (1e-3, 1e-6)]
    room = [quad(lambda y: Om(y) ** -6, 0, 2 - e, limit=400)[0] for e in (1e-1, 1e-2)]
    turn = -.5 + 1
    all_ = 16 * F(1, 5 * 4 * 3 * 2)
    return turn > 0 and near(L[1] - L[0], 2 * math.log(1e3), .01) and room[1] > 1e4 * room[0] and all_ == F(2,
        15 if not bad else 14), \
        dict(length=L, room=room)


# ------------------------------------------------------------------------------------------------ C, places
T = np.array([[-1, 0, 0, 0], [0, 0, 0, -1], [0, -1, 0, 0], [0, 0, -1, 0]])
ALL = [np.diag((z,) + s) @ np.eye(4, dtype=int)[[0] + [i + 1 for i in q]] for z in (1, -1) for s in SIGNS(3)
       for q in itertools.permutations(range(3))]


def q13(bad=False):
    """T is a turn, its sixth step brings all home, only our place stays; half of the 96 are turns; turns alone with
    places on one side let the third power in.  But sheets of unlike sorts (q05, q06) have names: under T wall 1's number
    lands on wall 3's with its sign turned, so T alone doesn't bring the shape back"""
    order = next(k for k in range(1, 13) if (np.linalg.matrix_power(T, k) == np.eye(4)).all())
    det = round(np.linalg.det(T)); fixed = 4 - np.linalg.matrix_rank(T - np.eye(4))
    turns = sum(round(np.linalg.det(m)) == 1 for m in ALL)

    def least(ms):
        for p in range(1, 13):
            for ph in range(12):
                f = lambda th: math.cos(p * th + ph * math.pi / 6)
                if all(abs(f(act(m, th)) - f(th)) < 1e-9 for m in ms for th in (.3, 1.1, 2.7)):
                    return p

    def act(m, th):
        """copies on wall i (1 to 3), side s: leak s cos(th + 2 pi i/3); where the move sends the angle"""
        want = {}
        for i in range(3):
            y = m[:, i + 1]; j = int(np.nonzero(y)[0][0]) - 1
            want[j, int(m[0, 0])] = math.cos(th + 2 * math.pi * i / 3)
        for e in (1, -1):
            for n in range(6):
                t = e * th + n * math.pi / 3
                if all(abs(v - s * math.cos(t + 2 * math.pi * i / 3)) < 1e-9 for (i, s), v in want.items()):
                    return t
    oneside = [m for m in ALL if round(np.linalg.det(m)) == 1 and (m[1:, 1:] >= 0).all()]
    # the walls' numbers in a room, minus and plus a half
    number = lambda y: np.sign(y)[1:] / 2
    spots = np.random.default_rng(4).normal(size=(40, 4))
    # after T
    back = np.array([number(np.linalg.inv(T) @ y) for y in spots]); was = np.array([number(y) for y in spots])
    named = [q for q in itertools.permutations(range(3)) if (back == -was[:, q]).all()]
    return (order, det, fixed, turns, len(ALL)) == (6, 1, 0, 48, 96) and least([T]) == 6 and least(ALL) == 6 \
        and least(oneside) == (3 if not bad else 6) and not (back == was).all() and len(named) == 1, \
        dict(order=order, one_side=least(oneside), names_go=named)


def q14(bad=False):
    """whose light?  A place one step along wall i lies on the other three sheets, our plane among them.  A light that
    hangs on a set of sheets is its own only if the set holds i.  675's hangs on our plane: shared along every wall,
    own across the depth, where our plane's turn passes nought on the way to c(n)'s"""
    own = lambda S, i: i in S
    sets = {"gravity": (), "charge, 675": (0,), "one wall": (1,), "all four": (0, 1, 2, 3), "print, plane": (0,)}
    tab = {k: tuple(own(S, i) for i in range(4)) for k, S in sets.items()}
    need = [S for r in range(5) for S in itertools.combinations(range(4), r) if all(own(S, i) for i in (1, 2, 3))]
    u = np.linspace(-math.pi / 2, math.pi / 2, 201)
    path = np.concatenate([u, u[::-1]]) * (1 if not bad else .9)                 # through our plane, then turned back
    lights = 1 + sum(1 for a, b, c in zip(np.cos(path) ** 2, np.cos(path[1:]) ** 2, np.cos(path[2:]) ** 2)
                     if b < 1e-12 and a >= b and c > b)
    return tab["charge, 675"] == (True, False, False, False) and need == [(1, 2, 3), (0, 1, 2, 3)] and lights == 2, \
        dict(shared_steps=4 - sum(tab["charge, 675"]), need=need, lights_with_cn=lights)


# ------------------------------------------------------------------------------------------------ D's and B's numbers
def q15(bad=False):
    """D's "two at right angles, not three" by weights: the six kinds are 2 w_i of the threefold group with +-1 of the
    twofold; print's crossing rule wants a.b = 2(49/6 - 6) = 13/3; only partners with one w have it.  And D's "3.3 least
    lengths" is where the room ends; by 638's rule, 12 over its push, the same sheet reaches 63"""
    w = np.array([[1, 1 / math.sqrt(3)], [-1, 1 / math.sqrt(3)], [0, -2 / math.sqrt(3)]])        # roots of length 2
    kinds = [np.array([2 * x, 2 * y, e]) for x, y in w for e in (1, -1)]
    rule = 2 * (49 / 6 - (6 if not bad else 5))
    ok = all(near(k @ k, 19 / 3, 1e-9) for k in kinds)
    pair = {(i, j) for i, j in itertools.combinations(range(6), 2) if near(kinds[i] @ kinds[j], rule, 1e-9)}
    most = max(len(S) for r in range(1, 7) for S in itertools.combinations(range(6), r)
               if all(p in pair for p in itertools.combinations(S, 2)))
    k8 = (2 * math.pi) ** 7 / (2 * (2 * math.pi) ** 2); push = 1 / (2 * math.pi) ** 6; grain = (k8 / 8
        / math.pi) ** (1 / 6)
    ends, reach = 12 / 19 / (k8 * push) / grain, 12 / (k8 * push) / grain
    return ok and pair == {(0, 1), (2, 3), (4, 5)} and most == 2 and near(ends, 3.30, .002) and near(reach, 62.6,
        .002), \
        dict(pairs=len(pair), most=most, ends=ends, reach=reach)


def q16(bad=False):
    """B's floor, 3.4 over the charge (usual strength, 19/3) and 2.6 (729's kind at least push), its bracket -7/6; C's
    0.065; 0.044 and 16.9; the factor three past a twin along each wall"""
    k = math.sqrt(8 * math.pi); br = F(7 * (8 - 7 - 2), 6)
    floor = 12 / k / math.sqrt(1 / (float(F(19, 6) + br))), math.sqrt(168) / k
    warm = [(1 + brentq(lambda s: sum(math.comb(3, n) * (2 ** n if two else 1) * (1 + n * s) ** -4 for n in (1, 2, 3))
                        - .107 / 7.45, .01, 60)) ** -2 for two in (False, not bad)]
    mark = (112 * 27 ** 2) ** .25
    return br == F(-7, 6) and near(floor[0], 3.385, .001) and near(floor[1], 2.585, .001) and near(warm[0], .0655, .01) \
        and near(warm[1], .0442, .01) and near(mark, 16.9, .001), dict(floor=floor, warm=warm, mark=mark)


def q17(bad=False):
    """c(n), our plane turned over a level strip: by the plain law the second of the two that may stand; one constant for
    all the bulk is off there by a^2/(3 l^2), or our planes lean by root3 a/(6 l): nothing.  Past a wall a like twin
    would
    need 8 parts in 3 of it: that is no small matter"""
    step = [a * a / 3 / l / l for a, l in zip(WALL, ELL)]
    lean = [math.sqrt(3) * a / 6 / l for a, l in zip(WALL, ELL)]
    s = [F(-1), F(0), F(1) if not bad else F(2)]                       # outside, strip, outside; our push, then its twin
    n = [F(-1, 2), F(1, 2), F(-1, 2)]
    alike = s[0] ** 2 - s[2] ** 2 == n[2] ** 2 - n[0] ** 2 == 0
    return alike and near(step[0], 5.4e-35, .01) and near(step[1], 2.1e-39, .01) and near(lean[0], 3.7e-18, .01), \
        dict(step=step, lean=lean, past_a_wall=F(9 - 1, 3))


CHECKS = [q01, q02, q03, q04, q05, q06, q07, q08, q09, q10, q11, q12, q13, q14, q15, q16, q17]
READ = {"0811.1989": [(2, "the mixing has induced an effective"), (2, "instead of the pure")],
        "hep-th_0003197": [(9, "The Nester tensor can be used to provide a bound on the tension")],
        "hep-th_0007209": [(6, "Thus the positive-tension solutions have a null singularity, coinciding with the "
                               "horizon"),
                           (5, "it is necessary that"), (3, "no associated domain wall that can trap")],
        "hep-th_0303113": [(12, "threshold bound state of n parallel"), (12, "are related to the positioning of the "
            "domain walls")],
        "1206.5697": [(33, "same BPS condition")], "hep-th_9911083": [(2, "junctions localize gravity"),
        (5, "has not been constructed")], "1509.06374": [(10, "Weak Gravity")], "2009.12464": [(37, "198851")]}


def read():
    """my own copies: is the phrase on the sheet of the file that I name (the print's page is one or two less)?"""
    flat = lambda t: re.sub(r"[^a-z0-9]", "", re.sub(r"-\s*\n\s*", "", t).lower())
    miss = 0
    if not os.path.isdir(HERE + "lit"):
        print("the papers' texts aren't kept here"); return True
    for p, L in READ.items():
        pages = open(HERE + "lit/" + p + ".txt", encoding="utf8", errors="replace").read().split("\f")
        for sheet, q in L:
            hit = [i + 1 for i, t in enumerate(pages) if flat(q) in flat(t)]
            miss += not hit
            print("%-15s asked %2d found %s | %s" % (p, sheet, hit[:4], q))
    print("not found: %d" % miss)
    return miss == 0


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
        if re.search(r"(?i)brought near|moved from afar|the dial\b|\bdevice\b|bulk (is )?(at "
                     r"rest|still|static|quiet|motionless)", l) \
                and "«" not in l:
            print("word, line %d: %s" % (i, l[:90])); bad += 1
    m = re.search(r"\*\*For M, in plain words\.?\*\*(.*)", "\n".join(L), re.S)
    n, text = len(m.group(1).split()) if m else 999, sum(not l.startswith("|") for l in L)
    print("%d lines, tables excepted (%d with them), %d words for M, %d faults" % (text, len(L), n, bad))
    return bad == 0 and n <= 150 and text <= 120


def quotes(path):
    """every old text stands once in the page it names, or, once seated, its new text does"""
    flat = lambda q: " ".join(re.sub(r"(^|\n)> ?", "\n", q).split()).replace("|", "¦")
    ok = k = 0
    for page, cell in re.findall(r"\| \*\*In `([^`]+)`:\*\* \| (.*?) \|\n", open(path, encoding="utf8").read()):
        if page.endswith(".html") or page.startswith("M-RULINGS"):      # carried there in their own words
            continue
        t = flat(open(D68 + page, encoding="utf8").read())
        for old, new in re.findall(r"«(.*?)» → «(.*?)»", cell):
            n, m = t.count(flat(old)), t.count(flat(new))
            good = n == 1 or m == 1
            k += 1; ok += good
            if not good:
                print("%-28s old %d new %d  %s" % (page, n, m, old[:90]))
    print("texts that stand once: %d of %d" % (ok, k))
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
    if a[0] == "--read":
        return 0 if read() else 1
    if a[0] in ("--lean", "--lint", "--quotes"):
        f = {"--lean": lean, "--lint": lint, "--quotes": quotes}[a[0]]
        own = HERE + "FourWays961.lean" if a[0] == "--lean" else D68 + "FOURWAYS-961.md"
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
