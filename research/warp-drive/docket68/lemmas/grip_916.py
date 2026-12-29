#!/usr/bin/env python3
"""grip_916.py -- entry 8168942817 checked: a field with four marks on a bulk that differs from flat by size alone; the
guide whose electrons run along the lines, with lines outside; how its inner wall bends; what could hold it.

Page: GRIP-916.md.  Lengths L = 3.97744e-10 m, fields Bc (4.414e9 T) or Bc/mu0, rates c/L, energies "common units":
Bc^2/mu0 L^2, per length and per bend^2, without the factor pi.  The guide's sizes are the thread's (grip_906.py); only
the vacuum's one loop and those sizes are taken from there, all else is own code.
Bend: x(r) cos(m f + k z) across, y(r) along the wall and across the lines; both kept, then y at its best (own sums), and
Newcomb's reduced form beside it.  A bend may jump where its own pitch meets the lines' (F = k Hz + m Hf/r = 0).
Run: python3 grip_916.py [--selftest | --mutants] [names]        (numpy, scipy; under a minute each)
"""

import importlib.util, itertools, math, os, random, sys, time
from fractions import Fraction as Q
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.special import ive, kve

HERE = os.path.dirname(os.path.abspath(__file__))
X_ = {}  # mutants switch one thing each
_G = []


def G6():  # grip_906.py, for the vacuum's one loop
    if not _G:
        p = next(q for d in (HERE,) if os.path.exists(q := os.path.join(d, 'grip_906.py')))
        s = importlib.util.spec_from_file_location('grip_906', p)
        _G.append(importlib.util.module_from_spec(s))
        s.loader.exec_module(_G[0])
    return _G[0]


BC, MU0, LU, C0 = 4.41400528e9, 1.25663706e-6, 3.97744e-10, 299792458.0
CC, LI, RO, OP = 718.7, 6.687, 16.13, 1000.0
A2 = LI + 1
UN = BC**2 / MU0
MU = LU / (1.054571817e-34 / 9.1093837e-31 / C0)
RHO = OP**2 / MU**2 * 1836.15267  # the ions' own weight, one proton each, in UN
MP = 1.67262192e-27
NI = RHO * UN / MP / C0**2
GN = 6.6743e-11
near = lambda a, b, t: abs(a - b) <= t * abs(b)


def W(u):
    u = np.clip(u, 0, 1)
    return u**4 * (35 - 84 * u + 70 * u**2 - 20 * u**3)


dW = lambda u: 140 * u**3 * (1 - u) ** 3
_U = np.linspace(0, 1, 4001)


def _run(f):  # running sum from u to 1
    c = np.r_[0, np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(_U))]
    return c[-1] - c


CIN = CubicSpline(_U, _run(2 * CC**2 * W(_U) * dW(_U) / (LI + _U) ** 2))


class Guide:
    """lines everywhere along the current; far: lines outside, along the guide; or gap: those in the gap"""

    def __init__(s, far=60.0, b=RO, gap=None):
        x = b + 1 - _U
        c = _run(2 * CC**2 * W(_U) * dW(_U) / x**2)
        s.need = float(c[0])
        g2 = far**2 - s.need if gap is None else gap**2
        if g2 < 0:
            raise ValueError('no such guide')
        s.b, s.g2, s.gap, s.core = b, g2, math.sqrt(g2), math.sqrt(g2 + float(CIN(0)))
        s.o, s.far = CubicSpline(_U, g2 + c), math.sqrt(g2 + s.need)  # u = 0 at the outer edge

    def inner(s, r):
        u = r - LI
        return CC * W(u) / r, np.sqrt(s.g2 + CIN(np.clip(u, 0, 1))), CC * dW(np.clip(u, 0, 1)) / r

    def outer(s, r):
        u = np.clip(s.b + 1 - r, 0, 1)
        return CC * W(u) / r, np.sqrt(np.maximum(s.o(u), 1e-12)), -CC * dW(u) / r


# ---- the bend
T5, W5 = (lambda g: ((g[0] + 1) / 2, g[1] / 2))(np.polynomial.legendre.leggauss(6))


def newcomb(E, k, m, r):
    Bt, Bz, _ = E.inner(r)
    k2 = k * k + m * m / r**2
    F = k * Bz + m * Bt / r
    g = (k2 * r * r - 1) / (k2 * r * r) * r * F * F + 2 * k * k / (r * k2 * k2) * (k * Bz - m * Bt / r) * F
    return r * F * F / k2, g, (k * k * r * r * Bz**2 - m * m * Bt**2) / (k2 * r * r), F


bes = lambda m, z: (ive(m, z), ive(m - 1, z) - m / z * ive(m, z), kve(m, z), -kve(m - 1, z) - m / z * kve(m, z))


def rooms(E, k, m):
    """what the lines cost in the core, in the gap (2 x 2: inner wall, outer wall) and outside, for bends of one"""
    q = abs(k)
    I, dI, _, _ = bes(m, q * LI)
    core = LI * (k * E.core) ** 2 * I / q / dI
    x, y = q * A2, q * E.b
    a, c = bes(m, x), bes(m, y)
    s = math.exp(x - y)
    M = np.array([[a[1] * s, a[3]], [c[1], c[3] * s]]) * q
    V = np.array([[a[0] * s, a[2]], [c[0], c[2] * s]])
    S = np.diag([k * E.gap + m * CC / A2**2, k * E.gap + m * CC / E.b**2])
    P = S @ np.diag([-A2, E.b]) @ V @ np.linalg.inv(M) @ S
    z = q * (E.b + 1)
    _, _, K, dK = bes(m, z)
    return core, (P + P.T) / 2, -(E.b + 1) * (k * E.far) ** 2 * K / q / dK * X_.get('outside', 1)


def block(field, k, m, stiff, x):
    """a wall's cost, y at its best; stiff(B^2): what each piece's shift costs by itself"""
    d = np.diff(x)[:, None]
    r = x[:-1, None] + d * T5
    Bt, Bz, jz = field(r)
    B2, F, al, ro = Bt**2 + Bz**2, k * Bz + m * Bt / r, jz / Bz * X_.get('drive', 1), stiff(Bt**2 + Bz**2)
    dt, dz = jz - Bt / r, -jz * Bt / Bz
    l1, l0 = k * Bt - m / r * Bz, k * dt - m / r * (dz + Bz / r) - al * F
    D = B2 / (B2 * (k * k + m * m / r**2) + ro)
    y0 = dz + Bz / r
    p0 = (F * F + dt**2 + y0**2 - D * l0 * l0 - al * (dt * Bz - y0 * Bt) + ro) * r
    p1, p2 = (Bt * dt + Bz * y0 - D * l1 * l0) * r, (B2 - D * l1 * l1) * r
    u, v, w = 1 - T5, T5, W5 * d
    a = ((p0 * u * u - 2 * p1 * u / d + p2 / d**2) * w).sum(1)
    c = ((p0 * v * v + 2 * p1 * v / d + p2 / d**2) * w).sum(1)
    o = ((p0 * u * v + p1 * (u - v) / d - p2 / d**2) * w).sum(1)
    return np.r_[a, 0] + np.r_[0, c], o


def whole(E, k, m, stiff, n=151, walls=1):
    """the matrix of all: walls = 1: the return wall fixed; 2: both free"""
    D, O = block(E.inner, k, m, stiff, np.linspace(LI, A2, n))
    c, P, out = rooms(E, k, m)
    D[0] += c
    D[-1] += P[0, 0]
    if walls == 1:
        return D, O
    D2, O2 = block(E.outer, k, m, stiff, np.linspace(E.b, E.b + 1, n))
    D2[0] += P[1, 1]
    D2[-1] += out
    return np.r_[D, D2], np.r_[O, P[0, 1], O2]


def firm(D, O):  # costs something whatever the bend?
    p = D[0]
    for d, o in zip(D[1:], O):
        if p <= 0:
            return False
        p = d - o * o / p
    return p > 0


def root(f, lo, hi, n=36):
    if f(lo):
        return 0.0
    for _ in range(n):
        z = math.sqrt(lo * hi)
        lo, hi = (lo, z) if f(z) else (z, hi)
    return hi


def growth(E, k, m, heavy=1.0, **kw):
    """rate, c/L: the lines' own weight B^2 and the ions' (heavy: protons to each); lines in empty room answer at once"""
    own = X_.get('own', 1)
    return math.sqrt(root(lambda g: firm(*whole(E, k, m, lambda B2: (heavy * RHO + own * B2) * g, **kw)), 1e-13, 4.0))


def spring(E, k, m):
    """least spring, UN/L^2, from each piece of wall to something that stays put"""
    return root(lambda g: firm(*whole(E, k, m, lambda B2: g + 0 * B2)), 1e-9, 1e6)


def worst(f, ms, top, n=26, low=0.01, both=False):
    b = (0.0, 0.0, 0)
    for m in ms:
        for k in m * np.geomspace(low, top, n):
            for s in (-1, 1) if both else (-1,):
                b = max(b, (f(s * k, m), s * k, m))
    return b


pitch = lambda E: min(4.0, CC / A2**2 / max(E.gap, 1e-3))


def meet(E, k, m):
    f = lambda r: float(newcomb(E, k, m, r)[3])
    return brentq(f, LI, A2, xtol=1e-14) if f(LI) * f(A2) < 0 else None


def least(E, k, m):
    """least cost with the return wall and the inner wall's inner face held, outer face moved by one; it may jump at the
    meeting place; by Newcomb's form and by our own; and the same for a jump and nothing else"""
    rs = meet(E, k, m)
    x = np.sort(rs + np.r_[0, np.geomspace(1e-9, 1, 300)] * (A2 - rs))
    d = np.diff(x)[:, None]
    r = x[:-1, None] + d * T5
    f, g, _, _ = newcomb(E, k, m, r)
    u, v, w = 1 - T5, T5, W5 * d
    D = np.r_[((g * u * u + f / d**2) * w).sum(1), 0] + np.r_[0, ((g * v * v + f / d**2) * w).sum(1)]
    O = ((g * u * v - f / d**2) * w).sum(1)
    end = float(newcomb(E, k, m, A2)[2])
    gap = rooms(E, k, m)[1][0, 0]

    def fold(D, O):
        p = D[0]
        for a, o in zip(D[1:], O):
            p = a - o * o / p
        return float(p)
    D1, O1 = block(E.inner, k, m, lambda B2: 0 * B2, x)
    return fold(D, O) + end + gap, fold(D1, O1) + gap, float((g * w).sum()) + end, gap, rs - LI


def theirs(E, k, wide=0.04, nodes=48):
    """a bend that rises from nought to one by the wall's own step W, `wide` broad, at the meeting place"""
    rs = meet(E, k, 1)
    x, w = np.polynomial.legendre.leggauss(nodes)
    tot = 0.0
    for a, b in ((rs - wide / 2, rs + wide / 2), (rs + wide / 2, A2)):
        r = (a + b) / 2 + (b - a) / 2 * x
        t = (r - rs) / wide + 0.5
        f, g, _, _ = newcomb(E, k, 1, r)
        s = dW(np.clip(t, 0, 1)) / wide
        tot += float(np.sum(w * (f * s * s + g * W(t) ** 2))) * (b - a) / 2
    return tot + float(newcomb(E, k, 1, A2)[2]), rooms(E, k, 1)[1][0, 0]


def even(E, k, m=1, walls=1, n=101):
    D, O = whole(E, k, m, lambda B2: 0 * B2, n, walls)
    return float(D.sum() + 2 * O.sum())


# ---- A. four marks in eight directions
def star(form, p, om2, n=8):
    """Hodge's star for the shape om2 x (-1, 1, ..., 1), exact; om2 = size^2"""
    g = [-om2] + [om2] * (n - 1)
    vol, out = om2 ** (n // 2), {}
    for I, c in form.items():
        J = tuple(i for i in range(n) if i not in I)
        sgn = (-1) ** sum(a > b for a, b in itertools.combinations(I + J, 2))
        f = vol * c * sgn
        for i in I:
            f /= g[i]
        out[J] = f
    return out


def rnd(R, ids, p):
    return {I: Q(R.randint(-9, 9), R.randint(1, 5)) for I in itertools.combinations(ids, p)}


def a1():
    """the size drops out for four marks, not for two; the star of a product; all splits"""
    R, ok, o = random.Random(916), True, []
    for p in (2, 3, 4):
        f, s = rnd(R, range(8), p), Q(R.randint(2, 9), R.randint(1, 9))
        a, b = star(f, p, s), star(f, p, Q(1))
        r = {a[J] / b[J] for J in b if b[J]}
        ok &= r == {s ** (4 - p + X_.get('marks', 0))}
        o.append(f'{p} marks: size^{8-2*p}')
    for q in range(5):  # F with 4-q marks on ours, omega with q outside
        F, om = rnd(R, range(4), 4 - q), rnd(R, range(4, 8), q)
        G = {I + J: F[I] * om[J] for I in F for J in om}
        a = star(G, 4, Q(7, 3))
        f4 = star(F, 4 - q, Q(1), 4)
        w4 = {}
        for I, c in om.items():  # flat outside four, all plus
            J = tuple(i for i in range(4, 8) if i not in I)
            w4[J] = c * (-1) ** sum(x > y for x, y in itertools.combinations(I + J, 2))
        want = {I + J: f4[I] * w4[J] for I in f4 for J in w4}
        r = {a[I] / want[I] for I in want if want[I]}
        ok &= len(r) == 1 and abs(next(iter(r))) == 1
    return ok, '; '.join(o) + '; star(F ^ w) = +-star F ^ star w for all five splits, any size'


def a2():
    """each number of a closed, co-closed form is its own mean over any ball: |w|^2 <= weight/(pi^2 R^4/2)"""
    R, ok = random.Random(2), True
    for _ in range(20):
        c, q = R.randint(-9, 9), [Q(R.randint(-9, 9)) for _ in range(3)]
        q.append(-sum(q) + X_.get('bent', 0))  # sum of second slopes nought: harmonic
        for rad in (1, 10, 1000):
            ok &= c + sum(q) * Q(rad * rad, 6) == c  # mean of w_i^2 over a ball of radius R in four: R^2/6
    x = np.random.default_rng(3).normal(size=(400000, 4))
    x *= (np.random.default_rng(4).random(400000) ** 0.25 / np.linalg.norm(x, axis=1))[:, None]
    ok &= near(float((x[:, 0] ** 2).mean()), 1 / 6, 0.01)
    cap = [1 / (math.pi**2 * r**4 / 2) for r in (1, 1e3, 1e6)]
    return ok, (f'|w|^2 at any spot under weight x {cap[0]:.2f}, {cap[1]:.0e}, {cap[2]:.0e} for balls of 1, 1e3, 1e6: '
                'nought')


def a3():
    """closed outsides, and a thing cut out of the endless one"""
    def betti(*f):
        p = np.array([1])
        for g in f:
            p = np.convolve(p, g)
        return list(p) + [0] * 5
    S1, S2, S4 = [1, 1], [1, 0, 1], [1, 0, 0, 0, 1]
    b = [betti(*z)[2] for z in ([S4], [S2, S2], [S1] * 4, [S1, S1, S2])]
    ok = b == [0, 2, 6, 2]
    sides = [2.0, 3.0, 5.0, 7.0]
    s2 = [2 * v for v in sides]
    wt = lambda s: s[2] * s[3] / (s[0] * s[1])  # one whole flux through face 12
    ok &= near(wt(sides) * X_.get('length', 1), wt(s2), 1e-12)
    # a ring of radius R, thickness e R: weight per flux^2 is its self-pull in four directions
    o = []
    for e in (0.3, 0.1, 0.01):
        t = np.linspace(0, math.pi, 400001)
        y = np.cos(t) / (2 * (1 - np.cos(t)) + e * e)
        num = float(np.sum((y[1:] + y[:-1]) / 2) * (t[1] - t[0])) / math.pi
        law = (1 + e * e / 2) / math.sqrt(e * e * (e * e + 4)) - 0.5
        ok &= near(num, law, 1e-4)
        o.append(f'{law:.2f}')
    return ok, (f'plain lights for a closed outside: ball S4 {b[0]}, S2xS2 {b[1]}, four rings {b[2]}, two rings and '
                f'S2 '
                f'{b[3]}; their weight has no length in it; a ring cut out of the endless four, thickness 0.3, 0.1, '
                f'0.01 '
                f'of its radius: one light, weight {", ".join(o)} per flux^2; a ball: none')


def a4():
    """driven: two sheets that fill two outside directions; a term on our plane"""
    y = np.r_[0, np.geomspace(1e-4, 1e4, 200001)]
    f = 3 / (16 * math.pi**3) * 2 * math.pi * y * (1 + y * y) ** (-2.5 + X_.get('ways', 0))
    s = float(np.sum((f[1:] + f[:-1]) / 2 * np.diff(y)))
    ok = near(s, 1 / (8 * math.pi**2), 1e-4)
    # a ball of radius h in four directions: mean of its own potential
    r = np.linspace(0, 1, 20001)
    g = (2 - r * r) * 4 * r**3
    G = float(np.sum((g[1:] + g[:-1]) / 2) * (r[1] - r[0])) / (4 * math.pi**2)
    ok &= near(G, 1 / (3 * math.pi**2), 1e-6)
    return ok, (f'potential between them 1/(8 pi^2 r^3) = {s:.6f}/r^3, no 1/r; a term K on the plane, h wide, holds '
                f'its '
                f'lights up to a reach sqrt(K G) = {math.sqrt(G):.3f} sqrt(K)/h and has to name two outside '
                f'directions')


# ---- B. the guide
def b1():
    """fields, least lines outside, flow"""
    E = Guide(60.0)
    lo = math.sqrt(E.need)
    p = []
    for f, a in ((E.inner, LI), (E.outer, RO)):
        r = np.linspace(a + 1e-4, a + 1 - 1e-4, 20001)
        Bt, Bz, jz = f(r)
        push = np.gradient(Bz**2 / 2, r) + jz * Bt
        ok = np.abs(push).max() < 2e-3 * np.abs(jz * Bt).max()
        jp = jz * Bt / Bz
        v = np.hypot(jz, jp) / (OP**2 / MU)
        turn = OP**2 / MU**2 * (jp / (OP**2 / MU)) ** 2 / r
        p.append((float(v.max()), float((jp / (OP**2 / MU)).__abs__().max()), float(turn.max() / np.abs(jz * Bt).max())))
    I = 2 * math.pi * CC * BC * LU / MU0
    ok &= near(I, 6.309e9, 1e-4) and near(lo * X_.get('need', 1), 43.4703, 1e-5) and max(z[0] for z in p) < 0.5
    return ok, (f'{I/1e9:.3f} GA; lines along: core {E.core:.2f}, gap {E.gap:.2f}, outside 60 Bc; the return current '
                f'can end the ring field only from {lo:.3f} on (gap then nought, core {Guide(gap=0.0).core:.2f}); '
                f'pace of '
                f'the electrons {p[0][0]:.3f}, {p[1][0]:.3f} at most, round the guide {p[0][1]:.3f}, {p[1][1]:.3f}; '
                f'what '
                f'their turning asks {p[0][2]:.0e}, {p[1][2]:.0e} of the old push')


def b2():
    """the ends' push, with the vacuum's one loop"""
    G = G6()
    b = np.linspace(0, 300, 60001)
    h = G.HB_(b) if not X_.get('plain') else b
    U = CubicSpline(b, np.r_[0, np.cumsum((h[1:] + h[:-1]) / 2 * np.diff(b))])
    inv = G.BH_ if not X_.get('plain') else (lambda z: z)
    o = {}
    for far in (None, 50.0, 60.0, 75.0):
        E = Guide(far) if far else Guide(gap=0.0)
        H0 = far or 0.0
        b0 = float(inv(H0)) if far else 0.0
        out, side = -float(U(b0)) + H0 * b0 * (1 - 1), float(U(b0)) - H0 * b0  # along: tension; across
        tot = vir = 0.0
        segs = [(np.linspace(1e-6, LI, 1001), None), (np.linspace(LI, A2, 2001), E.inner),
                (np.linspace(A2, RO, 2001), None), (np.linspace(RO, RO + 1, 2001), E.outer)]
        for i, (r, f) in enumerate(segs):
            Bt, Bz = f(r)[:2] if f else ((0 * r, 0 * r + E.core) if i == 0 else (CC / r, 0 * r + E.gap))
            if not far:
                Bz = 0 * r  # the old guide: no lines along it at all
            H = np.hypot(Bt, Bz)
            B = inv(H)
            u, q = U(B), np.where(H > 0, B / np.maximum(H, 1e-12), 1)
            z = 2 * math.pi * r * (Bz**2 * q - H * B + u - (H0 * b0 - H0 * b0 + U(b0)))
            tot += float(np.sum((z[1:] + z[:-1]) / 2 * np.diff(r)))
            z = 2 * math.pi * r * (-2 * (H * B - u) + Bt**2 * q + 2 * (H0 * b0 - U(b0)))
            vir += float(np.sum((z[1:] + z[:-1]) / 2 * np.diff(r)))
        o[far] = (tot * UN * LU**2 / 1e12, vir * UN * LU**2 / 1e12)
    ok = near(-o[60.0][0], 3.269, 2e-4) and near(-o[None][0], 3.269, 5e-4) and abs(o[60.0][1]) < 1e-3
    return ok, 'pull along the guide over the outside\'s, TN: ' + '; '.join(
        f'{"old guide" if k is None else k}: {v[0]:.4f}' for k, v in o.items()) + \
        f' (under nought: it pushes its ends apart); check, sideways sum {o[60.0][1]:.0e}'


def b3():
    """who bears the lines outside"""
    p = 60**2 / 2 * UN
    S = 98e9
    r0 = (RO + 1) * LU
    B = math.sqrt(2 * MU0 * S)
    o = []
    for h in (CC / (RO + 1), 60.0 * X_.get('far', 1), 43.4703):  # a ring field that starts at r0
        R = r0 * h * BC / B
        E = math.pi * (h * (RO + 1)) ** 2 * UN * LU**2 * math.log(R / r0)
        o.append((R, E / 3 / S))
    ok = near(p, 2.79e28, 1e-3) and near(o[0][1], 270, 0.02) and near(o[1][0], 3.64, 0.005)
    return ok, (f'60 Bc push sideways with {p:.3g} Pa at any distance, {p/S:.2g} times what 98 GPa bears; turned '
                f'into a '
                f'ring field at the outer wall they are down to that at {o[1][0]:.2f} m and ask {o[1][1]:.0f} m^3 of '
                f'holder a metre; for 43.47 Bc {o[2][0]:.2f} m, {o[2][1]:.0f}; the ring field '
                f'alone, GRIP-910, {o[0][0]:.2f} m, {o[0][1]:.0f}')


# ---- C. the bend
def c1():
    """their figures"""
    E = Guide(60.0)
    k = -0.12 * X_.get('sign', 1)
    a, g = theirs(E, k)
    a96, _ = theirs(E, k, nodes=96)
    ok = near(a, -3581.87, 2e-6) and near(g, 2256.90, 2e-6) and near(a96, a, 1e-6)
    r = [sum(theirs(Guide(f), k)) for f in (50.0, 75.0)]
    return ok and max(r) < 0, (
        f'wall {a:.2f} ({a96:.2f} at 96 nodes), gap {g:.2f}, sum {a+g:.2f}: their bend is the wall\'s own step, 0.04 '
        f'L '
        f'= '
        f'{0.04*LU*1e12:.0f} pm broad, at u = {meet(E, k, 1)-LI:.4f}; at 50, 75: {r[0]:.0f}, {r[1]:.0f}; one ion skin '
        f'c/w_pi = {math.sqrt(1836.15)/OP*LU*1e12:.0f} pm')


def c2():
    """the least for that length, by two roads; an even bend"""
    o, ok = [], True
    for far in (50.0, 60.0, 75.0):
        n, own, wall, gap, u = least(Guide(far), -0.12, 1)
        ok &= near(n, own, 2e-4) and n < 0
        o.append(f'{far:.0f}: {n:.0f} (own form {own:.0f})')
    e = [even(Guide(60.0), k) for k in (-0.12, -0.083)]
    ok &= e[0] > 0 > e[1]
    return ok, (f'least at kL = -0.12: {"; ".join(o)}; the whole wall moved alike, bias 60: {e[0]:+.0f} at -0.12, '
                f'{e[1]:+.0f} at -0.083')


def c3():
    """all lengths, by bias: rate; and where an even bend turns"""
    o, r = [], {}
    for far in (45.0, 50.0, 60.0, 75.0, 100.0):
        E = Guide(far)
        q = CC / A2**2 / E.gap
        r[far] = v = worst(lambda k, m: growth(E, k, m), (1,), 1.02 * q, n=40)
        r[-far] = u = max((growth(E, -m * q * z, m, n=401), -m * q * z, m) for m in (2, 4, 8, 12)
                          for z in (0.88, 0.92, 0.95, 0.97, 0.985))
        o.append(f'{far:.0f}: {v[0]:.2g} at {v[1]:.2g}, with more ripples round {u[0]:.2g} (m = {u[2]})')
    f = lambda far: min(even(Guide(far), k, n=61) for k in -np.linspace(0.05, 0.13, 17))
    t = brentq(f, 50, 56, xtol=0.01)
    ok = near(r[60.0][0], 0.0837, 0.03) and max(r[50.0][0], r[-50.0][0]) < 0.009 and near(t, 52.57, 2e-3)
    return ok, f'greatest rate, c/L, by bias: {"; ".join(o)}; an even bend costs nothing from {t:.2f} on'


def c4():
    """the least bias: no lines along the gap"""
    E = Guide(gap=0.0 + X_.get('some', 0))
    E1 = Guide(gap=1e-3 + X_.get('some', 0))
    top = min(30, 0.99 * CC / A2**2 / E1.gap)
    still = [least(E1, -m * z, m)[0] for m in (1, 2, 3, 8) for z in np.geomspace(0.004, top, 40)]
    edge = [least(Guide(gap=g), -0.98 * CC / A2**2 / g, 1)[0] for g in (3.0, 6.0, 11.6)]
    a = worst(lambda k, m: growth(E1, k, m), (1, 2, 3, 4), 3.0, both=True, low=0.003, n=22)
    k = -np.geomspace(0.004, 0.09, 30)
    far = [max(growth(Guide(gap=1e-3, b=b), z, 1) for z in k) for b in (30.0, 35.0, 60.0, 1e3)]
    v = [z for z in np.linspace(0.05, 0.09, 81) if growth(Guide(gap=1e-3, b=1e3), -z, 1) > 1e-6]
    two = max((growth(E1, z, 1, walls=2), z) for z in k)
    ok = min(still) > 0 > max(edge) and a[0] == 0 and far[0] == 0 and far[1] > 0
    ok &= near(two[0], 1.0e-3, 0.1) and near(v[-1], 0.072, 0.05)
    s = 2 * math.pi / v[-1] * LU * 1e9
    return ok, (f'bias {E.far:.2f}: least cost over nought, jumps let in, m = 1, 2, 3, 8, k/m to 30 '
                f'({min(still):.0f}); rate '
                f'{a[0]:.2g}; a gap field of 3, 6, 11.6 Bc: {edge[0]:.2g}, {edge[1]:.2g}, {edge[2]:.2g}; return wall '
                f'at 30, '
                f'35, 60, 1000 L: {", ".join(f"{z:.2g}" for z in far)}; alone it buckles beyond {s:.0f} nm; '
                f'both walls free: {two[0]:.2g} at {two[1]:.2g}')


def c5():
    """the return wall's distance, gap field kept"""
    o = {}
    for b in (8.0, 9.0, 12.0, RO):
        E = Guide(gap=Guide(60.0).gap, b=b)
        o[b] = worst(lambda k, m: growth(E, k, m), (1, 2), pitch(E), n=30)
    ok = o[8.0][0] == 0 and o[12.0][0] < 0.01 < 0.07 < o[RO][0] * X_.get('dist', 1)
    return ok, 'rate by the return wall\'s place: ' + '; '.join(f'{b}: {v[0]:.2g}' for b, v in o.items())


def c6():
    """how fast, against the light and the weights"""
    E = Guide(60.0)
    k = -np.linspace(0.07, 0.1, 13)
    g = [max(growth(E, z, 1, heavy=h) for z in k) for h in (1, 29084)]
    t = [LU / C0 / z for z in g]
    stay = 1 / 0.573
    sp = max(max(spring(E, z, 1) for z in k), max(spring(E, z, 2) for z in -np.linspace(0.3, 0.55, 9)))
    per = sp * UN / LU**2 / NI
    ok = near(t[0], 1.58e-17, 0.03) and near(per, 5.0e7, 0.05) and t[1] < 1e-14
    fire = 1.5e27 / (E.core**2 * UN)
    n = np.linspace(LI + 0.05, LI + 0.95, 2001)
    Bt, Bz, jz = E.inner(n)
    v = np.hypot(jz, jz * Bt / Bz) / (OP**2 / MU)
    flow = float((OP**2 / MU**2 * v * v / (Bt**2 + Bz**2)).max())
    drift = float(v.max()) * 0.083
    return ok, (f'{g[0]:.3g} c/L: {t[0]:.2g} s, {t[0]*C0*1e9:.1f} nm of light\'s way; with the anchor\'s weight '
                f'{t[1]:.2g} s, '
                f'{t[1]*C0*1e6:.2f} um; light stays {stay:.1f} m: {stay/C0/t[0]:.0e}, {stay/C0/t[1]:.0e} times that; '
                f'the '
                f'lines\' own weight is {E.core**2/RHO:.1f} of the ions\'; spring to something that stays put: '
                f'{per:.2g} N/m an ion (theirs 5.56e13); the electrons carry it along by {drift:.2f} at most; their '
                f'flow lowers the lines\' pull by {flow:.0e}, the gas\'s own push '
                f'along them by {fire:.0e}'), per


def c7():
    """both walls as one: a law by hand"""
    o, ok = [], True
    ring = 3264507067936.3 / UN / LU**2 / math.pi
    for far in (50.0, 60.0, 100.0):
        E = Guide(far)
        v = (even(E, 1e-3, walls=2) + even(E, -1e-3, walls=2)) / 2e-6
        law = 2 * far**2 * (RO + 1) ** 2 - ring
        ok &= near(v, law, 0.01)
        o.append(f'{far:.0f}: {v:.4g} ({law:.4g})')
    t = math.sqrt(ring / 2) / (RO + 1)
    a = worst(lambda k, m: growth(Guide(60.0), k, m, walls=2), (1, 2), pitch(Guide(60.0)), n=24)
    return ok and near(a[0], 0.086, 0.03), (
        f'cost/k^2 of a long bend of both, and 2 H^2 R^2 less the ends\' push: {"; ".join(o)}; over nought from '
        f'{t:.1f} Bc '
        f'outside; both free at 60: rate {a[0]:.3g} at {a[1]:.2g}')


N5 = lambda t: (lambda t: t * t * (6 - 8 * t + 3 * t * t))(np.clip(t, 0, 1))


def solid(E, k, m, mu, nw=20, ng=24):
    """lines and walls, with a solid of that shear (no first modulus) from face to face that swings with the walls"""
    x = np.r_[np.linspace(LI, A2, nw + 1), np.linspace(A2, E.b, ng + 1)[1:], np.linspace(E.b, E.b + 1, nw + 1)[1:]]
    n, d = len(x), np.diff(x)[:, None]
    r = x[:-1, None] + d * T5
    where = np.r_[np.ones(nw), np.zeros(ng), 2 * np.ones(nw)]
    h, g = np.stack([1 - T5 + 0 * r, T5 + 0 * r], -1), np.stack([-1 / d + 0 * r, 1 / d + 0 * r], -1)
    M = np.zeros((3 * n, 3 * n))

    def row(**c):
        z = np.zeros(r.shape + (6,))
        for a, v in c.items():
            for i in (0, 1):
                z[..., 3 * i + 'uvw'.index(a[1])] += (np.zeros(r.shape) + v) * (h if a[0] == 'c' else g)[..., i]
        return z
    dot = lambda a, b, s: np.einsum('eq,eqi,eqj->eij', s, a, b)
    c = W5 * d * r
    t = mu * np.maximum(np.minimum(N5((r - LI) / 0.1), N5((E.b + 1 - r) / 0.1)), 1e-9) * c
    K = np.zeros((n - 1, 6, 6))
    for q, s in ((row(du=1.0), 2), (row(cu=1 / r, cv=-m / r), 2), (row(cw=-k), 2), (row(cu=m / r, dv=1.0, cv=-1 / r), 1),
                 (row(dw=1.0, cu=k), 1), (row(cv=k, cw=m / r), 1)):
        K += dot(q, q, s * t)
    for tag, f in ((1, E.inner), (2, E.outer)):
        on = (where == tag)[:, None] * c
        Bt, Bz, jz = f(np.where((where == tag)[:, None], r, LI + 0.5 if tag == 1 else E.b + 0.5))
        F, al = k * Bz + m * Bt / r, jz / Bz
        dt, dz = jz - Bt / r, -jz * Bt / Bz
        u, e = row(cu=1.0), row(cv=Bz, cw=-Bt)
        X, Y = row(cu=dt, du=Bt), row(cu=dz + Bz / r, du=Bz)
        q2, q3 = k * e + X, (m / r)[..., None] * e - Y
        Z = X * Bz[..., None] - Y * Bt[..., None]
        K += dot(u, u, F * F * on) + dot(q2, q2, on) + dot(q3, q3, on)
        for a, b, s in ((e, u, al * F * on), (u, Z, al * on / 2)):
            K -= dot(a, b, s) + dot(b, a, s)
    for e in range(n - 1):
        M[3 * e : 3 * e + 6, 3 * e : 3 * e + 6] += K[e]
    co, P, out = rooms(E, k, m)
    i, j = 3 * nw, 3 * (nw + ng)
    M[0, 0] += co
    M[i, i] += P[0, 0]
    M[j, j] += P[1, 1]
    M[i, j] += P[0, 1]
    M[j, i] += P[0, 1]
    M[-3, -3] += out
    return float(np.linalg.eigvalsh(M)[0])


def c8():
    """a solid that fills the gap: their anchor"""
    E = Guide(60.0)
    ks = [(-m * k, m) for m in (1, 2, 3) for k in np.geomspace(0.003, 0.35, 14)]
    low = lambda mu: min(solid(E, k, m, mu) for k, m in ks)
    a = low(168103.24 * X_.get('soft', 1))
    f = lambda mu: min(solid(E, -k, 1, mu) for k in np.linspace(0.05, 0.13, 7))
    t = brentq(f, 60, 400, xtol=1)
    both = min(solid(Guide(gap=1e-3), k, m, 168103.24) for k, m in ks)
    ok = a > 0 and 100 < t < 250 and low(1.2 * t) > 0 and both > 0
    return ok, (f'their anchor\'s shear, 168103 U0: least cost {a:.2g} over nought for m = 1 to 3, |k| 0.003 to 1; '
                f'enough '
                f'from {t:.0f} U0 = {t*UN:.2g} Pa = {t*UN/1.53e29:.3f} budgets on, {t*UN/5.35e11:.0e} times diamond\'s; '
                f'at the least bias too: {both:.2g}')


# ---- D. what of our map could do it
def d1():
    """by amount: light's own weight on our plane, gravity's strength, the leak's term"""
    E, ok, o = Guide(60.0), True, []
    n, own, wall, gap, _ = least(E, -0.12, 1)
    ask = [1324.97 / 2256.90, -n / gap]
    per = c6()[2]
    u = E.core**2 / 2 * UN
    for l in (0.667e-9, 10.607e-6):
        sig = 3 * C0**4 / (4 * math.pi * GN * l * l) * X_.get('sheet', 1)
        x = u / sig
        r = 0.84e-15
        g = GN * MP * 29084 * MP / r**3 * (1 + 4 * l / (3 * math.pi * r))
        leak = 3.4 / l**2 * 5.56e13 * (HBAR_C / ((1100 if l < 1e-8 else 8.9) * 1.602176634e-7)) * l / 3
        ok &= x < 1e-20 and g < 1e-3 * per and leak < 1e-3 * per
        o.append(f'l = {l:.3g} m: our plane\'s push {sig:.2g} J/m^3, light\'s weight moved by {x:.1e}; '
                 f'a tie of gravity\'s '
                 f'strength {g:.0e} N/m at best, short by {per/g:.0e}; the leak\'s term {leak:.1g} N/m, if its field '
                 f'had the '
                 f'weight that 5.56e13 asks')
    return ok, (f'light\'s weight in the gap would have to rise by {ask[0]:.2f} (their bend), {ask[1]:.2f} (the least); '
                + '; '.join(o))


HBAR_C = 1.054571817e-34 * C0
CHECKS = [('A1', 'size drops out', a1), ('A2', 'no home outside', a2), ('A3', 'closed, or cut', a3),
          ('A4', 'driven; a term', a4),
          ('B1', 'the guide', b1), ('B2', 'its ends', b2), ('B3', 'its load', b3), ('C1', 'their bend', c1),
          ('C2', 'the least', c2), ('C3', 'by bias', c3), ('C4', 'least bias', c4), ('C5', 'by distance', c5),
          ('C6', 'how fast', c6), ('C7', 'both walls', c7), ('C8', 'a solid', c8), ('D1', 'our map', d1)]
MUTANTS = [
    ('marks', 1, a1, 'the size kept for four marks'),
    ('bent', 1, a2, 'a form that isn\'t harmonic'),
    ('length', 2, a3, 'a weight that knows a length'),
    ('ways', 0.5, a4, 'one direction fewer to spread in'),
    ('need', 1.01, b1, 'the least bias 1 in 100 off'),
    ('plain', 1, b2, 'the vacuum without its loop'),
    ('far', 0.5, b3, 'half the lines outside'),
    ('sign', 1.001, c1, 'their length 1 in 1,000 off'),
    ('drive', 0, c2, 'the current\'s part left out'),
    ('own', 0, c3, 'the lines without weight'),
    ('some', 41.36, c4, 'lines along the gap after all'),
    ('dist', 0.1, c5, 'the distance without effect'),
    ('own', 0, c6, 'the lines without weight, rate'),
    ('outside', 0, c7, 'the lines outside left out'),
    ('soft', 1e-4, c8, 'an anchor ten thousand times softer'),
    ('sheet', 1e-10, d1, 'our plane far too weak'),
]


def main():
    t, bad = time.time(), 0
    arg = sys.argv[1] if len(sys.argv) > 1 else '--selftest'
    if arg == '--mutants':
        for k, v, f, why in MUTANTS:
            if sys.argv[2:] and k not in sys.argv[2:]:
                continue
            X_.clear()
            X_[k] = v
            try:
                ok = f()[0]
            except Exception as e:
                ok, why = False, why + f' (stopped: {type(e).__name__})'
            bad += bool(ok)
            print(('MISSED ' if ok else 'caught ') + why, flush=True)
        print(f'{bad} missed, {time.time()-t:.0f} s')
        return bad
    for n, what, f in CHECKS:
        if sys.argv[2:] and n not in sys.argv[2:]:
            continue
        t1 = time.time()
        r = f()
        bad += not r[0]
        print(f'{"ok  " if r[0] else "FAIL"} {n:3}{what}: {r[1]} [{time.time()-t1:.1f} s]', flush=True)
    print(f'{bad} failed, {time.time()-t:.0f} s')
    return bad


if __name__ == '__main__':
    sys.exit(1 if main() else 0)
