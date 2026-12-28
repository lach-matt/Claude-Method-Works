#!/usr/bin/env python3
"""Item 899, define: what makes the pairing, and which law joins gravity's 36 parts to the table's 36 moves?

Own code, standard library only.  Whole numbers and fractions, but for d15, d17, d19, d20 (floating point).
  python3 law36_define_899.py             all checks, with their numbers
  python3 law36_define_899.py --selftest  the same, exit 1 if one fails
  python3 law36_define_899.py --mutants   a broken copy of every check; each has to fail
  python3 law36_define_899.py --tsv FILE  writes the candidates, one a row

Directions: 0 time, 1 2 3 ours, 4 the depth, 5 6 7 the walls' ways.  Pi: a thing's push; F: light's field (two
directions, a turned sign when they change places); S: gravity's 36 parts with upper feet (the inverse ruler).
The law tried: H = 1/2 S(MN) Pi(M) Pi(N), {Pi(M), Pi(N)} = q F(MN), so dPi/dtau = q F S Pi, and X = q F S.
"""
import math
import random
import sys
from fractions import Fraction as Fr
from itertools import combinations, combinations_with_replacement, permutations, product

N = 8
R = range(N)


# ---- small exact linear algebra --------------------------------------------------------------------------------
def zeros(n=N, m=None):
    return [[0] * (m or n) for _ in range(n)]


def mul(a, b):
    bt = list(zip(*b))
    return [[sum(x * y for x, y in zip(r, c) if x and y) for c in bt] for r in a]


def add(a, b, s=1):
    return [[x + s * y for x, y in zip(r, t)] for r, t in zip(a, b)]


def tr(a):
    return [list(r) for r in zip(*a)]


def flat(a):
    return [x for r in a for x in r]


def bracket(a, b):
    return add(mul(a, b), mul(b, a), -1)


def is_nought(a):
    return all(x == 0 for x in flat(a))


def echelon(rows):
    m = [[Fr(x) for x in r] for r in rows]
    piv, r = [], 0
    if not m:
        return m, piv
    for c in range(len(m[0])):
        p = next((i for i in range(r, len(m)) if m[i][c] != 0), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        k = m[r][c]
        m[r] = [x / k for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c] != 0:
                k = m[i][c]
                m[i] = [x - k * y for x, y in zip(m[i], m[r])]
        piv.append(c)
        r += 1
        if r == len(m):
            break
    return m[:r], piv


def rank(rows):
    return len(echelon(rows)[1])


def kernel(rows, n):
    """vectors v of length n with row.v = 0 for all rows"""
    m, piv = echelon(rows) if rows else ([], [])
    free = [c for c in range(n) if c not in piv]
    out = []
    for f in free:
        v = [Fr(0)] * n
        v[f] = Fr(1)
        for row, p in zip(m, piv):
            v[p] = -row[f]
        out.append(v)
    return out


def sym_basis(n=N, on=None):
    out = []
    for i, j in combinations_with_replacement(range(n), 2):
        if on and not on(i, j):
            continue
        s = zeros(n)
        s[i][j] = s[j][i] = 1
        out.append(s)
    return out


def skew(pairs, n=N):
    f = zeros(n)
    for (i, j), v in pairs.items():
        f[i][j] += v
        f[j][i] -= v
    return f


def diag(v):
    return [[v[i] if i == j else 0 for j in range(len(v))] for i in range(len(v))]


def keeps(x, f):
    """does the move x keep the pairing f of the pushes: x f + f x^T = 0"""
    return is_nought(add(mul(x, f), mul(f, tr(x))))


RULER = diag([-1] + [1] * 7)                                  # one time, seven ways
LINES = {                                                      # light's field and what may join it
    0: {},
    2: {(1, 2): 1},                                            # magnetic lines along 3
    4: {(1, 2): 1, (0, 3): 1},                                 # and an electric field along them
    6: {(1, 2): 1, (0, 3): 1, (4, 5): 1},
    8: {(1, 2): 1, (0, 3): 1, (4, 5): 1, (6, 7): 1},
}
ACROSS = {(i, i + 4): 1 for i in range(4)}                     # our four with the outside four


# ---- the checks --------------------------------------------------------------------------------------------------
def d1(mut=False):
    """X = F S keeps F, and is one to one, all 36 to all 36, when F is nowhere nought; else fewer"""
    want = {0: 0, 2: 15, 4: 26, 6: 33, 8: 36}
    got, ok = {}, True
    for r, p in LINES.items():
        f = skew(p)
        if mut:
            f = [[abs(x) for x in row] for row in f]           # broken: a pairing with no turned sign
        xs = [mul(f, s) for s in sym_basis()]
        ok &= all(keeps(x, f) for x in xs)
        got[r] = rank([flat(x) for x in xs])
        ok &= got[r] == want[r] == 36 - (8 - r) * (9 - r) // 2
    return ok, 'parts that become moves, by how many of the eight directions are paired: %s' % got


def d2(mut=False):
    """two parts put together: by the ruler a turn and never a part, by the lines a part again"""
    rnd = random.Random(899)
    ok = True
    for _ in range(20):
        s1, s2 = ([[0] * N for _ in R] for _ in range(2))
        for s in (s1, s2):
            for i, j in combinations_with_replacement(R, 2):
                s[i][j] = s[j][i] = rnd.randint(-3, 3)
        f = skew({k: rnd.randint(-3, 3) for k in combinations(R, 2)})
        if mut:
            f = RULER                                          # broken: the ruler in the lines' place
        by_ruler = add(mul(mul(s1, RULER), s2), mul(mul(s2, RULER), s1), -1)
        by_lines = add(mul(mul(s1, f), s2), mul(mul(s2, f), s1), -1)
        ok &= by_ruler == [[-x for x in r] for r in tr(by_ruler)]
        ok &= by_lines == tr(by_lines) and not is_nought(by_lines)
        ok &= bracket(mul(f, s1), mul(f, s2)) == mul(f, by_lines)
    return ok, 'S1 g S2 - S2 g S1 is skew (a turn); S1 F S2 - S2 F S1 is even (a part); twenty random pairs'


def d3(mut=False):
    """places and pushes together, 16 letters: with no lines the 36 parts are 36 drifts that never disturb one
    another; with lines they make the 36 moves; and the whole pairing is never nought, whatever the lines"""
    def big(f, s):
        x = zeros(16)
        for i in R:
            for j in R:
                x[i][8 + j] = s[i][j]
        fs = mul(f, s)
        for i in R:
            for j in R:
                x[8 + i][8 + j] = fs[i][j]
        return x
    b = sym_basis()
    ok = True
    f0, f8 = skew(LINES[0]), skew(LINES[8])
    if mut:
        f0 = skew(LINES[2])                                    # broken: lines left on
    x0, x8 = [big(f0, s) for s in b], [big(f8, s) for s in b]
    ok &= rank([flat(x) for x in x0]) == 36
    ok &= all(is_nought(bracket(p, q)) for p, q in combinations(x0[::3], 2))
    clash = sum(not is_nought(bracket(p, q)) for p, q in combinations(x8, 2))
    ok &= clash > 0
    for f in (f0, f8, skew(LINES[4])):
        om = zeros(16)
        for i in R:
            om[i][8 + i], om[8 + i][i] = 1, -1
            for j in R:
                om[8 + i][8 + j] = f[i][j]
        ok &= rank(om) == 16
    return ok, 'no lines: 36 drifts, none disturbs another; all eight paired: %d of 630 couples do' % clash


def so_gens(g, dirs):
    """turns and boosts among the given directions: A with A^T g + g A = 0 (as acting on places)"""
    out = []
    for i, j in combinations(dirs, 2):
        a = zeros()
        a[i][j] = g[j][j]
        a[j][i] = -g[i][i]
        out.append(a)
    return out


def invariant_pairings(gens, maps):
    """how many pairings (of 28) are left as they are by all gens (small turns) and maps (mirrors, exchanges)"""
    pairs = list(combinations(R, 2))
    rows = []
    for a in gens:
        cols = [flat(add(mul(tr(a), skew({p: 1})), mul(skew({p: 1}), a))) for p in pairs]
        rows += [list(r) for r in zip(*cols)]
    for m in maps:
        cols = [flat(add(mul(mul(tr(m), skew({p: 1})), m), skew({p: 1}), -1)) for p in pairs]
        rows += [list(r) for r in zip(*cols)]
    rows = [r for r in rows if any(r)]
    ker = kernel(rows, len(pairs))
    return [skew({p: v for p, v in zip(pairs, k) if v}) for k in ker]


def perm_map(p, signs=None):
    m = zeros()
    for i in R:
        m[p.get(i, i)][i] = (signs or {}).get(i, 1)
    return m


def d4(mut=False):
    """which pairings can the bulk itself hold? alike for all who move (822): none. one light cone in our sky (328):
    six, all among the outside four. with the shape's mirrors: none. the three walls alike but no mirror: two"""
    ours = so_gens(RULER, range(4))
    n_all = len(invariant_pairings(so_gens(RULER, R), []))
    n_cone = len(invariant_pairings(ours, []))
    mirrors = [perm_map({}, {i: -1}) for i in range(4, 8)]
    swap, ring = perm_map({5: 6, 6: 5}), perm_map({5: 6, 6: 7, 7: 5})
    n_shape = len(invariant_pairings(ours, ([] if mut else mirrors) + [swap, ring]))
    n_oneside = len(invariant_pairings(ours, mirrors[1:] + [swap, ring]))
    ringers = invariant_pairings(ours, [ring])
    mix = zeros()
    for k in ringers:
        mix = add(mix, k)
    ok = (n_all, n_cone, n_shape, n_oneside, len(ringers), rank(mix)) == (0, 6, 0, 0, 2, 4)
    return ok, ('alike for all: %d; one cone: %d; with the mirrors: %d; depth\'s sides unlike: %d; walls by turns, no '
                'mirror: %d, pairing %d of the four outside' % (n_all, n_cone, n_shape, n_oneside, len(ringers),
                                                                  rank(mix)))


def d5(mut=False):
    """place with push is the one and only pairing of four places and four pushes that is alike for everybody"""
    n = 4
    g = diag([-1, 1, 1, 1])
    gens = []
    for i, j in combinations(range(n), 2):
        a = zeros(n)
        a[i][j], a[j][i] = g[j][j], -g[i][i]
        at = tr(a)
        big = zeros(8)
        for r in range(n):
            for c in range(n):
                big[r][c] = a[r][c]
                big[4 + r][4 + c] = -at[r][c]                  # pushes go the other way round
        gens.append(big)
    if mut:
        gens = gens[3:]                                        # broken: turns only, no boosts
    inv = invariant_pairings(gens, [])
    ok = len(inv) == 1 and all(inv[0][i][4 + i] == inv[0][0][4] != 0 for i in range(4)) and rank(inv[0]) == 8
    return ok, 'pairings of (place, push) that every observer finds alike: %d, place i with push i' % len(inv)


def d6(mut=False):
    """outside four as our pushes: every ruler of four pushes that is alike for all has one sign turned, so the
    eight would have two times; 638's have one"""
    n = 4
    g = diag([-1, 1, 1, 1])
    forms = sym_basis(n)
    rows = []
    for i, j in combinations(range(n), 2):
        a = zeros(n)
        a[i][j], a[j][i] = g[j][j], -g[i][i]
        cols = [flat(add(mul(a, s), mul(s, tr(a)))) for s in forms]
        rows += [list(r) for r in zip(*cols)]
    ker = kernel([r for r in rows if any(r)], len(forms))
    s = zeros(n)
    for v, f in zip(ker[0], forms):
        s = add(s, [[v * x for x in r] for r in f])
    signs = sorted(x > 0 for x in (s[i][i] for i in range(n)))
    times = 1 + min(signs.count(True), signs.count(False))
    ok = len(ker) == 1 and times == (1 if mut else 2)
    return ok, 'rulers of four pushes alike for all: %d; times in the eight then: %d' % (len(ker), times)


def stabiliser(f, g, dirs=None):
    gens = so_gens(g, dirs or R)
    cols = [flat(add(mul(tr(a), f), mul(f, a))) for a in gens]
    return len(kernel([list(r) for r in zip(*cols) if any(r)], len(gens)))


def d7(mut=False):
    """turns of the bulk (of 28) that keep each pairing; and of those, how many of our six (three turns, three
    boosts) if the outside goes along"""
    mag, both = skew(LINES[2]), skew(LINES[4])
    alike, unlike = skew(LINES[8]), skew({(1, 2): 1, (0, 3): 2, (4, 5): 3, (6, 7): 5})
    acr = skew(ACROSS)
    if mut:
        acr = skew({(0, 1): 1, (2, 3): 1, (4, 5): 1, (6, 7): 1})
    counts = [stabiliser(x, RULER) for x in (mag, both, alike, unlike, acr)]
    # our turns with a like turn of the outside: a on 0..3 and b on 4..7, both within the ruler
    gens = so_gens(RULER, range(4)) + so_gens(RULER, range(4, 8))
    cols = [flat(add(mul(tr(a), acr), mul(acr, a))) for a in gens]
    ker = kernel([list(r) for r in zip(*cols) if any(r)], len(gens))
    boosts = sum(any(v[i] for i in (0, 1, 2)) for v in ker)
    ok = counts == [16, 8, 10, 4, 10] and len(ker) == 3 and boosts == 0
    return ok, ('kept turns of 28: one set of lines %d, electric along it %d, all eight alike %d, unlike %d, ours '
                'with outside %d; of our own six then %d, boosts %d' % tuple(counts + [len(ker), boosts]))


def d8(mut=False):
    """the parts that change nothing in how a charge at rest in its field turns: with four like pairs. one time: 10;
    no time, two or four: 16, as in the atom. so the atom's own set-up isn't ours"""
    f = skew({(0, 1): 1, (2, 3): 1, (4, 5): 1, (6, 7): 1})
    kinds = {'one time': [-1, 1, 1, 1, 1, 1, 1, 1], 'none': [1] * 8, 'two': [-1, -1] + [1] * 6,
             'four': [-1] * 4 + [1] * 4}
    if mut:
        kinds['one time'] = [1] * 8
    b = sym_basis()
    got = {}
    for k, sg in kinds.items():
        s0 = diag(sg)
        cols = [flat(add(mul(mul(s0, f), s), mul(mul(s, f), s0), -1)) for s in b]
        got[k] = len(kernel([list(r) for r in zip(*cols) if any(r)], 36))
    x0 = mul(f, diag(kinds['one time']))
    sq = mul(x0, x0)
    swings = sum(sq[2 * i][2 * i] < 0 for i in range(4))
    ok = got == {'one time': 10, 'none': 16, 'two': 16, 'four': 16} and swings == 3
    return ok, 'kept: %s; with one time %d pairs swing and %d runs off' % (got, swings, 4 - swings)


def killing_rank(basis):
    """rank of the bracket's own form; as big as the set if nothing in it is a lone drift"""
    n = len(basis)
    fl = [flat(x) for x in basis]
    ech_rows = [list(c) for c in zip(*fl)]                      # solve sum c_k basis_k = m
    def coords(m):
        rows = [r + [v] for r, v in zip(ech_rows, flat(m)) if any(r) or v]
        e, piv = echelon(rows)
        if n in piv:
            return None
        c = [Fr(0)] * n
        for row, p in zip(e, piv):
            c[p] = row[n]
        return c
    ad = []
    for x in basis:
        cols = []
        for y in basis:
            c = coords(bracket(x, y))
            if c is None:
                return None
            cols.append(c)
        ad.append([list(r) for r in zip(*cols)])
    k = [[sum(sum(a[i][j] * b[j][i] for j in range(n)) for i in range(n)) for b in ad] for a in ad]
    return rank(k)


def independent(xs):
    out, rows = [], []
    for x in xs:
        if rank(rows + [flat(x)]) > len(rows):
            rows.append(flat(x))
            out.append(x)
    return out


def d9(mut=False):
    """the fifteen that one set of lines gives aren't 870's fifteen: they close, but twelve of them are drifts"""
    f = skew(LINES[2])
    xs = independent([mul(f, s) for s in sym_basis()])
    kr = killing_rank(xs)
    # 870's: turns of six directions, four like space and two like time (exact there); its form has full rank
    g6 = [-1, 1, 1, 1, 1, -1]
    six = []
    for i, j in combinations(range(6), 2):
        a = zeros(6)
        a[i][j], a[j][i] = g6[j], -g6[i]
        six.append(a)
    k6 = killing_rank(six)
    ok = (len(xs), kr, len(six), k6) == ((15, 15, 15, 15) if mut else (15, 3, 15, 15))
    return ok, 'one set of lines: %d moves, form of rank %s; 870\'s: %d, rank %s' % (len(xs), kr, len(six), k6)


def d10(mut=False):
    """one place sideways of the lines is the push of the other: {X, Y} = -1/(qB); lengthwise stays by itself"""
    qB = Fr(7, 3)
    # letters x y z px py pz ; {x,p}=1, {px,py}=qB
    P = zeros(6)
    for i in range(3):
        P[i][3 + i], P[3 + i][i] = Fr(1), Fr(-1)
    P[3][4], P[4][3] = qB, -qB
    if mut:
        P[3][4], P[4][3] = Fr(0), Fr(0)
    X = [1, 0, 0, 0, 1 / qB, 0]
    Y = [0, 1, 0, -1 / qB, 0, 0]
    Z = [0, 0, 1, 0, 0, 0]
    px, py, pz = [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]
    br = lambda a, b: sum(a[i] * P[i][j] * b[j] for i in range(6) for j in range(6))
    ok = br(X, Y) == -1 / qB and all(br(u, v) == 0 for u in (X, Y) for v in (px, py, pz, Z)) and br(Z, pz) == 1
    return ok, '{X, Y} = %s with qB = %s; the middle of the circle feels neither push nor the way along' % (br(X, Y),
                                                                                                             qB)


def d11(mut=False):
    """our four directions are all paired exactly where light's electric field has a part along its magnetic one:
    the pairing's size is E.B. an electric and a magnetic charge at one spot: everywhere round them"""
    rnd = random.Random(1)
    def field(E, B):
        return skew({(0, 1): -E[0], (0, 2): -E[1], (0, 3): -E[2], (1, 2): B[2], (2, 3): B[0], (1, 3): -B[1]}, 4)
    ok = True
    for _ in range(200):
        E, B = ([rnd.randint(-2, 2) for _ in range(3)] for _ in range(2))
        f = field(E, B)
        pf = f[0][1] * f[2][3] - f[0][2] * f[1][3] + f[0][3] * f[1][2]
        eb = sum(x * y for x, y in zip(E, B))
        ok &= pf == -eb and (rank(f) == 4) == (eb != 0)
    seen = set()
    for x in product(range(-2, 3), repeat=3):
        if any(x):
            e, g = 3, (0 if mut else 2)
            seen.add(rank(field([e * c for c in x], [g * c for c in x])))
    ok &= seen == {4}
    return ok, 'size = -E.B in 200 fields; round a charge with a line in it %s of our four are paired, at 124 places' \
        % sorted(seen)


def d12(mut=False):
    """light's lines lie in our four: they join our ten and the sixteen, none of the ten outside; and the outside
    pushes of a charge are never changed by them, whatever gravity's sixteen do"""
    out = {}
    ok = True
    for r in (2, 4):
        f = skew(LINES[r] if not mut else {(1, 2): 1, (0, 4): 1} if r == 4 else LINES[2])
        blk = {'ours': lambda i, j: j < 4, 'between': lambda i, j: i < 4 <= j, 'outside': lambda i, j: i >= 4}
        out[r] = {k: rank([flat(mul(f, s)) for s in sym_basis(on=t)]) for k, t in blk.items()}
        rows = [mul(f, s) for s in sym_basis()]
        ok &= all(x[i][j] == 0 for x in rows for i in range(4, 8) for j in R)
    ok &= out == {2: {'ours': 7, 'between': 8, 'outside': 0}, 4: {'ours': 10, 'between': 16, 'outside': 0}}
    return ok, 'one set of lines %s; electric along it %s' % (out[2], out[4])


def d13(mut=False):
    """the split 10, 16, 10 for two kinds of pairing. ours with outside: tens are drifts, the sixteen close, as in
    the atom. each within itself: both tens close, and each ten holds together"""
    t = {'ours': lambda i, j: j < 4, 'between': lambda i, j: i < 4 <= j, 'outside': lambda i, j: i >= 4}
    def look(f):
        res = {}
        for k, on in t.items():
            xs = [mul(f, s) for s in sym_basis(on=on)]
            br = [bracket(a, b) for a, b in combinations(xs, 2)]
            res[k] = ('drifts' if all(is_nought(b) for b in br) else
                      'closed' if rank([flat(x) for x in xs] + [flat(b) for b in br]) == len(xs) else 'open', len(xs))
        return res
    a, w = look(skew(ACROSS)), look(skew(LINES[8] if not mut else ACROSS))
    ok = a == {'ours': ('drifts', 10), 'between': ('closed', 16), 'outside': ('drifts', 10)}
    ok &= w == {'ours': ('closed', 10), 'between': ('open', 16), 'outside': ('closed', 10)}
    return ok, 'ours with outside %s; each within itself %s' % ({k: v[0] for k, v in a.items()},
                                                               {k: v[0] for k, v in w.items()})


def d14(mut=False):
    """a small cloud that falls in our four: the second slopes of 1/2 g(x)PP in place and push are 10 + 16 + 10, and
    gravity can set all 36; one who falls along finds six (tides), five where space is empty"""
    P = [3, 1, -2, 1] if not mut else [0, 0, 0, 0]
    n = 4
    pr = list(combinations_with_replacement(range(n), 2))
    rows = []
    for (a, b) in pr:                                          # g itself
        v = {}
        v[('pp', (a, b))] = 1
        rows.append(v)
    for (a, b), c in product(pr, range(n)):                    # its first slopes, along c
        v = {}
        for (i, j) in {(a, b), (b, a)}:
            v[('xp', (c, j))] = v.get(('xp', (c, j)), 0) + P[i]
        rows.append(v)
    for (a, b), (c, d) in product(pr, pr):                     # its second slopes
        rows.append({('xx', (c, d)): (P[a] * P[b] * (2 if a != b else 1))})
    keys = [('pp', p) for p in pr] + [('xp', p) for p in product(range(n), repeat=2)] + [('xx', p) for p in pr]
    m = [[v.get(k, 0) for k in keys] for v in rows]
    parts = [rank([r[:10] for r in m]), rank([r[10:26] for r in m]), rank([r[26:] for r in m]), rank(m)]
    # the tides: R(m a n b) P P, from all second slopes of a ruler at a falling place
    g = [-1, 1, 1, 1]
    Pu = [g[i] * P[i] for i in range(n)]
    def riem(h):                                               # h[(a,b)][(c,d)] = d_c d_d h_ab
        H = lambda a, b, c, d: h.get((min(a, b), max(a, b), min(c, d), max(c, d)), 0)
        return lambda m_, a, n_, b: Fr(1, 2) * (H(m_, b, a, n_) + H(a, n_, m_, b) - H(m_, n_, a, b) - H(a, b, m_, n_))
    tides, ricci = [], []
    for (a, b), (c, d) in product(pr, pr):
        q = riem({(a, b, c, d): 1})
        tides.append([sum(q(i, k, j, l) * Pu[k] * Pu[l] for k in range(n) for l in range(n)) for i, j in pr])
        ricci.append([sum(g[k] * q(k, i, k, j) for k in range(n)) for i, j in pr])
    six = rank(tides)
    empty = kernel([list(c) for c in zip(*ricci)], 100)
    five = rank([[sum(e[i] * tides[i][k] for i in range(100) if e[i]) for k in range(10)] for e in empty])
    ok = parts == [10, 16, 10, 36] and (six, five) == (6, 5)
    return ok, 'settable by gravity: %s; left for one who falls along: %d, in empty space %d' % (parts, six, five)


def d15(mut=False):
    """the pairing added up over a whole sky, in steps of 2 pi hbar, counts the magnetic lines: one lane a line"""
    ok = True
    h, hbar, e = 6.62607015e-34, 1.054571817e-34, 1.602176634e-19
    for lines in range(1, 6):
        total = e * lines * (h / e)
        ok &= abs(total / ((1 if mut else 2) * math.pi * hbar) - lines) < 1e-6
    return ok, 'lanes = lines, for one to five'


def d16(mut=False):
    """four pairs that swing alike, left pairs filled as the right: 1, 4, 9, 16 seats, hydrogen's. our one time
    lets three swing, and no turn that keeps the lines changes how many are like time (Sylvester)"""
    seats = [sum(1 for a in product(range(n), repeat=4) if a[0] + a[1] == a[2] + a[3] == n - 1) for n in range(1, 5)]
    rnd = random.Random(5)
    s0 = RULER if not mut else diag([1] * 8)
    f = skew(LINES[8])
    ok = seats == [1, 4, 9, 16]
    s = s0
    for _ in range(6):                                         # A = 1 + c F v v^T keeps F ; S -> A^-T S A^-1
        v = [rnd.randint(-1, 1) for _ in R]
        vv = [[x * y for y in v] for x in v]
        x = mul(f, vv)                                         # x*x = 0
        ai = add(diag([1] * 8), x, -1)
        ok &= is_nought(mul(x, x)) and keeps(x, f)
        s = mul(mul(tr(ai), s), ai)
    neg = 0
    m = [[Fr(x) for x in r] for r in s]
    todo = list(R)
    while todo:                                                # signs by pivots
        p = next((i for i in todo if m[i][i] != 0), None)
        if p is None:
            i, j = next((i, j) for i in todo for j in todo if m[i][j] != 0)
            m[i] = [x + y for x, y in zip(m[i], m[j])]
            for r in m:
                r[i] += r[j]
            p = i
        neg += m[p][p] < 0
        for i in todo:
            if i != p:
                k = m[i][p] / m[p][p]
                m[i] = [x - k * y for x, y in zip(m[i], m[p])]
        todo.remove(p)
        for i in todo:
            m[p][i] = m[i][p] = Fr(0)
    ok &= neg == 1
    return ok, 'seats %s; signs like time after six turns that keep the lines: %d' % (seats, neg)


def pump(h, hand, steps=20000, turns=60.0, field=1.0):
    """a push circling in a field, gravity's wave with its shear turning by hand x 2 circles a round"""
    x, y = 1.0, 0.3
    T = turns * 2 * math.pi
    dt = T / steps
    def rate(t, x, y):
        c, s = math.cos(2 * t), hand * math.sin(2 * t)
        gx, gy = (1 + h * c) * x + h * s * y, (1 - h * c) * y + h * s * x
        return field * gy, -field * gx
    t, half = 0.0, None
    for k in range(steps):
        if k == steps // 2:                                    # the start takes a while to fall in step
            half = math.hypot(x, y)
        a = rate(t, x, y)
        b = rate(t + dt / 2, x + dt / 2 * a[0], y + dt / 2 * a[1])
        c = rate(t + dt / 2, x + dt / 2 * b[0], y + dt / 2 * b[1])
        d = rate(t + dt, x + dt * c[0], y + dt * c[1])
        x += dt / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0])
        y += dt / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1])
        t += dt
    return math.log(math.hypot(x, y) / half) / (T / 2)


def d17(mut=False):
    """a wave of gravity with one hand only pumps a circling charge, at twice its pace, by h a radian; the other hand
    doesn't, and without lines neither. turn the lines round, and the hands change places"""
    h = 0.02
    r1, r2, r0 = pump(h, +1), pump(h, -1), pump(h, +1, field=0.0)
    hi, lo = max(r1, r2), min(r1, r2)
    b1, b2 = pump(h, +1, field=-1.0), pump(h, -1, field=-1.0)
    ok = abs(hi - h) < 0.05 * h and abs(lo) < 0.05 * h and r0 == 0 and (r1 > r2) == (b2 > b1)
    if mut:
        ok = abs(lo - h) < 0.12 * h
    return ok, 'growth a radian, h = %.2f: one hand %.4f, the other %.4f, no lines %.1f' % (h, hi, lo, r0)


def d18(mut=False):
    """turn charge or lines, and each part makes the opposite move; turn both, and nothing changes"""
    f = skew(LINES[8])
    ok = True
    for s in sym_basis():
        x = mul(f, s)
        neg = mul([[-v for v in r] for r in f], s)
        both = mul([[(-1) * (-1 if not mut else 1) * v for v in r] for r in f], s)
        ok &= neg == [[-v for v in r] for r in x] and both == x
    return ok, 'X turns its sign with either, for all 36'


C, HB, E0, EC, GN, ALPHA = 2.99792458e8, 1.054571817e-34, 8.8541878128e-12, 1.602176634e-19, 6.67430e-11, 7.2973526e-3


def d19(mut=False):
    """sizes at the hole's edge on our plane; pairs smallest; largest l"""
    rad, field = (8.5e-18, 2.1e-16), (9e27, 6e23)              # READ: WRITE-877.md, 2 and 3
    lines = [4 * math.pi * r * r * b / (2 * math.pi * HB / EC) for r, b in zip(rad, field)]
    width = [math.sqrt(HB / (EC * b)) for b in field]
    gev = [1.602176634e-10 / C / (EC * b) for b in field]
    if mut:
        gev = [x * 1e3 for x in gev]
    over = 5
    ratio = [2 * ALPHA * over / p for p in (1.9e9, 7.6e7)]     # E/(cB) of a surplus of five charges
    volt = [over * ALPHA * HB * C / r / 1.602176634e-10 for r in rad]
    stop = 6.2 / (volt[0] / over)
    ok = 1.5e9 < lines[0] < 2.5e9 and 6e7 < lines[1] < 9e7 and 2.5e-22 < width[0] < 3e-22 and 3e-20 < width[1] < 3.6e-20
    ok &= 3.5e-28 < gev[0] < 3.9e-28 and 5e-24 < gev[1] < 6e-24 and 35 < stop < 39
    return ok, ('lines %.1e; %.1e. one place sideways %.1e; %.1e m wide. 1 GeV/c is %.1e; %.1e m. five charges too '
                'many: E/cB %.0e; %.0e, %.2f; %.3f GeV over r. a mean charge stops at %.0f'
                % (lines[0], lines[1], width[0], width[1], gev[0], gev[1], ratio[0], ratio[1], volt[0], volt[1], stop))


def d20(mut=False):
    """if the bulk's grain turned pushes into outside lengths: where would a walker of 70 kg stand?"""
    ells = (0.667e-9, 1.0607e-5)
    l5 = [(HB * GN * l / C ** 3) ** (1 / 3) for l in ells]
    l8 = [0.884 * l5[0], 1.751 * l5[1]]                        # READ: BOUNCE-8D-727.md, 4
    walls = [1.53 * l5[0], 6 * l5[1]]
    off = [70 * 1.0 * g * g / HB for g in l8]
    if mut:
        off = [HB / (70 * 1.0) for _ in l8]
    reach = [o / w for o, w in zip(off, walls)]
    ell_push = [2e-24 * l * l / HB for l in ells]              # with l in the grain's place: an atom's electron
    ok = 1e-17 < off[0] < 2e-17 and 3e-14 < off[1] < 5e-14 and all(r > 1e9 for r in reach)
    return ok, ('grain %.1e; %.1e m: a walker is %.1e; %.1e m off, %.0e; %.0e reaches of a wall. with l: an atom\'s '
                'electron %.0e; %.0e m off' % (l8[0], l8[1], off[0], off[1], reach[0], reach[1], *ell_push))


def d21(mut=False):
    """an outside pairing out of the four sheets' angles, each a slope that is never nought: it leaves our sky alone,
    has no end, and is nowhere nought; there are three such ways, one a wall, and one that takes the walls alike"""
    J = {k: skew({(4, 5 + k): 1, (5 + (k + 1) % 3, 5 + (k + 2) % 3): 1}) for k in range(3)}
    if mut:
        J[0] = skew({(4, 5): 1})
    ok = all(rank(j) == 4 for j in J.values())
    tot = zeros()
    for j in J.values():
        tot = add(tot, j)
    sub = [r[4:] for r in tot[4:]]
    ok &= mul(sub, sub) == diag([-3] * 4) and rank(tot) == 4
    ok &= all(is_nought(add(mul(tr(a), tot), mul(tot, a))) for a in so_gens(RULER, range(4)))
    full = add(skew(LINES[4]), tot)
    ok &= rank(full) == 8 and rank([flat(mul(full, s)) for s in sym_basis()]) == 36
    return ok, 'three ways, and their sum (walls alike); with light\'s electric along its magnetic: 8 paired, 36 moves'


def d22(mut=False):
    """two sheets' pairing of double geometry, length with winding, has no turned sign: its moves are 28, not 36"""
    eta = zeros()
    for i in range(4):
        eta[i][i + 4] = eta[i + 4][i] = 1
    if mut:
        eta = skew(ACROSS)
    gens = []
    for i, j in product(R, R):
        a = zeros()
        a[i][j] = 1
        gens.append(a)
    cols = [flat(add(mul(tr(a), eta), mul(eta, a))) for a in gens]
    n = len(kernel([list(r) for r in zip(*cols) if any(r)], 64))
    return n == 28, 'moves that keep the pairing of length and winding: %d' % n


def d23(mut=False):
    """electric field put for magnetic: the pairing stays nowhere nought but its size turns its sign; change the
    charge along, electric for magnetic, and the pairing is just what it was"""
    rnd = random.Random(3)
    def pair(e, g, E, B):                                      # a thing with electric charge e and magnetic charge g
        U = [e * x + g * y for x, y in zip(E, B)]
        W = [e * y - g * x for x, y in zip(E, B)]
        return skew({(0, 1): -U[0], (0, 2): -U[1], (0, 3): -U[2], (1, 2): W[2], (2, 3): W[0], (1, 3): -W[1]}, 4)
    size = lambda f: f[0][1] * f[2][3] - f[0][2] * f[1][3] + f[0][3] * f[1][2]
    ok = True
    for _ in range(100):
        E, B = ([rnd.randint(-3, 3) for _ in range(3)] for _ in range(2))
        e, g = rnd.randint(1, 3), rnd.randint(-3, 3)
        E2, B2 = B, [-x for x in E]
        ok &= size(pair(1, 0, E2, B2)) == -size(pair(1, 0, E, B))
        ok &= pair(g, -e if not mut else e, E2, B2) == pair(e, g, E, B)
    return ok, 'field turned alone: size E.B turns its sign; field and charge turned: the same pairing, 100 times'


def d24(mut=False):
    """at one spot a clever choice of marks hides all but four of the 36 on lines: the paces of the four pairs. in our
    four alone, all but two of the ten"""
    f8 = skew({(1, 2): 1, (0, 3): 2, (4, 5): 3, (6, 7): 5}) if not mut else skew(LINES[8])
    f4 = skew({(1, 2): 1, (0, 3): 2}, 4)
    # marks A that keep F as a pairing of pushes: A F + F A^T = 0, so A = F S'; gravity changes by -(A^T S + S A)
    def count(f, s, n):
        rows = []
        for b in sym_basis(n):
            a = mul(f, b)
            rows.append(flat(add(mul(tr(a), s), mul(s, a))))
        return n * (n + 1) // 2 - rank(rows)
    got = count(f8, RULER, 8), count(f4, diag([-1, 1, 1, 1]), 4)
    return got == (4, 2), 'left when marks have done their best: %d of 36; in our four %d of 10' % got


def d25(mut=False):
    """on one set of lines each part has a pace at which it stirs a circling charge: twice the circle's, once, or not
    at all"""
    x0 = mul(skew(LINES[2]), RULER)
    def paces(on):
        b = sym_basis(on=on)
        idx = [(i, j) for i, j in combinations_with_replacement(R, 2) if on is None or on(i, j)]
        cols = []
        for s in b:
            m = add(mul(tr(x0), s), mul(s, x0))
            cols.append([m[i][j] for i, j in idx])
        L = [list(r) for r in zip(*cols)]
        L2, n = mul(L, L), len(b)
        dim = lambda c: n - rank(add(L2, diag([c] * n)))
        return dim(4), dim(1), n - rank(L)
    got = [paces(o) for o in (None, lambda i, j: j < 4, lambda i, j: i < 4 <= j, lambda i, j: i >= 4)]
    want = [(2, 12, 22), (2, 4, 4), (0, 8, 8), (0, 0, 10)]
    if mut:
        want[2] = (8, 0, 8)
    return got == want, 'twice, once, never: all %s; ours %s; between %s; outside %s' % tuple(got)


CHECKS = [d1, d2, d3, d4, d5, d6, d7, d8, d9, d10, d11, d12, d13, d14, d15, d16, d17, d18, d19, d20, d21,
          d22, d23, d24, d25]

HEAD = ['candidate', 'what gives it', 'there in 638 at rest?', 'directions paired of 8', 'parts joined of 36', 'size',
        'at our plane', 'along the depth', 'at the corridor', 'one light cone (328)', 'alike for all (822)',
        'filling (676)', 'turns kept of 28', 'verdict', 'how sure']
ROWS = [
    ['a1 outside four are our pushes', 'M 635, 643, 685, 753 read as places', 'no', '8', '36', 'none named', '-', '-',
     '-', 'broken: no boost keeps it', 'no: a push is nobody\'s own', 'no bar', '10; of our six 3',
     'needs two times; 638 has one. 635 itself speaks of outside pushes, not places', 'exact (d6, d7)'],
    ['a2 the same by the bulk\'s grain', 'length = push x grain^2/hbar', 'no', '8', '36',
     '1.6e-17; 4e-14 m for 70 kg at 1 m/s', 'a walker leaves our place', '-', '-', 'broken', 'no', 'no bar', '10',
     'harmless for a grain, fatal for a body taken as one', 'computed (d20)'],
    ['b1 magnetic lines on our sky', 'a magnet, or our hole on its lines', 'no: nought', '2', '15 (7 ours, 8 between)',
     'q x lines per area', 'yes, where lines are', 'ends with our plane', 'yes: 1.9e9; 7.6e7 lines at the edge',
     'kept as a law; a field points, as any magnet does', 'mean nought', 'lines are free there', '16',
     'real and known; joins 15', 'exact (d1, d12); READ in form'],
    ['b2 magnetic with an electric along it', 'an electric and a magnetic charge at one spot', 'no: nought', '4',
     '26 (10 ours, 16 between)', 'E.B', 'round a nucleus with a line in it: everywhere', 'ends with our plane',
     'only while its charge isn\'t level: 4e-11; 1e-9 of the magnetic', 'kept as a law', 'mean nought',
     'electric lines squeezed off our plane', '8', 'M\'s pair of 894; joins 26', 'exact (d11); sizes computed (d19)'],
    ['b3 lines from ours to outside', 'light with one foot outside', 'no', 'up to 8', 'up to 36', '-',
     'none: our light has no such part', 'none', 'none known', 'at rest broken: marks directions in our sky', 'no',
     'bars it off our plane', '10 at the most', 'barred at rest by 328', 'exact (d4)'],
    ['b4 the filling itself', 'magnetic charge alike everywhere', 'yes', '0', '0', 'mean nought', '0', '0', '0', 'kept',
     'alike', 'is it', '28', 'alike everywhere means no pairing', 'exact (d4)'],
    ['b5 the heavy or the light field\'s angle', 'a slope of one number', 'yes', '0', '0', '-', 'a slope, no pair', '-',
     '-', 'kept', 'no', '-', '21', 'one slope marks one direction; a pair takes two', 'exact'],
    ['b6 the sheets\' angles by twos', 'depth with a wall, the other two walls', 'slopes yes, a law for it no', '4',
     '26 (16, 10 outside)', 'slope x slope', 'yes if built', 'falls off with the slopes', 'unknown',
     'kept: leaves our sky alone', 'no', 'not worked', '10 with our six', 'free by 328 and 675; nothing known feels it',
     'exact as a shape (d21); a guess as a law'],
    ['b7 b2 and b6 together', 'both', 'no', '8', '36', '-', 'where both are', '-', 'if the bulk had b6', 'kept', 'no',
     'not worked', '4 to 10', 'the only way to all 36 by fields that I found', 'exact as a shape (d21)'],
    ['b8 gravity\'s own lines', 'the slopes of the sixteen; the charge is the push that goes outside (635)',
     'no: nought', 'up to 4', 'up to 26', 'outside push x slope', 'dragging by what turns', '-', 'if it spins',
     'kept as a law',
     'mean nought', 'no bar', '8 to 16', 'the same law with mass as charge', 'recalled; not worked'],
    ['c one warmth', 'a state at one warmth', '-', '0', '0', '-', '-', '-', '-', '-', '-', '-', '-',
     'gives the stiffness S, never the pairing', 'exact (HEAT-892, h25)'],
    ['d place with push', 'whatever moves at all', 'yes, everywhere', '8 letters: four places, four pushes',
     '36: ten, their 16 slopes, their ten second slopes', 'hbar', 'yes', 'yes', 'yes', 'kept: the only one',
     'alike: the only one', 'no bar', 'all of ours', 'all to all, everywhere; but not the bulk\'s own 36',
     'exact (d5, d14)'],
]


def main(argv):
    if '--tsv' in argv:
        with open(argv[argv.index('--tsv') + 1], 'w') as fh:
            for r in [HEAD] + ROWS:
                assert len(r) == len(HEAD), r[0]
                fh.write('\t'.join(r) + '\n')
        print('%d rows' % len(ROWS))
        return 0
    bad = 0
    mutants = '--mutants' in argv
    for f in CHECKS:
        try:
            ok, text = f(True) if mutants else f()
        except Exception as ex:                                 # a broken copy may break outright
            ok, text = False, 'broke: %s' % type(ex).__name__
        if mutants:
            print('%-4s %s' % (f.__name__, 'caught' if not ok else 'NOT CAUGHT'))
            bad += ok
        else:
            print('%-4s %s  %s' % (f.__name__, 'ok  ' if ok else 'FAIL', text))
            bad += not ok
    print('%d checks, %d %s' % (len(CHECKS), bad, 'not caught' if mutants else 'failed'))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
