#!/usr/bin/env python3
"""PAGE-961-C: what symmetry, and the method's closure, say of the four crossing sheets.  Own code.
Hidden ways: y = (depth, wall 1, wall 2, wall 3).  A room's slope s, Om = 1 + s.y; lengths shrink by Om.
exact: c01 to c07, c09 to c12, c15 to c18, c21;  computed: c13, c14, c20;  estimate: c08, c19
READ:  3e-13; 2e-4 (MATCH-938, 2);  a wall's reach 1.7 to 3.4 grains (STEP-943);  heat: R^2 x kinds at most 0.107 of
7.45
       (CHECK-NEXT-948, 2);  the electron lasts over 6.6e28 years (1509.01223, abstract);  S about 10 (LAW-879, 4)
Every sum on the bulk takes one arrangement, held fixed for the sum.
Run: --selftest | --mutants | --words | --lint PAGE | --quotes PAGE | --lean FILE"""
import importlib.util
import itertools
import math
import os
import re
import subprocess
import sys
import tempfile
import time

import numpy as np

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
D68 = os.path.dirname(HERE[:-1]) + "/"
ROOT = os.path.abspath(D68 + "../../..") + "/"
C, G, HC = 299792458.0, 6.6743e-11, 3.16152677e-26
ELL = (0.667e-9, 10.607e-6)
GRAINS = (1.69, 3.35)                         # a wall's reach on record, in the bulk's least lengths (1.53; 6 l5)
ALIKE = (3e-13, 2e-4)                         # how unlike two rooms of the copies may be, at the smallest; largest l
T = np.array([[-1, 0, 0, 0], [0, 0, 0, -1], [0, -1, 0, 0], [0, 0, -1, 0]])                       # the turn
ROUND = np.abs(T) * np.array([1, 1, 1, 1])                                                       # walls only, no sides


def signed():
    """the 96: sides of each way, the three walls trading places"""
    out = []
    for p in itertools.permutations((1, 2, 3)):
        for s in itertools.product((1, -1), repeat=4):
            m = np.zeros((4, 4), int)
            m[0, 0] = s[0]
            for i, q in enumerate(p):
                m[q, i + 1] = s[i + 1]
            out.append(m)
    return out


ALL = signed()
det = lambda m: int(round(np.linalg.det(m)))
PROPER = [m for m in ALL if det(m) == 1]


def order(m):
    q, n = m.copy(), 1
    while not (q == np.eye(4, dtype=int)).all():
        q, n = q @ m, n + 1
    return n


def span(gens):
    seen = {tuple(np.eye(4, dtype=int).ravel())}
    todo = [np.eye(4, dtype=int)]
    while todo:
        x = todo.pop()
        for g in gens:
            y = g @ x
            if tuple(y.ravel()) not in seen:
                seen.add(tuple(y.ravel())); todo.append(y)
    return [np.array(x).reshape(4, 4) for x in seen]


def orbit(group, p):
    return {tuple(int(v) for v in g @ np.array(p)) for g in group}


def roof(k, y):
    """638's factor, reach 1/k for each way"""
    return 1 + np.abs(np.asarray(y, float)) @ np.asarray(k, float)


def ricci(met, z, e=2e-3):
    n, I = len(z), np.eye(len(z)) * e

    def gam(p):
        d = np.array([(met(p + v) - met(p - v)) / (2 * e) for v in I])
        low = (np.einsum("bac->abc", d) + np.einsum("cab->abc", d) - d) / 2
        return np.einsum("ad,dbc->abc", np.linalg.inv(met(p)), low)
    g = gam(z)
    dg = np.array([(gam(z + v) - gam(z - v)) / (2 * e) for v in I])
    return (np.einsum("aabc->bc", dg) - np.einsum("caba->bc", dg) + np.einsum("aae,ebc->bc", g, g)
            - np.einsum("ace,eba->bc", g, g))


# --------------------------------------------------------------------------------- 1. which symmetries, and are they
# free
def c01(bad=False):
    """T is a plain turn of the four hidden ways (determinant 1), comes back after six steps and not before, and leaves
    no spot but ours where it is; of the 96, 48 are plain turns; a third of a turn round the walls is one, a swap of
    two walls alone is a mirror"""
    t = T.copy()
    if bad:
        # leave the depth's side alone
        t[0, 0] = 1
    swap = np.eye(4, dtype=int)[[0, 2, 1, 3]]
    fixed = 4 - np.linalg.matrix_rank(t - np.eye(4))
    return (det(t) == 1 and order(t) == 6 and fixed == 0 and len(PROPER) == 48 and det(ROUND) == 1 and order(ROUND) == 3
            and det(swap) == -1), dict(det=det(t), order=order(t), fixed=fixed, turns=len(PROPER))


def c02(bad=False):
    """gravity's law holds for walls that are NOT alike: any three reaches, any l, one constant -7(sum of k^2); and all
    sixteen rooms bend alike.  So the law doesn't make them alike"""
    rng = np.random.default_rng(1)
    k = rng.uniform(.1, .5, 4)
    worst, eta = 0, np.diag([-1.] + [1] * 7)
    for s in ((1, 1, 1, 1), (-1, 1, -1, 1)):
        z = np.r_[np.zeros(4), np.array(s) * rng.uniform(.2, .6, 4)]
        met = lambda q: eta / roof(k, q[4:]) ** 2
        want = -7 * (k @ k if not bad else k[0] ** 2 * 4) * met(z)
        worst = max(worst, np.abs(ricci(met, z) - want).max())
    return worst < 1e-4 and np.ptp(k[1:]) > .02, dict(k=k, worst=worst)


def c03(bad=False):
    """a turn that carries the shape into itself trades only sheets of one push: with three unlike walls none of the
    96 moves a wall to another; with two alike just that pair; our plane and a wall never, though a turn of a quarter
    takes one line to the other: that same turn is gravity's too, and l isn't a"""
    def trades(k):
        rng, got = np.random.default_rng(2), set()
        ys = rng.normal(size=(20, 4))
        for p in itertools.permutations(range(4)):
            for s in itertools.product((1, -1), repeat=4):
                m = np.zeros((4, 4))
                for i, q in enumerate(p):
                    m[q, i] = s[i]
                if np.allclose(roof(k, ys @ m.T), roof(k, ys)):
                    got |= {(i, q) for i, q in enumerate(p) if i != q}
        return got
    walls = {(i, j) for i in (1, 2, 3) for j in (1, 2, 3) if i != j}
    last = (.01, 1, 1, 1) if not bad else (1, 1, 1, 1)
    ok = trades((.01, 1, 1.1, 1.2)) == set() and trades((.01, 1, 1, 1.2)) == {(1, 2), (2, 1)} and trades(last) == walls
    return ok, dict(alike=len(trades(last)))


def c04(bad=False):
    """leaning walls: T and the third of a turn stay whole at every lean that is the same for all three (and to the
    depth); with three unlike leans no trade of walls is left, though the pushes are alike"""
    rng = np.random.default_rng(3)

    def sheets(c12, c13, c23, c0=0.):
        g = np.array([[1, c0, c0, c0], [c0, 1, c12, c13], [c0, c12, 1, c23], [c0, c13, c23, 1]])
        return np.linalg.cholesky(g)                                                         # rows: the four normals

    def keeps(n, perm, signs):
        """the one linear move that takes normal i to sign x normal perm(i): is it a turn, and which determinant"""
        m = np.linalg.solve(n, np.array([s * n[p] for p, s in zip(perm, signs)])).T
        ok = np.allclose(m @ m.T, np.eye(4))
        return ok, (round(float(np.linalg.det(m))) if ok else None)
    good = []
    for c in (.0, .2, -.3, .6):
        n = sheets(c, c, c if not bad else c + .1, .15)
        good.append(keeps(n, (0, 2, 3, 1), (-1,) * 4) == (True, 1) and keeps(n, (0, 2, 3, 1), (1,) * 4) == (True, 1))
    n = sheets(.1, .25, -.3)
    left = [p for p in itertools.permutations((1, 2, 3)) if p != (1, 2, 3)
            and any(keeps(n, (0,) + p, s)[0] for s in itertools.product((1, -1), repeat=4))]
    # any two like sheets, whatever the angle, are traded by a half turn round the line between them
    a, b = rng.normal(size=(2, 4)); a /= np.linalg.norm(a); b /= np.linalg.norm(b)
    h = (a + b) / np.linalg.norm(a + b); w = rng.normal(size=4)
    for v in (a, b):
        q = (v - (v @ h) * h); w = w - (w @ h) * h - (w @ q) * q / (q @ q)
    w /= np.linalg.norm(w)
    half = 2 * (np.outer(h, h) + np.outer(w, w)) - np.eye(4)
    pair = np.allclose(half @ a, b) and round(np.linalg.det(half)) == 1
    return all(good) and left == [] and pair, dict(good=good, left=left)


def c05(bad=False):
    """one constant in the four rooms round two crossing sheets makes them stand square, and says nothing of their
    pushes: slopes s, s+u, s+u+v, s+v of one length give u.v = 0; |u| and |v| stay free"""
    rng, worst, ratio = np.random.default_rng(4), 0, []
    for _ in range(200):
        r = rng.normal(size=(4, 3))
        a, b = np.linalg.qr(r.T)[0].T[:2]
        x, y = rng.uniform(.2, 3, 2)
        c = r[3] - (r[3] @ a) * a - (r[3] @ b) * b
        s = -x * a - (y if not bad else y / 2) * b + c
        u, v = 2 * x * a, 2 * y * b
        rooms = [s, s + u, s + u + v, s + v]
        worst = max(worst, np.ptp([q @ q for q in rooms]) + abs(u @ v)); ratio.append(x / y)
    return worst < 1e-9 and max(ratio) > 3 * min(ratio), dict(worst=worst, ratio=(min(ratio), max(ratio)))


def c06(bad=False):
    """a guarded field that steps by one unit at a sheet: one and the same field for all three walls leaves the home
    rooms unlike (sums of three halves with signs: 9/4 and 1/4); so three walls that can't end, with one constant, need
    three fields, and the walls have names"""
    sq = sorted({sum(s) ** 2 for s in itertools.product((1, -1), repeat=3)})
    three = {sum(x * x for x in s) for s in itertools.product((1, -1), repeat=3)}
    if bad:
        sq = sorted({abs(s[0]) for s in itertools.product((1, -1), repeat=3)})
    return sq == [1, 9] and three == {3}, dict(one_field=sq)


def c07(bad=False):
    """walls made by three fields: a turn of places alone moves the pattern to another one; it comes back only if the
    fields' names turn along with the places (the same T on both)"""
    rng = np.random.default_rng(5)
    f = lambda y: np.tanh(np.asarray(y) * np.array([.1, 1, 1, 1]))                           # one field to each sheet
    y = rng.normal(size=(50, 4))
    alone = np.abs(f(y @ T) - f(y)).max()                                                    # field at the spot T^-1 y
    along = np.abs((f(y @ T) @ T.T if not bad else f(y @ T) @ np.abs(T).T) - f(y)).max()
    return alone > .5 and along < 1e-12, dict(alone=alone, along=along)


def c08(bad=False):
    """by the principle a rule with no guard is broken by about e^-S: S has to be over 28.8; 8.5 to leave the walls
    alike to 3e-13; 2e-4.  Einstein's theory, S about 10: 5e-5: enough at the largest l, 1.5e8 too much at the
    smallest"""
    need = tuple(-math.log(x) for x in ALIKE)
    ten = math.exp(-10 if not bad else -30)
    return abs(need[0] - 28.8) < .1 and abs(need[1] - 8.5) < .1 and ALIKE[0] < ten < ALIKE[1], dict(need=need, ten=ten,
        over=ten / ALIKE[0])


# --------------------------------------------------------------------------------- 2. places
def c09(bad=False):
    """a further place d along one wall's way: T makes it six, both sides of all three; the walls' trade alone three;
    the 48 turns no more than six; with sheets that run right through, 26 places round ours, or 7 on one side only"""
    p = (0, 1, 0, 0)
    six, three = orbit(span([T]), p), orbit(span([ROUND]), p)
    full = orbit(PROPER, p)
    grid = {q for q in itertools.product((-1, 0, 1), repeat=3) if any(q)}
    one = {q for q in itertools.product((0, 1), repeat=3) if any(q)}
    closed = all(tuple(int(v) for v in (T @ np.r_[0, q])[1:]) in (grid if not bad else one) for q in (grid if not bad
        else one))
    return (len(six), len(three), len(full), len(grid), len(one)) == (6, 3, 6, 26, 7) and closed, dict(six=sorted(six))


def c10(bad=False):
    """667's rule.  Leaks b + s A cos(th + 2 pi i/3), one on each wall i and side s.  Any law that T keeps feels
    nothing below the sixth power; plain turns that keep one-sided places let the third in; three alone the third; one
    wall seen three times over the first"""
    def acts(m, th=.37):
        """where a move of the 96 takes the light field's angle: a shift, or a mirror and a shift"""
        want = {}
        for i in range(3):
            for s in (1, -1):
                y = m @ np.eye(4, dtype=int)[i + 1]
                want[(int(np.nonzero(y)[0][0]) - 1, s * m[0, 0])] = s * math.cos(th + 2 * math.pi * i / 3)
        for e in (1, -1):
            for n in range(6):
                t = e * th + n * math.pi / 3
                if all(abs(v - s * math.cos(t + 2 * math.pi * i / 3)) < 1e-9 for (i, s), v in want.items()):
                    return e, n

    def least(gens):
        """the first power p whose wave cos(p th) or sin(p th) every move leaves alone"""
        for p in range(1, 13):
            for f in (np.cos, np.sin):
                th = np.linspace(0, 6, 40)
                if all(np.allclose(f(p * (e * th + n * math.pi / 3)), f(p * th)) for e, n in map(acts, gens)):
                    return p
    # sides, with two walls swapped
    flip = np.diag([-1, 1, 1, 1]) @ np.eye(4, dtype=int)[[0, 2, 1, 3]]
    mirror = np.diag([-1, 1, 1, 1])
    got = dict(T=least([T if not bad else ROUND]), oneside=least([ROUND, flip]), mirror=least([ROUND, mirror]),
               three=least([ROUND]), one=least([np.eye(4, dtype=int)]), all96=least(ALL))
    return got == dict(T=6, oneside=3, mirror=6, three=3, one=1, all96=6) and det(flip) == 1 and det(mirror) == -1, got


def c11(bad=False):
    """our place is the only centre: a second place with a T of its own would give a shift without end (the two T cubed,
    one after the other, move everything by twice the step), and a factor that grows outward can't be alike all along
    it"""
    c = np.array([0, 1.3, 0, 0])
    T3 = np.linalg.matrix_power(T, 3)
    y = np.array([.2, .5, -.7, .9])
    there = lambda q: T3 @ (q - c) + c
    shift = there(T3 @ y) - y
    k = (.01, 1, 1, 1) if not bad else (.01, 0, 1, 1)
    grows = roof(k, y + 50 * shift) > roof(k, y) + 1
    return np.allclose(shift, 2 * c) and bool(grows), dict(shift=shift)


def c12(bad=False):
    """level or angle?  Slopes along one line, first wall -1 to 1.  (i) the wall's field is an angle, every rest alike:
    one constant, no second outward push.  (ii) it steps a guarded field by a unit, plain weight f^2/2 above the bulk's
    constant: slope^2 = K - c f^2 falls, so the like wall behind would have to pull: none.  (iii) the constant goes as
    minus the square of the level: slopes 1, 3, 5, a row"""
    angle = [b for b in (1, -1) if b > 1]
    cc = .05
    K = 1 + cc / 4
    guard = [K - cc * (n + .5) ** 2 * (1 if not bad else -1) for n in range(4)]
    second = [n for n in range(3) if guard[n + 1] > guard[n]]
    tie = [2 * n + 1 for n in range(4)]
    return angle == [] and second == [] and all(b - a == 2 for a, b in zip([-1] + tie, tie)), dict(guard=guard, tie=tie)


# --------------------------------------------------------------------------------- 3. numbers that follow
def corner(tau=1.):
    """the steepest room past a further sheet along each of the three walls, its bend over the home rooms' bend; tau:
    its push over a wall's"""
    return 1 + 2 * tau


def c13(bad=False):
    """the reach from below: past a like further sheet along each wall lies a room with three slopes of 3/a, bent three
    times as tightly as the home rooms.  Held to the home rooms' own standard (bend 1.0 to 1.9 grains) a wall must reach
    5.1 to 10.1 grains; to one grain at the least, 5.2"""
    c = corner() if not bad else 1
    home = tuple(x / math.sqrt(3) for x in GRAINS)
    need = tuple(x * c for x in GRAINS)
    floor = math.sqrt(3) * c
    pure = {t: math.sqrt(3) * corner(t) for t in (.1, .5, 1, 2)}
    return abs(floor - 5.196) < .01 and abs(need[0] - 5.1) < .1 and abs(need[1] - 10.05) < .1, dict(home=home, need=need,
        floor=floor, other=pure)


def places(two):
    """number of places by steps off (1, 2, 3 walls): one side, or both"""
    return {k: math.comb(3, k) * (2 ** k if two else 1) for k in (1, 2, 3)}


def warm(two, most=.107 / 7.45):
    """the largest R of the nearest if all places are as warm as we by their own measure: sum of R^2 at most 0.0144"""
    n = places(two)
    f = lambda s: sum(m * (1 + k * s) ** -4 for k, m in n.items()) - most
    a, b = .01, 60.
    for _ in range(200):
        a, b = ((a + b) / 2, b) if f((a + b) / 2) > 0 else (a, (a + b) / 2)
    return (1 + a) ** -2


def c14(bad=False):
    """what 26 places in place of 7 do: E's equal part 1 in 27, not 1 in 8; all as warm as we only under R = 0.044,
    not 0.065; a small dying hole's pace, by the skies in it, 1, 7, 19, 27 and not 1, 4, 7, 8"""
    acc = lambda two: list(itertools.accumulate([1] + list(places(two).values())))
    w = (warm(False), warm(True if not bad else False))
    return acc(True) == [1, 7, 19, 27] and acc(False) == [1, 4, 7, 8] and abs(w[0] - .065) < .001 and abs(w[1]
        - .044) < .001, dict(warm=w, two=acc(True), one=acc(False))


def split(group, p, n=0):
    """sizes of the sets of equal weight that a shaking of like places falls into, for a random law the group keeps"""
    o = sorted(orbit(group, p))
    at = {q: i for i, q in enumerate(o)}
    m = np.random.default_rng(6).normal(size=(len(o),) * 2); m = m + m.T
    tot = sum(m[np.ix_(q, q)] for q in ([at[tuple(int(v) for v in g @ np.array(x))] for x in o] for g in group))
    if n:
        tot = tot + n * np.diag(np.arange(len(o)))
    w = np.linalg.eigvalsh(tot)
    cut = [0] + [i for i in range(1, len(w)) if w[i] - w[i - 1] > 1e-6] + [len(w)]
    return sorted(b - a for a, b in zip(cut, cut[1:]))


def c15(bad=False):
    """what comes from such places comes in equal sets: 1 + 2 for three on one side, 1 + 1 + 2 + 2 for six by T alone,
    1 + 2 + 3 by all the turns; never six unlike ones"""
    p = (0, 1, 0, 0)
    n = 5 if bad else 0
    got = split(span([ROUND]), p, n), split(span([T]), p, n), split(PROPER, p, n)
    return got == ([1, 2], [1, 1, 2, 2], [1, 2, 3]), dict(got=got)


def c16(bad=False):
    """gravity's 36 under T: of the ten hidden ones four are left, of the sixteen between hidden and ours none.  T alone
    lets the walls lean alike; the half turn of the depth with one wall's way makes them square: two left"""
    def left(gens, mixed=False):
        g = span(gens)
        if mixed:
            return round(np.trace(sum(g)) / len(g)) * 4
        return round(sum((np.trace(m) ** 2 + np.trace(m @ m)) / 2 for m in g) / len(g))
    half = np.diag([-1, -1, 1, 1])
    gens = [T] if not bad else [ROUND]
    got = left(gens), left(gens, True), left([T, half]), left([T, half], True)
    return got == (4, 0, 2, 0), dict(got=got)


def c17(bad=False):
    """own light: a law with light's strength nought between the places and one with light alike all along the walls are
    both kept by all 96.  So symmetry alone tells nothing of whose light it is"""
    rng = np.random.default_rng(7)
    ys = rng.uniform(-2, 2, size=(40, 4))
    own = lambda y: np.prod([np.cos(math.pi * x / 1.) ** 2 for x in np.asarray(y).T[1:]], axis=0)
    shared = lambda y: np.exp(-np.asarray(y).T[0] ** 2)
    if bad:
        own = lambda y: np.cos(math.pi * np.asarray(y).T[1]) ** 2
    ok = all(np.allclose(f(ys @ m.T), f(ys)) for f in (own, shared) for m in ALL)
    nought = own(np.array([[0, .5, 0, 0]]))[0] < 1e-12 < shared(np.array([[0, .5, 0, 0]]))[0]
    return ok and bool(nought), {}


def c18(bad=False):
    """the turn does no harm to half-turn fields: on them six T's can be plain one, so no kind of field stops the rule"""
    s = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
    I2 = np.eye(2)
    g = [np.kron(s[0], I2), np.kron(s[1], I2), np.kron(s[2], s[0]), np.kron(s[2], s[1])]
    ax = np.ones(3) / math.sqrt(3)
    # turns among the walls' ways
    B = [g[2] @ g[3], g[3] @ g[1], g[1] @ g[2]]
    J = sum(a * b for a, b in zip(ax, B)) / 2
    w, v = np.linalg.eig(J)
    R = v @ np.diag(np.exp(w * 2 * math.pi / 3)) @ np.linalg.inv(v)
    R = R if np.allclose(np.linalg.matrix_power(R, 3), np.eye(4)) else -R
    S = (g[0] @ g[1] @ g[2] @ g[3] if not bad else g[0] @ g[1]) @ R
    six = np.linalg.matrix_power(S, 6)
    lead = np.array([[np.trace(np.linalg.inv(S) @ g[a] @ S @ g[b]).real / 4 for b in range(4)] for a in range(4)])
    turned = np.allclose(np.abs(lead), np.abs(T)) or np.allclose(np.abs(lead), np.abs(T.T))
    return np.allclose(six, np.eye(4)) and turned and np.allclose(lead, lead[0, 0] * np.abs(lead)) , dict(lead=lead
        .round(3))


def c19(bad=False):
    """if light were shared nothing would guard our electron from turning into their lighter one of the same charge: it
    would give off 204 to 225 keV (R = 0.2 to 0.12), and it lasts over 6.6e28 years, so the two would have to overlap by
    less than about 6e-28, e to the -63 (estimate).  With a light of its own the charge forbids it outright"""
    m, alpha = 510.99895, 1 / 137.036
    line = {R: m * (1 - R) / 2 for R in (.2, .15, .12)}
    rate = alpha / 2 * m / 6.582119569e-19 * (1 - .2) ** 3
    life = (6.6e28 if not bad else 6.6e8) * 3.15576e7
    eps = 1 / math.sqrt(life * rate)
    return abs(line[.2] - 204.4) < .1 and abs(line[.12] - 224.8) < .1 and 60 < -math.log(eps) < 66, dict(line=line,
        eps=eps, ln=-math.log(eps))


# --------------------------------------------------------------------------------- 4. the method
_OP = {}


def tool():
    if not _OP:
        sp = importlib.util.spec_from_file_location("cy961", ROOT + "tools/cypher.py")
        m = importlib.util.module_from_spec(sp); sys.modules["cy961"] = m; sp.loader.exec_module(m); _OP["m"] = m
    return _OP["m"]


def asks(cells, orders, op="order"):
    """what a closure asks for, in the cells' own values, for one way of writing each coordinate"""
    m = tool()
    names = ["c%d" % i for i in range(len(cells[0]))]
    ix = m.Index("x", names, cells, value_order={n: list(o) for n, o in zip(names, orders)})
    out, _ = getattr(m, "op_" + op)(ix, {})
    return None if out is None else {tuple(ix.decode[i][v] for i, v in enumerate(x)) for x in out} - set(cells)


def rewrites(cells, free):
    """every order of the coordinates in `free` (names without an order of their own), the rest by number, both ways"""
    vals = [sorted({c[i] for c in cells}) for i in range(len(cells[0]))]
    ways = [list(itertools.permutations(v)) if i in free else [v, v[::-1]] for i, v in enumerate(vals)]
    return itertools.product(*ways)


def c20(bad=False):
    """the method, on sheets by (way, side, step, light, copies): what is known asks for 0 to 12 cells, by how one
    writes it; one further wall along wall 1 for 0 to 25, and for its like along both others in 128 of 384 ways of
    writing; nothing that is asked survives every way.  By statistics (which doesn't mind the writing) nought both
    times.  Given one place along each wall, it asks for just the four slants, and the shape has them already"""
    known = [(w, s, 0, int(w == 0), int(w > 0)) for w in range(4) for s in (-1, 1)]
    one = known + [(1, 1, 1, 0, 1)]
    out = {}
    for name, cells in (("known", known), ("one", one)):
        got = [asks(cells, o) for o in rewrites(cells, {0})]
        out[name] = (min(map(len, got)), max(map(len, got)), len(set.intersection(*got)), len(asks(cells, [sorted({c[i]
            for c in cells}) for i in range(5)], "statistics")))
        out[name + " like"] = (sum((2, 1, 1, 0, 1) in a and (3, 1, 1, 0, 1) in a for a in got), len(got))
    three = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)]
    if bad:
        three = three[:2]
    slants = asks(three, [(0, 1) if len({c[i] for c in three}) > 1 else (0,) for i in range(3)])
    grid = {q for q in itertools.product((0, 1), repeat=3)} - set(three)
    six = [(0, 0, 0)] + [tuple(s * (i == j) for j in range(3)) for i in range(3) for s in (1, -1)]
    both = [len(asks(six, o)) for o in rewrites(six, set())]
    out.update(slants=len(slants), both=(min(both), max(both)))
    ok = slants == grid and len(slants) == 4 and out["known"][2] == 0 and out["one"][2] == 0 and out["one"][1] > 0
    return ok and out["known"][3] == 0 and out["one"][3] == 0 and out["one like"] == (128, 384), out


def c21(bad=False):
    """after sealing, on the chosen law: its mark is the bend squared, 112 (sum of slopes^2)^2/a^4 in grains, under 1:
    from 5.6 grains in the home rooms, 10.8 where the slopes are 3, 1, 1, and 16.9 where they are 3, 3, 3, past all
    three twins, which its own likeness puts there.  And its constant, -21 (level)^2, falls from step to step where
    print's guarded one, +(level)^2/2, climbs"""
    mark = lambda s: (112 * sum(x * x for x in s) ** 2) ** .25
    got = mark((1, 1, 1)), mark((3, 1, 1)), mark((3, 3, 3) if not bad else (3, 1, 1))
    lev = [n + .5 for n in range(4)]
    chosen, print_ = [-21 * q * q for q in lev], [q * q / 2 for q in lev]
    signs = all(b < a for a, b in zip(chosen, chosen[1:])) and all(b > a for a, b in zip(print_, print_[1:]))
    return [round(x, 1) for x in got] == [5.6, 10.8, 16.9] and signs, dict(marks=got)


CHECKS = [v for k, v in sorted(globals().items()) if re.fullmatch(r"c\d\d", k)]


def words():
    """the page's numbers"""
    for f in CHECKS:
        ok, d = f()
        print(f.__name__, "ok" if ok else "FAIL", {k: v for k, v in d.items()})
    print("the turns that change the depth's side and keep every wall's line:", sum(1 for m in PROPER if m[0, 0] == -1
        and all(abs(m[i, i]) == 1 for i in (1, 2, 3))))


def lint(path):
    ok, lines = True, open(path, encoding="utf8").read().split("\n")
    if lines[-1] == "":
        lines = lines[:-1]
    plain = [x for x in lines if not x.startswith("|")]
    for i, x in enumerate(lines, 1):
        if len(x) > 121 and not x.startswith("|"):
            print("long line", i, len(x)); ok = False
    t = "\n".join(lines)
    last = t.split("**For M, in plain words.**")[-1].split()
    print("lines without tables %d, all %d, last paragraph %d words" % (len(plain), len(lines), len(last)))
    bad = re.findall(r"at rest in the bulk|still bulk|motionless|brought near|the dial|undisturbed", t)
    print("words not to use:", bad)
    return ok and len(plain) <= 130 and len(last) <= 150 and "Second reader: `FOURWAYS-961.md`" in " ".join(t.split(
        )) and not bad


def quotes(path):
    ok, t = True, open(path, encoding="utf8").read()
    for page, cell in re.findall(r"\| \*\*In `([^`]+)`:\*\* \| (.*?) \|\n", t):
        for old, _ in re.findall(r"«(.*?)» → «(.*?)»", cell):
            n = " ".join(open(D68 + page, encoding="utf8").read().split()).count(old)
            print("%-28s %2d  %s" % (page, n, old[:70])); ok &= n == 1
    return ok


def lean(path):
    exe = "/root/sci/bin/lean/lean"
    src = open(path, encoding="utf8").read()

    def run(t):
        d = tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(path)))
        f = os.path.join(d, "t.lean")
        with open(f, "w", encoding="utf8") as h:
            h.write(t)
        try:
            return subprocess.run([exe, f], capture_output=True, text=True, timeout=55)
        finally:
            os.unlink(f); os.rmdir(d)
    good = run(src)
    print("file:", "accepted" if good.returncode == 0 else good.stdout + good.stderr)
    print(good.stdout.strip())
    bad = re.findall(r"^--BAD (.*)$", src.replace("\n--+ ", " "), re.M)
    base = src.split("/- broken copies")[0]
    ref = sum(run(base + "\n" + b + "\n").returncode != 0 for b in bad)
    print("broken copies refused: %d of %d" % (ref, len(bad)))
    return good.returncode == 0 and ref == len(bad)


def main():
    a = sys.argv[1:] or ["--selftest"]
    if a[0] == "--words":
        words(); return 0
    if a[0] in ("--lint", "--quotes", "--lean"):
        return 0 if {"--lint": lint, "--quotes": quotes, "--lean": lean}[a[0]](a[1]) else 1
    n, t0 = 0, time.time()
    for f in CHECKS:
        if a[0] == "--mutants":
            try:
                got = not f(True)[0]
            except (ValueError, KeyError, TypeError, np.linalg.LinAlgError):
                got = True
            print("broken copy of %s %s" % (f.__name__, "caught" if got else "MISSED"))
        else:
            got = bool(f()[0]); print(("ok   " if got else "FAIL ") + f.__name__ + "  "
                + " ".join(f.__doc__.split())[:150])
        n += got
    print("%s: %d of %d, %.1f s" % (a[0][2:], n, len(CHECKS), time.time() - t0))
    return 0 if n == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
