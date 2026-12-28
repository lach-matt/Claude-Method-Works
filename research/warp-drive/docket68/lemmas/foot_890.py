#!/usr/bin/env python3
"""foot_890.py (item 890): the Higgs in our own plane.  Is there a foot for l, none, or does it shut every l?
Own code; nothing is imported from the record.   python3.11, numpy, scipy.   [--selftest | --mutants | --tsv]
Lengths in 1/M, M the heavy field's own weight.  hold c: bulk mass over M (702); a hand sits as sech^c, light as sech
(675), the Higgs as sech^eta.  V = lam |H|^4, H = h/sqrt2.  Pairs: smallest; largest l, 0.667 nm; 10.607 um.
 f1  exact     the scales; hottest first sky over M
 f2  computed  known law, two loops: nought of the Higgs's own pull; its value at M
 f3  exact     the true tower of a cos^2 plane: light alone below the gap, no state between, then all weights from M on;
               strength in the middle grows as sqrt(1+p^2/M^2), three ways; a hand's own states
 f4  control   a flat closed depth with everything in it: print's nought at 3 to 6 steps (READ 1207.0476) comes back
 f5  control   the top quark's part two ways: matrix sums, and an exact 2x2 Riccati determinant
 f6  computed  (a) forces spread, matter and Higgs in the middle; how late the heavy waves may start (a new foot)
 f7  computed  (b) top and Higgs spread as 702: where nought, by running couplings
 f8  computed  (b) the same by the Higgs's potential itself
 f9  computed  the hold from which there is no nought, over all l; the hold from which our vacuum outlives the sky
 f10 estimate  its price: the hands' part of our plane's push; the strength that leaves room
 f11 computed  how long the vacuum lasts in (b)
 f12 computed  widths: top's weight, strong force, thickness 1 to 5 times, Higgs's width, forces' own running
 f13 computed  cure: the Higgs held by the heavy field, the jump at M
 f14 computed  (c) weights as depths; (d) sheets apart
 f15 computed  small holes, rays, heat, against the place where it turns
 f16 computed  the joint page: its chance sum, and what is left if "all the others" hold
Recalled: the matching at the top quark's weight; two-loop law; alpha errors.  READ: 28/3, 4/3, 2, 1 for a flat depth
(1112.5339, app. A); b 27/2, 7/6, -5/2 (same); 1/|lam| laws (2209.05504, eq. 1, 2, 16)."""
import math
import os
import sys

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

PI = math.pi
K = 1 / (16 * PI ** 2)
C, H, GN, EV = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.602176634e-19
HC = H * C / (1e9 * EV)                                   # GeV m
LP = math.sqrt(H * GN / C ** 3)
FOOT, TOP = 0.667e-9, 10.607e-6
SKY = 4.35e17 * 1e9 * EV / H                              # our sky's age, 1/GeV
MUT = ""
FULL = "--tsv" in sys.argv
MEMO = {}
TRUST = 30.0                                              # over this the top quark's loops are of order one (f7)


def mut(n):
    return MUT == n


def once(key, f):
    if key not in MEMO:
        MEMO[key] = f()
    return MEMO[key]


def push(l):                                              # GeV^4
    return 3 / (4 * PI * (LP / HC) ** 2 * (l / HC) ** 2)


def heavy(l, g=1.0):                                      # 659: M^4 = g push/2
    return (g * push(l) / 2) ** 0.25


def own(l):
    return HC / (LP * LP * l) ** (1 / 3)


# ------------------------------------------------------------------------------------- the known law
def start(mt=172.60, mh=125.13, a3=0.1180):
    d, s = mt - 173.34, (a3 - 0.1184) / 0.0007
    return np.array([.35830 + .00011 * d, .64779 + .00004 * d, 1.1666 + .00314 * s - .00046 * d,
                     .93690 + .00556 * d - .00042 * s, .12604 + .00206 * (mh - 125.15) - .00004 * d])


ONE = dict(tt=1., gg=1., V=1., Ht=1., HH=1., Hg=1., Q=1.)


def one(x, w=ONE, b=(0, 0, 0), n=0.):
    """one loop; w: what each kind of loop counts for beside its lightest wave; b, n: the forces' own running"""
    gp, g, g3, y, l = x
    return K * np.array([
        gp ** 3 * (41 / 6 + b[0] * n), g ** 3 * (-19 / 6 + b[1] * n), g3 ** 3 * (-7 + b[2] * n),
        y * (y * y * (3 * w['Ht'] + 1.5 * w['Q']) - (8 * g3 ** 2 + 9 / 4 * g * g + 17 / 12 * gp * gp) * w['V']),
        24 * l * l * w['HH'] + l * (12 * y * y * w['Ht'] - (9 * g * g + 3 * gp * gp) * w['Hg']) - 6 * y ** 4 * w['tt']
        + 3 / 8 * (2 * g ** 4 + (g * g + gp * gp) ** 2) * w['gg']])


def two(x):
    gp, g, g3, y, l = x
    p, q, s, t = gp * gp, g * g, g3 * g3, y * y
    return K * K * np.array([
        gp ** 3 * (199 / 18 * p + 9 / 2 * q + 44 / 3 * s - 17 / 6 * t),
        g ** 3 * (3 / 2 * p + 35 / 6 * q + 12 * s - 3 / 2 * t),
        g3 ** 3 * (11 / 6 * p + 9 / 2 * q - 26 * s - 2 * t),
        y * (-12 * t * t + t * (131 / 16 * p + 225 / 16 * q + 36 * s) + 1187 / 216 * p * p - 3 / 4 * q * p
             + 19 / 9 * p * s - 23 / 4 * q * q + 9 * q * s - 108 * s * s - 12 * l * t + 6 * l * l),
        -312 * l ** 3 - 144 * l * l * t - 3 * l * t * t + 30 * t ** 3 + 36 * l * l * (3 * q + p)
        + l * t * (45 / 2 * q + 85 / 6 * p + 80 * s) - l * (73 / 8 * q * q - 39 / 4 * q * p - 629 / 24 * p * p)
        - 32 * s * t * t - 8 / 3 * p * t * t - 9 / 4 * q * q * t + 21 / 2 * q * p * t - 19 / 4 * p * p * t
        + 305 / 16 * q ** 3 - 289 / 48 * q * q * p - 559 / 48 * q * p * p - 379 / 48 * p ** 3])


def known(**k):
    mt = k.get('mt', 172.60)
    return once(('sm', tuple(sorted(k.items()))), lambda: solve_ivp(
        lambda t, x: one(x) + two(x), (math.log(mt), math.log(1e19)), start(**k), rtol=1e-9, atol=1e-12,
        dense_output=True).sol)


def nought(sol, a=1e6, b=1e18):
    return math.exp(brentq(lambda t: sol(t)[4], math.log(a), math.log(b)))


# ------------------------------------------------------------------------------------- waves in the depth
class Grid:
    def __init__(s, L=7.5, N=301):
        s.y = np.linspace(-L, L, N)
        s.h, s.N = s.y[1] - s.y[0], N
        s.T, s.S, s.C = np.tanh(s.y), 1 / np.cosh(s.y), np.cosh(s.y)
        s.D = (np.diag(np.ones(N - 1), 1) - np.diag(np.ones(N - 1), -1)) / (2 * s.h)

    def V(s, m2, nu):                                     # m2 - nu(nu+1) sech^2; its rest wave exact on the grid
        if nu > 0 and abs(m2 - nu * nu) < 1e-9:
            f = np.cosh(np.concatenate(([s.y[0] - s.h], s.y, [s.y[-1] + s.h]))) ** (-nu)
            return (f[2:] + f[:-2] - 2 * f[1:-1]) / s.h ** 2 / f[1:-1]
        return m2 - nu * (nu + 1) * s.S ** 2

    def G(s, p, m2, nu):                                  # (p^2 - d^2 + V)^-1
        A = np.diag(2 / s.h ** 2 + s.V(m2, nu) + p * p)
        i = np.arange(s.N - 1)
        A[i, i + 1] = A[i + 1, i] = -1 / s.h ** 2
        return np.linalg.inv(A) / s.h

    def rest(s, c):
        f = s.S ** c
        return f / math.sqrt(np.sum(f * f) * s.h)


def weights(g, p, cq, cu, eta):
    """what each loop counts for at momentum p M, beside its lightest wave: real propagators, both hands of the hands'
    heavy partners, light's fifth part as well; outer lines at rest"""
    h = g.h

    def tr(a, b):
        return float(np.sum(a * b.T)) * h * h
    q, u, hh, C_ = g.rest(cq), g.rest(cu), g.rest(eta), g.C
    dh, h2 = -eta * g.T * hh, hh * hh
    A, B = g.G(p, cq * cq, cq), g.G(p, cu * cu, cu - 1)
    At = A if cu == cq else g.G(p, cu * cu, cu)
    Bt = B if cu == cq else g.G(p, cq * cq, cq - 1)
    GA, G5, GH = g.G(p, 1, 1), g.G(p, 1, 0), g.G(p, eta * eta, eta)
    O = np.sum(q * u * hh) * h
    r = dict(tt=O)                                        # the top quark's part comes from riccati (table)
    X = h2 / g.S ** 2
    r['gg'] = 4 * p ** 4 * (tr(GA * X, GA * X) + tr(G5 * X, G5 * X) / 3)
    qc, uc = q * C_, u * C_
    DA = g.D @ A + (cq * g.T)[:, None] * A
    DB = g.D @ B - (cu * g.T)[:, None] * B
    ch = p * p * ((A * hh) @ At) * h - (DA.T * hh) @ DB.T * h
    ch5 = p * p * ((Bt * hh) @ B) * h - (DB * hh) @ DA * h
    G2, G52, GH2 = GA @ GA * h, G5 @ G5 * h, GH @ GH * h

    def ex(a, M_, b):
        return float((a @ (M_ @ b))) * h * h
    four, fifth = p ** 4 * ex(qc, GA * ch, uc) / (O / 2), p ** 4 * ex(qc, G5 * ch5, uc) / (O / 2)
    F = p ** 6 * (ex(qc, G2 * A, qc) + ex(uc, G2 * At, uc))
    F5 = p ** 6 * (ex(qc, G52 * Bt, qc) + ex(uc, G52 * B, uc))
    r['V'] = (4 * four + fifth - F - F5 / 2) / 3
    r['Ht'] = p ** 4 * (tr(A * hh, At * hh) + tr(B * hh, Bt * hh)) / O ** 2
    r['HH'] = p ** 4 * tr(GH * h2, GH * h2) / (np.sum(h2 * h2) * h) ** 2
    r['Hg'] = 2 * p ** 6 * ex(hh * C_, G2 * GH, hh * C_)
    r['Q'] = p ** 6 * ex(q, GH2 * At, q) / O ** 2
    return r


PG = np.exp(np.linspace(math.log(.1), math.log(20), 10))


def table(cq, cu, eta):
    def make():
        g = once('grid', Grid)
        t = [weights(g, p, cq, cu, eta) for p in PG]
        w = {k: np.array([x[k] for x in t]) for k in ONE}
        w['tt'] = -2 * PG ** 4 * riccati(PG, cq, cu, eta)[0] / w['tt'] ** 4
        return w
    return once(('tab', cq, cu, eta), make)


def middle(p, sw=1., s3=1.):
    """matter and Higgs in the very middle: exact.  sw, s3: thickness of the weak and the strong sheet"""
    r = math.sqrt(1 + (sw * p) ** 2)
    if mut('f6'):
        r = 1 / r
    k = math.sqrt(1 + (s3 * p) ** 2)
    f = k - (s3 * p) ** 2 / (2 * k)
    return dict(ONE, gg=r * r, V=(4 * k - f) / 3, Hg=r)


def spread(tab):
    lp = np.log(PG)
    cs = {k: CubicSpline(lp, v) for k, v in tab.items()}
    sl = {k: (v[-1] - v[-2]) / (PG[-1] - PG[-2]) for k, v in tab.items()}

    def f(p):
        if p < PG[0]:
            return ONE
        if p <= PG[-1]:
            return {k: float(c(math.log(p))) for k, c in cs.items()}
        return {k: tab[k][-1] + sl[k] * (p - PG[-1]) for k in cs}
    return f


def flat(p):                                              # every wave of a flat closed depth, steps of 1 (READ)
    n = math.floor(p)
    return dict(tt=1 + 2 * n, gg=1 + 4 / 3 * n, V=1 + 7 / 6 * n, Ht=1 + 2 * n, HH=1 + n, Hg=1 + n, Q=1 + n)


UED, GONLY = (27 / 2, 7 / 6, -5 / 2), (0, -7, -21 / 2)


def run(f, M, pmax=TRUST, b=(0, 0, 0), sm=None, dl=0., fr=None, loops=2, p0=.1):
    sm = sm or known()
    t0 = math.log(p0 * M)
    x0 = sm(t0).copy()
    x0[4] += dl

    def rhs(t, x):
        p = math.exp(t) / M
        if fr is not None:                                # dl: the bulk's own pull less the one seen at rest (f13)
            x = np.append(x[:4], x[4] - dl * fr(p))
        return one(x, f(p), b, math.sqrt(1 + p * p) - 1) + (two(x) if loops == 2 else 0)
    ev = lambda t, x: 9 - abs(x[4])
    ev.terminal = True
    s = solve_ivp(rhs, (t0, math.log(pmax * M)), x0, rtol=1e-7, atol=1e-10, dense_output=True, events=ev)
    p = np.exp(np.linspace(math.log(p0), s.t[-1] - math.log(M), 1500))
    X = s.sol(np.log(p * M))
    return p, X


def zero(p, l):
    i = np.nonzero(l < 0)[0]
    return None if not len(i) else float(p[i[0]])


# ------------------------------------------------------------------------------------- determinants, exact
def norm(eta):
    y = np.linspace(-14, 14, 2801)
    return 1 / math.sqrt(np.trapezoid(np.cosh(y) ** (-2 * eta), y))


def riccati(ps, cq, cu, eta, Hs=None, Y=1., scale=None, L=8.0):
    """ln det(p^2 + D+D) over the same at H = 0, D = d + c tanh sz + Y H h(y) sx: X' = BX + XB + p - pXX.
    gives the H^4 (and H^2) part, and with Hs the whole"""
    P = np.asarray(ps, float)
    h = min(.08, .8 / P.max())
    n = int(2 * L / h)
    h = 2 * L / n
    sc = np.ones_like(P) if scale is None else scale
    ne = norm(eta) * Y
    sx, I2 = np.array([[0, 1.], [1, 0]]), np.eye(2)
    kq, ku = np.sqrt(P * P + cq * cq), np.sqrt(P * P + cu * cu)
    X = np.zeros((len(P), 5, 2, 2))
    X[:, 0, 0, 0], X[:, 0, 1, 1] = (kq - cq) / P, (ku + cu) / P
    full = Hs is not None
    if full:
        F = np.repeat(X[:, :1], len(Hs) + 1, 1)
        amp = np.concatenate(([0.], Hs))[None, :] * sc[:, None]
        JF = np.zeros(amp.shape)
    J = np.zeros((len(P), 5))
    pp = P[:, None, None]

    def B0(y):
        t = math.tanh(y)
        return np.array([[cq * t, 0], [0, -cu * t]])

    def fp(y, X):
        B, q = B0(y), ne * math.cosh(y) ** (-eta) * sc[:, None, None]
        o = np.zeros_like(X)
        for k in range(5):
            r = B @ X[:, k] + X[:, k] @ B
            r = r + (pp * I2 if k == 0 else q * (sx @ X[:, k - 1] + X[:, k - 1] @ sx))
            o[:, k] = r - pp * sum(X[:, j] @ X[:, k - j] for j in range(k + 1))
        return o

    def ff(y, X):
        B = B0(y) + (amp * ne * math.cosh(y) ** (-eta))[..., None, None] * sx
        return B @ X + X @ B + pp[:, None] * (I2 - X @ X)

    def step(f, y, X, J):
        k1 = f(y, X)
        k2 = f(y + h / 2, X + h / 2 * k1)
        k3 = f(y + h / 2, X + h / 2 * k2)
        k4 = f(y + h, X + h * k3)
        N = X + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        Z = X + 4 * ((X + N) / 2 + h / 8 * (k1 - k4)) + N
        J += h / 6 * (Z[..., 0, 0] + Z[..., 1, 1])
        X[...] = N
    y = -L
    for _ in range(n):
        step(fp, y, X, J)
        if full:
            step(ff, y, F, JF)
        y += h
    out = [P * J[:, 4], P * J[:, 2]]
    return out + [P[:, None] * (JF[:, 1:] - JF[:, :1])] if full else out


def scalar(ps, Hs, eta, gg, nu, L=8.0):
    """the same for a heavy wave of the weak force: p^2 - d^2 + 1 - nu(nu+1) sech^2 + H^2 gg/4 (h^2/w)"""
    P = np.asarray(ps, float)
    h = min(.08, .8 / P.max())
    n = int(2 * L / h)
    h = 2 * L / n
    n2 = norm(eta) ** 2
    a = np.concatenate(([0.], Hs))[None, :] ** 2
    X = np.repeat(np.sqrt(P * P + 1)[:, None], len(Hs) + 1, 1)
    Z = np.zeros((len(P), 3))
    Z[:, 0] = X[:, 0]
    J, JZ = np.zeros_like(X), np.zeros_like(Z)
    U = lambda y: gg / 4 * 2 * n2 * math.cosh(y) ** (2 - 2 * eta)
    V = lambda y: 1 - nu * (nu + 1) / math.cosh(y) ** 2
    f = lambda y, x: P[:, None] ** 2 + V(y) + a * U(y) - x * x
    g = lambda y, x: np.stack((P ** 2 + V(y) - x[:, 0] ** 2, U(y) - 2 * x[:, 0] * x[:, 1],
                               -2 * x[:, 0] * x[:, 2] - x[:, 1] ** 2), 1)
    y = -L
    for _ in range(n):
        for F, A, I in ((f, X, J), (g, Z, JZ)):
            k1 = F(y, A)
            k2 = F(y + h / 2, A + h / 2 * k1)
            k3 = F(y + h / 2, A + h / 2 * k2)
            k4 = F(y + h, A + h * k3)
            N = A + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            I += h / 6 * (A + 4 * ((A + N) / 2 + h / 8 * (k1 - k4)) + N)
            A[...] = N
        y += h
    return JZ[:, 2], JZ[:, 1], J[:, 1:] - J[:, :1]


def potential(M, Hs, c, eta, fall=None):
    """4 V/h^4 at field h = Hs M, one loop, matched on the known law at M; fall(p): the tie's own fall, y(p)/y(M)"""
    gp, g, g3, y, lam = known()(math.log(M))
    Hs = np.asarray(Hs, float)
    P = np.exp(np.linspace(math.log(.04), math.log(64), 48))
    lp, lo = np.log(P), P < 8
    S = np.ones_like(P) if fall is None else np.array([fall(p) for p in P])
    yy = np.linspace(-14, 14, 2801)
    O = np.trapezoid(np.cosh(yy) ** (-2 * c - eta), yy) * norm(c) ** 2 * norm(eta)
    I = lambda f: np.trapezoid(P[:, None] ** 4 * f, lp, axis=0) / (8 * PI ** 2)

    def cut(fn):
        a, b = fn(lo), fn(~lo)
        return [np.concatenate(q) for q in zip(a, b)]

    def part(w4, w2, W, z4, mu):                          # the lightest wave's h^4 from mu up, the heavies' all
        return I(W - w2[:, None] * Hs ** 2 - ((w4 - z4) + z4 * (P > mu))[:, None] * Hs ** 4)
    w = cut(lambda m: riccati(P[m], c, c, eta, Hs, y / math.sqrt(2) / O, S[m]))
    V = lam * Hs ** 4 / 4 - 6 * part(*w, -.5 * (y * y / 2) ** 2 / P ** 4 * S ** 4, math.exp(.5))
    for n, gg in ((2, g * g), (1, g * g + gp * gp)):
        z = -.5 * (gg / 4) ** 2 / P ** 4
        V += 1.5 * n * part(*cut(lambda m: scalar(P[m], Hs, eta, gg, 1)), z, math.exp(1 / 6))
        V += .5 * n * part(*cut(lambda m: scalar(P[m], Hs, eta, gg, 0)), 0 * z, 1)
    return 4 * V / Hs ** 4


# ------------------------------------------------------------------------------------- how long it lasts
def last(p, l, M):
    """least of (bounce - 4 ln(sky's age x p M)); and the time in which one light-crossing region ends, s"""
    m = l < 0
    if not m.any():
        return math.inf, math.inf
    S = 8 * PI ** 2 / 3 / -l[m]
    left = S - 4 * np.log(SKY * p[m] * M) - 2 * np.log(S / 2 / PI)
    t = np.min((S - 2 * np.log(S / 2 / PI)) / 4 - np.log(p[m] * M)) + math.log(H / (1e9 * EV))
    return float(left.min()), math.exp(min(t, 600))


# ===================================================================================== the checks
def f1():
    r = [own(l) / heavy(l) for l in (FOOT, TOP)]
    hot = (30 * push(FOOT) / (PI ** 2 * 106.75)) ** .25 / heavy(FOOT) * (1 if not mut('f1') else 20)
    ok = abs(heavy(FOOT) / 1.117e6 - 1) < .002 and abs(r[0] / 3.16e4 - 1) < .01 and abs(hot - .489) < .002
    return ok, "heavy weight %.0f; %.2f TeV; bulk's own scale %.1e; %.1e of them; push's heat %.3f of one at " \
        "every l (as strength^-1/4)" % (heavy(FOOT) / 1e3, heavy(TOP) / 1e3, *r, hot)


def f2():
    s = known()
    z = nought(s)
    lam = [s(math.log(heavy(l)))[4] for l in (1e-10, FOOT, 1e-8, 1e-6, TOP)]
    e = [nought(known(**k)) for k in (dict(mt=172.0), dict(mt=173.2), dict(a3=.1198), dict(a3=.1162))]
    ok = 2e10 < z * (1 if not mut('f2') else 5) < 5e10 and abs(lam[1] - .0336) < .001 and abs(lam[4] - .0701) < .001
    return ok, "nought at %.2g GeV (record, three loops, 3.5e10); top quark -+0.6 GeV %.1e, %.1e; strong force " \
        "+-0.0018 %.1e, %.1e; the pull at the heavy weight, l 1e-10 m, 0.667 nm, 10 nm, 1 um, 10.607 um: %s" % (
            z, *e, ", ".join("%.3f" % x for x in lam))


def f3():
    g = once('grid', Grid)
    out = []
    for p in (.7, 3., 9.):
        k = np.linspace(0, 4000, 4000001)
        waves = 1 + 2 / PI * p * p * np.trapezoid(k * k / (1 + k * k) / (p * p + 1 + k * k), k) + 2 / PI * p * p / 4000
        mid = g.N // 2
        out.append((math.sqrt(1 + p * p) if not mut('f3') else 1 + p, waves, 2 * p * p * g.G(p, 1, 1)[mid, mid]))
    ev = np.linalg.eigvalsh(np.diag(2 / g.h ** 2 + g.V(1, 1)) - (np.eye(g.N, k=1) + np.eye(g.N, k=-1)) / g.h ** 2)
    c = 2.5
    e2 = np.linalg.eigvalsh(np.diag(2 / g.h ** 2 + g.V(c * c, c)) - (np.eye(g.N, k=1) + np.eye(g.N, k=-1)) / g.h ** 2)
    hs = [math.sqrt(2 * c * n - n * n) for n in (1, 2)]
    ok = all(abs(a / b - 1) < .003 and abs(a / d - 1) < .03 for a, b, d in out) and abs(ev[0]) < 1e-4 \
        and ev[1] > .99 and abs(math.sqrt(e2[1]) / hs[0] - 1) < .01 and abs(math.sqrt(e2[2]) / hs[1] - 1) < .02
    return ok, "strength in the middle at 0.7, 3, 9 M: %s; light at rest, next wave at %.3f M, none between; a hand " \
        "of hold 2.5 has two heavy partners under its gap (2.5): %.2f, %.2f" % (
            "; ".join("%.3f %.3f %.3f" % o for o in out), math.sqrt(ev[1]), *hs)


def f4():
    out = []
    for mh in (122, 125, 127):
        s = known(mt=173.2, mh=mh)
        p, X = run(flat if not mut('f4') else (lambda p: dict(flat(p), tt=1.)), 1e3, 60, UED, s, loops=1, p0=.2)
        out.append(zero(p, X[4]) or 99)
    return 2.8 < out[0] < out[1] < out[2] < 6.2, "a flat closed depth, first step 1 TeV: nought at %.1f, %.1f, %.1f " \
        "steps for a Higgs of 122, 125, 127 GeV (print: 3 to 6)" % tuple(out)


def f5():
    g = Grid(8.0, 401)
    h, out = g.h, []
    for c, eta, p in ((1.2, 2., .5), (1.2, 2., 4.), (3., 2., 2.)):
        q, hh = g.rest(c), g.rest(eta)
        dh, h2 = -eta * g.T * hh, hh * hh
        A, B = g.G(p, c * c, c), g.G(p, c * c, c - 1)
        t = lambda a, b: float(np.sum(a * b.T)) * h * h
        AB, BA = (A * dh) @ (B * dh) * h, (B * dh) @ (A * dh) * h
        c4 = -.5 * (t(A * h2, A * h2) + t(B * h2, B * h2)) + t(AB, A * h2) + t(BA, B * h2) - .5 * t(AB, AB)
        r = riccati([p], c, c, eta)[0][0] * (1 if not mut('f5') else 1.1)
        out.append((c4, r))
    return all(abs(a / b - 1) < .02 for a, b in out), "top quark's part of the Higgs's pull, matrix and Riccati: " + \
        "; ".join("%.4g %.4g" % o for o in out)


def f6():
    o = []
    for l in (1e-10, FOOT, 1e-8, 1e-6, TOP):
        p, X = run(middle, heavy(l))
        o.append((X[4].min(), p[X[4].argmin()]))

    def low(M):
        return run(middle, M)[1][4].min()
    M = math.exp(brentq(lambda t: low(math.exp(t)), math.log(1e8), math.log(1e13))) if not mut('f6') else 1
    l = FOOT * (heavy(FOOT) / M) ** 2
    band = [] if mut('f6') else [FOOT * (heavy(FOOT) / math.exp(brentq(
        lambda t: run(middle, math.exp(t), sm=known(**k))[1][4].min(), math.log(1e8), math.log(1e15)))) ** 2
        for k in (dict(mt=173.2), dict(mt=172.0))]
    s, w = known(mt=173.2, a3=.1162), heavy(FOOT, 625)
    bad = run(middle, heavy(FOOT), sm=s)[1][4].min()
    ok = min(x[0] for x in o) > .02 and M > 1e9
    return ok, "least pull %s at %.1f to %.1f M; never nought; top quark and strong force two errors the bad way " \
        "together %.3f; heavy waves may start as late as %.1e GeV: l over %.0e m at strength one (5 times the weight: " \
        "%.0e; top quark two errors: %s)" % (", ".join("%.3f" % x[0] for x in o), o[0][1], o[-1][1], bad, M, l, 25 * l,
                    ", ".join("%.0e" % x for x in band))


def case_b(l, c=1.2, eta=2., **k):
    return run(spread(table(c, c, eta)), heavy(l), **k)


def f7():
    o, lo = [], []
    for l in (1e-10, FOOT, 1e-8, 1e-6, TOP):
        p, X = case_b(l)
        i = np.searchsorted(p, 15.)
        o.append(zero(p, X[4]) or 99)
        lo.append((X[4][i], 12 * X[3][-1] ** 2 * (table(1.2, 1.2, 2.)['Ht'][-1] / PG[-1] * p[-1]) * K))
    if mut('f7'):
        o = [x * 3 for x in o]
    ok = all(4.3 < x < 6.2 for x in o) and all(x[0] < -.06 for x in lo) and all(.3 < x[1] < 1.5 for x in lo)
    return ok, "hold 1.2, Higgs twice as tight as light: nought at %s M; at 15 M already %s; top quark's loops at " \
        "%.0f M are %.1f to %.1f of the thing itself" % (
            ", ".join("%.1f" % x for x in o), ", ".join("%.2f" % x[0] for x in lo), TRUST, lo[0][1], lo[-1][1])


def f8():
    Hs = np.array([5, 7, 9, 11, 13, 22.])
    o = []
    for l in (FOOT, TOP):
        for c in (1.2, 3.):
            if mut('f8') and o:
                break
            p, X = case_b(l, c)
            y0 = np.interp(1., p, X[3])
            fall = lambda q: float(np.interp(q, p, X[3])) / y0 if q > 1 else 1.
            r = potential(heavy(l), Hs, c, 2., fall)
            i = np.nonzero(r < 0)[0]
            z = None if not len(i) else float(np.interp(0, [-r[i[0] - 1], -r[i[0]]], Hs[[i[0] - 1, i[0]]]))
            o.append((c, z if not mut('f8') else None, r[-1], y0 * fall(4.5) / math.sqrt(2)))
    f = lambda o: "hold %.1f: %s" % (o[0], "nought at a field of %.1f M (there the top quark weighs %.1f)" % (
        o[1], o[1] * o[3]) if o[1] else
                                     "none to 22 M (%.3f there)" % o[2])
    ok = all(x[1] and 8 < x[1] < 12.5 for x in o if x[0] == 1.2)
    return ok and all(not x[1] or x[1] > 17 for x in o if x[0] > 2), \
        "the potential itself, 0.667 nm: %s, %s; 10.607 um: %s, %s" % tuple(map(f, o))


HOLDS = (1.2, 1.5, 2., 2.5, 3., 4.)


def firm(l, sm=None, what='zero', M=None, eta=2.):
    """least hold with no nought up to TRUST ('zero'), or with a vacuum that outlives the sky ('live')"""
    v = []
    for c in HOLDS:
        p, X = run(spread(table(c, c, eta)), M or heavy(l), sm=sm)
        v.append(X[4].min() if what == 'zero' else min(last(p, X[4], M or heavy(l))[0], 900) / 900)
    x = np.array([1 / c for c in HOLDS])
    for i in range(len(v) - 1):
        if v[i] < 0 <= v[i + 1]:
            return 1 / (x[i] + (x[i + 1] - x[i]) * v[i] / (v[i] - v[i + 1]))
    return HOLDS[0] if v[0] >= 0 else 9.


def f9():
    ls = (1e-10, FOOT, 1e-8, 1e-6, TOP)
    z = [firm(l) for l in ls]
    v = [firm(l, what='live') for l in ls]
    bad, good = known(mt=173.2, a3=.1162), known(mt=172.0, a3=.1198)
    w = [firm(l, s) for l in (FOOT, TOP) for s in (bad, good)]
    MEMO['firm'] = (z, v, w)
    eta = [firm(FOOT, eta=e) for e in ((1.3, 5.) if FULL else ())]
    ok = all(1.7 < x < (3.2 if not mut('f9') else 1.8) for x in z) and all(a < b for a, b in zip(v, z))
    return ok, "no nought from a hold of %s (l 1e-10 m, 0.667 nm, 10 nm, 1 um, 10.607 um); outlives the sky from %s; " \
        "two errors the bad, the good way: %.1f, %.1f; %.1f, %.1f%s" % (
            ", ".join("%.2f" % x for x in z), ", ".join("%.2f" % x for x in v), *w,
            "; at 0.667 nm with a Higgs 1.3 and 5 times as tight as light: %.1f, %.1f" % tuple(eta) if eta else "")


def bill(c):
    """a held spin-half field's own part of our plane's push, in M^4: local law (702's table: 0.27 at 2, 2.2 at 3)"""
    y = np.linspace(0, 14, 2801)
    return c ** 5 / (30 * PI ** 2) * 2 * np.trapezoid(1 - np.tanh(y) ** 5, y)


def f10():
    # push of 702: s0 of all fields times strength over the plane's own 2 f^2 M = 2 M^4/g
    share = lambda c, n: n * bill(c) / 2 * (1 if not mut('f10') else .05)
    r = {c: (1 / share(c, 45), 1 / share(c, 9)) for c in (1.5, 2., 2.4, 3.)}
    floor = [(3000 / heavy(l)) ** 4 for l in (FOOT, TOP)]
    ok = abs(bill(3) / 2.2 - 1) < .12 and r[2.4][1] < 1 and r[3.][0] > floor[1] / 3
    return ok, "strength under which the hands' part stays under the whole push, all 45 hands alike, or the top " \
        "quark's nine alone: " + "; ".join("hold %.1f: %.2g, %.2g" % (c, *v) for c, v in r.items()) + \
        "; the least strength that machines leave (3 TeV, matter in the middle) %.0e; %.0e" % tuple(floor)


def f11():
    o = []
    for l in (FOOT, TOP):
        p, X = case_b(l)
        m = p < 15
        o.append((X[4][m].min(), 8 * PI ** 2 / 3 / -X[4][m].min(), 4 * math.log(SKY * 15 * heavy(l)),
                  last(p[m], X[4][m], heavy(l))[1], last(p, X[4], heavy(l))[1]))
    ok = all(x[1] < x[2] and x[4] < (1 if not mut('f11') else 1e-60) for x in o)
    return ok, "at 15 M: pull %.3f; %.3f, bounce %.0f; %.0f where %.0f; %.0f are needed; a region the size of light's " \
        "way ends in %.0e; %.0e s, with all to %.0f M %.0e; %.0e s (known law alone: 1e161 years, READ in the record)" \
        % (*[x for q in zip(*o) for x in q][:8], TRUST, o[0][4], o[1][4])


def f12():
    o, soft = {}, []
    for l, n in ((FOOT, 'foot'), (TOP, 'top')):
        z = lambda pX: zero(pX[0], pX[1][4]) or 99
        o[n] = dict(bad=z(case_b(l, sm=known(mt=173.2, a3=.1162))), good=z(case_b(l, sm=known(mt=172., a3=.1198))),
                    forces=z(case_b(l, b=UED)), thin5=z(run(spread(table(1.2, 1.2, 2.)), 5.2 * heavy(l))),
                    thick=z(run(spread(table(1.2, 1.2, 2.)), max(.3 * heavy(l), 1.9e3))),
                    wide=z(case_b(l, eta=1.3)), narrow=z(case_b(l, eta=6.)))
        for nm, k in (('strong force counted 0.7 times', .7), ('1.3 times', 1.3)):
            b0 = spread(table(1.2, 1.2, 2.))
            q = run(lambda p: dict(b0(p), V=b0(p)['V'] * k), heavy(l))
            o[n][nm] = z(q)
            if k > 1:
                soft.append((q[1][4].min(), last(q[0], q[1][4], heavy(l))[0]))
    if mut('f12'):
        o['foot']['bad'] = 50
    v = [x for q in o.values() for x in q.values()]
    return 2.5 < min(v) and max(v) < 12 and min(x[1] for x in soft) > 0, "nought moves: " + "; ".join(
        "%s: %s" % (n, ", ".join("%s %.1f" % x for x in q.items())) for n, q in o.items()) + \
        "; at 1.3 times the least pull is %.3f; %.3f, and the bounce %.0f; %.0f more than asked" % (
            soft[0][0], soft[1][0], soft[0][1], soft[1][1])


def ripple(eta, p=0.):
    """what the heavy field's own ripple takes off the Higgs's pull at rest, over the strength g = M^3/f^2"""
    g = once('grid', Grid)
    rho = g.rest(eta) ** 2
    J = 2 * eta * (eta + 1) * g.T * g.S * rho
    return .5 * float(J @ (g.G(math.sqrt(p * p + 1e-10), 1, 1) @ J)) * g.h ** 2


def f13():
    a = {e: ripple(e) for e in (1.3, 2., 4.)}
    fr = CubicSpline([0, 1, 2, 4, 8, 16, 30], [ripple(2., p) / a[2.] for p in (0, 1, 2, 4, 8, 16, 30)])
    need = []
    for l in (FOOT, TOP):
        def low(d):
            p, X = case_b(l, dl=d, fr=fr)
            return float((X[4] - d * fr(p)).min())
        d = brentq(low, .001, 1.0, xtol=1e-3)
        need.append((d, d / a[2.]))
        big = case_b(l, dl=a[2.] * (1 if not mut('f13') else 0), fr=fr)
        need.append((float(big[0][np.nonzero(big[1][4] > 4)[0][0]]) if big[1][4].max() > 4 else 99.,
                     float((big[1][4] - a[2.] * fr(big[0])).min())))
    ok = all(x[0] < .5 for x in need[::2]) and all(x[1] > 0 for x in need[1::2])
    return ok, "a Higgs held by the heavy field starts over M with a pull larger by %.2f, %.2f, %.2f times the " \
        "strength (Higgs 1.3, 2, 4 times as tight); needed at hold 1.2: %.3f; %.3f, so a strength over %.2f; %.2f; " \
        "at strength one the pull never falls under %.3f; %.3f and is too strong to sum (4) from %.0f; %.0f M" % (
            *a.values(), need[0][0], need[2][0], need[0][1], need[2][1], need[1][1], need[3][1], need[1][0],
            need[3][0])


def f14():
    o = []
    for M in (6.7e4, 1.21e5, 529., 963.):
        for t in ((3.8, 1.2, 2.), (3.8, 1.8, 2.), (3.8, 2.4, 2.)):
            p, X = run(spread(table(*t)), M)
            o.append((X[4].min() - (.2 if mut('f14') else 0), last(p, X[4], M)[0]))
    d = []
    for l in (FOOT, TOP):
        for sw, s3 in ((.25, 1), (.1, 1), (1, .25), (1, 4), (4, 1)):
            p, X = run(lambda q: middle(q, sw, s3), heavy(l))
            d.append(X[4].min())
    base = spread(table(1.2, 1.2, 2.))
    e = []
    for l in (FOOT, TOP):
        for sw, s3 in ((3., 1.), (1., 4.), (3., 4.)):
            def f(p, sw=sw, s3=s3):
                w, m, m1 = dict(base(p)), middle(p, sw, s3), middle(p)
                w['gg'] *= m['gg'] / m1['gg']
                w['V'] *= m['V'] / m1['V']
                return w
            e.append(run(f, heavy(l))[1][4].min())
    MEMO['cd'] = (o, d, e)
    ok = max(x[0] for x in o[::3]) < -.05 and min(x[0] for x in o[2::3]) > 0 and min(d) > .01 and min(e) > .01
    return ok, "(c) weight 67, 121 TeV; 0.53, 0.96 TeV, left hand of the top quark at 3.8, right at 1.2, 1.8, 2.4: " \
        "least pull %s; (d) in the middle, weak sheet 4, 10 times thinner, strong 4 thinner, 4 thicker, weak 4 " \
        "thicker: %s; hold 1.2 with the weak sheet 3 times thicker, the strong 4, both: %s" % (
            ", ".join("%.3f" % x[0] for x in o), ", ".join("%.3f" % x for x in d), ", ".join("%.3f" % x for x in e))


def f15():
    o = []
    for l in (FOOT, TOP):
        r = HC / (2 * PI * 5 * heavy(l))                  # a hole as warm as 5 heavy weights
        m = 3 * PI * C ** 2 * r * r / (8 * GN * l)
        o.append((m * 1e3, 677e3 / heavy(l)))
    lam = .05
    hot = 6.015 * PI * .35 / lam
    best = 48 / 91.
    ok = all(x[0] < (1e-2 if not mut('f15') else 1e-12) for x in o) and hot > 100
    return ok, "a hole gets as warm as 5 heavy weights when it weighs under %.0e; %.0e g; the hardest ray, 677 TeV, " \
        "is %.1f; %.0f of them; at a pull of -0.05 heat's own way has e^-%.0f; a small hole takes at most %.2f off " \
        "the exponent (READ 2608.10833)" % (o[0][0], o[1][0], o[0][1], o[1][1], hot, 1 - best)


def f16():
    rnd = np.random.default_rng(890)

    def meet(ws, lo, hi, n=200000):
        w = np.array(ws)
        a = rnd.uniform(lo - w, hi, (n, len(w)))
        return float((a.max(1) < (a + w).min(1)).mean())
    lo, hi = math.log10(FOOT), math.log10(TOP)
    w = [math.log10(26 / 12), math.log10(12.1), math.log10(31 / 9.8)]
    if mut('f16'):
        w = [3 * x for x in w]
    a = meet(w, lo, hi)
    b = meet(w, math.log10(1.7e-17), hi)
    c = meet([math.log10(43 / 2), w[1], w[2]], lo, hi)
    n = 100000                                            # a dozen marks of those widths: do any three share one l?
    W = np.array([w[i % 3] for i in range(12)])
    s = rnd.uniform(lo - W, hi, (n, 12))
    pair = meet(w[:2], lo, hi)
    any3 = float((((s[:, :, None] <= s[:, None, :]) & (s[:, None, :] <= (s + W)[:, :, None])).sum(1) >= 3)
                 .any(1).mean())
    six = float((((s[:, :6, None] <= s[:, None, :6]) & (s[:, None, :6] <= (s + W)[:, :6, None])).sum(1) >= 3)
                .any(1).mean())
    ok = abs(a - .04) < .01 and any3 > .8 and six > .4
    return ok, "the page's three: %.3f; with 9 nm's own width, 2 to 43, %.3f; with no foot %.4f; the step and the " \
        "colour alone %.2f; any three of six such marks %.2f, of a dozen %.2f; roofs with kaons, 850 and the copy: " \
        "0.74 to %.0f nm" % (a, c, b, pair, six, any3, min(45, 7, 9.8, 3))


ALL = [f1, f2, f3, f4, f5, f6, f7, f8, f9, f10, f11, f12, f13, f14, f15, f16]


def tsv(path):
    z, v, w = MEMO['firm']
    rows = [("l, m", "heavy weight, TeV", "pull at it", "(a) least pull", "(b) nought, heavy weights", "(b) pull at 15",
             "no nought from hold", "outlives the sky from hold")]
    for i, l in enumerate((1e-10, FOOT, 1e-8, 1e-6, TOP)):
        a, (p, X) = run(middle, heavy(l))[1][4].min(), case_b(l)
        rows.append(("%.3g" % l, "%.4g" % (heavy(l) / 1e3), "%.3f" % known()(math.log(heavy(l)))[4], "%.3f" % a,
                     "%.1f" % zero(p, X[4]), "%.3f" % np.interp(15, p, X[4]), "%.2f" % z[i], "%.2f" % v[i]))
    rows.append(("check", "ok", "what came out"))
    rows += [(f.__name__, str(r[0]), r[1]) for f, r in MEMO['res']]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join("\t".join(r) for r in rows) + "\n")


def main():
    global MUT
    if "--mutants" in sys.argv:
        got = 0
        for f in ALL:
            MUT = f.__name__
            keep = {k: x for k, x in MEMO.items() if k in ('firm', 'cd')}
            try:
                c = not f()[0]
            except Exception:
                c = True
            MEMO.update(keep)
            got += c
            print(MUT, "caught" if c else "MISSED", flush=True)
        print("%d of %d caught" % (got, len(ALL)))
        return got != len(ALL)
    MEMO['res'] = []
    for f in ALL:
        r = f()
        MEMO['res'].append((f, r))
        print("ok  " if r[0] else "FAIL", f.__name__, r[1], flush=True)
    good = sum(bool(r[0]) for _, r in MEMO['res'])
    print("%d of %d" % (good, len(ALL)))
    if "--tsv" in sys.argv:
        tsv(__file__.replace("lemmas/foot_890.py", "FOOT-890.tsv"))
    return good != len(ALL)


if __name__ == "__main__":
    sys.exit(main())
