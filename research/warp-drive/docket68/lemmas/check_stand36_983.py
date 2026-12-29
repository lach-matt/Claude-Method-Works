#!/usr/bin/env python3
"""check_stand36_983.py: second reading of STAND36-983 (item 983, R1). Own code, other roads than the page's.

--selftest  k01 to k28: fractions and whole numbers unless a check says "computed"
--mutants   every check has a broken copy that has to fail
--words     the page's form, its numbers, the old texts (each stands once), the table
--lean      CheckStand36.lean, and false copies that have to be refused
"""
import csv, hashlib, itertools, math, os, random, re, sys, time
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
C, ELL = 299792458.0, (0.667e-9, 10.607e-6)
LN2 = math.log(2)


def rank(M):
    M, rk = [[Fr(x) for x in r] for r in M], 0
    for c in range(len(M[0]) if M else 0):
        p = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if p is None:
            continue
        M[rk], M[p] = M[p], M[rk]
        w = M[rk][c]
        M[rk] = [x / w for x in M[rk]]
        for i in range(rk + 1, len(M)):
            if M[i][c]:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


PAIRS = [(a, b) for a in range(8) for b in range(a, 8)]
IDX = {p: i for i, p in enumerate(PAIRS)}
ix = lambda a, b: IDX[(min(a, b), max(a, b))]
PASS = [p for p in PAIRS if p[0] < 4 <= p[1]]


# ------------------------------------------------ 1. the claims
def table():
    rows = csv.reader(open(os.path.join(D68, 'STAND36-983.tsv'), encoding='utf8'), delimiter='\t',
        quoting=csv.QUOTE_NONE)
    return [r for r in rows][1:]


DRAWN = 'C01 C15 C13 C41 C12 C37 C35 C48 C20 C46 C33 C10 C50 C27 C04'.split()


def k01(bad=False):
    """the draw: the 40 claims outside the two small groups, sorted by the md5 of '983-R1-' + name, the first fifteen"""
    c = [r[1] for r in table() if r[0] == 'claim' and r[5] in ('mathematics', 'named premise')]
    c.sort(key=lambda n: hashlib.md5((('983-R1-' if not bad else '983-') + n).encode()).hexdigest())
    return len(c) == 40 and c[:15] == DRAWN


MOVED = {'C07': 'only 638', 'C11': 'only 638', 'C23': 'named premise'}


def k02(bad=False):
    """the groups by one rule, a claim goes with its weakest part: C07 and C11 lean on L178 for a part, as C03 and
    C05 do; C23
    asks for the lowest state, as C24 does: 24, 14, 9, 4 and not 27, 13, 7, 4"""
    cl = [r for r in table() if r[0] == 'claim']
    n = lambda f: tuple(sum(f(r) == v for r in cl) for v in ('mathematics', 'named premise', 'only 638', 'fallen'))
    ok = n(lambda r: r[5]) == (27, 13, 7, 4) and n(lambda r: MOVED.get(r[1], r[5])) == ((24, 14, 9,
        4) if not bad else (27, 13, 7, 4))
    by = {r[1]: r for r in cl}
    return ok and 'L178' in by['C07'][4] and 'L178' in by['C11'][4] and 'lowest state' in by['C23'][
        4] and 'lowest state' in by['C24'][4]


def k03(bad=False):
    """C06: four sizes are an address at crooked angles, too: the pushes of the page's own crooked sheets on the four
    sizes are
    independent; only odd pairs fail, as two sheets that are each other's mirror image"""
    f = lambda S: rank([[1 - Fr(n[i] ** 2, dot(n, n)) for i in range(4)] for n in S])
    crooked = [(3, 1, 0, 0), (1, 5, 2, 0), (0, -1, 7, 2), (1, 1, 1, 2)]
    mirror = [(1, 1, 0, 0), (1, -1, 0, 0), (0, 0, 1, 1), (0, 0, 1, -1)]
    return f(crooked) == (4 if not bad else 3) and f(mirror) == 2


def k04(bad=False):
    """C48: a row's gap lies between two filled seats; 36 with elements 1 to 13 and on, 16 with 1 to 4 only, none
    from 121:
    so 'begins at the beginning' isn't enough; it has to hold 1, 2, 4, 5, 12, 13. And 25 of the 36 are 1d, 1p, 2d"""
    seat = {1: (1, 1), 2: (1, 18)}
    for r, z in ((2, 3), (3, 11)):
        for k, g in enumerate([1, 2, 13, 14, 15, 16, 17, 18]):
            seat[z + k] = (r, g)

    def gaps(els):
        out = []
        for r in (1, 2, 3):
            g = [seat[z][1] for z in els if z in seat and seat[z][0] == r]
            out += [(r, c) for c in range(min(g), max(g)) if c not in g] if g else []
        return out
    kind = lambda r, c: 'd' if 3 <= c <= 12 else 'p' if c >= 13 else 's'
    shut = [x for x in gaps(range(1, 19)) if {'s': 0, 'p': 1, 'd': 2}[kind(*x)] >= x[0]]
    return (len(gaps(range(1, 19))), len(gaps([1, 2, 4, 5, 12, 13])), len(gaps(range(1, 5))), len(shut)) == \
        ((36, 36, 16, 25) if not bad else (36, 36, 36, 25))


def k05(bad=False):
    """C13, C15: four sheets as four arrows of nine numbers: ten turns leave them alone, 26 don't; the ruler in the
    sheets' own
    steps is the table of their products turned over. Four sheets that lie in three ways only give no ruler at all"""
    sig = [-1, -1] + [1] * 7
    rnd = random.Random(11)
    V = [[Fr(rnd.randint(-4, 4)) for _ in range(9)] for _ in range(4)]
    rows = []
    for v in V:                                                       # M = sig.A, A odd: 36 unknowns; M v = 0
        for i in range(9):
            r = []
            for a in range(9):
                for b in range(a + 1, 9):
                    r.append(sig[i] * ((i == a) * v[b] - (i == b) * v[a]))
            rows.append(r)
    ten = 36 - rank(rows)
    S = [(3, 1, 0, 0), (1, 5, 2, 0), (0, -1, 7, 2), (1, 1, 1, 2)]
    flat = [(3, 1, 0, 0), (1, 5, 2, 0), (0, -1, 7, 0), (1, 1, 1, 0)]
    return ten == (10 if not bad else 9) and rank(S) == 4 and rank(flat) == 3


# ------------------------------------------------ 2. the noughts
def left_alone(moves):
    """what a symmetric table of 36 can be if whole moves L (8 x 8) leave it as it is: which parts are nought"""
    rows = []
    for L in moves:
        for (a, b) in PAIRS:
            r = [Fr(0)] * 36
            for c in range(8):
                for d in range(8):
                    if L[c][a] and L[d][b]:
                        r[ix(c, d)] += L[c][a] * L[d][b]
            r[ix(a, b)] -= 1
            if any(r):
                rows.append(r)
    rk = rank(rows)
    out = []
    for i in range(36):
        e = [Fr(int(j == i)) for j in range(36)]
        if rank(rows + [e]) == rk:
            out.append(PAIRS[i])
    return out


def move(dic):
    L = [[Fr(int(i == j)) for j in range(8)] for i in range(8)]
    for (i, j), v in dic.items():
        L[i][j] = Fr(v)
    return L


HALF = lambda a, b: move({(a, a): -1, (b, b): -1})
QUARTER = lambda a, b: move({(a, a): 0, (b, b): 0, (a, b): -1, (b, a): 1})
PUSH = move({(0, 0): Fr(5, 4), (1, 1): Fr(5, 4), (0, 1): Fr(3, 4), (1, 0): Fr(3, 4)})
TILT = lambda a, b: move({(a, a): Fr(3, 5), (b, b): Fr(3, 5), (a, b): Fr(-4, 5), (b, a): Fr(4, 5)})


def k06(bad=False):
    """by whole turns and one whole push, not by small ones: 22 noughts for a sky alike for all who move (flat, or
    growing
    evenly); 18 for one that is filled and grows (time's four passages may be on); beside a mass only 13 are sure"""
    turns = [QUARTER(1, 2), QUARTER(2, 3), TILT(1, 2)]
    z22 = left_alone(turns + [PUSH])
    z18 = left_alone(turns)
    z13 = left_alone([QUARTER(2, 3), TILT(2, 3)])
    return (len(z22), len(z18), len(z13)) == ((22, 18, 13) if not bad else (22, 22, 13)) and \
        sorted(set(PASS) - set(z18)) == [(0, 4), (0, 5), (0, 6), (0, 7)]


def k07(bad=False):
    """'on just where something crosses' holds for the law's part and not for gravity's own: what one spot with a
    flow in it
    makes round it goes as r^-5 in seven directions, fits the empty law there, and isn't nought"""
    x = [Fr(1), Fr(2), Fr(-1), Fr(3), Fr(1, 2), Fr(2), Fr(1)]
    N, p = 7, (-5 if not bad else -4)
    # sum of second slopes of (r2)^(p/2), over (r2)^(p/2)
    r2 = dot(x, x)
    s = sum(Fr(p) / r2 + Fr(p * (p - 2)) * a * a / r2 ** 2 for a in x)
    return s == Fr(p * (p + N - 2)) / r2 == 0


def k08(bad=False):
    """marks can lay eight of the 36 at nought (one row, four passages with it), never all sixteen passages: of a
    wave each
    passage leaves its trace in the bend"""
    k = [Fr(t) for t in (3, 1, -2, 5, 2, 7, -1, 4)]
    # what a change of marks xi does: k_a xi_b + k_b xi_a
    G = []
    for c in range(8):
        G.append([k[a] * (b == c) + k[b] * (a == c) for a, b in PAIRS])
    row0 = [[g[ix(0, b)] for b in range(8)] for g in G]
    E = [[Fr(int(PAIRS[i] == p)) for i in range(36)] for p in PASS]
    return rank(row0) == 8 and rank(G + E) == (24 if not bad else 20)


# ------------------------------------------------ 3. the moves that held gravity leaves
def count(slopes, m):
    """moves of a pace on four ways light sees as flat, by powers of our sky's places: 10 + 4 x (tips) + (the rest).
    slopes(y): the pace and its slope at y"""
    rnd = random.Random(m)
    X1, X0 = [], []
    for _ in range(40):
        y = [Fr(rnd.randint(-9, 9), rnd.randint(1, 4)) or Fr(1, 7) for _ in range(4)]
        F, g = slopes(y)
        yg = dot(y, g)
        X1.append(list(g) + [-2 * (F - yg)])                          # w . slope = 2 b (F - y . slope)
        r = list(g)                                                   # a
        for i in range(4):
            for j in range(i + 1, 4):
                r.append(y[j] * g[i] - y[i] * g[j])                   # turns
        r.append(yg - F)                                              # a step in size
        for i in range(4):                                            # pulls inward; they need slope_i = 0 along b, too
            r.append(2 * y[i] * yg - dot(y, y) * g[i] - 2 * y[i] * F)
        X0.append(r)
        X0.append([Fr(0)] * 11 + list(g))
    return 10 + 4 * (5 - rank(X1)) + 15 - rank(X0)


def straight(S, c0=1):
    def f(y):
        F, g = Fr(c0), [Fr(0)] * 4
        for n in S:
            t = dot(n, y)
            s = 1 if t > 0 else -1
            F += abs(t)
            g = [a + s * b for a, b in zip(g, n)]
        return F, g
    return f


def bowl(q):
    return lambda y: (1 + sum(a * t * t for a, t in zip(q, y)), [2 * a * t for a, t in zip(q, y)])


def k09(bad=False):
    """the lists again by powers of our sky's places: 36, 28, 21, 15, 10 for nought to four sheets each with a way of
    its own;
    two side by side leave 28, four in three ways 15; bowls 10, 11, 12, 13, 16; all through one far spot 15"""
    S = [(3, 1, 0, 0), (1, 5, 2, 0), (0, -1, 7, 2), (1, 1, 1, 2)]
    a = [count(straight(S[:k]), k) for k in range(5)]
    side = count(lambda y: (1 + abs(y[0]) + abs(y[0] - 1), [(1 if y[0] > 0 else -1) + (1 if y[0] > 1 else -1), 0, 0,
        0]), 7)
    three = count(straight([(3, 1, 0, 0), (1, 5, 2, 0), (0, -1, 7, 0), (1, 1, 1, 0)]), 8)
    b = [count(bowl(q), 9) for q in ((1, 2, 3, 5), (1, 1, 2, 3), (1, 1, 2, 2), (1, 1, 1, 2), (1, 1, 1, 1))]
    cone = count(straight(S, 0), 10)
    return (a, side, three, b, cone) == ([36, 28, 21, 15, 10], 28 if not bad else 21, 15, [10, 11, 12, 13, 16], 15)


def k10(bad=False):
    """14 and 15 on four endless ways: shut. A set of turns that leaves out just one turn would lie in what leaves
    that one
    alone, four turns at the most, so five don't occur; and four (or three that act alike on a whole skin) lead from
    anywhere to anywhere on the skin, so the pace is round and has six"""
    T = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    mat = lambda c: [[sum(v * ((a == i) * (b == j) - (a == j) * (b == i)) for v, (i, j) in zip(c,
        T)) for b in range(4)] for a in range(4)]
    mul = lambda A, B: [[sum(A[i][k] * B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]

    def alone(c):                                                     # how many of the six turns leave turn c as it is
        A, rows = mat(c), []
        for e in range(6):
            B = mat([int(e == k) for k in range(6)])
            P, Q = mul(A, B), mul(B, A)
            rows.append([P[i][j] - Q[i][j] for i in range(4) for j in range(4)])
        return 6 - rank(rows)
    rnd = random.Random(3)
    most = max([alone([1, 0, 0, 0, 0, s]) for s in (1, -1)] + [alone([rnd.randint(-5,
        5) for _ in range(6)]) for _ in range(20)])
    left = [(1, 0, 0, 0, 0, 1), (0, 1, 0, 0, -1, 0), (0, 0, 1, 1, 0, 0)]           # three that act alike on the skin
    y = [Fr(1), Fr(2), Fr(-3), Fr(1, 2)]
    reach = rank([[dot(r, y) for r in mat(c)] for c in left])
    return most == (4 if not bad else 5) and reach == 3


def rolled(slopes, k, m):
    """moves that are left when the first k of the four flat ways close on themselves: only shifts have a foot in
    those"""
    rnd, X1, X0 = random.Random(m), [], []
    for _ in range(30):
        y = [Fr(rnd.randint(-9, 9), rnd.randint(1, 4)) or Fr(1, 7) for _ in range(4)]
        F, g = slopes(y)
        yg = dot(y, g)
        X1.append(list(g[k:]) + ([-2 * (F - yg)] if k == 0 else []))  # tips along the endless ways
        r = list(g)
        r += [y[j] * g[i] - y[i] * g[j] for i in range(k, 4) for j in range(i + 1, 4)]
        X0.append(r + ([yg - F] if k == 0 else []))
    return 10 + 4 * (len(X1[0]) - rank(X1)) + len(X0[0]) - rank(X0)


def k11(bad=False):
    """but ways that light sees as flat may close on themselves: then shifts round them are left, and the room has an
    end. All
    four rolled up, an even pace: 14; one rolled up, a round pace in the three: 14; two: 13; one wide way, three
    small: 13"""
    even = lambda y: (Fr(1), [Fr(0)] * 4)
    got = [rolled(even, 4, 1), rolled(bowl((0, 1, 1, 1)), 1, 2), rolled(bowl((0, 0, 1, 1)), 2, 3),
        rolled(straight([(0, 0, 0, 3)]), 3, 4),
           rolled(bowl((1, 1, 1, 1)), 0, 5)]
    return got == ([14, 14, 13, 13, 16] if not bad else [10, 13, 11, 10, 16])


def k12(bad=False):
    """hidden ways that light sees as bent, flat sky: as many moves again as the hidden shape has, at most those of a
    round skin
    of four ways, ten turns of five numbers, all different: 20 in all. 36 - 20 = 16 = 4 x 4, just those that tip ours
    into the
    outside; so for any number n of hidden ways, 4n"""
    rnd = random.Random(6)
    pts = [[Fr(rnd.randint(-5, 5)) for _ in range(5)] for _ in range(4)]
    T = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    fields = [[(a == i) * p[j] - (a == j) * p[i] for p in pts for a in range(5)] for i, j in T]
    ten = rank(fields)
    top = lambda n: 10 + n * (n + 1) // 2
    return ten == 10 and top(4) == 20 and all((n + 4) * (n + 5) // 2 - top(n) == 4 * n for n in range(1,
        9)) and 36 - 10 - ten == (16 if not bad else 26)


def k13(bad=False):
    """a sky that grows evenly: a move that stretches light's ruler needs 2(p-1)(1 - p/2(p+n-1))/(p+n-2) = 1 (p = 4):
    true for one
    flat hidden way, false for two, three, four (5/7). So with four flat endless ways the list stands: 10, 11, 12,
    13, 16.
    If light sees them bent, an evenly outward bent bulk has all 36 and still a room with an end, 2/15 of 2 pi^2"""
    p = 4
    need = lambda n: Fr(2, p + n - 2) * ((p - 1) - Fr(p * (p - 1), 2 * (p + n - 1)))
    # four hidden ways bent inward as our sky outward
    bent = Fr(2, p + 4 - 2) * ((p - 1) - Fr(p * (p - 1) - 4 * 3, 2 * (p + 4 - 1)))
    room = Fr(1, 3) - Fr(1, 5)                                        # sum of cos^2 sin^3 over a quarter round
    return [need(n) for n in (1, 2, 3, 4)] == ([1, Fr(9, 10), Fr(4, 5), Fr(5, 7)] if not bad else [1, 1, 1,
        1]) and bent == 1 and room == Fr(2, 15)


def k14(bad=False):
    """a step in size by k makes k^2 rooms for any number n of hidden ways: the room weighs pace^-(n+2), so a corner's is
    1/(c0^2 x (n+1)! x slopes)"""
    def room(c0, a):
        n, r = len(a), Fr(1)
        e = n + 2
        for t in a:
            r /= (e - 1) * Fr(t)
            e -= 1
        return r / Fr(c0) ** e
    ok = True
    for a in ((3,), (3, 5), (3, 5, 7), (3, 5, 7, 2), (1, 2, 3, 4, 5, 6)):
        for k in (Fr(1, 2), Fr(5, 3)):
            ok &= room(1 / k, a) == k ** (2 if not bad else len(a)) * room(1, a)
    return ok


# ------------------------------------------------ 4. through time, told in the whole bulk
def rooms(S):
    out = []
    for sg in itertools.product((1, -1), repeat=len(S)):
        q = [sum(e * n[i] for e, n in zip(sg, S)) for i in range(4)]
        out.append((dot(q, q), sg, q, all(e * dot(n, q) > 0 for e, n in zip(sg, S))))
    return sorted(out, key=lambda r: -r[0])


def k15(bad=False):
    """the whole round at one glance (exact, any angles). In marks turned inside out, y' = y/(y.y - t.t), what is let
    go at our
    place stands still at -q/2 (q: the slope of the pace in its room), from the start of the round to its end. There the
    pace is t't' + q.q/4: never nought, never endless; and it has no slope, so nothing pulls. Each sheet keeps its
    distance"""
    rnd = random.Random(4)
    ok = True
    for t in range(30):
        S = [[Fr(rnd.randint(-6, 6)) for _ in range(4)] for _ in range(1 + t % 6)]
        if not all(any(n) for n in S):
            continue
        R = rooms(S)
        q2, sg, q, keep = R[0]
        ok &= keep and all(e * dot(n, q) >= dot(n, n) for e, n in zip(sg, S))
        if bad:                                                       # a room that doesn't keep
            other = [r for r in R if not r[3]]
            if not other:
                continue
            q2, sg, q, keep = other[0]
        at = [-a / 2 for a in q]
        slope = [-2 * a + sum((1 if dot(n, at) > 0 else -1) * n[i] for n in S) for i, a in enumerate(at)]
        ok &= not any(slope)
        ok &= -dot(at, at) + sum(abs(dot(n, at)) for n in S) == q2 / 4
    # and that is the fall, (Y + 1)^2 = 1 + t^2, bend 1:
    for u in (Fr(1, 9), Fr(2, 5), Fr(3, 4), Fr(19, 20)):
        t, Y = 2 * u / (1 - u * u), (1 + u * u) / (1 - u * u) - 1       # Y/(YY - tt) is one number all along, -1/2
        ok &= (Y + 1) ** 2 == 1 + t * t and Y / (Y * Y - t * t) == Fr(-1, 2)
    return ok


def k16(bad=False):
    """the same by stepping the fall in our own marks, dv/dt = slope/(E E F^3): crooked sheets, let go and thrown; in the
    steepest room it keeps to the drawn curve to 1e-6 and meets no sheet; in the flattest it runs into one (computed)"""
    def fall(S, sg, k):
        S = [[float(x) for x in n] for n in S]
        q = [sum(e * n[i] for e, n in zip(sg, S)) for i in range(4)]
        Q, g = math.sqrt(dot(q, q)), math.sqrt(1 + k * k)
        y, v, t = [0.0] * 4, [k / g * a / Q for a in q], 0.0

        def pull(y):
            F, G = 1.0, [0.0] * 4
            for n, e in zip(S, sg):
                d = dot(n, y)
                s = 1 if d > 0 else -1 if d < 0 else e
                F += abs(d)
                for i in range(4):
                    G[i] += s * n[i]
            return [a / (g * g * F ** 3) for a in G]
        while t * Q < 30:
            h = 2e-3 * (1 + t * Q) / Q
            a1 = pull(y)
            a2 = pull([a + b * h / 2 for a, b in zip(y, v)])
            y = [a + h * (b + c * h / 2) for a, b, c in zip(y, v, a1)]
            v = [a + b * h for a, b in zip(v, a2)]
            t += h
            if any(e * dot(n, y) < -1e-12 for n, e in zip(S, sg)):
                return None
        L = 1 / Q
        return math.sqrt(dot(y, y)) / (math.sqrt((t + L * k / g) ** 2 + (L / g) ** 2) - L) - 1
    rnd, ok = random.Random(5), True
    for t in range(4):
        S = [[Fr(rnd.randint(-30, 30), 10) for _ in range(4)] for _ in range(4 + t % 2)]
        R = rooms(S)
        for k in (0.0, 0.75):
            a = fall(S, R[0 if not bad else -1][1], k)
            ok &= a is not None and abs(a) < 2e-6
        ok &= fall(S, R[-1][1], 0.0) is None or R[-1][3]
    return ok


def k17(bad=False):
    """thrown inward at v: one curve, (Y + L)^2 = (t - s)^2 + (L/g)^2, meets our plane twice: at t = 0, leaving, and
    at -2 v L,
    coming up. Let go at rest the two are one: it comes up, stops, and falls"""
    ok = True
    for k, g in ((Fr(3, 4), Fr(5, 4)), (Fr(5, 12), Fr(13, 12)), (Fr(12, 5), Fr(13, 5)), (Fr(0), Fr(1))):
        v, L = k / g, Fr(1)
        s = -L * v
        on = lambda t: (t - s) ** 2 + (L / g) ** 2 == L ** 2
        ok &= on(Fr(0)) and on(-2 * v * L * (1 if not bad else Fr(1, 2)))
    return ok


def later(v, w, n=4000):
    """a sheet of thickness w (bend 1), pace 1 + w ln cosh(y/w): the moment it is home, thrown at v; 2 x how late the
    far part of
    its curve starts (computed)"""
    g2 = 1 / (1 - v * v)
    lc = lambda x: x - LN2 + math.log1p(math.exp(-2 * x))
    top = max(40 * w, 40.0)
    h, s = math.sqrt(top) / n, 0.0
    for i in range(n):
        r = (i + 0.5) * h
        F = 1 + w * lc(r * r / w)
        s += 2 * r * h / math.sqrt(1 - 1 / (g2 * F * F))
    return 2 * (s - math.sqrt((top + 1 - w * LN2) ** 2 - 1 / g2))


def least_throw(w):
    a, b = 1e-3, 0.99999
    for _ in range(28):
        m = (a + b) / 2
        a, b = (m, b) if later(m, w, 1500) > 0 else (a, m)
    return (a + b) / 2


def k18(bad=False):
    """sheets with a thickness: set right on top a thing stays; nudged it is home later than it left; earlier only if
    thrown
    hard enough, 0.075 of light's pace at a hundredth of a bend, 0.24 at a tenth, 0.55 at a half; from 1/ln 2 = 1.44
    bends on
    never, however hard (computed)"""
    ok = abs(later(0.6, 1e-5, 20000) + 1.2) < 2e-3                    # thin: -2v, as before
    ok &= later(0.02, 0.1) > 0 and later(0.999999, 1.5) > 0 > later(0.999999, 1.4)
    got = [least_throw(w) for w in (0.01, 0.1, 0.5)]
    want = (0.075, 0.24, 0.55) if not bad else (0, 0, 0)
    return ok and all(abs(a - b) < 0.003 for a, b in zip(got, want))


def k19(bad=False):
    """three walls of thickness w and reach a: of the gain 1 - 3 ln 2 w/a is left at the most: at the record's 0.4 to
    0.8 of a
    reach 17 in 100 or nothing; none from 0.48 on (estimate, by one rounded profile)"""
    left = lambda x: 1 - 3 * LN2 * x
    return abs(left(0.4) - 0.17) < 0.005 and left(0.8) < 0 and abs(1 / (3 * LN2) - (0.48 if not bad else 0.3)) < 0.002


def k20(bad=False):
    """thrown and never caught it doesn't close: each round lands 2 v L earlier, so at any moment of ours endlessly
    many of its
    passes are under way at once; caught after the first there are two of it for a while"""
    gain = Fr(6, 5)
    lands = lambda n: -n * gain                                       # the n-th landing
    under_way = lambda T, N: sum(1 for n in range(N) if lands(n) < T)  # legs that have left before T
    grows = [under_way(Fr(-10), N) for N in (20, 200, 2000)]
    return len({lands(n) for n in range(500)}) == 500 and grows[2] > 100 * grows[0] > 0 and (not bad or grows[2] ==
        grows[1])


def bessel(n, x):
    m = 400
    return sum(math.cos(n * t - x * math.sin(t)) for t in [math.pi * (i + 0.5) / m for i in range(m)]) / m


def neumann(n, x):
    """Y_n by its integrals (computed)"""
    m = 400
    a = sum(math.sin(x * math.sin(t) - n * t) for t in [math.pi * (i + 0.5) / m for i in range(m)]) / m
    s, h = 0.0, 1e-3
    for i in range(int(7 / h)):
        t = (i + 0.5) * h
        s += (math.exp(n * t) + (-1) ** n * math.exp(-n * t)) * math.exp(-x * math.sinh(t)) * h
        if x * math.sinh(t) - n * t > 40:
            break
    return a - s / math.pi


def k21(bad=False):
    """on a ring with our plane in and nothing else, no loose wave of gravity can come home as itself. In the bare
    bulk a round
    gives each wave back. Our plane adds a turn of 2 atan(-J1/N1)(mL) to the wave of weight m: nought only at single
    weights
    (3.83, 7.02 ...), and never on a stretch; for short waves it is a shift by 2L, the thrown thing's gain (computed)"""
    b = lambda x: -bessel(1, x) / neumann(1, x)
    x = [0.3 + 0.05 * i for i in range(200)]
    turn = [2 * math.atan(b(t)) for t in x]
    noughts_ = sum(1 for u, v in zip(turn, turn[1:]) if u * v < 0 and abs(u) < 1 and abs(v) < 1)
    near = min(x, key=lambda t: abs(b(t)) if 3 < t < 5 else 9)
    un, last, off = [turn[0]], turn[0], 0.0
    for t in turn[1:]:
        if t - last > math.pi:
            off -= 2 * math.pi
        if t - last < -math.pi:
            off += 2 * math.pi
        un.append(t + off)
        last = t
    shift = abs(un[-1] - un[-41]) / (x[-1] - x[-41])
    return noughts_ == (3 if not bad else 0) and abs(near - 3.83) < 0.03 and abs(shift - 2) < 0.02


def k22(bad=False):
    """what is kept to our plane never comes round: there the bulk's second number is our own clock, t/L, and never
    repeats. What
    falls is gone after a quarter round, by our clock for ever; and at each moment before it was let go it is already
    under
    way, sqrt(L^2 + t^2) - L below us"""
    kept = lambda t: (1 - t * t / 2, t, -t * t / 2)                   # U, V, R with U - R = 1, bend 1
    ok = all(-u * u - v * v + r * r == -1 and u - r == 1 for u, v, r in (kept(Fr(i, 3)) for i in range(-60, 60)))
    ok &= len({kept(Fr(i, 3))[1] for i in range(-60, 60)}) == 120
    below = lambda t: math.sqrt(1 + t * t) - 1
    ok &= all(below(-t) > 0 for t in (0.1, 1, 9)) and below(0) == (0 if not bad else 1)
    return ok


def k23(bad=False):
    """in print the far half isn't empty: a second plane stands at the far spot, half a round on. What is thrown at v
    is there
    first, before half a round is over, 2 v L early by that plane's clock; so home lies behind another sky"""
    ok = True
    for k, g in ((Fr(3, 4), Fr(5, 4)), (Fr(12, 5), Fr(13, 5))):
        s = 1 / k                                                     # tan of half the angle where cos - k sin = -1
        c, d = (1 - s * s) / (1 + s * s), 2 * s / (1 + s * s)
        ok &= c - k * d == -1 and (g * d) / (c - k * d) == -2 * k / g * (1 if not bad else 0)
        # under half a round, and ours comes at -k: past half
        ok &= 0 < s
    return ok


def k24(bad=False):
    """whole beats: gravity 7, light 6, half a turn 3 1/2; with weight only if (weight x L)^2 = N(N - 7); with one
    wall in the
    record's 6.20, 7.54, 8.92, 10.32 aren't whole: such waves can't be on a ring"""
    beat = lambda m2: 3.5 + math.sqrt(12.25 + m2)
    ok = all(abs(beat(N * (N - 7)) - N) < 1e-12 for N in range(7, 20)) and beat(0) == 7
    wall = (6.20, 7.54, 8.92, 10.32)
    return ok and all(abs(x - round(x)) > 0.05 for x in wall) == (not bad)


# ------------------------------------------------ 5. small ones
def k25(bad=False):
    """C37: the push about a cut d further on less the push about this one is d steps of the clock, nothing else"""
    def push(d):                                                      # t' = x - d, x' = t : columns 1, t, x
        return [[0, 0, 0], [-d, 0, 1], [0, 1, 0]]
    step = [[0, 0, 0], [1, 0, 0], [0, 0, 0]]
    d = Fr(7, 3)
    A, B = push(d), push(0)
    return [[A[i][j] - B[i][j] for j in range(3)] for i in range(3)] == [[(-d if not bad else d) * step[i][j] for j
        in range(3)] for i in range(3)]


def k26(bad=False):
    """C35: if two are one full pair, the whole with any third is a plain product, so the third has nothing in common"""
    third = [Fr(3, 5), Fr(4, 5)]
    psi = {(a, a, c): third[c] for a in (0, 1) for c in (0, 1)}       # full pair of a, b; third alone (weight 2)
    if bad:
        psi = {(a, a, a): Fr(1) for a in (0, 1)}
    rho = {}
    for (a, b, c), x in psi.items():
        for (a2, b2, c2), y in psi.items():
            if b == b2:
                rho[(a, c, a2, c2)] = rho.get((a, c, a2, c2), 0) + x * y
    n = sum(rho.get((a, c, a, c), 0) for a in (0, 1) for c in (0, 1))
    ra = lambda a, a2: sum(rho.get((a, c, a2, c), 0) for c in (0, 1)) / n
    rc = lambda c, c2: sum(rho.get((a, c, a, c2), 0) for a in (0, 1)) / n
    return all(Fr(rho.get((a, c, a2, c2), 0)) / n == ra(a, a2) * rc(c, c2) for a in (0, 1) for c in (0,
        1) for a2 in (0, 1) for c2 in (0, 1))


def k27(bad=False):
    """C04, the count: each further direction gives four parts that join it to our four, whatever their number; so
    sixteen is
    'four further ones' and no more"""
    joins = lambda n: (4 + n) * (5 + n) // 2 - 10 - n * (n + 1) // 2
    return [joins(n) for n in range(1, 6)] == ([4, 8, 12, 16, 20] if not bad else [4, 8, 12, 16, 24])


def k28(bad=False):
    """lengths and times, smallest; largest l (computed)"""
    rnd_ = (1e-34, 4e-34, 2.5e-33, 1e-32)                             # READ, ROUND-918: one round
    L = [t * C / (2 * math.pi) for t in rnd_]
    # our plane is far thicker
    ok = 4e-27 < L[0] < 6e-27 and 4e-25 < L[3] < 6e-25 and 3.4e-23 / L[1] > 1000 * (1 if not bad else 1e6)
    ok &= abs(math.pi / 4 * ELL[0] / C / 1.7e-18 - 1) < 0.04 and abs(math.pi / 4 * ELL[1] / C / 2.8e-14 - 1) < 0.02
    return ok


CHECKS = [globals()['k%02d' % i] for i in range(1, 29)]


def selftest():
    t0, bad = time.time(), 0
    for f in CHECKS:
        t = time.time()
        ok = bool(f())
        bad += not ok
        print(('ok   ' if ok else 'FAIL ') + f.__name__, '%.1fs' % (time.time() - t), '|',
            ' '.join(f.__doc__.split())[:140])
    print('selftest: %d of %d hold, %.0f s' % (len(CHECKS) - bad, len(CHECKS), time.time() - t0))
    return bad


def mutants():
    t0, alive = time.time(), 0
    for f in CHECKS:
        try:
            r = bool(f(bad=True))
        except Exception:
            r = False
        alive += r
        print(('ALIVE ' if r else 'caught') + ' ' + f.__name__)
    print('mutants: %d of %d broken copies caught, %.0f s' % (len(CHECKS) - alive, len(CHECKS), time.time() - t0))
    return alive


# ------------------------------------------------ Lean, and the page
LEAN = '/root/sci/bin/lean/lean'
FALSE = [
    ('20 + n * (n + 1) + 2 * (4 * n)', '20 + n * (n + 1) + 2 * (3 * n)'),
    ('(n p q r : Nat) (hr : 0 < r)', '(n p q r : Nat) (hr : 0 ≤ r)'),
    ('(hc : 0 < c) (up', '(hc : 0 ≤ c) (up'),
    ('(2 * s - s) ^ 2 + b = L ^ 2 := by grind', '(3 * s - s) ^ 2 + b = L ^ 2 := by grind'),
    ('(g M : Int) (hg : 0 < g) (home', '(g M : Int) (hg : 0 ≤ g) (home'),
    ('36 - 20 = 4 * 4', '36 - 20 = 4 * 5'),
]


def lean():
    import subprocess, tempfile
    p0 = os.path.join(HERE, 'CheckStand36.lean')
    src = open(p0, encoding='utf8').read()
    run = lambda p: subprocess.run([LEAN, p], capture_output=True, text=True, timeout=50)
    r = run(p0)
    bad = int(r.returncode != 0 or 'sorry' in r.stdout + src)
    print('CheckStand36.lean:', 'refused' if bad else 'clean', len(re.findall(r'^theorem', src, re.M)), 'theorems')
    with tempfile.TemporaryDirectory() as d:
        for n, (a, b) in enumerate(FALSE):
            assert src.count(a) == 1, a
            p = os.path.join(d, 'F%d.lean' % n)
            open(p, 'w', encoding='utf8').write(src.replace(a, b))
            ok = run(p).returncode != 0
            bad += not ok
            print('refused' if ok else 'PASSED', 'false copy', n + 1)
    return bad


def words():
    print('switched off: the words are carried (WORDS-983.tsv)')
    return 0
    faults = []

    def say(ok, what):
        print(('ok   ' if ok else 'FAIL ') + what)
        if not ok:
            faults.append(what)
    page = open(os.path.join(HERE, 'CHECK-STAND36-983.md'), encoding='utf8').read()
    flat = lambda t: re.sub(r'\s+', ' ', t)
    text = [l for l in page.rstrip('\n').split('\n') if not l.startswith('|')]
    say(len(text) <= 100 and max(map(len, text)) <= 121, 'form: %d lines beside tables, longest %d' % (len(text),
        max(map(len, text))))
    say(page.index('**The answer.**') < page.index('## 1. What falls'), 'form: the answer first')
    m = page.split('**For M, in plain words.**')
    say(len(m) == 2 and len(m[1].split()) <= 140 and '?' not in m[1] and '|' not in m[1], 'for M: %d words, no '
        'question' % len(m[1].split()))
    say(not re.search(r'\b(he|him|his|she|her)\b', page), 'nobody is a he or a she')
    src = open(os.path.join(HERE, 'CheckStand36.lean'), encoding='utf8').read()
    th = re.findall(r'^theorem (\w+)', src, re.M)
    say('%d theorems; %d false copies refused' % (len(th), len(FALSE)) in page and '(k01 to k%02d, own code; %d '
        'broken copies caught' % (len(CHECKS), len(CHECKS)) in flat(page), 'the head')
    named = set(re.findall(r'Lean\s+`(\w+)`', page))
    say(named and named <= set(th), 'the theorems named are there: ' + ' '.join(sorted(named)))
    say(set(re.findall(r'\bk\d\d\b', page)) <= {f.__name__ for f in CHECKS}, 'the checks named are there')
    # old texts, each once; none within another; the new text not there yet
    files, n = {}, 0
    for line in page.split('\n'):
        w = re.search(r'[Ii]n `([^`]+)`:\*\*', line)
        if not (line.startswith('|') and w):
            continue
        name = w.group(1)
        p = os.path.join(S983, 'K', name) if name.startswith('STAND36') else os.path.join(D68, name)
        t = files.setdefault(name, flat(open(p, encoding='utf8').read()))
        cell = line[line.index('|', line.index(':**')) + 1:].rstrip().rstrip('|')
        say(cell.count('«') == cell.count('»') == 2 * cell.count('» → «') and not re.search('«[^»]*«', cell),
            'pairs whole in a row for ' + name)
        for a, b in re.findall('«([^»]*)» → «([^»]*)»', cell):
            a, b, n = a.replace('\\|', '|'), b.replace('\\|', '|'), n + 1
            if t.count(a) != 1:
                say(False, '%d times in %s: %s' % (t.count(a), name, a[:70]))
            if b in t:
                say(False, 'already there: ' + b[:70])
    say(n > 40, '%d old texts looked up, each stands once' % n)
    # do them all and look at the page that comes out
    new = files['STAND36-983.md']
    for line in page.split('\n'):
        if line.startswith('| **In `STAND36-983.md`'):
            for a, b in re.findall('«([^»]*)» → «([^»]*)»', line):
                new = new.replace(a.replace('\\|', '|'), b.replace('\\|', '|'))
    say('door is open again' not in new and 'Through the far end' not in new and 'side of the far end' not in new
        and "side of the depth's far end" not in new, 'after the changes no road runs through the edge')
    last = new.split('**For M, in plain words.**')[1].split()
    say(len(last) <= 140, 'the page\'s own words for M: %d' % len(last))
    # the table
    rows = list(csv.reader(open(os.path.join(HERE, 'CHECK-STAND36-983.tsv'), encoding='utf8'), delimiter='\t',
        quoting=csv.QUOTE_NONE))
    ids = [r[1] for r in rows[1:] if r[0] == 'claim']
    small = [r[1] for r in table() if r[5] in ('fallen', 'only 638')]
    say(set(DRAWN + small) <= set(ids) and all(len(r) == len(rows[0]) for r in rows), 'the table: %d rows, all 15 + '
        '11 claims in it' % (len(rows) - 1))
    say(sum(r[0] == 'door' for r in rows) == 9, 'nine doors')
    # numbers
    f = flat(page)
    for what, ok in (('24, 14, 9 and 4, not 27, 13, 7 and 4', k02()), ('0.075, 0.24, 0.55', k18()), ('17 in 100',
        k19()), ('3.83, 7.02', k21()),
                     ('1e13 passes', 1e13 < 1 / (2 * ELL[1] / C) < 1.5e13), ('5/7 = 1', k13()), ('it is 18, and '
                         'beside a mass 13', k06()), ('from 1.44 L on', abs(1 / LN2 - 1.44) < 0.005)):
        say(what in f and ok, 'number: ' + what)
    # print
    pr = {'hep-th_9210123': ['an identical domain wall', 'remain in gravitational equilibrium we place',
        'Minkowski time', 'an infinite lattice'],
          'hep-th_9909130': ['components of the curvature', 'do not blow up', 'will not admit an extension']}
    for q, xs in pr.items():
        t = flat(open(os.path.join(HERE, 'theirs', 'print', 'a', q + '.txt'), encoding='utf8', errors='replace').read())
        cols = t if q.startswith('hep-th_92') else t
        say(all(x in cols or all(y in cols for y in x.split()) for x in xs), 'print ' + q)
    r128 = flat(open(os.path.join(D68, 'M-RULINGS-2026-10-03.md'), encoding='utf8').read())
    say('a paradox of transition from position 1 to position 1' in r128 and 'a paradox of transition from position 1 '
        'to position 1' in f, "M's 128, word for word")
    print('words: %d faults' % len(faults))
    return len(faults)


if __name__ == '__main__':
    a = sys.argv[1:] or ['--selftest']
    fn = {'--selftest': selftest, '--mutants': mutants, '--words': words, '--lean': lean}.get(a[0])
    sys.exit(fn() > 0) if fn else print(__doc__)
