#!/usr/bin/env python3
"""never_rest_909.py: a bulk of eight directions is never at rest (item 909)

Own code.  Whole numbers, fractions, or whole numbers modulo a prime, unless a line says "floating point".
    python3 never_rest_909.py              what the page quotes
    python3 never_rest_909.py --selftest   every check, one a line
    python3 never_rest_909.py --mutants    broken copies, each must fail its check
    python3 never_rest_909.py --lean       NeverRest909.lean, and broken copies of it that Lean must refuse
    python3 never_rest_909.py --table      sizes of the least motion
Words: settled = one sure answer.  Rest = every number settled, places and pushes.  Tie = what must be nought at a spot:
H = (K/sqrt h)(p.p - p^2/6) - sqrt h (R - 2 Lambda)/K + ...,  K = 16 pi G8,  h the shape (7 x 7), p its push.
"""
import itertools as it
import math
import os
import random
import subprocess
import sys
from fractions import Fraction as Fr

import numpy as np

M = set()                                   # switches for the broken copies
P = 32749
HB, C, G4 = 1.054571817e-34, 299792458.0, 6.6743e-11
LP2 = HB * G4 / C ** 3
# the record's pairs: l (0.667 nm an example, 10.607 um), a = 1.53 and 6 l5, and the README's hole (across_strength_903)
ELL = (0.667e-9, 10.607e-6)
HOLE = (8.49e-18, 2.135e-16)
L5 = tuple((LP2 * l) ** (1 / 3) for l in ELL)


# ---- exact tools
def rank_mod(rows, p=P):
    a = np.array(rows, dtype=np.int64) % p
    r = 0
    for c in range(a.shape[1]):
        k = np.nonzero(a[r:, c])[0]
        if not len(k):
            continue
        k = k[0] + r
        a[[r, k]] = a[[k, r]]
        a[r] = a[r] * pow(int(a[r, c]), -1, p) % p
        i = np.nonzero(a[:, c])[0]
        i = i[i != r]
        a[i] = (a[i] - np.outer(a[i, c], a[r])) % p
        r += 1
        if r == a.shape[0]:
            break
    return r


def null_space(rows, n):
    """exact null space over the fractions"""
    a, lead = [[Fr(x) for x in r] for r in rows], []
    r = 0
    for c in range(n):
        k = next((i for i in range(r, len(a)) if a[i][c]), None)
        if k is None:
            continue
        a[r], a[k] = a[k], a[r]
        v = a[r][c]
        a[r] = [x / v for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][c]:
                f = a[i][c]
                a[i] = [x - f * y for x, y in zip(a[i], a[r])]
        lead.append(c)
        r += 1
    out = []
    for f in (c for c in range(n) if c not in lead):
        v = [Fr(0)] * n
        v[f] = Fr(1)
        for i, c in enumerate(lead):
            v[c] = -a[i][f]
        out.append(v)
    return out


def inertia(q):
    """how many plus, minus, nought in a symmetric exact table"""
    q = [[Fr(x) for x in r] for r in q]
    n, plus, minus = len(q), 0, 0
    live = list(range(n))
    while live:
        i = next((i for i in live if q[i][i]), None)
        if i is None:
            pair = next(((i, j) for i in live for j in live if i < j and q[i][j]), None)
            if pair is None:
                break
            i, j = pair                     # add row j to row i, both ways
            for k in range(n):
                q[i][k] += q[j][k]
            for k in range(n):
                q[k][i] += q[k][j]
            continue
        d = q[i][i]
        plus, minus = plus + (d > 0), minus + (d < 0)
        live.remove(i)
        for j in live:
            f = q[j][i] / d
            for k in live:
                q[j][k] -= f * q[i][k]
    return plus, minus, n - plus - minus


def positive(rng, n, top=3):
    """a random shape: whole numbers, positive"""
    a = [[rng.randint(-top, top) for _ in range(n)] for _ in range(n)]
    return [[sum(a[i][k] * a[j][k] for k in range(n)) + (n if i == j else 0) for j in range(n)] for i in range(n)]


def inverse(a):
    n = len(a)
    b = [[Fr(x) for x in r] + [Fr(i == j) for j in range(n)] for i, r in enumerate(a)]
    for c in range(n):
        k = next(i for i in range(c, n) if b[i][c])
        b[c], b[k] = b[k], b[c]
        v = b[c][c]
        b[c] = [x / v for x in b[c]]
        for i in range(n):
            if i != c and b[i][c]:
                f = b[i][c]
                b[i] = [x - f * y for x, y in zip(b[i], b[c])]
    return [r[n:] for r in b]


class W:
    """exact sums of words q^a D^b in a few numbers, D the slope: D q = q D + 1.  The push is -i hbar D"""

    def __init__(self, n, t=None):
        self.n, self.t = n, {k: v for k, v in (t or {}).items() if v}

    def __add__(self, o):
        t = dict(self.t)
        for k, v in o.t.items():
            t[k] = t.get(k, 0) + v
        return W(self.n, t)

    def __mul__(self, o):
        if not isinstance(o, W):
            return W(self.n, {k: v * o for k, v in self.t.items()})
        t = {}
        for (a, b), v in self.t.items():
            for (c, d), w in o.t.items():
                # D^b q^c = sum_j C(b, j) c!/(c - j)! q^(c - j) D^(b - j), number by number
                for js in it.product(*(range(min(x, y) + 1) for x, y in zip(b, c))):
                    f = v * w
                    for x, y, j in zip(b, c, js):
                        f *= math.comb(x, j) * math.perm(y, j)
                    k = (tuple(x + y - j for x, y, j in zip(a, c, js)), tuple(x + y - j for x, y, j in zip(b, d, js)))
                    t[k] = t.get(k, 0) + f
        return W(self.n, t)

    def __sub__(self, o):
        return self + o * -1

    def __eq__(self, o):
        return self.t == o.t

    def on_one(self):
        """what it does to the even sum over all places, on which every slope is nought"""
        return W(self.n, {k: v for k, v in self.t.items() if not any(k[1])})


def q_(n, i, e=1):
    z = [0] * n
    z[i] = e
    return W(n, {(tuple(z), (0,) * n): Fr(1)})


def d_(n, i):
    z = [0] * n
    z[i] = 1
    return W(n, {((0,) * n, tuple(z)): Fr(1)})


def comm(a, b):
    return a * b - b * a


# ---------------------------------------------------------------------------------------------- floor 1: one pair
def a1():
    """no state settles a place and its push both: stretch and shift on 2 to 7 places have no state in common"""
    said = []
    for n, p in ((2, 5), (3, 7), (5, 11), (7, 29)):
        root = next(r for r in range(2, p) if pow(r, n, p) == 1 and all(pow(r, k, p) != 1 for k in range(1, n)))
        if 'calm' in M:
            root = 1
        shift = [[int((i - 1) % n == j) for j in range(n)] for i in range(n)]
        mark = [[pow(root, i, p) if i == j else 0 for j in range(n)] for i in range(n)]
        for a, b in it.product((x for x in range(1, p) if pow(x, n, p) == 1), repeat=2):
            both = [[x - a * (i == j) for j, x in enumerate(r)] for i, r in enumerate(shift)] + \
                   [[x - b * (i == j) for j, x in enumerate(r)] for i, r in enumerate(mark)]
            if rank_mod(both, p) < n:
                return False, f'{n} places: a state with both settled'
        said.append(n)
    return True, f'{said} places on a ring: none in common, for any two answers'


def a2():
    """spread of place x spread of push is never under 1/4 (hbar = 1); the least only for the plain bell"""
    rng = random.Random(1)
    mom = [Fr(math.factorial(2 * k), 4 ** k * math.factorial(k)) for k in range(20)]       # of e^(-x^2)
    mean = lambda q: sum(c * mom[k // 2] for k, c in enumerate(q) if k % 2 == 0)

    def mulp(a, b):
        r = [Fr(0)] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                r[i + j] += x * y
        return r
    least, bell = None, None
    for t in range(80):
        f = [Fr(1)] if t == 0 else [Fr(rng.randint(-4, 4), rng.randint(1, 3)) for _ in range(rng.randint(2, 5))]
        if not any(f):
            continue
        df = [k * f[k] for k in range(1, len(f))] or [Fr(0)]
        xf = [Fr(0)] + f
        g = [(df[k] if k < len(df) else 0) - (xf[k] if k < len(xf) else 0) for k in range(max(len(df), len(xf)))]
        if 'soft' in M:
            g = [x / 2 for x in g]
        n = mean(mulp(f, f))
        x1, x2, p2 = mean(mulp(f, xf)) / n, mean(mulp(xf, xf)) / n, mean(mulp(g, g)) / n
        v = (x2 - x1 ** 2) * p2
        bell = v if t == 0 else bell
        least = v if least is None else min(least, v)
    return least >= Fr(1, 4) and bell == Fr(1, 4), f'80 states: least {least}, the bell {bell}'


def a3():
    """floating point: a thing on a ring can have no push at all, all places alike; any hill ends that"""
    n = 41
    out = []
    for g in (0.0, 0.01, 1.0):
        g = 0.0 if 'flat' in M else g
        k = np.diag((np.arange(n) - n // 2) ** 2 / 2.0)
        v = g / 2 * (np.eye(n, k=1) + np.eye(n, k=-1))
        w, u = np.linalg.eigh(k + v)
        p2 = float(2 * u[:, 0] @ k @ u[:, 0])
        out.append((g, p2))
    ok = out[0][1] < 1e-28 and out[1][1] > 1e-6 and out[2][1] > 0.1
    return ok, 'hill 0, 0.01, 1: push squared in the least state ' + ', '.join('%.2g' % x[1] for x in out)


def a4():
    """two-state thing: no state settles all three of its numbers (z3).  Spins: spreads add to s at least (exact).
    Two half turns that cancel: the total is settled, at nought, and the parts are not"""
    import z3
    x, y, z = z3.Reals('x y z')
    s = z3.Solver()
    s.add(x * x + y * y + z * z <= (3 if 'loose' in M else 1), 1 - x * x == 0, 1 - y * y == 0, 1 - z * z == 0)
    two = s.check() == z3.unsat
    rng = random.Random(2)
    ok = True
    for tw in (1, 2, 3, 4):                 # twice the spin
        n = tw + 1
        for _ in range(20):
            # raising and turning squared stay whole numbers: weigh each rung by its own square
            c = [complex(rng.randint(-5, 5), rng.randint(-5, 5)) for _ in range(n)]
            m = np.arange(tw, -tw - 1, -2) / 2
            up = np.diag([math.sqrt(tw / 2 * (tw / 2 + 1) - k * (k + 1)) for k in m[1:]], 1)
            v = np.array(c) + (0 if any(c) else 1)
            v = v / np.linalg.norm(v)
            mean = [np.vdot(v, o @ v).real for o in ((up + up.T) / 2, (up - up.T) / 2j, np.diag(m))]
            ok &= tw / 2 * (tw / 2 + 1) - sum(q * q for q in mean) >= tw / 2 - 1e-12
    sx, sy, sz = np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])
    one = np.array([0, 1, -1, 0])
    total = [np.kron(o, np.eye(2)) + np.kron(np.eye(2), o) for o in (sx, sy, sz)]
    nought = all(not np.any(t @ one) for t in total)
    part = [np.vdot(one, np.kron(o, np.eye(2)) @ one) for o in (sx, sy, sz)]
    return two and ok and nought and not any(part), 'z3: none; spreads add to s or more for s = 1/2 to 2; a pair that ' \
        'cancels: total nought in all three ways, each half wide open'


# ----------------------------------------------------------------------------------- floor 2: a field, patch by patch
def patch(root, a):
    """root: the net's own root of its law.  Which answers in the patch a are sure: those v on a that root keeps on a.
    Exact: rank of (X_a P_a - 1/4) against rank of root's part from a to the rest"""
    n = len(root)
    b = [i for i in range(n) if i not in a]
    inv = inverse(root)
    xp = [[sum(inv[i][k] * root[k][j] for k in a) - (i == j) for j in a] for i in a]     # 4 X P - 1, on the patch
    out = [[root[i][j] for j in a] for i in b]
    rk = lambda m: (len(m[0]) - len(null_space(m, len(m[0])))) if m else 0
    return rk(xp), rk(out)


def b1():
    """a net of springs in its least motion: a patch has a sure answer in it just when the root law leaves it alone.
    Exact: the two ranks are one, for full nets, nets in rows, and nets in two parts"""
    rng = random.Random(3)
    seen, full = 0, 0
    for t in range(24):
        n = 7
        r = positive(rng, n, 2)
        if t % 3 == 1:                      # neighbours only, in the root itself
            r = [[x if abs(i - j) < 2 else 0 for j, x in enumerate(q)] for i, q in enumerate(r)]
            for i in range(n):
                r[i][i] = 1 + sum(abs(x) for j, x in enumerate(r[i]) if j != i)
        if t % 3 == 2:                      # two parts that don't touch
            r = [[x if (i < 3) == (j < 3) else 0 for j, x in enumerate(q)] for i, q in enumerate(r)]
        for size in (1, 2, 3, 5):
            a = sorted(rng.sample(range(n), size))
            u, v = patch(r, a)
            if 'deaf' in M:
                v = min(size, n - size)
            if u != v:
                return False, f'ranks {u}, {v}'
            seen += 1
            full += u == size
    return True, f'{seen} patches: ranks alike in all; {full} of them have no sure answer at all'


def b2():
    """60 digits: neighbours tied by springs, 14 spots in a ring: no patch of up to half of them has a sure answer"""
    import mpmath as mp
    mp.mp.dps = 60
    n = 14
    law = mp.matrix(n, n)
    for i in range(n):
        law[i, i] = mp.mpf(2) + mp.mpf(1) / 100
        if 'cut' not in M:
            law[i, (i + 1) % n] = law[(i + 1) % n, i] = -1
    w, u = mp.eigsy(law)
    f = lambda e: u * mp.diag([mp.mpf(x) ** e for x in w]) * u.T
    x, p = f(mp.mpf(-1) / 2) / 2, f(mp.mpf(1) / 2) / 2
    out = []
    for size in (1, 2, 4, 7):
        a = x[:size, :size]
        s = mp.cholesky(a)
        ev = mp.eigsy(s.T * p[:size, :size] * s, eigvals_only=True)
        out.append(min(mp.sqrt(e) for e in ev) - mp.mpf(1) / 2)
    return min(out) > mp.mpf(10) ** -40, 'least unrest over the floor, patches of 1, 2, 4, 7: ' + \
        ', '.join(mp.nstr(e, 2) for e in out)


def b3():
    """floating point: one spot of an endless net in d ways: its unrest over the floor, and the bits it shares"""
    from scipy.integrate import quad
    from scipy.special import ive
    out = []
    for d in range(2, 8):
        g = (lambda t: 0.0) if 'alone' in M else (lambda t: ive(0, 2 * t) ** d)      # e^(-2t) I0(2t), each way
        if 'alone' in M:
            out.append((d, 0.5, 0.0))
            continue
        lo = quad(lambda s: 2 * g(s * s), 0, 1)[0] + quad(lambda s: 2 * g(1 / s ** 2) / s ** 2, 0, 1, limit=200)[0]
        hi = quad(lambda s: 2 * (1 - g(s * s)) / s ** 2, 0, 1)[0] + \
            quad(lambda s: 2 * (1 - g(1 / s ** 2)), 0, 1, limit=200)[0]
        v = 0.5 * math.sqrt(lo / math.sqrt(math.pi) * hi / (2 * math.sqrt(math.pi)))
        bits = (v + .5) * math.log2(v + .5) - (v - .5) * math.log2(v - .5)
        out.append((d, v, bits))
    ok = all(v > 0.5 + 1e-4 for _, v, _ in out) and all(a[1] > b[1] for a, b in zip(out, out[1:]))
    return ok, 'ways, unrest, bits: ' + '; '.join('%d %.4f %.3f' % x for x in out)


def spread(d):
    """mean square of a field of one number over a round soft patch of width s (a bell), in units hbar c/s^(d - 1)"""
    ball = 2 * math.pi ** (d / 2) / math.gamma(d / 2)
    return ball / (4 * (2 * math.pi) ** d) * math.gamma((d - 1) / 2)


def kinds(big):
    """kinds of gravity's wave in big directions: a wave runs along one way of n; what is across and has no trace"""
    n = big - 1
    pq = [(i, j) for i in range(n) for j in range(i, n)]
    q = [random.Random(7 + big).randint(1, 9) for _ in range(n)]
    rows = [[(q[j] if i == r else 0) + (q[i] if j == r and i != j else 0) for i, j in pq] for r in range(n)]
    if 'trace' not in M:
        rows.append([int(i == j) for i, j in pq])
    return len(pq) - rank_mod(rows)


def b4():
    """the size of the least motion in d ways, closed form against a sum; gravity's own: kinds x 32 pi x spread"""
    from scipy.integrate import quad
    ok = True
    for d in (3, 7):
        ball = 2 * math.pi ** (d / 2) / math.gamma(d / 2)
        s = quad(lambda k: ball * k ** (d - 1) / (2 * math.pi) ** d * math.exp(-k * k) / (2 * k), 0, 40)[0]
        ok &= abs(s / spread(d) - 1) < 1e-9
    four, eight = kinds(4) * 32 * math.pi * spread(3), kinds(8) * 32 * math.pi * spread(7)
    ok &= kinds(4) == 2 and kinds(8) == 20
    ok &= abs(four - 8 / math.pi) < 1e-12 and abs(eight - 8 / (3 * math.pi ** 3)) < 1e-12
    return ok, f'kinds 2 and 20; stretch squared 8/pi (lP/s)^2 = {four:.3f} in four, 8/(3 pi^3) (l8/s)^6 = ' \
        f'{eight:.4f} in eight'


def table():
    """root mean square of the shape's least motion, by patch"""
    rows = []
    for i, l in enumerate(ELL):
        for m in (1.53, 6.0):
            a = m * L5[i]
            l8 = (LP2 * 2 * l * a ** 3 / 15) ** (1 / (5 if 'big' in M else 6))
            e8 = lambda s: math.sqrt(8 / (3 * math.pi ** 3)) * (l8 / s) ** 3
            rows.append((l, a, l8, l8 / a, e8(l8), e8(a), HOLE[i], e5(i)))
    e4 = lambda s: math.sqrt(8 / math.pi * LP2) / s
    return rows, e4


def e5(i):
    """at the README's hole, under l and over a: gravity runs in five there, l5^3 = lP^2 l, five kinds of wave"""
    return math.sqrt(kinds(5) * 32 * math.pi * spread(4)) * (L5[i] / HOLE[i]) ** 1.5


def b5():
    """floating point: numbers for the page; l8 gives back our own strength of gravity"""
    rows, e4 = table()
    ok = all(0.5 < 1 / r[3] < 6 for r in rows) and all(r[5] < r[4] for r in rows)
    ok &= abs(rows[0][2] ** 6 * 15 / (2 * rows[0][0] * rows[0][1] ** 3) / LP2 - 1) < 1e-9
    return ok, 'at l8 %.2g; at the walls %.2g to %.2g; the hole %.2g, %.2g, even in the depth %.2g, %.2g; a ' \
        'metre %.2g' % (
        rows[0][4], min(r[5] for r in rows), max(r[5] for r in rows), e5(0), e5(1), e4(HOLE[0]), e4(HOLE[1]), e4(1.0))


# --------------------------------------------------------------------------- floor 4: gravity's own tie, spot by spot
def bend_mod(h0, near, n, p=P):
    """R at a spot of a grid (step 1), modulo p: h0 the shape there, near(steps) the shape elsewhere.  Middle slopes"""
    half, quarter = pow(2, -1, p), pow(4, -1, p)
    e = lambda *s: tuple(sum(x for k, x in s if k == i) for i in range(n))
    d1 = np.array([(near(e((a, 1))) - near(e((a, -1)))) * half % p for a in range(n)])
    d2 = np.zeros((n, n, n, n), dtype=np.int64)
    for a in range(n):
        d2[a, a] = (near(e((a, 1))) + near(e((a, -1))) - 2 * h0) % p
        for b in range(a):
            d2[a, b] = d2[b, a] = (near(e((a, 1), (b, 1))) - near(e((a, 1), (b, -1))) - near(e((a, -1), (b, 1)))
                                   + near(e((a, -1), (b, -1)))) * quarter % p
    inv = np.array(inv_mod(h0, p))
    es = lambda s, *x: np.einsum(s, *x, optimize=True) % p
    low = (d1.transpose(1, 0, 2) + d1.transpose(1, 2, 0) - d1) * half % p            # G_{e, bc}, e first
    up = es('ae,ebc->abc', inv, low)
    # R = h^ac h^bd [ (d_b d_c h_ad + d_a d_d h_bc - d_a d_c h_bd - d_b d_d h_ac)/2 + G_{e,bc} G^e_ad - G_{e,bd} G^e_ac ]
    s2 = es('ac,abcd->bd', inv, (d2.transpose(2, 0, 1, 3) + d2.transpose(0, 2, 3, 1) - d2.transpose(0, 2, 1, 3)
                                 - d2.transpose(2, 0, 3, 1)) * half % p)
    if 'slopes' in M:
        return int(es('bd,bd->', inv, s2))
    t1 = es('ebc,ac->eba', low, inv)
    t1 = es('eba,ead->bd', t1, up)
    t2 = es('eac,ac->e', up, inv)
    t2 = es('ebd,e->bd', low, t2)
    return int(es('bd,bd->', inv, (s2 + t1 - t2) % p))


def inv_mod(a, p=P):
    n = len(a)
    b = [[int(x) % p for x in r] + [int(i == j) for j in range(n)] for i, r in enumerate(a)]
    for c in range(n):
        k = next(i for i in range(c, n) if b[i][c])
        b[c], b[k] = b[k], b[c]
        v = pow(b[c][c], -1, p)
        b[c] = [x * v % p for x in b[c]]
        for i in range(n):
            if i != c and b[i][c]:
                f = b[i][c]
                b[i] = [(x - f * y) % p for x, y in zip(b[i], b[c])]
    return [r[n:] for r in b]


def feel(v, i, j, c):
    """what the push of number ij next door, along c, leaves of R here when it is taken twice (over 2 (1/2)^2);
    v = 1/h"""
    if i == j:
        return (v[i][i] * v[c][c] - v[i][c] ** 2) * v[i][i] / 2
    return (3 * v[c][c] * v[i][i] * v[j][j] + v[c][c] * v[i][j] ** 2) / 2 + v[i][j] * v[i][c] * v[j][c] \
        - (v[j][c] ** 2 * v[i][i] + v[i][c] ** 2 * v[j][j]) * 3 / 2


def c1():
    """the tie at a spot feels the shape next door.  R here, as one number ij of the shape one step along c
    goes up, bends
    by u/2: for a stretch u = h^ii (h^ii h^cc - h^ic^2)/2, for a shear a longer one.  All 28, any shapes, on a grid"""
    rng = random.Random(4)
    n, seen = 7, 0
    for i in range(n):
        for j in range(i, n):
            c = rng.choice([x for x in range(n) if x not in (i, j)])
            base = {}

            def near(s, t=0):
                if s not in base:
                    r = np.random.RandomState(rng.randrange(2 ** 31)).randint(0, P, (n, n))
                    base[s] = (r + r.T) % P
                h = base[s]
                if t and s == tuple(int(k == c) for k in range(n)):
                    h = h.copy()
                    h[i, j] += t
                    if i != j:
                        h[j, i] += t
                return h % P
            h0 = near((0,) * n)
            f = [bend_mod(h0, lambda s, t=t: near(s, t), n) for t in (0, 1, 2)]
            second = (f[2] - 2 * f[1] + f[0]) % P
            v = [[Fr(x) for x in r] for r in inv_mod(h0)]
            u = feel(v, i, j, c) / 2
            want = u.numerator * pow(u.denominator, -1, P) % P
            if second != want or not want:
                return False, f'number {i}{j}, along {c}: {second}, not {want}'
            seen += 1
    return True, f'{seen} numbers of the shape, each with a neighbour whose tie feels it'


def c2():
    """a stretch: u is above nought for every shape (z3).  A shear: u can be nought (z3), but then u itself is a settled
    number of the shape here, and the tie here, taken twice with u, leaves tr(E/h E/h) - (3 u)^2/6 with E = du/d(1/h),
    whose cc part is above nought (z3): so nothing is left either (exact, random shapes)"""
    import z3
    a, b, x, w, y, z = z3.Reals('vii vjj vij vcc vic vjc')
    v = [[a, x, y], [x, b, z], [y, z, w]]
    det2 = lambda p, q: v[p][p] * v[q][q] - v[p][q] ** 2 > 0
    rule = [a > 0, b > 0, w > 0, det2(0, 1), det2(0, 2), det2(1, 2)]
    det3 = a * (b * w - z * z) - x * (x * w - z * y) + y * (x * z - b * y) > 0
    one = (a * w - y * y) * a / 2 if 'sign' not in M else (a * w - 2 * y * y) * a / 2
    s = z3.Solver()
    s.add(*rule, det3, one <= 0)
    stretch = s.check() == z3.unsat
    t = z3.Solver()                         # an example, by hand: no empty claim, and a shear may give nought
    t.add(a == 5, b == 5, w == 1, y == 2, z == 2, x > 3, x < 5, *rule, det3)
    t.add((3 * w * a * b + w * x * x) / 2 + x * y * z - (z * z * a + y * y * b) * 3 / 2 == 0)
    r = z3.Solver()
    r.add(w > 0, a > 0, b > 0, (3 * a * b + x * x) / 2 <= 0)
    ok = stretch and t.check() == z3.sat and r.check() == z3.unsat
    rng = random.Random(14)
    n, below, above = 4, 0, 0
    for k in range(60):
        big = rng.choice((1, 6))
        h = inverse(positive(rng, n, 2))
        shift = [Fr(rng.randint(-big, big) * (p != 2)) for p in range(n)]    # 1/h made skew against c = 2
        vv = inverse(h)
        vv = [[vv[p][q] + shift[p] * vv[2][q] + shift[q] * vv[p][2] + shift[p] * shift[q] * vv[2][2]
               for q in range(n)] for p in range(n)]
        h = inverse(vv)
        u = feel(vv, 0, 1, 2)
        below, above = below + (u < 0), above + (u > 0)
        e = [[Fr(0)] * n for _ in range(n)]                  # du/dv, exact: u is of second order in each number
        for p in range(n):
            for q in range(p, n):
                def at(d):
                    m = [list(r_) for r_ in vv]
                    m[p][q] += d
                    if p != q:
                        m[q][p] += d
                    return feel(m, 0, 1, 2)
                g = (at(1) - at(-1)) / 2 - (at(2) - 2 * at(1) + 2 * at(-1) - at(-2)) / 12
                e[p][q] = e[q][p] = g if p == q else g / 2
        ev = [[sum(e[p][m] * vv[m][q] for m in range(n)) for q in range(n)] for p in range(n)]
        square = sum(ev[p][q] * ev[q][p] for p in range(n) for q in range(n))
        ok &= sum(ev[p][p] for p in range(n)) == 3 * u and square > 0
        # the same from the shape's own side: d u/d h = -v E v, and the tie's measure h h - h h/6
        up = [[-sum(vv[p][m] * ev[m][q] for m in range(n)) for q in range(n)] for p in range(n)]
        hu = [[sum(h[p][m] * up[m][q] for m in range(n)) for q in range(n)] for p in range(n)]
        ok &= sum(hu[p][q] * hu[q][p] for p in range(n) for q in range(n)) == square
    return ok and below > 0 and above > 0, f'stretch: never nought; shear: {above} above, {below} below nought of 60, ' \
        'and where it is nought the second step holds'


def tie_words(rng, neighbours=True):
    """a small tie with everything in it, numbers: 0 the shape here, 1 the shape next door, 2 a field here.  The push
    squared with factors in any order; the bend's part with the neighbour's square; a slope tied to the field;
    constants"""
    n = 3
    q, y, f, dq, df = q_(n, 0), q_(n, 1), q_(n, 2), d_(n, 0), d_(n, 2)
    word = [q] * 2 + [dq] * 2
    rng.shuffle(word)
    k = word[0]
    for w in word[1:]:
        k = k * w
    v = q * q * 5 + q * 3 + f * f * q + W(n, {((0,) * n, (0,) * n): Fr(7)})
    if neighbours:
        v = v + (q * q + W(n, {((0,) * n, (0,) * n): Fr(1)})) * (y * y * 2 - y * 3) + y * f * 4
    return k * rng.randint(1, 5) + df * df + v, k, v


def c3():
    """the order of the pushes at one spot is not settled in print; it drops out.  Twice against the tie, the neighbour's
    push leaves the bend's square only, the shape leaves the push's square only, for every order"""
    rng = random.Random(5)
    n = 3
    left = set()
    for _ in range(30):
        h, k, v = tie_words(rng, 'lone' not in M)
        d = d_(n, 1)
        a = comm(d, comm(d, h))
        want = (q_(n, 0) * q_(n, 0) + W(n, {((0,) * n, (0,) * n): Fr(1)})) * 4       # 4 (q^2 + 1), above nought
        s = q_(n, 0)
        b = comm(s, comm(s, h))
        if not (a == want):
            return False, 'the push next door: something else is left'
        if set(b.t) != {((2, 0, 0), (0, 0, 0))}:
            return False, 'the shape here: something else is left'
        left.add(b.t[((2, 0, 0), (0, 0, 0))])
    return min(left) > 0, f'30 orders: 4(q^2 + 1) for the push next door; {sorted(left)} q^2 for the shape'


def c4():
    """the shape at a spot, twice against the tie there: 5/6 h_ii^2, 2 h_ii h_jj + 4/3 h_ij^2, above nought for all 28;
    the size: -7/6; as a whole 27 plus, one minus"""
    rng = random.Random(6)
    n = 7
    lam = Fr(1, 1) if 'lam' in M else Fr(1, 6)
    for _ in range(4):
        h = positive(rng, n)
        for i in range(n):
            for j in range(i, n):
                k = [[Fr(int((a, b) in ((i, j), (j, i)))) for b in range(n)] for a in range(n)]
                hk = [[sum(h[a][c] * k[c][b] for c in range(n)) for b in range(n)] for a in range(n)]
                got = sum(hk[a][b] * hk[b][a] for a in range(n) for b in range(n)) - lam * sum(
                    hk[a][a] for a in range(n)) ** 2
                want = Fr(5, 6) * h[i][i] ** 2 if i == j else 2 * h[i][i] * h[j][j] + Fr(4, 3) * h[i][j] ** 2
                if got != want or got <= 0:
                    return False, f'number {i}{j}: {got}'
    size = n - lam * n * n
    pq = [(i, j) for i in range(n) for j in range(i, n)]
    g = [[(int(a == b) * (1 if a[0] == a[1] else 2)) - lam * int(a[0] == a[1]) * int(b[0] == b[1]) for b in pq]
         for a in pq]
    return size == Fr(-7, 6) and inertia(g) == (27, 1, 0), f'all 28 above nought; the size {size}; {inertia(g)[:2]}'


def c5():
    """ways out of one history, a spot: the changes of shape that neither marks nor moments make.  n(n + 1)/2 - n - 1 =
    D(D - 3)/2, and the tie's push squared is not nought on them.  A tie shuts at most one (z3, c6)"""
    rng = random.Random(8)
    out = {}
    for big in range(3, 12):
        n = big - 1
        pq = [(i, j) for i in range(n) for j in range(i, n)]
        q = [rng.randint(1, 5) for _ in range(n)]
        kk = [[rng.randint(-4, 4) for _ in range(n)] for _ in range(n)]
        rows = [[(q[j] if i == r else 0) + (q[i] if j == r and i != j else 0) for i, j in pq] for r in range(n)]
        if 'moment' not in M:
            rows.append([(kk[i][j] + kk[j][i]) if i != j else kk[i][i] for i, j in pq])
        free = null_space(rows, len(pq))
        lam = Fr(1, n - 1) if n > 1 else 0
        t = lambda v: sum(x for x, (i, j) in zip(v, pq) if i == j)
        g = [[sum(x * y * (1 if i == j else 2) for x, y, (i, j) in zip(u, v, pq)) - lam * t(u) * t(v) for v in free]
             for u in free]
        out[big] = (len(free), inertia(g) if free else (0, 0, 0))
    ok = all(v[0] == b * (b - 3) // 2 for b, v in out.items())
    ok &= all((v[0] > 1) == (b >= 4) and v[1][0] >= v[0] - 1 for b, v in out.items())
    return ok, 'directions: ways out (plus, minus) ' + ', '.join(f'{b}: {v[0]} {v[1][:2]}' for b, v in out.items())


def c6():
    """in a measure with one minus sign, no two separate ways are both light-like and square to each other: a tie leaves
    at most one number of a spot's shape shut (z3, one minus and two or three plus; by hand for any number)"""
    import z3
    for plus in (2, 3):
        u = z3.Reals(' '.join(f'u{i}' for i in range(plus + 1)))
        v = z3.Reals(' '.join(f'v{i}' for i in range(plus + 1)))
        minus = 2 if 'two' in M else 1
        g = lambda a, b: sum((-1 if i < minus else 1) * x * y for i, (x, y) in enumerate(zip(a, b)))
        s = z3.Solver()
        s.set('timeout', 20000)
        # stretch so that u0 = 1, take u off v so that v0 = 0; v not nought, stretched to length 1
        s.add(u[0] == 1, v[0] == 0, sum(x * x for x in v) == 1, g(u, u) == 0, g(v, v) == 0, g(u, v) == 0)
        if s.check() != z3.unsat:
            return False, f'{plus} plus: {s.check()}'
    return True, 'none, for 2 and 3 plus'


def c7():
    """one history on a grid, seen at all its moments and in all marks, fills at most D numbers a spot, where the ties
    leave at least n(n + 1)/2 - 1 open: exact rank, a bent history, D = 3, 4, 5"""
    rng = random.Random(9)
    said, ok = [], True
    for big, side in ((3, 4), (4, 3), (5, 3)):
        n = big - 1
        spots = list(it.product(range(side), repeat=n))
        at = {s: k for k, s in enumerate(spots)}
        pq = [(i, j) for i in range(n) for j in range(i, n)]
        tall = big * (2 if 'wide' in M else 1)
        place = np.array([[rng.randrange(P) for _ in range(tall)] for _ in spots])
        lin = np.array([[rng.randrange(P) for _ in range(tall)] for _ in range(tall)])    # g_AA(X) = +-1 + lin.X
        step = lambda s, i, e: at[tuple((x + e * (k == i)) % side for k, x in enumerate(s))]
        half = pow(2, -1, P)
        jac = np.zeros((len(spots) * len(pq), len(spots) * tall), dtype=np.int64)
        for k, s in enumerate(spots):
            slope = [((place[step(s, i, 1)] - place[step(s, i, -1)]) * half + np.eye(tall, dtype=np.int64)[i + 1]) % P
                     for i in range(n)]
            g = [(-1 if a == 0 else 1) + int(lin[a] @ place[k] % P) for a in range(tall)]
            for r, (i, j) in enumerate(pq):
                row = k * len(pq) + r
                for a in range(tall):
                    for (u, v) in ((i, j), (j, i)):         # d(g_a s_i s_j) by the places next door
                        f = g[a] * int(slope[v][a]) * half % P
                        jac[row, step(s, u, 1) * tall + a] += f
                        jac[row, step(s, u, -1) * tall + a] -= f
                    f = int(slope[i][a]) * int(slope[j][a]) % P
                    for b in range(tall):
                        jac[row, k * tall + b] += int(lin[a][b]) * f % P
        r = rank_mod(jac)
        need = (len(pq) - 1) * len(spots)
        said.append(f'{big}: {r} of {need} asked')
        ok &= (r < need) == (big >= 4) and r <= tall * len(spots)
    return ok, '; '.join(said)


def c8():
    """which bulks could be without push: only where the tie has nothing but pushes.  An even flat bulk, bare, no
    constant: yes, all shapes alike.  With a constant, a bend, a field or a neighbour: no.  One shape alone: never"""
    n = 3
    q, y, f = q_(n, 0), q_(n, 1), q_(n, 2)
    k = q * q * d_(n, 0) * d_(n, 0) + q * d_(n, 0) * 3
    bare = not k.on_one().t
    cases = {'constant': q * q * 7, 'bend': q * 5, 'field': f * f * q, 'neighbour': (q * q + q) * y * y}
    if 'none' in M:
        cases['constant'] = q * 0
    stays = [name for name, v in cases.items() if (k + v).on_one().t]
    alone = comm(q, comm(q, k)).t                       # not nought though the tie is bare
    return bare and len(stays) == 4 and bool(alone), f'bare: no push is allowed; not with {stays}; one shape ' \
        f'alone: never'


def c9():
    """the plain law does allow a bulk at rest: 638's shape with nought push obeys the plain tie, R7 = 2 Lambda8"""
    rng = random.Random(10)
    ok = True
    for _ in range(20):
        l, a = Fr(rng.randint(1, 9)), Fr(rng.randint(1, 9), 5)
        w = [Fr(rng.randint(1, 9), 3) for _ in range(4)]
        k2 = 1 / l ** 2 + 3 / a ** 2
        omega = 1 + w[0] / l + sum(w[1:]) / a
        n = 6 if 'six' in M else 7
        # shape = flat/omega^2, omega with a constant slope: R = (n - 1)(2 omega lap omega - n |slope|^2)
        r7 = (n - 1) * (2 * omega * 0 - n * k2)
        ok &= r7 == 2 * -21 * k2
    return ok, 'R7 = 2 Lambda8 off the walls, at every spot'


# --------------------------------------------------------------------------------------------- the same breath
def c10():
    """one whole, H = (p^2 + q^2)/2 - (P^2 + Q^2)/2 (the size's minus): nothing changes, and every push is open; the
    pushes' part is minus the rest's and not nought; read by the clock the thing swings"""
    n, top = 12, 8
    a = np.diag(np.sqrt(np.arange(1, n)), 1)
    x, p = (a + a.T) / math.sqrt(2), (a - a.T) / (1j * math.sqrt(2))
    one = np.eye(n)
    psi = np.zeros((n, n))
    for k in range(top):
        psi[k, k if 'odd' not in M else k + 1] = 0.6 ** k
    psi = psi / np.linalg.norm(psi)
    on = lambda o, u, s: o @ s @ u.T                       # first thing, second thing
    kin = (on(p @ p, one, psi) - on(one, p @ p, psi)) / 2
    rest = (on(x @ x, one, psi) - on(one, x @ x, psi)) / 2
    still = np.linalg.norm(kin + rest)
    mean = np.vdot(psi, on(p, one, psi)).real
    p2 = np.vdot(psi, on(p @ p, one, psi)).real
    seen = []
    for t in np.linspace(0, 2 * math.pi, 9):               # clock found at a turn t: a swinging bell
        c = np.array([0.9 ** k * np.exp(-1j * k * t) / math.sqrt(math.factorial(k)) for k in range(n)])
        s = psi @ c.conj()
        seen.append(np.vdot(s, x @ s).real / np.vdot(s, s).real)
    swing = max(seen) - min(seen)
    ok = still < 1e-12 and np.linalg.norm(kin) > .1 and abs(mean) < 1e-12 and p2 >= .5 and swing > .3
    return ok, 'change %.0e; pushes on the whole %.2f; mean push %.0e, squared %.2f; swing by the clock %.2f' % (
        still, np.linalg.norm(kin), mean, p2, swing)


def c11():
    """a sheet's place across: twice against sqrt(P^2 + m^2) it leaves m^2/(P^2 + m^2)^(3/2), never nought if
    the sheet has
    a tension"""
    import sympy as sp
    pp, m = sp.symbols('P m', positive=True)
    e = sp.sqrt(pp ** 2 + (m ** 2 if 'slack' not in M else 0))
    got = sp.simplify(sp.diff(e, pp, 2) - m ** 2 / (pp ** 2 + m ** 2) ** sp.Rational(3, 2))
    return got == 0, 'exact'


def c12():
    """a whole that lies on too thin a set: its sharpest part, of order m across the set, comes out of the tie as order
    m + 2, times the tie's square of the ways across.  That map loses nothing, unless one way only is left across, and
    light-like.  Exact ranks: three ways across with one minus; the twenty of c5 for m = 0, 1"""
    def loses(signs, m):
        r = len(signs)
        deg = lambda k: [t for t in it.product(range(k + 1), repeat=r) if sum(t) == k] if r < 6 else \
            [tuple(sum(1 for x in c if x == i) for i in range(r)) for c in it.combinations_with_replacement(range(r), k)]
        src, dst = deg(m), {t: i for i, t in enumerate(deg(m + 2))}
        a = np.zeros((len(src), len(dst)), dtype=np.int64)
        for i, t in enumerate(src):
            for w, e in enumerate(signs):
                a[i, dst[tuple(x + 2 * (k == w) for k, x in enumerate(t))]] += e
        return len(src) - rank_mod(a)
    three = [loses((1, 1, -1) if 'null' not in M else (0, 0, 0), m) for m in range(5)]
    twenty = [loses((1,) * 20, m) for m in (0, 1)]
    one = [loses((0,), m) for m in range(3)]
    return not any(three + twenty) and all(one), f'lost: {three}, {twenty}; one light-like way: {one}'


def d1():
    """floating point, for 902: two places tied by a spring.  In the least motion both pushes are open and the
    share stays
    as it is; let the spring swing and the share grows"""
    def bits(s):
        v = math.sqrt(max(s[0, 0] * s[2, 2] - s[0, 2] ** 2, .25))
        return 0 if v <= .5 + 1e-12 else (v + .5) * math.log2(v + .5) - (v - .5) * math.log2(v - .5)

    def run(depth, turns=12, steps=6000):
        law = lambda g: np.array([[1 + g, -g], [-g, 1 + g]])
        w, u = np.linalg.eigh(law(.3))
        s = np.zeros((4, 4))
        s[:2, :2], s[2:, 2:] = u @ np.diag(w ** -.5) @ u.T / 2, u @ np.diag(w ** .5) @ u.T / 2
        first, dt, om = bits(s), turns * 2 * math.pi / steps, 2 * math.sqrt(1.6)
        for k in range(steps):                          # half kick, drift, half kick
            kick, drift = np.eye(4), np.eye(4)
            kick[2:, :2] = -law(.3 * (1 + depth * math.sin(om * (k + .5) * dt))) * dt / 2
            drift[:2, 2:] = np.eye(2) * dt
            m = kick @ drift @ kick
            s = m @ s @ m.T
        return first, bits(s), s[2, 2]
    calm, swung = run(0.0), run(0.0 if 'dead' in M else 0.5)
    ok = abs(calm[0] - calm[1]) < 1e-3 and calm[2] > .4 and swung[1] > 3 * calm[0]
    return ok, 'least motion: %.4f, later %.4f bits, push squared %.2f; spring swinging: %.2f bits' % (*calm, swung[1])


CHECKS = [(f.__name__, f) for f in (a1, a2, a3, a4, b1, b2, b3, b4, b5, c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11,
                                    c12, d1)]
MUTANTS = [('calm', 'a1'), ('soft', 'a2'), ('flat', 'a3'), ('loose', 'a4'), ('deaf', 'b1'), ('cut', 'b2'),
           ('alone', 'b3'), ('trace', 'b4'), ('big', 'b5'), ('slopes', 'c1'), ('sign', 'c2'), ('lone', 'c3'),
           ('lam', 'c4'), ('moment', 'c5'), ('two', 'c6'), ('wide', 'c7'), ('none', 'c8'), ('six', 'c9'),
           ('odd', 'c10'), ('slack', 'c11'), ('null', 'c12'),
           ('dead', 'd1')]
LEAN = '/root/sci/bin/lean/lean'
BROKEN = [('the pair may be nought', '(c_ne : ∀ x : V, st c x = 0 → x = 0)', '(c_ne : ∀ x : V, st c x = 0 → x = x)'),
          ('answers need not multiply', '(mul : ∀ x y, chi (x * y) = chi x * chi y)',
           '(mul : ∀ x y, chi (x * y) = chi (x * y))'),
          ('what is left may idle', '(busy : ∀ x, G x = 0 → x = 0)', '(busy : ∀ x, G x = 0 → G x = 0)'),
          ('a shear with nothing after it', '(busy2 : ∀ x, G x = 0 → G2 x = 0 → x = 0)',
           '(busy2 : ∀ x, G x = 0 → G2 x = 0 → G x = 0)'),
          ('no tie', '(there : x ≠ 0) (tie : H x = 0) :', '(there : x ≠ 0) (tie : H 0 = 0) :'),
          ('the push may idle', '(bp : ∀ x, Gp x = 0 → x = 0)', '(bp : ∀ x, Gp x = 0 → P x = 0)'),
          ('nothing bent', '(bent : W x ≠ 0)', '(bent : W x = W x)'),
          ('nothing moves', '(moves : stuff s ≠ stuff t)', '(moves : s ≠ t)'),
          ('three directions', '(h : 4 ≤ D) : 2 * D', '(h : 3 ≤ D) : 2 * D')]


def lean():
    here = os.path.dirname(os.path.abspath(__file__))
    src = open(os.path.join(here, 'NeverRest909.lean'), encoding='utf-8').read()

    def run(text):
        r = subprocess.run([LEAN, '--stdin'], input=text, capture_output=True, text=True, timeout=50)
        return r.returncode == 0 and 'sorry' not in r.stdout + r.stderr
    good = run(src)
    print('ok ' if good else 'BAD', 'the file as it stands')
    n = 0
    for name, a, b in BROKEN:
        assert src.count(a) == 1, name
        bad = not run(src.replace(a, b))
        n += bad
        print('refused' if bad else 'MISSED ', name)
    print(f'{n} of {len(BROKEN)} broken copies refused')
    return 0 if good and n == len(BROKEN) else 1


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else ''
    if arg == '--lean':
        return lean()
    if arg == '--table':
        rows, e4 = table()
        print('l (m)      a (m)     l8 (m)    l8/a  stretch at l8, at a; the hole (m), stretch there in five')
        for r in rows:
            print('%.3g  %.2e  %.2e  %.2f  %.3f  %.3f;  %.2e  %.1e' % r)
        for s in (*HOLE, 1e-3, 1.0, 1e3):
            print('ours, %.3g m: %.2g; pace c/s %.1e a second' % (s, e4(s), C / s))
        return 0
    if arg == '--mutants':
        n = 0
        for m, c in MUTANTS:
            M.clear()
            M.add(m)
            try:
                bad = not dict(CHECKS)[c]()[0]
            except Exception:               # a broken copy may break down: that counts as seen
                bad = True
            M.clear()
            n += bad
            print('caught' if bad else 'MISSED', c, m)
        print(f'{n} of {len(MUTANTS)} broken copies caught')
        return 0 if n == len(MUTANTS) else 1
    bad = 0
    for name, f in CHECKS:
        ok, said = f()
        bad += not ok
        print('ok ' if ok else 'BAD', name, ' '.join(f.__doc__.split()) if arg else '', '|', said)
    print(f'{len(CHECKS) - bad} of {len(CHECKS)} checks hold')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
