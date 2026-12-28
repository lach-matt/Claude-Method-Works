#!/usr/bin/env python3
"""metal_869.py -- do the layered guide's metallic modes survive a strong field and electrons that aren't cold?

Page: METAL-869.md.  Own code from the laws.  Lengths L = 3.97744e-10 m, rates c/L, fields Bc = 4.414e9 T, light's
frequency w = 0.01 mc^2/hbar = 10.300 c/L (5.11 keV).  Static lines run round (H = CC W/x), the walls' current along.
Two ring-shaped waves: 'across' (E outward and along, its magnetism along the lines) and 'along' (E round, on the lines).
Solved in the round, wall by wall in exact steps; q = k^2 - w^2; loss = 2 Im k / L, in power.
Computed: the one-loop vacuum, the one-loop electron gas in a field (Dirac levels, any number filled, any wave number
across), both waves with walls of still metal, of drifting electrons, of field-free electrons with memory.
Read: the guide's sizes; the thread's figures (THREAD).  Recalled: field-free response of a degenerate gas, its surface
impedance, the rate of Coulomb knocks.  Assumed: positives held fast; gas uniform or as the current, where said.
Run: python3 metal_869.py [--selftest | --mutants]        (numpy, scipy; under a minute each)
"""

import math, sys, time
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.special import eval_genlaguerre, gammaln, ive, kve

X_ = {}  # mutants switch one thing each
AL, BC, MU0, EPS0 = 1 / 137.035999, 4.41400528e9, 1.25663706e-6, 8.8541878e-12
E, ME, HB, C0 = 1.602176634e-19, 9.1093837e-31, 1.054571817e-34, 299792458.0
LU, LC = 3.97744e-10, HB / ME / C0  # the thread's L; hbar/mc
U = BC**2 / MU0
MC = LU / LC
w = 0.01 * MC  # Pa; mc^2 and the light, in hbar c/L
CC, LI, RO = 718.7, 6.687, 16.13
BUDGET = 1.53e29
SEG = ((LI, LI + 1), (LI + 1, RO), (RO, RO + 1))
THREAD = dict(
    cut=0.763978,
    q={475: 0.15939421, 1000: 0.10730268},
    loss={475: 0.283584, 1000: 0.091423},
    keep=0.9284,
    nu=2e-7,
    bound=1.35863e-2,
)
nlam = lambda Op: Op**2 / (4 * math.pi * AL * MC**2)  # electrons per (hbar/mc)^3 for a cold rate Op

# ---- the lines and the electron vacuum's own answer: t = H/B, eta = dH/dB, ev = 1 + answer along the lines
_s = np.exp(np.linspace(math.log(1e-9), math.log(80), 6001))
_w = math.log(_s[1] / _s[0]) * np.exp(-_s)


def loop(b):
    z = b * _s
    sm = z < 2e-2
    zz = np.minimum(z, 300)
    ct = z / np.tanh(z)
    d = np.where(sm, -4 * z**4 / 45 + 12 * z**6 / 945, ct - z * z / np.sinh(zz) ** 2 - 2 * z * z / 3) / b
    return -AL / 2 / math.pi * np.sum(_w * d / _s**2), AL / 3 / math.pi * np.sum(
        _w * np.where(sm, z * z / 3, ct - 1)
    )


_b = np.concatenate([[0], np.geomspace(1e-3, 300, 700)])
_l = np.array([(0, 0)] + [loop(q) for q in _b[1:]])
HofB, BofH, EV = CubicSpline(_b, _b - _l[:, 0]), CubicSpline(_b - _l[:, 0], _b), CubicSpline(_b, 1 + _l[:, 1])
ETA = HofB.derivative()


def S7(x):
    return 35 * x**4 - 84 * x**5 + 70 * x**6 - 20 * x**7


def D7(x):
    return 140 * x**3 * (1 - x) ** 3


def W(x):
    return np.where(x < LI + 1, S7(np.clip(x - LI, 0, 1)), S7(np.clip(RO + 1 - x, 0, 1)))


def dW(x):
    return np.where(x < LI + 1, D7(np.clip(x - LI, 0, 1)), -D7(np.clip(RO + 1 - x, 0, 1)))


def field(x):
    return np.maximum(BofH(CC * W(x) / x), 1e-12)


def current(x):
    return CC * dW(x) / x  # along the guide, Bc/(mu0 L)


class Grid:
    """midpoints; cut: how deep into the walls' empty edges it starts"""

    def __init__(s, n=4000, m=1200, cut=0.0):
        ed = [(LI + cut, LI + 1, n), (LI + 1, RO, m), (RO, RO + 1 - cut, n)]
        s.seg, s.x, s.d, i = [], [], [], 0
        for a, b, k in ed:
            h = (b - a) / k
            s.x.append(a + h * (np.arange(k) + 0.5))
            s.d.append(np.full(k, h))
            s.seg.append((i, i + k))
            i += k
        s.x, s.d = np.concatenate(s.x), np.concatenate(s.d)
        s.b = field(s.x)
        v = X_.get('vac', 1)
        s.t = 1 + v * (np.where(s.b > 1e-3, HofB(s.b) / s.b, 1.0) - 1)
        s.ie = 1 / (1 + v * (ETA(s.b) - 1))
        s.ev = 1 + v * X_.get('along', 1) * (EV(s.b) - 1)
        s.j = current(s.x)
        s.wall = (s.x < LI + 1) | (s.x > RO)
        s.n = n
        s.m = m
        s.lo, s.hi = LI + cut, RO + 1 - cut


_g = {}


def G_(**k):
    key = tuple(sorted(k.items())) + tuple(X_.items())
    if key not in _g:
        _g[key] = Grid(**k)
    return _g[key]


def steps(a11, a12, a21, a22, d):
    """exact step of (y, e)' = A (y, e) over each cell, scaled"""
    m, p = (a11 + a22) / 2, (a11 - a22) / 2
    r = np.sqrt(p * p + a12 * a21 + 0j)
    z = r * d
    f = np.exp(-np.abs(z.real))
    c = (np.exp(z - np.abs(z.real)) + np.exp(-z - np.abs(z.real))) / 2
    s = np.where(
        np.abs(z) > 1e-9,
        (np.exp(z - np.abs(z.real)) - np.exp(-z - np.abs(z.real))) / 2 / np.where(np.abs(z) > 1e-9, r, 1),
        d * f,
    )
    return np.array([[c + p * s, a12 * s], [a21 * s, c - p * s]]).transpose(2, 0, 1)


def chain(M):
    while len(M) > 1:
        if len(M) % 2:
            M = np.concatenate([M, np.eye(2)[None]])
        M = M[1::2] @ M[::2]  # not rescaled: a root must stay a smooth zero
    return M[0]


def dying(a11, a12, a21, a22, sg):
    """the solution that grows (sg 1) or falls (-1) outward, at one place"""
    m, p = (a11 + a22) / 2, (a11 - a22) / 2
    lam = m + sg * np.sqrt(p * p + a12 * a21 + 0j)
    v, u = np.array([a12, lam - a11]), np.array([lam - a22, a21])
    v = v if np.abs(v).max() > np.abs(u).max() else u
    return v / v[np.abs(v).argmax()]


# ---- the wave 'across': y = x h, e = i E_z.  gas: eps(x) still and alike all ways, or drifting (rho0, v0)
def across(g, eps=None, drift=None):
    def A(q, s=1):
        k = s * np.sqrt(w * w + q + 0j)
        if drift is None:
            t = g.t - 1 + eps
            o = 0 * t
            return o, g.x * (-w * t), (w * g.ie - k * k / (w * t)) / g.x, o, k
        rho, v = drift
        Gm = X_.get('hall', 1) * rho / (w * g.b)
        xG = g.x * Gm
        dG = np.zeros_like(xG)
        om = w - k * v
        for a, b in g.seg:
            dG[a:b] = np.gradient(xG[a:b], g.x[a:b])
        return (
            Gm * k / g.t,
            g.x * (w * Gm**2 / g.t - w * g.t) + w * v * dG / om,
            (w * g.ie - k * k / (w * g.t)) / g.x,
            -k * Gm / g.t,
            k,
        )

    def F(q, s=1):
        a = A(q, s)[:4]
        M = chain(steps(*a, g.d))
        kp = np.sqrt(q + 0j)
        if drift is not None:  # blind ends: nothing comes back
            v = M @ dying(*(c[0] for c in a), 1)
            r = dying(*(c[-1] for c in a), -1)
            return v[0] * r[1] - v[1] * r[0]
        z = kp * g.lo
        v = M @ np.array([g.lo * ive(1, z), -kp / w * ive(0, z)])  # empty inside: h = I1, e = -y'/(w x)
        z = kp * g.hi
        r = np.array([g.hi * kve(1, z), kp / w * kve(0, z)])
        return (v[0] * r[1] - v[1] * r[0]) / np.abs(r).max()

    F.A = A
    return F


# ---- the wave 'along': y = x E, e = t (x E)'/x
def along(g, eps):
    def A(q, s=1):
        k2 = w * w + q
        o = 0 * g.t
        return o, g.x / g.t, (g.t * k2 - w * w * (g.ev - 1 + eps)) / g.x, o, s * np.sqrt(k2 + 0j)

    def F(q, s=1):
        *a, k = A(q, s)
        M = chain(steps(*a, g.d))
        kp = np.sqrt(q + 0j)
        z = kp * g.lo
        v = M @ np.array([g.lo * ive(1, z), kp * ive(0, z)])
        z = kp * g.hi
        r = np.array([g.hi * kve(1, z), -kp * kve(0, z)])
        return (v[0] * r[1] - v[1] * r[0]) / np.abs(r).max()

    F.A = A
    return F


def roots(F, qs, s=1, tol=1e-11):
    f = [F(q, s).real for q in qs]
    out = []
    for a, b, fa, fb in zip(qs, qs[1:], f, f[1:]):
        if fa * fb < 0:
            q = brentq(lambda z: F(z, s).real, a, b, xtol=tol)
            d = 1e-6 * max(abs(q), 1e-3)
            if abs(F(q, s)) < 1e-2 * (abs(F(q + 1e3 * d, s)) + abs(F(q - 1e3 * d, s))) + 1e-9:
                out.append(q)
    return out


def newton(F, q, s=1):
    q = complex(q)
    p = q * (1 + 1e-5) + 1e-9j
    fp = F(p, s)
    for _ in range(60):
        fq = F(q, s)
        if fq == fp or abs(q - p) < 1e-15 * abs(q):
            break
        p, q, fp = q, q - fq * (q - p) / (fq - fp), fq
    return q


loss = lambda q: 2 * np.sqrt(w * w + q + 0j).imag / LU  # power, per metre


def profile(F, g, q, s=1):
    """(y, e) through the guide, from both blind ends to the middle of the gap"""
    a11, a12, a21, a22, k = F.A(q, s)
    M = steps(a11, a12, a21, a22, g.d)
    mid = g.n + g.m // 2
    N = len(g.x)
    P = np.zeros((N, 2), complex)
    grew = np.abs(np.sqrt(((a11 - a22) / 2) ** 2 + a12 * a21 + 0j).real) * g.d  # what steps() took out
    blind = lambda i, sg: dying(a11[i], a12[i], a21[i], a22[i], sg)
    lg = np.zeros(N)
    v = blind(0, 1)
    acc = 0.0
    for i in range(mid):
        P[i] = v
        lg[i] = acc
        v = M[i] @ v
        z = np.abs(v).max()
        v = v / z
        acc += math.log(z) + grew[i]
    P[:mid] *= np.exp(np.clip(lg[:mid] - acc, -700, 0))[:, None]
    left = v
    v = blind(N - 1, -1)
    acc = 0.0
    for i in range(N - 1, mid - 1, -1):
        P[i] = v
        lg[i] = acc
        v = np.linalg.solve(M[i], v)
        z = np.abs(v).max()
        v = v / z
        acc += math.log(z) - grew[i]
    c = left[0] / v[0]
    P[mid:] *= np.exp(np.clip(lg[mid:] - acc, -700, 0))[:, None] * c
    return P, abs(left[1] - v[1] * c) / np.abs(left).max()


# ---- the walls' electrons.  drift: charge that moves with E x B; the current fixes one from the other
def gas(g, beta=None, Op=None):
    if beta:
        r = -np.abs(g.j) / beta
        v = np.where(g.wall, -np.sign(g.j) * beta, 0)
    else:
        r = np.where(g.wall, -(Op**2) / MC, 0)
        v = np.where(g.wall, g.j / np.where(g.wall, r, 1), 0)
    return r, v


def fill(n, b):
    """electrons n per (hbar/mc)^3 in field b: Fermi energy, how many levels"""
    low = math.hypot(1, 2 * math.pi**2 * n / b)
    if low <= math.sqrt(1 + 2 * b):
        return low, 1
    f = (
        lambda mu: b
        / 2
        / math.pi**2
        * sum((2 - (j == 0)) * math.sqrt(mu * mu - 1 - 2 * j * b) for j in range(int((mu * mu - 1) / 2 / b) + 1))
        - n
    )
    mu = brentq(f, 1, 2 + 2 * (3 * math.pi**2 * n) ** (1 / 3), xtol=1e-13)
    return mu, int((mu * mu - 1) / 2 / b) + 1


# ---- one loop: electrons in Landau levels, every pair of levels, wave number q across the lines (outward), Q along them
_S = dict(
    x=np.array([[0, 1], [1, 0]], complex), y=np.array([[0, -1j], [1j, 0]]), z=np.array([[1, 0], [0, -1]], complex)
)
ALP = {k: np.kron(np.array([[0, 1], [1, 0]]), v) for k, v in _S.items()}
ALP['0'] = np.eye(4, dtype=complex)


def level(N, p, b):
    r = math.sqrt(2 * N * b)
    s = np.array([[p, r], [r, -p]])
    I = np.eye(2)
    H = np.block([[I, s], [s, -I]])
    if N == 0:
        H = H[np.ix_([1, 3], [1, 3])]
        e, v = np.linalg.eigh(H)
        V = np.zeros((4, 2))
        V[[1, 3]] = v
        return e, V
    return np.linalg.eigh(H)


def shift(m, n, lam):
    """<m| exp(lam (a+ - a)) |n>"""
    if m < 0 or n < 0:
        return 0.0
    a, b_ = max(m, n), min(m, n)
    z = (1 if m >= n else -1) ** (a - b_) * (lam * 1.0) ** (a - b_)
    return (
        z
        * math.exp(0.5 * (gammaln(b_ + 1) - gammaln(a + 1)) - lam * lam / 2)
        * eval_genlaguerre(b_, a - b_, lam * lam)
    )


def answer(i, j, om, n, b, q=0.0, Q=0.0, more=7, nodes=24):
    """eps_ij - delta_ij of the gas (vacuum taken off); om, q, Q in mc^2"""
    mu, top = fill(n, b)
    lam = q / math.sqrt(2 * b)
    tot = 0j

    def el(O, M, vk, N, va, l):  # <k| O exp(i q xi) |a>
        D = np.array([[shift(M - 1 + s1, N - 1 + s2, l) for s2 in (0, 1)] for s1 in (0, 1)])
        return vk.conj().T @ (ALP[O] * np.kron(np.ones((2, 2)), D)) @ va

    for N in range(top):
        pf = math.sqrt(mu * mu - 1 - 2 * N * b)
        x, wt = np.polynomial.legendre.leggauss(nodes)
        for p, c in zip(pf * x, pf * wt):
            ea, va = level(N, p, b)
            u = ea > 0
            ea, va = ea[u], va[:, u]
            for M in range(top + more):
                for sg in (1, -1):  # light taken up first, or given out first
                    ek, vk = level(M, p + sg * Q, b)
                    a, d = (el(o, M, vk, N, va, sg * lam) for o in (j, i))
                    m = d.conj() * a if sg > 0 else a.conj() * d
                    ok = ek > -1e9 if X_.get('sea', 1) else ek > 0
                    dE = ek[:, None] - ea[None, :]
                    tot += sg * c * np.sum((m / (om - sg * dE))[ok])
    return -4 * math.pi * AL / om**2 * b / (4 * math.pi**2) * tot


# ---- electrons with memory in no field: e/h at a flat wall, smooth reflection
def memory(Op, nl=None):
    """zeta: e = -zeta h where the metal lies outward.  Op: cold rate; the gas's own speed and weight taken in"""
    pf = (3 * math.pi**2 * nlam(Op)) ** (1 / 3)
    ef = math.hypot(1, pf)
    vf = pf / ef * X_.get('speed', 1)
    o2 = Op**2 / ef
    u = np.exp(np.linspace(math.log(1e-4), math.log(1e7), 60001))
    qk = u
    z = qk * vf / w + 0j
    z = z * (1 - 1e-9j)
    I = np.where(np.abs(z) < 1e-2, 4 / 3 + 4 * z**2 / 15, 2 / z**2 + (z * z - 1) / z**3 * np.log((1 + z) / (1 - z)))
    eT = 1 - o2 / w**2 * 0.75 * np.where(np.abs(z) < 1e-2, I, I.real + 1j * np.abs(I.imag) * -1)
    f = qk / (qk**2 - w * w * eT)
    return w * 2 / math.pi * np.sum((f[1:] + f[:-1]) / 2) * math.log(u[1] / u[0]), ef, vf


def gap_root(zeta, q0):
    """the wave across, the gap alone, walls given by e = -zeta h outward, +zeta h inward"""
    g = G_()
    a, b = g.seg[1]

    def F(q, s=1):
        k2 = w * w + q
        A = (0 * g.x[a:b], -w * g.t[a:b] * g.x[a:b], (w * g.ie[a:b] - k2 / (w * g.t[a:b])) / g.x[a:b], 0 * g.x[a:b])
        v = chain(steps(*A, g.d[a:b])) @ np.array([LI + 1, zeta])
        return v[1] * RO + zeta * v[0]

    return newton(F, q0)


# ==== checks
def near(a, b, tol):
    return abs(a - b) <= tol * abs(b)


def metal(Op, nu=0.0):
    g = G_()
    return across(g, 1 - np.where(g.wall, Op**2, 0) / (w * (w + 1j * nu)))


def n1():
    """the thread's own metal: cold electrons that feel no field, spread evenly through both walls"""
    o, ok = [], True
    for Op in (475, 1000):
        F = metal(Op)
        q = roots(F, np.linspace(0.09, 0.18, 7))[0]
        c = newton(metal(Op, THREAD['nu']), q)
        a = loss(c)
        ok &= near(q, THREAD['q'][Op], 1e-5) and near(a, THREAD['loss'][Op], 1e-3)
        o.append(f'{Op}: q {q:.7f}, loss {a:.5f}/m, skin {LU/Op*1e12:.2f} pm')
    f = lambda Op: metal(Op)(1e-9).real
    cut = brentq(f, 0.7, 0.8, xtol=1e-9)
    q = roots(metal(0.5), np.linspace(1e-3, 0.06, 12))[0]
    a = math.exp(-loss(newton(metal(0.5, THREAD['nu']), q)))
    ok &= near(cut, THREAD['cut'], 2e-5) and near(a, THREAD['keep'], 1e-3)
    return ok, '; '.join(o) + f'; thin branch ends at {cut:.6f}; at 0.5 {100*a:.2f}% left after a metre'


def n2():
    """what the electrons there are"""
    o, ok = [], True
    for Op in (475, 1000):
        n = nlam(Op)
        m3 = n / LC**3
        b0 = float(field(np.array([LI + 1.0]))[0])
        mu, top = fill(n, b0)
        pf = math.sqrt(mu * mu - 1)
        lB = LC / math.sqrt(b0)
        far = pf / mu * C0 * 2 * math.pi / (w * C0 / LU)
        up = (math.hypot(1, math.sqrt(2 * b0 + pf * pf)) - mu) * 0.511
        full = (2 * math.pi**2 * n) ** (2 / 3) / 2 ** (1 / 3)
        P = b0 / 4 / math.pi**2 * (pf * mu - math.log(pf + mu)) * U * 4 * math.pi * AL
        free = (3 * math.pi**2 * n) ** (1 / 3)
        x = LI + np.linspace(0.01, 1, 991)
        s = x[np.argmax(field(x) > full)] - LI
        ok &= top == 1 and (Op > 475 or (near(pf, 0.5, 0.05) and near(lB, 0.04e-12, 0.02)))
        o.append(
            f'{Op}: {m3:.3g}/m^3, b {b0:.1f}, {top} level, p {pf:.3f} mc, v {pf/mu:.3f} c, {far*1e12:.0f} pm a '
            f'swing, lowest open one {math.sqrt(1+2*b0)*.511:.2f} MeV (same p: '
            f'{up:.2f} up), l_B {lB*1e12:.4f} pm, push along {P:.2g} Pa; lowest only above b = {full:.1f} (outer '
            f'{s:.2f} of the wall holds more); with no field p {free:.2f}'
        )
    return ok, '; '.join(o)


def n3():
    """the gas's answer, one loop: three directions, and how little it cares for the wave number"""
    n = nlam(475)
    b = 93.70
    om = 0.01
    mu, _ = fill(n, b)
    pf = math.sqrt(mu * mu - 1)
    xx, xy, zz = answer('x', 'x', om, n, b).real, answer('x', 'y', om, n, b), answer('z', 'z', om, n, b).real
    Emean = (pf * mu + math.asinh(pf)) / 2 / pf
    a, h, l = (
        4 * math.pi * AL * n * Emean / b**2,
        4 * math.pi * AL * n / om / b,
        -2 * AL * b * pf / mu / math.pi / om**2,
    )
    ok = (
        near(xx, a, 1e-3)
        and near(abs(xy), h, 1e-3)
        and near(zz, l, 1e-3)
        and near(abs(answer('y', 'x', om, n, b)), h, 1e-3)
    )
    q = 1 / (0.84e-12 / LC)
    d = [answer(*c, om, n, b, q=q) for c in ('xy', 'zz')]
    r1, r2 = 1 - abs(d[0]) / h, 1 - d[1].real / l
    ok &= abs(r1) < 2e-3 and abs(r2) < 3e-3
    b2 = 5.0
    mu2, top = fill(n, b2)
    g2 = 4 * math.pi * AL * n / om / b2
    q2 = om * g2
    r3 = 1 - abs(answer('x', 'y', om, n, b2, q=q2)) / g2
    ok &= top > 1 and abs(r3) < 0.02
    v = float(EV(b)), float(HofB(b) / b), float(ETA(b))
    return ok, (
        f'at 475, full field: across {xx:.2e}, mixed {abs(xy):.4f}, along {zz:.0f} (rate {math.sqrt(-zz)*w:.0f} '
        f'c/L); by formula {a:.2e}, {h:.4f}, {l:.0f}; at one skin\'s wave number '
        f'mixed and along fall by {r1:.1e}, {r2:.1e}; b = 5, {top} levels, at its own falling-off: {r3:.1e}; '
        f'vacuum: along lines {v[0]-1:.4f}, across: 1 - {1-v[1]:.5f}, '
        f'index^2 - 1 = {v[1]/v[2]-1:.2e} (E across), {v[0]/v[1]-1:.3f} (E along)'
    )


def held(kw, s, cut=0.15, n=3000, still=0, heavy=0):
    g = G_(n=n, cut=cut)
    r, v = gas(g, **kw)
    if heavy:
        g = Grid(n=n, cut=cut)
        nl = np.abs(r) / MC / (4 * math.pi * AL)
        g.t = (
            g.t + 4 * math.pi * AL * nl * np.hypot(1, (3 * math.pi**2 * nl) ** (1 / 3)) / g.b**2
        )  # the plain part, at most
    F = across(g, drift=(r, v * (not still)))
    q = [z for z in roots(F, np.linspace(0.004, 0.09, 14), s)]
    return g, F, q


def n4():
    """drifting electrons as the walls: the wave across, both ways along; how deep it gets"""
    g = G_()
    bare = roots(across(g, 1.0), np.linspace(0.002, 0.09, 14))[0]
    o, ok = [f'no gas, or one whose charges cancel: q {bare:.4f}'], True
    more = [
        held(kw, s, heavy=1)[2][0] - held(kw, s)[2][0] for kw in (dict(Op=475.0), dict(Op=1000.0)) for s in (1, -1)
    ]
    ok &= max(more) < 0.002
    o.append(f'the plain part adds {min(more):.4f} to {max(more):.4f} to q')
    for kw in (dict(Op=475.0), dict(Op=1000.0), dict(beta=0.5), dict(beta=0.225)):
        for s in (1, -1):
            g, F, q = held(kw, s)
            ok &= len(q) == 1
            if not q:
                o.append(f'{kw} {s:+d}: none')
                continue
            q = q[0]
            P, off = profile(F, g, q, s)
            ok &= off < 1e-5
            h, e = P[:, 0] / g.x, P[:, 1]
            r, v = gas(g, **kw)
            Gm = r / w / g.b
            k = s * math.sqrt(w * w + q)
            Er = (k * h / w + Gm * e) / g.t
            flow = abs(np.sum(Er * h.conj() * g.x * g.d))
            L = {}
            v1 = np.abs(e / g.b) ** 2 + np.abs((Er - v * h * g.ie) / g.b) ** 2
            rub = np.sum(np.abs(r) * MC * v1 * g.x * g.d * g.wall) / MC**2 * THREAD['nu'] / flow / LU  # n m nu v^2
            inn, deep = g.x < LI + 1, 0.0
            for side in (inn, g.x > RO):
                i = np.where(side)[0]
                i = i if side is inn else i[::-1]
                n_ = np.abs(r[i]) / MC / (4 * math.pi * AL)
                pf = (3 * math.pi**2 * n_) ** (1 / 3)
                turn = pf / g.b[i] / MC
                kap = np.abs(Gm[i]) * w
                z = i[np.argmax(turn * kap < 0.3)]
                deep += abs(P[z, 0] * P[z, 1]) / flow / LU
                L[bool(side is inn)] = g.x[z]
            o.append(
                f"{'even gas ' + str(int(kw['Op'])) if 'Op' in kw else 'pace ' + str(kw['beta'])}, "
                f"{'with' if s > 0 else 'against'}: q {q:.4f}, can leak {deep:.1g}/m, rubs {rub:.1g}/m"
            )
            ok &= deep < 0.02 and rub < 0.01
    return ok, '; '.join(o)


def n5():
    """the same wave from the electrons' own motion in time (a matrix), and do ring-shaped shakes grow?"""
    o, ok = [], True
    for kw, s in ((dict(beta=0.5), 1), (dict(Op=1000.0), -1)):
        q = held(kw, s, cut=0.2)[2][0]
        ev = np.linalg.eigvals(motion(s * math.sqrt(w * w + q), kw))
        d = np.min(np.abs(ev - w))
        ok &= d < 2e-5
        o.append(f'{kw}, {s:+d}: rate off by {d:.0e}')
    gr = max(
        np.max(np.linalg.eigvals(motion(k, kw, h=0.05, cut=0.3)).imag)
        for kw in (dict(Op=1000.0), dict(beta=0.5))
        for k in (0.1, 0.5, 1.5, 4.0)
    )
    ok &= gr < 1e-9
    return ok, '; '.join(o) + f'; fastest growth for k = 0.1 to 4: {gr:.0e} c/L'


def motion(k, kw, h=0.03, cut=0.2):
    """w (E_r, b, i E_z, charge) = A (same): fields on two interleaved grids, blind ends; positives fixed"""
    N = int(round((RO + 1 - LI - 2 * cut) / h))
    xn = np.linspace(LI + cut, RO + 1 - cut, N + 1)
    h = xn[1] - xn[0]
    xh = (xn[1:] + xn[:-1]) / 2
    x = xn[1:-1]
    n = N - 1

    def st(z):
        c = type('c', (), {})()
        c.x, c.b, c.j, c.wall = z, field(z), current(z), (z < LI + 1) | (z > RO)
        r, v = gas(c, **kw)
        return c.b, HofB(c.b) / c.b, ETA(c.b), r, v

    (Bn, tn, _, rn, vn), (Bh, th, eh, rh, vh) = st(x), st(xh)
    D_ = lambda v: np.diag(v)
    av, dn = np.zeros((N, n)), np.zeros((N, n))
    i = np.arange(n)
    av[i, i] = av[i + 1, i] = 0.5
    dn[i, i], dn[i + 1, i] = 1 / h, -1 / h
    aT, dT = av.T, -dn.T
    a, b_, c, d = slice(0, N), slice(N, 2 * N), slice(2 * N, 2 * N + n), slice(2 * N + n, None)
    A = np.zeros((2 * N + 2 * n,) * 2)
    A[a, b_], A[a, c] = D_(k * eh / th), D_(rh / Bh / th) @ av
    A[b_, a], A[b_, c] = k * np.eye(N), dn
    A[c, a] = D_(rn / Bn / tn) @ aT
    A[c, b_] = -D_(1 / x / tn) @ dT @ D_(xh * eh) - D_(rn * vn / Bn / tn) @ aT
    A[c, d] = D_(vn / tn)
    A[d, a] = D_(k * rn / Bn) @ aT
    A[d, b_] = -D_(k * rn * vn / Bn) @ aT
    A[d, c] = D_(1 / x) @ dT @ D_(xh * rh / Bh) @ av
    A[d, d] = D_(k * vn)
    return A


def n6():
    """light with its electric field along the lines: metal by the lowest level, and the vacuum's own pull"""
    g = G_()
    o, ok = [], True
    bare = roots(along(g, 1.0), np.linspace(0.05, 8, 40))
    ok &= len(bare) > 1
    o.append('no gas: q ' + ', '.join(f'{q:.3f}' for q in bare[::-1]))
    for Op in (475, 1000):
        ef = np.array([fill(nlam(Op), max(b, 0.05))[0] if s else 1 for b, s in zip(g.b[::50], g.wall[::50])])
        ef = np.interp(g.x, g.x[::50], ef)
        o2 = np.where(g.wall, Op**2 / ef, 0)
        F = lambda nu: along(g, 1 - o2 / w / (w + 1j * nu))
        q = roots(F(0), np.linspace(0.05, 8, 40))[::-1]
        a = [loss(newton(F(THREAD['nu']), z)) for z in q[:2]]
        ok &= len(q) >= 2 and max(a) < 0.05
        o.append(
            f'{Op}: q ' + ', '.join(f'{z:.3f}' for z in q) + f', losses at the same nu {a[0]:.1e}, {a[1]:.1e}/m'
        )
    return ok, '; '.join(o)


def n7():
    """if the field weren't there: electrons with memory"""
    o, ok = [], True
    for Op in (475, 1000):
        q0 = gap_root(w / Op, 0.1)
        z, ef, vf = memory(Op)
        q = gap_root(z, q0)
        a = loss(q)
        ok &= near(q0.real, THREAD['q'][Op], 0.02) and a > 1e6
        o.append(
            f'{Op}: E {ef:.2f} mc^2, v {vf:.3f} c, {vf*2*math.pi/w*LU*1e12:.0f} pm a swing, e/h '
            f'{z.real:.3f}{z.imag:+.3f}i, q {q.real:.2f}, loss {a:.2g}/m'
        )
    return ok, '; '.join(o) + f'; sharp flat metal by the same road q {gap_root(w/475, .1).real:.4f}'


def n8():
    """the thread's metal with a gas as thick as the current: light swings the gas where eps = 0; no knocks needed"""
    g = G_()
    a, b = g.seg[1]
    o, ok = [], True
    u = np.linspace(0.3, 0, 8001)
    um = (u[1:] + u[:-1]) / 2
    for Op in (475, 1000):
        r = []
        for lift in (0.004, 0.008):  # the path passes the pole on its lossy side
            z, dz = (v - 1j * X_.get('side', 1) * lift * np.exp(-(((v - 0.02) / 0.02) ** 2)) for v in (um, u))
            dz = np.diff(dz)

            def F(q, s=1, z=z, dz=dz):
                k2, v = w * w + q, []
                for x0, sg, i in ((LI + 1, -1, a), (RO, 1, b - 1)):
                    x = x0 + sg * z
                    t = g.t[i] - Op**2 * 64 * (z * (1 - z)) ** 3 / w**2
                    k = Op * 0.77
                    v.append(
                        chain(steps(0 * t, -w * t * x, (w * g.ie[i] - k2 / (w * t)) / x, 0 * t, sg * dz))
                        @ np.array([x0, -sg * w / k])
                    )
                A = (
                    0 * g.x[a:b],
                    -w * g.t[a:b] * g.x[a:b],
                    (w * g.ie[a:b] - k2 / (w * g.t[a:b])) / g.x[a:b],
                    0 * g.x[a:b],
                )
                y = chain(steps(*A, g.d[a:b])) @ v[0]
                return y[0] * v[1][1] - y[1] * v[1][0]

            f = [newton(F, z0) for z0 in (0.1 + 0.1j, -0.1 + 0.05j, -0.5 + 0.02j, -1.2 + 0.05j, 1 + 1j)]
            r.append(min((q for q in f if abs(F(q)) < 1e-6 * abs(F(q + 0.1)) and abs(q) < 5), key=loss))
        ok &= abs(r[0] - r[1]) < 1e-3 and loss(r[0]) > 1e5
        o.append(f'{Op}: least lossy q {r[0]:.3f} ({r[1]:.3f} by another path), loss {loss(r[0]):.2g}/m')
    return ok, '; '.join(o)


def n9():
    """who carries the current, and what it asks"""
    x = np.linspace(LI, LI + 1, 4001)
    j = current(x)
    b = field(x)
    jp = j.max()
    xp = x[j.argmax()]
    bp = b[j.argmax()]
    o, ok = [], True
    for Op in (475.0, 1000.0):
        n = nlam(Op) / LC**3
        beta = jp * MC / Op**2 / X_.get('grip', 1)
        bm = j * MC / Op**2
        Efield = bm * b
        F = beta * E * C0 * bp * BC
        gam = 1 / math.sqrt(1 - beta**2)
        ok &= near(beta, jp * BC / MU0 / LU / (n * E * C0), 1e-3) and beta < 1
        o.append(
            f'{Op:.0f}: pace {beta:.4f} c at the peak (weight x{gam:.1f}), E up to {Efield.max()*C0*BC:.2g} V/m, '
            f'{F:.2g} N on each, extra push E^2 {np.max(Efield**2)/2*U:.2g} Pa, motion along '
            f'{n*ME*C0**2*gam*beta**2:.2g} Pa'
        )
    g = G_()
    f = lambda s: np.sum((g.j * g.b * g.d)[slice(*g.seg[s])]) * U
    mix = jp / (w * bp)
    ln = np.gradient(np.log(np.maximum(b * x, 1e-300)), x)
    i = j.argmax()
    ok &= near(mix, ln[i] / w, 5e-3)
    edge = x[np.argmax(ln < w)] - LI
    n8 = (4 * 6.8e28 / (HB * C0 * (3 * math.pi**2) ** (1 / 3))) ** 0.75
    pf8 = (3 * math.pi**2 * n8) ** (1 / 3) * LC
    v8 = 6.8e28 / (LU / 2.2) / (n8 * E * bp * BC) / C0
    return ok, '; '.join(o) + (
        f'; load on what holds them {f(0):.3g} and {-f(2):.2g} Pa of the {BUDGET:.3g}; mixed answer at the peak '
        f'{mix:.3f}/pace = slope of ln(xB) over k {ln[i]/w:.3f}; over 1 in the outer '
        f'{edge:.2f} of the wall even at c; a dense gas in the core instead: {n8:.2g}/m^3, {pf8*.511:.0f} MeV, '
        f'pace {v8:.1g} c'
    )


def n10():
    """the thread's 1.35863% at p^2 = 38 b"""
    b = float(field(np.array([LI + 1.0]))[0])
    H = CC / (LI + 1)
    u = U * 4 * math.pi * AL

    def PM(mu):
        j = np.arange(int((mu * mu - 1) / 2 / b + 1e-12) + 1)
        m = np.sqrt(1 + 2 * j * b)
        p = np.sqrt(np.maximum(mu * mu - m * m, 0))
        c = 2 - X_.get('spin', 1) * (j == 0)
        l = np.log((mu + p) / m)
        return (
            b / 4 / math.pi**2 * np.sum(c * (mu * p - m * m * l)),
            np.sum(c * (mu * p - m * m * l - 2 * j * b * l)) / 4 / math.pi**2,
        )

    best = max(
        (PM(math.sqrt(1 + 2 * i * b) * (1 - 1e-13))[1] * 4 * math.pi * AL / H, 2 * i)
        for i in range(1, 40)
        if PM(math.sqrt(1 + 2 * i * b) * (1 - 1e-13))[0] * u <= BUDGET
    )
    top = brentq(lambda m: PM(m)[0] * u - BUDGET, 20, 100)
    best = max(best, (PM(top)[1] * 4 * math.pi * AL / H, 'at the cap'))
    return near(best[0], THREAD['bound'], 1e-4) and best[1] == 38, f'{100*best[0]:.5f}% at p^2 = {best[1]} b'


def n11():
    """knocks against the nuclei (recalled rate for a gas with no field): nu = 4 Z a^2 E_F ln / 3 pi, Z ln = 1"""
    o = []
    for Op, ef in ((475, 1.11), (1000, 2.40)):
        nu = 4 * AL**2 * ef / 3 / math.pi * MC
        slide = MC * 50 / nu / (474.8 / Op) ** 2 / ef * LU / C0
        o.append((nu, nu / THREAD['nu'], THREAD['loss'][Op] * nu / THREAD['nu'], slide))
    return o[0][1] > 1e4, '; '.join(
        f'nu {a:.2g} c/L, {b:.2g} times the thread\'s, still metal then loses {c:.1g}/m; drifting electrons slide '
        f'across their wall in {d:.1g} s'
        for a, b, c, d in o
    )


CHECKS = [
    ('N1', 'the thread\'s metal', n1),
    ('N2', 'the electrons', n2),
    ('N3', 'their answer', n3),
    ('N4', 'the wave across, drifting walls', n4),
    ('N5', 'the same in time', n5),
    ('N6', 'the wave along the lines', n6),
    ('N7', 'no field, memory', n7),
    ('N8', 'a gas as thick as the current', n8),
    ('N9', 'who carries the current', n9),
    ('N10', 'the bound current\'s best', n10),
    ('N11', 'knocks', n11),
]
MUTANTS = [
    ('vac', 0, n1, 'no vacuum answer in the gap'),
    ('sea', 0, n3, 'pairs with the sea of filled states left out'),
    ('hall', 0, n4, 'the mixed part left out'),
    ('hall', -1, n5, 'the mixed part turned round'),
    ('along', 0, n6, 'the vacuum\'s pull along the lines left out'),
    ('speed', 1e-4, n7, 'electrons that stand still'),
    ('side', -1, n8, 'the pole passed on the wrong side'),
    ('grip', 0.5, n9, 'half the charge drifting'),
    ('spin', 0, n10, 'two spins in the lowest level'),
]


def main():
    t = time.time()
    arg = sys.argv[1] if len(sys.argv) > 1 else '--selftest'
    bad = 0
    if arg == '--mutants':
        for k, v, f, why in MUTANTS:
            X_.clear()
            X_[k] = v
            try:
                ok = f()[0]
            except Exception as e:
                ok = False
                why += f' (stopped: {type(e).__name__})'
            bad += bool(ok)
            print(('MISSED ' if ok else 'caught ') + why, flush=True)
        X_.clear()
        print(f'{len(MUTANTS)-bad} of {len(MUTANTS)} caught, {time.time()-t:.0f} s')
        return bad
    pick = sys.argv[2:]
    for n, what, f in CHECKS:
        if pick and n not in pick:
            continue
        t1 = time.time()
        ok, s = f()
        bad += not ok
        print(f'{"ok  " if ok else "FAIL"} {n:4}{what}: {s} [{time.time()-t1:.1f} s]', flush=True)
    print(f'{len(CHECKS)-bad} of {len(CHECKS)}, {time.time()-t:.0f} s')
    return bad


if __name__ == '__main__':
    sys.exit(1 if main() else 0)
