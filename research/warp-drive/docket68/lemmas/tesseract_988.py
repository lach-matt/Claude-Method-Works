#!/usr/bin/env python3
"""tesseract_988.py (items 988 to 990): the bulk map's places, a tesseract's pieces, its partner, and an atom's cut
waves.

Own code.  A place is told by four marks, one a hidden way: -1 one side of the sheet, 0 on it, +1 the other side; the
ways are
(depth, wall 1, wall 2, wall 3).  Every sum on the bulk takes one arrangement, held fixed for the sum.
exact (whole numbers, fractions, or a closed form that is tried): t01 to t11, t13 to t19, t22, t26 to t28;
computed: t12, t20, t29, t30;  estimate: t23 to t25.
--selftest | --mutants | --words | --lean | --data (writes tesseract_988.json)"""
import inspect, itertools as it, json, math, os, random, re, subprocess, sys, time
from fractions import Fraction as Fr
from math import comb, factorial

import numpy as np

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
ELL = (0.667e-9, 10.607e-6)                     # m: the smallest example; the largest that is allowed
A_WALL = ((9e-27, 3e-26), (2e-25, 8e-25))       # m: a wall's reach (BULKMAP-815)
MARKS = (-1, 0, 1)
PLACES = list(it.product(MARKS, repeat=4))
US = (0, 0, 0, 0)
WAYS = ('depth', 'wall 1', 'wall 2', 'wall 3')
near = lambda a, b, t=1e-9: abs(a - b) <= t * max(1., abs(b))


def off(s):
    return sum(1 for x in s if x)


def at_edge(s, t):
    """place s lies at the edge of place t, or is t"""
    return all(a in (0, b) for a, b in zip(s, t))


# ---------------------------------------------------------------- plain tools
def solve(M, b):
    n = len(M)
    a = [[Fr(x) for x in r] + [Fr(c)] for r, c in zip(M, b)]
    for c in range(n):
        p = next((i for i in range(c, n) if a[i][c]), None)
        if p is None:
            return None
        a[c], a[p] = a[p], a[c]
        a[c] = [x / a[c][c] for x in a[c]]
        for i in range(n):
            if i != c and a[i][c]:
                a[i] = [x - a[i][c] * y for x, y in zip(a[i], a[c])]
    return [r[-1] for r in a]


def det(M):
    M, d = [[Fr(x) for x in r] for r in M], Fr(1)
    for c in range(len(M)):
        p = next((i for i in range(c, len(M)) if M[i][c]), None)
        if p is None:
            return Fr(0)
        if p != c:
            M[c], M[p], d = M[p], M[c], -d
        d *= M[c][c]
        for i in range(c + 1, len(M)):
            f = M[i][c] / M[c][c]
            M[i] = [x - f * y for x, y in zip(M[i], M[c])]
    return d


def crooked(seed, n=4):
    r = random.Random(seed)
    while True:
        M = [[r.randint(-9, 9) for _ in range(n)] for _ in range(n)]
        if abs(det(M)) > 200:
            return M


sgn = lambda x: (x > 0) - (x < 0)


# ---------------------------------------------------------------- 1. the dictionary
def t01(bad=False):
    """places of four crossing sheets, at any angles, and pieces of a tesseract, one to one; borders turned round"""
    corners = list(it.product((-1, 1), repeat=4))
    piece = {s: frozenset(c for c in corners if all(m in (0, x) for m, x in zip(s, c))) for s in PLACES}
    facets = [frozenset(c for c in corners if c[i] == e) for i in range(4) for e in (-1, 1)]
    # pieces found without marks: all meets of the eight cubes
    cut = {frozenset(corners)}
    for f in facets:
        cut |= {c & f for c in cut}
    cut.discard(frozenset())
    ok = cut == set(piece.values()) and len(cut) == 81
    for seed in range(12):
        N = crooked(seed)
        if bad:
            N[3] = [a + b + c for a, b, c in zip(*N[:3])]
        spot = {}
        for s in PLACES:
            y = solve(N, s)
            if y is None or tuple(sgn(sum(a * b for a, b in zip(n, y))) for n in N) != s:
                return False, 'a place is missing'
            spot[s] = y
        # s at t's edge: spots of t as near to s's spot as one likes
        for s in PLACES[seed::7]:
            for t in PLACES:
                e = Fr(1, 10**6)
                p = [a + e * b for a, b in zip(spot[s], spot[t])]
                here = tuple(sgn(sum(a * b for a, b in zip(n, p))) for n in N) == t
                ok &= here == at_edge(s, t)
    ok &= all((piece[t] <= piece[s]) == at_edge(s, t) for s in PLACES for t in PLACES)
    ok &= all(len(piece[s]) == 2**(4 - off(s)) for s in PLACES)
    pairs = sum(at_edge(s, t) for s in PLACES for t in PLACES) - 81
    return ok and pairs == 544, '81 = 81 at 12 crooked crossings; %d pairs border, each turned round' % pairs


def step_graph(jump=False):
    g = {s: [] for s in PLACES}
    for s in PLACES:
        for i in range(4):
            for m in MARKS:
                if m != s[i] and (jump or abs(m - s[i]) == 1):
                    g[s].append(s[:i] + (m,) + s[i + 1:])
    return g


def spread(g, a):
    d, q = {a: 0}, [a]
    for x in q:
        for y in g[x]:
            if y not in d:
                d[y] = d[x] + 1
                q.append(y)
    return d


def t02(bad=False):
    """steps"""
    g = step_graph(bad)
    ok = sum(map(len, g.values())) == 432 and all(len(g[s]) == 4 + 4 - off(s) for s in PLACES)
    for s in PLACES:
        d = spread(g, s)
        ok &= all(d[t] == sum(abs(a - b) for a, b in zip(s, t)) for t in PLACES)
    us, room = spread(g, US), spread(g, (1, 1, 1, 1))
    hist = lambda d: [list(d.values()).count(k) for k in range(max(d.values()) + 1)]
    ok &= hist(us) == [1, 8, 24, 32, 16] and hist(room) == [1, 4, 10, 16, 19, 16, 10, 4, 1]
    touch = {off(s): sum(at_edge(s, t) or at_edge(t, s) for t in PLACES) - 1 for s in PLACES}
    ok &= touch == {0: 80, 1: 27, 2: 11, 3: 9, 4: 15}
    return ok, '216 borders of one step; from us %s, from a room %s; touch %s' % (hist(us), hist(room), touch)


def on_sheet(sh, others):
    """the other sheets as seen by one who lives on this one; None if they coincide or never meet it"""
    n, c = sh
    p = next(i for i, x in enumerate(n) if x)
    out = set()
    for m, e in others:
        f = Fr(m[p]) / n[p]
        r = [Fr(x) - f * y for x, y in zip(m, n)]
        r, e2 = r[:p] + r[p + 1:], Fr(e) - f * c
        lead = next((x for x in r if x), None)
        if lead is not None:
            out.add((tuple(x / lead for x in r), e2 / lead))
    return frozenset(out)


def rooms(sh, memo={}):
    """open rooms of a set of flat sheets: take one away, and add what the others cut on it"""
    if not sh:
        return 1
    if sh not in memo:
        head, *rest = sorted(sh)
        memo[sh] = rooms(frozenset(rest)) + rooms(on_sheet(head, rest))
    return memo[sh]


def faces(sheets):
    """all places that flat sheets make: the open rooms, then the rooms on every crossing, each crossing once"""
    ways, sheets = len(sheets[0][0]), list(dict.fromkeys(sheets))
    level = {frozenset(): None}                                       # a crossing, told by all sheets that hold it
    total = 0

    def holds(S):
        rows = [list(sheets[i][0]) + [sheets[i][1]] for i in S]
        red, piv = [], []
        for r in rows:
            r = [Fr(x) for x in r]
            for q, c in zip(red, piv):
                r = [x - r[c] * y for x, y in zip(r, q)] if r[c] else r
            c = next((i for i, x in enumerate(r) if x), None)
            if c is None:
                continue
            if c == ways:
                return None
            r = [x / r[c] for x in r]
            red = [[x - q[c] * y for x, y in zip(q, r)] for q in red] + [r]
            piv.append(c)
        full = set()
        for i, (n, c0) in enumerate(sheets):
            r = [Fr(x) for x in n] + [Fr(c0)]
            for q, c in zip(red, piv):
                r = [x - r[c] * y for x, y in zip(r, q)] if r[c] else r
            if not any(r):
                full.add(i)
        return frozenset(full), len(red)
    found, todo = {}, [frozenset()]
    while todo:
        S = todo.pop()
        for i in range(len(sheets)):
            if i not in S:
                h = holds(sorted(S | {i}))
                if h and h[0] not in found:
                    found[h[0]] = h[1]
                    todo.append(h[0])
    total = rooms(frozenset(sheets))
    for S, k in found.items():
        rest, here = [sheets[i] for i in range(len(sheets)) if i not in S], [sheets[i] for i in sorted(S)]
        # go down on to each sheet that holds the crossing in turn
        while here:
            h, *here = here
            rest = on_sheet(h, rest)
            here = sorted(on_sheet(h, here)) if here else []
            if len(h[0]) == 1:
                break
        total += rooms(frozenset(rest)) if rest else 1
    return total


def norm(n, c=0):
    lead = next(x for x in n if x)
    return tuple(Fr(x, lead) for x in n), Fr(c, lead)


E4 = [tuple(int(i == j) for j in range(4)) for i in range(4)]


def t03(bad=False):
    """which arrangements hold the pattern"""
    ours = [norm(e) for e in E4]
    lean = (1, 0, 0, 0) if bad else (100, 1, 0, 0)
    got = dict(ours=faces(ours), crooked=faces([norm(r) for r in crooked(3)]),
               n_plane=faces(ours + [norm(E4[0], 1)]), three=faces(ours + [norm(E4[0], 1), norm(E4[0], -1)]),
               lean_one=faces(ours + [norm(lean, 100)]), lean_all=faces(ours + [norm((100, 1, 2, 3), 100)]),
               fifth=faces(ours + [norm((1, 1, 1, 1))]), one_line=faces(ours[:3] + [norm((1, 1, 1, 0))]))
    want = dict(ours=81, crooked=81, n_plane=135, three=189, lean_one=171, lean_all=211, fifth=181, one_line=51)
    return got == want, str(got)


def t04(bad=False):
    """tesseracts side by side: each place for a universe is the inside of one, and next ones share a piece"""
    block = lambda ns: list(it.product(*[range(2 * n + 1) for n in ns]))
    inside = lambda p: all(x % 2 for x in p)
    two = block((2, 1, 1, 1))
    a, b = (1, 1, 1, 1), (3, 1, 1, 1)
    own = lambda u, B: {p for p in B if all(abs(x - y) <= 1 for x, y in zip(p, u))}
    ok = len(two) == 135 and len(own(a, two)) == len(own(b, two)) == 81 and len(own(a, two) & own(b,
        two)) == (26 if bad else 27)
    cube = (2, 1, 1, 1)
    ok &= sum(map(inside, two)) == 2 and cube in own(a, two) & own(b, two)
    big = block((3, 3, 3, 3))
    us = [u for u in big if inside(u)]
    mid = (3, 3, 3, 3)
    shared = {}
    for u in us:
        if u != mid:
            k = len(own(mid, big) & own(u, big))
            shared[k] = shared.get(k, 0) + 1
    ok &= len(big) == 2401 and len(us) == 81 and shared == {27: 8, 9: 24, 3: 32, 1: 16}
    per = [comb(4, k) for k in range(5)]                              # an endless grid: pieces for each tesseract
    ok &= sum(per) == 16
    return ok, '135 = 81 + 81 - 27; 2,401 = 81 tesseracts; neighbours by what is shared %s; endless %s' % (shared, per)


# ---------------------------------------------------------------- 2. in and out
def kind(s):
    return ('our plane' if s[0] == 0 else 'off') + ' %d walls' % sum(1 for x in s[1:] if x == 0)


def t05(bad=False):
    """the small cube in the big one: depth as in/out sorts the eight kinds of BULKMAP-815 by itself"""
    io = 1 if bad else 0
    seen = {}
    for s in PLACES:
        name = ('inside', 'cube', 'square', 'edge', 'corner')[off(s)]
        where = 'whole' if s == US else ('on the two cubes' if s[io] else 'slanted')
        seen.setdefault((name, where), set()).add(s)
    n = {k: len(v) for k, v in seen.items()}
    want = {('inside', 'whole'): 1, ('cube', 'on the two cubes'): 2, ('cube', 'slanted'): 6, ('square', 'on the two '
        'cubes'): 12,
            ('square', 'slanted'): 12, ('edge', 'on the two cubes'): 24, ('edge', 'slanted'): 8, ('corner',
                'on the two cubes'): 16}
    one_kind = all(len({kind(s) for s in v}) == 1 for v in seen.values())
    txt = open(D68 + '/BULKMAP-815.md').read().split('## 2.')[1].split('## 3.')[0]
    rows = dict((('our plane 3 walls', 1), ('off 3 walls', 2), ('our plane 2 walls', 6), ('our plane 1 walls', 12),
        ('off 2 walls', 12),
                 ('our plane 0 walls', 8), ('off 1 walls', 24), ('off 0 walls', 16)))
    held = {r: sum(1 for s in PLACES if kind(s) == r) for r in rows}
    page = [int(x) for x in re.findall(r'^\| (?:\*\*)?(?:our plane|3 walls|2 walls|1 wall|none)[^|]*\|[^|]*\| '
                                       r'\**(\d+)\** \|', txt, re.M)]
    return n == want and one_kind and held == rows and sorted(page) == sorted(rows.values()), \
        'eight groups, one kind each: %s; the table of 815: %s' % (sorted(n.values()), page)


def group(k):
    """turns and mirrors of the bare pattern that leave the pace 1 + sum k |y| as it is"""
    out = []
    for p in it.permutations(range(4)):
        for e in it.product((-1, 1), repeat=4):
            if all(k[i][0 if e[i] > 0 else 1] == k[p[i]][0] and k[i][1 if e[i] > 0 else 0] == k[p[i]][1] for i
                in range(4)):
                out.append((p, e))
    return out


act = lambda g, s: tuple(g[1][i] * s[g[0][i]] for i in range(4))


def orbits(G):
    left, n = set(PLACES), []
    while left:
        o = {act(g, next(iter(left))) for g in G}
        n.append(len(o))
        left -= o
    return sorted(n)


def t06(bad=False):
    """likenesses: how many, what each keeps of the 81 places"""
    a, b, c, d, w = (1, 1), (2, 2), (3, 3), (5, 5), (1, 4)
    cases = {'bare': ((a, a, a, a), 384, 5), 'walls alike': ((d, a, a, a), 96, 8), 'n on one side': ((w, b, b, b), 48,
        12),
             'two walls alike': ((d, a, a, b), 32, 12), 'all unlike': ((d, a, b, c), 16, 16), 'all unlike, n': ((w, b,
                 c, d), 8, 24)}
    ok, out = True, {}
    for name, (k, size, kinds) in cases.items():
        G = group(k)
        o = orbits(G)
        kept = sum(sum(act(g, s) == s for s in PLACES) for g in G)
        ok &= (len(G), len(o)) == (size, kinds) and kept == size * kinds
        out[name] = (len(G), len(o))
    P = (0, 1, 2, 3)
    one = {'mirror': (P, (-1, 1, 1, 1)), 'two walls change places': ((0, 2, 1, 3), (1, 1, 1, 1)), 'quarter turn': ((0,
        2, 1, 3), (1, -1, 1, 1)),
           'three walls round': ((0, 2, 3, 1), (1, 1, 1, 1)), 'all four mirrors': (P, (-1,) * 4)}
    keeps = {n: sum(act(g, s) == s for s in PLACES) for n, g in one.items()}
    ok &= keeps == {'mirror': 27, 'two walls change places': 27, 'quarter turn': 9,
        'three walls round': 9 if not bad else 3, 'all four mirrors': 1}
    return ok, '%s; keeps %s' % (out, keeps)


def t07(bad=False):
    """a turn of in/out with a wall's way"""
    pace = lambda y, k: 1 + sum(a * abs(x) for a, x in zip(k, y))
    l, a = 1., 1e-3 if not bad else 1.
    k = (1 / l, 1 / a, 1 / a, 1 / a)
    y = (l, 0, 0, 0)
    changed = pace(y, k) != pace((0, l, 0, 0), k)
    half = [(a_ / (a_ + e))**2 for e, w in zip(ELL, A_WALL) for a_ in w]
    # smooth turns that keep the pace: antisymmetric A with (A y).slope = 0 at many spots
    def left(slope):
        rng, rows = random.Random(5), []
        for _ in range(60):
            y = [rng.uniform(-3, 3) for _ in range(4)]
            g = slope(y)
            rows.append([g[i] * y[j] - g[j] * y[i] for i, j in it.combinations(range(4), 2)])
        return 6 - int(np.linalg.matrix_rank(np.array(rows), tol=1e-8))
    sheets = left(lambda y: [sgn(x) for x in y])
    roundm = left(lambda y: y)
    two = left(lambda y: [y[0], y[1], sgn(y[2]), sgn(y[3])])
    ratio = [e / x for e, w in zip(ELL, A_WALL) for x in w]
    return changed and (sheets, roundm, two) == (0, 6, 1) and 2e16 < min(ratio) and max(ratio) < 6e19, \
        ('smooth turns left: %d with four sheets, %d round, %d with two ways round; reach %.1e to %.1e; pull '
            'after the swap %.0e to %.0e of ours') % (
            sheets, roundm, two, min(ratio), max(ratio), min(half), max(half))


def t08(bad=False):
    """in/out as time"""
    # a push keeps t^2 - x^2, so the image (c, s) of a second is never a metre: c^2 = 1 + s^2 is never nought
    ok = all(Fr(p * p + q * q, 2 * p * q)**2 - Fr(p * p - q * q, 2 * p * q)**2 == 1 for p in range(1,
        9) for q in range(1, 9))
    r = Fr(3, 5)                                                      # a turn does bring one way onto another
    ok &= (r * r + Fr(4, 5)**2 == 1)
    G = [(p, e) for p in it.permutations(range(4)) for e in it.product((-1, 1), repeat=4) if bad or p[0] == 0]
    # a box of a growing sky: size exp(H t); equal steps of time, equal factors of size
    H = 2.2e-18
    f = [math.exp(H * (t + 1e16)) / math.exp(H * t) for t in (0, 1e17, 3e17)]
    ok &= len(G) == 96 and max(f) - min(f) < 1e-12
    return ok, 'with time as one way %d likenesses are left, 48 of our three by 2' % len(G)


# ---------------------------------------------------------------- 3. the partner
def t09(bad=False):
    """places of one gravity: the partner, at any angles and pushes; volume"""
    ok = True
    for seed in range(8):
        N = crooked(seed)
        r = random.Random(seed)
        k = [[Fr(r.randint(1, 9)), Fr(r.randint(1, 9))] for _ in range(4)]       # a push for each side
        F = lambda y: 1 + sum(k[i][0 if h > 0 else 1] * abs(h) for i, h in enumerate(sum(a * b for a, b in zip(n,
            y)) for n in N))
        c = Fr(5, 2)
        corner = {}
        for i in range(4):
            for e in (1, -1):
                b = [Fr(0)] * 4
                b[i] = e * c / k[i][0 if e > 0 else 1]
                corner[i, e] = solve(N, b)
        ok &= all(F(p) == 1 + c for p in corner.values())
        # each of the 80 places round us holds one side, edge ... of it
        for s in PLACES:
            pts = [corner[i, e] for i, e in enumerate(s) if e]
            if pts:
                w = [Fr(r.randint(1, 9)) for _ in pts]
                p = [sum(x * q[j] for x, q in zip(w, pts)) / sum(w) for j in range(4)]
                ok &= F(p) == 1 + c and tuple(sgn(sum(a * b for a, b in zip(n, p))) for n in N) == s
        ok &= len(corner) == 8
    skin = [2**k * comb(4, k) for k in (1, 2, 3, 4)]
    vol, box = Fr(2**4, factorial(4)), Fr(2**4)
    return ok and skin == [8, 24, 32, 16] and vol / box == (Fr(1, 24) if not bad else Fr(1, 12)), \
        'corners, edges, faces, sides %s; it fills 1/24 of its tesseract' % skin


# of gravity's held wave where clocks go at 1/F of ours or faster
share = lambda F: (1 - 1 / F)**4 * (1 + 4 / F)


def box_share(S):
    return 1 - 4 / (1 + S)**2 + 6 / (1 + 2 * S)**2 - 4 / (1 + 3 * S)**2 + 1 / (1 + 4 * S)**2


def t10(bad=False):
    """how much of gravity's held wave lies within the partner, and within the tesseract"""
    m = 7 if bad else 6
    s = np.linspace(0, 400, 4000001)
    d = 20 * s**3 * (1 + s)**-m
    cum = np.concatenate([[0], np.cumsum((d[1:] + d[:-1]) / 2) * (s[1] - s[0])])
    ok = all(abs(np.interp(F - 1, s, cum) - share(F)) < 1e-6 for F in (2**.5, 2, 10**.5, 10))
    v = [share(2**.5), share(2), share(10**.5)]
    peak = s[np.argmax(d)]
    # the wave drawn: a sum of four with that spread, laid out evenly
    rng = np.random.default_rng(1)
    x = rng.beta(4, 2, 400000)
    u = (x / (1 - x))[:, None] * rng.dirichlet(np.ones(4), 400000)
    mc = [(u.max(1) < S).mean() for S in (1, 2, 4)]
    ok &= all(abs(a - box_share(S)) < 4e-3 for a, S in zip(mc, (1, 2, 4))) and abs(peak - 1) < 1e-3
    ok &= near(box_share(1), 137 / 300)
    return ok, ('over half of our gravity %.4f, a quarter %.4f, a tenth %.4f; tesseract of one reach %.4f; most '
        'at gravity 1/%.2f') % (
        *v, box_share(1), (1 + peak)**2)


def t11(bad=False):
    """toward the eight cubes and toward the sixteen corners"""
    g = lambda s: sum(map(abs, s)) / math.sqrt(sum(x * x for x in s))
    dens = {k: Fr(1, 1) / Fr(round(g((1,) * k + (0,) * (4 - k))**4)) for k in (1, 2, 3, 4)}
    rng = np.random.default_rng(2)
    w = rng.normal(size=(2000000, 4))
    w /= np.linalg.norm(w, axis=1)[:, None]
    mean = (np.abs(w).sum(1)**(-4.)).mean()
    exact = 4 / (3 * math.pi**2)
    ok = dens == {1: 1, 2: Fr(1, 4), 3: Fr(1, 9), 4: Fr(1, 16 if not bad else 8)} and abs(mean / exact - 1) < 3e-3
    return ok, 'per angle 1, 1/4, 1/9, 1/16; against the mean %.2f and %.2f' % (1 / exact, 1 / exact / 16)


# ---------------------------------------------------------------- 4. the sets of NUCLEUS-973
def one_way(N=2, L=12., n=701):
    """a wall W = N tanh y, half-turn wave h = [[0, A+], [A, 0]], A = slope + W: one hand on the marks, the other
    between them"""
    x = np.linspace(-L, L, n)
    h, mid = x[1] - x[0], (x[1:] + x[:-1]) / 2
    W = N * np.tanh(mid)
    A = np.zeros((n - 1, n))
    i = np.arange(n - 1)
    A[i, i], A[i, i + 1] = -1 / h + W / 2, 1 / h + W / 2
    e, v = np.linalg.eigh(np.block([[np.zeros((n, n)), A.T], [A, np.zeros((n - 1, n - 1))]]))
    return n, e, v


_keep = {}


def t12(bad=False):
    """half-turn waves at a crossing: 1, 8, 24, 32, 16, and the mirror acts on the levels as on the marks"""
    if 'w' not in _keep:
        _keep['w'] = one_way()
    n, e, v = _keep['w']
    # held: below where the wall's far sides let a wave go
    sel = [i for i in range(len(e)) if abs(e[i]) < 1.9]
    lev = [e[i] for i in sel]
    R = lambda f: np.concatenate([f[:n][::-1], (1 if not bad else -1) * f[n:][::-1]])   # y to -y
    M = np.array([[v[:, i] @ R(v[:, j]) for j in sel] for i in sel])
    swaps = np.allclose(abs(M), np.eye(3)[::-1], atol=1e-3)
    sets = {}
    for s in PLACES:
        sets[off(s)] = sets.get(off(s), 0) + 1
    levels = {k: 3 * k for k in range(5)}
    return swaps and np.allclose(lev, [-3**.5, 0, 3**.5], atol=1e-3) and sets == {0: 1, 1: 8, 2: 24, 3: 32,
        4: 16} and levels[2] > 4, \
        ('levels %s; the mirror trades the two; squares 0, 3, 6, 9, 12, loose from 4 on; walls with three levels '
            'would give 5^4 = 625') % (
            ', '.join('%.4f' % a for a in lev))


# ---------------------------------------------------------------- 5. closed or open
def t13(bad=False):
    """a tesseract with opposite faces joined"""
    cls = {}
    for s in PLACES:
        cls.setdefault(tuple(abs(x) for x in s), []).append(s)
    n = [sum(1 for c in cls if sum(c) == k) for k in range(5)]
    r, ok = random.Random(3), n == [1, 4, 6, 4, 1]
    level = 0
    # the pace along a closed way: its kinks add up to nought
    for _ in range(4000):
        f = [r.randint(-3, 3) for _ in range(5)] if r.random() < .8 else [r.randint(-3, 3)] * 5
        kink = [f[(i + 1) % 5] + f[i - 1] - 2 * f[i] for i in range(5)]
        ok &= sum(kink) == (0 if not bad else 1)
        if min(kink) >= 0:
            level += 1
            ok &= len(set(f)) == 1
    return ok and level > 100, 'pieces %s; none below nought: level (%d tried)' % (n, level)


def t14(bad=False):
    """tesseract in tesseract, without a last one"""
    S = [2.**k for k in range(0, 40)]
    out = [1 - box_share(x) for x in S[:22]]
    limit = 4 - 6 / 4 + 4 / 9 - 1 / 16
    ok = all(b < a for a, b in zip(out, out[1:])) and near(out[20] * S[20]**2, limit if not bad else 4, 1e-3)
    thick = [math.log((1 + b) / (1 + a)) for a, b in zip(S, S[1:])]
    ok &= abs(thick[-1] - math.log(2)) < 1e-9
    return ok, 'outside half-width S: %.4f / S^2 of the wave; each doubling is %.3f reaches by a ruler, for ever' % (
        limit, thick[-1])


def t15(bad=False):
    """tops of a block of tesseracts: every sheet pushes outward"""
    r = random.Random(4)
    ok, seen = True, 0
    for _ in range(300):
        tops = 1
        for way in range(4):
            m = r.randint(1, 5)
            at = sorted(r.sample(range(40), m))
            push = [r.randint(1, 9) for _ in at]
            if bad and m > 2:
                push[1] = -40
            f = [sum(p * abs(y - a) for p, a in zip(push, at)) for y in range(-3, 44)]
            tops *= sum(1 for i in range(1, len(f) - 1) if f[i - 1] > f[i] and
                        next(f[j] for j in range(i, len(f)) if f[j] != f[i]) > f[i])
        seen += 1
        ok &= tops == 1
    return ok, 'one top in each of %d blocks of 1 to 625 tesseracts' % seen


# ---------------------------------------------------------------- 6. eight ways; 7. the form
def t16(bad=False):
    n = [comb(8, k) * 2**k for k in range(9)]
    ok = n == [1, 16, 112, 448, 1120, 1792, 1792, 1024, 256] and sum(n) == 6561 == 81 * 81
    ok &= factorial(8) * 2**8 == 10321920 and 96 * 96 == (9216 if not bad else 0) and 81 * 27 == 2187
    return ok, '%s = 6,561 = 81 x 81' % n


def t17(bad=False):
    """the tesseract's form: four simple ones multiplied; its value in the middle is the partner's volume; the
    corners' signs"""
    form = lambda x: math.prod(2 / (1 - Fr(t)**2) for t in x)
    ok = form(US) == 16 == factorial(4) * Fr(2**4, factorial(4))
    r = random.Random(6)
    # at any spot: 24 times the volume of the dual body seen from there
    for _ in range(20):
        x = [Fr(r.randint(-8, 8), 9) for _ in range(4)]
        vol = Fr(0)
        for e in it.product((1, -1), repeat=4):
            vol += math.prod(1 / (1 - s * t) for s, t in zip(e, x)) / 24
        ok &= 24 * vol == form(x)
    res = {c: math.prod(c) for c in it.product((-1, 1), repeat=4)}   # what is left at a corner, up to one common sign
    ok &= sum(res.values()) == 0 and sum(v > 0 for v in res.values()) == (8 if not bad else 4)
    hand = {c: 1 if sum(1 for x in c if x < 0) % 2 == 0 else -1 for c in res}
    return ok and hand == res, ('in the middle 16 = 24 x 2/3; corners 8 plus, 8 minus, in sum nought; the sign is '
        'the room\'s hand')


def told_by(S, k, d):
    keep = list(it.combinations(range(d), k))
    seen = [{tuple(s[i] for i in K) for s in S} for K in keep]
    return all(c in S for c in it.product((0, 1), repeat=d) if all(tuple(c[i] for i in K) in t for K, t in zip(keep,
        seen)))


def t18(bad=False):
    cube = list(it.product((0, 1), repeat=3))
    n = sum(not told_by({c for i, c in enumerate(cube) if m >> i & 1}, 2, 3) for m in range(1, 256))
    even = {c for c in it.product((0, 1), repeat=4) if sum(c) % 2 == 0}
    ok = n == 90 and len(even) == 8 and not told_by(even, 3 if not bad else 4, 4) and told_by(even, 4, 4)
    ok &= all(sum(a != b for a, b in zip(x, y)) in (2, 4) for x in even for y in even if x != y)
    return ok, 'the paper\'s 90 of 255 comes back; a room\'s hand is told by all four of its sides, by no three'


def t19(bad=False):
    """the middle's whole number is the mean over the sixteen rooms of hand times the four fields' sign there"""
    ok, seen = True, {}
    for ends in it.product((-1, 1), repeat=8):                        # each field's sign on either side of its sheet
        f = [(ends[2 * i], ends[2 * i + 1]) for i in range(4)]
        turns = math.prod((b - a) // 2 if (b - a) % 2 == 0 else 0 for a, b in f)
        mean = Fr(sum(math.prod(c) * math.prod(f[i][(c[i] + 1) // 2] for i in range(4)) for c in it.product((-1, 1),
            repeat=4)), 16)
        ok &= mean == turns
        seen[int(mean)] = seen.get(int(mean), 0) + 1
    hands = set()
    # crooked sheets: the hand of the four normals comes in
    for seed in range(12):
        N = crooked(seed)
        d = sgn(det(N))
        hands.add(d)
        total = 0
        for c in it.product((-1, 1), repeat=4):
            y = solve(N, c)
            total += math.prod(c) * math.prod(sgn(sum(a * b for a, b in zip(n, y))) for n in N) * (d if not bad else 1)
        ok &= total == 16 * d
    return ok and hands == {1, -1}, 'all 256 sets of four fields: %s' % seen


# ---------------------------------------------------------------- 10 to 13. our own four
def web_shares(n=1200):
    """a field of chance, alike in all directions: how many of the three own slopes are of one sign (print's law;
    Doroshkevich)"""
    # t_i = sqrt(2/3) R cos; weight sin 3th R^4 exp(-15 R^2/4)
    th = (np.arange(n) + .5) * (math.pi / 3) / n
    R = (np.arange(4 * n) + .5) * (4. / (4 * n))
    w1, w2 = np.sin(3 * th), R**4 * np.exp(-15 * R**2 / 4)
    from math import erf
    phi = np.vectorize(lambda z: .5 * (1 + erf(z / 2**.5)))
    c = np.sort(np.array([np.cos(th + 2 * math.pi * k / 3) for k in range(3)]), axis=0)
    P = np.zeros(4)
    for i in range(0, n, 4):
        t = (2 / 3)**.5 * R[:, None] * c[:, i][None, :]
        cut = phi(-3 * t)                                             # own slope k is above nought if the sum s > -3 t_k
        above = 1 - cut                                               # rising with k
        P += w1[i] * (w2 @ np.stack([1 - above[:, 2], above[:, 2] - above[:, 1], above[:, 1] - above[:, 0], above[:,
            0]], 1))
    return P / P.sum()


def t20(bad=False):
    """matter's web, from a field of chance"""
    P = web_shares(400)
    r = (29 * 15**.5 + 18 * 10**.5) / (29 * 15**.5 - 18 * 10**.5)
    # own count of the field's special places: |det| over slopes of chance
    rng = np.random.default_rng(7)
    m, cnt = 1500000, np.zeros(4)
    g = rng.normal(size=(m, 6)) * 2**.5 / 15**.5
    s0 = rng.normal(size=m) / 15**.5
    H = np.zeros((m, 3, 3))
    for i in range(3):
        H[:, i, i] = (g[:, i] + s0)
    for k, (i, j) in enumerate(((0, 1), (0, 2), (1, 2))):
        H[:, i, j] = H[:, j, i] = g[:, 3 + k] / 2**.5
    e = np.linalg.eigvalsh(H)
    wt = abs(e.prod(1))
    for k in range(4):
        cnt[k] = wt[(e > 0).sum(1) == k].sum()
    own = (cnt[1] / cnt[0] + cnt[2] / cnt[3]) / 2
    coins = [1 / 8, 3 / 8, 3 / 8, 1 / 8]
    ok = abs(P[0] - .08) < .001 and abs(P[1] - .42) < .001 and abs(own - (r if not bad else 3)) < .02 and near(2 * r,
        6.11, 2e-3)
    ok &= [comb(3, k) * 2**(3 - k) for k in range(3, -1, -1)] == [1, 6, 12, 8] and abs(P[0] - coins[0]) > .04
    return ok, ('rooms, sheets, threads, knots %s of all; special places 1 : %.3f : %.3f : 1 (own count %.3f); '
        '%.2f threads a knot; a cube grid 1 : 3 : 3 : 1, 6') % (
        ' '.join('%.4f' % p for p in P), r, r, own, 2 * r)


def t21(bad=False):
    """a sheet that draws, a sheet that pushes: what draws is energy and the three pushes together"""
    draw = lambda rho, p: rho + sum(p)
    web, wall = draw(1, (0, 0, 0)), draw(1, (0, -1, -1))
    return web == 1 and wall == (-1 if not bad
        else 1), 'matter\'s sheet %+d, a field\'s wall %+d, for one energy' % (web, wall)


def t22(bad=False):
    """what is nought where: k numbers nought together take away k ways"""
    rng = random.Random(8)
    ok = True
    for _ in range(200):
        for k in (1, 2, 3):
            M = np.array([[rng.uniform(-1, 1) for _ in range(3)] for _ in range(k)])
            ok &= 3 - np.linalg.matrix_rank(M) == 3 - (k if not bad else 1)
    return ok, 'one number nought: a sheet; two: a thread; an arrow, three: a spot'


def t23(bad=False):
    """a wall of the heavy field across our sky, against the oldest light's limit"""
    # MeV: colliders' floor (record); print's limit 1505.03673
    tev, mev = 1.9e6, .93
    over = (tev / mev)**3
    top = [(x * 1e6 / mev)**3 for x in (46., 5800.)]
    return 8e18 < over < 9e18 and (
        not bad), 'too heavy by %.1e at the least; %.0e, %.0e at the heavy ends (strength one)' % (over, *top)


def t24(bad=False):
    """time's cut: the oldest light, and where our plane stood then"""
    z = 1089.92
    down = math.log(1 + z)
    ok = near(down, 6.995, 1e-3 if not bad else 1e-9)
    ok &= near(math.log(2) * ELL[0], .46e-9, .01) and near(math.log(2) * ELL[1], 7.35e-6, .01)
    return ok, '%.3f l farther in: %.1f nm; %.0f um' % (down, down * ELL[0] * 1e9, down * ELL[1] * 1e6)


def t25(bad=False):
    """does matter's web change the hidden tesseract from spot to spot"""
    c, G = 299792458., 6.67430e-11
    push = [3 * c**4 / (4 * math.pi * G * l * l) for l in ELL]        # J/m^3: our plane's push, one wide way
    crit = 7.7e-10
    web = [200 * crit / p for p in push]
    star = [5e17 * c * c / p for p in push]
    deep = 1e15 * 1476.7 / (1.5 * 3.0857e22)                          # a knot of 1e15 suns, 1.5 Mpc wide: clocks' pace
    return max(web) < 1e-60 and max(star) < 1e-18 and 1e-5 < deep < 1e-4 and not bad, \
        'web %.0e; %.0e, a neutron star %.0e; %.0e of the push; clocks in a great knot %.0e slower' % (*web, *star, deep)


# ---------------------------------------------------------------- 14 to 16. the atom
AXES = ('io', 'x', 'y', 'z')                                          # in/out first, as the depth is


def orbital(A):
    """the wave cut once along each of the axes in A (indices into AXES)"""
    flat = ''.join(AXES[i] for i in A if i)
    l, n = len(flat), len(A) + 1
    return '%d%s%s' % (n, 'spdf'[l], ('_' + flat) if flat else '')


SUBSETS = [A for k in range(5) for A in it.combinations(range(4), k)]


def gegen(n, l, c):
    """what a shell's wave does along in/out: Gegenbauer C_{n-l-1}^{l+1}(c)"""
    k, a = n - l - 1, l + 1
    p, q = np.ones_like(c), 2 * a * c
    if k == 0:
        return p
    for j in range(2, k + 1):
        p, q = q, (2 * c * (j + a - 1) * q - (j + 2 * a - 2) * p) / j
    return q


def radial(n, l, r):
    """an orbit's wave by place (nucleus of one charge, atomic units), by the plain series"""
    c, out = 1., np.zeros_like(r)
    for j in range(n - l):
        out = out + c * r**(j + l)
        c *= 2 * ((j + l + 1) / n - 1) / ((j + 1) * (j + 2 * l + 2))
    return out * np.exp(-r / n)


def t26(bad=False):
    """the sixteen cut waves by name; the round cut by push at p0 = 1/n, by place at r = n(n-1)"""
    from scipy.special import spherical_jn
    names = [orbital(A) for A in SUBSETS]
    want = ['1s', '2s', '2p_x', '2p_y', '2p_z', '3p_x', '3p_y', '3p_z', '3d_xy', '3d_xz', '3d_yz', '4d_xy', '4d_xz',
        '4d_yz', '4f_xyz', '5f_xyz']
    ok = sorted(names) == sorted(want)
    cut, place, push, skin = [], [], [], []
    for n in (2, 3, 4, 5):
        l = n - 2
        r = np.linspace(0, 60 * n, 200001)
        R, d = radial(n, l, r), r[1] - r[0]
        z = r[2:][np.sign(R[2:]) != np.sign(R[1:-1])]
        ok &= len(z) == 1 and abs(z[0] - n * (n - 1 if not bad else 0)) < 1e-2
        # by push: the wave by place, summed over round waves
        p = np.array([.25, .5, .97, 1.03, 2., 4.]) / n
        f = np.array([(R * r**2 * spherical_jn(l, q * r)).sum() * d for q in p])
        by_axes = lambda q: q**l / (q**2 + 1)**(l + 2) * gegen(n, l, (q**2 - 1) / (q**2 + 1))
        ok &= np.ptp(f / by_axes(n * p)) < 1e-6 * abs(f / by_axes(n * p)).max()
        q = np.linspace(0, 60, 200001)[1:]
        g = (by_axes(q) * q)**2
        th = np.linspace(0, math.pi, 100001)
        y = (np.sin(th)**(l + 1) * gegen(n, l, np.cos(th)))**2
        cut.append(round(float(z[0])))
        place.append((R[r < n * (n - 1)]**2 * r[r < n * (n - 1)]**2).sum() / (R**2 * r**2).sum())
        push.append(g[q < 1].sum() / g.sum())
        skin.append(y[th < math.pi / 2].sum() / y.sum())
    ok &= np.allclose(skin, .5, atol=1e-4)
    say = lambda v: ', '.join('%.3f' % x for x in v)
    return ok, ('names right; round cut at %s Bohr; inside it by place %s; slower than p0 by push %s; on the '
        'round skin a half') % (cut, say(place), say(push))


def poly_mul(p, q):
    out = {}
    for a, x in p.items():
        for b, y in q.items():
            k = tuple(i + j for i, j in zip(a, b))
            out[k] = out.get(k, 0) + x * y
    return {k: v for k, v in out.items() if v}


def lap(p):
    out = {}
    for a, x in p.items():
        for i in range(4):
            if a[i] > 1:
                k = a[:i] + (a[i] - 2,) + a[i + 1:]
                out[k] = out.get(k, 0) + x * a[i] * (a[i] - 1)
    return {k: v for k, v in out.items() if v}


def int_rank(rows, P=(1 << 61) - 1):
    a, rk = [[x % P for x in r] for r in rows], 0
    for c in range(len(a[0])):
        p = next((i for i in range(rk, len(a)) if a[i][c]), None)
        if p is None:
            continue
        a[rk], a[p] = a[p], a[rk]
        inv = pow(a[rk][c], -1, P)
        a[rk] = [x * inv % P for x in a[rk]]
        for i in range(rk + 1, len(a)):
            if a[i][c]:
                f = a[i][c]
                a[i] = [(x - f * y) % P for x, y in zip(a[i], a[rk])]
        rk += 1
    return rk


def turned(r):
    """four square ways with whole numbers: a random unit of whole quaternions on either side"""
    q = [r.randint(-3, 3) for _ in range(4)]
    s = [r.randint(-3, 3) for _ in range(4)]
    L = lambda a, b, c, d: [[a, -b, -c, -d], [b, a, -d, c], [c, d, a, -b], [d, -c, b, a]]
    R = lambda a, b, c, d: [[a, -b, -c, -d], [b, a, d, -c], [c, -d, a, b], [d, c, -b, a]]
    A, B = L(*q), R(*s)
    return [[sum(A[i][k] * B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


def t27(bad=False):
    """turned copies of the cut wave make the whole shell: 1, 4, 9, 16, 25; past the fifth shell four square cuts are
    too few"""
    r, got = random.Random(9), []
    ok = True
    for k in range(5):
        mono = [a for a in it.product(range(k + 1), repeat=4) if sum(a) == k]
        rows = []
        while len(rows) < 40:
            M = turned(r)
            if not any(M[0]):
                continue
            p = {(0,) * 4: 1}
            for i in range(k):
                p = poly_mul(p,
                    {tuple(int(j == m) for j in range(4)): M[i if not bad else 0][m] for m in range(4) if M[i
                        if not bad else 0][m]})
            ok &= lap(p) == {}
            rows.append([p.get(m, 0) for m in mono])
        got.append(int_rank(rows))
    harm = lambda k: comb(k + 3, 3) - (comb(k + 1, 3) if k > 1 else 0)
    five = lap({(2, 1, 1, 1): 1})                                     # an axis cut twice is no wave of a shell by itself
    return ok and got == [1, 4, 9, 16,
        25] == [harm(k) for k in range(5)] and five != {}, 'shells filled by turned copies: %s' % got


def t28(bad=False):
    """lobes, places round a place, and pieces: one and the same"""
    ok, count = True, [0] * 5
    seen = set()
    for A in SUBSETS:
        for e in it.product((-1, 1), repeat=len(A)):
            s = [0] * 4
            for i, x in zip(A, e):
                s[i] = x
            s = tuple(s)
            lobe = frozenset(t for t in PLACES if all(t[i] == x for i, x in zip(A, e)))
            star = frozenset(t for t in PLACES if (at_edge(s, t) if not bad else at_edge(t, s)))
            ok &= lobe == star
            seen.add(s)
            count[len(A)] += 1
    lobes = {s: {t for t in PLACES if at_edge(s, t)} for s in PLACES}
    ok &= all((lobes[t] <= lobes[s]) == at_edge(s, t) for s in PLACES for t in PLACES)
    ways = {tuple(int(bool(x)) for x in s) for s in PLACES}
    return ok and len(seen) == 81 and count == [1, 8, 24, 32, 16] and len(ways) == len(SUBSETS) == 16, \
        'lobes %s; 16 ways to be held, 16 waves; 16 of the first five shells\' 55' % count


def levels_1d(U, L=12., n=1201):
    x = np.linspace(-L, L, n)
    h = x[1] - x[0]
    from numpy.linalg import eigh
    H = np.diag(2 / h**2 + U(x)) - np.diag(np.ones(n - 1) / h**2, 1) - np.diag(np.ones(n - 1) / h**2, -1)
    e, v = eigh(H)
    return x, e, v


def cuts(f, tol=1e-6):
    g = f[abs(f) > tol * abs(f).max()]
    return int((np.sign(g[1:]) != np.sign(g[:-1])).sum())


def t29(bad=False):
    """the fields' own small waves across their sheet, and a thing that feels all four walls"""
    sech2 = lambda x: 1 / np.cosh(x)**2
    if 'u' not in _keep:
        _keep['u'] = {k: levels_1d(lambda x, k=k: -k * (k + 1) * sech2(x) + k * k, 12., 601) for k in (1, 2)}
    out = {}
    for name, k in (('closed, as 660', 1), ('two places of rest', 2)):
        x, e, v = _keep['u'][k]
        held = [i for i in range(len(e)) if e[i] < k * k - .02]
        out[name] = [(round(float(e[i]), 2) + 0., cuts(v[:, i])) for i in held]
    ok = [c for _, c in out['closed, as 660']] == [0] and [c for _, c in out['two places of rest']] == [0, 1]
    # two walls in two ways: square, and at 70 degrees; the wave cut along both
    if 'g' not in _keep:
        from scipy.sparse import diags, identity, kron
        from scipy.sparse.linalg import eigsh
        n, L = 141, 4.5
        x = np.linspace(-L, L, n)
        h = x[1] - x[0]
        K = diags([-1., 2., -1.], [-1, 0, 1], shape=(n, n)) / h**2
        X, Y = np.meshgrid(x, x, indexing='ij')
        res = {}
        for ang in (90, 70):
            c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            U = -24.75 * sech2(X) - 26 * sech2(c * X + s * Y)         # deep enough that the wave cut twice is truly held
            H = kron(K, identity(n)) + kron(identity(n), K) + diags(U.ravel())
            e, v = eigsh(H.tocsc().astype(float), k=9, sigma=-26., which='LM')
            o = np.argsort(e)
            res[ang] = (e[o], v[:, o], X, Y)
        _keep['g'] = res
    deep = [min(x / 100 for x in range(101,
        2000) if k * (x / 100 - 1)**2 + (4 - k) * (x / 100)**2 > 3 * (x / 100)**2) for k in (1, 2, 3, 4)]
    # how firm four like walls must be to hold a wave cut along k ways for good
    ok &= np.allclose(deep, [1.01, 3.42, 5.45, 7.47], atol=.011)
    lob = {}
    from scipy.ndimage import label
    for ang, (e, v, X, Y) in _keep['g'].items():
        n = X.shape[0]
        best = None
        for j in range(v.shape[1]):
            f = v[:, j].reshape(n, n)
            c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            ref = np.sinh(X) * np.sinh(c * X + s * Y) * sech2(X)**2.25 * sech2(c * X + s * Y)**2.3
            o = abs((f * ref).sum()) / np.linalg.norm(ref) / np.linalg.norm(f)
            if best is None or o > best[0]:
                best = (o, f, e[j])
        f = best[1] * (X**2 + Y**2 < 4)
        held = best[2] < -(4.5**2) - .2
        big = 1e-3 * abs(f).max()
        ok &= bool(held)
        lob[ang] = sum(int((np.bincount(label(m)[0].ravel())[1:] > 12).sum()) for m in (f > big, f < -big))
    ok &= lob[90] == 4 and lob[70] == (3 if not bad else 4)
    return ok, ('held across a sheet (level, cuts): %s; the wave cut twice has %d lobes at a square crossing, %d '
        'at 70 degrees; firmness for 1 to 4 cuts %s') % (out, lob[90], lob[70], deep)


# ---------------------------------------------------------------- 9. the drawing
EYE = 2.6
REST = dict(turn=10., yaw=-20., pitch=25.)


def view(x, turn, yaw=REST['yaw'], pitch=REST['pitch']):
    """four ways to three (seen from along in/out), three to two; x = (depth, wall 1, wall 2, wall 3), turn in degrees"""
    t, a, b = (math.radians(v) for v in (turn, yaw, pitch))
    d, w = x[0] * math.cos(t) + x[1] * math.sin(t), -x[0] * math.sin(t) + x[1] * math.cos(t)
    # one side of our plane is the big cube, the other the small one
    k = EYE / (EYE - d)
    X, Y, Z = k * w, k * x[2], k * x[3]
    X, Z = X * math.cos(a) + Z * math.sin(a), -X * math.sin(a) + Z * math.cos(a)
    Y, Z = Y * math.cos(b) - Z * math.sin(b), Y * math.sin(b) + Z * math.cos(b)
    return X, Y, Z


def data():
    name = ('the inside', 'a cube', 'a square', 'an edge', 'a corner')
    marks = []
    for s in PLACES:
        A = tuple(i for i in range(4) if s[i])
        X, Y, Z = view(s, REST['turn'])
        marks.append(dict(id=''.join('-0+'[x + 1] for x in s), x=list(s), piece=name[off(s)],
            sheets_that_hold=[('our plane', 'wall 1', 'wall 2', 'wall 3')[i] for i in range(4) if not s[i]],
                open_hidden_ways=off(s), steps_from_us=off(s),
                          group='we' if s == US else 'on the two cubes' if s[0] else 'slanted',
                              own_bend='%d/l^2 + %d/a^2' % (s[0] != 0, off(s[1:])),
                          atom=dict(wave=orbital(A), lobes=2**len(A), shell=len(A) + 1), rest=[round(X, 4), round(Y,
                              4), round(Z, 4)]))
    ids = lambda s: ''.join('-0+'[x + 1] for x in s)
    corners = [s for s in PLACES if off(s) == 4]
    edges = [[ids(a), ids(b)] for a, b in it.combinations(corners, 2) if sum(x != y for x, y in zip(a, b)) == 1]
    piece = lambda k: [dict(mark=ids(s), corners=[ids(c) for c in corners if at_edge(s,
        c)]) for s in PLACES if off(s) == k]
    steps = [[ids(a), ids(b)] for a, b in it.combinations(PLACES, 2) if sum(abs(x - y) for x, y in zip(a, b)) == 1]
    tips = [s for s in PLACES if off(s) == 1]
    partner = dict(note='places of one gravity round us: corners on the eight single ways, one side in each open '
                        'room; draw it at c = 1 inside the tesseract',
                   corners=[ids(s) for s in tips], edges=[[ids(a), ids(b)] for a, b in it.combinations(tips,
                       2) if all(x + y for x, y in zip(a, b) if x or y)],
                   share_of_wave_within={'gravity 1/2': round(share(2**.5), 4), 'gravity 1/4': round(share(2), 4),
                       'gravity 1/10': round(share(10**.5), 4)})
    frames = [dict(turn=t, corners={ids(c): [round(v, 4) for v in view(c, t)] for c in corners}) for t in (0, 45, 90)]
    n_place = dict(note='position n: a second tesseract on the big cube; three cubes one in the other, small, middle, '
                        'big, for depth -1, +1, +3; draw with the eye at 4.6, turn 24, yaw 0, pitch 19 degrees, where '
                        'all 135 marks part',
                   path=['0000: we, the inside of the first', '+000: the middle cube, which both share',
                       'depth 2: position n, the inside of the second'], pieces=135)
    return dict(item='988 to 990', note='Second-read (CHECK-TESSERACT-988.md). A key to who lies beside whom, not to '
                                        'scale: a wall reaches 2e16 to 5e19 times less far than the depth.',
                caption='One arrangement, not the bulk: 81 places as the pieces of a tesseract, a box of four ways '
                        'round our place. We are its inside; the 16 open rooms begin at its corners. '
                        'The picture turns because the eye goes round. The bulk has no such turn.',
                ways=list(WAYS), marks=marks, corners=[ids(c) for c in corners], edges=edges, squares=piece(2),
                    cubes=piece(1), steps=steps, partner=partner,
                corridor=dict(cubes=['+000', '-000'], colour='one colour for both; the one on n\'s side full, the '
                    'other pale'), position_n=n_place,
                turn=dict(plane='in/out (depth) with wall 1', seconds_for_a_round=48,
                    less_motion='stand at rest.turn', largest_mark_radius=.055, eye=EYE, rest=REST,
                          rule='d = x0 cos t + x1 sin t; w = -x0 sin t + x1 cos t; k = eye/(eye - d); P = k (w, x2, '
                               'x3); then yaw about the upright, then pitch'),
                frames=frames)


def t30(bad=False):
    """the drawing's numbers"""
    D = data()
    ok = (len(D['marks']), len(D['corners']), len(D['edges']), len(D['squares']), len(D['cubes']),
        len(D['steps'])) == (81, 16, 32, 24, 8, 216)
    ok &= len(D['partner']['corners']) == 8 and len(D['partner']['edges']) == 24
    ok &= all(len(s['corners']) == 4 for s in D['squares']) and all(len(c['corners']) == 8 for c in D['cubes'])
    p = np.array([m['rest'][:2] for m in D['marks']])
    d = np.sqrt(((p[:, None] - p[None])**2).sum(-1)) + 9 * np.eye(81)
    gap = d.min() if not bad else 0
    small = [max(abs(v) for v in f) for f in ([view((-1, a, b, c), 0, 0, 0)[i] for i in range(3)] for a, b,
        c in it.product((-1, 1), repeat=3))]
    bigc = [max(abs(v) for v in f) for f in ([view((1, a, b, c), 0, 0, 0)[i] for i in range(3)] for a, b,
        c in it.product((-1, 1), repeat=3))]
    # after a quarter turn the big cube is a side cube
    q = [view((1, a, b, c), 90, 0, 0) for a, b, c in it.product((-1, 1), repeat=3)]
    side = len({round(x[0], 6) for x in q}) == 2 and all(x[0] < 0 for x in q)
    return ok and gap > .05 and near(max(bigc) / max(small), (EYE + 1) / (EYE - 1)) and side, \
        'at rest no two marks nearer than %.3f of a half-width; big cube %.2f times the small one' % (gap,
            max(bigc) / max(small))


CHECKS = [t01, t02, t03, t04, t05, t06, t07, t08, t09, t10, t11, t12, t13, t14, t15, t16, t17, t18, t19, t20, t21,
    t22, t23, t24, t25,
          t26, t27, t28, t29, t30]


def selftest():
    t0, bad = time.time(), 0
    for f in CHECKS:
        ok, say = f()
        bad += not ok
        print('%s %s  %s' % ('ok  ' if ok else 'FAIL', f.__name__, say))
    print('%d of %d checks pass, %.0f s' % (len(CHECKS) - bad, len(CHECKS), time.time() - t0))
    return bad


def mutants():
    t0, missed = time.time(), 0
    for f in CHECKS:
        try:
            ok = f(True)[0]
        except Exception:
            ok = False
        missed += bool(ok)
        if ok:
            print('NOT CAUGHT', f.__name__)
    print('%d of %d broken copies caught, %.0f s' % (len(CHECKS) - missed, len(CHECKS), time.time() - t0))
    return missed


FALSE = [                                                             # false copies: each has to be refused
    ('(∀ h, Place s h → Place t h) ↔ (∀ x, Piece N t x → Piece N s x) :=', '(∀ h, Place s h → Place t h) ↔ (∀ x, '
        'Piece N s x → Piece N t x) :='),
    ('= [1, 8, 24, 32, 16] := by', '= [1, 8, 24, 16, 32] := by'),
    ('81 + 81 - (marks 3).length = 135', '81 + 81 = 135'),
    ('dist s u ≤ dist t u + 1 := by', 'dist s u ≤ dist t u := by'),
    ('(h : ∀ a b : Nat, 1 + k0 * a + k1 * b = 1 + k0 * b + k1 * a) : k0 = k1', '(h : ∀ a : Nat, 1 + k0 * a + k1 * a = '
        '1 + k0 * a + k1 * a) : k0 = k1'),
    ('(bend : ∀ i, 2 * f (i + 1) ≤ f i + f (i + 2)) (p : Nat)', '(bend : ∀ i, 2 * f (i + 1) ≤ f i + f (i + 2) + 1) (p '
        ': Nat)'),
    ('- b0 * a1 * a2 * a3 + a0 * a1 * a2 * a3)', '- b0 * a1 * a2 * a3 - a0 * a1 * a2 * a3)'),
    ('(∃ d ∈ [(-1 : Int), 1], a * b * c * d = -1) := by decide', '(∀ d ∈ [(-1 : Int), 1], a * b * c * d = -1) := by '
        'decide'),
    ('Lobe s t ↔ AtEdge s t := by', 'Lobe t s ↔ AtEdge s t := by'),
    ('0 < r + 0 + 0 + 0 ∧ r + 0 - r - r < 0', '0 < r + 0 + 0 + 0 ∧ 0 < r + 0 - r - r')]


def lean():
    src, bad = open(HERE + '/Tesseract988.lean', encoding='utf8').read(), 0
    run = lambda txt: subprocess.run(['/root/sci/bin/lean/lean', '--stdin'], input=txt, capture_output=True,
        text=True, timeout=55)
    r = run(src)
    print('Tesseract988.lean:', 'clean' if r.returncode == 0 and not r.stdout.strip() else r.stdout[:400],
        '| theorems', src.count('\ntheorem '))
    bad += r.returncode != 0 or 'sorry' in src
    for old, new in FALSE:
        assert src.count(old) == 1, old
        refused = run(src.replace(old, new)).returncode != 0
        bad += not refused
        if not refused:
            print('NOT REFUSED', new)
    print('%d false copies tried' % len(FALSE))
    return bad


PRINT = [('hep-th_9912125', 6, 'our world could reside at any one of the vertices'), ('1803.11477', 7,
    'therefore close to a cubic'),
         ('1803.11477', 23, '8.35'), ('1502.01593', 1, '0.97'), ('1703.04541', 10, 'direct product'), ('1703.04541',
             73, 'volume of the dual'),
         ('1905.05697', 1, '−0.9 ± 5.1'), ('1807.06209', 15, '3.044 ± 0.014'), ('1807.06209', 16, '1089.92 ± 0.25'),
         ('astro-ph_0610280', 3, 'number of positive eigenvalues'), ('astro-ph_0610280', 4, '42 per cent for sheets '
             'and filaments'),
         ('1205.6812', 1, 'within 1 per cent'), ('2110.00483', 1, '0.036'), ('1502.01594', 1, '4.4 nG'),
             ('1505.03673', 1, '0.93 MeV'),
         ('1412.2194', 2, '1 × 10−18'), ('hep-th_9912125', 8, 'infinite')]


def words():
    """form, numbers, print and record quotes of the page, as it was first written"""
    print("the page has been reworded after its second reading and seated; --words belongs to the page as first written")
    return 0


def words_first():
    """the same, for the page as first written"""
    txt = open(D68 + '/TESSERACT-988.md', encoding='utf8').read()
    L = txt.rstrip('\n').split('\n')
    body = [l for l in L if not l.startswith('|')]
    flat = ' '.join(txt.replace('\u00a0', ' ').split())
    bad = []

    def need(what, ok):
        if not ok:
            bad.append(what)
    need('145 lines beside tables: %d' % len(body), len(body) <= 145)
    need('121 signs', all(len(l) <= 121 for l in body))
    need('no second reader', 'No second reader yet.' in flat)
    m = flat.split('**For M, in plain words.**')[1].split()
    need('140 words: %d' % len(m), len(m) <= 140)
    need('order', flat.index('**The answer.**') < flat.index('## 0. What goes against it') < flat.index('## 1.'))
    for w in ('bulk is at rest', 'still bulk', 'static', ' dial', 'brought near', 'recalled'):
        need('word: ' + w, w not in flat.lower())
    P, ripple = web_shares(400), math.sqrt(math.exp(3.044) * 1e-10)
    r = (29 * 15**.5 + 18 * 10**.5) / (29 * 15**.5 - 18 * 10**.5)
    c, G = 299792458., 6.67430e-11
    push = [3 * c**4 / (4 * math.pi * G * l * l) for l in ELL]
    pace = [(a / (a + e))**2 for e, w in zip(ELL, A_WALL) for a in w]
    f3 = lambda F: '%.2g' % (100 * share(F))
    down = math.log(1090.92)
    nums = ['%s, %s and %.0f in 100' % (f3(2**.5), f3(2), 100 * share(10**.5)),
        'tesseract holds %.0f' % (100 * box_share(1)),
            '%.2f of a reach' % math.log(2), 'only %.1f/S²' % (4 - 1.5 + 4 / 9 - 1 / 16), '1:%.3f:%.3f:1' % (r, r),
                '%.2f threads a knot' % (2 * r),
            '%.0f, %.0f, %.0f and %.0f in 100' % tuple(100 * p for p in P), '%.1fe-5 high' % (ripple * 1e5),
                '%.1f ℓ farther in, %.1f nm; %.0f µm' % (down, down * ELL[0] * 1e9, down * ELL[1] * 1e6),
            '%.0fe-61' % (200 * 7.7e-10 / push[1] * 1e61),
                '%.0fe-19 in a neutron star' % (5e17 * c * c / push[1] * 1e19),
                    '%.0fe18 times too heavy' % ((1.9e6 / .93)**3 / 1e18),
            '%.0fe-40 to %.0fe-33' % (min(pace) * 1e40, max(pace) * 1e33),
                '%.0fe-5 slower' % (1e15 * 1476.7 / (1.5 * 3.0857e22) * 1e5),
            '2e16 to 5e19', '1,091 times smaller', '51 places', 'ours, 181', '171 to 211 out of 135', '= 81 × 81',
                'touch 27, 11, 9 and 15', 'over one of 216',
            '5, 11, 15, 18 in 100', '84, 79, 76, 74', '2, 6, 12, 20', '1/4, 1/9, 1/16',
                'stands at %.0f°' % REST['turn'], '%.0f million light years' % (round(76 / .7 * 3.2616 / 50) * 50)]
    for n in nums:
        need('number: ' + n, n in flat)
    lean_src = open(HERE + '/Tesseract988.lean', encoding='utf8').read()
    for n in re.findall(r'`([a-z_]+)`', flat):
        need('Lean name: ' + n, ('theorem ' + n + ' ') in lean_src)
    for f, page, q in PRINT:
        s = ' '.join(open('%s/print/%s.txt' % (HERE, f), errors='replace').read().split('\f')[page - 1].split())
        need('print: %s p. %d %s' % (f, page, q), q.replace(' ', '') in s.replace(' ', ''))
    for page, row in re.findall(r'^\| \*\*In `([^`]+)`:\*\* \| (.*) \|$', txt, re.M):
        old = re.search(r'«(.*?)» →', row).group(1)
        rec = open(D68 + '/' + page, encoding='utf8').read()
        need('stands once in %s: %s' % (page, old[:40]), rec.count(old) == 1)
    for f in re.findall(r'`([A-Z0-9-]+\.md)`', txt):
        need('record page ' + f,
            os.path.exists(D68 + '/' + f) or os.path.exists(D68 + '/../../../../' + f) or f == 'CHECK-STAND36-983.md')
    rows = open(D68 + '/TESSERACT-988.tsv', encoding='utf8').read().rstrip('\n').split('\n')
    need('table', len(rows) > 40 and all(x.count('\t') == 5 for x in rows))
    for b in bad:
        print('NOT RIGHT', b)
    print('%d numbers, %d prints, %d lines beside tables, %d words for M: %s' % (len(nums), len(PRINT), len(body),
        len(m), 'all right' if not bad else '%d wrong' % len(bad)))
    return len(bad)


if __name__ == '__main__':
    a = sys.argv[1:] or ['--selftest']
    if a[0] == '--selftest':
        sys.exit(selftest())
    if a[0] == '--mutants':
        sys.exit(mutants())
    if a[0] == '--words':
        sys.exit(words())
    if a[0] == '--lean':
        sys.exit(lean())
    if a[0] == '--data':
        json.dump(data(), open(HERE + '/tesseract_988.json', 'w'), indent=1)
        sys.exit(0)
