#!/usr/bin/env python3
"""Second reader's own sums on item 899 (LAW36-DEFINE-899, LAW36-PROVE-899). Whole numbers and fractions; stdlib only.
Run: plain (values), --selftest, --mutants, --words (each old wording of the page's table stands once in its page).
Letters: 0 time, 1 2 3 our ways, 4 the depth, 5 6 7 the walls' ways. Ruler (-,+,+,+,+,+,+,+)."""
import math
import os
import random
import re
import sys
from collections import defaultdict
from fractions import Fraction as Fr
from itertools import combinations, combinations_with_replacement as cwr

BIG = 2 ** 31 - 1
R8 = range(8)
M = {}                       # the broken copy that is on, if any
CHECKS = []


def on(k):
    return M.get('x') == k


def check(name, text):
    def deco(f):
        CHECKS.append((name, text, f))
        return f
    return deco


# ---- tables
def Z(n, m=None):
    return [[0] * (m or n) for _ in range(n)]


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def diag(d):
    return [[d[i] if i == j else 0 for j in range(len(d))] for i in range(len(d))]


def mul(a, b):
    bt = list(zip(*b))
    return [[sum(x * y for x, y in zip(r, c) if x and y) for c in bt] for r in a]


def tr(a):
    return [list(c) for c in zip(*a)]


def lin(a, b, s=1, t=1):
    return [[s * x + t * y for x, y in zip(p, q)] for p, q in zip(a, b)]


def flat(a):
    return [x for r in a for x in r]


def nought(a):
    return not any(flat(a))


def skew(d, n=8):
    a = Z(n)
    for (i, j), v in d.items():
        a[i][j], a[j][i] = v, -v
    return a


def rank(rows):
    """rank of rows (lists or dicts) modulo a large prime, sparse; never above the true rank"""
    piv = {}
    for r in rows:
        r = {k: v % BIG for k, v in (r.items() if isinstance(r, dict) else enumerate(r))}
        r = {k: v for k, v in r.items() if v}
        while r:
            k = min(r)
            if k not in piv:
                inv = pow(r[k], BIG - 2, BIG)
                piv[k] = {j: v * inv % BIG for j, v in r.items()}
                break
            f = r[k]
            for j, v in piv[k].items():
                w = (r.get(j, 0) - f * v) % BIG
                if w:
                    r[j] = w
                else:
                    r.pop(j, None)
    return len(piv)


def inverse(a):
    n = len(a)
    m = [[Fr(x) for x in r] + [Fr(int(i == j)) for j in range(n)] for i, r in enumerate(a)]
    for c in range(n):
        p = next(i for i in range(c, n) if m[i][c])
        m[c], m[p] = m[p], m[c]
        m[c] = [x / m[c][c] for x in m[c]]
        for i in range(n):
            if i != c and m[i][c]:
                m[i] = [x - m[i][c] * y for x, y in zip(m[i], m[c])]
    return [r[n:] for r in m]


def parts(n=8):
    out = []
    for i, j in cwr(range(n), 2):
        s = Z(n)
        s[i][j] = s[j][i] = 1
        out.append(((i, j), s))
    return out


PARTS = parts()
RULER = diag([-1] + [1] * 7)


def lines(r):
    """r of the eight directions paired: x-y, then time-z, then depth-wall, then wall-wall"""
    return skew({k: 1 for k in [(1, 2), (0, 3), (4, 5), (6, 7)][:r // 2]})


def paired(r):
    return set(i for k in [(1, 2), (0, 3), (4, 5), (6, 7)][:r // 2] for i in k)


def rnd_skew(rng, n=8, top=4):
    return skew({k: rng.randint(-top, top) for k in combinations(range(n), 2)}, n)


def rnd_sym(rng, n=8, top=3):
    s = Z(n)
    for i, j in cwr(range(n), 2):
        s[i][j] = s[j][i] = rng.randint(-top, top)
    return s


# ---- 1. the law
@check('c1', 'from places and pushes alone: d(Pi)/dt = q F S Pi, any S, any even F, our ruler too; energy kept')
def c1():
    rng, ok = random.Random(1), True
    for t in range(6):
        q, f = Fr(3, 2), rnd_skew(rng)
        s = RULER if t == 0 else rnd_sym(rng)
        # letters z = (x, p); Pi_N = p_N - q x^M F_MN / 2
        P = [[(-q * f[m][k] / 2) for m in R8] + [int(k == m) for m in R8] for k in R8]
        om = Z(16)
        for i in R8:
            om[i][8 + i], om[8 + i][i] = 1, (1 if on('no sign') else -1)
        br = mul(mul(P, om), tr(P))
        ok &= br == [[q * x for x in r] for r in f]
        flow = mul(om, mul(mul(tr(P), s), P))                    # z' = Omega . Hess H . z
        ok &= mul(P, flow) == mul([[q * x for x in r] for r in mul(f, s)], P)
        ok &= flow[:8] == mul(s, P)                               # dx/dt = S Pi
        ok &= nought(lin(mul(tr(mul(f, s)), s), mul(s, mul(f, s))))      # H itself is kept
    return ok, '{Pi, Pi} = qF; X = qFS; six tables, one with our ruler'


@check('c2', 'X = F S over all S is just the set of moves that keep F, 36, when F is nowhere nought')
def c2():
    rng, got = random.Random(2), []
    for _ in range(3):
        f = rnd_skew(rng)
        while rank(f) < 8:
            f = rnd_skew(rng)
        if on('ruler for lines'):
            f = RULER
        rows = [defaultdict(int) for _ in range(64)]              # X F + F X^T = 0, 64 unknowns
        for i in R8:
            for j in R8:
                for k in R8:
                    rows[8 * i + j][8 * i + k] += f[k][j]
                    rows[8 * i + j][8 * j + k] += f[i][k]
        keep = 64 - rank(rows)
        im = rank([flat(mul(f, s)) for _, s in PARTS])
        inside = all(nought(lin(mul(mul(f, s), f), mul(f, tr(mul(f, s))))) for _, s in PARTS)
        got.append((keep, im, inside))
    return got == [(36, 36, True)] * 3, got


# ---- 2. the counts
@check('c3', 'parts that do something to the pushes: 0, 15, 26, 33, 36; both feet paired, one, none')
def c3():
    want = {0: (0, 0, 0, 36), 2: (15, 3, 12, 21), 4: (26, 10, 16, 10), 6: (33, 21, 12, 3), 8: (36, 36, 0, 0)}
    got = {}
    for r in want:
        f, a = lines(r if not on('fewer lines') else max(r - 2, 0)), paired(r)
        feet = [sum(i in a for i in ij) for ij, _ in PARTS]
        got[r] = (rank([flat(mul(f, s)) for _, s in PARTS]), feet.count(2), feet.count(1), feet.count(0))
    return got == want, got


def kept_pairings(xs, n=8):
    """tables W with opposite corners and X^T W + W X = 0 for all X: their number, and the most directions one pairs"""
    un = list(combinations(range(n), 2))
    cols = [[flat(lin(mul(tr(x), skew({k: 1}, n)), mul(skew({k: 1}, n), x))) for k in un] for x in xs]
    rows = [[c[e] for c in cc] for cc in cols for e in range(n * n)]
    # null space over fractions
    piv, m = [], [[Fr(x) for x in r] for r in rows if any(r)]
    basis = []
    for r in m:
        for p, b in basis:
            if r[p]:
                r = [x - r[p] * y for x, y in zip(r, b)]
        p = next((i for i, x in enumerate(r) if x), None)
        if p is not None:
            r = [x / r[p] for x in r]
            basis = [(q, [x - b[p] * y for x, y in zip(b, r)]) for q, b in basis] + [(p, r)]
            piv.append(p)
    free = [i for i in range(len(un)) if i not in piv]
    null = []
    for fr in free:
        v = [Fr(0)] * len(un)
        v[fr] = Fr(1)
        for p, b in basis:
            v[p] = -b[fr]
        null.append(v)
    rng = random.Random(4)
    mix = [sum((rng.randint(1, 99) * v[i] for v in null), Fr(0)) for i in range(len(un))]
    w = [[x.numerator * pow(x.denominator, BIG - 2, BIG) for x in r]
         for r in [[Fr(x) for x in rr] for rr in skew(dict(zip(un, mix)), n)]]
    return len(null), rank(w)


@check('c4', 'the 15, 26 and 33 sit in no copy of the table\'s 36: no pairing of all eight is kept by them together')
def c4():
    got, ok = {}, True
    for r in (2, 4, 6, 8):
        f, a = lines(r), paired(r)
        xs = [mul(f, s) for ij, s in PARTS if not nought(mul(f, s))]
        if on('own only') and r < 8:
            xs = [mul(f, s) for ij, s in PARTS if set(ij) <= a]
        num, most = kept_pairings(xs)
        one = [mul(f, s) for ij, s in PARTS if sum(i in a for i in ij) == 1]
        commute = all(nought(lin(mul(x, y), mul(y, x), 1, -1)) for x, y in combinations(one, 2))
        own = [mul(f, s) for ij, s in PARTS if set(ij) <= a]
        got[r] = (num, most, len(one), commute, killing(own))
        ok &= commute
    want = {2: (15, 6, 12, True, 3), 4: (6, 4, 16, True, 10), 6: (1, 2, 12, True, 21), 8: (1, 8, 0, True, 36)}
    return ok and got == want, got


def killing(xs):
    """rank of the trace form tr(X Y) on a set of moves (nowhere nought just for the table's kind, sp of 2, 4, 6, 8)"""
    return rank([[sum(x[i][k] * y[k][i] for i in R8 for k in R8) for y in xs] for x in xs])


@check('c5', 'with places counted in, the pairing is there for every F (size 1), and all 36 parts drive a move, always')
def c5():
    rng, ok = random.Random(5), True
    clash = {}
    for r in (0, 2, 4, 6, 8):
        f = lines(r)
        om = Z(16)
        for i in R8:
            om[i][8 + i], om[8 + i][i] = 1, (0 if on('no place') else -1)
            for j in R8:
                om[8 + i][8 + j] = f[i][j]
        ok &= rank(om) == 16
        ok &= rank([flat(s) + flat(mul(f, s)) for _, s in PARTS]) == 36
        clash[r] = sum(not nought(lin(mul(mul(s, f), t), mul(mul(t, f), s), 1, -1))
                       for (_, s), (_, t) in combinations(PARTS, 2))
    f = rnd_skew(rng)
    top = [[0] * 8 + r for r in eye(8)]
    ok &= abs(det(top + [[-x for x in e] + g for e, g in zip(eye(8), f)])) == 1
    return ok and clash == {0: 0, 2: 63, 4: 124, 6: 183, 8: 240}, 'couples of 630 that disturb each other: %s' % clash


def det(a):
    m, d = [[Fr(x) for x in r] for r in a], Fr(1)
    for c in range(len(m)):
        p = next((i for i in range(c, len(m)) if m[i][c]), None)
        if p is None:
            return Fr(0)
        if p != c:
            m[c], m[p], d = m[p], m[c], -d
        d *= m[c][c]
        for i in range(c + 1, len(m)):
            if m[i][c]:
                k = m[i][c] / m[c][c]
                m[i] = [x - k * y for x, y in zip(m[i], m[c])]
    return d


def charpoly(a):
    n, c, b = len(a), [Fr(1)], eye(len(a))
    for k in range(1, n + 1):
        b = mul(a, b)
        c.append(-Fr(sum(b[i][i] for i in range(n))) / k)
        b = lin(b, eye(n), 1, c[-1])
    return c                                                      # highest power first


def sturm(p, lo, hi):
    def ev(q, x):
        v = Fr(0)
        for a in q:
            v = v * x + a
        return v

    def rem(a, b):
        a = list(a)
        while len(a) >= len(b):
            k = a[0] / b[0]
            a = [x - k * y for x, y in zip(a, b + [Fr(0)] * (len(a) - len(b)))][1:]
        while a and a[0] == 0:
            a = a[1:]
        return a
    n = len(p) - 1
    s = [p, [c * (n - i) for i, c in enumerate(p[:-1])]]
    while len(s[-1]) > 1:
        r = rem(s[-2], s[-1])
        if not r:
            break
        s.append([-x for x in r])
    ch = lambda x: sum(a * b < 0 for a, b in (lambda v: zip(v, v[1:]))([e for e in (ev(q, x) for q in s) if e]))
    return ch(lo) - ch(hi)


@check('c6', 'our ruler, all eight paired: three pairs swing and one runs off, for every table of lines tried')
def c6():
    rng, seen = random.Random(6), set()
    n = 0
    while n < 40:
        f = rnd_skew(rng)
        if rank(f) < 8:
            continue
        n += 1
        p = charpoly(mul(f, diag([1] * 8) if on('no time') else RULER))
        assert not any(p[1::2])
        q = p[::2]                                                # in the square of the rate
        top = 1 + max(abs(x) for x in q)
        seen.add((sturm(q, -top, Fr(0)), sturm(q, Fr(0), top)))
    return seen == {(3, 1)}, 'swing, run off: %s in 40' % seen


@check('c7', 'four of ours are paired just as strongly as E.B; for two spots E.B is nought on a ball\'s whole skin')
def c7():
    rng, ok = random.Random(7), True
    for _ in range(20):
        E, B = ([rng.randint(-5, 5) for _ in range(3)] for _ in 'EB')
        f = skew({(0, 1): E[0], (0, 2): E[1], (0, 3): E[2], (2, 3): B[0], (1, 3): -B[1], (1, 2): B[2]}, 4)
        eb = sum(x * y for x, y in zip(E, B if not on('across') else B[1:] + B[:1]))
        ok &= det(f) == eb ** 2
    # charge at (-1,0,0), pole at (1,0,0): a point of the unit ball's skin
    for m, n in ((2, 1), (3, 2), (5, 1)):
        c, s = Fr(m * m - n * n, m * m + n * n), Fr(2 * m * n, m * m + n * n)
        ok &= (c + 1) * (c - 1) + s * s == 0
    return ok, 'size = E.B, 20 pairs of fields; nought where the two are seen at a right angle'


# ---- 3. lines in the outside four, and lines from ours to the outside
def weight(f, ginv):
    """T_MN = F_MA g^AB F_NB - g_MN F^2/4 (ruler down = its own inverse here)"""
    ff = mul(mul(f, ginv), tr(f))
    f2 = sum(ginv[i][i] * ff[i][i] for i in R8)
    return lin(ff, ginv, 1, -Fr(f2, 4))


@check('c8', 'lines two and two in the outside four: on our four their weight is the ruler times a number (one light '
    'cone)')
def c8():
    ok = True
    for a, b in ((1, 1), (2, 1), (1, 3)):
        t = weight(skew({(4, 5): a, (6, 7): b} if not on('one foot') else {(3, 5): a, (6, 7): b}), RULER)
        k = -Fr(a * a + b * b, 2)
        ok &= all(t[i][j] == k * RULER[i][j] for i in range(4) for j in R8)
        ok &= all(t[i][j] == 0 for i in R8 for j in R8 if i != j)
        out = [t[i][i] for i in range(4, 8)]
        ok &= out == [Fr(a * a - b * b, 2)] * 2 + [Fr(b * b - a * a, 2)] * 2
    return ok, 'ours: -(a2+b2)/2 x ruler; outside +-(a2-b2)/2, nought if alike; no part with two feet: mirrors ' \
        'see nothing'


@check('c9', 'lines from our three ways to the walls\' three: weight 3/2, pull 1/2 every way in our sky; not the '
    'ruler\'s kind')
def c9():
    f = skew({(1, 5): 1, (2, 6): 1, (3, 7): 1} if not on('uneven') else {(1, 5): 1, (2, 6): 1, (3, 7): 2})
    t = weight(f, RULER)
    d = [t[i][i] for i in R8]
    ok = d == [Fr(3, 2)] + [Fr(-1, 2)] * 3 + [Fr(-3, 2)] + [Fr(-1, 2)] * 3
    # a boost along x with speed 3/5: the weight that a passer-by finds
    b = eye(8)
    b[0][0] = b[1][1] = Fr(5, 4)
    b[0][1] = b[1][0] = Fr(3, 4)
    t2 = mul(mul(b, t), tr(b))
    ok &= t2[0][0] == Fr(3, 2) * Fr(25, 16) - Fr(1, 2) * Fr(9, 16) and t2[0][1] != 0
    return ok, 'T = %s; at 3/5 of light\'s speed it weighs %s and streams' % ([str(x) for x in d], t2[0][0])


@check('c10', 'which turns keep them: none of our sky alone, no boost; three, each with the same turn of the walls\' '
    'ways')
def c10():
    f = skew({(1, 5): 1, (2, 6): 1, (3, 7): 1} if not on('one way bare') else {(1, 5): 1, (2, 6): 1})
    gens = []
    for i, j in list(combinations(range(4), 2)) + list(combinations(range(4, 8), 2)):
        a = Z(8)
        a[i][j], a[j][i] = (1, 1) if i == 0 else (1, -1)
        gens.append(a)
    act = lambda a: flat(lin(mul(a, f), mul(f, tr(a))))
    both = len(gens) - rank([act(a) for a in gens])
    sky = 3 - rank([act(a) for a in gens[3:6]])
    boosts = 3 - rank([act(a) for a in gens[:3]])
    mixed = 9 - rank([act(a) for a in gens[:3] + gens[6:]])
    pair = all(nought(lin(mul(lin(gens[3 + k], g), f), mul(f, tr(lin(gens[3 + k], g)))))
               for k, g in enumerate([gens[9], gens[10], gens[11]]))
    # a quarter turn is one that three walls alike do allow
    q = Z(8)
    for i, j, v in ((0, 0, 1), (3, 3, 1), (4, 4, 1), (7, 7, 1), (1, 2, 1), (2, 1, -1), (5, 6, 1), (6, 5, -1)):
        q[i][j] = v
    quarter = mul(mul(q, f), tr(q)) == f
    return (both, sky, boosts, mixed, pair, quarter) == (3, 0, 0, 0, True, True), (both, sky, boosts, mixed, pair,
        quarter)


@check('c11', 'if light in strong lines obeys the plane\'s own law (676): lines to the outside slow our light, outside '
    'ones don\'t')
def c11():
    B = Fr(1, 10)
    op = lambda f: lin(RULER, mul(mul(f, RULER), f), 1, -1)       # g - F g^-1 F
    g3 = op(skew({(1, 5): B, (2, 6): B, (3, 7): B}))
    g5 = op(skew({(4, 5): B, (6, 7): 2 * B} if not on('one foot') else {(3, 5): B}))
    ok = [g3[i][i] for i in range(4)] == [-1] + [1 + B * B] * 3 and [r[:4] for r in g5[:4]] == [r[:4] for r in RULER[:4]]
    return ok, 'speed squared 1/(1 + B2) every way in our sky; with outside lines 1'


@check('c12', 'even lines through all four outside ways can\'t lie in a bent bulk: a slope of the size would have to '
    'be nought')
def c12():
    f = [[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 2 if not on('one pair') else 0], [0, 0, -2 if not on('one '
        'pair') else 0, 0]]
    return rank(f) == 4, 'F.slope = 0 has only the slope nought (rank %d of 4)' % rank(f)


# ---- 5. the theorems
def lossless(n, pick=None):
    """linear rules from parts to straight-line flows with S.X(S) skew for all S (no part changes its own energy)"""
    B = list(cwr(range(n), 2))
    ent = lambda ij: [ij] if ij[0] == ij[1] else [ij, ij[::-1]]
    rows = []

    def add(row, S, T, a, b):
        for i, c in ent(S):
            if i == a:
                row[(T, c, b)] += 1
    for x, S in enumerate(B):
        for T in B[x:]:
            if on('squares only') and S == T:
                continue
            for a, b in B:
                row = defaultdict(int)
                for p, q in ((S, T), (T, S)):
                    add(row, p, q, a, b)
                    add(row, p, q, b, a)
                rows.append(row)
    if on('squares only'):
        rows = rows[::7]
    return len(B) * n * n - rank(rows)


@check('c13', 'T0 is stronger than it says: "by its slope, one P" needn\'t be assumed; no loss alone leaves P S, P skew')
def c13():
    got = [lossless(n) for n in range(1, 9)]
    return got == [n * (n - 1) // 2 for n in range(1, 9)], 'rules left for 1 to 8 directions: %s = the pairings' % got


def rules(gens, n=8):
    """linear maps from parts to parts (S to W.X) that go along with the turns given: S to A S + S A^T"""
    B = [ij for ij, _ in PARTS]
    pos = {ij: k for k, ij in enumerate(B)}
    rows = []
    for a in gens:
        act = []                                                  # act[k] = image of part k, as numbers on B
        for ij, s in PARTS:
            t = lin(mul(a, s), mul(s, tr(a)))
            act.append({pos[(i, j)]: t[i][j] for i, j in B if t[i][j]})
        inv = defaultdict(dict)
        for k, d in enumerate(act):
            for m, v in d.items():
                inv[m][k] = v
        for k in range(36):
            for m in range(36):
                row = defaultdict(int)                            # rule(act k)[m] - act(rule k)[m]
                for kk, v in act[k].items():
                    row[36 * kk + m] += v
                for mm, v in inv[m].items():
                    row[36 * k + mm] -= v
                rows.append(row)
    return 36 * 36 - rank(rows)


@check('c14', 'the ten turns that keep lines and ruler let 13 rules pass; ask for no loss and two are left, the '
    'pairings')
def c14():
    w = skew({(0, 4): 1, (1, 5): 1, (2, 6): 1, (3, 7): 1})
    un = []
    for i, j in combinations(R8, 2):
        a = Z(8)
        a[i][j], a[j][i] = (1, 1) if i == 0 else (1, -1)
        un.append(a)
    # turns A with A w + w A^T = 0: found by hand from the four pairs, then tested
    U = lambda i, j: un[list(combinations(R8, 2)).index((i, j))]
    g = [U(0, 4), U(1, 5), U(2, 6), U(3, 7)]
    for i, j in ((1, 2), (1, 3), (2, 3)):
        g += [lin(U(i, j), U(i + 4, j + 4)), lin(U(i, j + 4), U(j, i + 4))]
    keep = [a for a in g if nought(lin(mul(a, w), mul(w, tr(a))))]
    total = 28 - rank([flat(lin(mul(a, w), mul(w, tr(a)))) for a in un])
    if on('fewer turns'):
        keep = keep[:4]
    inv = 28 - rank([[lin(mul(a, skew({k: 1})), mul(skew({k: 1}), tr(a)))[i][j] for k in combinations(R8, 2)]
                     for a in keep for i in R8 for j in R8])
    got = (len(keep), total, rules(keep), inv)
    return got == (10, 10, 13, 2), 'turns %d of %d; rules %d; of them without loss %d' % got


@check('c15', 'all 36 turns: one rule only (a square\'s image must be left alone by all that leaves the square alone)')
def c15():
    P = skew({(i, i + 4): 1 for i in range(4)})
    moves = [mul(P, s) for _, s in PARTS]
    if on('fewer moves'):
        moves = [mul(P, s) for ij, s in PARTS if ij[0] < 4 <= ij[1]]
    sq = Z(8)
    sq[0][0] = 1
    X0 = mul(P, sq)
    com = lambda a, b: lin(mul(a, b), mul(b, a), 1, -1)
    # among the moves: those that commute with X0; and the one that stretches it
    ann = [m for m in moves if nought(com(m, X0))]
    h = mul(P, [[int((i, j) in ((0, 4), (4, 0))) for j in R8] for i in R8])
    e = com(h, X0)
    lam = next(e[i][j] // X0[i][j] for i in R8 for j in R8 if X0[i][j])
    rows = []
    for a, k in [(a, 0) for a in ann] + [(h, lam)]:
        for i in R8:
            for j in R8:
                row = defaultdict(int)
                for m in R8:
                    row[8 * m + j] += a[i][m]
                    row[8 * i + m] -= a[m][j]
                row[8 * i + j] -= k
                rows.append(row)
    n = 64 - rank(rows)
    return (len(ann), abs(lam), n) == (28, 2,
        1), '%d leave it alone; flows fit to stand for a square: %d' % (len(ann), n)


@check('c16', 'the ten turns of our four and the depth keep only pairings that are nought there: 3 numbers, walls\' '
    'ways')
def c16():
    five = range(5) if not on('three ways') else range(1, 4)
    gens = []
    for i, j in combinations(five, 2):
        a = Z(8)
        a[i][j], a[j][i] = (1, 1) if i == 0 else (1, -1)
        gens.append(a)
    n, most = kept_pairings(gens)
    return (len(gens), n, most) == (10, 3, 2), 'turns, pairings kept, directions paired at most: %s' % ((len(gens), n,
        most),)


# ---- 4. place with push
@check('c17', 'a small cloud in our four: 10 + 16 + 10 can all be set; freely falling 6 are left, 5 in empty space')
def c17():
    n, g = 4, [-1, 1, 1, 1]
    P = [5, 3, 0, 0]                                              # a push with weight
    pr = list(combinations(range(n), 2))
    un = {}
    for a, b in cwr(range(6), 2):
        un[(a, b)] = len(un)

    def riem(i, j, k, l):
        if i == j or k == l:
            return {}
        s = 1
        if i > j:
            i, j, s = j, i, -s
        if k > l:
            k, l, s = l, k, -s
        a, b = sorted((pr.index((i, j)), pr.index((k, l))))
        return {un[(a, b)]: s}
    rows = []

    def add(row, d, f):
        for k, v in d.items():
            row[k] += f * v
    r = defaultdict(int)
    for t in ((0, 1, 2, 3), (0, 2, 3, 1), (0, 3, 1, 2)):
        add(r, riem(*t), 1)
    rows.append(r)
    ricci = []
    for j, l in cwr(range(n), 2):
        r = defaultdict(int)
        for i in range(n):
            add(r, riem(i, j, i, l), g[i])
        ricci.append(r)
    tide = []
    for m, k in cwr(range(n), 2):
        r = defaultdict(int)
        for a in range(n):
            for b in range(n):
                add(r, riem(m, a, k, b), P[a] * P[b])
        tide.append(r)
    free = rank(rows + tide) - rank(rows)
    empty = rank(rows + ricci + tide) - rank(rows + ricci) if not on('not empty') else free
    return (10 + 16 + 10, free, empty) == (36, 6,
        5), 'tides %d; in empty space %d; in all eight 36 + 64 + 36' % (free, empty)


# ---- 6. what it gives 902
@check('c18', 'all eight paired: the point a thing goes round is moved by none of the 36; such points pair among '
    'themselves')
def c18():
    rng = random.Random(18)
    f = rnd_skew(rng)
    while rank(f) < 8:
        f = rnd_skew(rng)
    fi = inverse(f)
    om = Z(16)                                                    # letters (x, Pi)
    for i in R8:
        om[i][8 + i], om[8 + i][i] = 1, -1
        for j in R8:
            om[8 + i][8 + j] = f[i][j]
    s = 1 if on('wrong side') else -1
    C = [[int(i == j) for j in R8] + [s * x for x in fi[i]] for i in R8]
    Pi = [[0] * 8 + r for r in eye(8)]
    cross = mul(mul(C, om), tr(Pi))
    own = mul(mul(C, om), tr(C))
    ok = nought(cross) and own == fi
    return ok and 36 + 64 + 36 == 16 * 17 // 2, '{centre, push} = 0, {centre, centre} = 1/(qF)'


@check('c19', 'sharing between a thing\'s own halves: the ten and ten never, each of the sixteen always, lines or no '
    'lines')
def c19():
    ok, seen = True, []
    for f in (Z(8), skew({(1, 2): 1, (0, 3): 1}), skew({(1, 2): 1, (0, 3): 2, (4, 5): 1, (6, 7): 1})):
        if on('lines across'):
            f = skew({(1, 5): 1, (2, 6): 1, (3, 7): 1, (0, 4): 1})
        ours, outs = [0, 1, 2, 3, 8, 9, 10, 11], [4, 5, 6, 7, 12, 13, 14, 15]
        for ij, s in PARTS:
            x = [[0] * 8 + r for r in s] + [[0] * 8 + r for r in mul(f, s)]          # letters (x, Pi)
            c = lin(x, tr(x))                                     # first growth of the spread from an even start
            cross = any(c[i][j] for i in ours for j in outs)
            ok &= cross == (ij[0] < 4 <= ij[1])
            seen.append(cross)
        ok &= all(f[i][j] == 0 for i in range(4) for j in range(4, 8))
    return ok, 'share: %d of 36, three settings of lines' % (sum(seen) // 3)


@check('c20', 'sizes: lines strong enough to hide a ladder of heavier copies above 1 TeV; the wave\'s 18 years')
def c20():
    hbar, c, e, me = 1.054571817e-34, 299792458.0, 1.602176634e-19, 9.1093837e-31
    E = 1e12 * e
    w = math.sqrt(2) * hbar * c / E                               # 2 hbar q B c^2 = E^2, w = sqrt(hbar/qB)
    B = E * E / (2 * hbar * e * c * c)
    years = 1 / (1e-21 * e * 10 / me) / 3.15576e7
    if on('one square'):
        w = hbar * c / E / 2
    return (abs(w / 2.79e-19 - 1) < 0.01 and abs(B / 8.45e21 - 1) < 0.01 and abs(years - 18) < 0.3,
            'pair width under %.2g m or lines over %.2g T; %.1f years' % (w, B, years))


@check('c21', 'DEFINE\'s row a and b sizes, again: grain 4.9e-27; 2.5e-25 m, an atom\'s electron, 1 GeV/c on the '
    'hole\'s lines')
def c21():
    hbar, e, c = 1.054571817e-34, 1.602176634e-19, 299792458.0
    a0 = 5.29177e-11
    got = [70 * 4.9e-27 ** 2 / hbar, 70 * 2.5e-25 ** 2 / hbar, 0.667e-9 ** 2 / a0, 10.607e-6 ** 2 / a0]
    p = 1e9 * e / c
    got += [p * w * w / hbar for w in (2.7e-22, 3.3e-20)]
    want = [1.6e-17, 4e-14, 8e-9, 2, 4e-28, 6e-24]
    if on('one square'):
        got[2] = 0.667e-9
    return all(abs(g / w - 1) < 0.12 for g, w in zip(got, want)), ' '.join('%.2g' % g for g in got)


MUT = {'no sign': 'c1', 'ruler for lines': 'c2', 'fewer lines': 'c3', 'own only': 'c4', 'no place': 'c5', 'no '
    'time': 'c6',
       'across': 'c7', 'one foot': 'c8 c11', 'uneven': 'c9', 'one way bare': 'c10', 'one pair': 'c12', 'squares '
       'only': 'c13',
       'fewer turns': 'c14', 'fewer moves': 'c15', 'three ways': 'c16', 'not empty': 'c17', 'wrong side': 'c18',
       'lines across': 'c19', 'one square': 'c20 c21'}


def run(only=None):
    out = []
    for n, t, f in CHECKS:
        if only and n not in only:
            continue
        try:
            ok, v = f()
        except Exception as x:                                    # a crash is a failure, and says so
            ok, v = False, 'crash: %r' % x
        out.append((n, bool(ok), t, v))
    return out


def mutants():
    miss = 0
    for k, want in MUT.items():
        M['x'] = k
        for w in want.split():
            n, ok, _, v = run({w})[0]
            print('caught' if not ok else 'MISSED', k, '->', n)
            miss += ok
    M.clear()
    print(sum(len(w.split()) for w in MUT.values()), 'trials of', len(MUT), 'broken copies,', miss, 'missed')
    return not miss


def words():
    """each old wording of the page's table stands just once in the page it names; new ones carry no banned word"""
    here = os.path.dirname(os.path.abspath(__file__))
    where = {'LAW36-DEFINE-899.md': '../define/', 'LAW36-PROVE-899.md': '../prove/', 'CHECK-36-892.md':
        '../../r892/checkb/'}
    txt, ok, n = open(os.path.join(here, '..', 'CHECK-LAW36-899.md'), encoding='utf-8').read(), True, 0
    for line in txt.splitlines():
        m = re.match(r'\| \*\*In `([^`]+)`:\*\* \| (.*) \|$', line)
        if not m:
            continue
        p = next(q for q in (os.path.join(here, where[m[1]], m[1]), os.path.join(here, '..', m[1]), os.path.join(here,
            m[1]))
                 if os.path.exists(q))
        body = ' '.join(open(p, encoding='utf-8').read().split()).replace('|', '¦')
        for o, w in re.findall(r'«(.*?)» → «(.*?)»', m[2]):
            n += 1
            if body.count(o) > 1:   # in the record the wordings are worked in: each old one is gone, or stands once
                ok = False
                print(body.count(o), 'times in', m[1], ':', o)
            body = body.replace(o, w) if body.count(o) == 1 else body
        if m[1] != 'CHECK-36-892.md' and re.search(r'\bdials?\b', body, re.I):
            ok = False
            print('the dropped word still stands in', m[1])
    long = [i + 1 for i, l in enumerate(txt.splitlines()) if len(l) > 121 and not l.startswith('|')]
    print(n, 'old wordings,', 'each stands once' if ok else 'NOT all right', '; lines', len(txt.splitlines()), 'too '
        'long', long)
    return ok and not long


if __name__ == '__main__':
    if '--mutants' in sys.argv:
        sys.exit(not mutants())
    if '--words' in sys.argv:
        sys.exit(not words())
    res = run()
    for n, ok, t, v in res:
        print('ok  ' if ok else 'FAIL', n, t if '--selftest' in sys.argv and ok else '%s\n        %s' % (t, v))
    print(sum(r[1] for r in res), 'of', len(res), 'hold')
    sys.exit(not all(r[1] for r in res))
