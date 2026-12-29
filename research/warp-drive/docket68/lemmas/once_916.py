#!/usr/bin/env python3
"""once_916.py -- item 916, ONCE: does rest at one moment mean rest always, by Einstein's plain law?

  A. what "at rest at a moment" is   a1 a field at the top of its hill, a sky at its bounce: speeds nought, no rest
     a2 638's shape passes the whole test, walls too, and only with the right clock rate   a3 a shape without speed and
     without drive, but with a field that runs in it, moves on   a4 the round moment of an even growing sky: at rest by
     a clock that stops on a ring, and by none that doesn't
  B. once, always                    b1 a small law that runs both ways, all 390,625 states   b2 small waves in 638's
     shape, plane and one wall crossing: a piece at rest stays so till light is in; back again; energy kept
     b3 a law that isn't smooth lets rest go by itself   b4 the unrest is carried on, and never faster than a rate
  C. ways out                        c1 the depth's end: endless time by our clock, 1.6 l/c by a faller's   c2 a wave
     that falls down the depth: gone from us, still in the whole   c3 an everlasting even growth isn't at rest as a whole
     c4 our sky: how fast it nears an even growth   c5 ever nearer to rest, never there   c6 how deep our motion has got
     c7 how long a piece can lie at rest in a closed line with walls (exact, by rank)
  D. sums                            d1 a closed bulk at rest: one sum must be nought (a random shape, all of its bend)
     d2 638's ring: the sum, exact
  E. a full nonlinear toy            e1 a closed sky of seven ways, a net of walls, a constant below nought, a field: 200
     starts, on and back; with a leak it comes to rest and breaks the tie   e2 gravity by the mean only: both ways too
  L. Once916.lean and its broken copies (only if Lean is there)

8 pi G = c = 1 in A to E but for c1, c4, c6.  python3 once_916.py [--selftest | --mutants]
"""
import math
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import subprocess
import sys
import tempfile
from fractions import Fraction as Fr

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
M = None                                                    # the broken copy in force
C, YR = 299792458.0, 3.15576e7
PAIRS = (0.667e-9, 10.607e-6)


def mut(name, good, bad):
    return bad if M == name else good


# ------------------------------------------------------------------ bend at a spot, any numbers (exact with fractions)
def bend(gi, dg, ddg):
    """gi: g with upper parts; dg[k,i,j] = d_k g_ij; ddg[k,l,i,j].  Returns R_ij and Gamma[i,j,k]."""
    e = np.einsum
    half = Fr(1, 2) if gi.dtype == object else .5
    low = half * (e('jik->ijk', dg) + e('kij->ijk', dg) - dg)
    gam = e('il,ljk->ijk', gi, low)
    dgi = -e('kib,bj->kij', e('ia,kab->kib', gi, dg), gi)
    dlow = half * (e('mjik->mijk', ddg) + e('mkij->mijk', ddg) - ddg)
    dgam = e('mil,ljk->mijk', dgi, low) + e('il,mljk->mijk', gi, dlow)
    ric = e('iijk->jk', dgam) - e('jiik->jk', dgam) + e('l,ljk->jk', e('iil->l', gam), gam) - e('ijl,lik->jk', gam, gam)
    return ric, gam


def conformal(f, df, ddf, n):
    """shape f * flat: upper parts, first and second slopes"""
    one = np.array([[Fr(int(i == j)) for j in range(n)] for i in range(n)], dtype=object)
    return one / f, np.einsum('k,ij->kij', df, one), np.einsum('kl,ij->klij', ddf, one), one


def rest_test(gi, dg, ddg, h, N, dN, ddN, lam):
    """D_i D_j N - N (R_ij - lam h_ij) and lap N + lam N, for a bare bulk with R_AB = lam g_AB: all nought at rest"""
    ric, gam = bend(gi, dg, ddg)
    hess = ddN - np.einsum('kij,k->ij', gam, dN)
    return hess - N * (ric - lam * h), np.einsum('ij,ij', gi, hess) + lam * N


# ------------------------------------------------------------------ A
def a1():
    """speeds nought, and yet it moves on"""
    n = 7
    phi, dphi, V0, mu2 = Fr(1, 3), Fr(0), Fr(2), Fr(3)
    V = V0 + mu2 * phi**2 / 2
    inv_a2 = 2 * V / (n * (n - 1))                                    # the tie with a' = 0
    acc = -((n - 1) * dphi**2 - 2 * V) / (n * (n - 1))                 # a''/a
    push = -mu2 * phi                                                 # phi''
    if M == 'a1':
        acc, push = Fr(0), Fr(0)
    return inv_a2 > 0 and acc == inv_a2 and acc != 0 and push != 0, \
        f'closed sky at its bounce: a\'/a = 0, phi\' = 0; a\'\'/a = {acc}, phi\'\' = {push}'


def a2():
    """638 between and at the walls, exact: N = 1/Omega passes all 28 + 1, N = 1 fails"""
    n, l, a = 7, Fr(13, 10), Fr(7, 10)
    k = np.array([Fr(0)] * 3 + [1 / l, 1 / a, 1 / a, 1 / a], dtype=object)
    pt = np.array([Fr(0)] * 3 + [Fr(2, 5), Fr(1, 5), Fr(1, 2), Fr(1, 10)], dtype=object)
    W = 1 + k @ pt
    kk = np.outer(k, k)
    gi, dg, ddg, one = conformal(1 / W**2, -2 * k / W**3, 6 * kk / W**4, n)
    lam = -mut('a2', 7, 6) * (1 / l**2 + 3 / a**2)
    one7 = rest_test(gi, dg, ddg, one / W**2, 1 / W, -k / W**2, 2 * kk / W**3, lam)
    flat = rest_test(gi, dg, ddg, one / W**2, Fr(1), 0 * k, 0 * kk, lam)
    good = all(x == 0 for x in one7[0].ravel()) and one7[1] == 0
    # at a wall: jump of the slope of ln N (own lengths) = -(weight x 5 - pull 6 ways)/(n-1), weight = 12/a
    jump = (-1 / a) - (1 / a)
    pull = ((n - 2) * (12 / a) + (n - 1) * -(12 / a)) / (n - 1)
    bad = any(x != 0 for x in flat[0].ravel())
    return good and jump == pull and bad, \
        f'all 28 + 1 nought with N = 1/Omega; with N = 1 not; wall: jump {jump} = pull {pull}'


def a3():
    """a' = a'' = 0 at a moment, but the field runs: a''' isn't nought, and the sky moves on"""
    n, mu2 = 7, Fr(1)
    dphi = Fr(mut('a3', 1, 0))
    V = Fr(n - 1, 2) * dphi**2                                        # makes a'' nought
    phi = Fr(1)
    slope = mu2 * phi
    third = 2 * dphi * slope / (n - 1)                                # a'''/a, by hand from the law
    if not V:
        return False, 'nothing runs'
    # the law itself, integrated: a - a0 = a0 third t^3/6 to first order
    a0 = math.sqrt(n * (n - 1) / (2 * float(dphi**2 / 2 + V)))
    base = float(V - mu2 * phi**2 / 2)
    y = np.array([a0, 0., float(phi), float(dphi)])
    law = sky_law(n, 0., base, float(mu2))
    t, dt = 0., 1e-4
    while t < .05 - 1e-12:
        y = rk4(law, y, dt)
        t += dt
    got = (y[0] / a0 - 1) / (t**3 / 6)
    return abs(got - float(third)) < .05 * float(third), \
        f'a\'\'\'/a = {third} (law run: {got:.3f}), though a\' = a\'\' = 0'


def a4():
    """an even growing sky at its narrowest moment: a round space without speed.  N = cos passes the test and is nought
    on a ring; N = 1 fails; the size goes as cosh.  And no N > 0 can: the sum of lap N is nought, that of n N isn't."""
    n = 7
    x = np.array([Fr(i + 1, 9) for i in range(n)], dtype=object)
    s = 1 + x @ x
    xx, one = np.outer(x, x), np.array([[Fr(int(i == j)) for j in range(n)] for i in range(n)], dtype=object)
    f, df, ddf = 4 / s**2, -16 * x / s**3, -16 * one / s**3 + 96 * xx / s**4
    gi, dg, ddg, _ = conformal(f, df, ddf, n)
    N, dN, ddN = 2 / s - 1, -4 * x / s**2, -4 * one / s**2 + 16 * xx / s**3
    lam = Fr(n)                                                       # R_AB = n g_AB, size 1
    r = rest_test(gi, dg, ddg, f * one, N, dN, ddN, lam)
    u = rest_test(gi, dg, ddg, f * one, Fr(1), 0 * x, 0 * xx, lam)
    good = all(v == 0 for v in r[0].ravel()) and r[1] == 0
    ring = 2 / Fr(2) - 1                                              # |x| = 1
    if M == 'a4':
        u = r
    return good and ring == 0 and u[1] != 0, 'N = cos: at rest, but nought on a ring; N = 1: driven'


# ------------------------------------------------------------------ B
def b1():
    """u(next) = u_left + u_right + u^2 - u(before), mod 5, ring of 4: all states"""
    p, m = 5, 4
    s = np.arange(p**(2 * m))
    d = np.array([(s // p**i) % p for i in range(2 * m)])
    old, u = d[:m], d[m:]
    f = np.roll(u, 1, 0) + np.roll(u, -1, 0) + u * u
    new = (f - mut('b1', old, old // 2)) % p
    to = sum(u[i] * p**i for i in range(m)) + sum(new[i] * p**(m + i) for i in range(m))
    one_to_one = len(np.unique(to)) == len(s)
    rest = to == s
    into = int(np.sum(rest[to] & ~rest))                              # moving, and at rest next
    still = np.all(old == u, 0)
    leak = (f - old // 2) % p
    to2 = sum(u[i] * p**i for i in range(m)) + sum(leak[i] * p**(m + i) for i in range(m))
    rest2 = to2 == s
    into2 = int(np.sum(rest2[to2] & ~rest2))
    ok = one_to_one and into == 0 and rest.sum() > 0 and into2 > 0 and still.sum() > rest.sum()
    return ok, f'{len(s)} states, {rest.sum()} at rest, {still.sum()} without speed; moving ones that come to rest: ' \
        f'{into}; with a leak {into2}'


class Wave:
    """own code: w u_tt = div(w grad u), w = Omega^-6, on a grid; faces carry w; leapfrog"""

    def __init__(self, axes, omega, dx, speed=1.):
        g = np.meshgrid(*axes, indexing='ij')
        self.w = omega(*g)**-6
        self.dx, self.dt = dx, .5 * dx
        self.face, self.s2 = [], speed**2
        for i in range(len(axes)):
            half = [x.copy() for x in axes]
            half[i] = (axes[i][1:] + axes[i][:-1]) / 2
            self.face.append(omega(*np.meshgrid(*half, indexing='ij'))**-6)

    def lap(self, u):
        out = np.zeros_like(u)
        for i, fw in enumerate(self.face):
            fl = fw * np.diff(u, axis=i) / self.dx
            pad = [(0, 0)] * u.ndim
            pad[i] = (1, 1)
            out += np.diff(np.pad(fl, pad), axis=i) / self.dx
        return self.s2 * out / self.w

    def run(self, u, old, steps, each=None):
        for i in range(steps):
            u, old = 2 * u - old + self.dt**2 * self.lap(u), u
            if each:
                each(i, u, old)
        return u, old

    def start(self, u):
        return u + .5 * self.dt**2 * self.lap(u)

    def energy(self, u, old, near=None):
        """kept exactly by the grid when taken over all of it"""
        v = (u - old) / self.dt
        if near is None:
            return .5 * float(np.sum(self.w * v * v) - np.sum(self.w * u * self.lap(old))) * self.dx**u.ndim
        e = .5 * self.w * v * v
        g = np.gradient(u, self.dx, axis=0)
        return float(np.sum((e + .5 * self.w * g * g)[near])) * self.dx


def b2():
    """plane at z = 0, one wall at x = 0, l = 1, a = 1/2: the crossing lies at rest till light gets there"""
    h = .05
    z, x = (np.arange(140) + .5) * h, (np.arange(240) - 119.5) * h
    wv = Wave((z, x), lambda z, x: 1 + z + np.abs(x) / .5, h, mut('b2', 1., 1.6))
    Z, X = np.meshgrid(z, x, indexing='ij')
    r = np.sqrt((Z - 3)**2 + (X - 2)**2)
    u0 = np.where(r < .8, np.cos(np.pi * r.clip(0, .8) / 1.6)**4, 0.)
    gap = math.sqrt(13) - .8                                          # light's way from the shake's edge to the crossing
    u, old = wv.start(u0), u0.copy()
    e0, rec = wv.energy(u, old), []

    def each(i, u, old):
        rec.append(((i + 2) * wv.dt, abs(u[0, 119])))
    u1, o1 = wv.run(u, old, 180, each)
    e1 = wv.energy(u1, o1)
    rec = np.array(rec)
    early, late = rec[rec[:, 0] < gap - .1][:, 1].max(), rec[:, 1].max()
    b, _ = wv.run(o1, u1, 180)                                        # back again
    back = np.abs(b - u0).max()
    ok = early < 1e-3 * late and late > 1e-5 and abs(e1 / e0 - 1) < 1e-11 and back < 1e-9
    return ok, f'before light is in: {early/late:.0e} of what comes; energy kept to {abs(e1/e0-1):.0e}; ' \
        f'back to {back:.0e}'


def b3():
    """x'' = root x: x = 0 rests, and t^4/144 starts there too, without speed and undriven.  x'' = x has one way only"""
    t = Fr(12)
    exact = (t**4 / 144 * 12 / t**2) ** 2 == t**4 / 144                # (x'')^2 = x with x'' = t^2/12
    res = []
    for law in (lambda x: math.sqrt(max(x, 0)), lambda x: x):
        row = []
        for d in (1e-12, 1e-16, 1e-20):
            y, dt = np.array([d, 0.]), 2e-3
            for _ in range(6000):
                y = rk4(lambda y: np.array([y[1], law(y[0]) if M != 'b3' else y[0]]), y, dt)
            row.append(y[0])
        res.append(row)
    rough, smooth = res
    return exact and rough[2] > 100 and smooth[2] < 1e-14 and smooth[0] / smooth[1] > 9e3, \
        f'starts 1e-12, 1e-16, 1e-20 off rest, at t = 12: rough law {rough[0]:.0f}, {rough[1]:.0f}, {rough[2]:.0f}; ' \
        f'smooth {smooth[0]:.0e}, {smooth[1]:.0e}, {smooth[2]:.0e}'


# the closed sky of n ways: walls' net (weight w/a), constant V0, field with mass^2 mu2, dust m
def sky_law(n, w, V0, mu2, dust=0., leak=0.):
    q = 1 / (n * (n - 1))

    def law(y):
        a, b, f, p = y
        V = V0 + mu2 * f * f / 2
        acc = -q * ((n - 1) * p * p - 2 * V + (n - 2) * dust * a**-n - w / a) * a
        return np.array([b, acc - leak * b, p, -n * b / a * p - mu2 * f - leak * p])
    return law


def sky_tie(y, n, w, V0, mu2, dust=0.):
    a, b, f, p = y
    rho = p * p / 2 + V0 + mu2 * f * f / 2 + dust * a**-n + w / a
    return np.abs(n * (n - 1) / 2 * (b * b + 1) - rho * a * a) / (abs(V0) * a * a + n * (n - 1) / 2)


def rk4(law, y, dt):
    k1 = law(y)
    k2 = law(y + dt / 2 * k1)
    k3 = law(y + dt / 2 * k2)
    return y + dt / 6 * (k1 + 2 * k2 + 2 * k3 + law(y + dt * k3))


def b4():
    """the unrest F(x) is carried on by a matrix with a way back, and |F| falls no faster than e^(-L t), L the law's
    steepness on the way"""
    n, V0, mu2 = 7, -21., 2.
    w = 2 * 21 * 1.02
    law = sky_law(n, w, V0, mu2)
    rng = np.random.default_rng(4)
    y = sky_start(rng, 1, n, w, V0, mu2, .15)[:, 0]
    grad = lambda y: np.array([(law(y + e) - law(y - e)) / 2e-6 for e in np.eye(4) * 1e-6]).T
    J, F0, dt, worst, T, steep = np.eye(4), law(y), 1e-3, 0., 0., 0.
    if M == 'b4':
        F0 = F0 + .1
    logF = math.log(np.linalg.norm(law(y)))
    low = 0.
    while T < 6:
        A = grad(y)
        steep += dt * np.linalg.norm(A, 2)
        k = rk4(lambda J: A @ J, J, dt / 2)
        y = rk4(law, y, dt)
        J = rk4(lambda J: grad(y) @ J, k, dt / 2)
        T += dt
        low = min(low, math.log(np.linalg.norm(law(y))) - logF + steep)
        worst = max(worst, np.linalg.norm(J @ F0 - law(y)) / np.linalg.norm(law(y)))
    return worst < .02 and abs(np.linalg.det(J)) > 1e-3 and low > -1e-6, \
        f'carried to {worst:.0e}; det {np.linalg.det(J):.2f}; never under the bound'


# ------------------------------------------------------------------ C
def c1():
    """a stone let go at the plane falls down 638's depth: own time pi l/2, our time without end"""
    out = []
    for l in PAIRS:
        th = (np.arange(200000) + .5) / 200000 * math.pi / 2          # Omega = 1/cos th
        W = 1 / np.cos(th)
        dtau = l / C * (np.sin(th) / np.cos(th)**2) / (W * np.sqrt(W**2 - 1)) * (math.pi / 2 / 200000)
        dt = dtau * W**2
        out.append((dtau.sum(), dt.sum() / dtau.sum()))
    want = mut('c1', math.pi / 2, 1.) * PAIRS[1] / C
    return abs(out[1][0] / want - 1) < 1e-6 and out[1][1] > 1e4, \
        f'own time {out[0][0]:.1e} s; {out[1][0]:.1e} s; plane time over it: without end'


def c2():
    """638's depth, endless, alike along us: the shake is gone from the near part, and whole in the whole"""
    h, L = .05, mut('c2', 70., 12.)
    z = (np.arange(int(L / h)) + .5) * h
    wv = Wave((z,), lambda z: 1 + z, h)
    u0 = np.exp(-(z - 4)**2 * 2)
    u, old = wv.start(u0), u0
    near, e0 = z < 6, wv.energy(u, old)
    n0 = wv.energy(u, old, near)
    u, old = wv.run(u, old, int(60 / wv.dt))
    left, whole = wv.energy(u, old, near) / n0, wv.energy(u, old) / e0
    return left < 1e-6 and abs(whole - 1) < 1e-11, f'near us {left:.0e} of it is left; in the whole {whole:.12f}'


def c3():
    """an even growing sky of our four: every one of its idle moves fails to run in time somewhere, in the flat half
    alone too.  Within one eye's reach one of them does run in time (the broken copy looks only there)"""
    rng = np.random.default_rng(5)
    eta = np.diag([-1., 1, 1, 1, 1])
    fails = 0
    for _ in range(300):
        A = rng.normal(size=(5, 5))
        A = A - A.T
        A = eta @ A                                                  # A eta-antisymmetric: X -> A X keeps X.X
        found = False
        if M == 'c3':
            A = np.zeros((5, 5))
            A[0, 1] = A[1, 0] = 1.
        for size in (1., 1e1, 1e2, 1e3, 1e4):
            x = rng.normal(size=(4000, 3)) * size                     # flat slice at t = 0: spots x
            if M == 'c3':
                x = x / (1.01 * np.sqrt(np.sum(x * x, 1)).max())
            r2 = np.sum(x * x, 1)
            X = np.stack([r2 / 2, 1 - r2 / 2, x[:, 0], x[:, 1], x[:, 2]], 1)
            assert np.allclose(-X[:, 0]**2 + np.sum(X[:, 1:]**2, 1), 1, atol=1e-4 * (1 + r2.max()**2 * 1e-9))
            v = X @ A.T
            if np.any(-v[:, 0]**2 + np.sum(v[:, 1:]**2, 1) > 0):
                found = True
                break
        fails += found
    return fails == 300, f'{fails} of 300 random idle moves run sideways somewhere on the flat half'


def our_sky():
    H0, Om, Or = 67.4e3 / 3.0857e22, mut('c4', .315, 0.), 9.2e-5
    OL = 1 - Om - Or
    E = lambda a: math.sqrt(Om * a**-3 + Or * a**-4 + OL)
    return H0, Om, Or, OL, E


def c4():
    """our sky (flat, 67.4, 0.315): how fast it nears an even growth; what still tells it from one"""
    H0, Om, Or, OL, E = our_sky()
    rows, a, t, dt = [], 1., 0., 1e-3 / H0
    marks = [0, 50e9 * YR, 100e9 * YR, 1000e9 * YR]
    H8 = H0 * math.sqrt(OL)
    for m in marks:
        if m > 200e9 * YR:
            a = math.exp(math.log(a) + H8 * (m - t))
            t = m
        while t < m:
            k1 = H0 * E(a)
            k2 = H0 * E(a * math.exp(k1 * dt / 2))
            a, t = a * math.exp(k2 * dt), t + dt
        off = (1.5 * Om * a**-3 + 2 * Or * a**-4) / E(a)**2           # -H'/H^2
        rows.append((t / YR / 1e9, 2.725 / a, off))
    fall = 1 / H8 / YR / 1e9
    cold = 1.054571817e-34 * H8 / (2 * math.pi * 1.380649e-23)
    ok = abs(rows[0][2] - .47) < .01 and all(r[2] > 0 for r in rows) and abs(fall - 17.5) < .3
    return ok, '; '.join(f'+{r[0]:.0f} Gyr: {r[1]:.1e} K, {r[2]:.1e}' for r in rows) + \
        f'; one e-fold {fall:.1f} Gyr; even sky\'s own warmth {cold:.1e} K'


def c5():
    """dust and a constant in a closed sky of 7 ways, sent just so that it climbs to rest: time to come within d of it
    goes as ln(1/d)/root 5, without end.  Turned round: a sky that left rest endlessly long ago"""
    # (a')^2 = (2/7) a^-5 + (5/7) a^2 - 1 = (1-a)^2 q(a)/(7 a^5)
    num = np.array([5, 0, -7, 0, 0, 0, 0, 2])
    q, rem = np.polydiv(num, [1, -2, 1])
    G = lambda a: np.polyval(q, a) / (7 * a**5)

    def time(d):
        s = np.linspace(math.log(2), -math.log(d), 20001)             # 1 - a = e^-s
        s = (s[1:] + s[:-1]) / 2
        return float(np.sum(1 / np.sqrt(G(1 - np.exp(-s))))) * (-math.log(d) - math.log(2)) / 20000
    ts = [time(d) for d in (1e-10, 1e-20, 1e-30)]
    want = 10 * math.log(10) / math.sqrt(mut('c5', 5, 4))
    ok = np.allclose(rem, 0) and abs(ts[1] - ts[0] - want) < 1e-3 and abs(ts[2] - ts[1] - want) < 1e-3
    return ok, f'within 1e-10, 1e-20, 1e-30 after {ts[0]:.1f}, {ts[1]:.1f}, {ts[2]:.1f} light-crossings of its ' \
        f'radius: never there'


def c6():
    """how deep light from our plane has got since the start (even sky, marks of 638: estimate)"""
    H0, Om, Or, OL, E = our_sky()
    a = np.exp(np.linspace(math.log(1e-12), 0, 200001))
    am = np.sqrt(a[1:] * a[:-1])
    f = 1 / (am**2 * np.sqrt(Om * am**-3 + Or * am**-4 + OL)) * am * np.diff(np.log(a))
    far = float(f.sum()) * C / H0
    d = [math.log(1 + far / l) for l in PAIRS]
    return abs(far / 9.4607e15 / 1e9 - mut('c6', 46, 14)) < 1.5 and 70 < d[1] < d[0] < 90, \
        f'{far:.2e} m by our marks: {d[0]:.0f} l and {d[1]:.0f} l down ({d[0]*PAIRS[0]:.1e} m; {d[1]*PAIRS[1]:.1e} m)'


def rank_mod(rows, p):
    rows, r = rows.copy() % p, 0
    for c in range(rows.shape[1]):
        i = np.nonzero(rows[r:, c])[0]
        if len(i) == 0:
            continue
        rows[[r, r + i[0]]] = rows[[r + i[0], r]]
        rows[r] = rows[r] * pow(int(rows[r, c]), p - 2, p) % p
        k = rows[:, c].copy()
        k[r] = 0
        rows = (rows - np.outer(k, rows[r])) % p
        r += 1
        if r == len(rows):
            break
    return r


def c7():
    """closed line of 24 spots, a wave with uneven ties (walls), exact in whole numbers mod a prime: how many states
    leave
    4 neighbours at rest for T beats?"""
    n, m, p = 24, 4, 1000003
    rng = np.random.default_rng(6)
    c = rng.integers(1, 1000, n)                                     # tie from i to i+1
    if M == 'c7':
        c[10] = c[16] = 0
    wt = rng.integers(1, 1000, n)
    A = np.zeros((n, n), dtype=np.int64)
    for i in range(n):
        j = (i + 1) % n
        for s, t in ((i, j), (j, i)):
            A[s, t] += c[i] * wt[s]
            A[s, s] -= c[i] * wt[s]
    A %= p
    old, u = np.eye(n, 2 * n, dtype=np.int64), np.eye(n, 2 * n, n, dtype=np.int64)
    seen, left = [old[:m] - 0, u[:m] - 0], {}
    for T in range(1, 31):
        left[T] = 2 * n - rank_mod(np.concatenate(seen), p)
        u, old = (2 * u + A @ u - old) % p, u
        seen.append(u[:m])
    left[31] = 2 * n - rank_mod(np.concatenate(seen), p)
    first = min((T for T in left if left[T] == 0), default=None)
    far = (n - m) // 2                                              # beats for light from the farthest spot
    return first is not None and abs(first - 2 * far) <= 1 and left[far] > 0, \
        f'states left: {left[1]} at first, {left[far]} after {far} beats, none after {first} ' \
        f'(farthest spot {far} beats off)'


# ------------------------------------------------------------------ D
def d1():
    """a closed bulk at rest, random and uneven in two of its seven ways: R_00/N summed over it is nought; so is what the
    law puts for it, the sum of N x ((n-2) weight + pushes - 2 constant)"""
    n, K = 7, 12
    rng = np.random.default_rng(7)
    c = rng.normal(size=(3, 4)) * .12
    grid = (np.arange(K) + .5) * 2 * math.pi / K
    tot = size = 0.

    def f(i, y):                                                     # three periodic functions of two ways
        s, t = y
        b = np.array([math.cos(s), math.sin(t), math.cos(s + t), math.sin(2 * s)])
        d = np.array([[-math.sin(s), 0, -math.sin(s + t), 2 * math.cos(2 * s)],
                      [0, math.cos(t), -math.sin(s + t), 0]])
        x = -math.cos(s + t)
        dd = np.array([[[-math.cos(s), 0, x, -4 * math.sin(2 * s)], [0, 0, x, 0]],
                       [[0, 0, x, 0], [0, -math.sin(t), x, 0]]])
        return c[i] @ b, d @ c[i], dd @ c[i]
    for s in grid:
        for t in grid:
            # metric -e^(2A) dt^2 + e^(2B) (two ways) + e^(2P) (five ways)
            g, dg, ddg = np.zeros((8, 8)), np.zeros((8,) * 3), np.zeros((8,) * 4)
            for i, idx, sg in ((0, [0], -1), (1, [1, 2], 1), (2, [3, 4, 5, 6, 7], 1)):
                v, d, dd = f(i, (s, t))
                e = sg * math.exp(2 * v)
                for j in idx:
                    g[j, j] = e
                    dg[1:3, j, j] = 2 * d * e
                    ddg[1:3, 1:3, j, j] = (2 * dd + 4 * np.outer(d, d)) * e
            ric, _ = bend(np.linalg.inv(g), dg, ddg)
            N, vol = math.sqrt(-g[0, 0]), math.sqrt(np.prod(np.diag(g)[1:]))
            x = ric[0, 0] / mut('d1', N, N * N) * vol
            tot, size = tot + x, size + abs(x)
    return abs(tot) < 1e-4 * size, f'sum {tot/size:.0e} of the sum of sizes'


def d2():
    """638's depth closed to a ring by a second sheet, exact: 42/l^2 of the constant against the pulls"""
    ok = True
    for u in (Fr(1, 2), Fr(1, 9)):                                   # u = e^(-L/l)
        const = 2 * 42 * (1 - u**7) / 7                              # -2 constant, summed with N, times l
        here, there = -12, 12 * u**7                                  # weight sigma gives 5 sigma - 6 sigma = -sigma
        ok &= const + mut('d2', here, -here) + there == 0
    return ok, 'constant + pull here + push there = 0; matter with weight and no pull only adds to the constant'


# ------------------------------------------------------------------ E
def sky_start(rng, m, n, w, V0, mu2, amp):
    """points near rest that keep the tie: a' from the tie"""
    a, f, p = 1 + amp * rng.uniform(-1, 1, m), amp * rng.normal(size=m), amp * rng.normal(size=m)
    b2 = 2 / (n * (n - 1)) * (p * p / 2 + V0 + mu2 * f * f / 2 + w / a) * a * a - 1
    a, f, p, b2 = (x[b2 > 0] for x in (a, f, p, b2))
    return np.array([a, np.sqrt(b2) * rng.choice([-1, 1], len(a)), f, p])


def e1():
    """closed sky, n = 7, walls' net w/a, constant -21, field: rest is a = 1, w = 42, field nought"""
    n, V0, mu2 = 7, -21., 2.
    rng = np.random.default_rng(8)
    ws = 42 * (1 + 10**rng.uniform(-3, -1, 500))
    Y, W = [], []
    for w in ws:
        y = sky_start(rng, 6, n, w, V0, mu2, float(rng.choice([.003, .02, .05])))
        if y.shape[1]:
            Y.append(y[:, 0])
            W.append(w)
        if len(Y) == 200:
            break
    y, w = np.array(Y).T, np.array(W)
    y0 = y.copy()
    law = sky_law(n, w, V0, mu2, leak=mut('e1', 0., .5))
    unrest = lambda y: np.sqrt(np.sum(law(y)**2, 0))
    u0, low, dt, live = unrest(y), unrest(y), 2.5e-3, np.ones(y.shape[1], bool)
    path = 0
    with np.errstate(all='ignore'):
        for i in range(16000):                                       # 40 light-crossings
            y = np.where(live, rk4(law, y, dt), y)
            live &= (y[0] > .3) & np.isfinite(y).all(0)
            low = np.where(live, np.minimum(low, unrest(y)), low)
            path += 1
        end, tie = live.copy(), sky_tie(y, n, w, V0, mu2)
        z = y.copy()
        for i in range(path):
            z = np.where(end, rk4(law, z, -dt), z)
    back = np.abs(z - y0).max(0)[end].max()
    # the leaky copy
    lk = sky_law(n, w, V0, mu2, leak=.5)
    q = y0.copy()
    for i in range(24000):
        q = rk4(lk, q, dt)
    settled, broken = np.sqrt(np.sum(lk(q)**2, 0)).max(), sky_tie(q, n, w, V0, mu2).min()
    ok = end.sum() >= 150 and tie[end].max() < 1e-7 and back < 1e-5 and (low / u0)[end].min() > 1e-3 \
        and settled < 1e-4 and broken > 1e-5
    return ok, f'{end.sum()} of {len(w)} ran 40 crossings; least unrest {(low/u0)[end].min():.2f} of the first, ' \
        f'middle {np.median((low/u0)[end]):.2f}; tie kept to {tie[end].max():.0e}, back to {back:.0e}; leaky: unrest ' \
        f'{settled:.0e}, tie broken by {broken:.0e} or more'


def e2():
    """a plain shape x that feels only the mean of a two-way quantum thing: runs both ways, keeps its sum, never rests;
    where an outcome is singled out the kept sum jumps"""
    om, D, g = 1., .7, .6
    sx, sz = np.array([[0, 1], [1, 0]]), np.diag([1., -1.])

    def law(y):
        x, v, s = y[0].real, y[1].real, y[2:]
        ds = -1j * ((D * sx + g * x * sz) @ s)
        return np.concatenate([[v, -om**2 * x - g * np.vdot(s, sz @ s).real - mut('e2', 0., .3) * v], ds])
    esum = lambda y: (y[1].real**2 + om**2 * y[0].real**2) / 2 \
        + np.vdot(y[2:], (D * sx + g * y[0].real * sz) @ y[2:]).real
    y = np.array([.3, 0, .8, .6], dtype=complex)
    y0, e0, low = y.copy(), esum(y), 9.
    for _ in range(20000):
        y = rk4(law, y, 5e-3)
        low = min(low, abs(y[1]) + abs(law(y)[1]))
    e1_ = esum(y)
    z = y.copy()
    for _ in range(20000):
        z = rk4(law, z, -5e-3)
    s = y.copy()
    s[2:] = [1, 0]
    return abs(e1_ - e0) < 1e-8 and np.abs(z - y0).max() < 1e-7 and low > 1e-4 and abs(esum(s) - e0) > .05, \
        f'sum kept to {abs(e1_-e0):.0e}, back to {np.abs(z-y0).max():.0e}, least speed + drive {low:.2f}; one outcome ' \
        f'singled out: the sum jumps by {esum(s)-e0:.2f}'


CHECKS = [a1, a2, a3, a4, b1, b2, b3, b4, c1, c2, c3, c4, c5, c6, c7, d1, d2, e1, e2]
BROKEN = [('exact keeps _ _ (ih (step x) h)', 'exact h'),
          ('(back : ∀ s, add (neg s) s = zero)', '(back : ∀ s, add s s = s)'),
          ('w (t + 1) x = f (w t (x - 1)) (w t x) (w t (x + 1))', 'w (t + 1) x = f (w t (x - 2)) (w t x) (w t (x + 1))'),
          ('(tied : ∀ x, A x ≠ 0)', '(tied : ∀ x, B x ≠ 0)'),
          ('(c : Int) (hc : 0 < c)\n    (h : ∀ r', '(c : Int) (hc : c < 0)\n    (h : ∀ r'),
          ('⟨(5, 5), rfl', '⟨(5, 6), rfl')]


def lean():
    exe, src = '/root/sci/bin/lean/lean', os.path.join(HERE, 'Once916.lean')
    if not (os.path.exists(exe) and os.path.exists(src)):
        return None
    text = open(src).read()
    res = []
    for old, new in [('', '')] + BROKEN:
        if old and text.count(old) != 1:
            return False, f'copy not placed: {old[:40]}'
        with tempfile.NamedTemporaryFile('w', suffix='.lean', delete=False) as t:
            t.write(text.replace(old, new) if old else text)
        r = subprocess.run([exe, t.name], capture_output=True, text=True, timeout=50)
        os.unlink(t.name)
        res.append(r.returncode == 0 and 'error' not in r.stdout and 'sorry' not in r.stdout)
    return res[0] and not any(res[1:]), \
        f'whole: {res[0]}; broken copies refused: {res[1:].count(False)} of {len(BROKEN)}'


def main():
    global M
    if '--mutants' in sys.argv:
        n = 0
        for f in CHECKS:
            M = f.__name__
            try:
                r = f()[0]
            except Exception:
                r = False
            n += not r
            print(f'{M}: {"caught" if not r else "NOT CAUGHT"}', flush=True)
        M = None
        print(f'{n} of {len(CHECKS)} broken copies caught')
        sys.exit(n != len(CHECKS))
    n = 0
    for f in CHECKS:
        r, s = f()
        n += bool(r)
        print(f'{"ok  " if r else "FAIL"} {f.__name__}  {s}', flush=True)
    L = lean()
    print('Lean: not here' if L is None else f'{"ok  " if L[0] else "FAIL"} L   {L[1]}')
    print(f'{n} of {len(CHECKS)}')
    sys.exit(n != len(CHECKS) or (L is not None and not L[0]))


if __name__ == '__main__':
    main()
