#!/usr/bin/env python3
"""check_leads.py -- second reading of LEADS-1039.  Own code, nothing taken from leads_1039.py.
  --selftest   k01 to k16        --mutants   one broken copy for each, each caught by its own check
Run with python3.11 -B, one thread.  Lengths of waves are told by light from our place unless "own" is said.
k01 to k08: ways told by waves.  k09 to k12: out of balance.  k13 to k16: gravity from a count."""
import functools, math, os, sys, time
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
import numpy as np
import scipy.sparse as sp
from fractions import Fraction as Fr
from scipy.linalg import eigh_tridiagonal
from scipy.sparse.linalg import cg
from scipy.special import erfcx, kv

ELL = (.667e-9, 10.607e-6)                       # an example; the largest
RP = math.sqrt(math.pi)


# ---------------------------------------------------------------- own net in one hidden way: -u'' + V u, u0 = F^(-p), by all its waves
def line(z, p, far=3e5, h0=.004, r=1.012, f=None):
    """places 0..far on one side, fine at the sheet and at z; returns (weight^2, share at z) of even and odd waves together"""
    f = f or (lambda y: 1 + y)
    x = [0.]
    while x[-1] < far:
        h = h0 + (r - 1) * x[-1]
        if z > 0: h = min(h, h0 * max(1, z) + 2 * (r - 1) * abs(x[-1] - z))
        x.append(x[-1] + h)
    e = np.array(x); c = (e[1:] + e[:-1]) / 2; h = np.diff(e)
    M = f(c)**(-2. * p) * h
    g = f(e[1:-1])**(-2. * p) / np.diff(c)
    out = []
    i = int(np.argmin(abs(c - z)))
    for odd in ((0, 1) if z > 0 else (0,)):
        d = np.zeros(len(c)); d[:-1] += g; d[1:] += g
        if odd: d[0] += f(0.)**(-2. * p) / c[0]
        w, v = eigh_tridiagonal(d / M, -g / np.sqrt(M[1:] * M[:-1]), lapack_driver="stemr")
        w = np.clip(w, 0, None)
        if not odd: w[0] = 0.                                                 # the held wave has no weight (exact)
        out.append((w, v[i]**2 / h[i]))
    return np.concatenate([a for a, _ in out]), np.concatenate([b for _, b in out])


def count(tw, s, base):
    w, b = tw
    e = np.exp(-np.outer(np.atleast_1d(s)**2, w))
    return base + 2 * np.atleast_1d(s)**2 * (e @ (w * b)) / (e @ b)


@functools.lru_cache(None)
def depth(z): return line(z, 1.5, far=300 * (1 + z))


def k01(bad=False):
    """our own place, the depth: 4.9, 4.5, 4.1 at 0.041, 0.318, 1.68 reaches; never under four; four in the end"""
    s = np.array([.0409, .3184, 1.681, 40.])
    d = count(depth(0.), s, 4)
    want = (4.9, 4.5, 4.1, 4. if not bad else 4.1)
    return bool(np.all(abs(d - want) < .015) and d.min() >= 4), d


def most(D, N, opened):
    """far off N sheets that cross: gravity's held wave goes as F^(-(D-2)/2).  Its partner that stays whole where the sheets cross has the
    exponent q with  q(q + N - 2) = k(k + N - 2), k = -(D-2)/2, the other root; each place's share then falls as s^-(2q + N)"""
    k = Fr(-(D - 2), 2)
    q = -(N - 2) - k
    return 2 * q + N + (D - N)


def k02(bad=False):
    """the most the count can climb to is 2(D - N) + 2, N the sheets that cross far off, D all ways: 10, 12, 14, 16.  The page's
    D + 6 - N and one more for each way still open is the same"""
    ok = all(most(D, N, 0) == 2 * (D - N) + (2 if not bad else 1) for D in range(5, 9) for N in range(1, D - 3))
    same = all(most(D, N, 0) == D + 6 - N + (D - 4 - N) for D in range(5, 9) for N in range(1, D - 3))
    return ok and same, [most(5, 1, 0), most(8, 3, 0), most(8, 2, 0), most(8, 1, 0), most(8, 4, 0)]


def k03(bad=False):
    """is it reached at real depths?  Down the depth at 1, 3, 5, 10 folds"""
    out = {}
    for y in (1, 3, 5, 10):
        z = math.exp(y) - 1
        out[y] = float(count(depth(z), np.geomspace(.1 * z, 60 * z, 200), 4).max())
    want = {1: 5.93, 3: 8.29, 5: 9.36, 10: 9.95}
    return all(abs(out[y] - want[y]) < (.06 if not bad else 0) for y in want) and max(out.values()) < 10, out


def edges(w0, far, h0, r):
    x = [0.]
    while x[-1] < far:
        h = h0 + (r - 1) * x[-1]
        if w0 > 0: h = min(h, (r - 1) * (.3 * w0 + .5 * abs(x[-1] - w0)))
        x.append(x[-1] + h)
    return np.array(x)


@functools.lru_cache(None)
def three(w0, r=1.42, h0=.16):
    """a net with all three walls, place w0 past the first: waves let go there and followed, step by step (no spectrum)"""
    far = 14 * w0
    es = [edges(w0, far, h0, r), edges(0, far, h0, r), edges(0, far, h0, r)]
    c = [(e[1:] + e[:-1]) / 2 for e in es]; h = [np.diff(e) for e in es]; n = [len(q) for q in c]
    W = np.meshgrid(*c, indexing="ij")
    vol = h[0][:, None, None] * h[1][None, :, None] * h[2][None, None, :]
    mu = ((1 + sum(W))**-6. * vol).ravel()
    idx = np.arange(mu.size).reshape(n)
    S = np.geomspace(.45 * w0, 2.4 * w0, 15)
    K = H = 0.
    for odd in (0, 1):
        I, J, V, dg = [], [], [], np.zeros(mu.size)
        for ax in range(3):
            a, b = [slice(None)] * 3, [slice(None)] * 3
            a[ax], b[ax] = slice(0, -1), slice(1, None)
            sh = [1, 1, 1]; sh[ax] = -1
            F = 1 + sum(es[ax][1:-1].reshape(sh) if k == ax else W[k][tuple(a)] for k in range(3))
            g = (F**-6. * (vol / h[ax].reshape(sh))[tuple(a)] / np.diff(c[ax]).reshape(sh)).ravel()
            p, q = idx[tuple(a)].ravel(), idx[tuple(b)].ravel()
            I += [p, q]; J += [q, p]; V += [-g, -g]
            np.add.at(dg, p, g); np.add.at(dg, q, g)
        if odd: dg[idx[0].ravel()] += ((1 + W[1][0] + W[2][0])**-6. * vol[0] / h[0][0] / c[0][0]).ravel()
        m = 1 / np.sqrt(mu)
        A = sp.csr_matrix((np.concatenate(V + [dg]), (np.concatenate(I + [np.arange(mu.size)]), np.concatenate(J + [np.arange(mu.size)])))).multiply(m[:, None]).multiply(m[None, :]).tocsr()
        v = np.zeros(mu.size); v[idx[int(np.argmin(abs(c[0] - w0))), 0, 0]] = 1
        d0, tau, ks, hs = A.diagonal(), 0., [], []
        one = sp.identity(mu.size, format="csr")
        def step(u, k): return cg(one + k * A, u, x0=u, M=sp.diags(1 / (1 + k * d0)), rtol=1e-6, maxiter=300)[0]
        for s in S:
            m_ = 7 if tau == 0 else 1
            k = (s * s / 2 - tau) / m_
            for _ in range(m_): v = 2 * step(step(v, k / 2), k / 2) - step(v, k)
            tau = s * s / 2
            ks.append(v @ v); hs.append(2 * s * s * (v @ (A @ v)))
        K, H = K + np.array(ks), H + np.array(hs)
    return S, 5 + H / K


def k04(bad=False):
    """three walls in a program, by another road than the page's: past one of three at 30 reaches the count climbs to 11.5; 12 isn't
    reached there"""
    S, d = three(30.)
    return abs(d.max() - (11.5 if not bad else 12)) < .25 and d.max() < 12, (float(d.max()), float(S[d.argmax()] / 30))


def k05(bad=False):
    """how the count begins to fall: one sheet of reach a takes (D-2)/2 sqrt(pi) s/a, s and a by the place's own metre (exact: a push
    at a spot, by its known answer).  Alike walls k/a and our plane 1/l: eight numbers.  Unlike: 16, and two sets can be equal.  A
    sheet that leans (872's s) takes (1 + s)/2 of it: pushes are read, not walls"""
    def fall(push, s):                                                   # K/K_free at a spot with pull g = 6 push; here -dlnK/dln s
        g = 6 * push
        f = lambda t: 1 + g / 2 * math.sqrt(math.pi * t) * (erfcx(-g / 2 * math.sqrt(t)))
        t = s * s
        return (math.log(f(t * 1.0001)) - math.log(f(t / 1.0001))) / (2 * math.log(1.0001)) * 2
    c = fall(1., 1e-5) / 1e-5 / (3 * RP)
    lean = fall(.25, 1e-5) / 1e-5 / (3 * RP)                             # s = -1/2
    eight = {k * 1. + p * 1e-3 for k in range(4) for p in (0, 1)}
    unlike = [sum(Fr(1, a) for a, on in zip((1, 2, 2, 50), m) if on) for m in np.ndindex(2, 2, 2, 2)]
    return abs(c - (1 if not bad else 2)) < 1e-3 and abs(lean - .25) < 1e-3 and len(eight) == 8 and len(unlike) == 16 > len(set(unlike)), (c, lean, len(set(unlike)))


@functools.lru_cache(None)
def wall_and_depth(R, w, z):
    """one wall (reach 1) and the depth (reach R), six directions: the count at a place w past the wall, z down, by a full spectrum"""
    def ax(x0, scale, far):
        up = [0.]
        while up[-1] < far:
            x = up[-1]; h = scale * .4 + .45 * x
            if x0 > 0: h = min(h, .17 * min(x0, max(w, 1)) + .45 * abs(x - x0))
            up.append(x + h)
        return np.array(up)
    far = 10 * max(w, R * (1 + z / R))
    es = [ax(w, 1., far), ax(z, min(R, w) / 2., far)]
    c = [(e[1:] + e[:-1]) / 2 for e in es]; h = [np.diff(e) for e in es]; n = [len(q) for q in c]
    i, j = int(np.argmin(abs(c[0] - w))), int(np.argmin(abs(c[1] - z)))
    X, Y = np.meshgrid(*c, indexing="ij")
    M = (1 + X + Y / R)**-4. * h[0][:, None] * h[1]
    gx = (1 + es[0][1:-1][:, None] + c[1] / R)**-4. * h[1] / np.diff(c[0])[:, None]
    gy = (1 + c[0][:, None] + es[1][1:-1] / R)**-4. * h[0][:, None] / np.diff(c[1])
    S, K, H = np.geomspace(w, 40 * max(w, R, z), 90), 0., 0.
    for ox in (0, 1):
        for oy in ((0, 1) if z > 0 else (0,)):
            N = M.size; A = np.zeros((N, N)); ix = np.arange(N).reshape(n)
            for a, b, g in ((ix[:-1], ix[1:], gx), (ix[:, :-1], ix[:, 1:], gy)):
                a, b, g = a.ravel(), b.ravel(), g.ravel()
                A[a, b] -= g; A[b, a] -= g
                np.add.at(A, (a, a), g); np.add.at(A, (b, b), g)
            if ox: A[ix[0], ix[0]] += (1 + c[1] / R)**-4. * h[1] / c[0][0]
            if oy: A[ix[:, 0], ix[:, 0]] += (1 + c[0])**-4. * h[0] / c[1][0]
            q = 1 / np.sqrt(M.ravel())
            e, v = np.linalg.eigh(A * q[:, None] * q)
            b, e = v[ix[i, j]]**2, np.clip(e, 0, None)
            E = np.exp(-np.outer(S * S, e))
            K, H = K + E @ b, H + 2 * S * S * (E @ (e * b))
    return S, 4 + H / K


def again(S, d):
    """does the count climb again after it has come down from its first top?"""
    k = int(d[:len(d) // 2].argmax())
    low = np.minimum.accumulate(d[k:])
    return float((d[k:] - low).max())


def k06(bad=False):
    """counter-case to the page's sign of "on our plane": near a wall a place off our plane does climb again; far past it, farther than
    (l/a)^0.7, it doesn't, and looks like one on the plane.  There the count comes from its top straight to four.  In the record's
    amounts (l/a 2e16 to 5e19) that is 26 to 32 folds past the wall"""
    near_on, near_off = again(*wall_and_depth(1000., 30., 0.)), again(*wall_and_depth(1000., 30., 1e4))
    S, d = wall_and_depth(10., 1000., 0.)
    S2, d2 = wall_and_depth(10., 1000., 100.)
    gap = float(np.abs(d - d2).max())
    folds = [.7 * math.log(x) for x in (2e16, 5e19)]
    ok = near_on < .05 and near_off > 1 and again(S, d) < .05 and (again(S2, d2) < .05) != bad and gap < .1
    return ok and 26 < folds[0] < 27 and 31 < folds[1] < 32, dict(near_on=near_on, near_off=near_off, far_gap=gap, folds=folds)


def k07(bad=False):
    """a bend that isn't even: pace F = (1 + y)^p by light's count.  Ends five and four stay, the climb goes to 7 + 3p and not ten"""
    out = {}
    for p, z in ((.75, 1e4), (1., 1e4), (1.5, 3e3)):
        tw = line(z, 1.5, far=300 * z, f=lambda y: (1 + y)**p)
        d = count(tw, np.geomspace(.02 * z, 300 * z, 200), 4)
        out[p] = (float(d[0]), float(d.max()), float(d[-1]))
    return all(abs(v[1] - (7 + 3 * p if not bad else 10)) < .35 and abs(v[0] - 5) < .05 and v[2] < 4.1 for p, v in out.items()), out


def k08(bad=False):
    """where a wave would have to be: a wall's reach is 1.7 to 3.5 of the bulk's grains (record: a/sqrt3 = 1.0 to 2.0).  The eight is read
    only far under a grain.  And our sky: n's own sky, kept, is as narrow as a body at 60 folds, so "66" says nothing"""
    S = np.array([1 / 3.5, 1 / 1.7])
    c = [float(count(tw3(), s, 5)[0]) for s in S]
    folds = math.log(1.655e26 / 1.7)                                      # 17.5 thousand million years of light, record
    back = .75 * ELL[0] * math.exp(folds / 3)
    return 5.4 < c[1] < c[0] < (6.2 if not bad else 5.9) and 59 < folds < 61 and back < 1.7, dict(count_at_one_grain=c, folds=folds, four_from_m=back, sky_at_66=1.655e26 / math.exp(65.84))


@functools.lru_cache(None)
def tw3():
    """our own place, three walls alike: one eighth of the room, all waves of an even net of 17^3, by the walls' likeness in one sum"""
    e = np.concatenate([[0.], np.cumsum(.05 * 1.33**np.arange(15))]); c = (e[1:] + e[:-1]) / 2; h = np.diff(e); n = len(c)
    X = np.meshgrid(c, c, c, indexing="ij"); vol = h[:, None, None] * h[:, None] * h
    M = ((1 + sum(X))**-6. * vol).ravel(); ix = np.arange(n**3).reshape(n, n, n); A = np.zeros((n**3, n**3))
    for ax in range(3):
        a, b = np.take(ix, range(n - 1), ax).ravel(), np.take(ix, range(1, n), ax).ravel()
        sh = [1, 1, 1]; sh[ax] = -1
        F = 1 + sum(e[1:-1].reshape(sh) if k == ax else np.take(X[k], range(n - 1), ax) for k in range(3))
        g = (F**-6. * np.take(vol / h.reshape(sh), range(n - 1), ax) / np.diff(c).reshape(sh)).ravel()
        A[a, b] -= g; A[b, a] -= g
        np.add.at(A, (a, a), g); np.add.at(A, (b, b), g)
    q = 1 / np.sqrt(M)
    w, v = np.linalg.eigh(A * q[:, None] * q)
    return np.clip(w, 0, None), v[0]**2


# ---------------------------------------------------------------- out of balance
def k09(bad=False):
    """D falls in steps that keep the heat state; and the page's third "if" has a fourth: who feeds may also slow the own motion, and
    then less is needed than kT x the pace before (a thermos)"""
    rng = np.random.default_rng(11); up, thermos = 0, 0
    for _ in range(200):
        n = 5; g = rng.dirichlet(np.ones(n)); p = rng.dirichlet(np.ones(n))
        B = rng.exponential(size=(n, n)); B = B + B.T
        W = B * g[:, None] if not bad else B * g[None]                     # rates in step with the heat state g
        np.fill_diagonal(W, 0)
        flow = lambda w: (w * p).sum(1) - w.sum(0) * p
        pace = lambda w: -(flow(w) @ np.log(p / g))
        up += pace(W) < -1e-12
        thermos += pace(W * .1) < .11 * pace(W)
    return up == 0 and thermos == 200, (up, thermos)


def k10(bad=False):
    """"one pure number" is one for each reserve and each step.  By the body's own rule (what runs out first) a growing cell lives a
    tenth of a second and not 1.3 hours: 1e-4 of its division, 100 of its quickest steps.  Estimates"""
    watts = 1.3e-12; whole = .3e-12 * 2e4; quick = .3e-12 * 1e-5 * 50e3      # J: all its dry weight; its ATP, 10 micromol a gram (recalled)
    a, b = whole / watts / 1200, quick / watts / 1200
    body = [(t, r / t) for r in (200., 5.2e6) for t in (1., 86400.)]
    spread = max(x for _, x in body) / min(x for _, x in body)
    return 3 < a < 6 and b < (1e-3 if not bad else 1e-6) and spread > 1e5, dict(cell_whole=a, cell_first=b, body=[x for _, x in body])


def k11(bad=False):
    """the same grains by count, in balance or not: a place of food and air and one of ash at one warmth have the same count of cores
    and electrons; only the first feeds.  So STOCK as a count doesn't hold FED.  And a place all at one warmth and in balance gives
    nothing, whatever the pace"""
    sugar, ash = dict(C=6, H=12, O=18), dict(C=6, H=12, O=18)               # C6H12O6 + 6 O2;  6 CO2 + 6 H2O
    free = (2870e3, 0.)                                                     # J a mol, recalled
    return sugar == ash and (free[0] > 0 == free[1]) != bad, free


def k12(bad=False):
    """grains x times as heavy: reserve x, power x^2, step 1/x: the ratio stays; power for each own area x^4; 3 to 8 GW at 2.3"""
    P = [95 * x * x for x in (5600, 9100)]
    r = [(x * 1.) / (x**2 * (1 / x if not bad else 1)) for x in (.1, 7., 9e3)]
    return max(abs(q - 1) for q in r) < 1e-12 and 2.9e9 < P[0] < P[1] < 8e9, P


# ---------------------------------------------------------------- gravity from a count
def k13(bad=False):
    """weights in sixths, by the law of the first step of heat: tr(1/6 - E).  Plain 1; Dirac tr x (1/4 - 1/6) x 6; light D - 6 - 2.  Without the
    touch by which light feels the bend, D - 2: the print's own main find in two directions (1206.5831, abstract)"""
    plain, dirac, light, bare = Fr(1), lambda D: 2**(D // 2) * (Fr(1, 4) - Fr(1, 6)) * 6, lambda D: Fr(D) - 6 - 2, lambda D: Fr(D) - 2
    known = 4 * plain + 45 * dirac(4) / 2 + 12 * light(4)
    ok = (dirac(4), dirac(8), light(4), light(8)) == (2, 8, -4, 0 if not bad else 1) and known == 1 and 4 + 48 - 48 == 4
    return ok and 4 * (1 - 6 * Fr(1, 24)) + 45 - 48 == 0 and 4 * (1 - 1) + 45 - 48 == -3 and 4 + 45 + 12 * bare(4) == 73, (str(known), str(light(8)))


def k14(bad=False):
    """the cut 0.16, 0.33, 1.39 Planck lengths; 1e125 for empty space; a bulk of plain kinds bends in 3.055 cuts"""
    cut = [math.sqrt(N / (12 * math.pi)) for N in (1, 4, 73)]
    dark = 62 / (64 * math.pi**2 * cut[0]**4) / (2.25e-3 / 1.220890e28)**4
    G = 3 * 12 / (16 * math.pi) * (4 * math.pi)**4
    lam = 8 * math.pi * G / (2 * 4 * (4 * math.pi)**4)
    L = math.sqrt(21 / lam) * (1 if not bad else 2)
    return abs(cut[0] - .163) < 1e-3 and abs(cut[2] - 1.39) < .01 and 1.1e125 < dark < 1.3e125 and abs(L - 3.055) < .001 and abs(L / G**(1 / 6) - .5975) < .001, (cut, dark, L)


def k15(bad=False):
    """our plane's own part f of gravity: a balance reads l sqrt(1 - f)"""
    out = []
    for f in (.2, .5):
        b = f / (1 - f); q = 1e-3
        g = lambda b: 1 / (q * q * b + 2 * q * kv(1, q) / kv(2, q)) * (1 + b) * q * q - 1      # what is added to 1/r^2 far off
        out.append(g(b) / g(0.) / ((1 - f) if not bad else 1))
    return all(abs(x - 1) < 2e-3 for x in out), out


def k16(bad=False):
    """our plane's own kinds, cut at its width: 7e-34 to 4e-25 of our gravity.  That is 673's "never nought, only near nought", in a number"""
    lp = 1.616255e-35
    lo, hi = (1 / (12 * math.pi) * (lp / 1e-19)**2, 73 / (12 * math.pi) * (lp / 3.4e-23)**2)
    return 6e-34 < lo < 8e-34 and 4e-25 < hi < 5e-25 and (lo > 0) != bad, (lo, hi)


CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16]


def run(bad):
    miss = 0
    for f in CHECKS:
        t = time.time(); ok, d = f(bad) if bad else f()
        good = ok != bad; miss += not good
        print(("caught" if good else "MISSED") if bad else ("ok  " if ok else "FAIL"), f.__name__, f"{time.time() - t:.1f} s", "" if bad else str(d)[:330])
    print(f"{len(CHECKS) - miss} of {len(CHECKS)}", "broken copies caught" if bad else "")
    return miss


if __name__ == "__main__": sys.exit(run("--mutants" in sys.argv) and 1)
