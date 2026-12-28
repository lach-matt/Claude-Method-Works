#!/usr/bin/env python3
"""parts_864.py: gravity's 36 parts one by one, in the 81 regions, along the rulers, on the trip (items 864, 865).

Own code, stdlib only; nothing is imported from the record.  Shape of 638: g = eta / Om^2, Om = 1 + |d|/l + sum |w|/a.
READ (docket pages): l, a, the hole's radius and clock, the lengths of the write and the leaving, the planes' lean.
    python3 parts_864.py             the numbers the page quotes
    python3 parts_864.py --selftest  every check, one a line
    python3 parts_864.py --mutants   broken copies, each must fail at least one check
    python3 parts_864.py --write     ../PARTS-864.tsv and data/parts_864.json
"""

import itertools as it, json, math, os, random, sys

DIRS = ('time', 'ours 1', 'ours 2', 'ours 3', 'depth', 'wall 1', 'wall 2', 'wall 3')
T, OURS, D, W = 0, (1, 2, 3), 4, (5, 6, 7)
FOUR, OUT = (0, 1, 2, 3), (4, 5, 6, 7)
ETA = (-1, 1, 1, 1, 1, 1, 1, 1)
PAIRS = [(i, j) for i in range(8) for j in range(i, 8)]
KEY = lambda i, j: (i, j) if i <= j else (j, i)
C, GN, HB = 2.99792458e8, 6.6743e-11, 1.054571817e-34


# ---- 1. names, kinds, marks and waves -------------------------------------------------------------------------------
def orbits(blocks):
    """Kinds of part, if the directions inside each block can't be told apart (swapped by name, not turned)."""
    group = []
    for ps in it.product(*[list(it.permutations(b)) for b in blocks]):
        m = {}
        for b, p in zip(blocks, ps):
            m.update(zip(b, p))
        group.append(m)
    left, out = set(PAIRS), []
    while left:
        i, j = min(left)
        o = {KEY(m[i], m[j]) for m in group}
        out.append(sorted(o))
        left -= o
    return out


HERE = [(0,), OURS, (4,), W]
MAP = [(0,), OURS, (4,), (5,), (6,), (7,)]
LINE = [(0,), (1,), (2, 3), (4,), (5,), (6,), (7,)]
ALL = [(i,) for i in range(8)]


def rank(rows, p=2147483647):
    rows, r, n = [[x % p for x in row] for row in rows], 0, len(rows[0])
    for c in range(n):
        piv = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c], p - 2, p)
        rows[r] = [x * inv % p for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                f = rows[i][c]
                rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


def marks(k, parts):
    """How many of these parts can be set at will by a change of marks (a small shift xi, with waves of vector k)."""
    return rank([[(k[i] if b == j else 0) + (k[j] if b == i else 0) for i, j in parts] for b in range(8)])


def einstein_symbol(k):
    """Einstein's law for a small ripple h_AB exp(ikx) on flat space, as a 36 by 36 table (four times the law)."""
    ku = [ETA[i] * k[i] for i in range(8)]
    k2 = sum(k[i] * ku[i] for i in range(8))
    cols = []
    for a, b in PAIRS:
        h = [[0] * 8 for _ in range(8)]
        h[a][b] = h[b][a] = 1
        tr = sum(ETA[i] * h[i][i] for i in range(8))
        v = [sum(ku[m] * h[m][n] for m in range(8)) for n in range(8)]
        ric = [[k[i] * v[j] + k[j] * v[i] - k2 * h[i][j] - k[i] * k[j] * tr for j in range(8)] for i in range(8)]
        R = sum(ETA[i] * ric[i][i] for i in range(8))
        cols.append([2 * ric[i][j] - (ETA[i] * R if i == j else 0) for i, j in PAIRS])
    return [list(r) for r in zip(*cols)]


def pace_terms():
    """The law's second slopes in time: rank of the whole table, and what the eight rows with time hold of it."""
    s = (3, 5, 7, 11, 13, 17, 19)
    A = [einstein_symbol((w,) + s) for w in (0, 2, 4)]
    second = [[(a - 2 * b + c) // 4 for a, b, c in zip(*r)] for r in zip(*A)]  # whole numbers: twice the w*w term is 8
    with_time = [second[n] for n, p in enumerate(PAIRS) if T in p]
    return rank(second), sum(any(r) for r in with_time)


def free_waves():
    """Free waves of gravity in 8 directions: what the law allows for a light-like k, less what is only marks."""
    k = (5, 3, 4, 0, 0, 0, 0, 0)  # 25 = 9 + 16
    return 36 - rank(einstein_symbol(k)) - marks(k, PAIRS)


def wave_seats(along):
    """Named parts in which a wave that runs along this direction shows, when the marks are used up."""
    t = [i for i in range(1, 8) if i != along]
    return [(i, j) for i, j in PAIRS if i in t and j in t]


# ---- 2. the 81 regions ----------------------------------------------------------------------------------------------
REGIONS = list(it.product((-1, 0, 1), repeat=4))  # depth, wall 1, 2, 3: that side, on the sheet, this side


def guards(p, reg, like=True):
    """How many mirrors keep this part at nought here: each of its two directions has one if it isn't told from its
    opposite (ours: a flat sky at rest; an outside one: on its own sheet, with like sides)."""
    if p[0] == p[1]:
        return None
    held = lambda i: i < 4 or (reg[i - 4] == 0 and (like or i != D))
    return held(p[0]) + held(p[1])


def law_at(reg, kl=1.0, ka=1.0):
    """Einstein's law at a place, the sharp part only: 8 numbers, one a size, in units where a sheet of slope k has 2k
    on its own direction in the second slopes of Om.  By the rule for a shape that is flat but for a factor."""
    hess = [0.0] * 8
    for n, i in enumerate(OUT):
        if reg[n] == 0:
            hess[i] = 2 * (kl if i == D else ka)
    ric = [6 * hess[i] + ETA[i] * sum(ETA[j] * hess[j] for j in range(8)) for i in range(8)]
    R = sum(ETA[i] * ric[i] for i in range(8))
    return [(ric[i] - ETA[i] * R / 2) * ETA[i] for i in range(8)]


def pushes(i, reg):
    """How many sheets push on size i here: our plane (0 or 1), walls (0 to 3).  A sheet leaves its own direction out."""
    return int(reg[0] == 0 and i != D), sum(reg[n] == 0 and i != 4 + n for n in (1, 2, 3))


def omega(y, l=1.0, a=0.4):
    return 1 + abs(y[0]) / l + sum(map(abs, y[1:])) / a


def shape(x, l=1.0, a=0.4):
    o = omega(x[4:], l, a) ** -2
    return [[ETA[i] * o if i == j else 0.0 for j in range(8)] for i in range(8)]


def inverse(m):
    n = len(m)
    a = [list(r) + [float(i == j) for j in range(n)] for i, r in enumerate(m)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(a[r][c]))
        a[c], a[p] = a[p], a[c]
        d = a[c][c]
        a[c] = [v / d for v in a[c]]
        for r in range(n):
            if r != c and a[r][c]:
                f = a[r][c]
                a[r] = [u - f * v for u, v in zip(a[r], a[c])]
    return [r[n:] for r in a]


def gamma(met, x, h=1e-3):
    dg = []
    for c in range(8):
        up, dn = list(x), list(x)
        up[c] += h
        dn[c] -= h
        A, B = met(up), met(dn)
        dg.append([[(A[i][j] - B[i][j]) / (2 * h) for j in range(8)] for i in range(8)])
    gi = inverse(met(x))
    low = [[[(dg[c][d][b] + dg[b][d][c] - dg[d][b][c]) / 2 for c in range(8)] for b in range(8)] for d in range(8)]
    return [[[sum(gi[a][d] * low[d][b][c] for d in range(8) if gi[a][d]) for c in range(8)] for b in range(8)]
            for a in range(8)]


def bend(met, x, h=1e-3):
    """The bend R_AB from the shape alone, by plain differences: all 36 parts."""
    G = gamma(met, x)
    dG = []
    for c in range(8):
        up, dn = list(x), list(x)
        up[c] += h
        dn[c] -= h
        A, B = gamma(met, up), gamma(met, dn)
        dG.append([[[(A[a][b][e] - B[a][b][e]) / (2 * h) for e in range(8)] for b in range(8)] for a in range(8)])
    out = {}
    for b, c in PAIRS:
        out[b, c] = sum(dG[a][a][b][c] - dG[c][a][b][a] + sum(G[a][a][d] * G[d][b][c] - G[a][c][d] * G[d][b][a]
                                                               for d in range(8)) for a in range(8))
    return out


def fall(reg, l=1.0, a=0.4, step=0.3):
    """Let something go at rest here: the way it starts to fall, from the shape alone (nought along a sheet's own
    direction, where both sides draw alike)."""
    y = [s * step * (l if n == 0 else a) for n, s in enumerate(reg)]
    out = []
    for n in range(4):
        def pot(e):
            z = list(y)
            z[n] += e
            return 0.5 * math.log(-shape([0, 0, 0, 0] + z, l, a)[0][0])
        e = 1e-5
        out.append(-(pot(e) - pot(-e)) / (2 * e))
    return out


def lit(reg):
    """The parts of the law that a thing let go at rest switches on: energy, what it carries down, its pushes."""
    go = {T} | {4 + n for n, f in enumerate(fall(reg)) if abs(f) > 1e-6}
    return {(i, j) for i, j in PAIRS if i in go and j in go}


def split(reg):
    """The 36 by where they lie: inside the region's own directions, between those and the shut ones, among the shut."""
    shut = {4 + n for n, s in enumerate(reg) if s == 0}
    n = [0, 0, 0]
    for i, j in PAIRS:
        n[(i in shut) + (j in shut)] += 1
    return tuple(n)


def print_of(reg, signs):
    """A region's pattern on the 36: who pushes on which size; with signs, also which way each size falls."""
    p = tuple(pushes(i, reg) for i in range(8))
    return (p, tuple((f > 1e-6) - (f < -1e-6) for f in fall(reg))) if signs else p


def alike_under_swaps(reg):
    """The region's kind: walls swapped or turned round by name."""
    return reg[0], sum(s != 0 for s in reg[1:])


# ---- 3. the rulers and the five universes ---------------------------------------------------------------------------
def strength(slopes):
    """Our gravity over the bulk's: one over the whole of Om^-6 over the outside.  slopes: 4 pairs, one a side."""
    whole = 1.0
    for a, b in slopes:
        whole *= 1 / a + 1 / b
    return 120 / whole  # each quarter-line sum in turn: 1/5, 1/4, 1/3, 1/2


def strength_by_sums(ks, n=4000):
    """The same for like sides, by plain sums along the total s (16 rooms, s^3/3! each), not by the closed form."""
    f = lambda u: (u / (1 - u)) ** 3 / 6 * (1 - u) ** 6 / (1 - u) ** 2  # s = u/(1-u)
    h = 1 / n
    s = sum(f((i + 0.5) * h) for i in range(n)) * h
    return 1 / (16 * s / math.prod(ks))


def stress(F):
    """The 36 parts of the law's right side for lines (a field with two feet) F[i][j], in flat marks."""
    up = [[ETA[i] * F[i][j] * ETA[j] for j in range(8)] for i in range(8)]
    sq = sum(F[i][j] * up[i][j] for i in range(8) for j in range(8))
    return {(i, j): sum(F[i][m] * F[j][m] * ETA[m] for m in range(8)) - (ETA[i] * sq / 4 if i == j else 0)
            for i, j in PAIRS}


def lines(vec):
    """Lines along a direction, as the field of a pole that light-like charge feels: F[time][i]."""
    F = [[0.0] * 8 for _ in range(8)]
    for i, v in vec.items():
        F[i][T], F[T][i] = v, -v
    return F


def turned(parts, legs):
    """Which parts change their sign when these directions are turned round."""
    return [p for p in parts if ((p[0] in legs) + (p[1] in legs)) % 2]


def between(sign, n=4, D0=1.0, N=4000):
    """Two poles, D0 apart, in n directions of space: the push along the line of centres, summed over the sheet halfway.
    sign +1 like, -1 turned.  Own units: field = 1/r^(n-1).  Returns the sum and the middle's own value."""
    def tdd(rho):
        r2 = (D0 / 2) ** 2 + rho**2
        f = r2 ** (-n / 2)
        along, across = (D0 / 2) * f * (1 - sign), rho * f * (1 + sign)
        return (across**2 - along**2) / 2
    area = {2: 2.0, 3: 2 * math.pi, 4: 4 * math.pi}[n]
    tot, h = 0.0, 1 / N
    for i in range(N):
        u = (i + 0.5) * h
        rho = u / (1 - u)
        tot += tdd(rho) * area * rho ** (n - 2) / (1 - u) ** 2 * h
    return tot, tdd(0.0)


def still_field(sign, m=1.0, gap=1.0):
    """A still field that stands at +v on one plane and at sign times v on the other: its push along the depth, halfway
    (own units, v = 1)."""
    if sign > 0:
        return -0.5 * (m / math.cosh(m * gap / 2)) ** 2
    return 0.5 * (m / math.sinh(m * gap / 2)) ** 2


def carries(name):
    """The parts that carry a ruler, and in what: size, slope, step, source."""
    seven = [(i, i) for i in range(8) if i != D]
    eight = [(i, i) for i in range(8)]
    four = [(i, i) for i in FOUR]
    foot = [p for p in PAIRS if (p[0] == D) != (p[1] == D)]
    return {
        'gravity by place': (eight, 'size', 'each stands at g itself: 1/Om^2'),
        'gravity by its own bend (the leak)': (seven, 'slope', 'how fast they fall along the depth, 1/l'),
        "the plane's push": (seven, 'step', 'their slope jumps by 2/l at our plane; its source is 12/l on each'),
        'how well the push fits': (four, 'bend', 'our own four sizes bend; our metres grow, an e-fold in 17.5 billion'
                                   ' years'),
        'how alike the two sides': (seven, 'slope', 'their two slopes along the depth, one a side; what is left pulls'),
        "the walls' push": (eight, 'step', 'at each wall seven sizes step by 2/a, that wall\'s own doesn\'t'),
        "magnetism's filling": ([(D, D)], 'source', 'only its push along the depth sets the bend there'),
        'lines through our own sky': (four, 'source',
                                      'weight on time, pull along the lines, push on the two across'),
        'lines from plane to plane': (four + [(D, D)], 'source',
                                      'a pull along the depth if the poles are turned'),
        'the sign': (foot, 'none', 'seven turn their sign, and at rest all seven are nought'),
        'the lightest wall': ([], 'none', 'not worked: nothing of it stands at rest'),
        "light's strength": ([], 'none', 'not among them'),
        "the electron's charge; the weak force": ([], 'none', 'not among them'),
    }[name]


RULERS = ('gravity by place', 'gravity by its own bend (the leak)', "the plane's push", 'how well the push fits',
          'how alike the two sides', "the walls' push", "magnetism's filling", 'lines through our own sky',
          'lines from plane to plane', 'the sign', 'the lightest wall', "light's strength",
          "the electron's charge; the weak force")


# ---- 4. the trip ----------------------------------------------------------------------------------------------------
READ = dict(l=(6.67e-10, 1.0607e-5), a=((9e-27, 3e-26), (2e-25, 8e-25)), r=(8.4e-18, 2.15e-16), clock=(2.8e-26, 7.1e-25),
            write=(0.3e-6, 0.3e-3), leaving=(6e18, 2e20), net=0.235, lean=((0.24, 0.50), 0.02), gap=(1.2, 2.0))


def trip():
    out = []
    for n in (0, 1):
        w = READ['write'][n] / READ['clock'][n]
        r = READ['r'][n]
        out.append(dict(clocks=w, crosses=READ['net'] / w, leaves=1 / READ['leaving'][n], r_l=r / READ['l'][n],
                        r_a=(r / READ['a'][n][1], r / READ['a'][n][0]), at_l=(r / READ['l'][n]) ** 2))
    return out


def allowed(mix):
    """Parts that a trip may switch on, if only these directions are told from their opposites (the rest is mirrored or
    round)."""
    return [p for p in PAIRS if p[0] == p[1] or (p[0] in mix and p[1] in mix)]


def blocks_count(n=8):
    """All ways to cut 8 directions into groups that mix only inside: how many parts each leaves open."""
    def cut(n, top):
        if n == 0:
            yield ()
        for b in range(min(n, top), 0, -1):
            for r in cut(n - b, b):
                yield (b,) + r
    return [sum(b * (b + 1) // 2 for b in c) for c in cut(n, n)]


def labels(sizes, want):
    """Of all ways to give each kind of part one of three reasons: the share that lands on these three counts."""
    ways = {(0, 0): 1}
    for s in sizes:
        new = {}
        for (x, y), n in ways.items():
            for k in ((x + s, y), (x, y + s), (x, y)):
                new[k] = new.get(k, 0) + n
        ways = new
    hits = sum(ways.get((p[0], p[1]), 0) for p in set(it.permutations(want)))
    return hits, 3 ** len(sizes)


# ---- 5. how big at our own place ------------------------------------------------------------------------------------
def sizes_here():
    pot = lambda m, r: 2 * GN * m / (r * C**2)
    earth, sun = (5.972e24, 6.371e6), (1.989e30, 1.496e11)
    return dict(pace_earth=pot(*earth), pace_sun=pot(*sun), pace_galaxy=(5.3e5 / C) ** 2,
                drag=2 * GN * 5.86e33 / (C**3 * earth[1] ** 2),
                lean=[GN * earth[0] / (C * earth[1]) ** 2 * l / 3 for l in READ['l']])


# ---- the 36, in words -----------------------------------------------------------------------------------------------
def kind(p):
    i, j = p
    g = lambda x: 't' if x == 0 else 'o' if x < 4 else 'd' if x == 4 else 'w'
    return g(i) + g(j) + ('=' if i == j and g(i) in 'ow' else 'x' if g(i) == g(j) and i != j else '')


KINDS = {
    'tt': ("time's pace", 'how fast clocks go', '1; less by 1.4e-9 (Earth), 2.0e-8 (Sun), 3e-6 (Galaxy)', 'measured',
           'energy, any'),
    'to': ('dragging', 'space carried along by what moves or turns', 'nought; 7e-16 by the Earth\'s spin', 'measured',
           'energy that goes along ours'),
    'oo=': ('our metre', 'how long things are', '1; more by as much as clocks lose', 'measured',
            'energy; a push along itself'),
    'oox': ('our shear', 'a square drawn into a diamond', 'nought; 1e-21 as waves pass', 'measured',
            'a push along one that goes along the other; waves'),
    'td': ('passage of energy, depth', 'energy that goes into the depth or comes out', 'nought; a tide under 1e-65',
           'not measured', 'energy that goes along the depth'),
    'tw': ('passage of energy, wall', 'energy that goes along a wall\'s direction', 'nought', 'not measured',
           'energy that goes that way'),
    'od': ('passage of push, depth', 'a push of ours carried into the depth; our plane\'s lean',
           'nought; the lean round the Earth 2e-26; 4e-22', 'not measured',
           'a push along ours that goes into the depth'),
    'ow': ('passage of push, wall', 'a push of ours carried along a wall\'s direction', 'nought', 'not measured',
           'a push along ours that goes that way'),
    'dd': ("the depth's size", 'how far a step down is; how far apart two planes are',
           '1 by a ruler; worked at 0.67 nm and at 10.6 um', 'a limit only', 'a push or a pull along the depth'),
    'ww=': ("a wall's size", 'how far a step off that wall is', '1 by a ruler', 'not measured',
            'a push or a pull along it'),
    'dw': ('lean, our plane and a wall', 'the angle between our plane and a wall', 'nought (a right angle)',
           'not measured', 'something that goes down and along the wall at once'),
    'wwx': ('lean, two walls', 'the angle between two walls', 'nought (a right angle)', 'not measured',
            'something that goes along both at once'),
}
FIVE = {
    'x(n)': 'ours',
    'd(n)': 'yes: in a bulk of its own seven sizes fall half as fast along the depth; by depth all eight stand at a '
    'half', 'e(n)': 'only if 729 ties push to light: then the seven fall at 0.31 of our rate; else only by '
    'what its atoms weigh', 'z(n)': 'by nothing but what its atoms weigh: time by time, on its own plane',
    'c(n)': 'by itself never (exact); beside us yes, plainest in depth by depth halfway between, only where lines or a '
    'field run from plane to plane; then it says that the two are opposite, not which is which',
}


def weigh():
    """What gravity can see of e(n) and z(n): their atoms' weight.  Light at 0.31 (hydrogen's own bond; the push of
    iron's 26 charges on one another, 0.711 MeV a pair rule); twice the neutrons in iron."""
    light = 0.31
    return (13.6057 * (1 - light**2) / 938.783e6, 0.711 * 26 * 25 / 56 ** (1 / 3) * (1 - light) / 52090.0,
            (26 + 60) / (26 + 30))


def tied(p):
    if T in p:
        return 'a rule for the start: what goes there sets it; no wave of its own'
    return 'free to run as a wave, or set by what goes there'


# ---- checks ---------------------------------------------------------------------------------------------------------
def checks():
    ok = []
    add = lambda n, v: ok.append((n, bool(v)))
    n = lambda b: len(orbits(b))
    add('p1 36 parts: 8 sizes, 28 between two; 10 ours, 16 mixed, 10 outside',
        (len(PAIRS), sum(i == j for i, j in PAIRS), sum(j < 4 for i, j in PAIRS), sum(i < 4 <= j for i, j in PAIRS),
         sum(i > 3 for i, j in PAIRS)) == (36, 8, 10, 16, 10))
    add('p2 at our place 12 kinds by name: 1 3 3 3 1 3 3 9 1 3 3 3',
        sorted(map(len, orbits(HERE))) == [1, 1, 1, 3, 3, 3, 3, 3, 3, 3, 3, 9])
    add('p3 over the whole map 22 kinds; with one line through our sky 29; with a second direction 36',
        (n(MAP), n(LINE), n(ALL)) == (22, 29, 36))
    add('p4 the names of the kinds are the twelve', {kind(o[0]) for o in orbits(HERE)} == set(KINDS)
        and all(len({kind(p) for p in o}) == 1 for o in orbits(HERE)))
    k = (3, 5, 7, 11, 13, 17, 19, 23)
    row = lambda a: [p for p in PAIRS if a in p]
    add('p5 marks can set any one row of eight at will, and never the fifteen of two rows',
        all(marks(k, row(a)) == 8 for a in range(8)) and marks(k, row(0) + [p for p in row(4) if 0 not in p]) == 8)
    add('p6 the law moves 28 parts; its eight rows with time hold no second slope in time: 8 rules',
        pace_terms() == (28, 0))
    add('p7 20 free waves', free_waves() == 20)
    seats = [set(wave_seats(a)) for a in range(1, 8)]
    add('p8 a wave shows in 21 named parts (one of them given by the rest); whichever way it runs, never in the eight'
        ' with time; in each of the other 28 some wave does',
        all(len(s) == 21 for s in seats) and set.union(*seats) == {p for p in PAIRS if T not in p})
    # regions
    add('p9 81 regions, 12 kinds with the depth\'s two sides, 8 without', (len(REGIONS), len({alike_under_swaps(r)
        for r in REGIONS}), len({(abs(a), b) for a, b in map(alike_under_swaps, REGIONS)})) == (81, 12, 8))
    good = True
    for r in REGIONS:
        L = law_at(r, 3.0, 5.0)
        good &= all(abs(L[i] + 12 * (3 * pushes(i, r)[0] + 5 * pushes(i, r)[1])) < 1e-9 for i in range(8))
    add('p10 a sheet of slope k puts 12 k on seven sizes and nought on its own, in all 81', good)
    add('p11 at our place all four sheets push on our four, three on each outside size',
        [sum(pushes(i, (0, 0, 0, 0))) for i in range(8)] == [4, 4, 4, 4, 3, 3, 3, 3])
    pr = {}
    for r in REGIONS:
        pr.setdefault(print_of(r, False), set()).add(r)
    sg = {print_of(r, True) for r in REGIONS}
    add('p12 who pushes tells 16 patterns, 8 kinds; with the way the sizes fall all 81 come apart', len(pr) == 16
        and len({(abs(r[0]), sum(map(abs, r[1:]))) for r in REGIONS}) == 8 and len(sg) == 81
        and all(len({tuple(map(abs, r)) for r in v}) == 1 for v in pr.values()))
    add('p13 the depth\'s two sides give the same pushes and mirrors: only the falling sign differs', all(
        print_of(r, False) == print_of((-r[0],) + r[1:], False) for r in REGIONS))
    y = [0.2, -0.1, 0.3, 0.4, 0.5, 0.15, -0.2, 0.1]
    R, g = bend(shape, y), shape(y)
    k2 = 1 + 3 / 0.4**2
    add('p14 in an open room the bend is the same number on all eight sizes, nought on the 28 (from the shape, by'
        ' differences)', all(abs(R[p] + 7 * k2 * g[p[0]][p[1]]) < 3e-3 * k2 for p in PAIRS))
    def grown(x):
        s = (1 + 0.3 * x[0] * x[4]) ** 2
        return [[(ETA[i] * (s if i in OURS else 1.0)) if i == j else 0.0 for j in range(8)] for i in range(8)]
    G = bend(grown, [0.2, 0, 0, 0, 0.5, 0, 0, 0])
    add('p15 a sky that grows faster further down needs time x depth, and none of the other 15',
        abs(G[0, 4]) > 0.1 and all(abs(G[i, a]) < 1e-6 for i in FOUR for a in OUT if (i, a) != (0, 4)))
    want = {0: 1, 1: 3, 2: 6, 3: 10, 4: 15}
    add('p16 a thing let go lights 1, 3, 6, 10, 15 parts, by how many sheets the place is off', all(
        len(lit(r)) == want[sum(map(abs, r))] for r in REGIONS))
    f = fall((1, 1, 0, 0), 1.0, 0.01)
    add('p17 it falls away from the sheets, l/a times harder off a wall', f[0] > 0 and f[2] == 0
        and abs(f[1] / f[0] - 100) < 1e-3)
    sp = {4 - sum(map(abs, r)): split(r) for r in REGIONS}
    add('p18 inside, between, shut: 36 0 0; 28 7 1; 21 12 3; 15 15 6; 10 16 10',
        [sp[h] for h in range(5)] == [(36, 0, 0), (28, 7, 1), (21, 12, 3), (15, 15, 6), (10, 16, 10)])
    gd = {}
    for r in REGIONS:
        c = [guards(p, r) for p in PAIRS if p[0] != p[1]]
        gd.setdefault(sum(map(abs, r)), set()).add((c.count(2), c.count(1), c.count(0)))
    add('p19 mirrors, two one none: 28 0 0; 21 7 0; 15 12 1; 10 15 3; 6 16 6',
        [gd[o] for o in range(5)] == [{(28, 0, 0)}, {(21, 7, 0)}, {(15, 12, 1)}, {(10, 15, 3)}, {(6, 16, 6)}])
    add('p20 with unlike sides seven parts lose one mirror at our own place, none loses both',
        [guards(p, (0,) * 4, False) for p in PAIRS].count(1) == 7
        and 0 not in [guards(p, (0,) * 4, False) for p in PAIRS])
    # rulers
    add('p21 own gravity at a depth is the size itself: a half at 0.35, a tenth at 1.15, 1/2981 at 4 reaches', all(
        abs(omega([math.exp(s) - 1, 0, 0, 0]) ** -2 - math.exp(-2 * s)) < 1e-12 for s in (0.1, 1, 4))
        and abs(math.log(2) / 2 - 0.35) < 0.005 and abs(math.log(10) / 2 - 1.15) < 0.005 and round(math.exp(8)) == 2981)
    ks = (0.7, 2.0, 3.0, 5.0)
    like = strength([(x, x) for x in ks])
    add('p22 our gravity is 15/2 times the four slopes multiplied (closed form, and by sums)', abs(like / (7.5 *
        math.prod(ks)) - 1) < 1e-12 and abs(strength_by_sums(ks) / like - 1) < 1e-4)
    walls = [(x, x) for x in ks[1:]]
    add('p23 half the depth\'s slope, half the gravity; sides 1 and t: 2t/(1+t)', abs(strength([(0.35, 0.35)] + walls)
        / like - 0.5) < 1e-12 and abs(strength([(0.7, 0.35)] + walls) / like - 2 / 3) < 1e-12)
    rnd = random.Random(864)
    F = [[0.0] * 8 for _ in range(8)]
    for i in range(8):
        for j in range(i):
            F[i][j] = rnd.uniform(-1, 1)
            F[j][i] = -F[i][j]
    neg = lambda F: [[-x for x in r] for r in F]
    A, B = stress(F), stress(neg(F))
    add('p24 any lines at all, turned: all 36 parts the same to the last digit', all(A[p] == B[p] for p in PAIRS)
        and all(abs(A[p]) > 1e-9 for p in PAIRS))
    F2 = [[rnd.uniform(-1, 1) for _ in range(8)] for _ in range(8)]
    F2 = [[F2[i][j] - F2[j][i] for j in range(8)] for i in range(8)]
    plus = lambda X, Y, s: [[x + s * y for x, y in zip(a, b)] for a, b in zip(X, Y)]
    U, V, S1, S2 = stress(plus(F, F2, 1)), stress(plus(F, F2, -1)), stress(F), stress(F2)
    add('p25 two together aren\'t blind: turned against like changes all 36, by equal amounts either way',
        all(abs(U[p] + V[p] - 2 * S1[p] - 2 * S2[p]) < 1e-9 and abs(U[p] - V[p]) > 1e-6 for p in PAIRS))
    add('p26 and turning both changes nothing: the pair knows that they differ, not which is which',
        all(abs(stress(neg(plus(F, F2, -1)))[p] - V[p]) < 1e-12 for p in PAIRS))
    un, li = between(-1), between(1)
    add('p27 halfway between two poles the push along the depth: turned under nought, like over; the same sum',
        un[0] < 0 < li[0] and abs(un[0] + li[0]) < 1e-3 * li[0] and un[1] < 0 == li[1]
        and abs(li[0] / (2 * math.pi**2) - 1) < 1e-6)
    add('p28 for a still field it is the other way round: like draws, turned pushes apart', still_field(1) < 0 <
        still_field(-1))
    s = stress(lines({1: 1.0}))
    add('p29 lines along ours 1: weight on time, pull along, push across', s[0, 0] == 0.5 and s[1, 1] == -0.5 and s[2, 2]
        == s[3, 3] == 0.5)
    s = stress(lines({1: 1.0, 4: 1.0}))
    add('p30 lines at 45 degrees into the depth: ours x depth is as much as their whole weight', abs(s[1, 4]) == s[0, 0]
        and s[0, 4] == 0)
    add('p31 seven parts have one foot in the depth; at the flip (clock and depth) 12 turn and 24 keep, time x depth'
        ' among these', len(turned(PAIRS, {D})) == 7 and len(turned(PAIRS, {T, D})) == 12
        and (T, D) not in turned(PAIRS, {T, D}))
    w = weigh()
    add('p41 e(n): hydrogen heavier by 1.3e-8, iron lighter by 1.6 in 1,000; z(n): iron 1.54 times as heavy', abs(w[0] /
        1.31e-8 - 1) < 0.01 and abs(w[1] / 1.6e-3 - 1) < 0.01 and abs(w[2] - 1.54) < 0.005)
    # trip
    t = trip()
    add('p32 time x depth 2e-20; 6e-22 in the write, 2e-19; 5e-21 while it leaves', abs(t[0]['crosses'] / 2.2e-20 - 1)
        < 0.05 and abs(t[1]['crosses'] / 5.6e-22 - 1) < 0.05 and abs(t[0]['leaves'] / 1.7e-19 - 1) < 0.05
        and abs(t[1]['leaves'] / 5e-21 - 1) < 0.05)
    add('p33 the hole spans 1.3e-8; 2.0e-11 of the depth\'s reach and 3e8 to 1e9 of a wall\'s', abs(t[0]['r_l']
        / 1.26e-8 - 1) < 0.01 and abs(t[1]['r_l'] / 2.03e-11 - 1) < 0.01 and 2.6e8 < min(t[0]['r_a'][0], t[1]['r_a'][0])
        and max(t[0]['r_a'][1], t[1]['r_a'][1]) < 1.1e9)
    tr = allowed((0, 1, 4))
    add('p34 a round trip into the depth may use 11 of the 36: 8 sizes, time x outward, time x depth, outward x depth',
        len(tr) == 11 and {p for p in tr if p[0] != p[1]} == {(0, 1), (0, 4), (1, 4)})
    add('p35 not round, walls still mirrored: 18; 18 stay nought', len(allowed((0, 1, 2, 3, 4))) == 18)
    b = blocks_count()
    add('p36 of the 22 ways to cut 8 directions, 2 leave 11 open', (len(b), b.count(11)) == (22, 2)
        and round(100 * (1 - (20 / 22) ** 5)) == 38)
    hits, of = labels([len(o) for o in orbits(HERE)], (25, 10, 1))
    add('p37 25, 10, 1 from the twelve kinds with any three reasons: 4 in 1,000', of == 531441
        and round(1000 * hits / of) == 4)
    z = sizes_here()
    add('p38 our place: 1.4e-9, 2.0e-8, 3e-6; dragging 7e-16; lean 2e-26; 4e-22', abs(z['pace_earth'] / 1.39e-9 - 1) <
        0.01 and abs(z['pace_sun'] / 1.97e-8 - 1) < 0.01 and abs(z['pace_galaxy'] / 3.1e-6 - 1) < 0.02
        and abs(z['drag'] / 7.1e-16 - 1) < 0.02 and abs(z['lean'][0] / 2.4e-26 - 1) < 0.02
        and abs(z['lean'][1] / 3.9e-22 - 1) < 0.02)
    rows, js = table(), data()
    add('p39 the table: 36 rows, 12 regions, all columns filled; the twelve columns differ from one another',
        len(rows) == 37 and all(len(r) == len(rows[0]) and all(r) for r in rows)
        and len({tuple(r[rows[0].index(c)] for r in rows[1:]) for c in rows[0] if c.startswith('region ')}) == 12
        and [sum('~' in r[rows[0].index('region ' + k)] for r in rows[1:]) for k in ('00', '+0', '-0', '-3')]
        == [0, 0, 7, 7])
    add('p40 the data: 36 parts, 12 regions of 36 cells, 81 in all, 7 moments', (len(js['parts']), len(js['regions']),
        sum(r['how_many'] for r in js['regions'].values()), len(js['trip'])) == (36, 12, 81, 7)
        and all(len(r['cells']) == 36 for r in js['regions'].values()))
    return ok


# ---- table and data -------------------------------------------------------------------------------------------------
SIDE = {-1: 'far side', 0: 'on our plane', 1: 'this side'}
REPR = [(s,) + tuple(int(n < k) for n in range(3)) for s in (0, 1, -1) for k in range(4)]


def region_name(r):
    k = sum(map(abs, r[1:]))
    held = ([] if r[0] else ['our plane']) + (['%d wall%s' % (3 - k, 's' if k != 2 else '')] if k < 3 else [])
    return (' and '.join(held) if held else 'nothing') + (', %s' % SIDE[r[0]] if r[0] else '')


region_key = lambda r: {0: '0', 1: '+', -1: '-'}[r[0]] + str(sum(map(abs, r[1:])))


def cell(p, r):
    """One part in one kind of region.  Sizes: who pushes (P our plane, W walls).  The rest: nought, how many mirrors
    keep it there; * a thing let go here lights it; ~ read turned on the far side."""
    if p[0] == p[1]:
        a, b = pushes(p[0], r)
        c = 'on;' + ('P' * a + ('W%d' % b if b else '') or 'no push')
    else:
        c = '0;m%d' % guards(p, r)
    return c + ('*' if p in lit(r) else '') + ('~' if r[0] < 0 and (p[0] == D) != (p[1] == D) else '') + (
        '-' if r[0] < 0 and p[0] == p[1] and p[0] != D else '')


def on_trip(p):
    t = trip()
    two = lambda k: '%.0e; %.0e' % (t[0][k], t[1][k])
    held = {(0, 0): 'of order 1 at the hole', (1, 1): 'of order 1', (2, 2): 'of order 1', (3, 3): 'of order 1',
            (4, 4): 'of order 1', (1, 4): 'lean 0.24 to 0.50; 0.02 one radius off (shape only)'}
    w = {(0, 1): two('crosses') + ' on our plane, inward', (0, 4): two('crosses') + ' in the hole'}
    lv = {(0, 1): two('leaves') + " on n's plane, outward", (0, 4): two('leaves') + ' in the hole'}
    flip = 'turns its sign' if p in turned(PAIRS, {T, D}) else 'keeps its sign'
    return [held.get(p, 'as at rest'), w.get(p, 'as held'),
            flip + (', 1 if all goes at one stroke' if p == (0, 4) else ''),
            lv.get(p, 'as held')]


def table():
    head = ['no', 'part', 'kind', 'name', 'what it does', 'at our place, at rest', 'data', 'law', 'mirrors here',
            'switched on by'] + ['region ' + region_key(r) for r in REPR] + ['ruler: ' + r for r in RULERS] + [
            'trip (ours 1 is outward): held', 'trip: write', 'trip: flip', 'trip: leaving']
    rows = [head]
    for n, p in enumerate(PAIRS, 1):
        k = kind(p)
        nm, does, here, dat, by = KINDS[k]
        m = 'none: it is a size' if p[0] == p[1] else 'two: %s, %s' % tuple(
            "time's turn" if i == 0 else DIRS[i] + "'s mirror" for i in p)
        if p[0] == p[1]:
            law = 'a rule for the start' if p[0] == 0 else 'waves move it, all but one common size'
        else:
            law = tied(p)
        carry = []
        for r in RULERS:
            parts, how, _ = carries(r)
            out = how if p in parts else '-'
            if p == (D, D) and how == 'step':
                out = 'step at walls only'
            carry.append(out)
        rows.append([str(n), DIRS[p[0]] + ' x ' + DIRS[p[1]], k, nm, does, here, dat, law, m, by] + [cell(p, r) for r in
                    REPR] + carry + on_trip(p))
    return rows


def data():
    t = trip()
    parts = []
    for n, p in enumerate(PAIRS, 1):
        nm, does, here, dat, by = KINDS[kind(p)]
        parts.append(dict(no=n, row=p[0], col=p[1], name=DIRS[p[0]] + ' x ' + DIRS[p[1]], kind=kind(p), title=nm,
                          does=does, here=here, data=dat, on_by=by, size=p[0] == p[1],
                          group='ours' if p[1] < 4 else 'outside' if p[0] > 3 else 'mixed'))
    regions = {}
    for r in REPR:
        ins, btw, shut = split(r)
        regions[region_key(r)] = dict(
            held_by=region_name(r), how_many=sum(alike_under_swaps(q) == alike_under_swaps(r) for q in REGIONS),
            open_directions=4 + sum(map(abs, r)), inside=ins, passages=btw, shut=shut, let_go_lights=len(lit(r)),
            cells=[dict(on=p[0] == p[1], pushed_by=dict(plane=pushes(p[0], r)[0], walls=pushes(p[0], r)[1]) if p[0] ==
                        p[1] else None, mirrors=guards(p, r), let_go=p in lit(r),
                        turned=r[0] < 0 and (p[0] == D) != (p[1] == D),
                        falls_along=[DIRS[4 + n] for n, s in enumerate(r) if s] if p[0] == p[1] else None)
                   for p in PAIRS])
    name = lambda ps: [DIRS[i] + ' x ' + DIRS[j] for i, j in ps]
    sizes = name([(i, i) for i in range(8)])
    two = lambda k: [float('%.2g' % x[k]) for x in t]
    moment = lambda m, where, on, note: dict(moment=m, where=where, on=on, note=note)
    tripd = [
        moment('at rest', 'our plane', {}, 'eight sizes, 28 nought'),
        moment('opened and held', 'our plane, half the gap (0.6 to 1.0 radii), theirs',
               {'ours 1 x depth': dict(at_hole=[0.24, 0.5], one_radius_off=0.02,
                what='shape only: both planes lean in')},
               'sizes change by order 1 at the hole; ours 1 is outward'),
        moment('the write, on our plane', 'our plane', {'time x ours 1': dict(at_hole=two('crosses'),
               what='law: inward')}, 'net of the glow'),
        moment('the write, in the hole', 'the depth, this side', {'time x depth': dict(at_hole=two('crosses'),
               one_radius_off='a quarter', what='law: energy goes over')}, 'the same amount as on our plane'),
        moment('the flip', 'halfway', {'time x depth': dict(at_hole=1, one_radius_off='a quarter', what=
               'gravity\'s own, if all goes at one stroke; none in the law')}, '12 parts turn their sign, 24 keep it'),
        moment('the leaving', 'the depth, then n\'s plane', {'time x depth': dict(at_hole=two('leaves'), one_radius_off=
               'a quarter', what='law'), 'time x ours 1': dict(at_hole=two('leaves'),
               what='law: outward, on n\'s plane')},
               'pairs: smallest, largest l'),
        moment('closed', 'both planes', {}, 'eight sizes, 28 nought'),
    ]
    return dict(
        about="Gravity's 36 parts in eight directions, items 864 and 865. Square: row and col 0 to 7, row <= col.",
        directions=list(DIRS), parts=parts, regions=regions,
        region_keys='0 on our plane, + this side, - far side; then how many walls the place is off (walls 1 to k)',
        depth=[dict(at=s, size=float('%.4g' % math.exp(-2 * s)), what=w) for s, w in ((0, 'our place'), (0.35,
               'half: d(n) by depth'), (1.15, 'a tenth'), (4, 'the slider\'s end'))],
        rulers={r: dict(parts=name(carries(r)[0]), carried_as=carries(r)[1], how=carries(r)[2]) for r in RULERS},
        five=FIVE, trip=tripd, trip_may_use=name(allowed((0, 1, 4))),
        by_reason=dict(gravity=dict(shut_for_good=0, real_and_empty_at_rest=28, on_at_rest=8,
                                    only_marks='any one row of 8'),
                       table=dict(shut_for_good=25, real_and_empty=10, drawn_elsewhere=1)), sizes=sizes)


def write():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(here + '/../PARTS-864.tsv', 'w', encoding='utf-8') as f:
        f.write('\n'.join('\t'.join(r) for r in table()) + '\n')
    with open(here + '/data/parts_864.json', 'w', encoding='utf-8') as f:
        json.dump(data(), f, ensure_ascii=False, separators=(',', ':'))
        f.write('\n')


def report():
    for b, w in ((HERE, 'here'), (MAP, 'map'), (LINE, 'line'), (ALL, 'all')):
        print('kinds,', w, len(orbits(b)))
    print('free', free_waves(), 'pace', pace_terms())
    for r in REPR:
        print(region_key(r), region_name(r), split(r), 'lit', len(lit(r)), 'guards', [
            [guards(p, r) for p in PAIRS].count(x) for x in (2, 1, 0)])
    print('trip', trip())
    print('here', sizes_here())
    print('labels', labels([len(o) for o in orbits(HERE)], (25, 10, 1)), 'cuts', sorted(blocks_count()))
    print('between, turned and like', between(-1), between(1), '| still field, turned and like', still_field(-1),
          still_field(1))
    print('push of a wall over ours', [[round(READ['l'][n] / a / 1e16, 2) for a in READ['a'][n]] for n in (0, 1)], 'e16')


MUTANTS = [
    ("light = 0.31", "light = 0.2"),
    ("[(0,), OURS, (4,), W]\nMAP", "[(0,), OURS, OUT]\nMAP"),
    ("LINE = [(0,), (1,), (2, 3)", "LINE = [(0,), (1, 2, 3)"),
    ("(k[j] if b == i else 0) for i, j in parts]", "0 for i, j in parts]"),
    ("- k2 * h[i][j] - k[i] * k[j] * tr", "- k2 * h[i][j]"),
    ("if i != along]\n    return [(i, j)", "if i]\n    return [(i, j)"),
    ("held = lambda i: i < 4 or (reg", "held = lambda i: i < 4 and (reg"),
    ("6 * hess[i] + ETA", "7 * hess[i] + ETA"),
    ("int(reg[0] == 0 and i != D)", "int(reg[0] == 0)"),
    ("omega(x[4:], l, a) ** -2", "omega(x[4:], l, a) ** -1"),
    ("- G[a][c][d] * G[d][b][a]", "+ G[a][c][d] * G[d][b][a]"),
    ("0.5 * math.log(-shape", "-0.5 * math.log(-shape"),
    ("go = {T} |", "go = set() |"),
    ("n[(i in shut) + (j in shut)] += 1", "n[(i in shut) and (j in shut)] += 1"),
    ("return 120 / whole", "return 60 / whole"),
    ("whole *= 1 / a + 1 / b", "whole *= 2 / a"),
    ("F[j][m] * ETA[m] for m in range(8)) -", "F[j][m] * ETA[m] * (1 + F[0][1]) for m in range(8)) -"),
    ("(D0 / 2) * f * (1 - sign), rho * f * (1 + sign)", "(D0 / 2) * f * (1 + sign), rho * f * (1 - sign)"),
    ("if sign > 0:\n        return -0.5", "if sign < 0:\n        return -0.5"),
    ("% 2]\n\n\ndef between", "]\n\n\ndef between"),
    ("net=0.235", "net=0.47"),
    ("r=(8.4e-18, 2.15e-16)", "r=(1.7e-17, 4.3e-16)"),
    ("p[0] in mix and p[1] in mix)]", "p[0] in mix or p[1] in mix)]"),
    ("sum(b * (b + 1) // 2 for b in c)", "sum(b * (b - 1) // 2 for b in c)"),
    ("for k in ((x + s, y), (x, y + s), (x, y)):", "for k in ((x + s, y), (x, y + s)):"),
    ("+ ('~' if r[0] < 0", "+ ('~' if r[0] > 9"),
    ("l / 3 for l in", "l for l in"),
]


def mutants():
    src = open(__file__, encoding='utf-8').read()
    head = src[: src.index('\nMUTANTS = [')]
    caught = 0
    for i, (a, b) in enumerate(MUTANTS, 1):
        assert head.count(a) == 1, (head.count(a), a)
        ns = {'__name__': 'broken', '__file__': __file__}
        try:
            exec(compile(head.replace(a, b, 1), 'broken', 'exec'), ns)
            why = [n.split()[0] for n, v in ns['checks']() if not v]
        except Exception as e:
            why = ['stops: ' + type(e).__name__]
        caught += bool(why)
        print('mutant %2d %s: %s  %s' % (i, 'caught' if why else 'MISSED', b.split('\n')[0][:60], ' '.join(why)))
    print(caught, 'of', len(MUTANTS), 'caught')
    return caught == len(MUTANTS)


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        res = checks()
        for n, v in res:
            print('ok  ' if v else 'FAIL', n)
        print(sum(v for _, v in res), 'of', len(res))
        sys.exit(not all(v for _, v in res))
    if '--mutants' in sys.argv:
        sys.exit(not mutants())
    if '--write' in sys.argv:
        write()
    else:
        report()
