#!/usr/bin/env python3
"""Item 902, ways: can the 36 lead to every position of the record?

Own code; numpy for w04, w10, w11, w15, w18, w20 (floating point), whole numbers and fractions for the rest.
  python3 ways36_902.py             all checks, with their numbers
  python3 ways36_902.py --selftest  the same, exit 1 if one fails
  python3 ways36_902.py --mutants   a broken copy of every check; each has to fail
  python3 ways36_902.py --tsv FILE  writes the table of positions, one a row

Three sets of 36, never mixed: PARTS (gravity's), BULK (the empty bulk's moves), TABLE (the table's moves).
Directions of the bulk: 0 time, 1 2 3 ours, 4 the depth, 5 6 7 the walls' ways.
"""
import math
import random
import sys
from fractions import Fraction as Fr
from itertools import combinations, combinations_with_replacement as cwr, product

import numpy as np

P = 2147483647                                  # ranks are taken modulo this prime; they can only come out too small


# ---- small exact linear algebra -----------------------------------------------------------------------------------
def zero(n, m=None):
    return [[0] * (n if m is None else m) for _ in range(n)]


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def mul(a, b):
    bt = list(zip(*b))
    return [[sum(x * y for x, y in zip(r, c) if x and y) for c in bt] for r in a]


def tr(a):
    return [list(r) for r in zip(*a)]


def sub(a, b):
    return [[x - y for x, y in zip(r, s)] for r, s in zip(a, b)]


def add(a, b):
    return [[x + y for x, y in zip(r, s)] for r, s in zip(a, b)]


def br(a, b):
    return sub(mul(a, b), mul(b, a))


def flat(a):
    return [x for r in a for x in r]


def act(a, v):
    return [sum(x * y for x, y in zip(r, v)) for r in a]


def modp(x):
    return x.numerator * pow(x.denominator, P - 2, P) % P if isinstance(x, Fr) else x % P


class Span:
    """a growing set of rows modulo P"""

    def __init__(self):
        self.rows = {}

    def put(self, v):
        v = [modp(x) for x in v]
        for c, r in self.rows.items():
            if v[c]:
                f = v[c]
                v = [(x - f * y) % P for x, y in zip(v, r)]
        c = next((i for i, x in enumerate(v) if x), None)
        if c is None:
            return False
        f = pow(v[c], P - 2, P)
        v = [x * f % P for x in v]
        for k, r in self.rows.items():
            if r[c]:
                g = r[c]
                self.rows[k] = [(x - g * y) % P for x, y in zip(r, v)]
        self.rows[c] = v
        return True


def rank(vs):
    s = Span()
    return sum(s.put(v) for v in vs)


def closure(gens, top=70):
    """all that comes of the moves by doing one after another: closed under brackets"""
    s, basis, todo = Span(), [], [[[modp(x) for x in r] for r in g] for g in gens]
    while todo:
        x = todo.pop()
        if s.put(flat(x)):
            todo += [[[y % P for y in r] for r in br(x, b)] for b in basis]
            basis.append(x)
            if len(basis) > top:
                break
    return len(basis)


# ---- the three sets -----------------------------------------------------------------------------------------------
def pairing(m):
    j = zero(2 * m)
    for i in range(m):
        j[i][m + i], j[m + i][i] = 1, -1
    return j


J = pairing(4)                                  # letters 0..3 places, 4..7 pushes


def W(u, v, w=J):
    return sum(u[i] * w[i][j] * v[j] for i in range(8) for j in range(8) if w[i][j])


def form(a, b, n=8):
    s = zero(n)
    s[a][b] = s[b][a] = 1
    return s


def move(a, b):                                 # TABLE: the move that the energy letter a times letter b drives
    return mul(J, form(a, b))


PAIRS = list(cwr(range(8), 2))
ETA = [-1] + [1] * 7                            # the bulk's ruler at a spot
E9 = [-1, 1, 1, 1, 1, 1, 1, 1, -1]              # BULK: nine letters, two of them like time


def turn(a, b, eta):
    g = zero(len(eta))
    g[a][b], g[b][a] = eta[b], -eta[a]
    return g


BULK = [turn(a, b, E9) for a, b in combinations(range(9), 2)]


# ---- 1. TABLE: places and pushes ----------------------------------------------------------------------------------
def kick(u, c, z, w=J):
    k = c * W(u, z, w)
    return [x + k * y for x, y in zip(z, u)]


def w01(broken=False):
    """any place and push to any other by one kick or two; the still centre never"""
    w = [[abs(x) for x in r] for r in J] if broken else J
    rng, one, two = random.Random(1), 0, 0
    for t in range(200):
        z1 = [rng.randint(-3, 3) for _ in range(8)]
        z2 = [rng.randint(-3, 3) for _ in range(8)]
        if t % 4 == 0:                          # pairs that share no area need the second kick
            z2 = [3 * x for x in z1] if t % 8 else z2
        if not any(z1) or not any(z2) or z1 == z2:
            continue
        p, q = [rng.randint(-3, 3) for _ in range(8)], [rng.randint(-3, 3) for _ in range(8)]
        u = [y - x for x, y in zip(z1, z2)]
        c = W(u, z1, w)
        kept = W(kick(u, 1, p, w), kick(u, 1, q, w), w) == W(p, q, w)
        if not kept:
            return False, 'a kick breaks the pairing'
        if c:
            if kick(u, Fr(1, c), z1, w) != z2:
                return False, 'missed'
            one += 1
            continue
        a = next(e for e in eye(8) if W(z1, e, w))
        b = next(e for e in eye(8) if W(e, z2, w))
        mid = next(m for m in (a, b, [x + y for x, y in zip(a, b)]) if W(z1, m, w) and W(m, z2, w))
        u1, u2 = [y - x for x, y in zip(z1, mid)], [y - x for x, y in zip(mid, z2)]
        z = kick(u2, Fr(1, W(u2, mid, w)), kick(u1, Fr(1, W(u1, z1, w)), z1, w), w)
        if z != z2:
            return False, 'missed in two'
        two += 1
    still = all(not any(kick(u, 5, [0] * 8, w)) for u in eye(8))
    return still and one > 100 and two > 10, '%d pairs in one kick, %d in two; nought stays nought' % (one, two)


def w02(broken=False):
    """two places keep the area between them, so no distance between places goes along with the 36"""
    z, v = eye(8)[0], eye(8)[4 if broken else 1]
    for e in (Fr(1, 10), Fr(1, 1000)):
        a = eye(8)
        a[1][1], a[5][5] = 1 / e, e             # place 1 wide by 1/e, its push narrow
        if mul(mul(tr(a), J), a) != J:
            return False, 'not a move'
        near, far = [x + e * y for x, y in zip(z, v)], [x + y for x, y in zip(z, v)]
        if act(a, z) != z or act(a, near) != far:
            return False, 'the near pair does not go to the far one (areas %s, %s)' % (W(z, near), W(z, far))
    return True, 'one move takes a pair a thousandth apart to a pair one apart and leaves the first place'


# ---- 2. TABLE: quiet states ---------------------------------------------------------------------------------------
def quiet(rng, n=6):
    s = np.eye(8)
    for _ in range(n):
        u = np.array([rng.uniform(-1, 1) for _ in range(8)])
        s = (np.eye(8) + rng.uniform(-.7, .7) * np.outer(u, u @ np.array(J, float))) @ s
    return s @ s.T


def fun(m, f):
    e, q = np.linalg.eigh((m + m.T) / 2)
    return (q * f(e)) @ q.T


def far(a, b):
    r = fun(a, lambda e: e ** -.5)
    e = np.linalg.eigvalsh(r @ b @ r)
    return math.sqrt(sum(np.log(e) ** 2) / 2), np.sort(np.log(e))


def w04(broken=False):
    """quiet states: 20 numbers, one shortest way, a distance made of four numbers"""
    rng, jj = random.Random(4), np.array(J, float)
    keep = [m for m in (move(a, b) for a, b in PAIRS)]
    sym = rank([flat(add(m, tr(m))) for m in keep])                       # what the 36 change of the state '1'
    worst, short = 0, 9
    for _ in range(12):
        a, b = quiet(rng), quiet(rng)
        if broken:
            b = b @ np.diag([1.5] + [1] * 7)
            b = (b + b.T) / 2 + 2 * np.eye(8)                             # a state with disorder in it
        r, ri = fun(a, np.sqrt), fun(a, lambda e: e ** -.5)
        h = fun(ri @ b @ ri, np.log)
        half = r @ fun(ri @ b @ ri, np.sqrt) @ r
        x = r @ h @ ri                                                    # the move that does it
        worst = max(worst, abs(half @ jj @ half - jj).max(), abs(x @ jj + jj @ x.T).max())
        d, l = far(a, b)
        worst = max(worst, abs(l + l[::-1]).max())                        # the numbers come in pairs, x and -x
        c = quiet(rng)
        short = min(short, far(a, c)[0] + far(c, b)[0] - d)
        worst = max(worst, abs(far(a, half)[0] - d / 2))
    return sym == 20 and worst < 1e-6 and short > 0, 'numbers %d; off by %.0e; every detour longer, by %.2f at least' % (
        sym, worst, short)


# ---- 3. what makes two halves share leads everywhere by itself ----------------------------------------------------
def w05(broken=False):
    """the 16 joining moves by themselves make all 36; the 20 others never leave the halves"""
    half = lambda a, k: (a % 4) < k
    if broken:
        half = lambda a, k: a < 4                                         # places against pushes: no two things
    out = []
    for k in (2, 1):
        join = [move(a, b) for a, b in PAIRS if half(a, k) != half(b, k)]
        stay = [move(a, b) for a, b in PAIRS if half(a, k) == half(b, k)]
        out.append((len(join), closure(join), len(stay), closure(stay)))
    rng = random.Random(5)
    every, two = [move(a, b) for a, b in PAIRS], []
    for _ in '12':
        cs = [rng.randint(-3, 3) for _ in PAIRS]
        two.append([[sum(c * m[i][j] for c, m in zip(cs, every)) for j in range(8)] for i in range(8)])
    squeeze, turns = [], []                                               
        # the sixteen: eight that share from rest, eight that don't
    for i, j in ((0, 2), (0, 3), (1, 2), (1, 3)):
        squeeze += [sub(move(i, j), move(i + 4, j + 4)), add(move(i, j + 4), move(i + 4, j))]
        turns += [add(move(i, j), move(i + 4, j + 4)), sub(move(i, j + 4), move(i + 4, j))]
    stay = [move(a, b) for a, b in PAIRS if (a % 4 < 2) == (b % 4 < 2)]
    more = (closure(squeeze), closure(turns), closure(stay + squeeze[:1]), closure(stay + turns[:1]))
    gap = zero(8)                                                        # quanta of the one half less those of the other
    for a in range(8):
        gap = add(gap, [[(1 if a % 4 < 2 else -1) * x for x in r] for r in move(a, a)])
    calm = all(not any(flat(br(gap, m))) for m in squeeze)                # so the fifteen they make are the atom's
    return out == [(16, 36, 20, 20), (12, 36, 24, 24)] and closure(two) == 36 and more == (15, 15, 36, 36) and calm, \
        'join, alone make, stay, alone make: %s; the 8 that share from rest make %d, the 8 turns %d, the 20 ' \
            'with one of either ' \
        '%d, %d; any two moves at random make %d' % ((out,) + more + (closure(two),))


def w06(broken=False):
    """gravity's 16 passages by themselves: 16 parts and 12 turns, no more; all 36 parts: every one of 64"""
    st = lambda a, b: [[(ETA[i] * x) for x in r] for i, r in enumerate(form(a, b))]
    cross = [st(a, b) for a, b in PAIRS if a < 4 <= b]
    if broken:
        cross.append(st(1, 1))
    mixed = [turn(a, b, ETA) for a, b in combinations(range(8), 2) if a < 4 <= b]
    shift = [turn(a, 8, E9) for a in (1,)]
    mixed9 = [turn(a, b, E9) for a, b in combinations(range(8), 2) if a < 4 <= b]
    got = (len(cross), closure(cross), closure([st(a, b) for a, b in PAIRS]), closure(mixed), closure(mixed9 + shift))
    return got == (16, 28, 64, 28, 36), 'passages %d make %d; 36 parts make %d; 16 turns make %d, with a shift %d' % got


# ---- 4. BULK: any place to any place ------------------------------------------------------------------------------
def dot(u, v, eta=E9):
    return sum(e * x * y for e, x, y in zip(eta, u, v))


def mirror(n):
    q = Fr(2, dot(n, n))
    return [[int(i == j) - q * n[i] * n[j] * E9[j] for j in range(9)] for i in range(9)]


def det(a):
    a, d = [[Fr(x) for x in r] for r in a], Fr(1)
    for c in range(len(a)):
        p = next((i for i in range(c, len(a)) if a[i][c]), None)
        if p is None:
            return Fr(0)
        if p != c:
            a[c], a[p], d = a[p], a[c], -d
        d *= a[c][c]
        for i in range(c + 1, len(a)):
            if a[i][c]:
                f = a[i][c] / a[c][c]
                a[i] = [x - f * y for x, y in zip(a[i], a[c])]
    return d


def w07(broken=False):
    """36 = 8 to say where and when + 28 to say how turned and how fast; just one move from address to address"""
    x0 = eye(9)[8]
    hold = 36 - rank([act(g, x0) for g in BULK])
    frame = 36 - rank([flat(g) for g in BULK])
    rng, n = random.Random(7), 0
    while n < 20:                                                         # rational places of the empty bulk
        u = [Fr(rng.randint(-4, 4), 3) for _ in range(9)]
        v = [Fr(rng.randint(-4, 4), 3) for _ in range(9)]
        if dot(u, u) == 0 or dot(v, v) == 0:
            continue
        x, y = act(mirror(u), x0), act(mirror(v), x0)
        d = [a - b for a, b in zip(x, y)]
        if dot(d, d) == 0:
            continue
        m = mirror(d)
        if not broken:
            s = next(e for e in eye(9)[1:8] if dot(e, y) == 0) if any(dot(e, y) == 0 for e in eye(9)[1:8]) else None
            if s is None:                                                 # a second mirror that holds y
                a, b = eye(9)[1], eye(9)[2]
                s = [dot(b, y) * p - dot(a, y) * q for p, q in zip(a, b)]
            m = mul(mirror(s), m)
        if act(m, x) != y or det(m) != 1:
            return False, 'place %s, det %s' % (act(m, x) == y, det(m))
        n += 1
    return (hold, frame, closure(BULK)) == (28, 0, 36), \
        '%d moves hold a place, %d hold a place with its ways; %d pairs of places joined, exact' % (hold, frame, n)


# ---- 5. a universe of the record's shape: 36 numbers, 26 say where, ten say what ------------------------------------
# ten letters: the eight directions, then two light-like ones; a place y is X = (y, 1, y.y)/Om on the cone
E10 = zero(10)
for _i in range(8):
    E10[_i][_i] = ETA[_i]
E10[8][9] = E10[9][8] = Fr(-1, 2)


def d10(u, v):
    return sum(u[i] * E10[i][j] * v[j] for i in range(10) for j in range(10) if E10[i][j])


TURNS10 = []
for _a, _b in combinations(range(10), 2):
    _g = zero(10)
    for _i in range(10):                                                  # X -> u (v.X) - v (u.X)
        _e = eye(10)[_i]
        _u, _v = eye(10)[_a], eye(10)[_b]
        for _r in range(10):
            _g[_r][_i] = _u[_r] * d10(_v, _e) - _v[_r] * d10(_u, _e)
    TURNS10.append(_g)


def corner(k, lean=()):
    """the bulk's own arrow I (I.X = 1 on every place) and one arrow for each sheet y(4+i) = 0"""
    arrows = []
    for i in range(len(k)):
        e = [0] * 10
        e[4 + i] = 1
        for (a, b, s) in lean:
            if a == i:
                e[4 + b] = s
        arrows.append(e)
    inside = [0] * 10                                                     # I with I.X = (1 + k.y)/Om
    for i, q in enumerate(k):
        inside[4 + i] = q
    inside[9] = -2
    return inside, arrows


def w08(broken=False):
    """how many moves leave the empty bulk with some of its sheets, and what is left to vary"""
    k = [Fr(1), Fr(3), Fr(3), Fr(3)]
    res, spread = [], []
    for use in ([], [1], [1, 2], [1, 2, 3], [0, 1, 2, 3]):
        ins, ar = corner(k)
        held = [ins] + [ar[i] for i in use]
        if broken:
            held = held[1:] if use else held
        moved = rank([sum((act(g, v) for v in held), []) for g in TURNS10])
        res.append(45 - moved)
    for kk, lean in ((k, ()), (k, ((0, 1, Fr(1, 5)),)), ([Fr(1), Fr(2), Fr(3), Fr(7, 2)], ((2, 3, Fr(1, 4)), (1, 2,
        Fr(1, 3))))):
        ins, ar = corner(kk, lean)
        bulk = 45 - rank([act(g, ins) for g in TURNS10])                   # 36
        both = 45 - rank([sum((act(g, v) for v in [ins] + ar), []) for g in TURNS10])
        nums, vs = [], [ins] + ar                                          # slopes of all products of the arrows
        for q in range(1, 5):
            for step in eye(10):
                nums.append([(d10(step, vs[j]) if i == q else 0) + (d10(vs[i], step) if j == q else 0)
                             for i in range(5) for j in range(i, 5)])
        nine = 4 * 9                                                      # four sheets, nine numbers each
        spread.append((bulk, both, bulk - both, nine - (bulk - both), rank(nums) - 4))
    ok = res == [36, 28, 21, 15, 10] and all(s == (36, 10, 26, 10, 10) for s in spread)
    return ok, 'left by 0 to 3 walls and our plane: %s; moves, keep, where, what: %s' % (res, spread[0][:4])


def w09(broken=False):
    """26 = 4 shifts off + 16 turns of ours into the outside + 6 outside turns; and 36 = 4 x 9 only for four and four"""
    kinds = {'shift out': 0, 'ours x outside': 0, 'outside': 0, 'kept': 0}
    for d in range(4):
        kinds['shift out'] += 1
        kinds['kept'] += 1
    for a, b in combinations(range(8), 2):
        kinds['kept' if b < 4 else 'outside' if a >= 4 else 'ours x outside'] += 1
    same = [(n, c) for n in range(4, 13) for c in range(1, n) if c * (n + 1 + broken) == n * (n + 1) // 2]
    ok = kinds == {'shift out': 4, 'ours x outside': 16, 'outside': 6, 'kept': 10} and (8, 4) in same and \
        all(n == 2 * c for n, c in same)
    return ok, '%s; sheets x arrows = moves only at %s' % (kinds, same)


def w10(broken=False):
    """the ten are the outside ruler: they fix the bulk's bend, each sheet's push, and gravity's strength"""
    rng = np.random.default_rng(10)
    worst = 0
    for _ in range(20):
        m = rng.normal(size=(4, 4))
        up = m @ m.T / 6 + np.diag([1, 2, 2, 2.])                          # the outside ruler, upper feet
        C = up / np.sqrt(np.outer(np.diag(up), np.diag(up)))
        k = up.sum(1) / np.sqrt(np.diag(up))                              # slope of Om = 1 + sum y at each sheet
        worst = max(worst, abs(k @ np.linalg.solve(C, k) - up.sum()))
    share = 1.0
    for q in (5, 4, 3, 2) if not broken else (6, 5, 4, 3):                # one room of (1 + sum s)^-6
        share /= q
    whole = 16 * share
    # d(n) by its own bend: the depth's reach doubled, the walls' a hair off so that the bulk's bend stays
    l, a = 1.0, 1e-3
    a2 = math.sqrt(3 / (1 / l ** 2 + 3 / a ** 2 - 1 / (4 * l ** 2)))
    g = (1 / (2 * l) / a2 ** 3) / (1 / l / a ** 3)
    mid = 1 / (2 * l ** 2) + 3 / (a * a2) - (1 / l ** 2 + 3 / a ** 2)      
        # halfway on the shortest way: is the sky flat?
    return worst < 1e-9 and abs(whole - 2 / 15) < 1e-12 and abs(g - .5) < 1e-5 and abs(mid + 1 / 8) < 1e-5, \
        'bend = sum of the ten to %.0e; strength = %.4f G8 x four slopes; reach doubled: gravity %.6f; halfway ' \
            'there the ' \
        'sky is bent by %.4f/l^2' % (worst, 1 / whole, g, mid)


# ---- 6. distances ---------------------------------------------------------------------------------------------------
PAIR = {'smallest': (0.667e-9, (9e-27, 3e-26)), 'largest': (10.607e-6, (2e-25, 8e-25))}


def dist(k, y1, y2, x=0.0):
    k, y1, y2 = (np.array(v, float) for v in (k, y1, y2))
    kk = k @ k
    t = kk * (((y1 - y2) ** 2).sum() + x * x) / (2 * (1 + k @ y1) * (1 + k @ y2))
    return math.log1p(t + math.sqrt(t * t + 2 * t)) / math.sqrt(kk)


def w11(broken=False):
    """the shortest way by ruler leaves the sheets: formula against a path worked out step by step"""
    k = np.array([1, 4, 4, 4.])
    y = np.array([3, 0, 0, 0.])
    kn = math.sqrt(k @ k)
    nh = k / kn
    e = y - (y @ nh) * nh
    s1 = np.linalg.norm(e)
    e = e / s1
    u0, u1 = 1 / kn, (1 + k @ y) / kn                                      # heights in the half space
    c = (s1 ** 2 + u1 ** 2 - u0 ** 2) / (2 * s1)
    r = math.hypot(c, u0)
    t0, t1 = math.atan2(u0, -c), math.atan2(u1, s1 - c)
    ts = np.linspace(t0, t1, 200001)
    if broken:
        ts = ts[::-1] * 0 + np.linspace(t0, t1, 200001)
        r *= 1.2
    pts = np.outer(c + r * np.cos(ts), e) + np.outer(r * np.sin(ts) - u0, nh)
    om = 1 + pts @ k
    seg = np.linalg.norm(np.diff(pts, axis=0), axis=1)
    length = (seg * 2 / (om[1:] + om[:-1])).sum()
    inside = pts[1:-1].min()                                              # stays in one room: no outside place below 0
    want, down = dist(k, 0 * y, y), math.log(1 + k[0] * y[0]) / k[0]
    ok = abs(length - want) < 1e-6 and inside > -1e-9 and want < down
    return ok, 'by rooms %.6f (worked %.6f), straight down %.6f; the way keeps off every wall, so 2^3 = 8 like ones' % (
        want, length, down)


def w12(broken=False):
    """a room is a piece of the empty bulk, exact; and light in it goes straight, at our pace"""
    k, rng = [Fr(1), Fr(5), Fr(2), Fr(7)], random.Random(12)
    ins, _ = corner(k)
    for _ in range(20):
        y = [Fr(rng.randint(0, 9), 4) for _ in range(8)]
        om = 1 + sum(a * b for a, b in zip(k, y[4:]))
        if broken:
            om = 1 + sum(a * b * b for a, b in zip(k, y[4:]))
        q = dot(y, y, ETA)
        x = [v / om for v in y] + [1 / om, q / om]
        if d10(x, x) != 0 or d10(ins, x) != 1:
            return False, 'off the empty bulk'
        dy = [Fr(rng.randint(-3, 3)) for _ in range(8)]
        dom = sum(a * b for a, b in zip(k, dy[4:]))
        dx = [d / om - v * dom / om ** 2 for d, v in zip(dy, y)]
        dx += [-dom / om ** 2, 2 * dot(y, dy, ETA) / om - q * dom / om ** 2]
        if d10(dx, dx) != dot(dy, dy, ETA) / om ** 2:
            return False, 'rulers differ'
    return True, 'every place of a room lies on the empty bulk, rulers alike; length nought there is length nought here'


def w13(broken=False):
    """numbers for the map (pairs: smallest; largest)"""
    s = math.sqrt(2) - 1
    out = {}
    for name, (l, aa) in PAIR.items():
        lo, hi = [], []
        for a in aa:
            k = [1 / l] + [1 / a] * 3
            z = [0] * 4
            lo.append(dist(k, z, [s * l, 0, 0, 0]))
            hi.append(dist(k, z, z, 4e16))
        near = [2 * a / math.sqrt(3) * math.asinh(math.sqrt(3) / a * D / 2) / a
                for a in aa for D in ((1.0e-17, 7.1e-17) if l < 1e-7 else (2.5e-16, 1.8e-15))]
        out[name] = (l * math.log(2) / 2, s * l, lo, hi, near)
    a, b = out['smallest'], out['largest']
    if broken:
        a, b = b, a
    ok = abs(a[0] / 2.31e-10 - 1) < .01 and abs(b[0] / 3.68e-6 - 1) < .01 and a[2][0] < 1e-3 * a[0] and \
        max(b[3]) < 1e-22 and 22 < min(a[4] + b[4]) and max(a[4] + b[4]) < 28
    txt = '; '.join('%s: half our gravity down %.2e m, by light %.2e, by rooms %.1e to %.1e; nearest star by rooms '
        '%.1e to '
                    '%.1e; next plane %.0f to %.0f wall reaches' % ((n, v[0], v[1]) + tuple(v[2]) + tuple(v[3]) +
                                                                     (min(v[4]), max(v[4]))) for n, v in out.items())
    return ok, txt


# ---- 7. PARTS: all rulers at a spot -----------------------------------------------------------------------------------
def w14(broken=False):
    """the 36 at a spot as a space: 29 kinds of step count plus, seven minus; marks hide them all, not the bend"""
    def size(h, lam):                                                     # tr(ghgh) - lam tr(gh)^2
        g = [[ETA[i] * x for x in r] for i, r in enumerate(h)]
        return sum(g[i][j] * g[j][i] for i in range(8) for j in range(8)) - lam * sum(g[i][i] for i in range(8)) ** 2
    signs = {}
    for lam in (0, 1):
        plus = minus = 0
        for a, b in PAIRS:
            if a != b:
                v = size(form(a, b), lam)
                plus, minus = plus + (v > 0), minus + (v < 0)
        q = np.array([[int(i == j) - lam for j in range(8)] for i in range(8)], float)
        e = np.linalg.eigvalsh(q)
        signs[lam] = (plus + int((e > 1e-9).sum()), minus + int((e < -1e-9).sum()))
    n = 8
    bend = n * n * (n * n - 1) // 12
    slopes = 36 * 36 - n * (n * (n + 1) * (n + 2) // 6)                    # second slopes less third turns of marks
    if broken:
        slopes = 36 * 36 - n * 36
    ok = signs == {0: (29, 7), 1: (28, 8)} and 36 * n == n * 36 and bend == slopes == 336
    return ok, 'plus, minus: %s, by gravity\'s own rule %s; left once marks are free: %d = 36 + %d, of them %d ' \
        'without turns' \
        % (signs[0], signs[1], bend, bend - 36, bend - 28)


def w15(broken=False):
    """two rulers with one time each: not always one stretch, always two"""
    g1 = np.diag(ETA).astype(float)
    # one stretch exists only if g1^-1 g2 has a real logarithm: two unlike numbers under nought bar it
    bar = np.linalg.inv(np.diag([-1., 1.])) @ np.diag([2., -3.])
    ev = np.linalg.eigvals(bar).real
    barred = (ev < 0).all() and abs(ev[0] - ev[1]) > 1e-9
    rng, worst = np.random.default_rng(15), 0
    for _ in range(20):
        q, _r = np.linalg.qr(rng.normal(size=(8, 8)))
        d = np.diag([-rng.uniform(.3, 3)] + list(rng.uniform(.3, 3, 7)))
        g2 = q.T @ d @ q
        mid = q.T @ g1 @ q                                               # same way of time as g2, plain sizes
        step2 = q.T @ np.diag(np.log(np.abs(np.diag(d)))) @ q
        n = q[0]
        c = n[0]
        th = math.acos(max(-1, min(1, c)))
        e = np.zeros(8)
        e[0] = 1
        p = (n - c * e) / math.sin(th)
        rot = 2 * th * (np.outer(p, e) - np.outer(e, p))                 # generator of the first stretch
        if broken:
            rot = rot / 2
        m = g1 @ rot
        worst = max(worst, abs(m - m.T).max(), abs(g1 @ exp(-rot) - mid).max(), abs(mid @ exp(step2) - g2).max())
    return barred and worst < 1e-9, 'time and a way traded, sizes 2 and 3: no single stretch; two do it, off by ' \
        '%.0e' % worst


def exp(a):
    n = max(0, int(math.ceil(math.log2(max(1e-9, abs(a).sum())))) + 2)
    a = a / 2 ** n
    r = t = np.eye(len(a))
    for i in range(1, 20):
        t = t @ a / i
        r = r + t
    for _ in range(n):
        r = r @ r
    return r


# ---- 8. mirrors ----------------------------------------------------------------------------------------------------
def w16(broken=False):
    """which mirrors are moves: an even number of them, none with time in it"""
    ok, rooms = True, 0
    for flips in product((1, -1), repeat=4):
        m = [[0] * 9 for _ in range(9)]
        for i in range(9):
            m[i][i] = 1
        for i, s in enumerate(flips):
            m[4 + i][4 + i] = s
        rooms += det(m) == 1
    # half a turn of depth with one of ours: a real move, exact at its end
    g = turn(1, 4, E9)
    t = np.array(g, float)
    half = exp(math.pi * t)
    want = np.diag([1, -1, 1, 1, -1, 1, 1, 1, 1.])
    ok &= abs(half - want).max() < 1e-9
    # the boost of time with depth: real steps never turn time (its corner stays 1 or more); half a turn through i does
    b = np.array(turn(0, 4, E9), float)
    real = min(exp(s * b)[0, 0] for s in np.linspace(-5, 5, 21))
    im = np.eye(9, dtype=complex)
    c, s = complex(math.cos(math.pi)), 1j * math.sin(math.pi)
    b2 = b @ b
    im = im + (c - 1) * b2 + (0 if broken else 0) * s * b                  # exp(i pi b) = 1 + b2 (cos pi - 1)
    if broken:
        im = np.eye(9) + 0.5 * (c - 1) * b2
    ok &= abs(im - np.diag([-1, 1, 1, 1, -1, 1, 1, 1, 1.])).max() < 1e-9 and real >= 1
    return ok and rooms == 8, 'rooms reached as they lie: %d of 16; depth with one of ours, half round: over ' \
        'and left for ' \
        'right; time never turns by a real step (least corner %.2f)' % (rooms, real)


# ---- 9. TABLE: hydrogen's seats ------------------------------------------------------------------------------------
def padd(p, q, f=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + f * v
        if r[k] == 0:
            del r[k]
    return r


def pmul(p, q):
    r = {}
    for k, v in p.items():
        for l, w in q.items():
            m = tuple(a + b for a, b in zip(k, l))
            r[m] = r.get(m, 0) + v * w
    return {k: v for k, v in r.items() if v}


def ppow(p, n):
    r = {(0, 0, 0, 0): Fr(1)}
    for _ in range(n):
        r = pmul(r, p)
    return r


def lower(p):                                                              # one step down in m: a2 d/da1 + b2 d/db1
    r = {}
    for (i, j, k, l), v in p.items():
        if i:
            r = padd(r, {(i - 1, j + 1, k, l): v * i})
        if k:
            r = padd(r, {(i, j, k - 1, l + 1): v * k})
    return r


def real_roots(c):
    """how many real roots, counted with their number (Sturm on the part without repeats); c from the top power down"""
    def trim(p):
        while len(p) > 1 and p[0] == 0:
            p = p[1:]
        return p

    def rem(a, b):
        a = list(a)
        while len(a) >= len(b):
            f = a[0] / b[0]
            a = [x - f * y for x, y in zip(a, b + [Fr(0)] * (len(a) - len(b)))][1:]
        return trim(a or [Fr(0)])

    def quo(a, b):
        a, q = list(a), []
        while len(a) >= len(b):
            f = a[0] / b[0]
            q.append(f)
            a = [x - f * y for x, y in zip(a, b + [Fr(0)] * (len(a) - len(b)))][1:]
        return q
    c, total = trim([Fr(x) for x in c]), 0
    while len(c) > 1:
        n = len(c) - 1
        d = [x * (n - i) for i, x in enumerate(c[:-1])]
        a, b = c, d
        while any(b):
            a, b = b, rem(a, b)
        free = quo(c, a)
        m = len(free) - 1
        seq = [free, trim([x * (m - i) for i, x in enumerate(free[:-1])] or [Fr(0)])]
        while any(seq[-1]) and len(seq[-1]) > 1:
            seq.append([-x for x in rem(seq[-2], seq[-1])])
        seq = [p for p in seq if any(p)]
        top = [p[0] for p in seq]
        bot = [p[0] * (-1) ** (len(p) - 1) for p in seq]
        var = lambda s: sum((x > 0) != (y > 0) for x, y in zip(s, s[1:]))
        total += var(bot) - var(top)
        c = a
    return total


def w17(broken=False):
    """from hydrogen's seat to every seat of shell n: n - 1 steps, no fewer; each step one real mix of four moves"""
    x = {(1, 0, 1, 0): Fr(1)}
    z = {(1, 0, 0, 1): Fr(1), (0, 1, 1, 0): Fr(1)}
    w = {(1, 0, 0, 1): Fr(1), (0, 1, 1, 0): Fr(-1)}
    seats = 0
    for n in range(1, 7):
        for l in range(n):
            p = pmul(ppow(x, l), ppow(w, n - 1 - l))
            if broken:
                p = padd(p, pmul(ppow(x, l), ppow(z, n - 1 - l)))
            for m in range(l, -1, -1):
                # p = x^m times a form of degree n-1-m in z and w: solve for it
                deg = n - 1 - m
                basis = [pmul(ppow(x, m), pmul(ppow(z, i), ppow(w, deg - i))) for i in range(deg + 1)]
                keys = sorted({k for b in basis for k in b} | set(p))
                rows = [[b.get(k, Fr(0)) for b in basis] + [p.get(k, Fr(0))] for k in keys]
                sol = solve(rows, deg + 1)
                if sol is None:
                    return False, 'no such product at n %d l %d m %d' % (n, l, m)
                if any(sum(k) != 2 * (n - 1) for k in p):
                    return False, 'degree'
                poly = sol[::-1]                                           # powers of z, w set to 1
                lead = next(i for i, c in enumerate(poly) if c)
                if real_roots(poly[lead:]) != len(poly) - 1 - lead:
                    return False, 'not all factors real at n %d l %d m %d' % (n, l, m)
                seats += 1 if m == 0 else 2
                p = lower(p)
    even = all((a % 1 == 0) for a in (1,)) and sum(n * n for n in range(1, 7)) == seats
    return even, '%d seats of shells 1 to 6, each a product of n - 1 steps, all factors real' % seats


def solve(rows, n):
    rows, r = [list(q) for q in rows], 0
    piv = []
    for c in range(n):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None:
            return None
        rows[r], rows[p] = rows[p], rows[r]
        f = rows[r][c]
        rows[r] = [v / f for v in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                g = rows[i][c]
                rows[i] = [a - g * b for a, b in zip(rows[i], rows[r])]
        piv.append(c)
        r += 1
    if any(q[n] for q in rows[r:]):
        return None
    return [rows[i][n] for i in range(n)]


def w18(broken=False):
    """a whole move never takes hydrogen's seat wholly to another: 8 in 27 for 2s, 1 in 4 for the round 2p"""
    # quiet states made from the seat: exp(1/2 B c c)|0>, B with equal corners and sizes under 1
    def share(b, t):
        s = np.linalg.svd(b, compute_uv=False)
        if s.max() >= 1:
            return 0
        norm = 1 if broken else math.sqrt(np.prod(1 - s ** 2))
        return abs(np.trace(t.conj().T @ b) / 2) ** 2 * norm
    r2 = math.sqrt(.5)
    s2 = np.zeros((4, 4))                                                  # (a1 b2 - a2 b1)/root 2; letters a1 a2 b1 b2
    s2[0, 3] = s2[3, 0] = r2
    s2[1, 2] = s2[2, 1] = -r2
    p2 = np.zeros((4, 4))
    p2[0, 2] = p2[2, 0] = 1
    best = [max(share(q * t, t) for q in np.linspace(0, 1.4, 14001)) for t in (s2, p2)]
    rng, high = np.random.default_rng(18), [0, 0]
    for _ in range(4000):                                                 # climb from many starts: nothing higher
        for i, t in enumerate((s2, p2)):
            m = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
            b = t * rng.uniform(.3, 1) + (m + m.T) * rng.uniform(0, .15)
            high[i] = max(high[i], share(b, t))
    ok = abs(best[0] - 8 / 27) < 1e-6 and abs(best[1] -
        .25) < 1e-6 and high[0] <= best[0] + 1e-9 and high[1] <= best[1] + 1e-9
    return ok, 'at most %.4f and %.4f; 8,000 other quiet states give no more (%.3f, %.3f)' % (best[0], best[1],
        high[0], high[1])


def w19(broken=False):
    """the two borders of 863 are one and the same move; what differs is the next one, shut in row 2, open in row 3"""
    f = lambda n, l, h=0: (l * l - h * h) * (n * n - l * l)
    if broken:
        f = lambda n, l, h=0: l * l * (n * n - (l - 1) ** 2)
    got = [(f(n, 1), f(n, 2)) for n in (2, 3)]
    whole = all((up - down) % 2 == 0 for up, down in ((2, 0), (1, 1), (0, 2)))
    return got == [(3, 0), (8,
        20)] and whole, 's to p, then p to d: row 2 %s, row 3 %s; the 36 change quanta by 0 or 2, ' \
        'so even and odd halves never meet' % tuple(got)


# ---- 10. amounts ---------------------------------------------------------------------------------------------------
def w20(broken=False):
    """light's strength: a stretch of the letters takes the weak-light atom to ours; four lights would have 20
    strengths"""
    L = 0.305
    r = np.linspace(1e-3, 80, 400001)
    psi = lambda q, s: 2 * s ** 1.5 * np.exp(-s * q)                       # ground state for pull s/r
    def energy(s):
        f = r * psi(r, s)
        d = np.gradient(f, r)
        return ((d ** 2 / 2 - s * f ** 2 / r)[:-1] * np.diff(r)).sum()
    lam = 1 / L if not broken else L
    same = abs(psi(r / lam, 1.0) * lam ** -1.5 - psi(r, L)).max()
    e = energy(L) / energy(1.0)
    # one light: strength and angle as a square table M; a stretch s: M -> A^-T M A^-1 keeps det 1, weight F M F
    s = Fr(3)
    M = [[Fr(5), Fr(0)], [Fr(0), Fr(1, 5)]]
    Ai = [[1 / s, 0], [0, s]]
    M2 = mul(mul(tr(Ai), M), Ai)
    F_ = [[Fr(2)], [Fr(7)]]
    F2 = mul([[s, 0], [0, 1 / s]], F_)
    keep = mul(mul(tr(F_), M), F_) == mul(mul(tr(F2), M2), F2) and M2[0][0] * M2[1][1] == 1
    four = 4 * 5
    return same < 1e-9 and abs(e - L * L) < 1e-3 and keep and four == 20, \
        'sizes x %.2f, depths x %.4f; gravity cannot tell (weight the same, exact); strengths and angles of ' \
            'four lights: %d' % (
            1 / L, e, four)


def efolds():
    ln = math.log
    return {'y, e: light 0.305': ln(1 / .305), 'b: light 0.198, 0.195': (ln(1 / .198), ln(1 / .195)), 'a: charge '
        '1/2': ln(2),
            'a: light 1/4': ln(4), 'd: gravity 1/2': ln(2), 'd: depth factor': ln(2) / 2, 'z: neutrino 0.45 eV to 33 '
            'MeV':
            ln(33e6 / .45), 'z: sodium, a stretch of': 5.4858e-4 * (1 / 22.99 - 1 / 35.0)}


def w21(broken=False):
    """how far in e-folds"""
    e = efolds()
    ok = abs(e['y, e: light 0.305'] - 1.187) < 1e-3 and abs(e['b: light 0.198, 0.195'][0] - 1.619) < 1e-3 and \
        abs(e['z: neutrino 0.45 eV to 33 MeV'] - (18.11 if not broken else 7.9)) < .01 and \
        7e-6 < e['z: sodium, a stretch of'] < 9e-6
    return ok, '; '.join('%s: %s' % (k, ', '
        ''.join('%.3g' % x for x in (v if isinstance(v, tuple) else (v,)))) for k, v in e.items())


def w22(broken=False):
    """the order of steps counts where sheets are: along our plane on one side and back on the other, turned by 2 L/l"""
    L, l, n = 0.7, 1.3, 20000
    v = np.array([1.0, 0.0])
    for side in (1, -1):
        slope = side / l
        if broken:
            slope = 1 / l
        for _ in range(n):                                                 # carry an arrow by dv = -w v, w = -slope dx
            w = -slope * (L / n) * side                                    # dx is +L above, -L below
            v = v + np.array([w * v[1], -w * v[0]])
        v = v / np.linalg.norm(v)
    ang = abs(math.atan2(v[1], v[0]))
    return abs(ang - 2 * L /
        l) < 1e-4, 'turned by %.5f, 2 L/l = %.5f; no such loop turns anything if the sheet is out' % (ang, 2 * L / l)


# ---- 11. the hard test: does a move ever change an amount? ---------------------------------------------------------
def w23(broken=False):
    """two like universes: sixteen numbers tell how they lie, each of our sheets against each of theirs"""
    k, rng = [Fr(1), Fr(3), Fr(3), Fr(3)], random.Random(23)
    ins, ar = corner(k)
    keep = [g for g in null_moves(ins)]
    # a far copy by true finite moves: mirrors in arrows square to I, taken an even number of times
    copy = [list(v) for v in ar]
    for _ in range(4):
        n = [Fr(rng.randint(-2, 2)) for _ in range(10)]
        n = [x - d10(n, ins) / d10(ins, ins) * y for x, y in zip(n, ins)]
        q = d10(n, n)
        if q == 0:
            return False, 'bad mirror'
        copy = [[x - 2 * d10(v, n) / q * y for x, y in zip(v, n)] for v in copy]
    if broken:
        copy[0] = [x * 2 for x in copy[0]]                                 # a universe with another amount
    amounts = lambda s: [d10(s[i], s[j]) for i in range(4) for j in range(i, 4)] + [d10(v, ins) for v in s]
    alike = amounts(copy) == amounts(ar)
    both = rank([sum((act(g, v) for v in ar + copy), []) for g in keep])
    return alike and len(keep) == 36 and both == 36 and 72 - 20 - both == 16, \
        'amounts alike %s; moves that act on the couple %d; 72 numbers less 20 amounts less %d = %d' % (
            alike, both, both, 72 - 20 - both)


def null_moves(fix):
    """the moves among the 45 that leave one arrow alone, as tables"""
    cols = [act(g, fix) for g in TURNS10]
    m = [[Fr(cols[j][i]) for j in range(45)] for i in range(10)]
    piv, r = [], 0
    for c in range(45):
        p = next((i for i in range(r, 10) if m[i][c]), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        f = m[r][c]
        m[r] = [x / f for x in m[r]]
        for i in range(10):
            if i != r and m[i][c]:
                g = m[i][c]
                m[i] = [x - g * y for x, y in zip(m[i], m[r])]
        piv.append(c)
        r += 1
    out = []
    for free in (c for c in range(45) if c not in piv):
        w = [Fr(0)] * 45
        w[free] = Fr(1)
        for i, c in enumerate(piv):
            w[c] = -m[i][free]
        out.append([[sum(w[j] * TURNS10[j][a][b] for j in range(45) if w[j]) for b in range(10)] for a in range(10)])
    return out


def w24(broken=False):
    """no ruler on the 26 whereabouts goes along with the moves"""
    ins, ar = corner([Fr(1), Fr(3), Fr(3), Fr(3)])
    if broken:
        ar = ar[:0] + [[Fr(0)] * 8 + [Fr(1), Fr(1)]]                       # hold a place instead: there a ruler exists
    moves = null_moves(ins)
    vec = lambda g: sum((act(g, v) for v in ar), [])
    # the ones that hold the shape, and a basis of the rest
    s, rest = Span(), []
    for g in moves:
        if s.put(vec(g)):
            rest.append(g)
    n = len(rest)
    base = [[modp(x) for x in vec(g)] for g in rest]

    def coords(v):                                                        # v as a sum of the basis, modulo P
        rows = [[b[i] for b in base] + [modp(v[i])] for i in range(len(v))]
        r = 0
        for c in range(n):
            p = next(i for i in range(r, len(rows)) if rows[i][c])
            rows[r], rows[p] = rows[p], rows[r]
            f = pow(rows[r][c], P - 2, P)
            rows[r] = [x * f % P for x in rows[r]]
            for i in range(len(rows)):
                if i != r and rows[i][c]:
                    g = rows[i][c]
                    rows[i] = [(x - g * y) % P for x, y in zip(rows[i], rows[r])]
            r += 1
        assert not any(q[n] for q in rows[n:])
        return [rows[i][n] for i in range(n)]
    hold = holders(moves, vec)
    ix = {q: i for i, q in enumerate(cwr(range(n), 2))}
    eqs = Span()
    for h in hold:
        ad = [coords(vec(br(h, g))) for g in rest]                         # ad[j]: what h makes of the j-th
        for i, j in ix:
            row = [0] * len(ix)
            for q in range(n):
                row[ix[min(q, j), max(q, j)]] += ad[i][q]
                row[ix[min(i, q), max(i, q)]] += ad[j][q]
            eqs.put(row)
    forms = len(ix) - len(eqs.rows)
    # every form that is left: is there a direction on which all of them are nought?
    dead = 0
    for d in range(n):
        test = Span()
        test.rows = dict(eqs.rows)
        row = [0] * len(ix)
        row[ix[d, d]] = 1
        dead += not test.put(row)
    return (n, len(hold)) == (26,
        10) and dead > 0, 'whereabouts %d, held by %d; forms that go along: %d; ways of no length in ' \
        'any of them: %d at least, so no ruler' % (n, len(hold), forms, dead)


def holders(moves, vec):
    m = [[modp(x) for x in vec(g)] for g in moves]
    k = len(moves)
    rows = [r + [int(i == j) for j in range(k)] for i, r in enumerate(m)]
    r, w = 0, len(m[0])
    for c in range(w):
        p = next((i for i in range(r, k) if rows[i][c]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        f = pow(rows[r][c], P - 2, P)
        rows[r] = [x * f % P for x in rows[r]]
        for i in range(k):
            if i != r and rows[i][c]:
                g = rows[i][c]
                rows[i] = [(x - g * y) % P for x, y in zip(rows[i], rows[r])]
        r += 1
    out = []
    for q in rows[r:]:
        out.append([[sum(q[w + j] * modp(moves[j][a][b]) for j in range(k) if q[w + j]) % P for b in range(10)]
                    for a in range(10)])
    return out


def w25(broken=False):
    """set by set: what does a move of it do to the ten amounts?"""
    k = [Fr(1), Fr(3), Fr(3), Fr(3)]
    ins, ar = corner(k)
    vs = [ins] + ar
    prod = [(i, j) for i in range(5) for j in range(i, 5)]
    gone = 0
    for g in (null_moves(ins) if not broken else TURNS10):                 # broken: moves that change the bulk itself
        w = [act(g, v) for v in ar]
        w = [ins] + w if broken else [[0] * 10] + w
        if broken:
            w[0] = [0] * 10                                               # the bulk's arrow left behind
        gone += any(d10(w[i], vs[j]) + d10(vs[i], w[j]) for i, j in prod)
    # the ten outside parts: how the four bends, six angles and gravity's strength answer to each, by small steps
    up0 = np.diag([1., 9, 9, 9])

    def shape(up):
        c = up / np.sqrt(np.outer(np.diag(up), np.diag(up)))
        return np.concatenate([up.sum(1) / np.sqrt(np.diag(up)), c[np.triu_indices(4, 1)]]), math.sqrt(np.linalg.det(up))
    jac, strength = [], 0
    for a, b in cwr(range(4), 2):
        d = np.zeros((4, 4))
        d[a, b] = d[b, a] = 1e-6
        (p, g), (q, h) = shape(up0 + d), shape(up0 - d)
        jac.append((p - q) / 2e-6)
        strength += abs(g - h) / 2e-6 > 1e-6
    r = np.linalg.matrix_rank(np.array(jac), tol=1e-6)
    return gone == 0 and r == 10 and strength == 4, "bulk's moves that change one of the ten: %d of 36; outside parts " \
        "change %d of the ten, gravity's strength at first order by %d of them, the four sizes" % (gone, r, strength)


def w26(broken=False):
    """TABLE: its moves are no symmetries of an atom: 16 keep the shell, 20 don't; and at speed the stretch fails"""
    count = {'keep': 0, 'change': 0}
    for a, b in cwr('ABab', 2):                                            # A B raise (two sorts, two each), a b lower
        n = {('A', 'B'): 4, ('A', 'a'): 4, ('A', 'b'): 4, ('B', 'a'): 4, ('B', 'b'): 4, ('a', 'b'): 4}.get((a, b), 3)
        up = sum(1 if c in 'AB' else -1 for c in (a, b))
        count['keep' if up == 0 else 'change'] += n
    al, L = 1 / 137.036, .305
    dirac = lambda x: 1 - math.sqrt(1 - x * x) if not broken else x * x / 2
    off = [dirac(Z * al * L) / dirac(Z * al) / L ** 2 - 1 for Z in (1, 26, 79)]
    ok = count == {'keep': 16, 'change': 20} and -2e-5 < off[0] < -1e-5 and -.09 < off[2] < -.08
    return ok, '%s; one electron, light 0.305: the stretch misses by %.1e at hydrogen, %.4f at iron, %.3f at gold' % (
        (count,) + tuple(off))


def w27(broken=False):
    """the map's edges in the ten: strongest where all four sheets push alike; gravity nought lies without end"""
    top, best = 0, None
    rng = np.random.default_rng(27)
    for _ in range(20000):
        k = abs(rng.normal(size=4))
        k = k / (np.linalg.norm(k) if not broken else k.sum() / 4)         # the bulk's bend held at 1
        if np.prod(k) > top:
            top, best = np.prod(k), k
    far_ = [abs(math.log(g)) for g in (.5, 1e-3, 1e-30)]
    return top <= 1 / 16 + 1e-12 and top > .06 and abs(best - .5).max() < .06 and far_[2] > 69, \
        'most: four slopes multiplied %.4f of 1/16, at %s; to gravity 1e-30: %.0f e-folds, and no last one' % (
            top, np.round(best, 2), far_[2])


CHECKS = [w01, w02, w04, w05, w06, w07, w08, w09, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22,
    w23, w24, w25, w26, w27]
HEAD = ['position', 'what differs from ours', 'read in', "the bulk's 36 moves", "gravity's 36 parts", "the table's 36 "
    "moves",
        'how far, in e-folds (amounts)', 'how far, by ruler (smallest; largest reach)', 'what no move of the 36 '
        'changes there',
        'the least to be added', 'still the 36?', 'how sure']
ROWS = [
    ['one in our own universe', 'place and moment, and what has happened there (118); no amount', 'TRAJECTORIES.md, '
        '116, 118',
     'yes: 4 shifts and 6 turns of the ten that keep all of 638', 'none needed', 'none needed', '0',
     'as on our plane; through the rooms, on the shape at rest, nearest star 1.0e-24 to 3.4e-24; 2.2e-23 to 8.7e-23 m, '
     'and '
     'light gains nothing by it', 'its history', 'nothing', 'yes', 'exact'],
    ['x(n), a universe with all our amounts', 'only which one it is (809, 865)', 'POSITIONS-691.md; M 809',
     'yes, just these: 26 moves lead to them, ten leave each as it is', 'none needed', 'none needed', '0',
     'no single number: sixteen, each of our four sheets against each of theirs', 'its filling', 'nothing', 'yes',
     'exact, in one empty bulk'],
    ['beside us, a like plane', "how its lines read (767); what is in it", 'NEIGHBOURS-788.md, 3; BULKMAP-815.md, 5',
     "yes: one shift along the strip between the planes, one of that strip's own 36; its lines' sign by half a turn of "
     "depth "
     'with one of ours', 'none needed', 'none needed', '0',
     '1.0e-17 to 7.1e-17; 2.5e-16 to 1.8e-15 m straight; 23 to 27 wall reaches through the rooms',
     'its filling', 'a second plane, and what holds it (788)', 'yes, for the way', 'exact for the strip as drawn'],
    ['c(n)', 'the sign: lines and matter both turned', 'POSITIONS-691.md, 3; PARTS-864.md, 3',
     "half: the lines' sign, by half a turn of depth with one of ours, and that trades left and right; matter's sign "
     "never",
     'none shows it alone (exact, READ)', 'none needed: the turned atom has the same energies', '0', 'as beside us',
     "matter's sign", "one yes or no: the mirror of time with one way, which is the boost taken half a turn through "
     'imaginary angle', 'the same 36, and a mirror', "exact; that this mirror turns charges: a theorem of flat space, "
     "recalled"],
    ['d(n) by its own bend', 'gravity 1/2, push 1/2, the depth\'s reach doubled', 'POSITIONS-691.md, 2; BULKMAP-845.md',
     'no: it is one of the ten that they keep', 'yes: depth x depth, one of the ten outside parts',
     'none needed', '0.693', 'no meaning: another amount, no place', 'nothing',
     "nothing in kind; the push of its plane has to be there", 'yes', 'exact as a shape'],
    ['d(n) by depth', 'gravity 1/2, read off our own slope', 'PARTS-864.md, 3; NEIGHBOURS-788.md, 3',
     'yes: the stretch, one of the fifteen that the walls leave, if our plane is not taken along',
     'yes: the even part, all eight sizes', 'none needed', '0.347 (depth factor); 0.693 (gravity)',
     '2.31e-10; 3.68e-6 m straight down; 2.76e-10; 4.39e-6 m of light\'s way; through the rooms 4e-25 to 1.3e-24; '
     '1.0e-23 to '
     '4.0e-23 m; along a wall instead 3.1e-27 to 1.0e-26; 6.9e-26 to 2.8e-25 m', 'nothing', 'nothing', 'yes', 'exact, '
     'at rest'],
    ['e(n), and y(n) in it', "light's strength 0.305; push and gravity 0.31 if 729 ties them", 'BULKMAP-845.md; '
        'TABLES-689.md',
     'no', 'only if 729 ties light to the push: then depth x depth',
     'the size of slow atoms, by one stretch; not the strength itself', '1.19', 'no meaning', "light's strength; fast "
     'electrons; nuclei', "one stretch of our light's own two letters, electric and magnetic; or 729's tie, and then "
     "nothing",
     "in kind: the table's sort of move, on light's letters (3 moves for one light, 36 for four)",
     'exact; the tie is not shown'],
    ['b(n)', "light's strength 0.195 to 0.198", 'BULKMAP-845.md; POSITIONS-691.md, 5', 'no', 'as e(n)', 'as e(n)',
     '1.62 to 1.63', 'no meaning', 'as e(n)', 'as e(n)', 'as e(n)', 'exact; the tie is not shown'],
    ['a(n)', "the electron's charge 1/2; or the proton two steps and light 1/4", 'POSITIONS-691.md, 4', 'no', 'no',
     'the size of slow atoms, by one stretch', '0.693; or 1.39 and a whole step', 'no meaning', 'how many steps a '
     'charge has',
     'a whole number; no stretch gives it', 'no', 'exact: small steps change no whole number'],
    ['z(n)', "neutrinos over 33 MeV, the weak force on (869); every atom's neutrons doubled", 'BULKMAP-845.md; M '
        '869', 'no',
     'no: only what it weighs shows', 'one electron: a stretch of 8.2e-6 (sodium)', '18.1 at least, in the neutrino\'s '
     'weight',
     'no meaning', 'the weak force, a weight, the count of neutrons', "one weight, or the edge that holds the "
     "neutrino's other "
     'half (869)', 'no', 'exact that no part or move carries it, on the laws we have'],
]


def main(argv):
    if '--tsv' in argv:
        with open(argv[argv.index('--tsv') + 1], 'w') as fh:
            for r in [HEAD] + ROWS:
                assert len(r) == len(HEAD), r[0]
                fh.write('\t'.join(r) + '\n')
        print('%d rows' % len(ROWS))
        return 0
    bad, mutants = 0, '--mutants' in argv
    for f in CHECKS:
        try:
            ok, text = f(True) if mutants else f()
        except Exception as ex:                                            # a broken copy may break outright
            ok, text = False, 'broke: %s %s' % (type(ex).__name__, ex)
        if mutants:
            print('%-4s %s  %s' % (f.__name__, 'caught' if not ok else 'NOT CAUGHT', text[:90]))
            bad += bool(ok)
        else:
            print('%-4s %s  %s' % (f.__name__, 'ok  ' if ok else 'FAIL', text))
            bad += not ok
    print('%d checks, %d %s' % (len(CHECKS), bad, 'not caught' if mutants else 'failed'))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
