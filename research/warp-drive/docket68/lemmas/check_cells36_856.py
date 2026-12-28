#!/usr/bin/env python3
"""Second reader of CELLS36-856 (item 856): own code, written without the first hand's functions.
k1-k4 the shares and the date (READ numbers); k5-k9 the bulk's 36 parts and what its 96 symmetries leave; k10-k11 the
chances; k12-k13 the light field's share (law of 665); k14 like rooms; k15-k19 claims of section 6; k20 the registers.
Run plain for the numbers, --selftest for the checks, --mutants for broken copies. One process, under a minute."""

import itertools
import math
import os
import re
import sys
import numpy as np
from scipy.integrate import quad, solve_ivp

BROKEN = None


def mut(name):
    return BROKEN == name


# ---------------------------------------------------------------- k1-k4: measured numbers (READ) and the date
# 1807.06209 Table 2; 2506.20707 Fig. 2 (old light alone) and Table VI (with DESI); 2605.27221 Table S1, two rows
PL = dict(wb=(0.02237, 0.00015), wc=(0.1200, 0.0012), h=0.6736, om=(0.3153, 0.0073))
OLD = dict(wb=(0.022398, 0.000095), wc=(0.12028, 0.00094))
NEW = dict(wb=(0.022478, 0.000091), wc=(0.11809, 0.00060), h=0.6810, om=(0.3045, 0.0033))
FREE = dict(wb=(0.02224, 0.00022), wc=(0.1179, 0.0028))  # Planck, Table 5, extra kinds of heat left free
ALL = dict(ob=(0.04949, 0.00083, 0.00079), om=(0.311, 0.005, 0.005), h=0.674, w=(-0.82, -0.63))
NOSN = dict(
    ob=(0.0537, 0.0018, 0.0027), om=(0.341, 0.011, 0.018), h=0.647, w=(-0.54, -1.40)
)  # old light and DESI, no supernovae
NU = 0.06 / 93.14
CELLS = (2 / 36, 10 / 36, 24 / 36)


def ratio(d, r=-0.45):
    """dark over ordinary and its error; r: how the two amounts move together (recalled for the old light: some -0.45)"""
    q = d['wc'][0] / d['wb'][0]
    x, y = d['wc'][1] / d['wc'][0], d['wb'][1] / d['wb'][0]
    if mut('ratio_sign'):
        r = +0.9
    return q, q * math.sqrt(x * x + y * y - 2 * r * x * y)


def three(d):
    """the three shares and how many errors the paper's are off, for a row that gives the ordinary share itself"""
    ob, om = d['ob'][0], d['om'][0]
    dm, de = om - ob - NU / d['h'] ** 2, 1 - om
    e = lambda x, lo, hi: hi if x > 0 else lo
    a, b, c = CELLS[0] - ob, CELLS[1] - dm, CELLS[2] - de
    return (ob, dm, de), (
        a / e(a, d['ob'][1], d['ob'][2]),
        b / e(b, d['om'][1], d['om'][2]),
        c / e(c, d['om'][2], d['om'][1]),
    )


def date(om, h, w=(-1.0, 0.0), share=2 / 3):
    """billions of years since the dark energy was that share (minus: still to come)"""
    de = lambda a: (1 - om) * a ** (-3 * (1 + w[0] + w[1])) * math.exp(-3 * w[1] * (1 - a))
    f = lambda a: de(a) / (de(a) + om / a**3) - share
    lo, hi = 0.4, 1.6
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) < 0 else (lo, m)
    t = quad(lambda a: 1 / (a * math.sqrt(om / a**3 + de(a))), lo, 1)[0]
    return t * 977.79 / (100 * h) * (0.5 if mut('date') else 1)


# ---------------------------------------------------------------- k5-k9: the 36 parts
def moves(n):
    """turns, shifts and changes of speed of an empty bent room of n dimensions: pairs out of n + 1"""
    return math.comb(n + 1, 2)


def ninety_six(walls=3, swaps=True, over=False):
    """as tables on our four, the depth and the walls' directions: every mirror, every swap of walls; 'over': our own
    four turned over as well (a flat plane at rest looks the same)"""
    D, out = 5 + walls, []
    for p in itertools.permutations(range(walls)) if swaps else [tuple(range(walls))]:
        for s in itertools.product((1, -1), repeat=1 + walls):
            for o in ((1, -1) if over else (1,)):
                g = np.zeros((D, D))
                g[:4, :4] = o * np.eye(4)
                g[4, 4] = s[0]
                for i in range(walls):
                    g[5 + p[i], 5 + i] = s[1 + i]
                out.append(g)
    return out


def kept(G):
    """how many combinations of the metric's parts every member of G leaves alone (mean of the character of pairs)"""
    k = 2 if not mut('pairs') else 1
    return float(np.mean([(np.trace(g) ** 2 + np.trace(g @ g)) / k for g in G]))


def unlike_sides(G):
    return [g for g in G if g[4, 4] == 1]


def sums(v):
    s = {0}
    for x in v:
        s |= {x + y for y in s}
    return s


def crossed(angle):
    """the biggest crossed part of the outside metric in marks fixed to the walls, for walls at this angle (degrees)"""
    c = math.cos(math.radians(angle))
    n = np.linalg.cholesky(np.full((3, 3), c) + (1 - c) * np.eye(3))  # three unit normals, alike
    g = n @ n.T
    return float(np.max(np.abs(g - np.diag(np.diag(g)))))


# ---------------------------------------------------------------- k10-k11: the chances
T0 = (PL['wb'][0] / PL['h'] ** 2, PL['wc'][0] / PL['h'] ** 2, 1 - PL['om'][0])


def far(t, how):
    s = [x / sum(t) for x in t]
    if how == 'parts':
        return math.sqrt(sum((a / b - 1) ** 2 for a, b in zip(s, T0)) / 3)
    q, e = ratio(PL)
    return math.hypot((s[1] / s[0] - q) / e, (s[2] - T0[2]) / PL['om'][1])


def wholes(how, bar):
    return [
        W
        for W in range(3, 61)
        if any(
            far((a, b, W - a - b), how) <= bar + 1e-12
            for a in range(1, W // 3 + 1)
            for b in range(a + 1, (W - a + 1) // 2)
            if W - a - b > b
        )
    ]


def counts(dims=(4, 5, 8)):
    s = {4 * n for n in range(1, 8)} | {n * (n + 1) // 2 for n in range(1, 8)}
    for d in dims:
        s |= {d * (d + 1) // 2, d, d - 2, d * (d - 1) // 2, 2 ** (d // 2), d * d, d * d - 1, max(d * (d - 3) // 2, 1)}
        s |= {math.comb(d, p) for p in range(2, d - 1)} | {math.comb(d - 2, p) for p in range(1, d - 2)}
    return sorted(s)


def triples(how, bar):
    s = counts()
    t = [(a, b, W - a - b) for W in s for a in s for b in s if a < b < W - a - b]
    return len(t), sorted((far(x, how), x) for x in t if far(x, how) <= bar + 1e-12)


# ---------------------------------------------------------------- k12-k13: the light field's share
def field(reach, start, share=0.6847):
    """665's field, height 1 - cos(angle), let go at rest deep in matter's time. Its hill and the moment of today are
    fixed by the share. reach in (reduced) Planck units. Returns angle and push now, share at last, years it still pushes
    """
    f2 = reach * reach

    def go(t, y):
        n, a, v = y
        h = math.sqrt((math.exp(-3 * n) + 0.5 * f2 * v * v + 1 - math.cos(a)) / 3)
        return [h, v, -3 * h * v * (0 if mut('no_drag') else 1) - math.sin(a) / f2]

    s = solve_ivp(go, (0, 2500 * reach), [-6, math.radians(start), 0], method='LSODA', rtol=1e-8, atol=1e-12)
    n, a, v = s.y
    k, u, m = 0.5 * f2 * v * v, 1 - np.cos(a), np.exp(-3 * n)
    q = (k + u) / (k + u + m)
    i = int(np.argmax(q >= share))
    if q[i] < share:
        return None
    at = lambda x: x[i - 1] + (share - q[i - 1]) / (q[i] - q[i - 1]) * (x[i] - x[i - 1])
    h = at(np.sqrt((k + u + m) / 3))
    pulls = (m + k + u + 3 * (k - u) > 0) & (s.t > s.t[i])
    late = q[s.t > 0.8 * s.t[-1]]
    return dict(
        angle=math.degrees(at(a)),
        w=float(at((k - u) / (k + u))),
        last=float(late.mean()),
        wob=float(np.ptp(late)),
        pushes=float((s.t[int(np.argmax(pulls))] - at(s.t)) * h * 14.52),
    )


# ---------------------------------------------------------------- k14: like rooms
def like_rooms(n, stay=1.0, light=1.0):
    return (n - 1) * stay * light / (1 + (n - 1) * (1 - stay))


def corners_at_us():
    """the eight rooms between three walls: how many touch the crossing, how many kinds by swaps and mirrors"""
    rooms = list(itertools.product((1, -1), repeat=3))
    touch = sum(all(abs(1e-9 * x) < 1e-6 for x in r) for r in rooms)
    kinds, left = 0, set(rooms)
    while left:
        r = left.pop()
        kinds += 1
        orbit = {
            tuple(s[i] * r[p[i]] for i in range(3))
            for p in itertools.permutations(range(3))
            for s in (itertools.product((1, -1), repeat=3) if not mut('no_mirrors') else [(1, 1, 1)])
        }
        left -= orbit
    return touch, kinds


def warmth_kinds(n):
    """n rooms as warm as ours, in kinds of neutrino: light and the three neutrinos of each"""
    return n * (8 / 7 * (11 / 4) ** (4 / 3) + 3.04)


# ---------------------------------------------------------------- k15-k19: claims of section 6
def gaps(X):
    """cells of the table that both axes allow and nothing fills (the record's closure, running most of each axis)"""
    X = set(X)
    hi_g = lambda p: max(g for q, g in X if q <= p)
    hi_p = lambda g: max(p for p, c in X if c <= g)
    return sum(g <= hi_g(p) and p <= hi_p(g) for p in {x[0] for x in X} for g in {x[1] for x in X}) - len(X)


def table(he=18, long=False):
    c = (lambda g: g if g < 3 else g + 14) if long else (lambda g: g)
    out = [(1, 1), (1, c(he))] + [(p, c(g)) for p in (2, 3) for g in (1, 2, *range(13, 19))]
    out += [(p, c(g)) for p in (4, 5) for g in range(1, 19)]
    return out + [(p, g) for p in (6, 7) for g in range(1, 33 if long else 19)]


def sum_rule(occ, seed=5):
    """how far a table of one-particle numbers misses the paper's rule: its side parts squared = n (1 - n)"""
    q, _ = np.linalg.qr(np.random.default_rng(seed).normal(size=(len(occ),) * 2))
    P = (q * np.array(occ)) @ q.T
    d = np.diag(P)
    return float(np.max(np.abs((P**2).sum(1) - d**2 - d * (1 - d))))


def braid_products():
    x, y, z = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)
    g = [np.kron(x, np.eye(2)), np.kron(y, np.eye(2)), np.kron(z, x), np.kron(z, y)]
    said = [-1j * np.kron(z, np.eye(2)), 1j * np.kron(x, x), -1j * np.kron(np.eye(2), z)]  # lines 935, 939, 937
    F, R = np.array([[1, 1], [1, -1]]) / 2**0.5, np.diag(np.exp([-1j * math.pi / 8, 3j * math.pi / 8]))
    return [bool(np.allclose(g[i + 1] @ g[i], said[i])) for i in range(3)], bool(
        np.allclose(R @ F @ R, F @ np.diag([1, -1j]) @ F)
    )


def three_bodies():
    """6 numbers a body; out: the common centre, the turning (3) and the turn about it (1), the energy and the clock"""
    return 18 - 6 - 3 - 1, 18 - 6 - 3 - 1 - (2 if not mut('orders') else 0)


# ---------------------------------------------------------------- k20: the registers, read in place
def registers():
    base = '/home/user/Claude-Method-Works/method/members/'
    a, b = base + 'The_Method_1_6___The_Register-2.md', base + 'WORKING-REGISTER.md'
    if not (os.path.exists(a) and os.path.exists(b)):
        return None

    def entry(path, n):
        t = open(path, encoding='utf8').read()
        m = re.search(rf'^### {n}$(.*?)(?=^### |\Z)', t, re.M | re.S)
        return m.group(1) if m else ''

    return (
        '15 of 36' in entry(a, 1651),
        '15 of 36' in entry(b, 1650),
        '15 admissible' in entry(b, 1650),
        entry(a, 1650) == '',
        'Bott' in entry(b, 1615),
    )


# ---------------------------------------------------------------- facts and checks
def facts(want=None):
    F = {}
    on = lambda k: want is None or k in want
    if on('sky'):
        F['ratio'] = {
            k: ratio(d) for k, d in (('Planck', PL), ('old light 2026', OLD), ('with DESI', NEW), ('heat free', FREE))
        }
        F['off'] = {k: (v[0] - 5) / v[1] for k, v in F['ratio'].items()}
        F['all'], F['nosn'] = three(ALL), three(NOSN)
        F['date'] = dict(
            P=[date(PL['om'][0] + s * PL['om'][1], PL['h']) for s in (1, 0, -1)],
            N=[date(NEW['om'][0] + s * NEW['om'][1], NEW['h']) for s in (1, 0, -1)],
            A=date(0.311, 0.674, ALL['w']),
            S=date(0.341, 0.647, NOSN['w']),
            D=date(0.3027, 0.6817),
            Doff=((1 - 0.3027) - 2 / 3) / 0.0036,
        )  # 2503.14738, Table V, DESI with old light
    if on('parts'):
        G = ninety_six()
        F['chain'] = [moves(n) for n in (8, 7, 6, 5)] + [moves(4)]
        F['kept'] = (
            len(G),
            kept(G),
            kept(ninety_six(swaps=False)),
            kept(unlike_sides(G)),
            kept(unlike_sides(ninety_six(over=True))),
        )
        F['walls'] = [(5 + n, moves(5 + n), kept(ninety_six(n))) for n in range(5)]
        F['sums'] = (
            sorted(set(range(27)) - sums([4, 12, 1, 3, 3, 3])),
            sorted(set(range(27)) - sums([4, 12, 1, 1, 2, 3, 3])),
        )
        F['lean'] = crossed(90), crossed(80)
        F['little'] = (1, 5, math.comb(6, 2) - 1)
    if on('luck'):
        F['luck'] = {}
        for how in ('parts', 'errors'):
            bar = far((2, 10, 24), how)
            n, hit = triples(how, bar)
            F['luck'][how] = (len(wholes(how, bar)), n, len(hit), hit[-1][1])
            F['luck'][how] += (triples(how, far((1, 5, 14), how))[1][-1][1],)
    if on('field'):
        F['field'] = {k: field(*k) for k in ((1, 104.9), (1, 96.3), (0.5, 141.6), (0.3, 164.8), (1, 125.6))}
    if on('rooms'):
        F['rooms'] = (
            like_rooms(6),
            like_rooms(7, light=0.894),
            like_rooms(8, 0.963),
            corners_at_us(),
            warmth_kinds(5),
            5 / 0.26,
            5 / 0.10,
        )
    if on('claims'):
        F['E'] = (
            gaps(table()),
            gaps(table(2)),
            gaps(table(long=True)),
            gaps([(n, l) for n in range(1, 7) for l in range(n)]),
        )
        F['tri'] = sum(l < n for n in range(1, 7) for l in range(6)), sum(
            l >= n for n in range(1, 7) for l in range(6)
        )
        F['K'] = (4.6**2 / 32, 4.34066 / 27.211386, 4.6**2 / 32 / (4.34066 / 27.211386))
        F['rule'] = sum_rule([1, 1, 0, 0, 0]), sum_rule(
            [0.99, 0.97, 0.02, 0.01, 0.01] if not mut('plain_table') else [1, 0, 0, 0, 0]
        )
        F['braid'] = braid_products()
        F['bodies'] = three_bodies()
        F['reg'] = registers()
    return F


def checks(F):
    near = lambda a, b, e: abs(a - b) <= e
    L = []
    if 'ratio' in F:
        o, d = F['off'], F['date']
        L += [
            (
                'k1 dark over ordinary against 5: 4.7 errors (Planck), 6 to 7 (old light 2026), 6.2 (with DESI)',
                near(o['Planck'], 4.74, 0.05)
                and 6.3 < o['old light 2026'] < 7.2
                and near(o['with DESI'], 6.19, 0.05),
            ),
            ('k2 with more heat allowed the same light gives only some 2 errors', 1.7 < o['heat free'] < 2.5),
            (
                'k3 moving dark energy: all data 3 to 8 errors off, old light and DESI alone all three within one',
                all(3 < abs(x) < 8 for x in F['all'][1]) and all(abs(x) < 1 for x in F['nosn'][1]),
            ),
            (
                'k4 two thirds: 0.40 (0.23 to 0.56), 0.63 (0.56 to 0.70), 0.59 ago; and once still ahead',
                near(d['P'][1], 0.396, 0.004)
                and near(d['P'][0], 0.235, 0.01)
                and near(d['P'][2], 0.558, 0.01)
                and near(d['N'][1], 0.629, 0.005)
                and d['N'][2] < 0.71
                and near(d['A'], 0.59, 0.01)
                and -0.6 < d['S'] < 0
                and near(d['D'], 0.667, 0.01)
                and near(d['Doff'], 8.5, 0.1),
            ),
        ]
    if 'kept' in F:
        L += [
            (
                'k5 moves of the empty bulk and with one, two, three walls and our plane: 36 28 21 15 10',
                F['chain'] == [36, 28, 21, 15, 10],
            ),
            (
                'k6 the 96 leave 12 parts alone, ten of ours and two; 24 are left',
                F['kept'][0] == 96 and near(F['kept'][1], 12, 1e-9),
            ),
            (
                'k7 mirrors alone leave 14; with unlike sides 16, and 12 again once our own four may be turned over',
                near(F['kept'][2], 14, 1e-9) and near(F['kept'][3], 16, 1e-9) and near(F['kept'][4], 12, 1e-9),
            ),
            (
                'k8 only three like walls make the rest 24: 5, 6, 7, 8, 9 dimensions leave 4, 9, 16, 24, 33',
                [round(p - k) for _, p, k in F['walls']] == [4, 9, 16, 24, 33],
            ),
            (
                'k9 the page\'s groups miss 2 and 24, not once the walls\' sizes split 1 + 2; a lean opens more',
                F['sums'] == ([2, 24], []) and F['lean'][0] < 1e-12 and F['lean'][1] > 0.1 and sum(F['little']) == 20,
            ),
        ]
    if 'luck' in F:
        a, b = F['luck']['parts'], F['luck']['errors']
        L += [
            (
                'k10 24 of 58 wholes; 21 by the measured errors; 10 of 600 triples; 6 by errors',
                a[0] == 24 and b[0] == 21 and a[1:3] == (600, 10) and b[1:3] == (600, 6),
            ),
            (
                'k11 whoever sets the bar comes last: the paper at its own, 1 : 5 : 14 at its own',
                a[3] == (2, 10, 24) and b[3] == (2, 10, 24) and a[4] == (1, 5, 14),
            ),
        ]
    if 'field' in F:
        f = F['field']
        one = f[1, 104.9]
        L += [
            (
                'k12 the page\'s choice: a quarter turn out now, push -0.877, 90 at last, 16 billion years more',
                near(one['angle'], 90, 1)
                and near(one['w'], -0.877, 0.004)
                and near(one['last'], 0.904, 0.006)
                and near(one['pushes'], 16.1, 0.6)
                and one['wob'] < 0.005,
            ),
            (
                'k13 other choices: 72 (reach 0.3), 78 (0.5), 84 (1, faster now), 98 (1, slower now)',
                near(f[0.3, 164.8]['last'], 0.716, 0.01)
                and near(f[0.5, 141.6]['last'], 0.78, 0.01)
                and near(f[1, 96.3]['last'], 0.838, 0.01)
                and near(f[1, 125.6]['last'], 0.984, 0.006),
            ),
        ]
    if 'rooms' in F:
        r = F['rooms']
        L += [
            (
                'k14 rooms: 5, 5.36, 5.36; all eight touch us and are one kind; five as warm as ours: 37 kinds',
                r[0] == 5
                and near(r[1], 5.364, 0.001)
                and near(r[2], 5.354, 0.001)
                and r[3] == (8, 1)
                and near(r[4], 37.2, 0.2),
            )
        ]
    if 'E' in F:
        L += [
            (
                'k15 gaps of the table 36, 20, 106, and none in the 21; 21 allowed, 15 not',
                F['E'] == (36, 20, 106, 0) and F['tri'] == (21, 15),
            ),
            (
                'k16 potassium: 0.661 against a measured 0.160, 4.1 times',
                near(F['K'][1], 0.1595, 0.0002) and near(F['K'][2], 4.15, 0.01),
            ),
            (
                'k17 the sum rule holds for a single determinant and not beyond',
                F['rule'][0] < 1e-12 and F['rule'][1] > 1e-3,
            ),
            (
                'k18 one braid product has the wrong sign, the tables F and R fit',
                F['braid'] == ([True, False, True], True),
            ),
            ('k19 three bodies: 8 by the text\'s own list, 6 when energy and clock go too', F['bodies'] == (8, 6)),
        ]
        if F['reg'] is not None:
            L += [
                (
                    'k20 "15 of 36" stands in 1651 only; 1650, in the Working Register, says 15; 1615: Bott',
                    F['reg'] == (True, False, True, True, True),
                )
            ]
    return L


MUTANTS = dict(
    ratio_sign='sky',
    date='sky',
    pairs='parts',
    no_drag='field',
    no_mirrors='rooms',
    orders='claims',
    plain_table='claims',
    far_rms='luck',
    two_walls='parts',
    unlike_walls='parts',
    like_heat='rooms',
    he_other='claims',
    cells='sky',
    bar='luck',
)


def broken_facts(x):
    """the broken copies that need more than a switch inside a function"""
    g = globals()
    old = {}

    def swap(name, new):
        old[name] = g[name]
        g[name] = new

    if x == 'far_rms':
        swap('T0', (T0[0], T0[1] * 1.1, T0[2]))
    elif x == 'two_walls':
        full = ninety_six
        swap('ninety_six', lambda walls=3, swaps=True, over=False: full(2 if walls == 3 else walls, swaps, over))
    elif x == 'unlike_walls':
        full = ninety_six
        swap('ninety_six', lambda walls=3, swaps=True, over=False: full(walls, False, over))
    elif x == 'like_heat':
        swap('warmth_kinds', lambda n: 3.04 * n)
    elif x == 'he_other':
        full = table
        swap('table', lambda he=18, long=False: full(2, long))
    elif x == 'cells':
        swap('CELLS', (2 / 36, 8 / 36, 26 / 36))
    elif x == 'bar':
        full = triples
        swap('triples', lambda how, bar: full(how, 2 * bar))
    try:
        return facts((MUTANTS[x],))
    finally:
        for k, v in old.items():
            g[k] = v


def main():
    global BROKEN
    if '--mutants' in sys.argv:
        ok = 0
        for x in MUTANTS:
            BROKEN = x
            bad = [n.split()[0] for n, v in checks(broken_facts(x)) if not v]
            ok += bool(bad)
            print(f"{x:14s} {'caught by ' + ', '.join(bad) if bad else 'NOT CAUGHT'}")
        BROKEN = None
        print(f'{ok} of {len(MUTANTS)} broken copies caught')
        return 0 if ok == len(MUTANTS) else 1
    F = facts()
    if '--selftest' in sys.argv:
        L = checks(F)
        for n, v in L:
            print('ok  ' if v else 'FAIL', n)
        print(f'{sum(bool(v) for _, v in L)} of {len(L)}')
        return 0 if all(v for _, v in L) else 1
    for k, v in F.items():
        print(k, v)
    return 0


if __name__ == '__main__':
    sys.exit(main())
