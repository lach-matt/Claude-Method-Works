#!/usr/bin/env python3
"""leads_1039.py -- item 1039, three leads worked for our own bulk. Own code.
Second reader: CHECK-LEADS-1039.md; its corrections are worked in (L09 to L11, F08 are new; F04 and F07 mended).
  --selftest  all checks        --mutants  one broken copy for each check, each caught by its own check
  --numbers   the numbers on the page that no check prints       --form FILE, --words FILE
Run with python3.11 -B, one thread. One arrangement a sum, held fixed for the sum. Units: c = hbar = 1 in the sums on waves.
Lead 1: L01 to L11 (waves counted).  Lead 2: F01 to F08 (out of balance).  Lead 3: G01 to G08 (gravity from a count)."""
import csv, functools, math, os, sys, time
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal, expm, logm
from scipy.optimize import brentq
from scipy.sparse import coo_matrix, identity
from scipy.sparse.linalg import splu
from scipy.special import ive, jv, kv, yv

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ELL = (.667e-9, 10.607e-6)
HB, KB, CL, GN, EV = 1.054571817e-34, 1.380649e-23, 2.99792458e8, 6.67430e-11, 1.602176634e-19
LP = math.sqrt(HB * GN / CL**3)                     # our Planck length, m
RP = math.sqrt(math.pi)

# ======================================================================================================================
# Lead 1.  A wave's share at a place, weighed by exp(-m^2 s^2): the local count.  d(s) = 4 + 2 s^2 <m^2>, s a length.
# Hidden ways flat to light, pace 1/F, F = 1 + sum |w|/reach; gravity's held wave F^(-p), p = 3/2 in five directions, 3 in eight
# ======================================================================================================================
LG = np.exp(np.linspace(math.log(1e-7), math.log(3e3), 12001))
DL = math.log(LG[1] / LG[0])


@functools.lru_cache(None)
def one_way(z, nu):
    """one wide way, reach 1, at distance z off its sheet: (m, share of each loose wave), exact by Bessel's functions.
    nu = p + 1/2: 2 in five directions, 7/2 for a lone wall in eight"""
    m, u = LG, 1. + z
    def half(k):
        a, b = yv(k, m), jv(k, m)
        return (a * jv(nu, m * u) - b * yv(nu, m * u))**2 / (a * a + b * b)
    with np.errstate(all="ignore"):
        r = half(nu - 1) + half(nu)
    return .5 * m * u * np.nan_to_num(r) * m * DL


def held(z, nu): return (nu - 1) * (1. + z)**(1 - 2 * nu)       # the held wave's share; the room of both sides is 1/(nu - 1)


def dim1(z, s, nu=2., base=4., power=2.):
    """the count at lengths s (told by light from us), one way with a sheet, all the others flat or done with: base"""
    s, r = np.atleast_1d(np.asarray(s, float)), one_way(float(z), nu)
    e = np.exp(-np.outer(s, LG)**2)
    return base + power * s**2 * (e @ (r * LG**2)) / (held(z, nu) + e @ r)


def left(s, nu):
    """what is left of one way at our place, 1 for short waves, 0 for long ones"""
    return dim1(0, s, nu, 0.)[0] if s > 3e-3 else 1 - (nu - .5) * RP * s


def axis(h0, q, far, at=0., fine=.05, full=False):
    def half(at):
        x = [0.]
        while x[-1] < far:
            y = x[-1]
            h = max(h0, q * y)
            if at > 0: h = min(h, max(fine * at, q * abs(y - at)))
            n = y + h
            if at > 0 and y < at and n > at * (1 - 1e-9): n = at
            x.append(n)
        return np.array(x)
    return np.concatenate([-half(0.)[:0:-1], half(at)]) if full else half(at)


def net(xs, slopes, pw):
    """gravity's waves on a product net: H = weighted Laplacian, weight F^(-pw); returns H, weights, cells, places' numbers"""
    n, F = len(xs), lambda c: 1 + sum(s * abs(x) for s, x in zip(slopes, c))
    br = lambda v, i: v.reshape([-1 if j == i else 1 for j in range(n)])
    cells = []
    for x in xs:
        c, h = np.zeros_like(x), np.diff(x)
        c[1:] += h / 2
        c[:-1] += h / 2
        cells.append(c)
    shape = [len(x) for x in xs]
    idx, C = np.arange(int(np.prod(shape))).reshape(shape), 1
    for i, c in enumerate(cells): C = C * br(c, i)
    M = F([br(x, i) for i, x in enumerate(xs)])**-float(pw) * C
    r, I, J, V = 1 / np.sqrt(M.ravel()), [], [], []
    for i, x in enumerate(xs):
        k = F([br((x[1:] + x[:-1]) / 2 if j == i else xs[j], j) for j in range(n)])**-float(pw) / br(np.diff(x), i)
        for j, c in enumerate(cells):
            if j != i: k = k * br(c, j)
        a, b = np.take(idx, range(1, shape[i]), axis=i).ravel(), np.take(idx, range(shape[i] - 1), axis=i).ravel()
        k = np.broadcast_to(k, [shape[j] - (j == i) for j in range(n)]).ravel()
        I += [a, b, a, b]
        J += [a, b, b, a]
        V += [k * r[a]**2, k * r[b]**2, -k * r[a] * r[b], -k * r[a] * r[b]]
    N = M.size
    H = coo_matrix((np.concatenate(V), (np.concatenate(I), np.concatenate(J))), (N, N)).tocsr()
    return H, M, np.broadcast_to(C, M.shape), idx


def share(xs, slopes, at, k, smax=None, pw=6):
    """(m^2, weight) of all waves at a place, the held one put in exactly.  smax: turn the net inside out for long waves"""
    H, M, C, idx = net(xs, slopes, pw)
    i, z = idx[at], np.sqrt(M.ravel())
    z /= np.linalg.norm(z)
    act = lambda v: H @ v
    if smax:
        sig = 1 / smax**2
        lu = splu((H + sig * identity(M.size)).tocsc(), permc_spec="MMD_AT_PLUS_A", diag_pivot_thresh=0., options=dict(SymmetricMode=True))
        act = lu.solve
    v = np.zeros(M.size)
    v[i] = 1
    h = z[i]
    v -= h * z
    size = v @ v
    v /= math.sqrt(size)
    Q, a, b, last, be = [v], [], [], 0 * v, 0.
    for _ in range(k):
        w = act(v) - be * last
        al = w @ v
        w -= al * v
        w -= (w @ z) * z
        if smax:
            for q in Q: w -= (w @ q) * q
        be = math.sqrt(w @ w)
        a.append(al)
        b.append(be)
        last, v = v, w / be
        if smax: Q.append(v)
    th, y = eigh_tridiagonal(np.array(a), np.array(b[:-1]))
    if smax:
        ok = th > 1e-13
        th, y = 1 / th[ok] - sig, y[:, ok]
    return np.r_[0, np.clip(th, 0, None)], np.r_[h * h, size * y[0]**2] / C[at]


def dimn(tw, s, base):
    th, w = tw
    s = np.atleast_1d(np.asarray(s, float))
    e = np.exp(-np.outer(s * s, th))
    return base + 2 * s**2 * (e @ (w * th)) / (e @ w)


def L01(bad=False):
    """one wide way, on our plane: 5 for short waves, 4 for long ones; close up 5 - (3/2) sqrt(pi) s/l, far 4 + l^2/2s^2.  A second
    road: a net of 200 places, no Bessel"""
    near = (5 - dim1(0, 3e-3)[0]) / (1.5 * RP * 3e-3)
    far = (dim1(0, 40.)[0] - 4) * 2 * 1600 * (1 if not bad else 2)
    x = axis(.01, .08, 400.)
    tw = share([x], [1.], (0,), 60, 30., pw=3)
    gap = np.abs(dimn(tw, [.3, 1, 3, 10], 4) - dim1(0, [.3, 1, 3, 10])).max()
    falls = np.diff(dim1(0, np.exp(np.linspace(-5, 4, 200)))).max() < 0
    return falls and abs(near - 1) < .02 and abs(far - 1) < .02 and gap < .01, dict(near=near, far=far, gap=gap)


def L02(bad=False):
    """where it changes, and how sharply, for the depth on our plane"""
    f = lambda t: math.exp(brentq(lambda x: dim1(0, math.exp(x))[0] - t, -7, 5))
    a = {t: f(t) for t in (4.9, 4.5, 4.1)}
    wide = math.log10(a[4.1] / a[4.9])
    return abs(a[4.5] - (.318 if not bad else .5)) < .002 and abs(wide - 1.61) < .01, dict(a, decades=wide)


def L03(bad=False):
    """off our plane, down the depth: the count rises, toward 10 = 2 x 5; exact there: z/2t exp(-z^2/2t) I_2(z^2/2t); four come
    back at 0.75 l e^(e/3) by own metre.  The held wave ends every rise"""
    out, back = {}, {}
    for e in (1, 3, 6, 10):
        z = math.exp(e) - 1
        s = np.exp(np.linspace(math.log(.05 * z), math.log(z + 1) + e / 3 + 2, 500))
        d = dim1(z, s)
        i = int(d.argmax())
        out[e] = d[i]
        back[e] = s[i:][np.argmax(d[i:] < 4.5)] / (1 + z) / math.exp(e / 3)
    z = 1e5
    g = lambda s: z / (2 * s * s) * ive(2 if not bad else 1, z * z / (2 * s * s))        # one-sided, far off the sheet
    s = np.array([.3, 1, 3]) * z
    n = -np.array([math.log(g(x * 1.001) / g(x / 1.001)) / math.log(1.001**2) for x in s]) + 4
    gap = np.abs(n - dim1(z, s)).max()
    return gap < .02 and n[-1] > 9.8 and 9.94 < out[10] < 10 and abs(back[10] - .75) < .01, dict(peak=out, back=back, gap=gap, last=n[-1])


@functools.lru_cache(None)
def crest(n):
    x = axis(.02, .17, 120.)
    return share([x] * n, [1.] * n, (0,) * n, 420)


def L04(bad=False):
    """the walls, alike, at our place: one, two or three take 8 straight to 7, 6, 5.  Three alike never stop at 7 or 6; close up each
    wall through the place takes 3 sqrt(pi) s/a; the held wave's share there is 5/2, 5, 15/2"""
    S = np.exp(np.linspace(math.log(.1), math.log(6), 60))
    D = {n: dimn(crest(n), S, 8 - n) for n in (1, 2, 3)}
    ends = [D[n][-1] - (8 - n) for n in D]
    lone = np.abs(D[1] - dim1(0, S, 3.5, 7.)).max()
    rooms = [crest(n)[1][0] * .5**n * (1 if not bad else 2) for n in D]
    steep = {d: -np.interp(d, D[3][::-1], np.gradient(D[3], np.log10(S))[::-1]) for d in (7, 6)}       # directions lost in a power of ten
    cross = [float(np.interp(-d, -D[3], S)) for d in (7.7, 6.5, 5.3)]
    ok = max(map(abs, ends)) < .05 and lone < .05 and np.allclose(rooms, (2.5, 5, 7.5), rtol=.03) and min(steep.values()) > 1.2 and np.diff(D[3]).max() < 1e-3
    return ok, dict(ends=ends, lone=lone, rooms=rooms, steep=steep, cross=cross)


def L05(bad=False):
    """walls of unlike reach do stop at 7 and 6: from a step of some 300 in reach on.  Far apart each way counts by itself, with one
    less each time (nu 7/2, 3, 5/2); tried on a net with two ways, 1 and 100"""
    R = 300. if not bad else 1.
    d = lambda s: 8 + sum(left(s / a, nu) - 1 for a, nu in ((1, 3.5), (R, 3.), (R * R, 2.5)))
    flat = [min(abs(d(x) - t) for x in np.exp(np.linspace(-3, 2 * math.log(R) + 3, 120))) for t in (7, 6)]
    slow = []
    for t in (7, 6):
        x = brentq(lambda q: d(math.exp(q)) - t, -4, 2 * math.log(R) + 3)
        slow.append(-(d(math.exp(x + .1)) - d(math.exp(x - .1))) / .2 * math.log(10))
    x, y = axis(.05, .12, 4e3), axis(.05, .12, 4e4)
    tw = share([x, y], [1., .01], (0, 0), 70, 300.)
    s = np.array([30., 100., 400.])
    gap = np.abs(dimn(tw, s, 6) - (6 + sum(dim1(0, s / a, nu, 0.) for a, nu in ((1, 3.5), (100, 3.))))).max()
    return max(flat) < .01 and max(slow) < .25 and gap < .05, dict(flat=flat, lost_a_decade=slow, gap=gap)


def L06(bad=False):
    """past a wall the count doesn't read 6 or 7: it climbs.  Law: a bulk of D directions, N sheets that cross, all ways alike far off
    them: 4 + (D + 2 - N).  So 10 in five; past walls in eight 14 with two walls and 12 with three, whichever wall one is past"""
    law = lambda D, N: 4 + D + (2 if not bad else 1) - N
    flat = lambda D, N, open_ways: law(D, N) + open_ways
    got = {}
    for L in (30., 1000.):
        x, y = axis(.2, .12, 60 * L, L, .05, True), axis(.2, .12, 60 * L)
        i, Z = int(np.argmin(abs(x - L))), L * np.exp(np.linspace(0, 3, 30))
        got[L] = (dimn(share([x, y], [1., 1.], (i, 0), 45, 8 * L), Z, 6).max(), dimn(share([x, x], [1., 1.], (i, i), 45, 8 * L), Z, 6).max())
    ok = abs(got[1000.][0] - flat(8, 2, 2)) < .15 and abs(got[1000.][1] - flat(8, 2, 2)) < .15 and flat(8, 3, 1) == 12 and law(5, 1) == 10 and flat(8, 1, 3) == 16
    return ok, dict(got=got)


def L07(bad=False):
    """the eight regions come back by how the count begins to fall: k walls through a place take k x 3 sqrt(pi) s/a; our plane takes
    (3/2) sqrt(pi) s/l from 5, and off it the count climbs.  Tried for two walls: on both, past one, past both"""
    c, step = 3 * RP * (1 if not bad else .5), .01
    u, v = np.arange(-.5, .5001, step), np.arange(0, .5001, step)             # in own metres of the place; a reach is 1
    k = {}
    for name, L1, L2 in (("on both", 0, 0), ("past one", 40., 0), ("past both", 40., 40.)):
        F = 1 + L1 + L2
        xs = [(L + u * F) if L else v * F for L in (L1, L2)]
        at = tuple(len(u) // 2 if L else 0 for L in (L1, L2))
        s = np.array([.04, .08])
        D, free = (dimn(share(xs, [b, b], at, 150), s * F, 6) for b in (1., 0.))       # the same net without walls takes its own fault off
        q = (free - D) / (c * s)
        k[name] = 2 * q[0] - q[1]                                             # carried on to no length at all
    kinds = {(w, p) for w in range(4) for p in (0, 1)}
    return [round(x) for x in k.values()] == [2, 1, 0] and max(abs(x - round(x)) for x in k.values()) < .15 and len(kinds) == 8, k


def L08(bad=False):
    """counted as waves of colour under Lambda instead of by heat: the same plateaus.  And a closed small way is no sheet: its last
    trace dies as a bell, a sheet's as 1/s^2.  A sheet of width t: gravity's hill turns its sign at (t/2) ln(1.6 l/t)"""
    r = one_way(0., 2.)
    def colour(lam):
        k = LG < lam
        a = np.r_[1., r[k]]
        q = lam**2 - np.r_[0., LG[k]]**2
        return 4 * lam**2 * (a * q).sum() / (a * q * q).sum()
    d = [colour(1e3), colour(1e-2 if not bad else 1e2)]
    ring = lambda s: 4 + 2 * s * s * sum(2 * k * k * math.exp(-(k * s)**2) for k in range(1, 99)) / (1 + sum(2 * math.exp(-(k * s)**2) for k in range(1, 99)))
    hill = lambda x, t: 15 / 4 * math.tanh(x / t)**2 / (1 + t * math.log(math.cosh(x / t)))**2 - 1.5 / t / math.cosh(x / t)**2 / (1 + t * math.log(math.cosh(x / t)))
    t = 1e-6
    edge = brentq(lambda x: hill(x, t), t, 60 * t) / t
    say = .5 * math.log(1.6 / t)
    return abs(d[0] - 5) < .01 and abs(d[1] - 4) < .01 and ring(5.) - 4 < 1e-8 < dim1(0, 5.)[0] - 4 and abs(edge - say) < .01, dict(colour=d, edge=edge, say=say)


def L09(bad=False):
    """second reader: three walls, inside the program, past one of them at 1, 3, 10 and 30 reaches by light's count.  The most the count
    comes to there: under eight, 8.8, 10.5, 11.5; twelve only in the limit"""
    top = {}
    for L, h, q, fine, k, far in ((1., .07, .15, .06, 800, 20), (3., .12, .15, .06, 800, 15), (10., .3, .15, .06, 900, 12), (30., .5, .17, .07, 1300, 11)):
        x, y = axis(h, q, far * L, L, fine, True), axis(h, q, far * L)
        S = L * np.exp(np.linspace(math.log(.35), math.log(3.5), 20))
        top[L] = dimn(share([x, y, y], [1.] * 3, (int(np.argmin(abs(x - L))), 0, 0), k), S, 5).max()
    want = {1.: 7.63, 3.: 8.84, 10.: 10.5, 30.: 11.51} if not bad else dict.fromkeys(top, 12.)
    return all(abs(top[L] - want[L]) < .15 for L in top), top


def L10(bad=False):
    """second reader: one wall (reach 1) and the depth (reach R), six directions.  Near the wall a place off our plane climbs again from
    five, one on it doesn't.  Farther past it than R^0.7 neither does: from its top the count comes straight down to four, and no
    wave tells on our plane from off it.  In the record's amounts that begins 26 to 32 folds past a wall"""
    def run(R, w, z):
        Fz = 1 + z / R
        far = 12 * max(w, R * Fz)
        x, hy = axis(.2, .12, far, w, .05, True), .1 * min(R, w)
        y = axis(hy, .12, far, z, .01, True) if z else axis(hy, .12, far)
        S = np.exp(np.linspace(math.log(w), math.log(12 * max(w, R * Fz)), 70))
        d = dimn(share([x, y], [1., 1 / R], (int(np.argmin(abs(x - w))), int(np.argmin(abs(y - z)))), 80, 10 * max(w, R * Fz), pw=4), S, 4)
        d = d[int(d[S < 5 * w].argmax()):]                                   # from its first top on
        return d, (d - np.minimum.accumulate(d)).max()
    near, off = run(1000., 30., 0.)[1], run(1000., 30., 1e4)[1]
    (a, fa), (b, fb) = run(10., 1000., 0.), run(10., 1000., 100.)
    folds = [.7 * math.log(q) for q in (2e16, 5e19)]
    return near < .05 and off > 1 and fa < .05 and (fb < .05) != bad and len(a) == len(b) and np.abs(a - b).max() < .1, dict(near_on=near, near_off=off, far_on=fa, far_off=fb, folds=folds)


def L11(bad=False):
    """second reader: how wide the sky is that n would have if kept: 1.655e26 m over e^folds (record).  It is as narrow as a body at 60
    folds; so four ways over a body's width go down to 60 and 37 folds, not 66 and 37.  And at our place a wave as long as one of the
    bulk's grains (a wall's reach is 1.7 to 3.5 of them, record) counts 6.0 to 5.5 and never eight"""
    sky, own = math.log(1.655e26 / 1.7), [3 * math.log(1.7 / .75 / l) for l in ELL]
    grain = dimn(crest(3), [1 / 3.5, 1 / 1.7], 5)
    deep = [min(sky, o) for o in own] if not bad else own
    return abs(deep[0] - 59.8) < .1 and abs(deep[1] - 36.8) < .1 and 5.4 < grain[1] < grain[0] < 6.1, dict(deep=deep, one_grain=grain)


# ======================================================================================================================
# Lead 2.  How far a thing is from its place's heat state, D = (F - F_eq)/kT, and what holds it there
# ======================================================================================================================
LN2 = math.log(2)


def state(rng, d):
    a = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    r = a @ a.conj().T
    return r / np.trace(r).real


def apart(r, s): return np.trace(r @ (logm(r) - logm(s))).real


def F01(bad=False):
    """D is the free energy above balance over kT, for any state and any energies (the record's 717, 7)"""
    rng, worst = np.random.default_rng(1), 0.
    for _ in range(20):
        h = state(rng, 4) * 5
        b = rng.uniform(.2, 2)
        g = expm(-b * h)
        Z = np.trace(g).real
        r = state(rng, 4)
        free = np.trace(r @ h).real + np.trace(r @ logm(r)).real / b
        worst = max(worst, abs(apart(r, g / Z) - b * (free + (1 if not bad else -1) * math.log(Z) / b)))
    return worst < 1e-9, dict(worst=worst)


def F02(bad=False):
    """any step that leaves the heat state as it is brings D down or leaves it; where that state moves, D may climb unfed.  Steps:
    random quantum channels.  Then a sky that cools: D climbs from nought with nobody feeding"""
    rng, up, free = np.random.default_rng(2), 0, 0
    for _ in range(60):
        K = [rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)) for _ in range(3)]
        w, u = np.linalg.eigh(sum(k.conj().T @ k for k in K))
        root = u @ np.diag(w**-.5) @ u.conj().T
        K = [k @ root for k in K]
        step = lambda r: sum(k @ r @ k.conj().T for k in K)
        s = state(rng, 3)
        other = s
        for _ in range(400 if not bad else 0): s = step(s)
        s = (s + s.conj().T) / 2
        r = state(rng, 3)
        up += apart(step(r), s) > apart(r, s) + 1e-9
        free += apart(step(r), other) > apart(r, other)
    e, k0, p, T, dt, D = 1., 1., 1 / (1 + math.exp(1 / 2.)), 2., 1e-3, []
    for i in range(20000):
        T = 2. * math.exp(-i * dt / 4)
        q = 1 / (1 + math.exp(e / T))
        p += dt * k0 * math.exp(-1 / T) * (q - p)
        D.append(p * math.log(p / q) + (1 - p) * math.log((1 - p) / (1 - q)))
    return up == 0 and free > 0 and D[-1] > 1 > 1e-9 > D[0], dict(up=up, moved=free, cooling=(D[0], D[-1]))


def F03(bad=False):
    """what n has to give: power >= kT x the pace at which D would fall by itself; quick, even-handed feeding comes as near as one
    likes.  Random nets of six states (print: 1703.04722, eq. 13)"""
    rng, least, near = np.random.default_rng(3), 9., 9.
    for _ in range(300):
        n = 6
        E, B = rng.normal(size=n), rng.exponential(size=(n, n))
        B = (B + B.T) / 2
        W = np.exp(-(B + np.maximum(E[:, None], E[None]) - E[None]))      # W[i, j]: from j to i, in step with heat's law
        np.fill_diagonal(W, 0)
        g = np.exp(-E)
        g /= g.sum()
        p = rng.dirichlet(np.ones(n))
        flow = W * p[None] - (W * p[None]).T
        fall = -(flow.sum(1) @ np.log(p / g))                             # -dD/dt, unfed
        for fast in (1., 1e5):
            # feeding along a ring of all states that carries back just what runs off
            need = -flow.sum(1)                                           # net gain each state must get
            J = np.cumsum(need)                                           # current from i to i+1 is minus the sum so far
            J = -J + J.mean()
            sym = fast * rng.uniform(.5, 1, n)
            i, j = np.arange(n), (np.arange(n) + 1) % n
            a, b = sym + np.maximum(J, 0), sym + np.maximum(-J, 0)        # a: i to j, b: back; each is a rate times a share
            cost = (J * np.log(a / b)).sum() + fall * (1 if not bad else .5)
            if fast == 1.: least = min(least, cost / fall)
            else: near = min(near, cost / fall)
    return least >= 1 and abs(near - 1) < 1e-3, dict(least=least, near=near)


def things():
    """estimates. name: (free energy above balance J, warmth K, loss W unfed, its slowest own step s, what runs out first J)"""
    body = .022 * 7e4**.75                                     # W, READ 1806.11184, p. 16
    flame = 3.6e-6 / 3 * 43e6                                  # W, READ 2207.02019, fig. 8 (three candles in air, 3.6 mg/s); 43 kJ/g recalled
    kT = KB * 310
    cell = 220 * 1.6e9 * kT / 1200                             # W, READ 1209.1179, p. 3: 220 n_pep in 20 minutes
    gas = 77e-6 * 1.2e-6 / 1.2e-6                              # m^3/s of hot gas through a candle's flame (estimate)
    return {"body": (7000 * 7e4, 310., body, 1., 200 * body),                 # 7000 J/g READ there; air for 200 s (LAW-1031)
            "cell": (.3e-12 * 2e4, 310., cell, 1200., .3e-12 * 2e4),          # 0.3 pg dry READ; 20 kJ/g recalled
            "flame": (flame * 1e-6 / gas, 293., flame, .1, flame * 1e-6 / gas),        # 1 cm^3 of flame; flickers at 10 Hz READ
            "candle in its air": (.05 * 43e6, 293., flame, .1, .05 * 43e6),
            "body stopped by cold, 77 K": (7000 * 7e4, 77., 0., math.inf, 7000 * 7e4)}


def F04(bad=False):
    """the numbers, in bits; a body's falls short of its README's floor (717, 7: 1.3 to 2.3e5 J) by nothing; starving as a second road.
    Second reader: the last column has one number for each reserve and each step asked.  A cell by the body's rule (what runs out first,
    its ATP: 10 micromol a gram, recalled, at 50 kJ a mol) has 1e-4 of a division; one candle alone doesn't flicker in our air (READ,
    2207.02019, p. 5), so its tenth of a second is that of candles in a bundle"""
    out = {}
    for k, (F, T, P, tau, first) in things().items():
        b = KB * T * LN2
        out[k] = dict(bits=F / b, a_second=P / b, lasts=F / P if P else math.inf, first=first / P if P else math.inf,
                      reserve=first / P / tau if P else math.inf)
    out["cell, by what runs out first"] = dict(first=.3e-12 * 1e-5 * 50e3 / things()["cell"][2], reserve=.3e-12 * 1e-5 * 50e3 / things()["cell"][2] / 1200)
    o = out["body"]
    days = o["lasts"] / 86400 * (1 if not bad else 10)
    return 40 < days < 80 and 1e29 < o["bits"] < 3e29 and out["flame"]["reserve"] < 1 < out["body"]["reserve"] and things()["body"][0] > 2.3e5, out


def F05(bad=False):
    """warm or stopped by cold: one list, more bits when cold (T falls), and no pace.  So D doesn't tell them apart, its pace does"""
    t = things()
    warm, cold = t["body"], t["body stopped by cold, 77 K"]
    d = lambda q: q[0] / (KB * q[1])
    hop = math.exp(-(50e3 / 8.314) * (1 / 77 - 1 / 310))        # a 50 kJ/mol step, cold beside warm
    return d(cold) / d(warm) > (4 if not bad else 5) and hop < 1e-25, dict(ratio=d(cold) / d(warm), hop=hop)


def F06(bad=False):
    """grains x times as heavy: D, its pace by own clock, and reserve over step stay; power goes as x^2, per area as x^4"""
    F, T, P, tau, first = things()["body"]
    worst = 0
    for x in (1e-3, 7., 5e3):
        G = (F * x, T * x, P * x**(2 if not bad else 1), tau / x, first * x)
        worst = max(worst, abs(G[0] / G[1] / (F / T) - 1), abs(G[2] / G[1] * G[3] / (P / T * tau) - 1), abs(G[4] / G[2] / G[3] / (first / P / tau) - 1))
    return worst < 1e-9, dict(worst=worst)


def F07(bad=False):
    """is FED in the nine?  (second reader: not in STOCK as a count of cores and electrons, see F08)  A place with a body's air for 200 s and no more: all nine hold for a second's behaviour, and it goes out
    after 200 s.  Reserve under one own step: the thing can't even begin without being fed (the flame)"""
    nine = dict.fromkeys("STOCK JOIN WAYS WHOLE LAST LIGHT STAND TIME PACE".split(), True)
    o = F04()[1]
    gate = {k: v["reserve"] >= 1 for k, v in o.items()}
    lives = o["body"]["first"] if not bad else math.inf
    return all(nine.values()) and lives < 1e4 and gate["body"] and gate["cell"] and not gate["flame"] and gate["candle in its air"], dict(gate=gate, lives=lives)


def F08(bad=False):
    """second reader: STOCK as a count of cores and electrons doesn't hold feeding: sugar with its air and the ash of it have one count,
    and only the first has anything to give (2870 kJ a mol, recalled).  So STOCK takes feeding in by a change of its words, no find"""
    def cores(things): return {k: sum(n * m.get(k, 0) for n, m in things) for k in "CHO"}
    food, ash = [(1, dict(C=6, H=12, O=6)), (6, dict(O=2))], [(6, dict(C=1, O=2)), (6 if not bad else 5, dict(H=2, O=1))]
    return cores(food) == cores(ash), dict(food=cores(food), ash=cores(ash))


# ======================================================================================================================
# Lead 3.  Gravity's strength from a count of waves down to a shortest length.  s0: the cut, a length squared
# ======================================================================================================================
def ball_sum(kind, n, t):
    """the sum of exp(-t x eigenvalue) on a round ball's skin of n ways, radius 1"""
    l, S = 0, 0.
    while True:
        if kind == "plain": g, e = (2 * l + n - 1) * math.factorial(l + n - 2) // (math.factorial(l) * math.factorial(n - 1)) if l else 1, l * (l + n - 1)
        elif kind == "half": g, e = 2 * 2**(n // 2) * math.comb(l + n - 1, l), (l + n / 2)**2
        else:
            g = l * (l + n - 1) * (2 * l + n - 1) * math.factorial(l + n - 3) // (math.factorial(n - 2) * math.factorial(l + 1)) if l else 0
            e = (l + 1) * (l + n - 2)
        q = g * math.exp(-t * e)
        S += q
        l += 1
        if l > 20 and q < 1e-13 * S: return S


@functools.lru_cache(None)
def weight(kind, n):
    """a kind's weight in the count of gravity, in sixths of a plain number's, found from the ball and not from a table"""
    vol, t = 2 * math.pi**((n + 1) / 2) / math.gamma((n + 1) / 2), np.linspace(.01, .06, 9) * 4 / n
    y = []
    for x in t:
        K = ball_sum(kind, n, x) if kind != "light" else ball_sum("light", n, x) - ball_sum("plain", n, x) - 1
        y.append(K * (4 * math.pi * x)**(n / 2) / vol)
    c = np.polynomial.polynomial.polyfit(t, y, 6)[1] / (n * (n - 1))
    return 6 * c * (-1 if kind == "half" else 1)


def G01(bad=False):
    """weights, from the ball: plain +1; a Dirac kind +2 in four, +8 in eight; light D - 8: -4 in four and nought in eight"""
    w = {(k, n): weight(k, n) for k in ("plain", "half", "light") for n in (4, 8)}
    want = {("plain", 4): 1, ("plain", 8): 1, ("half", 4): 2, ("half", 8): 8, ("light", 4): -4, ("light", 8): 0 if not bad else -4}
    return all(abs(w[k] - want[k]) < .02 for k in want), {f"{a} {b}": round(float(v), 3) for (a, b), v in w.items()}


def known(hands=45, tie=0., touch=True):
    """our known kinds in sixths: four plain numbers of the Higgs field, tied to the bend by `tie`; hands of spin 1/2; 12 kinds of light,
    with or without the part by which each touches the bend"""
    return 4 * (1 - 6 * tie) + hands - (4 if touch else -2) * 12


def G02(bad=False):
    """the sum hangs on a hair: +1; +4 with the neutrinos' other hands; nought at a tie of 1/24, -3 at 1/6; 73 if light counts by its
    ways alone"""
    got = known(), known(48), known(tie=1 / 24), known(tie=1 / 6), known(touch=bad)
    return np.allclose(got, (1, 4, 0, -3, 73)), dict(got=got)


def cut(N): return math.sqrt(N / (12 * math.pi))                # the cut's length in our Planck lengths, if the count were all of it


def G03(bad=False):
    """one Dirac kind: G = 3 pi/(f2 L^2) in four, 12 pi^3/(f6 L^6) in eight (by a soft cut f); by a sharp cut 6 pi s0.  Two roads"""
    D4, D8 = (16 * math.pi) * (4 / 12) / (4 * math.pi)**2, (16 * math.pi) * (16 / 12) / (4 * math.pi)**4
    four, eight = 1 / D4, 1 / D8
    sharp = 1 / (2 / (12 * math.pi))                            # two sixths, by the sum over ds/s^2 from s0 on
    return abs(four / (3 * math.pi) - 1) < 1e-12 and abs(eight / (12 * (1 if not bad else 2) * math.pi**3) - 1) < 1e-12 and abs(sharp / (6 * math.pi) - 1) < 1e-12, \
        dict(planck_over_cut4=math.sqrt(four), grain_over_cut8=eight**(1 / 6), sharp=sharp)


def per_way(D): return 16 * math.pi / 12 * (4 * math.pi)**(-D / 2) / (D / 2 - 1)      # 1/G for one plain number, cut s0 = 1


def G04(bad=False):
    """two accounts, one number: the count over all hidden motions, cut at the same own length at every depth, is the bulk's count
    times the room.  A ring, then a depth with a pace"""
    L = 300.
    tower = quad(lambda s: L / math.sqrt(4 * math.pi * s) * (1 + 2 * sum(math.exp(-(L * k)**2 / (4 * s)) for k in (1, 2))) / s**2, 1, np.inf)[0] / (12 * math.pi)
    ring = tower / (L * per_way(5))
    deep = 2 * quad(lambda z: quad(lambda q: math.sqrt(q / (4 * math.pi)), 0, (1 + z)**(-2. if not bad else 0))[0], 0, np.inf if not bad else 50)[0] / (12 * math.pi)
    return abs(ring - 1) < 1e-2 and abs(deep / per_way(5) - 1) < 1e-6, dict(ring=ring, deep_over_room=deep / per_way(5))


def own_part(N, length): return N * (LP / length)**2 / (12 * math.pi)        # what our plane's kinds add, as a part of 1/G, cut there


def G05(bad=False):
    """how big a part our own kinds can be: cut where our plane is thick, next to nothing; all of it only with a cut of 0.16 Planck
    lengths, under the bulk's least length"""
    part = {(N, t): own_part(N, t) for N in (1, 73) for t in (3.4e-23, 4.3e-21, 1e-19)}
    full = [cut(N) for N in (1, 4, 73)]
    one = [math.sqrt(N * 100 / (12 * math.pi)) for N in (1, 73)]                # cut in Planck lengths that leaves 1 in 100
    return max(part.values()) < 1e-24 and abs(own_part(1, full[0] * LP) - 1) < 1e-9 and full[0] < (.2 if not bad else .1), dict(part={f"{a}, {b:g}": v for (a, b), v in part.items()}, full=full, one_in_100=one)


def G06(bad=False):
    """if our plane's own kinds were a part f of 1/G, a balance would read l sqrt(1 - f): the roof on l goes up.  Gravity's answer at our
    plane with a term of its own, by waves"""
    def lean(b, p=1e-3): return (p * p * (1 + b) / (2 * p * kv(1, p) / kv(2, p) + b * p * p) - 1)
    out = {}
    for f in (.1, .5, .9):
        b = f / (1 - f)
        out[f] = lean(b) / lean(0.) / (1 - f) * (1 if not bad else 1 + f)
    return all(abs(v - 1) < 1e-3 for v in out.values()), dict(out=out, roof=[ELL[1] * 1e6 / math.sqrt(1 - f) for f in (.01, .5, .9)])


def sky(N, s0): return abs(N) / (64 * math.pi**2 * s0**2)                       # energy of empty space by the same count, Planck units


DARK = 2.25e-3**4 / 1.220890e28**4                                              # measured, Planck units (2.25 meV; record)


def G07(bad=False):
    """the same count's energy in empty space: 28 ways of whole turn less 90 of half turn; over what is measured"""
    N = 4 + 24 - 90 if not bad else 0
    top = sky(N, cut(1)**2) / DARK
    grain = sky(N, (5.5e-20 / per_way(8)**(-1 / 6) / LP)**2) / DARK
    return 1e124 < top < 1e126 and 1e58 < grain < 1e64, dict(planck=top, grain=grain)


def G08(bad=False):
    """in the bulk the same energy is no trouble: it asks for a bend.  N plain kinds: bend length 3.06 cuts inward, whatever N; in
    grains 0.60 N^(1/6).  The sign hangs on the kinds and on how one cuts"""
    G, e = 1 / per_way(8), -1 / (2 * (4 * math.pi)**4 * 4)
    lam = 8 * math.pi * G * e * (1 if not bad else -1)
    if lam > 0: return False, {}
    L = math.sqrt(21 / -lam)
    return abs(L - 3.055) < .01, dict(bend_in_cuts=L, grain_in_cuts=G**(1 / 6), bend_in_grains=L / G**(1 / 6), twenty=L / G**(1 / 6) * 20**(1 / 6))


CHECKS = [L01, L02, L03, L04, L05, L06, L07, L08, L09, L10, L11, F01, F02, F03, F04, F05, F06, F07, F08, G01, G02, G03, G04, G05, G06, G07, G08]


def show(v):
    if isinstance(v, dict): return "{" + ", ".join(f"{k}: {show(x)}" for k, x in v.items()) + "}"
    if isinstance(v, (list, tuple, np.ndarray)): return "(" + ", ".join(show(x) for x in v) + ")"
    return f"{v:.4g}" if isinstance(v, (float, np.floating)) else str(v)


def selftest(quiet=False):
    bad = 0
    for f in CHECKS:
        t = time.time()
        ok, d = f()
        bad += int(not ok)
        print(f"{'ok  ' if ok else 'FAIL'} {f.__name__} {time.time() - t:4.1f} s  {show(d)[:600]}")
    print(f"{len(CHECKS) - bad} of {len(CHECKS)}")
    return bad


def mutants():
    missed = 0
    for f in CHECKS:
        try: ok = f(True)[0]
        except Exception as e: ok = False
        missed += int(ok)
        print("caught" if not ok else "MISSED", f.__name__)
    print(f"{len(CHECKS) - missed} of {len(CHECKS)} broken copies caught")
    return missed


def numbers():
    """the page's numbers that no check prints"""
    o = {}
    a = L02()[1]
    o["lengths at 4.9, 4.5, 4.1, m, for both l"] = [[a[d] * l for d in (4.9, 4.5, 4.1)] for l in ELL]
    o["count at 52 um, largest l"] = dim1(0, 52e-6 / ELL[1])[0]
    o["count at 1e-10 m, both l"] = [4 + left(1e-10 / l, 2.) for l in ELL]
    x = .02
    up = 3 * RP * 3 * x + (6 * 9 + 12.5 * 3) * x * x                       # the record's close-up sum (POINTS36-983), three walls, s = 0.02 a
    o["count at 0.02 a"] = 8 - (3 * RP * 3 * x + 2 * (6 * 9 + 12.5 * 3) * x * x) / (1 + up)
    o["folds where four ways still reach 1.7 m, and where a kept sky is no wider than that"] = [3 * math.log(1.7 / .75 / l) for l in ELL], math.log(1.655e26 / 1.7)
    o["our plane's own place, in its widths"] = [[.5 * math.log(1.6 * l / t) for t in w] for l, w in zip(ELL, ((3.4e-23, 1e-19), (4.3e-21, 1e-19)))]
    body = things()["body"]
    o["power at 2.3, W"] = [body[2] * x * x for x in (5600, 9100)]
    o["bits off balance for each bit of a body's README"] = F04()[1]["body"]["bits"] / 1.4e28
    o["sets of waves in our own room, at most"] = 12 * math.pi * (5.5e-20 * per_way(8)**(1 / 6) / LP)**2
    o["plain kinds for a bend of 1 and 2 grains"] = [(b / G08()[1]["bend_in_grains"])**6 for b in (1, 2)]
    o["cut at the largest grain, m"] = 5.5e-20 * per_way(8)**(1 / 6)
    for k, v in o.items(): print(k, show(v))


def form(path):
    lines = open(path, encoding="utf-8").read().split("\n")
    if lines[-1] == "": lines.pop()
    plain = [l for l in lines if not l.startswith("|")]
    wide = [i + 1 for i, l in enumerate(lines) if not l.startswith("|") and len(l) > 121]
    print("lines beside tables", len(plain), "of", len(lines), "| too wide:", wide)
    return bool(wide) or len(plain) > 110


def words(path):
    """every old text of the .tsv's word rows stands just once in its file"""
    dock, bad = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/", 0
    for r in csv.DictReader(open(path, encoding="utf-8"), delimiter="\t"):
        if r["kind"] != "word": continue
        p = r["where"] if r["where"].startswith("/") else dock + r["where"]
        n = open(p, encoding="utf-8").read().count(r["old"].replace("⏎", "\n"))
        bad += n != 1
        print(n, r["where"], r["old"][:60])
    return bad


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]
    sys.exit({"--selftest": selftest, "--mutants": mutants, "--numbers": numbers, "--form": lambda: form(a[1]), "--words": lambda: words(a[1])}[a[0]]() and 1)
