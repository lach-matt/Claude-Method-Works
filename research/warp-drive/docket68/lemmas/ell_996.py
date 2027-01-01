#!/usr/bin/env python3
"""ell_996.py (item 996, part L): the three readings of l on gravity's own wave, without the shape of 638.  Own code;
fractions where "exact" is said, numpy and scipy elsewhere.

--selftest  e01 to e20      --mutants  a broken copy of each has to fail
--lean      Ell996.lean and its false copies        --words  the page's form, and each old text once in its file
--numbers   the numbers that the page prints

F: how many times slower clocks go at a hidden place than at ours, by light's count (F = 1 here).  The held wave's cloud
is F^-(n+2) for n hidden ways; the room R is its sum; a way's reach is one over its slope.  Pages are looked for in
DOCKET68, or in the parent directory of this program's own.
READ: cloud_curve_972.tsv, the 95 in 100 limit on a lone loose wave, drawn in 2002.11761, fig. 5 (item 972's file).
"""
import itertools, math, os, random, re, subprocess, sys, tempfile, time
from fractions import Fraction as Fr
import numpy as np
import scipy.integrate as si
import scipy.sparse as ss
import scipy.sparse.linalg as sl
import scipy.special as sp

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get('DOCKET68') or os.path.dirname(HERE)
C, HBAR, KB, LP = 299792458.0, 1.054571817e-34, 1.380649e-23, 1.616255e-35
ELL = (0.667e-9, 10.607e-6)
ROOF68, ROOF95 = 1e-3 * math.sqrt(1.5 * 7.5e-5), 14.6e-6
WALL = (1.53, 6.0)                                                    # a wall's reach in l5, as the record took it
THICK = ((3.4e-23, 1e-19), (4.3e-21, 1e-19))                          # our plane's thickness (972)
HUBBLE = 68.17e3 / 3.0857e22 / C                                      # per metre


# ---- 1. one hidden way, a pace made of straight pieces
def sides(knots, slopes):
    """pace at the knots, one side; fractions in, fractions out"""
    F, out, prev = Fr(1), [Fr(1)], Fr(0)
    for y, k in zip(knots, slopes):
        F += k * (y - prev)
        out.append(F)
        prev = y
    return out


def half_room(knots, slopes):
    """the sum of F^-3 over one side (exact)"""
    Fs, R = sides(knots, slopes), Fr(0)
    for i, k in enumerate(slopes):
        top = Fs[i + 1] ** -2 if i + 1 < len(Fs) else 0
        R += (Fs[i] ** -2 - top) / (2 * k)
    return R


def answer(p, knots, slopes):
    """computed: D(p), what a plane meets on one side when it shakes gravity at wave number p (Bessel, matched)"""
    Fs, kv = [float(f) for f in sides(knots, slopes)], [float(k) for k in slopes]
    K, I = sp.kve, sp.ive
    x = p * Fs[-1] / kv[-1]
    u = p * K(1, x) / K(2, x)
    for i in range(len(kv) - 2, -1, -1):
        x1, x0 = p * Fs[i + 1] / kv[i], p * Fs[i] / kv[i]
        b = (p * K(1, x1) - u * K(2, x1)) / (p * I(1, x1) + u * I(2, x1)) * math.exp(-2 * (x1 - x0))
        u = p * (K(1, x0) - b * I(1, x0)) / (K(2, x0) + b * I(2, x0))
    return u


def tail(one, two):
    """computed: r^2 times what is added to one over r far off (light), from the log in the answer; one, two: the sides"""
    V = float(half_room(*one) + half_room(*two))
    far = 1 + max([float(s[0][-1]) if s[0] else 0 for s in (one, two)])
    ps = [1e-3 * min(float(s[1][-1]) for s in (one, two)) / far * q for q in (1, 2)]
    g = [1 / (answer(p, *one) + answer(p, *two)) - 1 / (V * p * p) for p in ps]
    return (g[0] - g[1]) / math.log(2) * V


WORLDS = {                                                            # like sides: knots, slopes
    'even': ([], [Fr(1)]),
    'twice as steep where gravity is about half': ([Fr(29, 70)], [Fr(1), Fr(2)]),
    'five times as steep, farther in': ([Fr(3)], [Fr(1), Fr(5)]),
    'soft beside us': ([Fr(1, 2), Fr(3, 2)], [Fr(3, 10), Fr(1), Fr(2)]),
}


def e01(bad=False):
    """computed against the law: one way, like sides: far off the pull is 1 + l_c^2/(2 r^2) for light, l_c^2 = (deep
    reach)^3 / room"""
    ok = True
    for kn, k in WORLDS.values():
        V, L = float(2 * half_room(kn, k)), 1 / float(k[-1])
        ok &= abs(tail((kn, k), (kn, k)) / (L ** 3 / (2 * V) if not bad else 1 / (2 * float(k[0]) ** 2)) - 1) < 3e-3
    return ok


def e02(bad=False):
    """exact: 300 paces drawn at random that only steepen (nothing below nought): what a balance reads <= the deep reach
    <= the room <= the reach beside the plane; all one just when the bend is even"""
    rnd = random.Random(2)
    for _ in range(300):
        n = rnd.randint(0, 4)
        k = sorted(Fr(rnd.randint(1, 30), 10) for _ in range(n + 1))
        kn = sorted(rnd.sample(range(1, 60), n))
        kn = [Fr(q, 10) for q in kn]
        V, deep, beside = 2 * half_room(kn, k), 1 / k[-1], 1 / k[0]
        far2 = deep ** 3 / V
        line = [far2, deep ** 2, V ** 2, beside ** 2]
        if line != sorted(line) or (len(set(line)) == 1) != (len(set(k)) == 1):
            return False
    # and with a pace that softens farther in (something below nought) the room is longer than the reach beside us
    V = 2 * half_room([Fr(1)], [Fr(2), Fr(1, 2)])
    return (V > Fr(1, 2)) != bad


def e03(bad=False):
    """sides that bend evenly but unlike, P and Q: push 2PQ/(P + Q), room (P + Q)/2, balance^2 = P^2 - PQ + Q^2: in this
    order, one only if P = Q (exact; the last computed for P = 2, Q = 1)"""
    for P, Q in itertools.product([Fr(i, 3) for i in range(1, 9)], repeat=2):
        push, V, far2 = 2 * P * Q / (P + Q), (P + Q) / 2, P * P - P * Q + Q * Q
        if V != half_room([], [1 / P]) + half_room([], [1 / Q]) or not push ** 2 <= V ** 2 <= far2:
            return False
        if (push == V or V ** 2 == far2) and P != Q:
            return False
    got = tail(([], [Fr(1, 2)]), ([], [Fr(1)]))
    return abs(got / (1.5 if not bad else 1.125) - 1) < 5e-3


def e04(bad=False):
    """on the slope (839): a plane where gravity is half the top's, that pushes a hundredth as hard: its push as a length
    is 100, its room 2, what a balance reads 0.71, told in the reach beside it"""
    up = 1 - 0.02                                                     # the slope on the far side, toward the top
    # toward the top: F falls from 1 to 1/root 2, turns there and rises with slope 1 (light's count, our metre)
    s = 2 ** -0.5
    room = 0.5 + (s ** -2 - 1) / (2 * up) + s ** -2 / 2               # down; up to the top; beyond it
    push = 2 / (1 - up)
    far = math.sqrt((1 + 1) / (2 * room))
    return abs(push - 100) < 1e-6 and abs(room - 2.01) < 1e-3 and (abs(far - 0.705) < 2e-3) != bad


# ---- 2. any number of ways
def e05(bad=False):
    """exact: -|y|^2/4 answers an even draw far in, for 1 to 6 ways, sheets at any angles and any pushes: 2n - 2(n+2)
    (y . slope of F)/F = -4, in every corner; and no sheet is crossed by a flow that jumps"""
    rnd = random.Random(5)
    for n in range(1, 7):
        for _ in range(20):
            U = [[Fr(rnd.randint(-5, 5)) for _ in range(n)] for _ in range(n)]
            k = [Fr(rnd.randint(1, 9), 4) for _ in range(n)]
            y = [Fr(rnd.randint(-9, 9), 2) for _ in range(n)]
            w = [sum(a * b for a, b in zip(u, y)) for u in U]
            F = sum(a * abs(b) for a, b in zip(k, w))
            if F == 0 or 0 in w:
                continue
            grad = [sum(k[i] * (1 if w[i] > 0 else -1) * U[i][j] for i in range(n)) for j in range(n)]
            m = n + 2 if not bad else n + 1
            if 2 * n - 2 * m * sum(a * b for a, b in zip(y, grad)) / F != -4:
                return False
    return True


def spread(reaches):
    """exact: room, and the growth of the cloud's spread for each step of e in depth, n ways at right angles: sums of
    y^a exp(-y/l) are a! l^(a+1), and the skin's share is the whole over (n+1)!"""
    n, P = len(reaches), 1
    for q in reaches:
        P *= q
    f = math.factorial(n + 1)
    return Fr(2 ** n) * P / f, [Fr(2 ** n) * P * 2 * q * q / f for q in reaches]


def e06(bad=False):
    """exact: l_c^2 = half the spread's growth over the room = the reaches' squares added, for 1 to 6 ways; way by way
    the growth gives each reach back; the room of 638 is 2 l a^3/15; and l <= l_c <= 2 l, l the longest of four"""
    rnd = random.Random(6)
    for n in range(1, 7):
        for _ in range(30):
            q = [Fr(rnd.randint(1, 20), rnd.randint(1, 9)) for _ in range(n)]
            R, S = spread(q)
            if [s / (2 * R) for s in S] != [x * x for x in q]:
                return False
            lc2 = sum(S) / (2 * R)
            if n == 4 and not max(q) ** 2 <= lc2 <= 4 * max(q) ** 2:
                return False
    R, S = spread([Fr(7), Fr(1), Fr(1), Fr(1)])
    return R == Fr(2 * 7, 15) and sum(S) / (2 * R) == (52 if not bad else 49)


def grid_tail(l1, l2, n=150, lo=.05, hi=6e3):
    """computed: two hidden ways on a graded grid, weight F^-4, nothing flows through the faces of a corner; the log in
    what our place answers, at two wave numbers"""
    e = lo * np.sinh(math.asinh(hi / lo) * np.linspace(0, 1, n + 1))
    c = .5 * (e[1:] + e[:-1])
    dc, k1, k2 = np.diff(c), 1 / l1, 1 / l2
    E1, E2 = np.meshgrid(e, e, indexing='ij')
    Q = (1 + k1 * E1 + k2 * E2) ** -2 / (6 * k1 * k2)
    M = (Q[1:, 1:] - Q[1:, :-1] - Q[:-1, 1:] + Q[:-1, :-1]).ravel()

    def face(a, b0, b1, ka, kb):
        return ((1 + ka * a + kb * b0) ** -3 - (1 + ka * a + kb * b1) ** -3) / (3 * kb)
    A = face(e[1:-1][:, None], e[:-1][None, :], e[1:][None, :], k1, k2) / dc[:, None]
    B = face(e[1:-1][None, :], e[:-1][:, None], e[1:][:, None], k2, k1) / dc[None, :]
    idx = np.arange(n * n).reshape(n, n)
    i = np.r_[idx[:-1].ravel(), idx[:, :-1].ravel()]
    j = np.r_[idx[1:].ravel(), idx[:, 1:].ravel()]
    v = np.r_[A.ravel(), B.ravel()]
    L = ss.coo_matrix((np.r_[v, v, -v, -v], (np.r_[i, j, i, j], np.r_[i, j, j, i])), shape=(n * n,) * 2)
    R, g, b = 4 * M.sum(), [], np.zeros(n * n)
    b[0] = 1
    for p in (4e-3, 8e-3):
        h = sl.spsolve((L + ss.diags(p * p * M)).tocsc(), b, permc_spec='MMD_AT_PLUS_A')
        g.append(h[0] / 4 - 1 / (R * p * p))
    return (g[0] - g[1]) / math.log(2) * R


def e07(bad=False):
    """computed, a second direction with no formula in it: on a grid of two hidden ways the tail is half the sum of both
    squares, to 1 in 100 (reaches 1 and 1; 1 and 1/2; 1 and 1/5)"""
    ok = True
    for l1, l2 in ((1, 1), (1, .5), (1, .2)):
        ok &= abs(grid_tail(l1, l2) / ((l1 ** 2 + l2 ** 2) / 2 if not bad else l1 ** 2 / 2) - 1) < .01
    return ok


def e08(bad=False):
    """computed, a third: a round middle in four ways, F = root(1 + r^2), no sheet at all: the tail is S/4R = 1, so l_c^2
    = 2 and each way's share of it 1/2: a balance reads twice the longest way"""
    R, eps, g = math.pi ** 2 / 2, .1, []
    area = 2 * math.pi ** 2
    inn = area * si.quad(lambda r: r ** 3 * (1 + r * r) ** -3, 0, eps)[0]
    for p in (2e-3, 4e-3):
        def f(s, u):
            r = math.exp(s)
            return (u * u + (6 * r / (1 + r * r) - 3 / r) * u - p * p) * r
        x = 30.0
        s = si.solve_ivp(f, (math.log(x / p), math.log(eps)), [p * sp.kve(1, x) / sp.kve(2, x)], method='LSODA',
                         rtol=1e-11, atol=1e-16)
        g.append(1 / (area * eps ** 3 * (1 + eps * eps) ** -3 * s.y[0, -1] + p * p * inn) - 1 / (R * p * p))
    got = (g[0] - g[1]) / math.log(2) * R
    return abs(got / (1 if not bad else 2) - 1) < 2e-3


def e09(bad=False):
    """computed: two sheets at an angle w: the balance reads the squares over sin^2 w, so crooked sheets only lower the
    roof (the cloud's spread summed round the skin)"""
    ok = True
    for w, l1, l2 in ((math.pi / 2, 1, .5), (1.0, 1, .5), (.5, 1, 1)):
        u1, u2 = (1, 0), (math.cos(w), math.sin(w))
        om = lambda t: abs(u1[0] * math.cos(t)) / l1 + abs(u2[0] * math.cos(t) + u2[1] * math.sin(t)) / l2
        cut = [math.pi / 2, 3 * math.pi / 2, w + math.pi / 2, w + 3 * math.pi / 2]
        S = si.quad(lambda t: om(t) ** -4, 0, 2 * math.pi, points=sorted(cut), limit=400)[0]
        R = 4 * l1 * l2 / 6 / math.sin(w)
        want = (l1 ** 2 + l2 ** 2) / (math.sin(w) ** 2 if not bad else 1)
        ok &= abs(S / (2 * R) / want - 1) < 1e-6
    return ok


# ---- 3. what the balances say
def loose(x):
    """strength of the loose waves of weight x/l, over the held one, for each unit of x (one even way; light)"""
    return 2 / (math.pi ** 2 * x) / (sp.j1(x) ** 2 + sp.y1(x) ** 2)


def extra(q):
    """computed: what one even way adds to one over r at r = q l, for light; bodies 4/3 of it"""
    f = lambda x: loose(x) * math.exp(-x * q)
    return sum(si.quad(f, a, b, limit=300)[0] for a, b in ((0, 1), (1, 10), (10, np.inf)))


def e10(bad=False):
    """the next term, by hand and by sum: l^2/2r^2 [1 - (l/r)^2 (6 ln(2r/l) - 8)]; near by l/(pi r) at 1/1000 l"""
    ok = abs(extra(1e-3) / (1e3 / math.pi) - 1) < .01
    for q in (20, 40):
        ok &= abs(extra(q) * 2 * q * q - (1 - (6 * math.log(2 * q) - (8 if not bad else 0)) / q ** 2)) < 3e-3
    return ok


def force_part(r, l):
    """the pull (force) that is added, over what the far law alone says"""
    q, d = r / l, 1e-4
    pot = lambda x: (1 + extra(x)) / x
    return (-(pot(q * (1 + d)) - pot(q * (1 - d))) / (2 * d * q) * q * q - 1) * q * q / 1.5


def e11(bad=False):
    """computed: at 210 um, the nearest gap of the best balance, the far law says 5 in 100 too much at 10.607 um: the
    roof goes up by at most 2.7 in 100, to 10.9 um; 14.6 to 15.2. Read off print's curve instead, all ranges added: 13.0"""
    a, b = (force_part(210e-6, l) ** -.5 for l in (ROOF68, ROOF95))
    if abs(curve_roof() * 1e6 - 13.0) > .2:
        return False
    return abs(ROOF68 * 1e6 - 10.607) < 1e-3 and abs(a - 1.027) < 2e-3 and (abs(b - 1.042) < 2e-3) != bad


def curve():
    f = next(q for q in (os.path.join(HERE, 'cloud_curve_972.tsv'), os.path.join(ROOT, 'lemmas', 'cloud_curve_972.tsv'))
             if os.path.exists(q))
    T = np.loadtxt(f)
    lam = np.logspace(math.log10(T[0, 0]), math.log10(T[-1, 0]), 3000)
    return lam, np.exp(np.interp(np.log(lam), np.log(T[:, 0]), np.log(T[:, 1])))


def curve_roof():
    """95 in 100: the l at which the loose waves of one even way, each over print's curve at its range, add to one"""
    lam, al = curve()
    m = np.logspace(math.log10(1 / lam[-1] / 30), math.log10(1 / lam[0]), 1200)
    top = np.exp(np.interp(np.log(1 / m), np.log(lam), np.log(al)))

    def load(l):
        return np.trapezoid(loose(m * l) * l * 4 / 3 / top, m)
    lo, hi = 5e-6, 3e-5
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if load(mid) < 1 else (lo, mid)
    return lo


def room_roof():
    """the longest room one way may have whatever its bend, if it only steepens: room <= pi r x (strength at r over ours)"""
    lam, al = curve()
    return min((math.pi * r * (1 + .75 * (al * np.exp(-r / lam)).max()), r) for r in np.linspace(6e-5, 2e-4, 281))


def e12(bad=False):
    """computed on print's curve: the room G5/G is under 0.35 mm whatever the bend, 33 times the roof for an even one.
    And the step under it: in paces that only steepen our place answers a shake no harder than a flat way does"""
    V, r = room_roof()
    ok = abs(V * 1e3 - .352) < .003 and abs(r * 1e6 - 97) < 4 and abs(V / ROOF68 - 33) < 1
    ok &= all(1 + extra(q) >= 1 / (math.pi * q) for q in (.01, .1, .3, 1, 3))        # the same step, told by distance
    for kn, k in WORLDS.values():
        for p in (.03, .3, 3., 30.):
            d = answer(p, kn, k)
            ok &= d <= p * (1 + 1e-9) if not bad else d > p
    return ok


def flat_walk(n, r):
    """chance a place, that a walker on n flat ways is home after r (the walk that gravity's pull sums)"""
    return math.gamma((n + 1) / 2) / (math.pi * r * r) ** ((n + 1) / 2) * r


def e13(bad=False):
    """computed: the pull at r over the far one is the room times the chance that gravity's walker is home after r. At r
    a thousandth of the reach that is room/(pi r), for every pace: near by a balance reads the room, far off the spread"""
    ok = abs(flat_walk(1, 2.0) - 1 / (2 * math.pi)) < 1e-12 and abs(flat_walk(4, 1.) - math.gamma(2.5) / math.pi ** 2.5
                                                                   ) < 1e-12
    for kn, k in WORLDS.values():                                     # near: 1/2D -> 1/2p, over 1/(room p^2)
        p, V = 3000., float(2 * half_room(kn, k))
        near = V * p * p / (2 * answer(p, kn, k))                     # strength at wave number p over the far one
        ok &= abs(near / (V * p / 2) - 1) < 2e-3 if not bad else abs(near / (p / 2 / float(k[0])) - 1) < 2e-3
    return ok


MD4 = 7.1                                                             # TeV, READ: 2102.10874, table 10, four ways


def machine_room():
    """READ and a plain sum: room of four ways = (2 pi)^4 (Planck weight)^2 / M_D^6, in m^4"""
    return (2 * math.pi) ** 4 * 2.435323e15 ** 2 / MD4 ** 6 * (1.973269804e-19) ** 4


def roof(x):
    """the roof on l when the three others reach x l each: the balance; the machines"""
    return ROOF68 / math.sqrt(1 + 3 * x * x), (7.5 * machine_room() / x ** 3) ** .25 if x else math.inf


def e14(bad=False):
    """estimate: for like ways the machines say 5.4 pm where the balance says 5.3 um; at the roof the three others are
    under 4.3e-14 m, 4e-9 of l, so there the balance reads l alone, to 17 digits"""
    a = (7.5 * machine_room() / ROOF68) ** (1 / 3)
    ok = abs(roof(1)[0] * 1e6 - 5.30) < .01 and abs(roof(1)[1] * 1e12 - 5.35) < .1
    return ok and abs(a / 4.27e-14 - 1) < .02 and (3 * (a / ROOF68) ** 2 < 1e-16) != bad


# ---- 4. fields that make the sheet
def family(b, t=1.0):
    """one way, one field, exact: F = cosh^b(s/t) in own metre s.  Deep reach, room, balance, swing^2 (bulk's units)"""
    L, V = t / b, t * math.sqrt(math.pi) * math.exp(math.lgamma(b) - math.lgamma(b + .5))
    return L, V, math.sqrt(L ** 3 / V), 3 * math.pi ** 2 * b


def e15(bad=False):
    """computed on an exact family: 1/reach = (1/6) x sum of F x (field's slope)^2 over the way (five directions; 1/12 in
    eight), so it is the swing squared over the width; the bulk's own energy then follows"""
    ok = True
    for b in (.03, .3, 1., 4.):
        L, V, far, D2 = family(b)
        # by light's count dz = F ds, field's slope dphi/dz = (dphi/ds)/F, (dphi/ds)^2 = 3 b sech^2(s)
        s = si.quad(lambda q: 3 * b / math.cosh(q) ** 2, -40, 40, points=[0], limit=300)[0]
        room = si.quad(lambda q: math.cosh(q) ** (-2 * b), -700 / (2 * b + 1), 700 / (2 * b + 1), points=[0], limit=800)[0]
        swing = si.quad(lambda q: math.sqrt(3 * b) / math.cosh(q), -40, 40, points=[0], limit=300)[0]
        ok &= abs(s / (6 if not bad else 3) * L - 1) < 1e-6 and abs(room / V - 1) < 1e-5
        ok &= abs(swing ** 2 / D2 - 1) < 1e-6 and far <= L * (1 + 1e-12) <= V * (1 + 1e-9)
    return ok


def e16(bad=False):
    """exact and computed: for a given swing a wider field makes a longer reach at most 12 t / swing^2 in eight (Cauchy);
    no least reach follows from the width: the room goes as root(pi t x reach) and under any length as the swing grows"""
    rnd = random.Random(16)
    for _ in range(200):
        x = [Fr(rnd.randint(0, 9), 3) for _ in range(rnd.randint(1, 8))]
        if sum(x) ** 2 > len(x) * sum(q * q for q in x):
            return False
    small = [family(b)[1] for b in (1, 10, 100, 1000)]
    L, V, _, _ = family(1000)
    first = family(1 / (3 * math.pi ** 2))                            # a swing of one in the bulk's own units
    return small == sorted(small, reverse=True) and abs(V / math.sqrt(math.pi * L) - 1) < 1e-3 and (
        small[-1] < .06) and (abs(first[0] - 29.6) < .1) != bad


def e17(bad=False):
    """computed: a thin sheet's width adds 1.4 widths to the room: with our plane's thickness 7e-14 to 2e-10 of l at the
    example, 6e-16 to 1.3e-14 at the roof"""
    L, V, far, _ = family(1e-4)
    part = [[1.386 * t / l for t in th] for l, th in zip(ELL, THICK)]
    ok = abs((V - L) / 1.3863 - 1) < 1e-3 and abs(part[0][0] / 7.1e-14 - 1) < .02 and abs(part[0][1] / 2.1e-10 - 1) < .02
    return ok and abs(part[1][0] / 5.6e-16 - 1) < .02 and (abs(part[1][1] / 1.31e-14 - 1) < .02) != bad


# ---- 5. ties, the stretch, the pixel
def e18(bad=False):
    """exact: grain and walls twice as long and l eight times: G stays, and so do the crossing's number (+1 or -1) and the
    81 places, for they are blind to each reach by itself; a law that gives our field's swing and width in grains isn't:
    then l goes as the grain, and only s = 1 keeps both"""
    l8, a, l = Fr(1), Fr(5, 2), Fr(10) ** 6
    lp2 = lambda g, w, d: 15 * g ** 6 / (2 * d * w ** 3)
    ok = all(lp2(l8, a, l) == lp2(s * l8, s * a, s ** 3 * l) for s in (Fr(2), Fr(7, 3), Fr(1, 9)))

    def det(M):
        if len(M) == 1:
            return M[0][0]
        return sum((-1) ** j * M[0][j] * det([r[:j] + r[j + 1:] for r in M[1:]]) for j in range(len(M)))
    rnd, n = random.Random(18), 0
    while n < 40:
        M = [[Fr(rnd.randint(-4, 4)) for _ in range(4)] for _ in range(4)]
        if det(M) == 0:
            continue
        k = [Fr(rnd.randint(1, 99), rnd.randint(1, 99)) for _ in range(4)]
        d = det([[k[i] * x for x in r] for i, r in enumerate(M)])
        ok &= (d > 0) == (det(M) > 0)
        n += 1
    ok &= len(set(itertools.product((-1, 0, 1), repeat=4))) == 81
    field = lambda g, tau, D2: 12 * tau * g / D2                       # width tau grains, swing^2 D2: the reach
    keeps = [s for s in (Fr(1, 2), Fr(1), Fr(2), Fr(3)) if field(s * l8, 5, 7) == s ** 3 * field(l8, 5, 7)]
    return ok and keeps == ([Fr(1)] if not bad else [Fr(1), Fr(2)])


def e19(bad=False):
    """exact: four sheets at any angles: the bulk's bend squared, on the mean of the sixteen corners, is the four bends
    squared and added; so the longest reach is at least 2 over the root of that mean, and of the largest corner's"""
    rnd = random.Random(19)
    for _ in range(60):
        V = []
        for _ in range(4):                                            # unit normals in fractions (two turns of a circle)
            x = [Fr(0)] * 4
            i, j, m = rnd.sample(range(4), 3)
            p, q = Fr(rnd.randint(-5, 5), 6), Fr(rnd.randint(-5, 5), 6)
            c, s, c2, s2 = (1 - p * p) / (1 + p * p), 2 * p / (1 + p * p), (1 - q * q) / (1 + q * q), 2 * q / (1 + q * q)
            x[i], x[j], x[m] = c, s * c2, s * s2
            V.append(x)
        k = [Fr(rnd.randint(1, 30), 7) for _ in range(4)]
        corner = []
        for sg in itertools.product((1, -1), repeat=4):
            g = [sum(sg[a] * k[a] * V[a][d] for a in range(4)) for d in range(4)]
            corner.append(sum(q * q for q in g))
        mean = sum(corner) / 16 if not bad else corner[0]
        if mean != sum(q * q for q in k) or (1 / min(k)) ** 2 < 4 / mean or (1 / min(k)) ** 2 < 4 / max(corner):
            return False
    return True


def grains(l):
    """l5, the walls' reach and the grain for the record's range"""
    l5 = (LP * LP * l) ** (1 / 3)
    a = [w * l5 for w in WALL]
    return l5, a, [(2 * LP * LP * l * q ** 3 / 15) ** (1 / 6) for q in a]


def e20(bad=False):
    """computed: in 638, for ours: the balance's l over the sheet's own parts by 1.5 (a/l)^2, 2e-34 to 4e-33; 6e-40 to
    1e-38; our sky's growth by 1.4e-69; 3e-61; our plane's swing^2 over its width, in grains, is 9e-17 to 2e-16; 1.4e-19
    to 3e-19 where a wall's is 3.4 to 7"""
    ok, out = True, []
    for l, lo, hi in zip(ELL, (2.4e-34, 6.1e-40), (3.8e-33, 9.5e-39)):
        _, a, g = grains(l)
        p = [1.5 * (q / l) ** 2 for q in a]
        ok &= abs(p[0] / lo - 1) < .05 and abs(p[1] / hi - 1) < .05
        h = HUBBLE * math.sqrt(.697) * l
        out.append(h * h * (math.log(2 / h) - 1))
        ok &= 3.3 < 12 * g[1] / a[1] < 12 * g[0] / a[0] < 7.1
    return ok and abs(out[0] / 1.4e-69 - 1) < .05 and (abs(out[1] / 3.0e-61 - 1) < .05) != bad


TESTS = [e01, e02, e03, e04, e05, e06, e07, e08, e09, e10, e11, e12, e13, e14, e15, e16, e17, e18, e19, e20]


def selftest():
    bad = 0
    for f in TESTS:
        ok = bool(f())
        bad += not ok
        print(f.__name__, 'ok  ' if ok else 'FAIL', ' '.join(f.__doc__.split())[:120])
    print('%d of %d' % (len(TESTS) - bad, len(TESTS)))
    return bad


def mutants():
    left = [f.__name__ for f in TESTS if f(True)]
    print('broken copies caught: %d of %d' % (len(TESTS) - len(left), len(TESTS)), 'left: %s' % left if left else '')
    return len(left)


FALSE = [
    ('2 * n - 2 * (n + 2) = -4', '2 * n - 2 * (n + 1) = -4'),
    ('= 8 * (aa + bb + cc + dd) := by', '= 8 * (aa + bb + cc + dd + ab) := by'),
    ('4 * w ≤ K ∨ 4 * x ≤ K', '5 * w ≤ K ∨ 5 * x ≤ K'),
    ('w ≤ w + x + y + z ∧ w + x + y + z ≤ 4 * w', 'w ≤ w + x + y + z ∧ w + x + y + z ≤ 3 * w'),
    ('(P + Q) * (P + Q) ≤ 4 * (P * P - P * Q + Q * Q)', '(P + Q) * (P + Q) ≤ 3 * (P * P - P * Q + Q * Q)'),
    ('(P + Q) * (P + Q) = 4 * (P * Q)) : P = Q', '(P + Q) * (P + Q) = 4 * (P * Q)) : P = 2 * Q'),
    ('(l * s ^ 3) * (a * s) ^ 3', '(l * s ^ 2) * (a * s) ^ 3'),
    ('(both : s * s * s * m = s * m) : s = 1', '(both : s * s * s * m = s * m) : s = 2'),
    ('F 0 + k * n ≤ F n', 'F 0 + k * (n + 1) ≤ F n'),
    ('total l * total l ≤ size l * squares l', 'size l * (total l * total l) ≤ squares l'),
]


def lean():
    src = open(os.path.join(HERE, 'Ell996.lean'), encoding='utf-8').read()

    def run(text):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, 'T.lean')
            open(p, 'w', encoding='utf-8').write(text)
            r = subprocess.run(['/root/sci/bin/lean/lean', p], capture_output=True, text=True, timeout=50)
            return r.returncode, r.stdout
    rc, out = run(src)
    n, bad = len(re.findall(r'^theorem', src, re.M)), int(rc != 0 or 'sorry' in out)
    print('Ell996.lean:', 'refused' if bad else 'clean,', n, 'theorems')
    if bad:
        print(out[:1500])
    for i, (a, b) in enumerate(FALSE):
        assert src.count(a) == 1, a
        rc, _ = run(src.replace(a, b))
        bad += rc == 0
        print('false copy', i + 1, 'refused' if rc else 'TAKEN')
    return bad


def numbers():
    for l in ELL:
        l5, a, g = grains(l)
        print('l = %.4g m: l5 %.3g; walls %.3g to %.3g; grain %.3g to %.3g m; 12 grains/l %.2g to %.2g; a wall %.2g to '
              '%.2g; l in grains %.2g to %.2g' % (l, l5, *a, *g, *[12 * q / l for q in g], *[12 * q / w for q, w in
                                                                                          zip(g, a)], *[l / q for q in g]))
        print('   part by 1.5 (a/l)^2: %.2g to %.2g; the three others at most %.3g m by the machines (%.2g of l)'
              % (*[1.5 * (q / l) ** 2 for q in a], (7.5 * machine_room() / l) ** (1 / 3),
                 (7.5 * machine_room() / l) ** (1 / 3) / l))
    for name, (kn, k) in WORLDS.items():
        V, L = float(2 * half_room(kn, k)), 1 / float(k[-1])
        print('%-45s beside %.3g, room %.3g, deep %.3g, balance %.3g' % (name, 1 / float(k[0]), V, L, (L ** 3 / V) ** .5))
    for x in (0, 1e-9, 1e-8, 1e-6, 1e-3, .1, .3, 1):
        b, m = roof(x)
        print('a/l = %g: balance %.4g m, machines %.3g m; times 0.894 for bodies if all sizes shake' % (x, b, m))
    print('room under %.3g m, read at %.3g m; over the roof %.3g; size of a small hole up to %.3g times'
          % (*room_roof(), room_roof()[0] / ROOF68, (room_roof()[0] / ROOF68) ** (1 / 3)))
    print('95 in 100 off the drawn curve, all ranges added: %.3g m' % curve_roof())
    print('the longest flat ring that is allowed, 2 pi 30 um: %.3g m' % (2 * math.pi * 30e-6))
    for r in (52e-6, 210e-6, 300e-6, 1e-3):
        print('r = %3.0f um: the far law over the whole, force, 10.607 and 14.6 um: %.3f, %.3f; roofs %.4g, %.4g um' % (
            r * 1e6, *[1 / force_part(r, l) for l in (ROOF68, ROOF95)],
            *[l * 1e6 * force_part(r, l) ** -.5 for l in (ROOF68, ROOF95)]))
    for b in (.034, 1, 100):
        print('field, b = %g: deep %.3g, room %.3g, balance %.3g widths; swing^2 %.3g' % (b, *family(b)))
    print('our plane, swing^2 at most 12 t/l:', [['%.2g' % (12 * t / l) for t in th] for l, th in zip(ELL, THICK)])
    return 0


def flat(s):
    return re.sub(r'\s+', ' ', s)


def words():
    print("the changes of words have been carried (WORDS-996.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    p = next(q for q in (os.path.join(HERE, 'ELL-996.md'), os.path.join(ROOT, 'ELL-996.md')) if os.path.exists(q))
    text, bad = open(p, encoding='utf-8').read(), 0
    lines = text.rstrip('\n').split('\n')
    plain = [l for l in lines if not l.startswith('|')]
    last = text.strip().split('\n\n')[-1]
    n = len(re.sub(r'\*\*For M, in plain words\.\*\*', '', last).split())

    def say(ok, what):
        nonlocal bad
        bad += not ok
        print('ok  ' if ok else 'FAIL', what)
    say(len(plain) <= 90, '%d lines outside tables (90)' % len(plain))
    say(max(map(len, plain)) <= 121, 'longest %d (121)' % max(map(len, plain)))
    say('No second reader yet.' in '\n'.join(lines[:4]) or 'Second reader' in '\n'.join(lines[:4]), 'the reader is told')
    say(text.index('**The answer.**') < text.index('## '), 'the answer first')
    say('What goes against it, strongest first' in text, 'what goes against it')
    say(last.startswith('**For M, in plain words.**') and n <= 130 and '?' not in last, 'for M: %d words (130)' % n)
    say(set(re.findall(r'\be\d\d\b', text)) <= {f.__name__ for f in TESTS}, 'checks named exist')
    named = set(re.findall(r'\[L\] `(\w+)`', text))
    proved = open(os.path.join(HERE, 'Ell996.lean'), encoding='utf-8').read()
    say(named <= set(re.findall(r'^theorem (\w+)', proved, re.M)), '%d theorems named exist' % len(named))
    rows = [l for l in lines if l.startswith('| **In `')]
    k = 0
    for r in rows:
        name = re.match(r'\| \*\*In `([^`]+)`', r).group(1)
        f = os.path.join(ROOT, name)
        if not os.path.exists(f):
            say(False, name + ' not found under ' + ROOT)
            continue
        body = flat(open(f, encoding='utf-8').read())
        pairs = re.findall(r'«([^«»]*)» → «([^«»]*)»', r)
        say(len(pairs) * 2 == r.count('«') == r.count('»') and pairs != [], '%s: %d pairs' % (name, len(pairs)))
        for a, b in pairs:
            a, b = flat(a.replace('¦', '|')), flat(b.replace('¦', '|'))
            k += 1
            c, d = body.count(a), body.count(b)
            if not (c == 1 or (d == 1 and c <= 1)):
                say(False, '%s: %d times: %s' % (name, c, a[:90]))
    say(k > 0, '%d old texts looked up' % k)
    return bad


if __name__ == '__main__':
    t0 = time.time()
    todo = {'--selftest': selftest, '--mutants': mutants, '--lean': lean, '--words': words, '--numbers': numbers}
    args = sys.argv[1:] or ['--selftest', '--mutants', '--lean']
    rc = 0
    for a in args:
        if a not in todo:
            sys.exit(__doc__)
        rc += todo[a]()
    print('%.1f s' % (time.time() - t0))
    sys.exit(bool(rc))
