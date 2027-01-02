#!/usr/bin/env python3.11
"""check_curve_1059.py: second reader of FOURREAD-1059 (R) and CURVECUTS-1059 (T). Own code, by other roads than theirs.
--selftest runs c01 to c17; --mutants runs the same with a slip in each, which must fail; both under a minute.
c16 and c17 feed the mended machine (fourread_1059.py, beside it) with tables out of this program: MADE UP, nobody has measured them.
Words: curve = extra pull on our plane at each distance, a part of Newton's; u = 1/pace by light's count, 1 on our plane;
room = sum of pace^(ways+2) over the hidden ways; lawful = u bends up everywhere (nothing weighs below nought)."""
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_k, "1")
import math, sys, time
from fractions import Fraction as Fr
import numpy as np
from mpmath import mp, mpf, factorial
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import minimize, minimize_scalar
from scipy.special import jv, kve, yv

mp.dps = 40
PI, SLIP = math.pi, None
HERE = os.path.dirname(os.path.abspath(__file__))


def V(name, good, bad):
    return bad if SLIP == name else good


CHECKS = []


def check(f):
    CHECKS.append(f)
    return f


# ---------------------------------------------------------------- 1. twins
def pmul(a, b):
    o = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            o[i + j] += x * y
    return o


@check
def c01():
    "two ways that add: the curve's early sums multiply, so a factor can change ways. Exact pair in fractions: same curve, other fields"
    A, B, C, D = [1, 1], [2, 0, 0, 1], [1, 1, 1], [3, 0, 0, 0, V("c01", 1, 2)]
    D2 = [3, 0, 0, 0, 1]
    one, two = (pmul(A, B), pmul(C, D)), (pmul(A, C), pmul(B, D2))
    unlike = sorted(map(tuple, one)) != sorted(map(tuple, two))
    return pmul(*one) == pmul(*two) and unlike and min(min(x) for x in one + two) >= 0


N = 46


def mul(a, b):
    return [sum(a[i] * b[k - i] for i in range(k + 1)) for k in range(N)]


def inv(a):
    r = [1 / a[0]]
    for k in range(1, N):
        r.append(-sum(a[i] * r[k - i] for i in range(1, k + 1)) / a[0])
    return r


def power(a, p):
    r = [mpf(1)]
    for k in range(1, N):
        r.append(sum((p * i - (k - i)) * a[i] * r[k - i] for i in range(1, k + 1)) / k)
    return r


def ex(c):
    return [mpf(c) ** k / factorial(k) for k in range(N)]


def osc(w):
    "round hold w^2 s^2 - w: (4 pi t)^(1/2) x its early-time sum at our spot"
    return mul(power([mpf(2 * w) ** k / factorial(k + 1) if k % 2 == 0 else mpf(0) for k in range(N)], mpf(-1) / 2), ex(w))


def back(a, ways, S, n):
    "my inverse (Gelfand and Levitan's equation, kernel from the early-time series): -> depth, hold, weightless wave"
    h = S / n
    s = np.arange(n + 1) * h
    c = [2 * a[j] / (factorial(j - 1) * mpf(4) ** j) if ways == 1 else -a[j] / ((j - mpf(1) / 2) * factorial(j - 1) * mpf(4) ** j) for j in range(1, N)]
    C = np.array([float(sum(q * mpf(x) ** (2 * j + 1) for j, q in enumerate(c))) for x in np.arange(2 * n + 1) * h])
    I, J = np.meshgrid(np.arange(n + 1), np.arange(n + 1), indexing='ij')
    F = .5 * (C[I + J] + C[abs(I - J)]) if ways == 1 else .5 * (C[abs(I - J)] - C[I + J])
    phi = np.ones(n + 1) if ways == 1 else s.copy()
    K, g = np.zeros(n + 1), phi.copy()
    K[0] = -F[0, 0]
    for k in range(1, n + 1):
        w = np.full(k + 1, h)
        w[0] = w[-1] = h / 2
        x = np.linalg.solve(np.eye(k + 1) + F[:k + 1, :k + 1] * w, -F[:k + 1, k])
        K[k], g[k] = x[k], phi[k] + np.sum(w * x * phi[:k + 1])
    if ways == 3:
        g = np.r_[1., g[1:] / s[1:]]
    return s, 2 * np.gradient(K, h), g


@check
def c02():
    "two ALIKE crossing holds and two UNLIKE ones have one curve; both pairs lawful (-ln of each weightless wave bends up)"
    e = mpf(V("c02", .25, 2.5))
    p = [e * x / (1 + e) for x in ex(-4)]
    p[0] += 1 / (1 + e)
    ok, at1 = True, []
    for q in (p, inv(p)):
        s, v, g = back(mul(osc(1), q), 1, 2.2, 110)
        if g.min() <= 0:
            return False
        ok &= (-np.gradient(np.gradient(np.log(g), s[1]), s[1])[3:-3]).min() > 0
        at1.append(np.interp(1, s, v))
    # the curve itself: levels 4n with weights; alike pair against unlike pair
    w = [1.]
    for n in range(1, 400):
        w.append(w[-1] * (2 * n - 1) / (2 * n))
    w, f = np.array(w), float(e)
    a = (w + f * np.r_[0, w[:-1]]) / (1 + f)
    b = np.zeros(400)
    for n in range(400):
        b[n] = w[n] * (1 + f) - (f * b[n - 1] if n else 0)
    same = np.abs(np.convolve(a, b)[:400] - np.convolve(w, w)[:400]).max() < 1e-9 and a.min() > 0 and b.min() > 0
    return bool(ok and same and at1[0] < -.7 and at1[1] > 1.1)


@check
def c03():
    "three ways: the round hold with the same curve is there (solved back and forth), but for one wide and two narrow ways it is NOT lawful"
    out = {}
    for w in ((1, 2, 3), (1, 4, 4)):
        o, S = mul(mul(osc(w[0]), osc(w[1])), osc(w[2])), 3.6 / math.sqrt(max(w))
        s, v, g = back(o, 3, S, 170)
        h = s[1]
        M = 2500
        x = (np.arange(M - 1) + 1) * S / M
        vv = np.interp(x, s[2:], v[2:])
        E, U = eigh_tridiagonal(2 * (M / S) ** 2 + vv, -np.ones(M - 2) * (M / S) ** 2, select='i', select_range=(0, 50))
        t = .16 / max(w)
        K = np.sum((U[0] * M / S) ** 2 * M / S * np.exp(-E * t)) / (4 * PI)
        want = math.prod(math.sqrt(y / (2 * PI * math.sinh(2 * y * t))) * math.exp(y * t) for y in w)
        u = g ** (-V("c03", .4, -.4))
        out[w] = (abs(K / want - 1) < 2e-3, np.gradient(np.gradient(u, h), h)[4:-4].min())
    return all(o[0] for o in out.values()) and out[1, 2, 3][1] > .5 and out[1, 4, 4][1] < -.9


@check
def c04():
    "why: a heap of n ways that shows one way's 1/r must thin out like rho^(n-1) x pace^(n+2) = even, so u ~ rho^((n-1)/(n+2)): bends DOWN"
    ok = True
    for n in (2, 3, 4):
        p = Fr(n - 1, n + V("c04", 2, -3))
        ok &= 0 < p < 1 and p * (p - 1) < 0
    return ok


# ---------------------------------------------------------------- 2. the two rules
def waves(a, i, R=1.):
    "room as the measuring rod y in (0, R), what lets through a = (pace^3)^2, our plane at point i: weights, strengths (weightless wave off)"
    n = len(a)
    h = R / n
    d = np.zeros(n + 1)
    d[:-1] += a
    d[1:] += a
    m = np.full(n + 1, h)
    m[0] = m[-1] = h / 2
    E, U = eigh_tridiagonal(d / h / m, -a / h / np.sqrt(m[:-1] * m[1:]))
    return np.sqrt(np.maximum(E, 0))[1:], R * U[i, 1:] ** 2 / m[i]


def pull(a, i, r):
    m, y = waves(a, i)
    return (y * np.exp(-np.outer(r, m))).sum(1)


@check
def c05():
    "rule B, like sides: 120 shapes drawn by lot, never under the plain box (the proof is on the page)"
    rng, r, n, worst = np.random.default_rng(7), np.geomspace(.1, 2, 9), 200, 9
    box = pull(np.ones(n), n // 2, r)
    for _ in range(120):
        half = np.repeat(rng.uniform(.05, V("c05", 1, 3), 5) ** 2, n // 10)
        a = np.r_[half[::-1], half]
        worst = min(worst, (pull(a, n // 2, r) / box).min())
    return worst > .999


@check
def c06():
    "rule B, unlike sides: for the sum over distances with weight sin(kr)/k it holds (own proof); 1,500 pairs; point by point only searched"
    rng, ok, r = np.random.default_rng(8), True, np.array([.1, .3, 1.])
    th = lambda k, a, L: k * math.tanh(k * L / math.sqrt(a)) * math.sqrt(a)
    for _ in range(1500):
        k, x, a, b = rng.uniform(.1, 20), rng.uniform(.05, .95), *rng.uniform(.01, V("c06", 1, 4), 2)
        ok &= th(k, a, x) + th(k, b, 1 - x) <= 2 * k * math.tanh(k / 2) * (1 + 1e-12)
    n, box = 160, pull(np.ones(160), 80, r)
    for _ in range(150):
        i = int(rng.integers(20, 81))
        ok &= (pull(np.repeat(rng.uniform(.1, 1, 8) ** 2, n // 8), i, r) / box).min() > .999
    return bool(ok)


@check
def c07():
    "the room's number: a flat ring of print's 30 um (READ) is 0.188 mm round; its first wave is 8/3 strong; box sum = coth(pi r/N) - 1"
    N_, r = 2 * PI * 30e-6, 50e-6
    s = 8 / 3 * sum(math.exp(-2 * PI * j * r / N_) for j in range(1, 200))
    return abs(s / (4 / 3 * (1 / math.tanh(V("c07", PI, 2) * r / N_) - 1)) - 1) < 1e-9 and abs(N_ * 1e3 - .188) < 1e-3


@check
def c08():
    "rule A: exact for one read-out; a print's curve made of 40 read-outs lets many waves together reach 1.2 to 1.6 times the rule"
    T, d, q = 50e-6, np.geomspace(52e-6, 3e-3, 40), np.geomspace(1e-5, 1e-2, 50)
    got = []
    for rows in (slice(0, 1), slice(None)):
        for noise in (np.ones(40), d[-1] / d):
            v = (q[:, None] ** 2 * (1 - np.exp(-T / q[:, None])) ** 2 * np.exp(-d / q[:, None]) / noise)[:, rows]
            u = v / np.linalg.norm(v, axis=1)[:, None]
            g = u @ u.T
            f = lambda z: math.sqrt(max((z ** 2) @ g @ (z ** 2), 0)) / (z ** 2).sum()
            got.append(1 / minimize(f, np.random.default_rng(1).uniform(size=50), method='L-BFGS-B').fun)
    return abs(got[0] - 1) < 1e-3 and abs(got[1] - 1) < 1e-3 and V("c08", 1.1, 1.7) < min(got[2:]) and max(got[2:]) < 1.7


# ---------------------------------------------------------------- 3. how many numbers; the thin turn
@check
def c09():
    "numbers a curve tells: (2/pi^2) ln(1/noise) an e-fold, by counting the transform's own gains; two to five more at the ends"
    def count(X, eps, n=420):
        x, M = (np.arange(n) + .5) / n * X, X + 24
        y = (np.arange(2 * n) + .5) / (2 * n) * M - X - 12
        K = np.exp(-np.exp(x[:, None] + y) + .5 * (x[:, None] + y))
        g = np.linalg.svd(K, compute_uv=False)
        return np.interp(-math.log(eps), -np.log(np.maximum(g / g[0], 1e-300)), np.arange(1, n + 1))
    X1, X2, ok = 2.3, 9.2, True
    for eps in (1e-2, 1e-4):
        rate = 2 / PI ** V("c09", 2, 1) * math.log(1 / eps)
        ok &= abs((count(X2, eps) - count(X1, eps)) / (X2 - X1) / rate - 1) < .1 and 1 < count(X2, eps) - X2 * rate < 6
    return ok


def lc(x):
    x = np.abs(x)
    return x + np.log1p(np.exp(-2 * x)) - math.log(2)


def strengths(u, far, m, X, n):
    "even wave stepped out from our plane, Bessel's waves beyond X, where u = a + s/far: strength for each unit of weight, and the room"
    h, g, f, m2 = X / n, np.ones_like(m), np.zeros_like(m), m * m
    W = u(np.arange(2 * n + 1) * h / 2)
    room = 2 * (h / 6 * (W[:-2:2] ** -3 + 4 * W[1:-1:2] ** -3 + W[2::2] ** -3)).sum() + far / W[-1] ** 2
    for i in range(n):
        a, b, c = W[2 * i] ** 3, W[2 * i + 1] ** 3, W[2 * i + 2] ** 3
        k1, l1 = a * f, -m2 * g / a
        k2, l2 = b * (f + h / 2 * l1), -m2 * (g + h / 2 * k1) / b
        k3, l3 = b * (f + h / 2 * l2), -m2 * (g + h / 2 * k2) / b
        k4, l4 = c * (f + h * l3), -m2 * (g + h * k3) / c
        g, f = g + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4), f + h / 6 * (l1 + 2 * l2 + 2 * l3 + l4)
    z = W[-1] * far
    x, p, q = m * z, g / z ** 2, f * W[-1] ** 3 / (m * z ** 2)
    J1, Y1, J2, Y2 = jv(1, x), yv(1, x), jv(2, x), yv(2, x)
    D = J2 * Y1 - J1 * Y2
    return room * m / (2 * far ** 3 * (((p * Y1 - q * Y2) / D) ** 2 + ((J2 * q - J1 * p) / D) ** 2)), room


MM = np.geomspace(1e-5, 45, 2600)
added = lambda y, r: np.array([np.trapezoid(y * MM * np.exp(-MM * x), np.log(MM)) for x in np.atleast_1d(r)])


@check
def c10():
    "a thin turn seen from r = l on, l fitted anew: what's left goes as (width/l)^3, 0.3 to 0.5 of it; T's cube stands (my own first sum had a square)"
    r = np.geomspace(1, 30, 30)
    thin, _ = strengths(lambda s: 1 + s, 1., MM, 1e-4, 4)
    left = []
    for t in (.1, .05, .025):
        y, _ = strengths(lambda s: 1 + t * lc(s / t), 1., MM, 18 * t, 3000)
        e = added(y, r)
        f = lambda a: np.abs(e - added(thin, r * math.exp(-a))).max()
        left.append(4 / 3 * minimize_scalar(f, bounds=(-.1, 0), method='bounded', options=dict(xatol=1e-9)).fun / t ** V("c10", 3, 2))
    return .25 < left[0] < left[1] < left[2] < .5 and left[2] / left[1] < 1.2


@check
def c11():
    "why no square: a bit of room missing right at our plane is the same, at first go, as another l and a touch at r = 0: left over goes as its square"
    r = np.geomspace(1, 30, 30)
    def E(rc):
        H1, H2 = jv(1, MM) + 1j * yv(1, MM), jv(2, MM) + 1j * yv(2, MM)
        G = 1 / (-2 * MM * H1 / H2 - rc * MM ** 2)
        return lambda x: (1 + rc) * added(np.abs(G.imag) * 2 * MM / PI, x)
    e0, left = E(0.), []
    for rc in (-.02, -.01):
        e = E(rc)(r)
        left.append(minimize_scalar(lambda a: np.abs(e - e0(r * math.exp(-a))).max(), bounds=(-.02, .02), method='bounded', options=dict(xatol=1e-10)).fun)
    return 3.3 < left[0] / left[1] < V("c11", 5, 3.4) and left[1] < 1e-2 * abs(E(-.01)(1.) - e0(1.))[0] * 2


@check
def c12():
    "at r = width the hill's part is some tenths of width/l of the extra pull: 1e-10 at 0.667 nm, 1e-14 at 10.607 um for 1e-19 m; at r = l some 1e-30"
    k = np.geomspace(1e-5, 2400, 1500)
    t, far = .025, 1.
    def mu(k, t):
        X = 18 * t
        z = 1 + X - t * math.log(2) if t else 1.
        q = k * kve(1, k * z) / kve(2, k * z)
        if not t:
            return q
        n = 5000
        h, s = X / n, X
        m0 = lambda s: 1.5 * math.tanh(s / t) / (1 + t * float(lc(s / t)))
        f = lambda q, s: -2 * m0(s) * q - q * q + k * k
        for _ in range(n):
            a = f(q, s)
            b = f(q + h / 2 * a, s - h / 2)
            c = f(q + h / 2 * b, s - h / 2)
            d = f(q + h * c, s - h)
            q = q + h / 6 * (a + 2 * b + 2 * c + d)
            s -= h
        return q
    room = 2 * (np.trapezoid((1 + t * lc(np.linspace(0, 1, 40001) / t)) ** -3, dx=1 / 40000) + 1 / (2 * (1 + t * float(lc(1 / t))) ** 2))
    def K(t, R, r):
        g = k * (1 / (2 * mu(k, t)) - 1 / (2 * k)) - 1 / (R * k * (1 + k * k))
        kk = np.linspace(k[0], k[-1], 400000)
        y = np.interp(np.log(kk), np.log(k), g) * np.sin(kk * r) * np.where(kk > 1200, np.cos((kk / 2400 - .5) * PI) ** 2, 1)
        return 1 / (PI * r) + (1 - math.exp(-r)) / R + 2 / PI * np.trapezoid(y, kk)
    a, b = K(0, 1., t) - 1, room * K(t, room, t) - 1
    part = (b / a - 1) / t
    w = V("c12", 1e-19, 1e-16)
    return .1 < part < .4 and .69 * w / .667e-9 < 1.1e-10 and .69 * w / 10.607e-6 < 1e-14 and .5 * (w / .667e-9) ** 3 < 2e-30


# ---------------------------------------------------------------- 4. many ways
@check
def c13():
    "close up, n ways: room x flat law = l/(pi r), l^2/(3 pi r^2), l^3/(3 pi^2 r^3), l^4/(10 pi^2 r^4); and the lengths from the prints' own words"
    G, f = math.gamma, math.factorial
    room = lambda n: 2. ** n / f(n + V("c13", 1, 2))
    flat = lambda n: G((n + 1) / 2) / PI ** ((n + 1) / 2)
    ok = all(abs(room(n) * flat(n) * x - 1) < 1e-12 for n, x in ((1, PI), (2, 3 * PI), (3, 3 * PI ** 2), (4, 10 * PI ** 2)))
    hc, Mp = 1.973269804e-16, 2.435323e18
    ell = lambda n, N_: (N_ * f(n + 1)) ** (1 / n) / 2
    lhc = lambda n, M: ell(n, (2 * PI * hc) ** n * Mp ** 2 / (M * 1e3) ** (n + 2))
    star = ell(2, (2 * PI * hc * 1e9 / .6) ** 2)
    lo, hi = (ell(2, (2 * PI * x) ** 2) for x in (1.2e-7, 8.0e-7))
    return ok and abs(star - 2.53e-6) < 2e-8 and abs(lhc(3, 8.5) - .914e-9) < 3e-12 and abs(lhc(4, 7.1) - 5.35e-12) < 3e-14 and lo < 1e-6 < 6e-6 < hi


@check
def c14():
    "slopes: a bit of way j's hold counts 1 in way i's slope curve, 2m + 1 in its own; so each step fixes four, but the first step only their sum"
    ok = True
    for m in range(0, 5):
        mom = lambda q: Fr(math.factorial(2 * q), 2 ** q * math.factorial(q))               # even moments of a Gaussian
        own, other = mom(m + 1) / mom(m), mom(1)
        ok &= own == (2 * m + 1) * other
        M = np.full((4, 4), 1.) + (V("c14", float(own), 1.) - 1) * np.eye(4)
        ok &= (np.linalg.matrix_rank(M) == (1 if m == 0 else 4))
    return ok


@check
def c15():
    """a closed flat ring is the edge of lawful hills: u = 1, then u rises ever steeper. In rods of room that changes only the last 1/(2 x steepness);
    there pace^6 = (share left)^3. Its curve goes to the ring's, so no curve at honest errors can refuse a steep end and keep the ring apart"""
    n, r, off = 400, np.array([.05, .15, .4]), []
    ring = 2 / np.expm1(2 * PI * r)
    for last in (80, 20, V("c15", 5, 80)):
        half = np.r_[np.ones(n - last), ((np.arange(last, 0, -1) - .5) / last) ** 3]
        off.append(np.abs(pull(np.r_[half[::-1], half], n, r) / ring - 1).max())
    return off[0] > off[1] > off[2] and off[2] < .05 < off[0]


# ---------------------------------------------------------------- 5. the machine, with tables it has never seen (made up here)
def machine():
    sys.path[:0] = [HERE, os.path.join(HERE, "..", "mended", "R", "lemmas")]                    # beside this file once seated
    import fourread_1059 as F
    return F


def noisy(E, nz, seed):
    return E + nz * np.abs(E) * np.random.default_rng(seed).normal(size=len(E)), nz * np.abs(E)


@check
def c16():
    "one true hill, by my own generator, noise 1 in 100: read, each told depth within 3 of its errors"
    F, r, t = machine(), np.geomspace(1, 200, 30), 12.
    global MM
    keep, MM = MM, np.geomspace(1e-6, 40, 1500)
    y, _ = strengths(lambda s: 1 + t / 10 * lc(s / t), 10., MM, 18 * t, 24000)
    E = 4 / 3 * added(y, r)
    MM = keep
    o = F.read_one(r, *noisy(E, .01, 11))
    if o['says'] != 'hill':
        return False
    k = o['told']
    s = o['at'][k]
    true = -6 * (np.tanh(s / t) / 10) ** 2 + 1.5 * (1 + t / 10 * lc(s / t)) / np.cosh(s / t) ** 2 / (10 * t)
    return bool(k.sum() >= 6 and (np.abs(o['V'][k] * V("c16", 1, 1.3) - true) < 3 * o['err'][1][k]).all())


@check
def c17():
    "two fakes and a flat one: a crossing of two ways, one light wave, nothing at all: 'no such hill', 'no such hill', 'only a top'"
    F, r, q = machine(), np.geomspace(1, 200, 20), np.geomspace(1e-4, 60, 500)
    y, _ = strengths(lambda s: 1 + s / 10, 10., q, 1e-3, 4)
    a = y * q * math.log(q[1] / q[0])
    M = np.hypot(q[:, None], q[None])
    two = 1.5 * np.array([2 * np.sum(a * np.exp(-q * x)) + np.sum(np.outer(a, a) * np.exp(-M * x)) for x in r])
    F.fit, slow = (lambda *p, **k: slow(*p, **{**k, 'dx': .45})), F.fit                       # a coarser net here, for time
    try:
        s = [F.read_one(r, *noisy(two, .01, 12))['says'], F.read_one(r, *noisy(np.exp(-r / 10) + 1e-12, .01, 13))['says']]
    finally:
        F.fit = slow
    flat = F.read_one(r, V("c17", 0, 1.) / r + .01 * np.random.default_rng(14).normal(size=20), np.full(20, .01))['says']
    return s == ['no such hill fits'] * 2 and flat == 'only a top'


def main(a):
    global SLIP
    todo = [f for f in CHECKS if f.__name__ in a] or CHECKS
    bad, t00 = 0, time.time()
    for f in todo:
        t0 = time.time()
        if "--mutants" in a:
            SLIP = f.__name__
            try:
                ok = not f()
            except Exception:
                ok = True
            SLIP = None
            print("caught" if ok else "MISSED", f.__name__, "%.1f s" % (time.time() - t0), flush=True)
        else:
            ok = bool(f())
            print("ok  " if ok else "FAIL", f.__name__, f.__doc__, "(%.1f s)" % (time.time() - t0), flush=True)
        bad += not ok
    print("%d of %d, %.0f s" % (len(todo) - bad, len(todo), time.time() - t00))
    return bad


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
