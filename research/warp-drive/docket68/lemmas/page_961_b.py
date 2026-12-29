#!/usr/bin/env python3
"""PAGE-961-B (item 961, direction B): the four crossing sheets, worked from the laws of charge alone.

Own code; nothing imported from the record.
exact:    b01 to b09, b11, b13 to b16, b18, b21;   computed: b10, b12, b17;   estimate: b19
READ (numbers taken over): reach 1.5; 6 l5 and l8^6 = (2/15) a^3 l5^3 (SIGMA-638, GAPS-8D-727); our plane's thickness
      4e-22; 4e-20 m (FIELDS-885); the bound's formula (1509.06374, eq. 25)
Every sum on the bulk takes one arrangement, held fixed for the sum.
Run: --selftest | --mutants | --words [PAGE] | --lint PAGE | --lean FILE"""
import itertools
import math
import os
import re
import subprocess
import sys
import tempfile
import time
from fractions import Fraction as F

import numpy as np

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
DOC = os.path.dirname(HERE[:-1]) + "/"
D = 8
LP = 1.616255e-35                                                       # m
ELL = (0.667e-9, 10.607e-6)
L5 = tuple((LP * LP * x) ** (1 / 3) for x in ELL)
K8 = 8 * math.pi                                                        # kappa^2 in grains (l8^6 = G8)
SIGNS = lambda n: list(itertools.product((1, -1), repeat=n))


def near(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(abs(b), 1e-300)


def rank(rows):
    m = [[F(x) for x in r] for r in rows]
    r = 0
    for c in range(len(m[0])):
        p = next((i for i in range(r, len(m)) if m[i][c] != 0), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        m[r] = [x / m[r][c] for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c] != 0:
                f = m[i][c]
                m[i] = [x - f * y for x, y in zip(m[i], m[r])]
        r += 1
    return r


# ---------------------------------------------------------------------------------- 1. sheets as charged things
def b01(bad=False):
    """sixteen rooms with one constant: 10 of 10 unknowns (4 offsets, 6 products of two charges) must be nought"""
    rows = []
    for s in SIGNS(4):
        rows.append([1] + list(s) + [s[i] * s[j] for i in range(4) for j in range(i + 1, 4)])
    if bad:
        rows = [r for r, s in zip(rows, SIGNS(4)) if s[0] == s[1]]
    base = rows[0]
    diff = [[x - y for x, y in zip(r, base)][1:] for r in rows[1:]]
    return rank(diff) == 10, rank(diff)


def b02(bad=False):
    """one form for all: tried charges -3 to 3 on two sheets and any offset in quarters: alike only if one is nought"""
    hit = []
    for q1, q2 in itertools.product(range(-3, 4), repeat=2):
        for c in range(-24, 25):
            e = {(F(c, 4) + F(s1 * q1 + s2 * q2, 2)) ** 2 for s1, s2 in SIGNS(2)}
            if len(e) == 1:
                hit.append((q1, q2))
    ok = all(q1 * q2 == 0 for q1, q2 in hit) and (1, 0) in hit
    # two forms: every pair of whole charges with offsets nought is alike
    two = all(len({F(s1 * q1, 2) ** 2 + F(s2 * q2, 2) ** 2 for s1, s2 in SIGNS(2)}) == 1
              for q1, q2 in itertools.product(range(-3, 4), repeat=2))
    if bad:
        two = all(len({(F(s1 * q1, 2) + F(s2 * q2, 2)) ** 2 for s1, s2 in SIGNS(2)}) == 1
                  for q1, q2 in itertools.product(range(-3, 4), repeat=2))
    return ok and two, len(set(hit))


def ricci_flatfactor(n, slope):
    """brute force, exact: Ricci tensor of (w.x + 1)^-2 eta in n directions at a spot, by jets of the metric"""
    import sympy as sp
    x = sp.symbols("x0:%d" % n)
    eta = [-1] + [1] * (n - 1)
    om = 1 + sum(s * y for s, y in zip(slope, x))
    g = sp.diag(*[e / om ** 2 for e in eta])
    gi = sp.diag(*[e * om ** 2 for e in eta])
    G = [[[sum(gi[a, d] * (sp.diff(g[d, b], x[c]) + sp.diff(g[d, c], x[b]) - sp.diff(g[b, c], x[d])) for d in (a,)) / 2
           for c in range(n)] for b in range(n)] for a in range(n)]
    pt = {y: sp.Rational(i + 1, 7) for i, y in enumerate(x)}
    R = sp.zeros(n, n)
    for b in range(n):
        for c in range(b, n):
            e = sum(sp.diff(G[a][b][c], x[a]) - sp.diff(G[a][b][a], x[c]) for a in range(n)) + sum(
                G[a][a][d] * G[d][b][c] - G[a][c][d] * G[d][b][a] for a in range(n) for d in range(n))
            R[b, c] = e.subs(pt)
    return R, g.subs(pt)


def b03(bad=False):
    """a room of 638 with slope s: Ricci = -(n-1) s^2 g, by brute force in 4 and 5 directions; in 8: 7 (1/l^2 + 3/a^2)"""
    import sympy as sp
    ok = True
    for n in (4, 5):
        slope = [0] + [sp.Rational(k + 1, 3) for k in range(n - 1)]
        R, g = ricci_flatfactor(n, slope)
        lam = -(n - (2 if bad else 1)) * sum(s * s for s in slope)
        ok &= sp.simplify(R - lam * g) == sp.zeros(n, n)
    return ok, "Ricci"


def push(sa, sb):
    """a flat sheet's push where the slope goes from sa to sb: 6 (sb - sa) / kappa^2"""
    return (D - 2) * (sb - sa)


def depth(s2):
    """the constant's energy in a room whose slopes' squares add to s2: -21 s2 / kappa^2"""
    return -F((D - 1) * (D - 2), 2) * s2


def b04(bad=False):
    """a wall's push 12/(kappa^2 a); a flat sheet rests just if 7 x push x mean slope = how much deeper the room past it
    lies"""
    ok = push(-1, 1) == 12
    for a, b in ((-1, 1), (1, 3), (1, 2), (3, 5), (2, 7)):
        a, b = F(a), F(b)
        ok &= (D - (2 if bad else 1)) * push(a, b) * (a + b) / 2 == depth(a * a) - depth(b * b)
    return ok, 12


def plain_rows(first, maxq=6):
    """plain law, energy + n^2: a first sheet of `first` whole units, -first/2 to first/2.  Which single whole steps past
    it lead to a deeper room (so that a sheet that pushes outward could rest there)?"""
    n = F(first, 2)
    return [q for q in range(-maxq, maxq + 1) if q and (n + q) ** 2 < n ** 2]


def b05(bad=False):
    """one unit each: no whole step at all leads to a deeper room, so no sheet rests straight behind ours"""
    return plain_rows(2 if bad else 1) == [], plain_rows(1)


def b06(bad=False):
    """a first sheet of M units could have M/2 unlike ones behind it; but it can shed a like one, for the strip between
    lies deeper"""
    chain = []
    for M in (1, 2, 3, 4, 7):
        n, k = F(M, 2), 0
        while (n - 1) ** 2 < n ** 2 and n > 0:
            n -= 1; k += 1
        chain.append(k)
    shed = [(F(M, 2) - 1) ** 2 < F(M, 2) ** 2 for M in (1, 2, 3, 4, 7)]
    want = [0, 1, 1, 2, 3]
    return chain == want and shed == [bool(bad), True, True, True, True], chain


def b07(bad=False):
    """like sheets that cross come apart: the two rooms alike join, 4 rays of length 1 against 2 chords of root 2; unlike
    ones stand if a sheet with both charges costs at least root(T1^2 + T2^2)"""
    joined, cross = 2 * math.sqrt(2), 4.0
    ok = joined < cross
    # unlike: put a strip of length s and push Tb along the slant between two crossing sheets T1, T2; first order in s
    def gain(T1, T2, Tb, s=1e-6):
        # sheet 1 lies along x (rays to +-1,0), sheet 2 along y; the crossing splits into spots p and -p
        t = math.atan2(T2, T1); p = (s / 2 * math.cos(t), s / 2 * math.sin(t))
        ray = lambda T, e, q: T * math.hypot(e[0] - q[0], e[1] - q[1])
        new = ray(T1, (1, 0), p) + ray(T2, (0, 1), p) + ray(T1, (-1, 0), (-p[0], -p[1])) + ray(T2, (0, -1), (-p[0],
            -p[1]))
        return (new + Tb * s - 2 * T1 - 2 * T2) / s
    for T1, T2 in ((1, 1), (1, .3), (2, 5)):
        lim = math.hypot(T1, T2) * (0.9 if bad else 1)
        ok &= gain(T1, T2, lim * 1.001) > 0 > gain(T1, T2, lim * .999)
    # least push with charges that share nothing: a strip costs root(T1^2 + T2^2) both ways; at any lean but a right
    # angle
    # the two sheets pull harder than that on one of the two strips
    for T1, T2 in ((1, 1), (1, .3)):
        for lean in (90, 80, 60, 35):
            c = abs(math.cos(math.radians(lean)))
            pull = math.sqrt(T1 * T1 + T2 * T2 + 2 * T1 * T2 * c)
            ok &= (pull <= math.hypot(T1, T2) * (1 + 1e-9)) == (lean == 90)
    return ok, math.sqrt(2)


def b08(bad=False):
    """least push: a room's slope is its charge, so the rooms with our constant are our own 16 and all meet at one spot
    only (tried: 2,000 random heights, spots where all 8 rooms of three walls meet)"""
    rng = np.random.default_rng(1)
    S = np.array(SIGNS(3), float)
    n = 0
    A = np.hstack([S, -np.ones((8, 1))])
    ok = np.linalg.matrix_rank(A[:, :3] - A[0, :3]) == (2 if bad else 3)
    for _ in range(2000):
        w = rng.normal(size=3); H = rng.normal()
        c = S @ w - H                                               # heights that make all eight meet at w
        sol, res, rk, _s = np.linalg.lstsq(A, c, rcond=None)
        n += np.allclose(sol[:3], w)
    # rooms with our constant among all half-odd charges up to 7/2
    rooms = [m for m in itertools.product(range(-7, 8, 2), repeat=4) if sum(k * k for k in m) == 4]
    return ok and n == 2000 and len(rooms) == 16, len(rooms)


def b09(bad=False):
    """stability: among all rooms (four forms, whole steps from one half) none lies deeper than ours; in 729's kind of
    law a deeper one is always there"""
    here = 4
    ours = min(sum(k * k for k in m) for m in itertools.product(range(-9, 10, 2), repeat=4))
    rival = max(sum(k * k for k in m) for m in itertools.product(range(-9, 10, 2), repeat=4))
    if bad:
        ours = min(sum(k * k for k in m) for m in itertools.product(range(-8, 9, 2), repeat=4))
    return ours == here and rival > here, ours


# ---------------------------------------------------------------------------------- 2. the reach from charge
def factor(alpha2, p=7, d=8):
    """1509.06374, eq. 25: (alpha^2/2 + p (d-p-2)/(d-2)) T^2 <= e^2 q^2 M^(d-2)"""
    return F(alpha2) / 2 + F(p * (d - p - 2), d - 2)


def reach_floor(g, c2):
    """reach in grains from T = 12/(kappa^2 a) <= g / (root(c2) kappa), kappa^2 = 8 pi"""
    return 12 * math.sqrt(c2) / (math.sqrt(K8) * g)


def b10(bad=False):
    """the bound for a sheet in eight: factor -7/6 with no further field, so no bound; 2 with print's usual one: reach at
    least 3.39/g grains; the law of 729's kind: 2.59/g just at the least push"""
    ok = factor(0) == F(-7, 6) and factor(F(19, 3)) == 2 and factor(F(7, 3)) == 0
    ok &= near(reach_floor(1, 2), 3.385, 1e-3)
    # rival: constant's step from |n| to |n|+1 written as -e^2 n^2/2: e^2 = 168/(kappa^2 a^2)
    r = math.sqrt(168) / math.sqrt(K8)
    ok &= near(r, 2.585, 1e-3) and near(reach_floor(1, 2) / 10, .3385, 1e-3)
    if bad:
        ok &= factor(0) > 0
    return ok, (reach_floor(1, 2), r)


def b11(bad=False):
    """no top: for reach 2, 10, 1000 (grains) push, charge and bare constant can all be met, the least push kept"""
    ok = True
    for x in (2.0, 10.0, 1000.0):
        T = 12 / (K8 * x)
        g = T * math.sqrt(2 * K8)
        bare = -63 / (K8 * x * x) - 3 * g * g / 8
        ok &= near(bare + 3 * g * g / 8, -63 / (K8 * x * x)) and near(reach_floor(g, 2), x)
        ok &= bare < 0
    if bad:
        ok = reach_floor(.01, 2) < 100
    return ok, "free"


def grains(x):
    return x / (2 * x ** 3 / 15) ** (1 / 6)


def b12(bad=False):
    """the record's reach 1.5; 6 l5 is 1.7; 3.4 grains and asks a charge of 2.0; 1.0 or more; ten grains 0.34, a plane of
    reach l one of 3e-17; 2e-19 at the least"""
    lo, hi = grains(1.5), grains(6)
    ok = near(lo, 1.71, .01) and near(hi, 3.43, .01)
    ok &= near(reach_floor(1, 2) / lo, 1.98, .01) and near(reach_floor(1, 2) / hi, .99, .01)
    l8 = [((2 / 15) ** (1 / 6)) * math.sqrt(x * q * q) for x in (1.5, 6) for q in L5]
    plane = [reach_floor(1, 2) / (ELL[i] / ((2 / 15) ** (1 / 6) * math.sqrt(x) * L5[i])) for i in (0,
        1) for x in (1.5, 6)]
    over = [ELL[i] / (x * L5[i]) for i in (0, 1) for x in (6, 1.5)]                # a wall's push over our plane's
    ok &= near(min(over), 2e16, .05) and near(max(over), 5e19, .05)
    if bad:
        ok &= hi > 5
    return ok, (lo, hi, plane, over)


# ---------------------------------------------------------------------------------- 3. light and matter on the sheets
def clifford(n):
    """n anticommuting matrices with square one, 2^(n//2) wide"""
    X, Y, Z = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)
    k, out = n // 2, []
    for i in range(k):
        for P in (X, Y):
            m = np.eye(1)
            for j in range(k):
                m = np.kron(m, Z if j < i else P if j == i else np.eye(2))
            out.append(m)
    m = np.eye(1)
    for j in range(k):
        m = np.kron(m, Z)
    out.append(m)
    return out[:n]


def b13(bad=False):
    """matter at a crossing of four: 7 motions and 4 masses, 11 matrices, 32 wide, two kinds of the bulk's spinor;
    what is
    held is 2 wide, of one hand; one mass turned back leaves the other hand; one kind (16 wide) has room for 2 masses"""
    M = clifford(11)
    al, be = M[:7], M[7:]
    ok = all(np.allclose(M[i] @ M[j] + M[j] @ M[i], 2 * (i == j) * np.eye(32)) for i in range(11) for j in range(11))
    hand = -1j * al[0] @ al[1] @ al[2]
    seen = []
    for t in ((1, 1, 1, 1), (1, -1, 1, 1), (1, -1, -1, 1)):
        P = np.eye(32, dtype=complex)
        for i in range(4):
            P = P @ (np.eye(32) + t[i] * 1j * al[3 + i] @ be[i]) / 2
        w = round(np.trace(P).real)
        h = round((np.trace(P @ hand) / np.trace(P)).real)
        ok &= w == 2 and np.allclose(P @ hand, h * P)
        seen.append(h)
    ok &= seen[0] == -seen[1] == seen[2]
    ok &= 9 - 7 == 2 and len(clifford(9)) == 9 and clifford(9)[0].shape == (16, 16)
    if bad:
        ok &= seen[0] == seen[1]
    return ok, seen


def b14(bad=False):
    """where nothing can flow in from a filled bulk, a place's matter must add to nought by itself: one family of ours
    does, for the weak and strong forces, light's own charge and gravity; without its quarks it doesn't"""
    #        copies, Y, weak doublet?, colour?, hand
    fam = [(6, F(1, 6), 1, 1, 1), (3, F(2, 3), 0, 1, -1), (3, F(-1, 3), 0, 1, -1), (2, F(-1, 2), 1, 0, 1),
           (1, F(-1), 0, 0, -1)]
    if bad:
        fam = fam[3:]
    s = [sum(n * h * y ** 3 for n, y, d, c, h in fam), sum(n * h * y for n, y, d, c, h in fam),
         sum(n * y for n, y, d, c, h in fam if d), sum(n * h * y for n, y, d, c, h in fam if c)]
    return s == [0, 0, 0, 0], s


def b15(bad=False):
    """whose is the light? sheets 0 (ours) and 1, 2, 3.  Of the 16 ways a light may need sheets, two make it a
    place's own
    for a step along every wall; one that needs our plane alone is shared by all"""
    own = []
    for L in itertools.product((0, 1), repeat=4):
        if all(L[i] for i in (1, 2, 3)):
            own.append(L)
    ours = (1, 0, 0, 0)
    shared = [i for i in (1, 2, 3) if not ours[i]]
    if bad:
        shared = [i for i in (0, 1) if not ours[i]]
    return len(own) == 2 and ours not in own and shared == [1, 2, 3], own


def b16(bad=False):
    """how many lights: spots cleared of the filling, on a net of 5 sheets (one wall doubled).  If any one sheet
    clears it
    the cleared part is one piece: one light.  If it takes our plane and all three walls: one piece for each place"""
    # rooms along each of the four lines, in cells: sheet cells for plane {2}, wall 1 {2, 5}, wall 2 {2}, wall 3 {2}
    size, where = (5, 8, 5, 5), ({2}, {2, 5}, {2}, {2})
    def pieces(test):
        cells = {c for c in itertools.product(*map(range, size)) if test([c[i] in where[i] for i in range(4)])}
        n = 0
        while cells:
            n += 1; todo = [cells.pop()]
            while todo:
                c = todo.pop()
                for i in range(4):
                    for d in (-1, 1):
                        q = c[:i] + (c[i] + d,) + c[i + 1:]
                        if q in cells:
                            cells.remove(q); todo.append(q)
        return n
    got = (pieces(any), pieces(lambda t: t[0]), pieces(all))
    return got == ((1, 1, 1) if bad else (1, 1, 2)), got


def b17(bad=False):
    """the walls don't clear the filling: light's room is (4/3) a^3 on our plane and (4/3) l a^2 on a wall, which would
    run down the depth; l is at least 12.6 widths of hydrogen's inner orbit, and atoms show no such light"""
    # integral over all of (1 + sum of n moduli)^-4 = 2^n / (3 2 .. (4-n))
    val = 2 ** 3 / (3 * 2 * 1)
    x, w = np.polynomial.laguerre.laggauss(40)
    # gamma trick: (1+S)^-4 = int t^3 e^-t(1+S) dt / 6; each modulus integral gives 2/t
    num = float(np.sum(w * x ** 3 * (2 / x) ** 3)) / 6
    ratio = ELL[0] / 5.29177e-11
    # three walls 0.4 a thick over our plane
    more = [3 * (ELL[i] / (4e-22, 4e-20)[i]) * .4 for i in (0, 1)]
    ok = near(val, 4 / 3) and near(num, 4 / 3, 1e-6) and near(ratio, 12.6, .01) and min(more) > 1e12
    if bad:
        ok &= near(num, 2 / 3, 1e-3)
    return ok, (ratio, more)


def b18(bad=False):
    """a whole turn of light's own angle leaves on a sheet a term with as many light fields as (directions + time +
    1)/2: two
    in 3, which gives light a weight there; four in 7, which can't"""
    order = lambda d: (d + 1) // 2
    ok = order(3) == 2 and order(7) == 4 and order(5) == 3
    if bad:
        ok = order(7) == 2
    return ok, order(7)


# ---------------------------------------------------------------------------------- 4. the rival, and what would show
def b19(bad=False):
    """rival, 729's kind (constant down as the square): like sheets give slopes 1, 3, 5, equal pushes, constants 1,
    9, 25;
    any gap, any number, each line by itself; plain law: the gap opens by itself in some 1e-32 s at 0.7 a"""
    sl = [2 * n for n in (F(1, 2), F(3, 2), F(5, 2))]
    ok = sl == [1, 3, 5] and [push(a, b) for a, b in zip([-1] + sl, sl)] == [12, 12, 12]
    ok &= [depth(s * s) / depth(1) for s in sl] == [1, 9, 25]
    # pull on a probe sheet: 7 c^2/a; time to go a further reach from rest
    t = [math.sqrt(2 / 7) * x * q / 299792458.0 for x, q in ((1.5, L5[0]), (6, L5[1]))]
    ok &= 1e-35 < t[0] < t[1] < 1e-32
    if bad:
        ok &= [push(a, b) for a, b in zip([-1] + sl, sl)] == [12, 6, 6]
    return ok, t


def b20(bad=False):
    """one constant in every room: gravity close up bends with one length, 1 + 2 l^2/(3 r^2) far off: at 50 um,
    largest l,
    3.0 in 100"""
    v = 2 * (ELL[1] / 50e-6) ** 2 / 3
    return near(v, .030, .01) if not bad else near(v, .3, .01), v


def b21(bad=False):
    """(after the seal) plain law, one kind, one unit each way, one push: slope^2 + b number^2 alike in all rooms along a
    line.  All step lists to five sheets, any offset: one sheet, or two opposite ones over a level strip; never three"""
    good = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
    level = True
    for L in good:
        for st in itertools.product((1, -1), repeat=L):
            for c in (F(k, 4) for k in range(-14, 15)):
                n = [c]
                for d in st:
                    n.append(n[-1] + d)
                sec = [n[k + 1] ** 2 - 2 * n[k] ** 2 + n[k - 1] ** 2 for k in range(1, L)]
                if bad:
                    sec = [-x for x in sec]
                # slopes s0 + k h: second difference of slope^2 is 2 h^2, so every one of `sec` must be -2 h^2 / b
                if all(x < 0 for x in sec) and len(set(sec)) <= 1:
                    good[L] += 1
                    if L == 2:
                        # b = 1, h^2 = -sec/2, first differences give s0 + h/2 = 0 - ... ; level strip: s0 + h = 0
                        h2 = -sec[0] / 2
                        s0h = (-(n[1] ** 2 - n[0] ** 2) - h2) / 2                       # s0 h
                        level &= s0h + h2 == 0 and st[0] == -st[1]
    return level and good[1] > 0 and good[2] > 0 and good[3] == good[4] == good[5] == 0, good


CHECKS = [b01, b02, b03, b04, b05, b06, b07, b08, b09, b10, b11, b12, b13, b14, b15, b16, b17, b18, b19, b20, b21]


def lint(path):
    ok = True
    for i, l in enumerate(open(path, encoding="utf8").read().split("\n"), 1):
        if len(l) > 121 and not l.startswith("|"):
            print("line %d: %d" % (i, len(l))); ok = False
    n = i - 1
    print("lines: %d" % n)
    t = open(path, encoding="utf8").read()
    m = t.split("**For M, in plain words.**")
    w = len(m[1].split()) if len(m) > 1 else -1
    print("words for M: %d" % w)
    return ok and n <= 130 and 0 < w <= 150 and "Second reader: `FOURWAYS-961.md`" in " ".join(t.split())


def words(path):
    t = " ".join(open(path, encoding="utf8").read().split()) if path and os.path.exists(path) else ""
    lo, hi, plane, over = b12()[1]
    fl, rv = b10()[1]
    ratio, more = b17()[1]
    tt = b19()[1]
    L = [("floor of the reach, grains x charge", "%.1f" % fl, "3.4"), ("729's kind", "%.1f" % rv, "2.6"),
         ("record's reach asks a charge of", "%.1f; %.1f" % (fl / lo, fl / hi), "2.0; 1.0"),
         ("ten grains ask", "%.2f; %.2f" % (fl / 10, rv / 10), "0.34"), ("factor", str(factor(0)), "7/6"),
         ("a wall's push over our plane's", "%.0e to %.0e" % (min(over), max(over)), "2e16 to 5e19"),
         ("l over the inner orbit", "%.1f" % ratio, "12.6"), ("share in walls", "%.0e; %.0e" % tuple(more), "1e12"),
         ("time to run off, s", "%.0e; %.0e" % tuple(tt), "%.0e to %.0e" % tuple(tt)),
         ("gravity at 50 um", "%.3f" % b20()[1], "3 in 100"), ("rooms", str(b08()[1]), "16")]
    ok = True
    for a, b, c in L:
        hit = c in t if t else None
        ok &= hit is not False
        print("%-40s %-34s %s" % (a, b, "" if hit is None else "on the page" if hit else "NOT ON THE PAGE: " + c))
    return ok


def lean(path):
    exe = "/root/sci/bin/lean/lean"
    exe = exe if os.path.isfile(exe) else os.path.join(exe, "bin", "lean")
    src = open(path, encoding="utf8").read()

    def run(t):
        with tempfile.TemporaryDirectory(dir=HERE) as d:
            f = os.path.join(d, "T.lean")
            open(f, "w", encoding="utf8").write(t)
            return subprocess.run([exe, f], capture_output=True, text=True, timeout=55)
    good = run(src)
    print("file:", "accepted" if good.returncode == 0 else good.stdout + good.stderr)
    bad = re.findall(r"^--BAD (.*)$", src.replace("\n--+ ", " ;; "), re.M)
    base = src.split("/- broken copies")[0]
    ref = 0
    for b in bad:
        r = run(base + "\n" + b.replace(" ;; ", "\n") + "\n").returncode
        ref += r != 0
    print("broken copies refused: %d of %d" % (ref, len(bad)))
    return good.returncode == 0 and ref == len(bad)


def main():
    a = sys.argv[1:] or ["--selftest"]
    if a[0] == "--words":
        return 0 if words(a[1] if len(a) > 1 else DOC + "PAGE-961-B.md") else 1
    if a[0] == "--lint":
        return 0 if lint(a[1]) else 1
    if a[0] == "--lean":
        return 0 if lean(a[1]) else 1
    n, t0 = 0, time.time()
    for f in CHECKS:
        if a[0] == "--mutants":
            got = not f(True)[0]
            print("broken copy of %s %s" % (f.__name__, "caught" if got else "MISSED"))
        else:
            r = f(); got = bool(r[0])
            print(("ok   " if got else "FAIL ") + f.__name__ + "  " + " ".join(f.__doc__.split())[:130], "|",
                str(r[1])[:90])
        n += got
    print("%s: %d of %d, %.0f s" % (a[0][2:], n, len(CHECKS), time.time() - t0))
    return 0 if n == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
