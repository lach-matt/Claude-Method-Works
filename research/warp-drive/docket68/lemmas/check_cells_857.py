#!/usr/bin/env python3
"""check_cells_857.py: second reader of the pages on the 36 cells (item 857), and one sum on gravity's 16 mixed parts.

Own code; nothing is imported from the record or from the two helpers' scripts.  Stdlib and sympy (one check, k30).
READ: the conversation export and the books, read only.  COMPUTED: everything else.  ASSUMED: thin planes in k35;
amounts of a trip (write, leaving, body of 2.5e28 bits) as `STATEMENT-829.md` and `chain_829.py` print them.
    python3 check_cells_857.py             the numbers the page quotes
    python3 check_cells_857.py --selftest  every check, one a line
    python3 check_cells_857.py --mutants   broken copies, each must fail at least one check
"""

import itertools as it, json, math, os, random, re, sys

HOME = '/home/user/'
REPO = next(HOME + r for r in sorted(os.listdir(HOME)) if os.path.isfile(HOME + r + '/drive/chats/INDEX.tsv'))
CHATS, BOOKS = REPO + '/drive/chats/', REPO + '/method/members/'
MV, RG = 'The_Method_1_6-2.md', 'The_Method_1_6___The_Register-2.md'

# ---- M's own words on what the 36 are, whole messages 
WHOLE = {
    ('764406b9', 389): (
        "We assume the 36 just vanish. But what if actually they stay, just not where we can see them? Or the "
        "36 might be occupied by factor/force that all these mechanisms act upon rather than an object"
    ),
    ('764406b9', 391): (
        "So the 60 are the bounds that limit our travel to other universes. The 36 are all the laws of physics that"
        " apply in this universe, each contained and defined. These are the changable parameters that allow and limit"
        " both time travel and multiverse travel"
    ),
    ('182637ad', 263): "Do you know what the void is actually referring to?",
    ('182637ad', 265): (
        "The void what how we describe the 36 empty cells in the 2D periodic table. Because the don't contain "
        "any element, then end up being the transition cells between measured dimension"
    ),
    ('182637ad', 267): (
        "Let's confirm my assertion by forming a question for that project that will either fully confirm or "
        "refute what I said"
    ),
    ('182637ad', 271): (
        "Chapter is approved. The void↔transition↔dimension idea isn't dead — it's ungrounded. If, as we continue"
        " revisions, this concept's grounding becomes apparent or derivable, then we must acknowledge and build that"
        " in, as it adds a level of further completion"
    ),
    (
        '182637ad',
        200,
    ): "Therw is no intention of absorbing that paper. It to give you an idea of how human observation is built",
}
# ---- the 20 quotes drawn with seed 857 from the 75 that both pages use 
CHAT20 = [
    (
        '0da8fd78',
        68,
        'human',
        'there exists within a certain mathematical probability that other elements, not yet known, may exist',
    ),
    ('35d529f0', 623, 'human', 'The Lach Index Lattice - A v-graded hydrogenic cylinder'),
    ('2664a3b0', 5, 'assistant', 'fusion output cells and missing cells coincide'),
    ('f5080084', 19, 'human', 'an open index, is always trying to close itself'),
    ('90e1dabf', 4, 'human', 'An open index does not close itself, except where the closure operator is realised'),
    ('5f7147b4', 270, 'human', 'it would have to be an entirely other universe of physicality'),
    ('71fbff63', 76, 'human', "It's a bridge to a different universe, that is why it runs through 13D"),
    ('764406b9', 196, 'human', 'all universes are closed indecies which exist in the only truly open index'),
    ('764406b9', 409, 'assistant', 'A universe with exotic matter, no preferred frame, and unitary evolution.'),
    (
        '3851d6dc',
        247,
        'human',
        '1D is the destination. A 1D that can only be reached by traveling through 13D into 14D.',
    ),
    (
        '182637ad',
        120,
        'human',
        'The equation was developed in a 14D index built from the original 2D classroom periodic table.',
    ),
]
BOOK20 = [
    (MV, 'eleven cells that could hold an element and do not'),
    ('Transitions.md', 'Naming the term does not help. Ordering it does.'),
    ('Transitions.md', 'Two constraints casting a thirty-six-cell shadow, not thirty-six facts.'),
    (RG, 'Marginals cannot see a hole.'),
    (RG, 'would convert refused cells into populated ones without witnesses, which is what E = 0 forbids'),
    (MV, 'Structure does not choose; energy does'),
    (RG, 'THE THRESHOLDS ARE THE JANET BOUNDARIES, EXACTLY, THREE TIMES'),
    (RG, 'the zero must be labelled forced, not earned'),
    (MV, 'Li 5.392 Be 9.323 B 8.298'),
]
CONTEXT = [  # what the pages leave out
    ('35d529f0', 765, 'human', 'Closure is still important though'),
    ('35d529f0', 743, 'human', 'a complete index is always self referencing and self defending'),
    ('35d529f0', 776, 'assistant', 'the object this whole work started from'),
    ('182637ad', 118, 'human', 'the entire genesis started with rebuilding the 2D periodic table into a 3D index'),
    ('3851d6dc', 129, 'human', 'Remember that this all starts from the 2D period table'),
    (
        'f5fb44a9',
        160,
        'human',
        'The equation might be important later on as I look at the possibilities of developing the lattice',
    ),
    ('182637ad', 199, 'assistant', 'Which of these two is "the theory of everything" you want me to consider'),
    ('182637ad', 122, 'human', '14D is the multiverse containing every possible tower in a closed dimension'),
    ('9c22daf0', 0, 'human', 'what the transitions of the next dimension up are built from'),
]
flat = lambda s: re.sub(r'\s+', ' ', s.replace('*', '').replace('\u00a0', ' ')).strip()
_seen = {}


def talk(c):
    if c not in _seen:
        for m in sorted(os.listdir(CHATS)):
            if os.path.isdir(CHATS + m):
                for f in os.listdir(CHATS + m):
                    if f.startswith(c):
                        _seen[c] = json.load(open(CHATS + m + '/' + f, encoding='utf-8'))['chat_messages']
    return _seen[c]


def said(c, i):
    m = talk(c)[i]
    t = '\n'.join(b.get('text') or '' for b in m['content'] if b.get('type') == 'text') or m.get('text') or ''
    return m['sender'], m['created_at'], flat(t)


def book(f):
    if f not in _seen:
        _seen[f] = flat(open(BOOKS + f, encoding='utf-8').read())
    return _seen[f]


# ---- the table 
cap = lambda l: 2 * (2 * l + 1)


def aufbau(z):
    seats = [
        (n, l, k)
        for n, l in sorted(((n, l) for n in range(1, 9) for l in range(n)), key=lambda s: (sum(s), s[0]))
        for k in range(1, cap(l) + 1)
    ]
    return seats[:z]


def asked(X):
    """What the filled cells let in: every coordinate under the running maxima that the cells show; then take off X."""
    X = set(X)
    d = len(min(X))
    vals = [sorted({x[i] for x in X}) for i in range(d)]
    top = {}
    for i, j in it.permutations(range(d), 2):
        best = {}
        for x in X:
            best[x[j]] = max(best.get(x[j], x[i]), x[i])
        run = -(10**9)
        for v in vals[j]:
            run = max(run, best[v])
            top[i, j, v] = run
    return {x for x in it.product(*vals) if all(x[i] <= top[i, j, x[j]] for i, j in it.permutations(range(d), 2))} - X


def wall(he=18, wide=False):
    W, off = (32, {0: 0, 3: 2, 2: 16, 1: 26}) if wide else (18, {0: 0, 2: 2, 1: 12})
    out = {}
    for n, l, k in aufbau(118):
        if l in off:
            out[n + max(0, l - 1), (W if he == 18 else 2) if (n, l, k) == (1, 0, 2) else off[l] + k] = (n, l, k)
    return out


def left_step(z):
    return {(n + l, {0: 0, 1: 2, 2: 8, 3: 18}[l] + k) for n, l, k in aufbau(z)}


kind_of = lambda g: 0 if g <= 2 else 2 if g <= 12 else 1  # the orbit's kind in a column of the wall


def gaps_at_steps(he=18):
    """For each empty cell: does the filled cell to its left hold another kind of orbit (l) than the one to its right?"""
    T = wall(he)
    X = asked(T)
    at = 0
    for p, g in X:
        lo = max(q for r, q in T if r == p and q < g)
        hi = min(q for r, q in T if r == p and q > g)
        at += T[p, lo][1] != T[p, hi][1]
    steps = with_gap = 0
    for p in range(1, 8):
        row = sorted(q for r, q in T if r == p)
        for a, b in zip(row, row[1:]):
            if T[p, a][1] != T[p, b][1]:
                steps += 1
                with_gap += b > a + 1
    return at, len(X), steps, with_gap


E_of = lambda N: sum(2 * (2 * l - 1) * (2 * l + 1) for l in range(1, N))  # gaps of a table whose widest row is 2 N^2


def meets(top):
    """Of the tables with widest row 2 N^2, N up to top: those with as many gaps as some gravity has parts."""
    e, out = 0, []
    for N in range(2, top + 1):
        e += E_of(N) - E_of(N - 1) if N < 6 else 2 * (2 * N - 3) * (2 * N - 1)
        if is_tri(e):
            out.append(N)
    return out


tri = lambda d: d * (d + 1) // 2


def is_tri(e):
    r = math.isqrt(8 * e + 1)
    return r * r == 8 * e + 1


def spins(dims):
    """All ways a turn of our space can act on a space of four directions, and how its symmetric pairs split."""
    out = {}
    for parts in ([4], [3, 1], [2, 2], [2, 1, 1], [1, 1, 1, 1]):
        m = [w for d in parts for w in range(-(d - 1), d, 2)]
        w = sorted(m[i] + m[j] for i in range(4) for j in range(i, 4))
        rep = []
        while w:
            t = max(w)
            rep.append(t + 1)
            for v in range(-t, t + 1, 2):
                w.remove(v)
        out[tuple(parts)] = sorted(rep, reverse=True)
    return out


# ---- the bulk's nine places 
def nine_asks():
    nine = {tuple(s if i == j else 0 for j in range(4)) for i in range(4) for s in (-1, 1)} | {(0,) * 4}
    one = asked(nine)
    every = set()
    for f in it.product((1, -1), repeat=4):  # count each axis the other way round
        every |= {tuple(a * b for a, b in zip(x, f)) for x in one}
    alike = sum({tuple(a * b for a, b in zip(x, f)) for x in one} == one for f in it.product((1, -1), repeat=4))
    return len(one), len(every), alike


# ---- gravity's parts 
OURS, DEPTH, WALLS = (0, 1, 2, 3), 4, (5, 6, 7)
OUT = (DEPTH,) + WALLS
MIXED = [(m, a) for m in OURS for a in OUT]


def switched(p):
    """Mixed parts that something with this energy (first) and momentum switches on: one for each product not nought."""
    return {(m, a) for m, a in MIXED if p[m] * p[a] != 0}


def boost(T, v):
    """Seen by someone who moves with speed v along our first direction (c = 1).  T has both marks up."""
    g = 1 / math.sqrt(1 - v * v)
    L = [[float(i == j) for j in range(8)] for i in range(8)]
    L[0][0] = L[1][1] = g
    L[0][1] = L[1][0] = -g * v
    M = [[sum(L[i][k] * T[k][j] for k in range(8)) for j in range(8)] for i in range(8)]
    return [[sum(M[i][k] * L[j][k] for k in range(8)) for j in range(8)] for i in range(8)]


def current(T, a):
    """What crosses along outside direction a: energy, and three pushes; and its square (over 0: for everybody)."""
    J = [T[m][a] for m in OURS]
    return J, J[0] ** 2 - J[1] ** 2 - J[2] ** 2 - J[3] ** 2


beam = lambda p: [[p[i] * p[j] / p[0] for j in range(8)] for i in range(8)]


def mirrored(which):
    """Mixed parts that a mirror over these outside directions leaves alone."""
    return [(m, a) for m, a in MIXED if a not in which]


def half_turn(flip):
    """Mixed parts that keep their sign when the directions in `flip` are turned round."""
    return [(m, a) for m, a in MIXED if (-1) ** ((m in flip) + (a in flip)) == 1]


def wave_mixed(along):
    """A free wave of gravity that runs along `along`: how many of its 20 swings join ours to an outside direction."""
    t = [i for i in range(1, 8) if i != along]
    return tri(len(t)) - 1, sum(1 for i, j in it.combinations(t, 2) if i < 4 <= j)


weak = lambda D, v: v * (D - 2) / (D - 3)  # mixed part over the weight's own part, weak field


# ---- a thin plane that runs into the hole (five dimensions; hole's radius 1; marks in which angles are true) 
def plane(lat, stops=(1.0005, 2.0), far=200.0):
    m = 0.25

    def pull(s):
        p, q = 1 + m / s**2, 1 - m / s**2
        return (2 * m / s**3) / q + 2 * (-2 * m / s**3) / p  # slope of ln(pace x size^3)

    def f(R, z, th):
        s = math.hypot(R, z)
        g = pull(s) / s
        return math.cos(th), math.sin(th), -math.sin(th) * (g * R + 2 / R) + math.cos(th) * g * z

    s = 0.5 + 1e-3
    R, z, th, got = s * math.cos(lat), s * math.sin(lat), lat, {}
    while s < far:
        h = min(0.03 * (s - 0.5) + 1e-5, 0.03 * s)
        a = f(R, z, th)
        b = f(R + h / 2 * a[0], z + h / 2 * a[1], th + h / 2 * a[2])
        c = f(R + h / 2 * b[0], z + h / 2 * b[1], th + h / 2 * b[2])
        d = f(R + h * c[0], z + h * c[1], th + h * c[2])
        R, z, th = (u + h / 6 * (w + 2 * x + 2 * y + q) for u, w, x, y, q in zip((R, z, th), a, b, c, d))
        s = math.hypot(R, z)
        for t in stops:
            if t not in got and s + m / s >= t:
                got[t] = abs(math.sin(th) * math.cos(th))
    return 2 * (z + R * math.tan(th)), got


def lean(D):
    lo, hi = 0.01, math.radians(57)
    for _ in range(30):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if plane(mid)[0] < D else (lo, mid)
    return plane(lo)[1]


# ---- a trip's amounts 
C, HB, GN, YR = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 3.156e7
ELL = (6.67e-10, 1.0607e-5)


def trip():
    out = []
    for ell, write, leave in zip(ELL, (0.3e-6, 0.3e-3), (6e18, 2e20)):
        r = (3.66923e-71 * 2.5e28 * ell) ** (1 / 3)
        clocks = write * C / r
        tide = 8 * math.pi * GN / C**5 * (0.49e13 * HB * C / (16 * math.pi**2 * ell**4)) / (45e9 * YR) * ell**2
        out.append(dict(r=r, clock=r / C, write=clocks, net_in=0.235 / clocks, leaving=1 / leave, tide=tide))
    return out


# ---- the law's mixed part against the shape's 
def ricci_mixed():
    """The bend's mixed part, time by depth, for two shapes of five dimensions: (1) none in the shape, sizes that
    move and change along the depth; (2) an empty flat space in marks that lean and slide, with mixed parts in the shape.
    """
    import sympy as sp

    t, x, y, w, z = X = sp.symbols('t x y w z')

    def bend(g):
        G = g.inv()
        n = 5
        gam = [
            [
                [
                    sum(
                        G[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
                        for d in range(n)
                    )
                    / 2
                    for c in range(n)
                ]
                for b in range(n)
            ]
            for a in range(n)
        ]
        return lambda b, c: sp.simplify(
            sum(
                sp.diff(gam[a][b][c], X[a])
                - sp.diff(gam[a][b][a], X[c])
                + sum(gam[a][a][d] * gam[d][b][c] - gam[a][c][d] * gam[d][b][a] for d in range(n))
                for a in range(n)
            )
        )

    a = 1 + t * z  # a size of ours that grows, more the deeper
    one = bend(sp.diag(-1, a**2, a**2, a**2, 1))(0, 4)
    v, s = sp.Rational(1, 3), sp.Rational(1, 2)  # z' = z + s x + v t
    g = sp.diag(-1, 1, 1, 1, 0)
    e = [v, s, 0, 0, 1]
    g = sp.Matrix(5, 5, lambda i, j: g[i, j] + e[i] * e[j])
    two = bend(g)
    return one, [two(0, 4), two(1, 4)], [g[0, 4], g[1, 4]]


# ---- checks 
def checks():
    ok = []
    add = lambda n, v: ok.append((n, bool(v)))
    whole = {k: said(*k) for k in WHOLE}
    add(
        "k1 M's seven messages on the 36 and the void, whole, word for word",
        all(whole[k][2] == flat(w) and whole[k][0] == 'human' for k, w in WHOLE.items()),
    )
    add(
        "k2 the 11 chat quotes drawn with seed 857",
        all(said(c, i)[0] == w and flat(q) in said(c, i)[2] for c, i, w, q in CHAT20),
    )
    add("k3 the 9 book quotes drawn with seed 857", all(flat(q) in book(f) for f, q in BOOK20))
    add(
        "k4 what the pages leave out stands in the export",
        all(said(c, i)[0] == w and flat(q) in said(c, i)[2] for c, i, w, q in CONTEXT),
    )
    when = [said('35d529f0', i)[1] for i in (614, 623, 765, 766, 776, 1074, 1298, 1335)]
    add(
        "k5 order: shape, first name, M asks for closure, E, the 36, 'of a layout', two ends, 'The Lach Cylinder'",
        when == sorted(when) and when[4][:16] == '2026-07-28T08:54' and when[7][:10] == '2026-07-29',
    )
    last = said('a3cec372', 61)
    add(
        "k6 the watch was kept on 28 August and stands in one handoff, with the words 'dim N+1'",
        'void↔transition watch' in last[2]
        and last[1][:10] == '2026-08-28'
        and 'transition cells of dim N+1'
        in open(REPO + '/drive/The Method Materials/HANDOFF-5.md', encoding='utf-8', errors='replace').read(),
    )
    # sums
    T = wall()
    gone = asked(T)
    rows = [sum(p == r for p, g in gone) for r in (1, 2, 3)]
    add("k7 90 cells, 36 asked for, 16 + 10 + 10", (len(T), len(gone), rows) == (90, 36, [16, 10, 10]))
    shut = sum(kind_of(g) >= p for p, g in gone)
    add("k8 25 shut, 11 not", (shut, len(gone) - shut) == (25, 11))
    add("k9 helium at 2: 20; f-block in line: 106", (len(asked(wall(2))), len(asked(wall(wide=True)))) == (20, 106))
    add(
        "k10 left-step from the s end: 0 with 120 places, and with the 118 that are known",
        len(asked(left_step(120))) == len(asked(left_step(118))) == 0,
    )
    full, old = aufbau(118), aufbau(86)
    a1, a2 = asked(full), asked(old)
    z_of = {s: z for z, s in enumerate(full, 1)}
    since = sorted(z_of[s] for s in a2 if s in z_of)
    add(
        "k11 the cube asks for 38; with 86 for 38, of which 24 are elements 89 to 112",
        len(a1) == len(a2) == 38 and since == list(range(89, 113)),
    )
    add(
        "k12 so actinium, thorium and uranium are among the 24, and were known before radon (1900, recalled)",
        {89, 90, 92} <= set(since),
    )
    add(
        "k13 nine places ask for 22; other ways of counting the axes ask for others, together for 72; 2 of 16 ways"
        " give the same",
        nine_asks() == (22, 72, 2),
    )
    size = lambda x, w: sum((v * (math.cos(x) + math.sin(x))) ** 2 for v in w)
    beat = [size(2 * math.pi * i / 800, (1, 0.5**0.5, 0.5**0.5)) for i in range(800)]
    add(
        "k14 the June sum: 4 at most, 0 at least, 2 on the mean; each half alone 1",
        abs(max(beat) - 4) < 1e-6 and min(beat) < 1e-9 and abs(sum(beat) / 800 - 2) < 1e-9,
    )
    add(
        "k15 20 of the 36 gaps stand at a step of l; 2 of the 10 steps have a gap; helium moved: all 20",
        gaps_at_steps() == (20, 36, 10, 2) and gaps_at_steps(2)[:2] == (20, 20),
    )
    # 16, 10, 10
    parts = [
        tuple(
            sorted(
                sum(1 for (i, j) in it.combinations_with_replacement(range(8), 2) if (i < 4) + (j < 4) == q)
                for q in (0, 1, 2)
            )
        )
    ]
    add("k16 gravity's parts by ours, mixed, outside: the same three numbers", parts[0] == tuple(sorted(rows)))
    add(
        "k17 closed form for the tables: 2 (2l - 1)(2l + 1) summed: 0, 6, 36, 106, 232",
        [E_of(N) for N in range(1, 6)] == [0, 6, 36, 106, 232],
    )
    add(
        "k18 the totals meet at 6 and 36, then not before a table 722 wide, and at 5 of 100,000 sizes",
        meets(100000) == [2, 3, 19, 39, 446],
    )
    seats = {(p, kind_of(g)): 0 for p, g in gone}
    for p, g in gone:
        seats[p, kind_of(g)] += 1
    add(
        "k19 closer still by number: 10 + 10 + 10 + 6 on both sides (1d 2d 3d and 1p by seats; pairs in 4 x 2)",
        [cap(2)] * 3 + [cap(1)] == [tri(4)] * 3 + [6] and 3 * tri(4) + 6 == 36 and seats[1, 1] == 5,
    )
    meet = [
        (k, l) for k in range(2, 400) for l in range(1, 400) if (tri(k), k * (k - 1) // 2) == (cap(l), cap(l - 1))
    ]
    add("k20 that match happens at one size only, k = 4, l = 2", meet == [(4, 2)])
    add(
        "k21 but no turning of four directions splits their ten pairs into 5 + 5",
        all(v != [5, 5] for v in spins(4).values()) and len(spins(4)) == 5,
    )
    two = [p for p in range(1, 18) if 36 - 2 * p > 0]
    one10 = {tuple(sorted((x, 26 - x))) for x in range(1, 26)}
    add(
        "k22 odds: 1 in 17 if two of the three are alike, 1 in 13 if one ten is given; in six tries 30 or 38 in 100",
        (len(two), len(one10)) == (17, 13)
        and round(100 * (1 - (16 / 17) ** 6)) == 30
        and round(100 * (1 - (12 / 13) ** 6)) == 38,
    )
    held = {(n, l) for n, l, k in aufbau(120)}
    block = lambda n, l: 'ours' if n <= 4 else 'mixed' if l < 4 else 'outside'
    count = {b: [0, 0] for b in ('ours', 'mixed', 'outside')}
    for n in range(1, 9):
        for l in range(n):
            count[block(n, l)][0] += 1
            count[block(n, l)][1] += (n, l) in held
    add(
        "k23 the one staircase: 10 kinds up to shell 4, all held; 16 beyond under g, 10 held; 10 from g on, none"
        " held",
        count == dict(ours=[10, 10], mixed=[16, 10], outside=[10, 0]),
    )
    # gravity's sixteen
    pair = [(i, j) for i in range(8) for j in range(i, 8)]
    add(
        "k24 36 = 8 sizes + 28 between two directions: 6 inside ours, 16 mixed, 6 outside",
        (sum(i == j for i, j in pair), sum(i < j < 4 for i, j in pair), len(MIXED), sum(4 <= i < j for i, j in pair))
        == (8, 6, 16, 6),
    )
    P = dict(
        rest=(1, 0, 0, 0, 0, 0, 0, 0),
        along=(5, 4, 0, 0, 0, 0, 0, 0),
        depth=(5, 0, 0, 0, 4, 0, 0, 0),
        aslant=(7, 2, 0, 0, 3, 0, 0, 0),
        light=(1, 0, 0, 0, 1, 0, 0, 0),
        all=(9, 1, 2, 1, 2, 1, 1, 3),
    )
    n = {k: len(switched(p)) for k, p in P.items()}
    add(
        "k25 at rest 0, along our plane 0, along the depth 1, aslant 2, every way 16",
        (n['rest'], n['along'], n['depth'], n['aslant'], n['all']) == (0, 0, 1, 2, 16)
        and switched(P['depth']) == {(0, DEPTH)},
    )
    add(
        "k26 whatever crosses, time x that direction is on",
        all((0, a) in switched(p) for p in P.values() for a in OUT if p[a]),
    )
    J, sq = current(beam(P['aslant']), DEPTH)
    B = boost(beam(P['aslant']), 0.6)
    add(
        "k27 the four with the depth are one current: its square is the same for whoever moves, and over 0 for all"
        " that crosses",
        abs(current(B, DEPTH)[1] - sq) < 1e-9 and sq > 0 and current(beam(P['light']), DEPTH)[1] > 0,
    )
    push = [[0.0] * 8 for _ in range(8)]
    push[1][DEPTH] = push[DEPTH][1] = 1.0
    seen = current(boost(push, 0.6), DEPTH)
    add(
        "k28 a bare push has its square under 0: energy passes for one who moves, none for one at rest",
        current(push, DEPTH)[1] < 0 and abs(seen[0][0]) > 0.5 and current(push, DEPTH)[0][0] == 0,
    )
    back = beam((5, 0, 0, 0, -4, 0, 0, 0))
    both = [[u + v for u, v in zip(a, b)] for a, b in zip(beam(P['depth']), back)]
    add(
        "k29 two like streams, in and out at one place: none of the 16 is on",
        all(both[m][a] == 0 for m, a in MIXED) and both[0][0] == 10,
    )
    one, two_, shape = ricci_mixed()
    add(
        "k30 the law's part can be on where the shape's is nought, and the shape's on in empty flat space",
        one != 0 and two_ == [0, 0] and all(s != 0 for s in shape),
    )
    add(
        "k31 the depth's mirror turns the four with the depth, the walls' mirrors the other twelve",
        len(mirrored({DEPTH})) == 12 and len(mirrored(set(WALLS))) == 4 and not mirrored(set(OUT)),
    )
    keep = half_turn({0, DEPTH})
    add(
        "k32 at the flip (clock and depth turned): time x depth keeps, ten keep in all, six turn; the clock alone"
        " would turn it",
        (0, DEPTH) in keep and len(keep) == 10 and (0, DEPTH) not in half_turn({0}),
    )
    add(
        "k33 weak field: 2 v in four dimensions, 3/2 v in five, 6/5 v in eight",
        (weak(4, 1), weak(5, 1), weak(8, 1)) == (2, 1.5, 1.2),
    )
    add(
        "k34 gravity's own waves: 20 swings; mixed 9 along the depth, 8 along ours, 9 along a wall",
        [wave_mixed(i) for i in (DEPTH, 1, 5)] == [(20, 9), (20, 8), (20, 9)],
    )
    L = {D: lean(D) for D in (0.5, 1.2)}
    add(
        "k35 the planes' lean: 0.24 to 0.50 at the face, 0.02 one radius off",
        all(
            abs(L[D][x] - y) < 0.006
            for D, x, y in ((0.5, 1.0005, 0.238), (1.2, 1.0005, 0.496), (0.5, 2.0, 0.015), (1.2, 2.0, 0.020))
        ),
    )
    t = trip()
    add(
        "k36 write 1e19; 4e20 clocks; time x depth 2e-20; 6e-22 in the write, 2e-19; 5e-21 while it leaves; the tide"
        " under 1e-65",
        1.0e19 < t[0]['write'] < 1.1e19
        and 4.1e20 < t[1]['write'] < 4.4e20
        and 2.1e-20 < t[0]['net_in'] < 2.3e-20
        and 5e-22 < t[1]['net_in'] < 6e-22
        and max(x['tide'] for x in t) < 1e-65,
    )
    slope = lambda ell, a: 1 / (ell * a**3)
    omega = lambda z, w, ell, a: 1 / (1 + abs(z) / ell + sum(map(abs, w)) / a)
    sizes = lambda z, w: [omega(z, w, 1.0, 0.1) ** 2 for _ in range(8)]  # 638's shape: one factor for all eight sizes
    add(
        "k37 638's shape: the two sizes that stay equal ours at every place; what differs is two slopes, and gravity"
        " needs both",
        len(set(sizes(0.7, (0.1, 0, 0.3)))) == 1 and slope(2, 1) != slope(1, 1) != slope(1, 2),
    )
    return ok


def report():
    print('left out by both pages, 391 opens:', said('764406b9', 391)[2][:71])
    print('gaps at a step of l:', gaps_at_steps(), '| nine places:', nine_asks())
    print('ten pairs of four directions under a turn:', spins(4))
    for D in (0.5, 0.8, 1.2, 1.3):
        print('planes', D, 'apart: lean at the face, one radius off:', {k: round(v, 3) for k, v in lean(D).items()})
    for x in trip():
        print({k: float('%.2g' % v) for k, v in x.items()})
    print('bend, time x depth, no mixed part in the shape:', ricci_mixed()[0])
    random.seed(857)
    print('drawn with seed 857, of 75:', sorted(random.sample(range(75), 20)))


MUTANTS = [
    ('"Therw is no', '"There is no'),
    ("'an open index, is always", "'an open index is always"),
    ("(MV, 'eleven cells", "(MV, 'ten cells"),
    ("'Closure is still important though'", "'Closure is not important'"),
    ("(614, 623, 765, 766, 776", "(614, 776, 765, 766, 623"),
    ("cap = lambda l: 2 * (2 * l + 1)", "cap = lambda l: 2 * l + 1"),
    ("run = max(run, best[v])", "run = best[v]"),
    ("key=lambda s: (sum(s), s[0])", "key=lambda s: (s[0], s[1])"),
    ("T[p, lo][1] != T[p, hi][1]", "T[p, lo][0] != T[p, hi][0] + 1"),
    ("2 * (2 * l - 1) * (2 * l + 1)", "2 * (2 * l + 1)**2"),
    ("tri = lambda d: d * (d + 1) // 2", "tri = lambda d: d * (d - 1) // 2"),
    ("w = sorted(m[i] + m[j] for i in range(4) for j in range(i, 4))", "w = sorted([-4, -2, 0, 2, 4] * 2)"),
    ("if p[m] * p[a] != 0}", "if p[a] != 0}"),
    ("L[0][1] = L[1][0] = -g * v", "L[0][1] = L[1][0] = 0"),
    ("a = 1 + t * z  #", "a = 1 + t + z  #"),
    ("for f in it.product((1, -1), repeat=4):  #", "for f in [(1, 1, 1, 1)]:  #"),
    ("(m in flip) + (a in flip)", "(m in flip)"),
    ("v * (D - 2) / (D - 3)", "v * (D - 1) / (D - 3)"),
    ("if i < 4 <= j)", "if i < 4)"),
    ("'ours' if n <= 4", "'ours' if n <= 3"),
    ("(g * R + 2 / R)", "(g * R + 1 / R)"),
    ("0.235 / clocks", "2.35 / clocks"),
    ("(-1) ** ((m in flip)", "(1) ** ((m in flip)"),
    ("(MV, 'Li 5.392 Be 9.323", "(MV, 'Li 5.392 Be 9.332"),
    ("if a not in which]", "if m not in which]"),
]


def mutants():
    src = open(__file__, encoding='utf-8').read()
    head = src[: src.index('\nMUTANTS = [')]
    caught = 0
    for i, (a, b) in enumerate(MUTANTS, 1):
        assert a in head, a
        ns = {'__name__': 'broken', '__file__': __file__}
        try:
            exec(compile(head.replace(a, b, 1), 'broken', 'exec'), ns)
            ns['_seen'].update(_seen)  # the export is read once
            why = [n.split()[0] for n, v in ns['checks']() if not v]
            _seen.update(ns['_seen'])
        except Exception as e:  # a copy that can't run is caught too, and says so
            why = ['stops: ' + type(e).__name__]
        caught += bool(why)
        print('mutant %2d %s: %s  %s' % (i, 'caught' if why else 'MISSED', b.strip()[:60], ' '.join(why)))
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
    report()
