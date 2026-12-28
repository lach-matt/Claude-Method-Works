#!/usr/bin/env python3
"""check_parts_864.py: second reader's own sums on PARTS-864.md (gravity's 36 parts; items 864, 865).

Own code, stdlib only; nothing is imported from parts_864.py or the record.  Road: the bend from a shape's value, slopes
and second slopes at one place, in whole fractions (no differences), and fields as exact tables.
READ from docket pages: l, a, the hole's radius and clock, the lengths of write and leaving, the lean, 769's exponents.
    python3 check_parts_864.py [--selftest | --mutants]
"""
import itertools as it, math, random, sys
from collections import Counter
from fractions import Fraction as Fr

N = 8
T, OURS, D, W = 0, (1, 2, 3), 4, (5, 6, 7)
OUT = (4, 5, 6, 7)
ETA = [-1] + [1] * 7
PAIRS = [(i, j) for i in range(N) for j in range(i, N)]
OFF = [p for p in PAIRS if p[0] != p[1]]


# ---- 1. the law at one place, exact --------------------------------------------------------------------------------
def inv(m):
    n = len(m)
    a = [list(map(Fr, r)) + [Fr(i == j) for j in range(n)] for i, r in enumerate(m)]
    for c in range(n):
        p = next(r for r in range(c, n) if a[r][c])
        a[c], a[p] = a[p], a[c]
        d = a[c][c]
        a[c] = [v / d for v in a[c]]
        for r in range(n):
            if r != c and a[r][c]:
                f = a[r][c]
                a[r] = [u - f * v for u, v in zip(a[r], a[c])]
    return [r[n:] for r in a]


def bend(g, dg, ddg):
    """R_bc from g, dg[c][a][b] and ddg[(c, d)][a][b] (missing: nought) at one place, by R = dG - dG + GG - GG."""
    R8 = range(N)
    zero = [[Fr(0)] * N for _ in R8]
    s1 = lambda c: dg.get(c, zero)
    s2 = lambda c, d: ddg.get((min(c, d), max(c, d)), zero)
    gi = inv(g)
    low = [[[(s1(b)[d][c] + s1(c)[d][b] - s1(d)[b][c]) / 2 for c in R8] for b in R8] for d in R8]
    G = [[[sum(gi[a][d] * low[d][b][c] for d in R8 if gi[a][d]) for c in R8] for b in R8] for a in R8]

    def dG(e, a, b, c):  # slope along e of G^a_bc
        x = sum(gi[a][d] * (s2(e, b)[d][c] + s2(e, c)[d][b] - s2(e, d)[b][c]) / 2 for d in R8 if gi[a][d])
        y = sum(gi[a][m] * s1(e)[m][n] * G[n][b][c] for m in R8 if gi[a][m] for n in R8 if s1(e)[m][n])
        return x - y
    return {(b, c): sum(dG(a, a, b, c) - dG(c, a, a, b) + sum(G[a][a][d] * G[d][b][c] - G[a][c][d] * G[d][a][b]
            for d in R8) for a in R8) for b, c in PAIRS}


def einstein(g, R):
    gi = inv(g)
    full = lambda i, j: R[(min(i, j), max(i, j))]
    s = sum(gi[i][j] * full(i, j) for i in range(N) for j in range(N) if gi[i][j])
    return {p: R[p] - g[p[0]][p[1]] * s / 2 for p in PAIRS}


def stretched(om, d1, d2):
    """Jets of g = eta / Om^2 from Om, its slopes {i: v} and second slopes {i: v} (straight ones only)."""
    om = Fr(om)
    f = 1 / om**2
    diag = lambda v: [[Fr(ETA[i]) * v if i == j else Fr(0) for j in range(N)] for i in range(N)]
    g = diag(f)
    dg = {i: diag(-2 * Fr(v) / om**3) for i, v in d1.items()}
    ddg = {}
    for i in range(N):
        for j in range(i, N):
            v = 6 * Fr(d1.get(i, 0)) * Fr(d1.get(j, 0)) / om**4 - (2 * Fr(d2.get(i, 0)) / om**3 if i == j else 0)
            if v:
                ddg[i, j] = diag(v)
    return g, dg, ddg


def dragging(eps):
    """Outside a spinning weight, at (2, 1, 2): shape part time x ours on, h_0i = eps (-y, x, 0)/r^3; r = 3."""
    x = (Fr(2), Fr(1), Fr(2))
    r = Fr(3)
    sgn = {1: (-1, 1), 2: (1, 0)}  # part 0i: sign and which x
    q = lambda k: x[k]
    dl = lambda a, b: Fr(a == b)
    g = [[Fr(ETA[i]) if i == j else Fr(0) for j in range(N)] for i in range(N)]
    dg, ddg = {}, {}

    def put(m, i, v):
        m[0][i] += eps * v
        m[i][0] += eps * v
    for i, (s, k) in sgn.items():
        put(g, i, s * q(k) / r**3)
        for c in range(3):
            dg.setdefault(c + 1, [[Fr(0)] * N for _ in range(N)])
            put(dg[c + 1], i, s * (dl(c, k) / r**3 - 3 * q(k) * q(c) / r**5))
            for d in range(c, 3):
                ddg.setdefault((c + 1, d + 1), [[Fr(0)] * N for _ in range(N)])
                put(ddg[c + 1, d + 1], i, s * (-3 * (dl(c, k) * q(d) + dl(d, k) * q(c) + dl(c, d) * q(k)) / r**5
                                               + 15 * q(k) * q(c) * q(d) / r**7))
    return g, bend(g, dg, ddg)


# ---- 2. the 81 places ----------------------------------------------------------------------------------------------
PLACES = list(it.product((-1, 0, 1), repeat=4))
Om = lambda y: 1 + abs(y[0]) + 5 * sum(map(abs, y[1:]))


def keeps(r, a):
    """Does the mirror over direction a leave this place, and the shape round it, alone?"""
    return True if a < 4 else r[a - 4] == 0 and Om(r) == Om([-v if n == a - 4 else v for n, v in enumerate(r)])


def who(r):
    """Sheets that push on each size, by the exact law's rule (k1): every sheet at the place but one's own."""
    return tuple(sum(r[s] == 0 for s in range(4) if 4 + s != i) for i in range(N))


def orbits(items, moves):
    left, n = set(items), 0
    while left:
        n += 1
        todo = [left.pop()]
        while todo:
            x = todo.pop()
            for m in moves:
                y = m(x)
                if y in left:
                    left.remove(y)
                    todo.append(y)
    return n


def flip(k):
    return lambda r: tuple(-v if n == k else v for n, v in enumerate(r))


def swap(a, b):
    f = {a: b, b: a}
    return lambda r: tuple(r[f.get(n, n)] for n in range(len(r)))


def kinds(swaps):
    mv = lambda a, b: lambda p: tuple(sorted({a: b, b: a}.get(i, i) for i in p))
    return orbits(PAIRS, [mv(*s) for s in swaps])


# ---- 3. fields -----------------------------------------------------------------------------------------------------
def stress(F):
    """All 36 of T_AB = F_AC F_B^C - g F^2/4 in a flat place, whole fractions."""
    sq = sum(F[i][j] ** 2 * ETA[i] * ETA[j] for i in range(N) for j in range(N))
    return {(i, j): sum(F[i][m] * F[j][m] * ETA[m] for m in range(N)) - (Fr(ETA[i]) * sq / 4 if i == j else 0)
            for i, j in PAIRS}


def field(parts):
    F = [[Fr(0)] * N for _ in range(N)]
    for (i, j), v in parts.items():
        F[i][j] += v
        F[j][i] -= v
    return F


add = lambda A, B, s=1: [[a + s * b for a, b in zip(x, y)] for x, y in zip(A, B)]
magnet = lambda b: field({(2, 3): b[0], (3, 1): b[1], (1, 2): b[2]})


def halfway(n):
    """Two bare poles in n open directions: on the sheet between them, sums of (along)^2 and (across)^2 of ONE pole."""
    M, al, ac = 20000, 0.0, 0.0
    for k in range(M):
        t = (k + 0.5) / M * math.pi / 2
        rho = math.tan(t)
        w = rho ** (n - 2) / math.cos(t) ** 2 / (1 + rho * rho) ** n
        al += w
        ac += w * rho * rho
    return al * math.pi / 2 / M, ac * math.pi / 2 / M


def twist(q, g, d=1.0, M=110):
    """The turn that the fields of a charge q and a pole g hold together, along the line between them (e g / 4 pi)."""
    tot = 0.0
    for i in range(M):
        u = (i + 0.5) / M
        r = d * u / (1 - u)
        dr = d / (1 - u) ** 2 / M
        for j in range(M):
            c = -1 + (j + 0.5) * 2 / M
            z, rho2 = r * c - d, r * r * (1 - c * c)
            s3 = (z * z + rho2) ** 1.5
            ez = q * z / s3 / (4 * math.pi)
            er = q * (r - d * c) / s3 / (4 * math.pi)
            tot += g / (4 * math.pi * r) * (ez - c * er) * 2 * math.pi * r * r * dr * 2 / M
    return tot * 4 * math.pi


def shared(states):
    """Means over a state shared by two places; each entry: (sign here, sign there, amplitude)."""
    p = [(a, b, c * c) for a, b, c in states]
    w = sum(x[2] for x in p)
    return tuple(round(sum(f(a, b) * c for a, b, c in p) / w, 12) for f in (lambda a, b: a, lambda a, b: b,
                                                                           lambda a, b: a * b))


# ---- 4. numbers ----------------------------------------------------------------------------------------------------
ELL, REACH = (6.67e-10, 1.0607e-5), ((9e-27, 3e-26), (2e-25, 8e-25))
RAD, CLOCK = (8.4e-18, 2.15e-16), (2.8e-26, 7.1e-25)
WRITE, LEAVE, LEAN = (0.3e-6, 0.3e-3), (6e18, 2e20), (0.24, 0.50)
THICK = 9.9e-20  # m, our plane's heavy field (READ, gap_769.py); what light and lines weigh fades as sech^2(z / it)


def odds(sizes, want):
    """Of all ways to give each kind one of three reasons, those that give these three counts (by how many of a size)."""
    c, tot = Counter(sizes), {(0, 0, 0): 1}
    for s, m in c.items():
        new = Counter()
        for a in range(m + 1):
            for b in range(m + 1 - a):
                w = math.comb(m, a) * math.comb(m - a, b)
                for k, v in tot.items():
                    new[k[0] + a * s, k[1] + b * s, k[2] + (m - a - b) * s] += v * w
        tot = new
    return sum(v for k, v in tot.items() if sorted(k) == sorted(want)), 3 ** len(sizes)


def checks():
    out = []
    ok = lambda name, v: out.append((name, bool(v)))
    # the law
    good = True
    for own in OUT:
        J = stretched(1, {}, {own: 2})
        E = einstein(J[0], bend(*J))
        good &= all(E[i, i] * ETA[i] == (0 if i == own else -12) for i in range(N)) and all(E[p] == 0 for p in OFF)
    ok('k1 a sheet (second slope 2) asks 12 on seven sizes, nought on its own and on the 28: exact', good)
    J = stretched(Fr(17, 5), {4: 1, 5: 5, 6: -5, 7: 5}, {})
    R = bend(*J)
    ok('k2 an open room: bend = -7 (1/l^2 + 3/a^2) x shape on all 36: exact, alike everywhere',
       all(R[i, j] == -7 * 76 * J[0][i][j] for i, j in PAIRS))
    up, down = stretched(1, {4: 1}, {})[1][4], stretched(1, {4: -1}, {})[1][4]
    step = [abs(up[i][i] - down[i][i]) for i in range(N)]
    ok('k3 in the shared marks all eight sizes step at a sheet, by 4/l; the pace (their root) by 2/l', step == [4] * 8)
    eps = Fr(1, 10**12)
    g, Rd = dragging(eps)
    ok('k4 dragging outside a spinning weight: the shape has time x ours, the law none there', abs(g[0][1]) > eps / 100
       and all(abs(v) < 50 * eps**2 for v in Rd.values()))
    # places
    ok('k5 places: 81; 8 kinds; 12 with an arrow down; 30 with four arrows; 81 only if the walls have names too',
       (len(PLACES), orbits(PLACES, [flip(k) for k in range(4)] + [swap(1, 2), swap(2, 3)]),
        orbits(PLACES, [flip(k) for k in (1, 2, 3)] + [swap(1, 2), swap(2, 3)]),
        orbits(PLACES, [swap(1, 2), swap(2, 3)])) == (81, 8, 12, 30))
    ok('k6 who pushes: 16 patterns, 8 kinds; here 4 4 4 4 3 3 3 3', len({who(r) for r in PLACES}) == 16
       and who((0,) * 4) == (4,) * 4 + (3,) * 4)
    want = {0: ((10, 16, 10), (28, 0, 0), 1, 1), 1: ((15, 15, 6), (21, 7, 0), 3, 8),
            2: ((21, 12, 3), (15, 12, 1), 6, 24), 3: ((28, 7, 1), (10, 15, 3), 10, 32),
            4: ((36, 0, 0), (6, 16, 6), 15, 16)}
    got = {}
    for r in PLACES:
        o = sum(v != 0 for v in r)
        live = [i for i in range(N) if i < 4 or r[i - 4]]
        c = Counter((i in live) + (j in live) for i, j in PAIRS)
        m = Counter(keeps(r, i) + keeps(r, j) for i, j in OFF)
        fall = [0] + [4 + k for k in range(4) if r[k]]
        lit = sum(i in fall and j in fall for i, j in PAIRS)
        got.setdefault(o, Counter())[(c[2], c[1], c[0]), (m[2], m[1], m[0]), lit] += 1
    ok('k7 the whole table of section 2, by running all 81', got == {o: Counter({v[:3]: v[3]}) for o, v in want.items()})
    walls = [(5, 6), (6, 7)]
    ok('k8 kinds 12 here, 22 over the map, 29 with a line', (kinds([(1, 2), (2, 3)] + walls), kinds([(1, 2), (2, 3)]),
                                                              kinds([(2, 3)]), kinds([])) == (12, 22, 29, 36))
    S, S1 = stress(magnet((3, 4, 0))), stress(magnet((5, 0, 0)))
    ev = lambda S: sorted([S[1, 1] + S[2, 2] - S[3, 3], S[3, 3], S[3, 3]]) if (S[1, 1] - S[3, 3]) * (S[2, 2] - S[3, 3]) \
        == S[1, 2] ** 2 and S[1, 3] == S[2, 3] == 0 else None
    ok('k9 two magnetic lines across one another at one place are one line aslant: still 29', ev(S) == ev(S1) is not None
       and S[0, 0] == S1[0, 0])
    el = stress(add(magnet((3, 0, 0)), field({(2, 0): 4})))
    ok('k10 an electric line across it does it: three unlike pushes, and time x the third', len({el[i, i] for i in OURS})
       == 3 and el[0, 3] != 0)
    ok('k11 at one place marks can set all 36, over a stretch eight: 36 = 8 + 8 + 20', len({tuple(sorted(p)) for p in
       it.product(range(N), repeat=2)}) == 36 and 36 - 8 - 8 == N * (N - 3) // 2)
    # signs
    rnd = random.Random(8640)
    rf = lambda: field({p: Fr(rnd.randint(-99, 99), 7) for p in OFF})
    A, B = rf(), rf()
    neg = lambda F: [[-v for v in r] for r in F]
    P, M, a, b = stress(add(A, B)), stress(add(A, B, -1)), stress(A), stress(B)
    ok('k12 turned alone: the same 36; as a pair the parts differ by four times the product: exact', stress(neg(A)) == a
       and all(P[p] + M[p] == 2 * (a[p] + b[p]) for p in PAIRS) and all(P[p] != M[p] for p in PAIRS)
       and stress(neg(add(A, B, -1))) == M)
    al, ac = halfway(4)
    ok('k13 bare poles, halfway: depth x depth -2 x along^2 or +2 x across^2, equal sums; time x time can\'t tell there',
       abs(al - math.pi / 32) < 1e-6 and abs(ac - al) < 1e-6 and abs(halfway(3)[0] - halfway(3)[1]) < 1e-6)
    here, there = {p: v for p, v in stress(A).items()}, stress(B)
    cross = lambda f, h: {p: 2 * f * h * (P[p] - M[p]) / 4 for p in PAIRS}  # f, h: how much of each is at the place
    ok('k14 lines that keep to their own planes: no product at any place, so no part of the 36 has the sign',
       all(v == 0 for f, h in ((1, 0), (0, 1), (0, 0)) for v in cross(f, h).values()) and any(cross(1, 1).values()))
    ok('k15 what the lines weigh halfway: e^-100 to e^-170; e^-2,600 to e^-4,300 (planes 1.2 to 2.0 radii apart)',
       [round(k * d / THICK / 10) for k in RAD for d in (1.2, 2.0)] == [10, 17, 261, 434])
    J = stretched(1, {}, {4: Fr(-3, 7)})
    ok('k16 planes at rest, flat, alike: halfway the depth\'s own part is nought, whichever sign fills the gap',
       einstein(J[0], bend(*J))[4, 4] == 0)
    q = 2**-0.5
    ok('k17 shared, opposite: neither has a sign, their product is -1; alike +1; unlinked 0', (shared([(1, -1, q),
       (-1, 1, q)]), shared([(1, -1, .6), (-1, 1, .8)]), shared([(1, 1, q), (-1, -1, q)]),
       shared([(s, t, .5) for s in (1, -1) for t in (1, -1)]))
       == ((0, 0, -1), (-.28, .28, -1), (0, 0, 1), (0, 0, 0)))
    t = twist(1, 1)
    ok('k18 a charge beside a pole holds a turn, the same at any distance; its sense goes as the two signs multiplied',
       abs(abs(t) - 1) < 0.02 and abs(twist(1, 1, 3.0) - t) < 1e-9 and twist(-1, 1) == -t and twist(-1, -1) == t)
    ends = {'ours': (1, -1), 'c(n)': (-1, 1), 'd, e, z(n)': (1, 1)}  # matter's sign, the lines' (in -, out +)
    s = {k: v[0] * v[1] for k, v in ends.items()}
    ok('k19 with lines through the hole every far end reads them turned; only c(n) then turns as ours does',
       {v[1] for k, v in ends.items() if k != 'ours'} == {1} and s['c(n)'] == s['ours'] == -s['d, e, z(n)'])
    lp = stress(add(field({(1, 0): 1}), magnet((0, 1, 0))))
    ln = stress(add(field({(1, 0): -1}), magnet((0, 1, 0))))
    lb = stress(add(field({(1, 0): -1}), magnet((0, -1, 0))))
    ok('k20 and gravity has it in time x ours: one sign turned, that part turns and no other; both, nothing',
       [p for p in PAIRS if lp[p] != ln[p]] == [(0, 3)] and lp[0, 3] == -ln[0, 3] and lb == lp)
    # slanting lines, trip
    sl = stress(magnet((Fr(4, 5), 0, Fr(3, 5))))
    f5 = lambda c, s: stress(field({(1, 0): c, (4, 0): s}))
    x = f5(Fr(1), Fr(1))
    ok('k21 slanting lines: the crossed part is sin(2 x slant) of the weight, all of it at 45 degrees', abs(x[1, 4]) ==
       x[0, 0] and abs(sl[1, 3]) / sl[0, 0] == Fr(24, 25) and abs(f5(Fr(4), Fr(3))[1, 4]) / f5(Fr(4), Fr(3))[0, 0] ==
       Fr(24, 25))
    big = max(abs(S[p]) / S[0, 0] for S in (stress(rf()) for _ in range(40)) for p in OFF)
    ok('k22 never more than the weight, for any field', big <= 1)
    ok('k23 lines lying on a plane that leans by 0.24 to 0.50 (sin x cos): 0.48 to 1.00 of their weight, far marks',
       [2 * v for v in LEAN] == [0.48, 1.0])
    num = [0.235 * CLOCK[n] / WRITE[n] for n in (0, 1)] + [1 / v for v in LEAVE]
    ok('k24 write 2e-20; 6e-22, leaving 2e-19; 5e-21', ['%.0e' % v for v in num] == ['2e-20', '6e-22', '2e-19', '5e-21'])
    wide = [RAD[n] / v for n in (0, 1) for v in REACH[n]]
    ok('k25 along a wall 3e8 to 1e9 marks, but only 19 to 21 reaches by the ruler', 2.6e8 < min(wide) and max(wide) <
       1.1e9 and 19 < math.log1p(min(wide)) and math.log1p(max(wide)) < 21)
    pot = lambda m, r: 6.6743e-11 * m / (r * 2.99792458e8**2)
    e, u = pot(5.972e24, 6.371e6), pot(1.989e30, 1.496e11)
    ok('k26 the part time x time: less by 1.4e-9; 2.0e-8. Clocks lose half of that, 7.0e-10; 9.9e-9', ['%.1e' % v
       for v in (2 * e, 2 * u, e, u)] == ['1.4e-09', '2.0e-08', '7.0e-10', '9.9e-09'])
    dr = 2 * 6.6743e-11 * 5.86e33 / (2.99792458e8**3 * 6.371e6**2)
    ln2 = [e / 6.371e6 * v / 3 for v in ELL]
    ok('k27 dragging 7e-16; lean 2e-26; 4e-22; walls 2e16 to 7e16; 1.3e19 to 5e19 times as hard', ['%.0e' % v for v in
       [dr] + ln2] == ['7e-16', '2e-26', '4e-22'] and [float('%.1e' % (ELL[n] / REACH[n][k])) for n in (0, 1) for k in
       (1, 0)] == [2.2e16, 7.4e16, 1.3e19, 5.3e19])
    hit, of = odds([1] * 3 + [3] * 8 + [9], (25, 10, 1))
    ok('k28 25, 10, 1 by three reasons at random: 0.4 in 100', round(1000 * hit / of) == 4)
    one = [8 + k * (k - 1) // 2 for k in range(1, 9)]
    ok('k29 11 = 8 sizes + 3 for any trip that mixes three directions: one of 8 such numbers, so 1 in 2 in five tries',
       one.index(11) == 2 and len(set(one)) == 8 and round(1 - (7 / 8) ** 5, 1) == 0.5)
    c = 0.711 * 26 * 25 / 56 ** (1 / 3) * 0.69
    ok('k30 iron: 86/56 = 1.54; at light 0.31 lighter by 1.6 in 1,000, 1.9 with each proton\'s own charge (0.9 MeV)',
       round(86 / 56, 2) == 1.54 and round(c / 52.09, 1) == 1.6 and round((c + 26 * 0.9 * 0.69) / 52.09, 1) == 1.9)
    ok('k31 both planes in one place: opposite lines cancel, all 36 nought; like lines weigh four times as much',
       not any(stress(add(A, neg(A))).values()) and all(v == 4 * a[p] for p, v in stress(add(A, A)).items()))
    return out


MUTANTS = [
    ("+ sum(G[a][a][d] * G[d][b][c] - G", "+ sum(G[a][a][d] * G[d][b][c] + G"), ("- (2 * Fr(d2", "- (3 * Fr(d2"),
    ("diag(-2 * Fr(v)", "diag(-1 * Fr(v)"), ("+ 15 * q(k)", "+ 12 * q(k)"), ("if 4 + s != i", "if 3 + s != i"),
    ("r[a - 4] == 0 and", "r[a - 4] != 9 and"), ("Fr(ETA[i]) * sq / 4", "Fr(ETA[i]) * sq / 2"),
    ("w * rho * rho", "w * rho"), ("(ez - c * er)", "(ez + c * er)"), ("c * c) for a", "c) for a"),
    ("lambda a, b: a * b", "lambda a, b: a + b"), ("LEAN = (0.24", "LEAN = (0.12"), ("0.235 * CLOCK", "0.47 * CLOCK"),
    ("math.log1p(max(wide)) < 21", "max(wide) < 21"), ("math.comb(m - a, b)", "math.comb(m, b)"),
    ("'c(n)': (-1, 1)", "'c(n)': (1, 1)"), ("THICK = 9.9", "THICK = 4.9"), ("k * (k - 1) // 2", "k * (k + 1) // 2"),
    ("[swap(1, 2), swap(2, 3)])) ==", "[swap(1, 2)])) =="),
    ("s1(c)[d][b] - s1(d)[b][c]) / 2 for c", "s1(c)[d][b] + s1(d)[b][c]) / 2 for c"), ("5.86e33", "7.1e33"),
    ("(1, 2): b[2]})", "(1, 2): b[1]})"), ("P[p] - M[p]) / 4", "P[p] - P[p]) / 4"),
    ("neg(A))).values", "neg(B))).values"),
]


def mutants():
    src = open(__file__, encoding='utf-8').read()
    cut = src.index('MUTANTS = [')
    body, caught, tried = src[:cut], 0, 0
    for a, b in MUTANTS:
        if a == b or a not in body:
            continue
        tried += 1
        ns = {'__name__': 'mutant', '__file__': __file__}
        try:
            exec(compile(body.replace(a, b, 1), 'mutant', 'exec'), ns)
            bad = [n.split()[0] for n, v in ns['checks']() if not v]
        except Exception as e:
            bad = [type(e).__name__]
        caught += bool(bad)
        print('mutant %d %s: %s  %s' % (tried, 'caught' if bad else 'MISSED', b, ' '.join(bad)))
    print('%d of %d caught' % (caught, tried))
    return caught == tried


if __name__ == '__main__':
    if '--mutants' in sys.argv:
        sys.exit(not mutants())
    res = checks()
    for n, v in res:
        print('ok  ' if v else 'FAIL', n)
    print('%d of %d' % (sum(v for _, v in res), len(res)))
    sys.exit(not all(v for _, v in res))
