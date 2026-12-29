#!/usr/bin/env python3
"""CHECK-CLOUD-972 (items 972 to 974): second reader's own sums on CLOUD-972.md (W) and NUCLEUS-973.md (V).
Own code, written after reading theirs; the kernel, the one held wave, the number and the sets 1, 4, 9, 16 were worked by
hand before (W's answer paragraph had been seen).  m = hidden ways + 2; F: how many times slower
clocks go at a hidden place; units 8 pi G of the bulk = 1.  Each sum takes one arrangement, held fixed for the sum.
READ: alpha.tsv, the least 95 in 100 limit on a lone loose wave's strength against its range, taken off the drawn curves
of 2002.11761, fig. 5 (source file fig5b1.pdf); 2406.00095, eq. 2.14; hep-th/9908186, eq. 4.8.
--selftest | --mutants | --words | --lint PAGE | --lean FILE"""
import functools, glob, itertools, json, math, os, re, subprocess, sys, tempfile, time
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
PW = PV = HERE
D68 = HERE + "../"


def ricci(met, X, h=2e-3):
    """bend of a shape by plain differences of its numbers"""
    n = len(X)

    def slope(f, X):
        out = np.zeros((n,) + f(X).shape)
        for c in range(n):
            e = np.zeros(n)
            e[c] = h
            out[c] = (8 * (f(X + e) - f(X - e)) - (f(X + 2 * e) - f(X - 2 * e))) / (12 * h)
        return out

    def gam(X):
        d = slope(met, X)
        return np.einsum("ad,dbc->abc", np.linalg.inv(met(X)),
                         .5 * (np.einsum("bac->abc", d) + np.einsum("cab->abc", d) - d))
    G, dG = gam(X), slope(gam, X)
    return (np.einsum("aabc->bc", dG) - np.einsum("caba->bc", dG) + np.einsum("aad,dbc->bc", G, G)
            - np.einsum("acd,dba->bc", G, G))


def k01(bad=False):
    """the held wave's equation, one hidden way and four: a twist h(t, x, z) of our ways on 1/F^2 (flat) obeys
    box h = m (slope F . slope h)/F, so h alike at every hidden place is a solution and its share is F^-m"""
    rng, worst = np.random.default_rng(1), 0.
    for n in (1, 4):
        D, m = 4 + n, n + 2 + (1 if bad else 0)
        c, q, z0 = rng.normal(size=(2, n)) * .5, rng.normal(size=n) * .4, rng.normal(size=n) * .3
        F = lambda z: 1.5 + sum(np.log(np.cosh(v @ z)) for v in c)
        H = lambda X: math.sin(.7 * X[0] + .4 * X[3]) * math.exp(q @ X[4:])
        eta = np.diag([-1.] + [1.] * (D - 1))
        X = np.concatenate([rng.normal(size=4) * .3, z0])
        E = np.zeros((D, D))
        E[1, 2] = E[2, 1] = 1.
        e = 1e-3
        R = [ricci(lambda Y: (eta + s * e * H(Y) * E) / F(Y[4:])**2, X) for s in (1, -1)]
        dR = (R[0] - R[1])[1, 2] / (2 * e)
        R0 = ricci(lambda Y: eta / F(Y[4:])**2, X)[1, 1]
        gF = sum(np.tanh(v @ z0) * v for v in c)
        box = (.49 - .16 + q @ q) * H(X)
        worst = max(worst, abs(dR - R0 * H(X) + .5 * (box - m * gF @ q * H(X) / F(z0))))
    return worst < 1e-5, dict(worst=worst)


def second(w, N=1600, edge=False):
    """lowest two costs of a wave over a cloud w(s) on -1 .. 1; edge: nought at the right end"""
    s = np.linspace(-1, 1, 2 * N + 1)
    h = s[1] - s[0]
    k = h / np.array([quad(lambda x: 1 / w(x), a, b, limit=200)[0] for a, b in zip(s[:-1], s[1:])]) \
        if not callable(getattr(w, "k", None)) else w.k(s[:-1], s[1:]) * h
    mid = .5 * (s[1:] + s[:-1])
    M = np.array([w(x) for x in s]) * h
    M[N] = max(M[N], w(mid[N]) * h)
    d = np.zeros(2 * N + 1)
    d[1:] += k / h / h * h
    d[:-1] += k / h / h * h
    M = np.maximum(M, 1e-300)
    d, off = d / M, -(k / h / h * h) / np.sqrt(M[1:] * M[:-1])
    if edge:
        d, off = d[:-1], off[:-1]
    return eigh_tridiagonal(d, off, select="i", select_range=(0, 1))[0]


class Power:
    """the cloud |s|^a: a = m times the power by which the pace dies there"""
    def __init__(s, a):
        s.a = a

    def __call__(s, x):
        return abs(x)**s.a

    def k(s, a, b):
        g = lambda x: np.sign(x) * np.abs(x)**(1 - s.a) / (1 - s.a)
        with np.errstate(divide="ignore", invalid="ignore"):
            r = 1 / np.abs(g(b) - g(a))
        near = (np.abs(a) < 1e-12) | (np.abs(b) < 1e-12)
        return np.where(near & (s.a >= 1), 0., r)


def k02(bad=False):
    """'one wave in each connected bulk' has two exceptions: a place where the pace dies fast enough cuts the bulk in
    two for waves (cloud |s|^a, a >= 1), and a rule at an edge can forbid the wave.  Else it's one"""
    cut, soft = second(Power(2.)), second(Power(.5 if not bad else 1.5))
    wall = second(Power(0.), edge=True)
    return cut[1] < 1e-8 and soft[1] > .5 and wall[0] > .5, dict(cut=cut, soft=soft, wall=wall)


def k03(bad=False):
    """a growing sky holds its own gravity: (a) one hidden way, F = cosh(Hz): no field turns and no sheet lies, and the
    room has an end; (b) four hidden ways, F = exp(H^2 r^2/4): ONE field, no crossing, no number.  So 'some field has to
    turn' and 'four fields, no fewer' are exact for a flat sky only.  Both rooms are as wide as our sky"""
    H, out = .6, {}
    for name, n, F, slope in (("none", 1, lambda z: np.cosh(H * z[0]), lambda z: 0 * z),
                              ("one", 4, lambda z: np.exp(H * H * (z @ z) / 4), lambda z: math.sqrt(6) * H * H / 2 * z)):
        D = 4 + n
        X = np.concatenate([[.2, .1, -.3, .4], np.array([.5, -.4, .3, .2])[:n]])
        met = lambda Y: np.diag([-1.] + [math.exp(2 * H * Y[0])] * 3 + [1.] * n) / F(Y[4:])**2
        R = ricci(met, X)
        left = R[4:, 4:] - np.eye(n) * R[0, 0] / -1.               # what lies there, across less along
        s = slope(X[4:]) * (1. if not bad else 1.2) + (.1 if bad and n == 1 else 0.)
        out[name] = float(np.abs(left - np.outer(s, s)).max())
    room1 = 2 * quad(lambda z: math.cosh(H * z)**-3, 0, 60)[0]
    room4 = 2 * math.pi**2 * quad(lambda r: r**3 * math.exp(-1.5 * H * H * r * r), 0, 60)[0]
    wide = 2 * 1.3e26 * brentq(lambda x: quad(lambda z: math.cosh(z)**-3, 0, x)[0] / quad(lambda z: math.cosh(z)**-3,
        0, 60)[0]
                               - .5, .01, 5) / 2
    return max(out.values()) < 1e-6 and room1 < 9 and room4 < 60, dict(room1=room1, room4=room4, half_m=wide, **out)


SLANT = np.array([[1., 0, 0, 0], [.45, .893, 0, 0], [-.6, .62, .5, 0], [.75, -.3, .3, .5]])
SLANT /= np.linalg.norm(SLANT, axis=1)[:, None]
STEEP = np.array([1., .8, .9, .7])


def picV():
    al, be, q = np.radians([8, 55, 100, 142]), np.radians([235, 45, 150, 255]), .72
    p = math.sqrt(1 - q * q)
    return np.stack([q * np.cos(al), q * np.sin(al), p * np.cos(be), p * np.sin(be)], 1), 1 / np.array([1., 1.3, .8,
        1.6])


def corners(N, s):
    return np.array([np.sum(((np.array(e) * s) @ N)**2) for e in itertools.product((1, -1), repeat=4)])


def k04(bad=False):
    """'at any angle' has a price: far off the sheets the bulk's own energy is -21 |slope of F|^2, and with straight
    sheets it is one number in all 16 corners only if every pair is square.  In W's crooked picture it differs 17-fold
    from corner to corner, in V's 1.9-fold; at right angles not at all"""
    w, v, sq = corners(SLANT, STEEP), corners(*picV()), corners(np.eye(4) if not bad else SLANT, STEEP)
    ang = lambda N: np.sort(np.degrees(np.arccos(np.abs((N @ N.T)[np.triu_indices(4, 1)]))))
    return abs(w.max() / w.min() - 16.5) < .1 and abs(v.max() / v.min() - 1.95) < .01 and np.ptp(sq) < 1e-12, \
        dict(W=w.max() / w.min(), V=v.max() / v.min(), angles_W=ang(SLANT), angles_V=ang(picV()[0]))


# ---------- the limit on the cloud
T = np.loadtxt(HERE + "cloud_curve_972.tsv")


def amax(l):
    x, y = np.log(np.maximum(l, 1e-9)), np.log(T)
    lo = y[0, 1] + (y[1, 1] - y[0, 1]) / (y[1, 0] - y[0, 0]) * (x - y[0, 0])
    return np.exp(np.where(x < y[0, 0], lo, np.interp(x, y[:, 0], y[:, 1])))


GR = np.geomspace(1e-6, 5e-3, 3000)
AM = amax(GR)
# the most that loose waves may add to a point's pull
over = lambda r: float((AM * np.exp(-r / GR)).max())
FREE = {1: lambda t: 2 / math.pi * math.atan(t), 2: lambda t: 1 - (1 + t * t)**-.5,
        3: lambda t: 2 / math.pi * (math.atan(t) - t / (1 + t * t)),
        4: lambda t: 1 - 1.5 * ((1 + t * t)**-.5 - (1 + t * t)**-1.5 / 3)}
BALL = {1: 2., 2: math.pi, 3: 4 * math.pi / 3, 4: math.pi**2 / 2}


@functools.lru_cache(None)
def limit(n):
    """half of the cloud within R: share >= free^2/(1 + over(2s)), at the best s; and the room"""
    best, room = (9., 0.), 9.
    for s in np.linspace(25e-6, 150e-6, 126):
        e = .75 * over(2 * s)                                         # a loose wave pulls 4/3 of its share
        if 1 / (1 + e) > .5001:
            best = min(best, (brentq(lambda t: FREE[n](t)**2 / (1 + e) - .5, .05, 1e4) * s, 2 * s))
        t = np.geomspace(.2, 20, 400)
        room = min(room, min(BALL[n] * (x * s)**n * (1 + e) / FREE[n](x)**2 for x in t))
    return best[0], best[1], room


def k05(bad=False):
    """W's 0.05 to 0.17 mm takes 2 to 20 in 100 too much pull at 52 um, for two chosen tails.  With no tail chosen the
    print's own curve lets a point's pull be some 40 times over at 52 um (loose waves of range 7 um), 1 in 6 at 0.1
    mm; done
    again at the best distance the limit is 0.12 to 0.29 mm"""
    theirs = [brentq(lambda t: FREE[n](t)**2 / (1 + e) - .5, .1, 1e3) * 26e-6 for n, e in ((1, .021), (4, .2))]
    o = [over(r * 1e-6) for r in (52, 80, 100)]
    L = [limit(n) for n in (1, 2, 3, 4)]
    ok = abs(theirs[0] - .054e-3) < 1e-6 and abs(theirs[1] - .170e-3) < 1e-6 and (o[0] > 30 if not bad else o[0] < .2)
    return ok and .115e-3 < L[0][0] < .125e-3 and .28e-3 < L[3][0] < .30e-3, \
        dict(theirs=theirs, over=o, half=[x[0] for x in L], at=L[0][1], room1=L[0][2], room4=L[3][2])


def waves(F, home, far, N=700):
    u = np.linspace(-1, 1, 2 * N + 1)
    z = home + far * np.sinh(8 * u) / np.sinh(8)
    h, lf = np.diff(z), np.log(F(z))
    k = np.exp(-3 * (np.log(F((z[1:] + z[:-1]) / 2)) - lf[N])) / h
    M = np.zeros_like(z)
    M[1:] += h / 2
    M[:-1] += h / 2
    M *= np.exp(-3 * (lf - lf[N]))
    d = np.zeros_like(z)
    d[1:] += k
    d[:-1] += k
    e, v = eigh_tridiagonal(d / M, -k / np.sqrt(M[1:] * M[:-1]))
    o = np.argsort(abs(z - home))
    half = abs(z - home)[o][np.searchsorted(np.cumsum((M / M.sum())[o]), .5)]
    m, a = np.sqrt(np.clip(e[1:], 1e-30, None)), v[N, 1:]**2 / v[N, 0]**2
    size = math.exp(brentq(lambda x: np.sum(4 / 3 * a / amax(math.exp(x) / m)) - 1, -60, 30))
    return half * size


def k06(bad=False):
    """W's proof takes us at the crest; M's 839 has us on the slope.  One hidden way, 120 bulks that bend one way at
    random and nine by hand, each as big as print's curve lets it be: on the crest half of the cloud lies within some
    0.04 mm, on the slope 0.06: no counter-case, no proof"""
    rng, top, slope = np.random.default_rng(3), 0., 0.
    for t in range(120):
        c = np.sort(rng.normal(size=rng.integers(1, 6)) * rng.choice([.3, 1, 3]))
        b = np.exp(rng.normal(size=len(c)) * 1.5)
        g, add = rng.uniform(-.95, .95) * b.sum(), math.exp(rng.normal() * 2)
        F0 = lambda z: (b * np.abs(np.subtract.outer(z, c))).sum(-1) + g * z
        low = F0(c).min()
        home = c[rng.integers(len(c))] if t % 2 else rng.uniform(c[0] - 1, c[-1] + 1)
        q = waves(lambda z: F0(z) - low + add, home, 300 * (1 + add))
        if abs(home - c[F0(c).argmin()]) < 1e-9:
            top = max(top, q)
        else:
            slope = max(slope, q)
    hand = {q: waves(lambda z: 1 + abs(z), q, 400.) for q in (0., .5, 1., 2., 5., 10.)}
    ok = max(top, slope, *hand.values()) < (limit(1)[0] if not bad else 1e-5)
    return ok and slope > top, dict(crest=top, slope=slope, plane_at=hand)


def k07(bad=False):
    """the four fields' number, counted my own way: how often, with its hand, the four together take a value picked at
    random (every crossing, found by going down the four turns in order), and by a random sum over a far skin"""
    rng, ok, worst, cases, seen = np.random.default_rng(7), True, 0., 0, set()
    while cases < 6:
        N = rng.normal(size=(4, 4))
        N /= np.linalg.norm(N, axis=1)[:, None]
        if abs(np.linalg.det(N)) < .35:
            continue
        cases += 1
        s, t, c = rng.choice([-1., 1.], 4), rng.uniform(.4, .9, 4), rng.uniform(-.3, .3, 4)
        say = np.prod(s) * np.sign(np.linalg.det(N)) * (1 if not bad else -1)
        v = rng.uniform(-.8, .8, 4)
        z = np.linalg.solve(N, c + t * np.arctanh(v / s))
        J = (s / t / np.cosh((N @ z - c) / t)**2)[:, None] * N
        ok &= np.allclose(s * np.tanh((N @ z - c) / t), v) and np.sign(np.linalg.det(J)) == say
        u = rng.normal(size=(400000, 4))
        u /= np.linalg.norm(u, axis=1)[:, None]
        y = (3. * u @ N.T - c) / t
        f, df = s * np.tanh(y), (s / t / np.cosh(np.clip(y, -300, 300))**2)
        A = df[:, :, None] * N[None]                                   # number = mean of det[f | slope along the skin]
        P = np.linalg.det(np.einsum("mai,mij->maj", A * 3., np.eye(4)[None] - u[:, :, None] * u[:, None, :])
                          + f[:, :, None] * u[:, None, :]) / np.sum(f * f, 1)**2
        worst = max(worst, abs(P.mean() - say))
        seen.add(int(say))
    return bool(ok) and worst < .06 and seen == {1, -1}, dict(cases=cases, worst=worst, seen=sorted(seen))


def k08(bad=False):
    """the sets 1, 4, 9, 16 are of waves that don't turn themselves: gravity's ten parts of our own ways.  A
    half-turn wave whose turn feels
    its path comes in 2, 6, 12, 20 and not 2, 8, 18, 32; gravity's sixteen mixed parts in 4; 9 + 3 + 3 + 1; ..."""
    pt = np.random.default_rng(8).normal(size=(400, 4))
    pt /= np.linalg.norm(pt, axis=1)[:, None]
    rank = lambda L: np.linalg.matrix_rank(np.stack([np.prod(pt**np.array(e), 1) for l in range(L + 1)
                                                     for e in itertools.product(range(l + 1),
                                                         repeat=4) if sum(e) == l], 1), tol=1e-7)
    r = [rank(L) for L in range(5)]
    flat = [r[0]] + [b - a for a, b in zip(r, r[1:])]

    def with_turn(L, spin):                                           # two hands of turning: j and k, both L/2
        out = []
        for a, b in spin:
            J = [L + x for x in range(-a, a + 1, 2) if L + x >= 0 and abs(L - a) <= L + x]
            K = [L + x for x in range(-b, b + 1, 2) if L + x >= 0 and abs(L - b) <= L + x]
            out += [(j + 1) * (k + 1) for j in J for k in K]
        return sorted(out, reverse=True)
    half = [with_turn(L, ((1, 0),)) for L in range(4)]
    arrow = [with_turn(L, ((1, 1),)) for L in range(4)]
    ok = flat == [1, 4, 9, 16, 25] and [h[0] for h in half] == ([2, 6, 12, 20] if not bad else [2, 8, 18, 32])
    return ok and [sum(h) for h in half] == [2, 8, 18, 32] and [sum(a) for a in arrow] == [4, 16, 36, 64] \
        and arrow[1] == [9, 3, 3, 1], dict(sets=flat, half=half, arrow=arrow)


def k09(bad=False):
    """V's steady ring: '0.70 to 1, from F = 3.8' joins the best of three shapes.  In the one round shape whose ring
    starts at 3.8 the charge has to pull 0.79 to 1; the 0.70 is of straight slopes (from 11.6) and of V's own (from
    8.8)"""
    r, out = np.geomspace(1e-2, 1e4, 24001), {}
    for n, O, d in (("straight", 1 + r, 1 + 0 * r), ("round", np.sqrt(1 + r * r), r / np.sqrt(1 + r * r)),
                    ("four bare fields", (1 + r) * np.exp(-r / (1 + r)), np.exp(-r / (1 + r)) * r / (1 + r))):
        far, lo, hi, first = (r**3 * d / O**3)[-1], 9., 0., 9e9
        for J in np.geomspace(1e-9, 30, 300):
            E = np.sqrt(O**-8 + (J / r)**2)
            K = (4 * d / O**9 + J * J / r**3) / E * r**3 * O**2 / 4 / far
            i = np.where(np.diff(K) < 0)[0]
            if len(i):
                lo, hi, first = min(lo, K[i].min()), max(hi, K[i].max()), min(first, O[i[0]])
        out[n] = (lo, hi, first)
    a, b, c = out["straight"], out["round"], out["four bare fields"]
    return abs(b[0] - (.79 if not bad else .70)) < .005 and abs(b[2] - 3.8) < .1 and abs(a[0] - .70) < .01 and \
        a[2] > 11 and abs(c[2] - 8.8) < .1, out


def k10(bad=False):
    """'one top, a place': two like sheets with level room between hold gravity too, and there the top is a stretch"""
    z = np.linspace(-3, 3, 6001)
    F = 1 + np.maximum(np.abs(z) - 1, 0) + (.1 * np.abs(z) if bad else 0)
    lvl = z[F < F.min() + 1e-12]
    jump = np.diff(np.diff(F)) / (z[1] - z[0])
    return np.ptp(lvl) > 1.99 and jump.min() > -1e-9, dict(top_from=lvl.min(), to=lvl.max())


def k11(bad=False):
    """W's drawing: the dots do follow the cloud (a, b, c, d; my own straight sum); but each field gets 300 or 400 dots
    whatever it does, and in (c) dots are a shadow of all four ways while the bands are a cut: a quarter of field 3's
    dots lie off its band"""
    J = {i["name"]: i for i in json.load(open(PW + "cloud_972.json"))["items"]}
    dev = {}
    d = np.abs(np.array(J["a. dots, gravity's cloud, one plane alone"]["dots"])[:, 0])
    dev["a"] = max(abs((d < q).mean() - (1 - (1 + q)**-2.) / (1 - 7**-2.)) for q in (.2, .5, 1, 3))
    rng = np.random.default_rng(5)
    S, e = rng.gamma(4, size=400000) / rng.gamma(1.5, size=400000), rng.exponential(size=(400000, 4))
    x = e / e.sum(1)[:, None] * S[:, None] * rng.choice([-1, 1], size=e.shape)
    s = np.abs(x).sum(1)
    base = 5.5 * np.log1p(s)                                          # drawn from (1 + s)^-5.5 a volume
    lnch = lambda u: np.abs(u) + np.log1p(np.exp(-2 * np.abs(u))) - math.log(2)
    Fc = lambda x: 1 + (.25 * lnch(x @ SLANT.T / .25)) @ STEEP
    for tag, F, nm in (("b", 1 + s, "b. dots, gravity's cloud, 638"), ("d", np.sqrt(1 + (x * x).sum(1)), "d. a round "
        "middle, gravity's cloud"),
                       ("c", Fc(x), "c. dots, gravity's cloud, four fields at crooked angles")):
        w = np.exp(base - 6 * np.log(F)) * (np.abs(x[:, :2]) < 8).all(1)
        d = np.array(J[nm]["dots"])
        if bad and tag == "c":
            d = np.array(J["b. dots, gravity's cloud, 638"]["dots"])
        dev[tag] = max(abs((np.hypot(*d.T) < q).mean() - w[np.hypot(x[:, 0], x[:,
            1]) < q].sum() / w.sum()) for q in (.2, .5, 1, 2, 4))
    n = [len(J["c. dots, where field %d turns, crooked" % i]["dots"]) for i in (1, 2, 3, 4)]
    off = [float((np.abs(np.array(J["c. dots, where field %d turns, crooked" % (i + 1)]["dots"]) @ SLANT[i,
        :2]) > .5).mean()) for i in range(4)]
    w = np.exp(base - 7 * np.log(Fc(x)))                              # how much each field really holds
    hold = np.array([np.sum(w * STEEP[i] / .25 / np.cosh(np.clip(x @ SLANT[i] / .25, -300, 300))**2) for i in range(4)])
    return max(dev.values()) < .03 and max(n) - min(n) <= 1 and off[2] > .2, dict(dev=dev, dots=n, off_band=off,
        hold=hold / hold.sum())


def k12(bad=False):
    """V's strokes (each field along its own normal) point outward for a right-handed and for a left-handed crossing
    alike: the picture can't show the number's sign"""
    N, s = picV()
    P = np.random.default_rng(2).normal(size=(500, 4)) * 2
    M = N * np.array([-1., 1, 1, 1])                                   # its mirror picture
    out = []
    for A in (N, M):
        f = np.tanh(P @ A.T / .3) * (np.array([-1., 1, 1, 1]) if bad and A is M else 1.)
        out.append(float(np.sum((f @ A) * P, 1).min()))
    return min(out) > 0 and np.sign(np.linalg.det(N)) == -np.sign(np.linalg.det(M)), dict(least_outward=out)


def k13(bad=False):
    """W's rows H3 and B6 speak of G5, one strength for the whole depth.  A cloud has one only if the room of the other
    ways goes as the pace cubed at every depth: so for square sheets, not for crooked ones"""
    out = {}
    for name, lean in (("square", 0.), ("crooked", .6 if not bad else 0.)):
        g = []
        for z in (0., 1., 4.):
            F = lambda u: 1 + abs(z) + abs(u + lean * z)
            cut = sum(quad(lambda u: F(u)**-4., a, b)[0] for a, b in ((-np.inf, -lean * z), (-lean * z, np.inf)))
            own = min(F(u) for u in (0., -lean * z)) if name == "square" else F(0.)
            g.append(cut * own**3)
        out[name] = [x / g[0] for x in g]
    return np.ptp(out["square"]) < 1e-9 and np.ptp(out["crooked"]) > .3, out


def k14(bad=False):
    """'gravity's pace can't hold light' needs straight slopes: with F = 1 + |z| + z^2 light's sum has an end"""
    run = lambda F: [quad(lambda x: math.exp(x) / F(math.exp(x)), -30, k * math.log(10), limit=400)[0] for k in (2, 4,
        6)]
    a, b = run(lambda z: 1 + z), run(lambda z: 1 + z + (z * z if not bad else 0))
    return a[2] - a[1] > 4 and b[2] - b[1] < 1e-3, dict(straight=a, steeper=b)


def k15(bad=False):
    """a universe's own spread, the sky we see let go for its age, and the sum rule for 638: 6 = 14/3 x 9/7"""
    hb, c, age = 1.054571817e-34, 2.99792458e8, 13.8e9 * 3.15576e7
    w = [math.sqrt(hb * age / (S * 4e80 / c**2)) for S in (6.5e61, 2.6e53)]
    I = lambda p: 16 * quad(lambda s: s**3 / 6 * (1 + s)**-p, 0, np.inf)[0]
    rule = 14 / 3 * 9 * I(8.) / I(6.)
    turn = 12 * 8 * quad(lambda s: s * s / 2 * (1 + s)**(-7. if not bad else -6.), 0, np.inf)[0] / I(6.)
    return abs(w[0] / 1.3e-71 - 1) < .05 and abs(w[1] / 2e-67 - 1) < .05 and abs(rule - 6) < 1e-6 and abs(turn
        - 6) < 1e-6, \
        dict(width=w, rule=rule, turn=turn, room=I(6.))


def k16(bad=False):
    """'fields pass through each other': four plain fields that touch by gravity alone need a flat room of their own
    values, 6 (bend of F)/F.  V's round middle has one; W's crooked picture, thick square sheets and W's round one don't:
    there the fields touch each other directly (or there are more than four)"""
    def room(kind):
        def M(z):
            if kind in ("crooked", "square"):
                N = SLANT if kind == "crooked" else np.eye(4)
                u = N @ z / .25
                F = 1 + .25 * (np.abs(u) + np.log1p(np.exp(-2 * np.abs(u))) - math.log(2)) @ STEEP
                return 6 * np.einsum("i,ia,ib->ab", STEEP / .25 / np.cosh(u)**2, N, N) / F
            r = math.sqrt(z @ z)
            n = np.outer(z, z) / r**2
            a, b = ((1 + r)**-4., (1 + r)**-2.) if kind == "V's" else ((1 + r * r)**-2., 1 / (1 + r * r))
            return 6 * (n * a + (np.eye(4) - n) * b)
        return M
    z, out = np.array([.12, .2, -.15, .1]), {}
    for k in ("crooked", "square", "V's", "W's round"):
        out[k] = float(np.sum(np.linalg.inv(room(k)(z)) * ricci(room(k), z)))
    return abs(out["V's"]) < 1e-6 and abs(out["W's round"] - 2) < 1e-6 and min(out["crooked"],
        out["square"]) > (1 if not bad else 3), out


CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16]


def show(x):
    if isinstance(x, dict):
        return "{" + ", ".join("%s: %s" % (k, show(v)) for k, v in x.items()) + "}"
    if isinstance(x, (list, tuple, np.ndarray)):
        return "(" + "; ".join(show(v) for v in x) + ")"
    return "%.4g" % x if isinstance(x, (float, np.floating)) else str(x)


PAGE = D68 + "CHECK-CLOUD-972.md"


def lint(path):
    L, bad = open(path, encoding="utf8").read().rstrip("\n").split("\n"), 0
    for i, l in enumerate(L, 1):
        if len(l) > 121 and not l.startswith("|"):
            print("line %d: %d" % (i, len(l)))
            bad += 1
        if re.search(r"(?i)brought near|moved from afar|the dial\b|\bdevice\b|bulk (is )?(at "
                     r"rest|still|static|motionless)", l):
            print("word, line %d: %s" % (i, l[:90]))
            bad += 1
    m = re.search(r"\*\*For M, in plain words\.?\*\*(.*)", "\n".join(L), re.S)
    n = len(m.group(1).split()) if m else 999
    body = sum(not l.startswith("|") for l in L)
    print("%d lines beside tables, %d words for M, %d faults" % (body, n, bad))
    return bad == 0 and n <= 130 and body <= 100


def quotes(path):
    ok, t = True, open(path, encoding="utf8").read()
    for page, cell in re.findall(r"\| \*\*In `([^`]+)`:\*\* \| (.*?) \|\n", t):
        p = next(q for q in (PW + page, PV + page, D68 + page) if os.path.exists(q))
        s = " ".join(open(p, encoding="utf8").read().replace("\n> ", "\n").split())
        for old, _ in re.findall(r"«(.*?)» → «(.*?)»", cell):
            n = s.count(old)
            print("%-16s %d  %s" % (page, n, old[:80]))
            ok &= n == 1
    return ok


def words():
    ok = lint(PAGE) and quotes(PAGE)
    t = " ".join(open(PAGE, encoding="utf8").read().split())
    d5, d6, d4, d9, d11 = (f()[1] for f in (k05, k06, k04, k09, k11))
    say = ["%.2f to %.2f mm" % (d5["half"][0] * 1e3, d5["half"][3] * 1e3), "%.0f times too strong" % d5["over"][0],
           "%.0f-fold" % d4["W"], "%.1f-fold" % d4["V"], "%.2f to 1" % d9["round"][0], "%.2f mm" % (d6["slope"] * 1e3),
           "%.0f in 100 of field 3's dots" % (100 * d11["off_band"][2]),
               "under %.2f mm, four ways' under %.1fe-15" % (d5["room1"] * 1e3, d5["room4"] * 1e15),
           "(%s in 100)" % ", ".join("%.0f" % (100 * h) for h in d11["hold"]), "2, 6, 12, 20",
               "%d broken copies" % len(CHECKS)]
    for s in say:
        print("ok  " if s in t else "FAIL", s)
        ok &= s in t
    for f in CHECKS:
        print(f.__name__, show(f()[1])[:420])
    return ok


def lean(path):
    src = open(path, encoding="utf8").read()

    def run(x):
        f = tempfile.NamedTemporaryFile("w", suffix=".lean", delete=False, dir=HERE, encoding="utf8")
        f.write(x)
        f.close()
        r = subprocess.run(["/root/sci/bin/lean/lean", f.name], capture_output=True, text=True, timeout=55)
        os.unlink(f.name)
        return r
    r, base = run(src), src.split("/- broken copies")[0]
    bad = re.findall(r"^--BAD (.*)$", src, re.M)
    ref = sum(run(base + "\n" + b + "\n").returncode != 0 for b in bad)
    print("file accepted" if r.returncode == 0 else r.stdout, len(re.findall(r"^theorem ", base, re.M)), "theorems;",
          ref, "of", len(bad), "broken copies refused")
    return r.returncode == 0 and ref == len(bad)


def main():
    a = sys.argv[1:] or ["--selftest"]
    if a[0] in ("--words", "--lint", "--lean"):
        return 0 if (words() if a[0] == "--words" else lint(a[1]) if a[0] == "--lint" else lean(a[1])) else 1
    n, t0 = 0, time.time()
    for f in CHECKS:
        got = bool(f()[0]) if a[0] != "--mutants" else not f(True)[0]
        print(("ok   " if got else "FAIL ") + f.__name__ + ("  broken copy caught" if a[0] == "--mutants" and got else
                                                            "  " + " ".join(f.__doc__.split())[:130]))
        n += got
    print("%s: %d of %d, %.0f s" % (a[0][2:], n, len(CHECKS), time.time() - t0))
    return 0 if n == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
