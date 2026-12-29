"""check_next_948.py -- second reader's own sums on NEXT36-947, POP-948, HOLES-948 and STEP-943 (items 943, 947, 948).
Own code; nothing taken from the four scripts.  --selftest, --mutants (every broken copy must be caught), --words
(the page's numbers and
the quotes of its change rows).  Read in: gw948.tsv (HOLES' list of 348 merged pairs, printed tables).  Public file
used, numbers copied in:
zenodo 21454847 (per-event bounds of the 2026 tests of gravity), 20275769, 20348005 (loudness)."""
import csv, itertools, math, os, re, sys, time
import numpy as np
from scipy.integrate import cumulative_trapezoid, quad
from scipy.optimize import brentq
from scipy.special import iv, kv
from scipy.stats import chi2
HERE = os.path.dirname(os.path.abspath(__file__)); D68 = os.path.join(HERE, '..') + '/'
G, C, HB, SUN, MPC = 6.674e-11, 2.998e8, 1.0546e-34, 1.989e30, 3.0857e22
HC = 1.97327e-16                                     # GeV m
ELL = (6.67e-10, 1.0607e-5); LP = 1.616e-35; TSUN = G * SUN / C**3
SHARE = 0.107 / 7.45                                 # heat of all others together over ours, 95 in 100 (record)
near = lambda a, b, t: abs(a - b) <= t * abs(b)

# ------------------------------------------------------------------------------------------------ the shape: Om = 1 +
# |w|/l + sum |z|/a
def grid(s, p, n=4, K=7, times=False):
    """sum of Om^-p over an even grid (steps of s reaches told on the axes), us left out; times: the four ways
    multiplied, as POP had it"""
    e = [math.exp(k * s) - 1 for k in range(K + 1)]; tot = 0; ring = [0] * (n + 1)
    for ks in itertools.combinations_with_replacement(range(K + 1), n):
        m = math.factorial(n)
        for k in set(ks): m //= math.factorial(ks.count(k))
        m *= 2 ** sum(k > 0 for k in ks)
        Om = math.exp(s * sum(ks)) if times else 1 + sum(e[k] for k in ks)
        tot += m * Om ** -p
        if max(ks) == 1: ring[sum(ks)] += m * Om ** -p
    return tot - 1, ring
def k01(bad=0):
    f = lambda s: grid(s, 4, times=bool(bad))[0] - SHARE
    s = brentq(f, 1, 3); tot, ring = grid(s, 4); wrong = brentq(lambda s: grid(s, 4, times=True)[0] - SHARE, 1, 3)
    return near(s, 1.664, .002) and near(ring[1] / tot, .72, .01) and near(sum(ring) / tot, .99, .01) and near(wrong,
        1.582, .002), \
        dict(step=s, R=math.exp(-2 * s), eight=ring[1] / tot, eighty=sum(ring) / tot, over=grid(wrong, 4)[0] / SHARE,
            wrong=wrong,
             kinds=107 * grid(s, 2, K=9)[0], full=5.36 / tot, one=math.log(1 + 1 / SHARE) / 4,
                 both=math.log(1 + 2 / SHARE) / 4)
def places(s, top=316.23, times=False):
    K = int(math.log(top) / s) + 1; n = 0
    for q in itertools.product(range(K + 1), repeat=3):
        Om = math.exp(s * sum(q)) if times else 1 + sum(math.exp(k * s) - 1 for k in q)
        if Om <= top: n += math.prod(2 if k else 1 for k in q)
    return n - 1
def k02(bad=0):
    v = {s: places(s, times=bool(bad)) for s in (.2916, .5831, .8, 1.6)}
    return near(v[.5831], 6518, .01) and near(v[.2916], 53382,
        .01) and v[1.6] == 334 and v[.8] == 2650 and places(.5831, times=True) == 1158, \
        dict(v=v, theirs=(places(.5831, times=True), places(.2916, times=True)))
EPS = 1e-4; N4 = np.array([EPS, 1, 1, 1.]); K4 = math.sqrt(N4 @ N4)
def throw(rng, n):
    v = rng.normal(size=(n, 4)); return v * (K4 / np.linalg.norm(v, axis=1))[:, None], rng.random(n)
def slots(v, h):
    """which of the 80 places round us that share a room with ours a crowd of new rooms makes"""
    from scipy.spatial import HalfspaceIntersection
    got = set(); B = 1e7
    for s in itertools.product((1, -1), repeat=4):
        d = v * s - N4
        X = HalfspaceIntersection(np.vstack([np.c_[d, -h], np.c_[-np.eye(4), np.zeros(4)], np.c_[np.eye(4),
            -B * np.ones(4)]]), np.full(4, min(1e-3, .02 * h.min()))).intersections
        for x in X:
            if np.all(np.isfinite(x)) and x.max() < .9 * B:
                g = tuple(int(q > 1e-9) * t for q, t in zip(x, s))
                if any(g): got.add(g)
    return got
def k03(bad=0):
    rng = np.random.default_rng(948); v, _ = throw(rng, 200000)
    ways = np.bincount((np.abs(v) > N4 * (0 if bad else 1)).sum(1), minlength=5) / len(v)
    fill = {}
    for n, T in ((1, 30), (5, 40), (100, 6)):
        c = np.zeros(5); m = 0
        for _ in range(T):
            got = slots(*throw(rng, n)); m += len(got)
            for g in got: c[sum(map(abs, g))] += 1
        fill[n] = (m / T, c[1:] / T / [8, 24, 32, 16])
    return ways[4] == 0 and near(ways[1], .197, .03) and near(ways[2], .682,
        .01) and fill[1][1][3] == 0 and fill[5][0] > 12 and fill[100][0] > 75 and fill[100][1][3] > .9, dict(
            ways=ways, fill=fill)
def slant(v, h):
    d = v[:, :2] - N4[:2]; axis = (d > 0).any(0).all(); n = len(h)
    for k in range(n):
        for l in range(k):
            D = d[k, 0] * d[l, 1] - d[k, 1] * d[l, 0]; x = (h[k] * d[l, 1] - h[l] * d[k, 1]) / D; y = (d[k,
                0] * h[l] - d[l, 0] * h[k]) / D
            if x > 1e-12 and y > 1e-12 and np.all(d @ np.array([x, y]) <= h + 1e-9 * (1 + abs(h))): return axis, True
    return axis, False
def k04(bad=0):
    """the closure as a guide: a place on the slant (depth and wall 1), asked for if both axes hold one; is it there,
    asked and unasked"""
    rng = np.random.default_rng(4); out = {}
    for n, T in ((2, 2500), (5, 1500), (20, 250)):
        a = [0, 0]; b = [0, 0]
        for _ in range(T):
            ax, ok = slant(*throw(rng, n))
            if bad: ok = True
            q = a if ax else b; q[0] += ok; q[1] += 1
        out[n] = (a[0] / a[1], b[0] / max(1, b[1]))
    return near(out[2][0], .3, .15) and near(out[5][0], .65,
        .1) and .25 < out[5][1] < .45 and out[20][0] > .85 and out[2][1] < .12, out
def k05(bad=0):
    n = [(2, -1, 2, 2), (2, 1, 2, 2), (2, 2, -1, 2), (2, 2, 2, -1)]; h = (3, 1, 3, 3 + bad); x = (4, 1, 1,
        1); us = [(4, s) for s in itertools.product((1, -1), (2, -2), (2, -2), (2, -2))]
    val = lambda c, q: c + sum(a * b for a, b in zip(q, x))
    return all(val(c, q) == 14 for c, q in zip(h,
        n)) and max(val(*u) for u in us) == 14 and all(sum(a * a for a in q) == 13 for q in n) and max(h) < 4, None
def k06(bad=0):
    """lean of a next wall, one constant; and a rounded top of slopes always bends up (its bend is a spread, never
    below nought)"""
    rng = np.random.default_rng(6); v = rng.normal(size=(300000, 3)); v *= (math.sqrt(3) / np.linalg.norm(v,
        axis=1))[:, None]; v = v[v[:, 0] > 1]
    d = v - 1; t = np.degrees(np.arccos(d[:, 0] / np.linalg.norm(d, axis=1)))
    rooms = np.array([[a * .1, b, c, e] for a in (1, -1) for b in (1, -1) for c in (1, -1) for e in (1,
        -1)] + [[a * .1, 1.2, b * .883, c * .883] for a in (1, -1) for b in (1, -1) for c in (1, -1)])
    H = np.r_[np.ones(16), np.full(8, .7)]; low = 9
    for _ in range(300):
        x = rng.uniform(-3, 3, 4); q = (H + rooms @ x) / .3; p = np.exp(q - q.max()); p /= p.sum(); X = rooms - p @ rooms
        low = min(low, np.linalg.eigvalsh((X * p[:, None]).T @ X)[0])
    alike = math.degrees(math.atan(math.sqrt(2) / (math.sqrt(3) - 1))); least = math.degrees(math.asin(1
        / math.sqrt(3 if not bad else 2)))
    return near(least, 35.264, 1e-4) and t.min() > least and t.max() > 88 and near(alike, 62.6,
        .001) and low > -1e-12, dict(least=least, alike=alike, most=t.max(), low=low)
def k07(bad=0):
    """gravity at 50 micrometres, largest l: alone, and with a plane at R = 0.12 that bends the depth twice as hard;
    the Moon's bound on its drift"""
    D0 = lambda p: p * kv(1, p) / kv(2, p)
    def D1(p, z, sl):
        u = z / sl; k = kv(1, p * u) / kv(2, p * u); c = (kv(1, p * z) - k * kv(2, p * z)) / (iv(1, p * z) + k * iv(2,
            p * z))
        return p * (kv(1, p) - c * iv(1, p)) / (kv(2, p) + c * iv(2, p))
    def extra(g, r):
        z = (g(1e-5) * 1e-10).real; f = lambda m: 2 * m / math.pi * g(-1j * m).imag / z * math.exp(-m * r)
        return 4 / 3 * sum(quad(f, a, b, limit=200)[0] for a, b in ((1e-7, .01), (.01, .1), (.1, .5), (.5, 1), (1, 2),
            (2, 4), (4, 8)))
    r = 50 / 10.607; a = extra(lambda p: 1 / (2 * D0(p)), r); b = extra(lambda p: 1 / (D0(p) + D1(p, .12**-.5,
        2 if not bad else 1)), r)
    drift = 2.4e-14 / (.12 * .5 / (.5 + .5 * .88 + .03))
    return near(a, .024, .03) and near(b, .015, .03) and near(drift, 3.9e-13, .02), dict(alone=a, two=b, drift=drift)
def crowd(rng, rate, s, p, T):
    sh = []; fit = 0
    for _ in range(T):
        n = max(1,
            rng.poisson(rate * 30)); w = np.exp(-4 * rng.random(n) * 30) * 10 ** (p * s
                * rng.normal(size=n)); sh.append(w.max() / w.sum()); fit += w.sum() <= SHARE
    return float(np.median(sh)), fit / T
def k08(bad=0):
    rng = np.random.default_rng(8); p = 4 if not bad else 0
    v = dict(one=crowd(rng, 2, 0, 4, 2500), heat=crowd(rng, 20, 1, p, 1500), matter=crowd(rng, 20, 1, 1, 1500),
        dense=crowd(rng, 200, 0, 1, 300), alike=crowd(rng, 20, 0, 1, 800))
    dick = SHARE**.5 * math.exp(-.5772157 * .5) / math.gamma(1.5)
    return near(v['one'][0], .74, .04) and near(v['heat'][0], .91,
        .05) and v['heat'][1] < .003 and near(v['matter'][0], .48, .08) and v['dense'][0] < .04 and near(dick, .101,
            .01), dict(v=v, dick=dick)
def k09(bad=0):
    """POP's odd skies by their values"""
    T0 = 2.725; full = 1000 / (.0493 * 8.6e-27); e = 1 if not bad else .5
    v = dict(warm=math.sqrt(SHARE) / (300 / T0)**2, sea=(1e-16)**(2 * e) * full, deep=8 * math.log(10),
        age=1e-8 * 13.8e9, fire=7.45 * (2e-8)**2 * (5800 / T0)**4,
             bind=13.6e-3 * 9 * 1.4 * 938.27 / .511, blow=.5 * 1.4 * 1e6 * .93827 * 2 * .01**2)
    return near(v['warm'], 1e-5, .02) and near(v['sea'], .024, .03) and near(v['fire'], .06,
        .03) and v['bind'] * .75 > v['blow'], v

# ------------------------------------------------------------------------------------------------ small holes
def k10(bad=0):
    # quarks, light half-spins, light and glue: five wide-hole glows (hbar c^2/width^2)
    glow = 60 * 2.32e-3 + 18 * 2.32e-3 + 18 * 1.83e-3; out = {}
    for l in ELL:
        k = 3 * math.pi * C**2 / (8 * G * l)
        for n in (1, 2, 8): r = (2 * n * glow * HB / k)**.25; out[l, n] = HC / (2 * math.pi * r)
        # three numbers, no l: count = hbar c^2 weight pace / (2 pi^2 heat^2)
        r = 3e-18; M = k * r * r; pace = 2 * glow * HB / (2 * r * r * M); heat = HB * C / (2 * math.pi * r) * (1
            if not bad else 2)
        out['count', l] = HB * C**2 * M * pace / (2 * math.pi**2 * heat**2) / (2 * glow)
    let = [HC / (2 * math.pi * x) for x in (.28 * 8.5e-18, .014 * 2.1e-16, 1e-25, 1e-23)]
    wide = [math.sqrt(8 * G * l * m / (3 * math.pi * C**2)) for l, m in zip(ELL, (1e10, 7e7))]
    return near(out[ELL[0], 1], 15, .05) and near(out['count', ELL[0]], 1, 1e-6) and near(let[0], 13,
        .03) and near(let[1], 11, .03), dict(out=out, let=let, wide=wide)
def k11(bad=0):
    """could a hidden force of our own make the drop?  colours n, flavours f: bound kinds against free ones, by
    heat's count and by the small hole's glow"""
    w = (1., .875, .686); gap = {}
    for n in (2, 3):
        for f in range(2, 17):
            low = 2 * f * f - f - 1 if n == 2 else f * f - 1
            heat = 2 * (n * n - 1) + 3.5 * n * f; hole = 2 * (n * n - 1) * w[2] + 4 * n * f * w[1]
            if low <= heat and low > hole * (1 if not bad else .5): gap[n, f] = 1
    return not gap, gap
LIST = [r for r in csv.DictReader(open(os.path.join(HERE, 'gw948.tsv')), delimiter='\t')]
CH = np.array([float(r['chirp']) for r in LIST])
_f = np.geomspace(20, 2048, 1500); _x = _f / 215.
SH = lambda x: 1e-49 * (x**-4.14 - 5 * x**-2 + 111 * (1 - x**2 + x**4 / 2) / (1 + x**2 / 2)); _N = SH(_x)
_z = np.linspace(1e-4, 4, 2000); _E = np.sqrt(.31 * (1 + _z)**3 + .69); _H = 67.7e3 / MPC
_D = (np.concatenate([[0], cumulative_trapezoid(C / _H / _E,
    _z)]) + _z[0] * C / _H) / MPC; _DV = 4 * math.pi * _D**2 * (C / _H / MPC) / _E / 1e9
def _look(n=60000):
    r = np.random.default_rng(0); c = r.uniform(-1, 1, n); p = r.uniform(0, 2 * math.pi, n); s = r.uniform(0, math.pi,
        n); i = r.uniform(-1, 1, n)
    a = .5 * (1 + c * c) * np.cos(2 * p) * np.cos(2 * s) - c * np.sin(2 * p) * np.sin(2 * s); b = .5 * (1 + c
        * c) * np.cos(2 * p) * np.sin(2 * s) + c * np.sin(2 * p) * np.cos(2 * s)
    return np.sort(np.sqrt(a * a * (1 + i * i)**2 / 4 + b * b * i * i))
LOOK = _look()
def loud(M, eta=.25):
    k = math.pi * M * TSUN; fm, fr, s, fc = ((a * eta**2 + b * eta + q) / k for a, b, q in ((.2974, .04481, .09556),
        (.59411, .089794, .19111), (.50801, .077515, .022369), (.84845, .12828, .27299)))
    A = np.where(_f < fm, (_f / fm)**(-7 / 6), np.where(_f < fr, (_f / fm)**(-2 / 3),
        (fr / fm)**(-2 / 3) * (s * s / 4) / ((_f - fr)**2 + s * s / 4)))
    A = np.where(_f < fc, A,
        0) * (M * TSUN)**(5 / 6) * fm**(-7 / 6) / math.pi**(2 / 3) * math.sqrt(5 * eta / 24) * C / MPC
    return 2 * math.sqrt(np.trapezoid(A * A / _N, _f))
_V = {}
def room(M, grow, part, eta=.25):
    k = (round(M, 3), grow, part, round(eta, 3))
    if k not in _V:
        z = _z[::8]; w = np.minimum(8 * _D[::8] * (1 + z) / (part * np.array([loud(M * (1 + q), eta) for q in z])), 2)
        _V[k] = float(np.trapezoid((1 - np.searchsorted(LOOK, w) / len(LOOK)) * _DV[::8] * (1 + z)**(grow - 1), z))
    return _V[k]
RS = (2.3, 1.5, .8, .5, .4, .29, .2, .15, .12)
pile = lambda R: int(((CH >= 7.2 / R) & (CH <= 9.6 / R)).sum())
def k12(bad=0):
    """most weight of a sky that makes and pairs holes as we do: a copy of our pile at 1/R; stars W R, heard as far
    as its louder waves go"""
    T = []
    for grow in (0, 2.7):
        for part in (.75, 1.):
            T.append([chi2.ppf(.95, 2 * pile(R) + 2) / 2 / (62 * R * room(19 / R, grow, part) / room(19, grow,
                part) * (1 if not bad else R)) for R in RS])
    lo, hi = np.min(T, 0), np.max(T, 0)
    return len(CH) == 348 and pile(1) == 62 and near(lo[3], .15, .05) and near(hi[3], .23, .05) and near(lo[6], .092,
        .05) and near(hi[6], .252, .05), dict(lo=lo, hi=hi, seen=[pile(R) for R in RS])
def k13(bad=0):
    """what W943's likeliest n (as full as we) would have given of the 348, and how many pairs of two dead stars
    (ours heard: 2)"""
    out = {}
    for R in (.2, .15):
        W = R * R if not bad else 1.
        a = [62 * W * R * room(19 / R, g, p) / room(19, g, p) for g in (0, 2.7) for p in (.75,
            1.)]; b = [2 * W * R * room(2.8 / R, g, p) / room(2.8, g, p) for g in (0, 2.7) for p in (.75, 1.)]
        out[R] = (min(a), max(a), min(b), max(b))
    return 2 < out[.15][0] and out[.2][1] < 25 and .4 < out[.15][2] and out[.2][3] < 1.5, out
def phase(f, Mc, eta, chi, Lt):
    M = Mc * eta**-.6 * TSUN; v = (math.pi * M * f)**(1 / 3); b = (113 / 12 - 19 / 3
        * eta) * chi; g = .5772156649; P = math.pi
    p = 1 + (3715 / 756 + 55 / 9 * eta) * v**2 + (4 * b - 16 * P) * v**3 + (15293365 / 508032 + 27145 / 504 * eta
        + 3085 / 72 * eta**2) * v**4 + P * (38645 / 756 - 65 / 9 * eta) * (1 + 3 * np.log(v)) * v**5 \
        + (11583231236531 / 4694215680 - 640 / 3 * P**2 - 6848 / 21 * g + eta * (-15737765635 / 3048192 + 2255 / 12
            * P**2) + 76055 / 1728 * eta**2 - 127825 / 1296 * eta**3 - 6848 / 21 * np.log(4 * v)) * v**6 \
        + P * (77096675 / 254016 + 378515 / 1512 * eta - 74045 / 756 * eta**2) * v**7
    return 3 / (128 * eta) * v**-5 * (p - 39 / 2 * Lt * v**10 * (1 + 3115 / 1248 * v**2))
# event: weights, loudness (zenodo tables), public 90-in-100 bound on a false last term of the run ahead (zenodo
# 21454847)
PUB = dict(GW230627=(8.4, 5.74, 28.5, .066, 1.33), GW240925=(8.9, 7.0, 31.9, .076, 1.15), GW240413=(7.9, 5.57, 17.3,
    .119, 1.90), GW190924=(8.8, 5.1, 12., .11, 4.39), GW241109=(7.3, 5.14, 11.6, .125, None))
def soft(m1, m2, rho, z, R, give=400.):
    """a pair of soft dead stars of a sky with gravity R, read as hard: how big a false last term it makes, my own
    90-in-100 width of that term, and what is left over"""
    a, b = m1 * (1 + z), m2 * (1 + z); M = a + b; eta = a * b / M**2; Mc = M * eta**.6; l = lambda m: give * (1.4
        / (m * R))**6
    Lt = 16 / 13 * ((a + 12 * b) * a**4 * l(m1) + (b + 12 * a) * b**4 * l(m2)) / M**5
    f = np.linspace(20, .018 / (M * TSUN),
        3000); w = f**(-7 / 3) / SH(f / 215.); W = np.sqrt(w / w.sum()) * rho; v = (math.pi * M * TSUN * f)**(1
            / 3); o = phase(f, Mc, eta, 0, 0)
    A = np.vstack([3 / (128 * eta) * v**2 * math.pi * (77096675 / 254016 + 378515 / 1512 * eta - 74045 / 756
        * eta**2), phase(f, Mc * 1.0001, eta, 0, 0) - o, phase(f, Mc, eta * .999, 0, 0) - o,
                   phase(f, Mc, eta, .01, 0) - o, np.ones_like(f), f]).T
    s = np.abs(A).max(0); P = np.zeros((2, 6)); P[0, 2] = .001 / .08 / s[2]; P[1, 3] = .01 / .2 / s[3]
    X = np.vstack([A / s * W[:, None], P]); y = np.r_[(phase(f, Mc, eta, 0, Lt) - o) * W, 0, 0]
    c = np.linalg.lstsq(X, y, rcond=None)[0]; V = np.linalg.inv(X.T @ X); q = np.linalg.lstsq(X[:, 1:], y, rcond=None)[0]
    return c[0] / s[0], 1.645 * math.sqrt(V[0, 0]) / s[0], math.sqrt(((y - X[:,
        1:] @ q)**2).sum()), Lt, abs(y[:-2] / W)[-1]
def k14(bad=0):
    out = {}
    for e, (a, b, rho, z, lim) in PUB.items():
        lo, hi = 1.1 / b, 2.2 / a; t = [soft(a, b, rho, z, R, 400. if not bad else 0.) for R in np.linspace(lo, hi, 12)]
        up = [R for R, q in zip(np.linspace(lo, hi, 12), t) if lim and q[0] > lim + q[1] * .5]
        out[e] = dict(span=(lo, hi), false=(t[0][0], t[-1][0]), mine=t[0][1], public=lim, left=(t[0][2], t[-1][2]),
            shut_to=max(up) if up else None)
    a = out['GW230627']
    return near(a['mine'], 1.96,
        .1) and a['false'][0] > 3 and a['false'][1] < 1.4 and a['shut_to'] and .2 < a['shut_to'] < .25 and out[
            'GW241109']['left'][0] < 2.6, out

# ------------------------------------------------------------------------------------------------ a step along a wall
def k15(bad=0):
    """a further wall along one line: what it takes from a field on each of the other two walls (weight Om^-5), and
    the wave that is left"""
    take = {}
    for R in (.2, .12):
        X = R**-.5 - 1; g = lambda sl: quad(lambda z: (1 + z)**-3., 0,
            X)[0] + quad(lambda z: (1 + X + sl * (z - X))**-3., X, np.inf)[0]
        take[R] = 1 - (g(1) + g(3)) / (2 * g(1))
    wave = lambda w, m: abs(sum(a * (np.exp(1j * m * 2 * math.pi * p / 3) + np.exp(1j * m * (2 * math.pi * p / 3
        + math.pi))) for p, a in enumerate(w)))
    one = wave((1, .95, .95 if not bad else 1.), 2) if not bad else 0; three = max(wave((.95,) * 3,
        m) for m in range(1, 6))
    return near(take[.2], .2 / 3, 1e-3) and near(take[.12], .04, 1e-3) and near(one, .1,
        1e-6) and three < 1e-12, dict(take=take, one=one, three=three, alone=(3 * 3e-13, 3 * 2e-4))
def seven(R): return [(1 + m * (R**-.5 - 1))**-2 for m in (1, 2, 3)]
def k16(bad=0):
    s = lambda R: (3 * seven(R)[0]**2 + 3 * seven(R)[1]**2 + seven(R)[2]**2) if not bad else 7 * R * R
    v = dict(R=brentq(lambda r: s(r) - SHARE, 1e-3, .3), three=(SHARE / 3 / .15**2)**.25,
        three2=(SHARE / 3 / .04)**.25, full={R: s(R) for R in (.12, .15, .2)}, others=seven(.15))
    return near(v['R'], .0655, .01) and near(v['three'], .68, .01) and near(v['full'][.2], .143, .01), v
def k17(bad=0):
    """how far walls must reach for two to stay two: plain lumps sech^2, half thickness (12 g/8 pi X)^(-1/7) grains
    at strength g"""
    x = np.linspace(-9, 9,
        9001); prof = lambda q: 1 / np.cosh(x - q / 2)**2 + 1 / np.cosh(x + q
            / 2)**2; mid = lambda q: 2 / math.cosh(q / 2)**2 / prof(q).max()
    q = {e: brentq(lambda t: mid(t) - e, 1.33, 12) for e in (.5,
        .1)}; w = lambda X, g: (12 * g / (8 * math.pi * X))**(-1 / 7 if not bad else 1 / 7) / X
    need = lambda g, R, e: brentq(lambda X: .5 * math.log(1 / R) / w(X, g) - q[e], .3, 400)
    v = dict(one=(need(1, .12, .5), need(1, .2, .1)), all=(need(100, .12, .5), need(.01, .2, .1)))
    gr = lambda X, l: X * (2 * l * LP**2 / 15)**(1 / 3); v['scale'] = {X: [(gr(X, l), X * gr(X, l), l / gr(X, l),
        (gr(X, l) / LP)**2, 107 * l / gr(X, l) / (gr(X, l) / LP)**2) for l in ELL] for X in (1.7, 3.4, 12)}
    return near(v['one'][0], 3.2, .05) and near(v['one'][1], 8.1, .05) and near(v['scale'][12][0][1], 4.1e-25, .02), v
def k18(bad=0):
    """their electrons if light were shared; the rest: push that fades as x^L against a bend that goes as x^7"""
    p = [1.022 * math.sqrt(R) for R in (.2, .12)]; top = (100 / .000511)**2
    ok = True
    for L in (7.5, 9, 15) if not bad else (5,):
        x = .4; d = L * x**(L - 7) / 7; ok &= L * (L - 1) * x**(L - 2) - 42 * d * x**5 > 0
    return ok and near(p[0], .457, .01) and near(p[1], .354, .01) and near(top, 3.8e10, .02), dict(pair=p, top=top)
def k19(bad=0):
    """the empty bulk's 36 moves: how many keep a like sky beside ours; what a further sheet adds"""
    g = np.diag([-1.] + [1] * 7 + [-1]); E = []
    for i in range(9):
        for j in range(i): m = np.zeros((9, 9)); m[i, j] = 1; m[j, i] = -1; E.append(np.linalg.inv(g) @ m)
    n = 7; sh = lambda a: np.outer(np.eye(9)[a],
        (np.eye(9)[n] - np.eye(9)[8]) @ g) - np.outer(np.eye(9)[n] - np.eye(9)[8], np.eye(9)[a] @ g)
    rot = lambda a, b: np.outer(np.eye(9)[a], np.eye(9)[b] @ g) - np.outer(np.eye(9)[b], np.eye(9)[a] @ g)
    shifts = [sh(a) for a in range(4)]; ten = shifts + [rot(a, b) for a in range(4) for b in range(a)]
    B = np.array([t.ravel() for t in ten]).T; Q = np.linalg.qr(B)[0]; Z = np.eye(81) - Q @ Q.T
    M = np.array([np.concatenate([Z @ (e @ t - t @ e).ravel() for t in (ten if not bad else ten[4:])]) for e in E]).T
    keep = 36 - np.linalg.matrix_rank(M, tol=1e-9)
    new = [k * 9 - (36 - max(0, (9 - k) * (8 - k) // 2)) - 10 for k in (5, 6, 7, 8)]
    return keep - 10 == 7 and new == [5, 11, 18, 26], dict(beside=keep - 10, new=new)
def k20(bad=0):
    """a further sheet down the depth inside a small hole has our gravity; near c(n); E there"""
    v = [2 * 2 * r / l for r, l in zip((8.5e-18, 2.1e-16 if not bad else 2.1e-12), ELL)]; E = [R**-.5 / n for R,
        n in ((.2, 8), (.12, 8))]
    return near(v[0], 5.1e-8, .02) and near(v[1], 7.9e-11, .02) and near(E[0], .28, .02) and near(E[1], .36,
        .02), dict(v=v, E=E)
CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16, k17, k18, k19, k20]
def rows(t):
    for l in t.split('\n'):
        m = re.match(r'\| \*\*In `([^`]+)`:\*\* \|(.*)\|\s*$', l)
        if m: yield m.group(1), re.findall(r'«((?:[^«»]|«[^»]*»)*)» → «((?:[^«»]|«[^»]*»)*)»', m.group(2)), l
def words():
    t = open(D68 + 'CHECK-NEXT-948.md', encoding='utf8').read(); bad = []; n = 0
    L = t.split('\n'); long = [i + 1 for i, l in enumerate(L) if len(l) > 121 and not l.startswith('|')]
    for p, q, l in rows(t):
        # carried in as notes, and by the maps' own steps
        if p.startswith('M-RULINGS') or p.endswith('.html'): continue
        src = ' '.join(open(D68 + p, encoding='utf8').read().split())
        src = re.sub(r' \*\[by the full fit[^\]]*\]\*|; by the full fit [^`]*`CHECK-PAIRS-948\.md`', '', src)      # added since
        if l.count('» → «') != len(q): bad.append((p, 'parsed', len(q), l.count('» → «')))
        for a, z in q:
            n += 1; z = ' '.join(z.replace('¦', '|').split())          # seated: the new words stand once
            if src.count(z) != 1: bad.append((p, src.count(z), z[:60]))
    v = {f.__name__: f()[1] for f in CHECKS if f not in (k03, k05)}
    want = [('1.66 in all', v['k01']['step'], 1.66, .004), ('R 0.036', v['k01']['R'], .036, .01), ('72 in 100',
        v['k01']['eight'], .72, .01), ('1.4 times', v['k01']['over'], 1.4, .02), ('370 times', v['k01']['full'], 370,
            .02),
            ('adds 110', v['k01']['kinds'], 110, .03), ('330 to 2,650', v['k02']['v'][1.6], 330, .02),
                ('6,500 to 53,000', v['k02']['v'][.5831], 6500, .01), ('53,000', v['k02']['v'][.2916], 53000, .01),
            ('35.3', v['k06']['least'], 35.3, .002), ('0.15 to 0.23', v['k12']['hi'][3], .23, .02), ('0.09 to 0.25',
                v['k12']['lo'][6], .09, .04), ('0.03 to 0.08', v['k12']['hi'][8], .08, .05), ('0.05 to 0.14',
                    v['k12']['hi'][7], .14, .03),
            ('3 to 20', v['k13'][.2][1], 20, .1), ('0.08', v['k16']['full'][.15], .08, .03), ('0.14',
                v['k16']['full'][.2], .14, .03), ('0.68', v['k16']['three'], .68, .01), ('0.59', v['k16']['three2'],
                    .59, .01),
            ('3 to 8', v['k17']['one'][1], 8, .02), ('2 to 18', v['k17']['all'][1], 18, .04), ('4e-25; 1e-23',
                v['k17']['scale'][12][0][1], 4e-25, .04), ('7e-14; 7e-13', v['k10']['wide'][0], 7e-14, .08), ('48',
                    v['k08']['v']['matter'][0], .48, .08)]
    for s, x, y, tol in want:
        if s not in t: bad.append(('not on the page', s))
        if not near(float(x), y, tol): bad.append(('number', s, float(x)))
    last = t[t.rindex('**For M, in plain words.**'):].split(); 
    print('%d lines, %d too long %s; %d change quotes; %d numbers; last paragraph %d words; %d amiss' % (len(L) - 1,
        len(long), long[:9], n, len(want), len(last) - 5, len(bad) + len(long)))
    for b in bad: print('  ', b)
    return not bad and not long
if __name__ == '__main__':
    a = sys.argv[1:] or ['--selftest']; t0 = time.time(); fail = 0
    if '--words' in a: sys.exit(0 if words() else 1)
    for f in CHECKS:
        t1 = time.time()
        if '--mutants' in a:
            try: ok = not f(1)[0]
            except Exception as e: ok = True
            print(f.__name__, 'caught' if ok else 'NOT CAUGHT')
        else:
            ok, v = f(); print(('ok  ' if ok else 'BAD ') + f.__name__, '%.1f s' % (time.time() - t1),
                str(v)[:900] if '-v' in a else '')
        fail += not ok
    print('%d %s, %d bad, %.0f s' % (len(CHECKS), 'broken copies' if '--mutants' in a else 'checks', fail,
        time.time() - t0)); sys.exit(1 if fail else 0)
