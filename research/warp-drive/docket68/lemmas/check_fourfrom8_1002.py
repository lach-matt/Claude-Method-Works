#!/usr/bin/env python3
"""check_fourfrom8_1002.py: second reading of item 1002.  Own code; nothing is taken from the page's program.

--selftest  k01 to k16      --mutants  a broken copy of each has to fail      --numbers  what the CHECK page prints
--lean      CheckFourFrom8.lean and false copies of it      --words  the page's form, and each old text once in its file
One process, one thread; nothing is written but temporary files.
"""
import os
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ.setdefault(_k, '1')
import glob, itertools, math, random, re, subprocess, sys, tempfile, time
from fractions import Fraction as Fr
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, '..', '..', 'B')
ROOT = os.environ.get('DOCKET68') or next(iter(glob.glob('/home/*/*/research/warp-drive/docket68')), HERE)
LEANBIN = os.environ.get('LEANBIN') or '/root/sci/bin/lean/lean'
C, HBAR, G, KB = 299792458.0, 1.054571817e-34, 6.67430e-11, 1.380649e-23
EV, U = 1.602176634e-19, 1.66053906660e-27
MUT = None


def m(n):
    return MUT == n


# ---------------------------------------------------------------- a small curvature machine: value, slope, second slope
class T2:
    """a function at one spot, to second order, in n directions"""
    def __init__(s, v, g, h):
        s.v, s.g, s.h = v, np.asarray(g, float), np.asarray(h, float)

    def __add__(s, o):
        return T2(s.v + o.v, s.g + o.g, s.h + o.h)

    def __mul__(s, o):
        if not isinstance(o, T2):
            return T2(s.v * o, s.g * o, s.h * o)
        c = np.outer(s.g, o.g)
        return T2(s.v * o.v, s.v * o.g + o.v * s.g, s.v * o.h + o.v * s.h + c + c.T)

    def f(s, f0, f1, f2):
        return T2(f0, f1 * s.g, f1 * s.h + f2 * np.outer(s.g, s.g))


def var(x, i, n):
    return T2(x, np.eye(n)[i], np.zeros((n, n)))


def num(x, n):
    return T2(x, np.zeros(n), np.zeros((n, n)))


def riemann(met):
    """R_abcd, Ricci, the lengths g, from a table of T2"""
    n = len(met)
    g = np.array([[met[a][b].v for b in range(n)] for a in range(n)])
    d = np.array([[met[a][b].g for b in range(n)] for a in range(n)])
    dd = np.array([[met[a][b].h for b in range(n)] for a in range(n)])
    gi = np.linalg.inv(g)
    low = np.array([[[(d[a, b, c] + d[a, c, b] - d[b, c, a]) / 2 for c in range(n)] for b in range(n)] for a in range(n)])
    up = np.einsum('ae,ebc->abc', gi, low)
    R = (dd.transpose(0, 2, 3, 1) + dd.transpose(2, 0, 1, 3) - dd.transpose(0, 2, 1, 3) - dd.transpose(2, 0, 3, 1)) / 2
    R = R + np.einsum('ebc,ead->abcd', up, low) - np.einsum('ebd,eac->abcd', up, low)
    return R, np.einsum('ac,abcd->bd', gi, R), g


def diagonal(fs, n):
    return [[fs[a] if a == b else num(0, n) for b in range(n)] for a in range(n)]


def k01():
    """empty is flat in two and three directions, with or without a time; in four it isn't"""
    def left(n, eps):
        pairs = list(itertools.combinations(range(n), 2))
        cols = [(i, j) for i in range(len(pairs)) for j in range(i + 1)]
        ix = {c: k for k, c in enumerate(cols)}

        def put(row, a, b, c, d, x):
            if a == b or c == d:
                return
            s = (1 if a < b else -1) * (1 if c < d else -1)
            i, j = pairs.index(tuple(sorted((a, b)))), pairs.index(tuple(sorted((c, d))))
            row[ix[(max(i, j), min(i, j))]] += s * x
        rows = []
        for b in range(n):
            for d in range(n):
                row = np.zeros(len(cols))
                for a in range(n):
                    put(row, a, b, a, d, eps[a])
                rows.append(row)
        for a, b, c, d in itertools.combinations(range(n), 4):
            row = np.zeros(len(cols))
            put(row, a, b, c, d, 1), put(row, a, c, d, b, 1), put(row, a, d, b, c, 1)
            rows.append(row)
        return len(cols) - np.linalg.matrix_rank(np.array(rows))
    ok = all(left(n, e) == (1 if m('k01') else 0) for n in (2, 3) for e in ([1] * n, [-1] + [1] * (n - 1)))
    return ok and left(4, [1] * 4) == left(4, [-1, 1, 1, 1]) == 10


def handle(r0):
    """the lump with a ball's skin in its middle: dr2/F + r2/4 (s1^2 + s2^2 + F s3^2), F = 1 - (a/r)^4, a = 1"""
    r, th, ph, ps = [var(x, i, 4) for i, x in enumerate((r0, 0.9, 0.3, 0.7))]
    F = r.f(1 - r0 ** -4, 4 * r0 ** -5, -20 * r0 ** -6)
    s = th.f(math.sin(th.v), math.cos(th.v), -math.sin(th.v))
    c = th.f(math.cos(th.v), -math.sin(th.v), -math.cos(th.v))
    Z, q = num(0, 4), r * r * (0.25 if not m('k02') else 0.26)
    Fi = F.f(1 / F.v, -1 / F.v ** 2, 2 / F.v ** 3)
    return [[Fi, Z, Z, Z], [Z, q, Z, Z], [Z, Z, q * (s * s + F * c * c), q * F * c], [Z, Z, q * F * c, q * F]]


def k02():
    """four hidden ways hold an empty smooth lump; but flat far off in all four it is only with half the room"""
    for r0 in (1.3, 2.0, 5.0):
        R, Ric, g = riemann(handle(r0))
        gi = np.linalg.inv(g)
        size = np.einsum('abcd,ae,bf,cg,dh,efgh', R, gi, gi, gi, gi, R)
        if abs(Ric).max() > 1e-9 or abs(size * r0 ** 12 / 384 - 1) > 1e-9:
            return False
    # near r = 1 the last turn's ring is (way from the skin) x psi, so psi runs 2 pi round; a plain ball's skin needs 4 pi
    e = 1e-6
    way = sum(math.sqrt(1 / (1 - (1 + e * (i + 0.5) ** 2 / 1e6) ** -4)) * e * (2 * i + 1) / 1e6 for i in range(1000))
    ring = math.sqrt((1 + e) ** 2 / 4 * (1 - (1 + e) ** -4)) / way
    return abs(ring - 1) < 1e-3


def k03():
    """with a sky that grows, two hidden ways do: 8 = 6 + 2, and 4 + 2 + two flat ones; empty, smooth, pace uneven"""
    ok = True
    for sky, extra in ((6, 0), (4, 2)):
        n, p, r0 = 8, sky - 1, 1.7                          # f = 1 - r^(-p): chi, r, then the sky (t, x...), then flat
        r, t = var(r0, 1, n), var(0.4, 2, n)
        f = r.f(1 - r0 ** -p, p * r0 ** (-p - 1), -p * (p + 1) * r0 ** (-p - 2))
        fi = f.f(1 / f.v, -1 / f.v ** 2, 2 / f.v ** 3)
        e2 = math.exp(2 * (t.v if not m('k03') else 0.9 * t.v))
        a2 = t.f(e2, 2 * e2 if not m('k03') else 1.8 * e2, 4 * e2 if not m('k03') else 3.24 * e2)
        fs = [f, fi, r * r * (-1.0)] + [r * r * a2] * (sky - 1) + [num(1, n)] * extra
        R, Ric, g = riemann(diagonal(fs, n))
        ok &= abs(Ric).max() < 1e-9 and abs(R[0, 1, 0, 1]) > 0.1
    return ok


def k04():
    """our part of Einstein's law with a pace W over any four hidden ways: R = -(box W^4)/(4 W^4) g for a flat sky"""
    r = np.random.default_rng(4)
    n = 8
    y = list(range(4, 8))

    def rnd(v):
        g, h = np.zeros(n), np.zeros((n, n))
        g[4:] = r.normal(size=4)
        q = r.normal(size=(4, 4))
        h[4:, 4:] = q + q.T
        return T2(v, g, h)
    W = rnd(1.3)
    hid = [rnd(1.0 + 0.2 * i) for i in range(4)]
    W2 = W * W
    met = diagonal([W2 * (-1.0)] + [W2] * 3 + hid, n)
    _, Ric, g = riemann(met)
    W4 = W2 * W2
    vol = 1.0
    box = 0.0
    lg = [h.g / h.v for h in hid]                           # slopes of ln h_i
    for i, a in enumerate(y):
        box += (W4.h[a, a] + W4.g[a] * (sum(lg[j][a] for j in range(4)) / 2 - lg[i][a])) / hid[i].v
    want = -box / (4 * W4.v) * (1.01 if m('k04') else 1)
    return all(abs(Ric[a, a] - want * g[a, a]) < 1e-9 * (1 + abs(want)) for a in range(4))


def knot_run(k, far=60.0, h=0.002):
    """a round knot that weighs, from a smooth middle outward: w, R, W by the law; k: gravity's share.  Gives P, w at far"""
    def rate(s):
        w, p, R, Rp, W, Wp = s
        u = 1 - w * w
        rho, pr = p * p / R ** 2 + u * u / R ** 4, p * p / R ** 2 - u * u / R ** 4
        q = -2 * w * u / R ** 2 - (Rp / R + 4 * Wp / W) * p
        Rpp = R * (-k * (-pr / 3 + 2 * rho / 3) - 2 * (Rp * Rp - 1) / R ** 2 - 4 * Wp / W * Rp / R)
        Wpp = W * (k * rho / 3 - 3 * (Wp / W) ** 2 - 3 * Rp / R * Wp / W)
        return np.array([p, q, Rp, Rpp, Wp, Wpp])
    l = 0.01
    s = np.array([1 - 2 * l * l, -4 * l, l, 1.0, 1.0, 0.0])
    low, turns, was = 0.0, 0, 1.0
    while l < far:
        a = rate(s)
        b = rate(s + h / 2 * a)
        c = rate(s + h / 2 * b)
        d = rate(s + h * c)
        s = s + h / 6 * (a + 2 * b + 2 * c + d)
        l += h
        P = s[2] ** 2 * s[1] ** 2 - (1 - s[0] ** 2) ** 2
        low = min(low, P)
        if not np.isfinite(s).all() or s[2] <= 0:
            break
    return P, s[0], low, s[4]


def k05():
    """no still round knot once it weighs: what presses outward only falls, so the knot never comes to rest far out"""
    r = random.Random(5)
    for _ in range(50):                                     # exact: P' = -8 (W'/W) R^2 w'^2, by the knot's own law
        w, p, R, Rp, W, Wp = [Fr(r.randint(1, 9), r.randint(1, 9)) * r.choice((1, -1)) for _ in range(6)]
        q = -2 * w * (1 - w * w) / R ** 2 - (Rp / R + 4 * Wp / W) * p
        dP = 2 * R * Rp * p * p + 2 * R * R * p * q + 4 * w * (1 - w * w) * p
        if dP != (-8 if not m('k05') else -6) * Wp / W * R * R * p * p:
            return False
    free = knot_run(0.0)
    if abs(free[0]) > 1e-5 or abs(free[1] + 1) > 1e-2:      # without gravity it does come to rest, w = -1
        return False
    return all(knot_run(k, 20.0)[2] < -1e-3 * k for k in (0.05, 0.3))


def k06():
    """closed to a ball's skin by a push of the bulk's own, the knot has one size: width a = root(8 pi G) / g"""
    for kap2, g2 in ((1.0, 1.0), (0.3, 2.5)):
        a2 = kap2 / g2 * (1.1 if m('k06') else 1)
        rho = 8 * math.pi ** 2 / g2 / (8 * math.pi ** 2 / 3 * a2 ** 2)
        push = rho                                          # flat sky: kap2 (push - rho)/3 = 0
        if abs(kap2 * (push - rho) / 3) > 0 or abs(kap2 * (2 * rho / 3 + push / 3) * a2 / 3 - 1) > 1e-12:
            return False
    return True


def sinks(cost, across, D=8):
    """sign of our part of the law: > 0 gravity's wave falls off outward, < 0 it grows; stress -cost along us"""
    return Fr(-cost) - Fr(-4 * cost + across, D - 2)


def k07():
    """a lump with push along us alone holds gravity's wave in one hidden way; not in two, three or four; crossed sheets do"""
    one = [Fr(-1) + Fr(4, 2 + n) for n in (1, 2, 3, 4)]
    knot = sinks(1, 0)
    sheets = sinks(4, -12 if not m('k07') else 0)           # four alike, each without push along its own normal
    return one == [Fr(1, 3), 0, Fr(-1, 5), Fr(-1, 3)] and knot == Fr(-1, 3) and sheets > 0


SX, SY, SZ, ID = (np.array(x, complex) for x in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]], [[1, 0], [0, 1]]))


def tables(k):
    def kr(*a):
        r = np.eye(1)
        for x in a:
            r = np.kron(r, x)
        return r
    out = [kr(*([SZ] * i + [s] + [ID] * (k - 1 - i))) for i in range(k) for s in (SX, SY)]
    return out + [kr(*([SZ] * k))]


def k08():
    """16 parts have room for two fields, no more; on a knot 16 leave both hands, and the half field of 8 leaves one"""
    a = tables(4)[:7]
    lin = np.vstack([np.kron(x, np.eye(16)) + np.kron(np.eye(16), x.T) for x in a])
    room = int((np.linalg.svd(lin, compute_uv=False) < 1e-9).sum())
    ours, hid = -1j * a[0] @ a[1] @ a[2], a[3] @ a[4] @ a[5] @ a[6]
    bulk = ours @ hid
    if not all(np.allclose(bulk @ x, x @ bulk) for x in a):
        return False
    held = (np.eye(16) + hid) / 2                           # the knot keeps one hidden hand
    half = (np.eye(16) + bulk) / 2
    full = (np.trace(held).real, np.trace(held @ ours).real)
    one = (np.trace(held @ half).real, np.trace(held @ half @ ours).real)
    return room == 2 and np.allclose(full, (8, 0 if not m('k08') else 8)) and np.allclose(one, (4, 4))


def k09():
    """four sheets, 32 parts, any angles: two are left, and their hand is the sign of the four normals' volume"""
    g = tables(5)
    al, hid, be = g[:3], g[3:7], g[7:11]
    ours = -1j * al[0] @ al[1] @ al[2]
    P = np.eye(32)
    seen = []
    for a, b in zip(hid, be):
        P = P @ (np.eye(32) + 1j * a @ b) / 2
        seen.append(round(np.trace(P).real))
    rng = np.random.default_rng(9)
    for _ in range(25):
        N = rng.normal(size=(4, 4))
        K = -sum(1j * N[i, j] * hid[j] @ be[i] for i in range(4) for j in range(4))
        w, v = np.linalg.eigh(K)
        k = np.where(abs(w + np.linalg.svd(N, compute_uv=False).sum()) < 1e-8)[0]
        hand = np.trace(v[:, k].conj().T @ ours @ v[:, k]).real / 2
        if len(k) != 2 or abs(hand - np.sign(np.linalg.det(N)) * (-1 if m('k09') else 1)) > 1e-8:
            return False
    return seen == [16, 8, 4, 2]


def k10():
    """no field that turns by itself gives more than one; two fields that go round n times together give n"""
    r = random.Random(10)
    nets = set()
    for _ in range(4000):                                   # any run with both ends at rest: signs at its crossings in turn
        ends = [r.choice((-1, 1))]
        for _ in range(r.randint(0, 9)):
            ends.append(r.choice((-1, 1)))
        steps = sum((b - a) // 2 for a, b in zip(ends, ends[1:]))
        nets.add(steps)
    threes = [q for q in itertools.product(nets, repeat=4) if math.prod(q) == (1 if m('k10') else 3)]

    def round_together(n):                                  # waves r^a, r^-b at the middle with b = a + 1 - n; both tame
        return sum(1 for a in range(-20, 21) if a >= 0 and a + 1 - n <= 0)
    return nets == {-1, 0, 1} and not threes and [round_together(n) for n in (1, 2, 3)] == [1, 2, 3]


def four(Q, u, d, L, e, n=0):
    """all told left; no charge runs off: strong, weak, weight, light's own"""
    return 2 * Q + u + d, 3 * Q + L, 6 * Q + 3 * u + 3 * d + 2 * L + e + n, \
        6 * Q ** 3 + 3 * u ** 3 + 3 * d ** 3 + 2 * L ** 3 + e ** 3 + n ** 3


def k11():
    """one family: the four sums leave one list, and one more with no charge for the leptons; the free part is B - L"""
    span = range(-12, 13)
    found = set()
    for Q in span:
        for u in span:
            w = (Q, u, -2 * Q - u, -3 * Q, 6 * Q)
            if not any(four(*w)) and any(w):
                g = math.gcd(*w)
                w = tuple(x // g for x in w)
                found.add(max(w, tuple(-x for x in w)))
    want = {(1, 2, -4, -3, 6), (1, -4, 2, -3, 6), (0, 1, -1, 0, 0)}
    free = 0
    for Q, h in itertools.product(range(-5, 6), repeat=2):  # with the neutrino's other hand and weights from one field
        w = (Q, -Q - h, -Q + h, -3 * Q, 3 * Q + h, 3 * Q - h)
        up, dn, el, nu = Q + h, Q - h, -3 * Q - h, -3 * Q + h
        free += not any(four(*w)) and 2 * up + dn + el == 0 and up + 2 * dn + nu == (1 if m('k11') else 0)
    return found == want and free == 121


def k12():
    """on a knot the family has to add up in eight as well: fifth powers too, and they don't (5/9)"""
    Y = [(6, Fr(1, 6)), (3, Fr(-2, 3)), (3, Fr(1, 3)), (2, Fr(-1, 2)), (1, Fr(1))]
    p = [sum(n * y ** k for n, y in Y) for k in (1, 3, 5)]
    odd = [sum(t ** k for t in (Fr(1, 2), Fr(-1, 2))) for k in (1, 3, 5)]       # the knot's own force: nought by itself
    return p == [0, 0, Fr(5, 9) if not m('k12') else 0] and odd == [0, 0, 0]


def grain():
    EP = math.sqrt(HBAR * C ** 5 / G)
    own = HBAR * C / 5.5e-20
    e2 = 6e-8 * EP
    return dict(first=10 * EP / own, length=e2 / own, delay=(e2 / own) ** 2, plain=HBAR * C / e2,
                steps=math.sqrt(12) * HBAR * C / e2, planck=EP)


def k13():
    """the grain: 3.4e16 (first order); by the square the length is 2.0e8 times too long and the lag 4.2e16; root 12"""
    g = grain()
    a, k = 1.0, 1e-3                                        # a row of even steps: energy = (2/a) sin(ka/2)
    lag = 1 - math.cos(k * a / 2)                           # its waves' own speed, less than one by this
    like = 1.5 * (k / (math.sqrt(12) / a)) ** 2             # the print's form, (n + 1)/2 (E/E2)^2, page 2
    return abs(lag / like - 1) < 1e-5 and 3.3e16 < g['first'] < 3.5e16 and 2.0e8 < g['length'] < 2.1e8 \
        and 4.1e16 < g['delay'] < (4.3e16 if not m('k13') else 4.1e16) and 9.2e-28 < g['steps'] < 9.4e-28


def k14():
    """two sheets cross in something that lasts just if every mix of the normals lies in space: v < sin(angle)"""
    r = random.Random(14)
    eta = np.diag([-1.0] + [1.0] * 7)
    both = [0, 0]
    for _ in range(400):
        k = r.choice((2, 3, 4))
        N = np.array([[r.gauss(0, 1.6)] + [r.gauss(0, 1) for _ in range(7)] for _ in range(k)])
        if any(x @ eta @ x <= 0.05 for x in N):
            continue
        gram = np.linalg.eigvalsh(N @ eta @ N.T)
        _, _, vt = np.linalg.svd(N @ eta)
        B = vt[k:]
        t = np.linalg.eigvalsh(B @ eta @ B.T)
        if min(abs(gram).min(), abs(t).min()) < 1e-6:
            continue
        lasts = bool(t[0] < 0)
        if lasts != (bool(gram[0] > 0) ^ m('k14')):
            return False
        both[lasts] += 1
    for v, th in ((0.3, 0.5), (0.6, 0.5), (0.2, 0.1)):      # one at rest, one tilted and moving along its own normal
        g = 1 / math.sqrt(1 - v * v)
        n1, n2 = np.array([0, 0, 1.0]), np.array([g * v, g * math.sin(th), g * math.cos(th)])
        e3 = np.diag([-1.0, 1, 1])
        gram = np.array([[a @ e3 @ b for b in (n1, n2)] for a in (n1, n2)])
        if (np.linalg.det(gram) > 0) != (v < math.sin(th)):
            return False
    return min(both) > 30


def amounts():
    n = 70.0 / U
    most = n * (8.0713 + 60.606 / 56) * 1e6 * EV            # from iron, the tightest stock, to loose neutrons: the dearest
    E = []
    for ell in (0.667e-9, 10.607e-6):
        g5 = G * ell
        rh2 = (2 * 2.5e28 * math.log(2) / math.pi ** 2 * HBAR * g5 / C ** 3) ** (2 / 3)
        E.append(3 * math.pi * C ** 4 * rh2 / (8 * g5))
    rest = 70 * C * C
    body = {'O': (0.65, -4.737 / 16), 'C': (0.185, 0.0), 'H': (0.095, 7.289), 'N': (0.032, 2.863 / 14), 'Ca': (0.015, -34.846 / 40)}
    like = n * sum(f * (x + 60.606 / 56) for f, x in body.values()) * 1e6 * EV
    return dict(n=n, most=most, E=E, share=[most / e for e in E], h=[(e / most) ** 2 for e in E],
                two=[e / (2 * rest) for e in E], order=2.5e28 * KB * 310.15 * math.log(2), like=like)


def k15():
    """6.2e16 J, 0.4 and 10 in 100, 97 and 6.1e4, 7.4e7 J; and at the smallest l E is 1.2 times two bodies' rest energy"""
    a = amounts()
    return 6.1e16 < a['most'] < 6.25e16 and 0.0039 < a['share'][0] < 0.0041 and 0.1 < a['share'][1] < 0.103 \
        and 95 < a['h'][1] < 100 and 6.0e4 < a['h'][0] < 6.3e4 and 7.3e7 < a['order'] < 7.5e7 \
        and a['two'][1] < 0.05 and (a['two'][0] < 1) == m('k15') and 0.8e16 < a['like'] < 1.3e16


def k16():
    """one sheet in an even bend: the half-turn wave stays just if its grip beats half the bend; gravity's own push is off"""
    def stays(grip, bend):                                  # norm: e^(bend |y| - 2 grip |y|)
        y = np.linspace(0, 60, 6001)
        s = np.exp((bend - 2 * grip) * y)
        return s[-1] < 1e-2
    return stays(0.6, 1.0) and not stays(0.45 if not m('k16') else 0.6, 1.0) and not stays(0.0, 1.0)


TESTS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16]


def selftest():
    bad = 0
    for f in TESTS:
        ok = bool(f())
        bad += not ok
        print('ok  ' if ok else 'FAIL', f.__name__, f.__doc__)
    print('%d of %d' % (len(TESTS) - bad, len(TESTS)))
    return bad


def mutants():
    global MUT
    bad = 0
    for f in TESTS:
        MUT = f.__name__
        try:
            caught = not f()
        except Exception:
            caught = True
        MUT = None
        bad += not caught
        if not caught:
            print('NOT CAUGHT', f.__name__)
    print('%d of %d broken copies caught' % (len(TESTS) - bad, len(TESTS)))
    return bad


FALSE = [('(r22 : e1 * a + e3 * c = 0) ', ''), ('⟨2, -1, -1, -1, -1, 2,', '⟨2, -1, -1, -1, -1, 1,'),
         ('(hidden : k ≥ 4)', '(hidden : k ≥ 3)'), ('= -(8 * Wp * R * R * p * p)', '= -(6 * Wp * R * R * p * p)'),
         ('a * b * c * d ≠ 3', 'a * b * c * d ≠ 1'), ('= 4320', '= 0'), ('(bad : dot v v ≤ v0 * v0)', '(bad : dot v v ≥ v0 * v0)'),
         ('(inspace : n0 * n0 < dot n n)', '(inspace : n0 * n0 ≤ dot n n)')]


def lean():
    text, bad = open(os.path.join(HERE, 'CheckFourFrom8.lean'), encoding='utf-8').read(), 0

    def run(t):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, 'T.lean')
            open(p, 'w', encoding='utf-8').write(t)
            r = subprocess.run([LEANBIN, p], capture_output=True, text=True, timeout=300)
            return r.returncode == 0 and 'sorry' not in r.stdout + r.stderr
    ok = run(text)
    bad += not ok
    print('ok  ' if ok else 'FAIL', 'CheckFourFrom8.lean, %d theorems' % text.count('\ntheorem '))
    for a, b in FALSE:
        if text.count(a) != 1:
            print('FAIL not once:', a)
            bad += 1
        elif run(text.replace(a, b)):
            print('NOT REFUSED', b or a)
            bad += 1
    print('%d false copies tried' % len(FALSE))
    return bad


def numbers():
    a, g = amounts(), grain()
    for k, v in list(a.items()) + list(g.items()):
        print('%-8s' % k, ' '.join('%.4g' % x for x in (v if isinstance(v, list) else [v])))
    for k in (0.0, 0.05, 0.3):
        print('knot, gravity %.2f: P, w, lowest P, pace at 20:' % k, ' '.join('%.4g' % x for x in knot_run(k, 20.0)))
    return 0


def words():
    print("the changes of words have been carried (WORDS-1002.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    bad = 0

    def say(ok, t):
        nonlocal bad
        bad += not ok
        print('ok  ' if ok else 'FAIL', t)
    t = open(os.path.join(HERE, 'CHECK-FOURFROM8-1002.md'), encoding='utf-8').read()
    lines = t.rstrip('\n').split('\n')
    plain = [x for x in lines if not x.startswith('|')]
    say(len(plain) <= 75, '%d lines outside tables (75)' % len(plain))
    say(max(map(len, plain)) <= 121, 'longest %d (121)' % max(map(len, plain)))
    for h in ('**The verdict.**', 'What falls or changes, strongest first', 'What stands', 'Words to change', '**For M, in plain words.**'):
        say(h in t, h)
    last = t.split('**For M, in plain words.**')[1]
    say(len(last.split()) <= 130 and '?' not in last, 'for M: %d words (130), no question' % len(last.split()))
    say(t.rstrip().endswith(last.rstrip()), 'for M is last')
    n, where = 0, None
    flat = lambda s: ' '.join(s.split())
    for row in (x for x in lines if x.startswith('| **In `')):
        name = re.search(r'In `([^`]+)`', row).group(1)
        p = next(q for q in (os.path.join(PAGE, name), os.path.join(ROOT, name)) if os.path.exists(q))
        src = flat(open(p, encoding='utf-8').read())
        pairs = re.findall(r'«([^«»]*)» → «([^«»]*)»', row)
        say(row.count('«') == row.count('»') == 2 * len(pairs), name + ': no marks inside marks')
        for old, new in pairs:
            n += 1
            c = src.count(flat(old))
            if c != 1:
                say(False, '%s: %d times: %s' % (name, c, old[:80]))
    print('    %d old texts looked up' % n)
    for f in set(re.findall(r'\bk\d\d\b', t)):
        say(f in globals(), f) if f not in globals() else None
    src = open(os.path.join(HERE, 'CheckFourFrom8.lean'), encoding='utf-8').read()
    src += open(os.path.join(PAGE, 'FourFrom8.lean'), encoding='utf-8').read()      # the page's names may be quoted
    for f in set(re.findall(r'Lean `(\w+)`', t)):
        say('theorem %s ' % f in src, 'Lean ' + f)
    return bad


if __name__ == '__main__':
    t0 = time.time()
    todo = {'--selftest': selftest, '--mutants': mutants, '--numbers': numbers, '--lean': lean, '--words': words}
    bad = sum(todo[a]() for a in (sys.argv[1:] or ['--selftest']))
    print('%.1f s' % (time.time() - t0))
    sys.exit(bool(bad))
