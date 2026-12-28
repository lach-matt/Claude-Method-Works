#!/usr/bin/env python3
"""Second reader's sums on the two 36s by flow, heat, and the electric and magnetic pair (items 892 to 894, 899).
Own code, whole numbers and fractions; ranks by one large prime.  python3 check_36_892.py [--selftest | --mutants |
--words].  Nothing here is taken from flow36_892.py, pair_893.py or flowheat_print_892.py."""
import itertools as it, random, sys, os
from fractions import Fraction as Fr
P = (1 << 61) - 1
M = {}                                  # the broken copy in force, by name


def on(k):
    return M.get('x') == k


# ---------------------------------------------------------------- small tools
def rank(rows):
    rows = [[int(x) % P if not isinstance(x, Fr) else x.numerator * pow(x.denominator, P - 2, P) % P for x in r]
            for r in rows]
    r = 0
    for c in range(len(rows[0]) if rows else 0):
        k = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if k is None:
            continue
        rows[r], rows[k] = rows[k], rows[r]
        iv = pow(rows[r][c], P - 2, P)
        pr = rows[r] = [x * iv % P for x in rows[r]]
        for i in range(r + 1, len(rows)):
            f = rows[i][c]
            if f:
                rows[i] = [(x - f * y) % P for x, y in zip(rows[i], pr)]
        r += 1
        if r == len(rows):
            break
    return r


def mm(A, B):
    B = list(zip(*B))
    return [[sum(a * b for a, b in zip(r, c) if a and b) for c in B] for r in A]


def T(A):
    return [list(r) for r in zip(*A)]


def add(A, B, s=1):
    return [[a + s * b for a, b in zip(x, y)] for x, y in zip(A, B)]


def zero(n=8):
    return [[0] * n for _ in range(n)]


def diag(d):
    return [[d[i] * (i == j) for j in range(len(d))] for i in range(len(d))]


def vec(A):
    return [x for r in A for x in r]


def unit(i, j, n=8):
    m = zero(n)
    m[i][j] = 1
    return m


def sym(i, j, n=8):
    m = zero(n)
    m[i][j] += 1
    m[j][i] += 1
    return m


UN = [unit(i, j) for i in range(8) for j in range(8)]
SYM = [sym(i, j) for i in range(8) for j in range(i, 8)]


def left(fs):
    """how many of the 64 straight-line flows all the maps fs send to nought"""
    return 64 - rank([sum((f(e) for f in fs), []) for e in UN])


def pairs(n, m=8, start=0):
    """n pairs (0,1), (2,3), ..."""
    F = zero(m)
    for k in range(n):
        F[2 * k][2 * k + 1], F[2 * k + 1][2 * k] = 1, -1
    return F


# ---------------------------------------------------------------- 1. the books
def books():
    own, out = range(4), range(4, 8)
    k = [(a, b) for a in range(8) for b in range(0 if on('all_64') else a, 8)]
    kind = lambda a, b: 'energy' if a == b == 0 else 'flow' if 0 in (a, b) else 'push'
    c = [sum(kind(*p) == q for p in k) for q in ('energy', 'flow', 'push')]
    s = [sum(a in own and b in own for a, b in k), sum(a in own and b in out for a, b in k),
         sum(a in out and b in out for a, b in k)]
    m = [sum(a in own and b in out and kind(a, b) == q for a, b in k) for q in ('flow', 'push')]
    return c, s, m


def kept_by_shifts(seed=5):
    """in a bulk g = f(y) eta, y the four outside: what is left over of the balance for a shift along each direction,
    -Gamma^K_MN T^M_K, for a random T.  Nought for our four only."""
    rnd = random.Random(seed)
    eta = [-1] + [1] * 7
    f = Fr(rnd.randint(2, 9), 7)
    df = [0] * 4 + [Fr(rnd.randint(1, 9), 5) for _ in range(4)]
    if on('bend_ours'):
        df[1] = Fr(1, 3)
    dg = lambda a, b, c: eta[a] * df[c] if a == b else 0             # d_c g_ab
    G = lambda k, m, n: Fr(eta[k], 2) / f * (dg(k, m, n) + dg(k, n, m) - dg(m, n, k))
    t = [[Fr(rnd.randint(-5, 5)) for _ in range(8)] for _ in range(8)]
    t = add(t, T(t))
    low = [[t[m][k] * f * eta[k] for k in range(8)] for m in range(8)]  # T^M_K
    return [sum(G(k, m, n) * low[m][k] for k in range(8) for m in range(8)) for n in range(8)]


# ---------------------------------------------------------------- 2. flows without squeeze
OM = zero()
for _i in range(4):
    OM[_i][_i + 4], OM[_i + 4][_i] = 1, -1


def rand_canon(rnd):
    S = diag([1] * 8)
    for _ in range(6):
        a = [[rnd.randint(-1, 1) for _ in range(4)] for _ in range(4)]
        a = add(a, T(a))
        U, up = diag([1] * 8), rnd.random() < .5
        for i in range(4):
            for j in range(4):
                if up:
                    U[i][j + 4] = a[i][j]
                else:
                    U[i + 4][j] = a[i][j]
        S = mm(S, U)
    return S


def flows():
    rnd = random.Random(3)
    tr = lambda m: [sum(m[i][i] for i in range(8))]
    keep = lambda m: vec(add(mm(T(m), OM), mm(OM, m)))
    ball = lambda m: vec(add(m, T(m)))
    own = lambda m: [m[i][i] + m[i + 4][i + 4] for i in range(4)]
    inv = lambda S: [[-x for x in r] for r in mm(mm(OM, T(S)), OM)]
    many = [rand_canon(rnd) for _ in range(1 if on('few_pairs') else 12)]
    alls = [(lambda m, S=S, I=inv(S): own(mm(mm(I, m), S))) for S in many]
    return left([tr]), left([keep]), left([keep, ball]), left([own]), left(alls)


def two_pair_move():
    """one finite move that raises place 0 with place 2: is it of the 36, does it keep the dial, what of pair 0's own?"""
    c, s = Fr(5, 4), Fr(3, 4)
    m = diag([Fr(1)] * 8)
    for a, b, q in ((0, 2, s), (4, 6, -s)):
        m[a][a] = m[b][b] = c
        m[a][b] = m[b][a] = q
    if on('one_pair'):
        m = diag([2, 1, 1, 1, Fr(1, 2), 1, 1, 1])
    V = mm(m, T(m))
    area2 = lambda i: V[i][i] * V[i + 4][i + 4] - V[i][i + 4] ** 2
    dial = diag([1, 1, -1, -1] * 2)
    return (mm(mm(T(m), OM), m) == OM, mm(mm(T(m), dial), m) == dial, area2(0), area2(1),
            mm(mm(V, OM), mm(V, OM)) == diag([-1] * 8))


def rates():
    """a free lump, q' = p: which forms are the rate of another?"""
    K = zero()
    for i in range(4):
        K[i][i + 4] = 1
    if on('no_motion'):
        K[0][4] = 0
    rate = lambda A: add(mm(T(K), A), mm(A, K))
    sh = [sym(i, j) for i in range(4) for j in range(i, 4)]
    st = [sym(i, j + 4) for i in range(4) for j in range(4)]
    tu = [add(sym(i, j + 4), sym(j, i + 4), -1) for i in range(4) for j in range(i)]
    r = [vec(rate(a)) for a in sh]
    return (len(sh), len(st), rank(r), rank([vec(rate(a)) for a in st]), len(tu),
            all(rate(t) == zero() for t in tu), rank(r + [vec(t) for t in tu]))


# ---------------------------------------------------------------- 3. still warm: moves that keep light rays, by sheets
ETA = [-1] + [1] * 7


def conformal(sheets, weight=False, shift=0):
    """moves x -> a + w x + s x + 2(b.x)x - b x^2 of flat eight directions (45) that keep each sheet y = c; directions
    4 to 7 are the outside ones.  weight: only those that keep the bent ruler with the depth 4 as its bend"""
    base = [('a', i) for i in range(8)] + [('w', i, j) for i in range(8) for j in range(i)] + [('s',)] + \
           [('b', i) for i in range(8)]

    def field(g, x):
        x2 = sum(e * v * v for e, v in zip(ETA, x))
        if g[0] == 'a':
            return [int(i == g[1]) for i in range(8)]
        if g[0] == 'w':
            v = [0] * 8
            v[g[1]], v[g[2]] = x[g[2]] * ETA[g[1]], -x[g[1]] * ETA[g[2]]
            return v
        if g[0] == 's':
            return list(x)
        bx = ETA[g[1]] * x[g[1]]
        return [2 * bx * x[i] - x2 * (i == g[1]) for i in range(8)]
    rnd, rows = random.Random(9), [[] for _ in base]
    for (d, c) in sheets:
        for _ in range(12):
            x = [rnd.randint(-9, 9) for _ in range(8)]
            x[d] = c
            for r, g in zip(rows, base):
                r.append(field(g, x)[d])
    return rows


def nought(rows):
    return len(rows) - rank(rows) if rows[0] else len(rows)


def warm():
    n = lambda *s: nought(conformal(s))
    walls = [(5, 0), (6, 0), (7, 0)]
    light = [45] + [n(*walls[:k]) for k in (1, 2, 3)] + [n(*walls, (4, 0))]
    # the empty bent bulk's own moves are the light moves that keep its far face, a sheet (4, c) of the flat ruler
    face = (4, 0 if on('face_on_us') else -3)
    heavy = [n(face)] + [n(face, *walls[:k]) for k in (1, 2, 3)] + [n(face, *walls, (4, 0))]
    return light, heavy


# ---------------------------------------------------------------- 4. nine directions: the 120, by words
SQ = [1, 1, 1, 1, -1, -1, 1, 1, 1]              # ours x y z, depth, two times, the three wall ways
WALL = {6, 7, 8}


def word(a, b):
    """product of two words of anticommuting letters: sign, word"""
    s, a = 1, list(a)
    for y in b:
        k = sum(x > y for x in a)
        s *= (-1) ** k
        if y in a:
            a.remove(y)
            s *= SQ[y]
        else:
            a = sorted(a + [y])
    a = tuple(a)
    return s, a


W2 = [t for t in it.combinations(range(9), 2)]
W3 = [t for t in it.combinations(range(9), 3)]
nw = lambda t: len(set(t) & WALL)
BULK = set(W2)
ATOM = {t for t in W2 if nw(t) == 0} | {t for t in W3 if nw(t) in (0, 3)}
FULL = tuple(range(9))


def short(a):
    return a if len(a) <= 4 else tuple(x for x in FULL if x not in a)


def closed(S):
    """words that don't pass one another give a word again; is it in the set (up to the nine together)?"""
    for a in S:
        for b in S:
            s, c = word(a, b)
            t, d = word(b, a)
            if s != t and short(c) not in S:
                return False
    return True


def round_(S):
    k = sum(word(a, a)[0] == -1 for a in S)
    return len(S) - k, k


def quarter(t, dial=(6, 7, 8)):
    """a quarter turn of the dial: nothing if the word passes the dial, else dial x word"""
    s, c = word(dial, t)
    r, d = word(t, dial)
    return t if s == r else short(c)


def nine():
    im = {quarter(t) for t in BULK}
    return dict(sets=(len(BULK), len(ATOM), len(BULK & ATOM), closed(BULK), closed(ATOM), closed(BULK | set(W3))),
                kinds=(round_(BULK), round_(ATOM)), dial_in=((6, 7, 8) in BULK, (6, 7, 8) in ATOM),
                turned=(len(im - BULK), all(nw(t) == 2 and len(t) == 3 for t in im - BULK), closed(im), len(im & BULK),
                        len(im & ATOM), len(im)), atom_itself={quarter(t) for t in ATOM} == ATOM)


def by_walls():
    """with k walls: does a full turn's quarter exist (dial squared -1), and what does a line off wall 1 become?"""
    out = []
    for k in range(1, 5):
        d = tuple(sorted((8, 7, 6, 3 if not on('wall_like_time') else 5)[:k]))      # ways of space only
        s = word(d, d)[0]
        t = quarter((0, 8), d)
        out.append((k, s == -1 and k > 1, len(t) if t != (0, 8) else 0))
    return [(k, n) for k, ok, n in out if ok]


# ---------------------------------------------------------------- 5. arrows, states, charges
def roots(kind):
    R = set()
    for i in range(4):
        for j in range(i):
            for s, t in it.product((1, -1), repeat=2):
                v = [0] * 4
                v[i], v[j] = s, t
                R.add(tuple(v))
        for s in (1, -1):
            v = [0] * 4
            v[i] = s * (2 if kind == 'C' else 1)
            R.add(tuple(v))
    return R


def arrows():
    C, B = roots('C'), roots('B')
    plus = lambda a, b: tuple(x + y for x, y in zip(a, b))
    toB = lambda r: tuple(x // 2 for x in r) if max(map(abs, r)) == 2 else r
    toC = lambda r: tuple(2 * x for x in r) if sum(map(abs, r)) == 1 else r

    def fits(R, odd):
        return all(((a in odd) + (b in odd) + (plus(a, b) in odd)) % 2 == 0 for a in R for b in R if plus(a, b) in R)
    oC, oB = {r for r in C if sum(r)}, {r for r in B if r[3]}
    h = (1, 1, -1, -1)
    step = lambda r: Fr(sum(a * b for a, b in zip(h, r)), 2)
    stay = sum(step(r) == 0 for r in C) + 3
    if on('dial_of_one'):
        stay += 1
    return (len(C), len(B), fits(C, oC), fits(B, oB), fits(B, {toB(r) for r in oC}), fits(C, {toC(r) for r in oB}),
            [(p, 9 - p) for p in range(10) if p * (9 - p) == len(oC)], stay, sum(abs(step(r)) == 1 for r in C))


def states():
    """which nine-direction sets the oscillators' states (even, odd) can go with: the lowest pieces have to be pieces
    that p + q directions can carry (first two columns of each part no longer than p, q together)"""
    def can(part, m):
        part = [x for x in part if x > 0]
        return len(part) + sum(x > 1 for x in part) <= m
    out = {0: [], 1: []}
    for p in range(10):
        q, sh = 9 - p, Fr(2 * p - 9, 2)
        for half in (0, 1):
            best = None
            for k in range(half, 40, 2):
                w = [Fr(1, 2) + k - sh] + [Fr(1, 2) - sh] * (2 if on('three_knobs') else 3)
                a, b = [x for x in w if x > 0], [-x for x in w if x < 0]
                deg, good = sum(a) + sum(b), can(a, p) and can(b, q)
                if best is None or deg < best[0]:
                    best = [deg, good]
                elif deg == best[0]:
                    best[1] = best[1] and good
            if best[1]:
                out[half].append((p, q))
    return out


def charges():
    z = lambda e, g, f, k: (e * f + g * k, e * k - g * f)       # pull, dial
    rnd, both, one = random.Random(1), True, True
    for _ in range(200):
        e, g, f, k = [rnd.randint(-9, 9) for _ in range(4)]
        a = z(e, g, f, k)
        both &= z(-g, e, -k, f) == a
        one &= z(e, g, -k, f) == ((-a[1], a[0]) if not on('one_same') else a)
    return both, one


def sizes():
    al = 1 / 137.035999
    r = 1 / (2 * al)
    mw, me = .0803692, .51099895e-6
    return dict(pole=1 / ((2 if on('whole_dial') else 4) * al), partner=410 / r,
                w_mm=10.607e-3 * (410 / r / mw) ** 2, w_pole=mw * r,
                share=.342 / 90, new=.277 / .057, other=.05 / .12)


def least_poles():
    """Dirac's rule for a force: a pole m goes with charges w if every w.m is whole.  Charges of the bulk's set: its
    nine directions; of the atom's: its eight letters.  Least poles, up to entries of 2, and what they are weights of"""
    e = [tuple(s * int(i == k) for i in range(4)) for k in range(4) for s in (1, -1)]
    nine_, eight = set(e) | {(0,) * 4}, set(e)
    half = nine_ | {tuple(Fr(s, 2) for s in t) for t in it.product((1, -1), repeat=4)}
    if on('half_charges'):
        nine_ = half
    span = [Fr(k, 2) for k in range(-4, 5)]
    grid = [m for m in it.product(span, repeat=4) if any(m)]

    def least(ch):
        ok = [m for m in grid if all(sum(a * b for a, b in zip(m, w)).denominator == 1 for w in ch)]
        n = min(sum(x * x for x in m) for m in ok)
        return {m for m in ok if sum(x * x for x in m) == n}
    two = {tuple(a + b for a, b in zip(x, y)) for x in eight for y in eight}
    return least(nine_) == eight, least(eight) == nine_ - {(0,) * 4}, len(eight), least(half) <= two, len(least(half))


# ---------------------------------------------------------------- 6. the law of force as a joining
def force(n):
    """n pairs of directions crossed by lines: how many moves do gravity's 36 parts make?"""
    F = pairs(max(n - 1, 0) if on('a_pair_lost') else n)
    return rank([vec(mm(F, s)) for s in SYM])


def force_law(seed=11):
    rnd = random.Random(seed)
    while True:
        F = zero()
        for i in range(8):
            for j in range(i):
                F[i][j] = rnd.randint(-3, 3)
                F[j][i] = -F[i][j]
        if rank(F) == 8:
            break
    if on('dull_lines'):
        F = add(F, unit(0, 1))
    ok = True
    for _ in range(12):
        a, b = ([[rnd.randint(-3, 3) for _ in range(8)] for _ in range(8)] for _ in range(2))
        a, b = add(a, T(a)), add(b, T(b))
        c = add(mm(mm(a, F), b), mm(mm(b, F), a), -1)
        x, y = mm(F, a), mm(F, b)
        ok &= c == T(c) and add(mm(x, y), mm(y, x), -1) == mm(F, c)
    return ok, rank([vec(mm(F, s)) for s in SYM])


def cross(which, eta=None):
    """lines that pair each of our directions (t x y z) with one outside (depth, walls)"""
    F = zero()
    for i in which:
        F[i][i + 4], F[i + 4][i] = 1, -1
    return F


def one_time():
    F, F3, g = cross(range(4)), cross(range(1, 4)), ETA if not on('no_time') else [1] * 8
    own = lambda m: [m[i][j] for i in range(8) for j in range(8) if not (i < 4 and j < 4)]
    rul = lambda g: (lambda m: vec(add(mm(T(m), diag(g)), mm(diag(g), m))))
    kee = lambda F: (lambda m: vec(add(mm(T(m), F), mm(F, m))))
    sq = mm(mm(diag(g), F), mm(diag(g), F))
    return ([sq[i][i] for i in range(4)], left([rul(g), kee(F)]), left([rul([1] * 8), kee(F)]),
            left([rul(g), kee(F), own]), left([rul(g), kee(F3), own]))


def most_paired(n):
    rnd = random.Random(2)
    F = zero(n)
    for i in range(n):
        for j in range(i):
            F[i][j] = rnd.randint(-9, 9)
            F[j][i] = -F[i][j]
    return rank(F)


def three_pairs():
    """lines x-w1, y-w2, z-w3 of one strength: 21 parts to 21 moves; their weight; the push on a charge that stays"""
    F = cross((1, 2) if on('two_pairs') else (1, 2, 3))
    six = (1, 2, 3, 5, 6, 7)
    f = [[F[i][j] for j in six] for i in six]
    n = rank([vec(mm(f, sym(i, j, 6))) for i in range(6) for j in range(i, 6)])
    g = ETA
    f2 = sum(g[a] * g[b] * F[a][b] ** 2 for a in range(8) for b in range(8))
    t = [[sum(g[c] * F[a][c] * F[b][c] for c in range(8)) - Fr(1, 4) * (g[a] if a == b else 0) * f2 for b in range(8)]
         for a in range(8)]
    even = all(t[a][b] == 0 for a in range(8) for b in range(8) if a != b)
    u = [7, 2, 3, 5, 0, 0, 0, 0]                              # any way within our four
    push = [sum(F[a][b] * u[b] for b in range(8)) for a in range(8)]
    return n, [t[i][i] for i in range(4)], even, push[:4], any(push[4:])


def cuts():
    """lines from each of ours to one outside: where do the ten, sixteen and ten parts go?  Blocks of the move F S by
    letters, ours as places and the outside as pushes"""
    F, tag = cross(range(4) if not on('two_pairs_cut') else range(2)), {}
    for i in range(8):
        for j in range(i, 8):
            m = mm(F, sym(i, j))
            home = {(a < 4, b < 4) for a in range(8) for b in range(8) if m[a][b]}
            kind = {frozenset([(False, True)]): 'shape', frozenset([(True, False)]): 'push',
                    frozenset([(True, True), (False, False)]): 'stream'}.get(frozenset(home), 'none')
            side = ('ours', 'between', 'outside')[(i > 3) + (j > 3)]
            tag[(side, kind)] = tag.get((side, kind), 0) + 1
    return tag


def mirrors():
    """turn one outside way round: which lines, and which of gravity's parts, change their sign?"""
    s = lambda a, b, d: (-1) ** ((a == d) + (b == d))
    first = 5 if on('uneven_sides') else 4                    # unlike sides: the depth has no mirror
    return all(any(s(a, b, d) == -1 for d in range(first, 8)) for a in range(4) for b in range(4, 8)) and \
        all(s(a, b, d) == 1 for a in range(4) for b in range(4) for d in range(4, 8))


# ---------------------------------------------------------------- the list
def run():
    c = []
    a = lambda n, ok, v='': c.append((n, bool(ok), v))
    b = books()
    a('c1 the bulk\'s books: 1 + 7 + 28; 10, 16, 10; sixteen = 4 + 12', b == ([1, 7, 28], [10, 16, 10], [4, 12]), b)
    k = kept_by_shifts()
    a('c2 in the bent bulk too the balance is exact for our four, and not for the outside four',
      k[:4] == [0] * 4 and all(k[4:]), [str(x) for x in k])
    f = flows()
    a('c3 flows: 63 keep the volume, 36 the pairs, 16 a ball too; pairs as given 60; pairs picked any way 36',
      f == (63, 36, 16, 60, 36), f)
    m = two_pair_move()
    a('c4 one of the shared fifteen takes a pair\'s own area from 1 to 17/8; the four own amounts stay',
      m == (True, True, Fr(17, 8) ** 2, 1, True), [str(x) for x in m])
    r = rates()
    a('c5 a free lump: shapes\' rates are 10 of the 16; the six turns are nobody\'s rate and have none',
      r == (10, 16, 10, 10, 6, True, 16), r)
    w = warm()
    a('c6 still warm: light 45, 36, 28, 21 and 15 with our plane; weight 36, 28, 21, 15 and 10; the two fifteens'
      ' share ten', w == ([45, 36, 28, 21, 15], [36, 28, 21, 15, 10]), w)
    n = nine()
    a('c7 nine directions: 36, 36, 15 in common, all three sets closed; stretch and round (14, 22), (20, 16)',
      n['sets'] == (36, 36, 15, True, True, True) and n['kinds'] == ((14, 22), (20, 16)), (n['sets'], n['kinds']))
    a('c8 the dial is one of the atom\'s 36 and none of the bulk\'s', n['dial_in'] == (False, True), n['dial_in'])
    a('c9 its quarter turn takes 18 of the bulk\'s to sheets of two walls: a second closed 36 that shares 18 with the'
      ' bulk\'s and 15 with the atom\'s; the atom\'s set goes to itself',
      n['turned'] == (18, True, True, 18, 15, 36) and n['atom_itself'], n['turned'])
    y = by_walls()
    a('c10 one to four walls: only two and three have such a quarter turn; two trades line for line, three line for'
      ' sheet', y == [(2, 2), (3, 3)], y)
    q = arrows()
    a('c11 arrows long for short: what comes round is kept on neither side; 20 and 16 are five and four',
      q[:7] == (32, 32, True, True, False, False, [(4, 5), (5, 4)]), q[:7])
    a('c12 with a given number of lines only fifteen are at work; the other 20 change the dial by one, two lines',
      q[7:] == (15, 20), q[7:])
    s = states()
    a('c13 the atom\'s states: whole dials go with (5,4), (4,5), half dials with (5,4), (6,3); never (7,2)',
      s == {0: [(4, 5), (5, 4)], 1: [(5, 4), (6, 3)]}, s)
    h = charges()
    a('c14 turn both bodies: pull and dial stay; turn one: pull and dial trade places', h == (True, True), h)
    z = sizes()
    a('c15 34.26; 6.0 TeV; 59 mm; 5.5 TeV; 0.0038; the newest turn 4.9 errors one way, 0.4 the other',
      abs(z['pole'] - 34.259) < 1e-3 and abs(z['partner'] - 5.984) < 1e-3 and abs(z['w_mm'] - 58.8) < .1
      and abs(z['w_pole'] - 5.507) < 5e-3 and abs(z['share'] - .0038) < 1e-6 and z['new'] > 4.8 and z['other'] < .5,
      {k: round(v, 4) for k, v in z.items()})
    fl = force_law()
    a('c16 the law of force, part x lines = move: closes, 36 to 36, one to one', fl == (True, 36), fl)
    fn = [force(i) for i in range(5)]
    a('c17 moves made with 0 to 4 pairs crossed: 0, 15, 26, 33, 36', fn == [0, 15, 26, 33, 36], fn)
    o = one_time()
    a('c18 all four pairs: the one with time stretches, three come round; ten turns are left, none of our own six;'
      ' three pairs: none of our own alone', o == ([1, -1, -1, -1], 10, 16, 0, 0), o)
    p = most_paired(7 if not on('eight_space') else 8), most_paired(8)
    a('c19 seven ways of space: lines pair six at most; eight with time', p == (6, 8), p)
    t = three_pairs()
    a('c20 ours x walls: 21 parts, 21 moves; the weight is alike along our three; a charge that stays with us feels'
      ' no push along our four, only off our plane',
      t[0] == 21 and t[1][1] == t[1][2] == t[1][3] and t[2] and t[3] == [0] * 4 and t[4], str(t))
    a('c21 the mirrors that keep gravity\'s sixteen at nought keep such lines at nought too', mirrors())
    u = least_poles()
    a('c22 Dirac\'s rule goes both ways: least poles for the bulk\'s nine directions are the eight letters, and for the'
      ' letters the directions; with half-turn charges in it, pairs of letters', u == (True, True, 8, True, 24), u)
    v = cuts()
    a('c23 lines from each of ours to one outside: ten ours to shape, sixteen between to stream, ten outside to push',
      v == {('ours', 'shape'): 10, ('between', 'stream'): 16, ('outside', 'push'): 10}, v)
    return c


MUT = {'bend_ours': 'c2', 'few_pairs': 'c3', 'one_pair': 'c4', 'no_motion': 'c5', 'face_on_us': 'c6',
       'dial_of_one': 'c12', 'three_knobs': 'c13', 'one_same': 'c14', 'dull_lines': 'c16', 'no_time': 'c18',
       'eight_space': 'c19', 'two_pairs': 'c20', 'swap_time': 'c7', 'atom_more': 'c8', 'dial_two': 'c9',
       'long_same': 'c11', 'all_64': 'c1', 'whole_dial': 'c15', 'a_pair_lost': 'c17', 'uneven_sides': 'c21',
       'wall_like_time': 'c10',
       'half_charges': 'c22', 'two_pairs_cut': 'c23'}


def broken(k):
    """breaks that need a changed table or function rather than a switch"""
    g = globals()
    old = {n: g[n] for n in ('SQ', 'ATOM', 'quarter', 'roots')}
    if k == 'swap_time':
        g['SQ'] = [1, 1, 1, 1, -1, 1, 1, 1, 1]
    elif k == 'atom_more':
        g['ATOM'] = (old['ATOM'] - {(6, 7, 8)}) | {(6, 7)}
    elif k == 'dial_two':
        g['quarter'] = lambda t, dial=(7, 8): old['quarter'](t, dial)
    elif k == 'long_same':
        g['roots'] = lambda kind: old['roots']('B')
    return old


def mutants():
    bad = []
    for k, want in MUT.items():
        M['x'] = k
        old = broken(k)
        try:
            res = [n.split()[0] for n, ok, _ in run() if not ok]
        except Exception as e:                       # a crash is a catch too, but say so
            res = ['crash ' + type(e).__name__]
        globals().update(old)
        M.clear()
        hit = want in res or res[:1] and res[0].startswith('crash')
        print('caught' if hit else 'MISSED', k, '->', ', '.join(res))
        if not hit:
            bad.append(k)
    print(len(MUT) - len(bad), 'of', len(MUT), 'broken copies caught')
    return not bad


def words(page='CHECK-36-892.md'):
    """each old wording of the page's table stands just once in the page it names (line breaks read as spaces)"""
    import re
    here = os.path.dirname(os.path.abspath(__file__))
    where = {'FLOW36-892.md': '..', 'PAIR-893.md': '..', 'FLOWHEAT-PRINT-892.md': '..'}
    txt, ok, n = open(os.path.join(here, '..', page)).read(), True, 0
    for line in txt.splitlines():
        m = re.match(r'\| \*\*In `([^`]+)`:\*\* \| (.*) \|$', line)
        if not m:
            continue
        body = ' '.join(open(os.path.join(here, where[m[1]], m[1])).read().split()).replace('|', '¦')
        body = re.sub(r' ?\*?\((Q2|892)\)\*?', '', body)
        for o, w in re.findall(r'«(.*?)» → «(.*?)»', m[2]):
            c = body.count(o)
            n += 1
            if c > 1:   # in the record the wordings are worked in: each old one is gone, or stands once
                ok = False
                print(c, 'times in', m[1], ':', o)
    print(n, 'old wordings,', 'each gone or once' if ok else 'NOT all')
    return ok


if __name__ == '__main__':
    if '--mutants' in sys.argv:
        sys.exit(not mutants())
    if '--words' in sys.argv:
        sys.exit(not words())
    r = run()
    for n, ok, v in r:
        print('ok  ' if ok else 'FAIL', n, '' if '--selftest' in sys.argv else v)
    print(sum(o for _, o, _ in r), 'of', len(r))
    sys.exit(not all(o for _, o, _ in r))
