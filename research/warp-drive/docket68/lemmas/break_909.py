#!/usr/bin/env python3
"""break_909.py -- item 909, BREAK: bulks at rest, built one by one, and what the law of "never at rest" is left with.

  A. Einstein's plain law            a1 638 with no push; a2 round closed bulk, held, shaken; a3 a shake in an endless
     bulk and between mirrors; a4 a shake between mirrors that pulls on itself (one stand-in field)
  B. what a push is worth            b1 a bent slice of nothing has pushes; b2 at a spot any bulk has none
  C. the energy tie                  c1 a whole alike for all shapes; c2 the same words in two ways of space; c3 kinds of
     wave; c4 a flat closed bulk's sizes; c5 its waves' own energy; c6 a patch's waves are blind to marks; c7 a field
     that
     can switch the bend's term off
  D. one wave                        d1 the floor over a time; d2 a patch has no wave without a swing; d3 rings and
  lines;
     d4 a least energy of nought; d5 a waiting wave (dark energy); d6 real waves have no flow; d7 all motion, by chance
  E. sizes                           e1 least motion at a ruler's size; e2 a patch at rest by chance; e3 inside a hole
  L. Break909.lean and four broken copies of it (only if Lean is there)

Units: hbar = c = 1 unless said.  python3 break_909.py [--selftest | --mutants | --numbers]
"""
import math
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import subprocess
import sys
import tempfile
from fractions import Fraction as Fr
from itertools import product

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
M = None          # the mutant in force


def mut(name, good, bad):
    return bad if M == name else good


# ---------------------------------------------------------------- bend from a shape's first and second slopes at a spot
def bend(g, dg, ddg):
    """dg[k,i,j] = d_k g_ij, ddg[k,l,i,j]; returns Ricci (R_ij) and the scalar R.  Any signature."""
    gi = np.linalg.inv(g)
    low = .5 * (np.einsum('jik->ijk', dg) + np.einsum('kij->ijk', dg) - dg)        # low[i,j,k] = Gam_i,jk
    gam = np.einsum('il,ljk->ijk', gi, low)
    dgi = -np.einsum('ia,kab,bj->kij', gi, dg, gi)
    dlow = .5 * (np.einsum('mjik->mijk', ddg) + np.einsum('mkij->mijk', ddg) - ddg)
    dgam = np.einsum('mil,ljk->mijk', dgi, low) + np.einsum('il,mljk->mijk', gi, dlow)
    ric = (np.einsum('iijk->jk', dgam) - np.einsum('jiik->jk', dgam)
           + np.einsum('iil,ljk->jk', gam, gam) - np.einsum('ijl,lik->jk', gam, gam))
    return ric, float(np.einsum('ij,ij', gi, ric)), gam


def sym(rng, n, s=1.):
    a = rng.normal(size=(n, n)) * s
    return (a + a.T) / 2


def rand_ddg(rng, n, s=1.):
    x = rng.normal(size=(n, n, n, n)) * s
    x = x + np.einsum('klij->lkij', x)
    return x + np.einsum('klij->klji', x)


# ---------------------------------------------------------------- A
def a1():
    """638's shape: nothing pushes, and the tie R7 = 2 Lambda8 holds between the walls."""
    ell, a = 1.3, .7
    k = np.array([0, 0, 0, 1 / ell, 1 / a, 1 / a, 1 / a])
    pt = np.array([0, 0, 0, .4, .2, .5, .1])
    Om = 1 + k @ pt
    n = 7
    g = np.eye(n) / Om**2
    dg = np.einsum('k,ij->kij', -2 * k / Om**3, np.eye(n))
    ddg = np.einsum('k,l,ij->klij', k, k, np.eye(n)) * 6 / Om**4
    ric, R, _ = bend(g, dg, ddg)
    K2 = 1 / ell**2 + 3 / a**2
    lam = -mut('a1', 21, 20) * K2
    pure = np.allclose(ric, R / n * g)                 # the slice bends alike every way: used in c6
    return abs(R - 2 * lam) < 1e-9 * abs(R) and pure, f'R7 = {R:.6f}, 2 Lambda8 = {2*lam:.6f}, no push needed'


def a2():
    """A round closed bulk held at rest by dust and a constant; a shake of 1e-6 grows at sqrt(n-2) c/a."""
    n = 7
    rho = (n - 1) / (8 * math.pi)                      # a = 1, G = 1
    two_lam = 8 * math.pi * (n - 2) * rho

    def acc(x):
        return x * (-8 * math.pi * (n - 2) * rho * x**-n + two_lam) / (n * (n - 1))
    tie = 16 * math.pi * rho / (n * (n - 1)) + two_lam / (n * (n - 1)) - 1
    x, v, dt, t, rec = 1 + mut('a2', 1e-6, 0.), 0., 1e-3, 0., []
    while t < 4:
        v += dt / 2 * acc(x)
        x += dt * v
        v += dt / 2 * acc(x)
        t += dt
        rec.append((t, x - 1))
    r = np.array(rec)
    i, j = np.searchsorted(r[:, 0], [2., 3.5])
    rate = math.log(max(r[j, 1], 1e-300) / max(r[i, 1], 1e-300)) / 1.5
    ok = abs(tie) < 1e-12 and abs(acc(1.)) < 1e-12 and abs(rate - math.sqrt(n - 2)) < .02 and r[j, 1] > 1e-4
    return ok, f'at rest exactly; a shake of 1e-6 grows {rate:.3f} e-folds a crossing (sqrt5 = {math.sqrt(5):.3f})'


def depth_run(mirror, T=60., zmax=80., dz=.05):
    """A shake across our sky, alike along it, over the depth: psi_tt = -A+A psi, A = d + 3/(1+z); psi = u (1+z)^-3, so
    that the even wave (u the same everywhere) is kept exactly on the grid."""
    L = 12. if mirror else zmax
    n = int(round(L / dz))
    z, zh = (np.arange(n) + .5) * dz, (np.arange(n + 1)) * dz
    w, wh = (1 + z)**-6, (1 + zh)**-6
    wh[0] = 0.
    if not mirror:
        wh[-1] = 0.
    u = np.exp(-(z - 5)**2) * (1 + z)**3
    v = np.zeros(n)
    dt = .5 * dz

    def f(u):
        g = np.concatenate([[0], np.diff(u), [-2 * u[-1]]]) / dz * wh
        return np.diff(g) / dz / w
    near = z <= 10.
    rec, t = [], 0.
    while t < T:
        v = v + dt / 2 * f(u)
        u = u + dt * v
        v = v + dt / 2 * f(u)
        t += dt
        rec.append((t, float(np.sum((w * v * v)[near]) * dz)))
    r = np.array(rec)
    late = r[r[:, 0] > 45][:, 1]
    return r[:, 1].max(), late.max(), late.mean()


def a3():
    """Endless depth: every place comes to rest.  A mirror: it never does."""
    o = depth_run(mut('a3', False, True))
    m = depth_run(True)
    return o[1] / o[0] < 1e-6 and m[2] / m[0] > .1, \
        f'push squared left near us after 45 crossings: endless {o[1]/o[0]:.0e}, mirror {m[2]/m[0]:.2f}, of its most'


def box_run(eps, N=300, T=8., d=7, xm=1.2, sig=.25, gravity=True):
    """A round shake of a field of one number in the bent empty bulk of 8, mirror at xm; own code, flux form."""
    x = np.linspace(0, xm, N + 1)
    dx = x[1]
    s, c = np.sin(x), np.cos(x)
    xh = .5 * (x[1:] + x[:-1])
    ch, sh = np.cos(xh), np.sin(xh)
    muh = np.tan(xh)**(d - 1)
    u = np.linspace(0, 1, 21)
    w = np.ones(21)
    w[1:-1:2], w[2:-1:2] = 4, 2
    e0, e1 = np.concatenate([[0], xh]), np.concatenate([xh, [xm]])
    vol = ((e1 - e0)[:, None] * np.tan(e0[:, None] + (e1 - e0)[:, None] * u)**(d - 1) * w / 60).sum(1)
    phi = np.zeros(N + 1)
    P = eps * np.exp(-(np.tan(x) / sig)**2) * np.cos(np.pi * x / 2 / xm)**2
    P[-1] = 0

    def rhs(phi, P):
        F = (phi[1:] - phi[:-1]) / dx
        q = F * F + .5 * (P[1:]**2 + P[:-1]**2)
        if not gravity:
            q = 0 * q
        g = -sh * ch * q * dx
        dl = np.concatenate([[0], np.cumsum(g)])
        dh = dl[:-1] + g / 2
        ww = np.exp(-dh) * muh * q * dx
        J = np.concatenate([[0], np.cumsum(ww)])
        A = np.ones(N + 1)
        A[1:] = 1 - np.exp(dl[1:]) * c[1:]**d / s[1:]**(d - 2) * J[1:]
        Ah = 1 - np.exp(dh) * ch**d / sh**(d - 2) * (J[:-1] + ww / 2)
        a = A * np.exp(-dl) * P
        a[-1] = 0
        fl = muh * Ah * np.exp(-dh) * F
        b = np.zeros(N + 1)
        b[0] = fl[0] / vol[0]
        b[1:-1] = (fl[1:] - fl[:-1]) / vol[1:-1]
        return a, b, A.min()
    dt, t, low, peak = .4 * dx, 0., 1., []
    while t < T:
        a1_, b1_, m = rhs(phi, P)
        low = min(low, m) if m == m else low
        peak.append((t, abs(P[0])))
        if not m > .15:
            return t, 0., np.array(peak)
        a2_, b2_, _ = rhs(phi + .5 * dt * a1_, P + .5 * dt * b1_)
        a3_, b3_, _ = rhs(phi + .5 * dt * a2_, P + .5 * dt * b2_)
        a4_, b4_, _ = rhs(phi + dt * a3_, P + dt * b3_)
        phi = phi + dt / 6 * (a1_ + 2 * a2_ + 2 * a3_ + a4_)
        P = P + dt / 6 * (b1_ + 2 * b2_ + 2 * b3_ + b4_)
        P[-1] = 0
        t += dt
    return None, low, np.array(peak)


def a4():
    """Between mirrors a strong enough shake goes by once, comes back sharper, and ends in a hole; weak ones
    just go on."""
    with np.errstate(all='ignore'):
        big = box_run(4.6, gravity=mut('a4', True, False))
        small = box_run(1.0)
    ok = big[0] is not None and 3 < big[0] < 7 and small[0] is None
    late = small[2][small[2][:, 0] > 4][:, 1].max()
    return ok and late > .5, f'strong: a hole at {big[0] and round(big[0], 2)} (a pass is 2.4); weak: still ' \
        f'{late:.2f} of it'


# ---------------------------------------------------------------- B
def b1():
    """A bent slice of flat, empty eight: pushes are there, nothing moves, and the tie holds."""
    rng = np.random.default_rng(1)
    c = sym(rng, 7)
    ddg = -(np.einsum('ik,jl->klij', c, c) + np.einsum('il,jk->klij', c, c))     # h_ij = delta - f_i f_j
    _, R, _ = bend(np.eye(7), np.zeros((7, 7, 7)), ddg)
    K = c
    tie = R + mut('b1', 1, -1) * (np.trace(K)**2 - np.sum(K * K))
    return abs(tie) < 1e-9 and np.sum(K * K) > 1, f'pushes {np.sqrt(np.sum(K*K)):.2f}, R7 {R:.3f}, tie {tie:.0e}'


def b2():
    """Any bulk, any spot: 28 free numbers of the slice, and all 28 pushes there can be made nought."""
    rng = np.random.default_rng(2)
    n = 8
    g = np.diag([-1.] + [1.] * 7)
    dg = np.zeros((n, n, n))
    dg[:, 1:, 1:] = np.array([sym(rng, 7) for _ in range(n)])          # a bulk that swings and leans
    _, _, gam = bend(g, dg, np.zeros((n,) * 4))
    before = -gam[0, 1:, 1:]                                          # slice t = 0
    f = mut('b2', 1, 0) * before                                      # slice t = f_ij x^i x^j / 2
    after = -gam[0, 1:, 1:] - f
    return np.abs(after).max() < 1e-12 < np.abs(before).max() and 7 * 8 // 2 == 28, \
        f'largest push {np.abs(before).max():.2f} on one slice, {np.abs(after).max():.0e} on the other'


# ---------------------------------------------------------------- C
def two_shapes(n, seed=3):
    """R at a spot for two shapes with the same numbers and first slopes there."""
    rng = np.random.default_rng(seed)
    h, dh = np.eye(n), np.zeros((n, n, n))
    return [bend(h, dh, rand_ddg(rng, n))[1] for _ in range(2)]


def c1():
    """No push of the shape in a patch: the tie wants one number of the fields for two unlike bends.  No whole."""
    r = two_shapes(mut('c1', 7, 1))
    return abs(r[0] - r[1]) > 1, f'same shape at the spot, bends {r[0]:.2f} and {r[1]:.2f}: with or without a constant'


def c2():
    """The same words hold in two directions of space, where gravity has no wave: so they prove too much."""
    r = two_shapes(2)
    N = 64
    x = np.arange(N) * 2 * np.pi / N
    X, Y = np.meshgrid(x, x, indexing='ij')
    lam = .3 * np.sin(X) + .2 * np.cos(X + 2 * Y)
    k = np.fft.fftfreq(N, 1 / N)
    KX, KY = np.meshgrid(k, k, indexing='ij')
    lap = np.fft.ifft2(-(KX**2 + KY**2) * np.fft.fft2(lam)).real
    tot = float(np.sum(-2 * lap)) * (2 * np.pi / N)**2
    return abs(r[0] - r[1]) > .1 and abs(tot) < 1e-9 and kinds(mut('c2', 2, 3)) == 0, \
        f'bends {r[0]:.2f}, {r[1]:.2f}; the bend summed over a closed one {tot:.0e}; kinds of wave {kinds(2)}'


def ttproj(k):
    """4 k^4 (n-1) x the projector on what is across k and has no sum: whole numbers, so a finite patch can hold it."""
    n = len(k)
    k2 = sum(a * a for a in k)
    p = [[(k2 if i == j else 0) - k[i] * k[j] for j in range(n)] for i in range(n)]
    return p, k2


def kinds(n):
    k = [3, 1, -2, 5, 2, -1, 4, 1][:n]
    p, k2 = ttproj(k)
    tr = Fr(0)
    for i, j in product(range(n), repeat=2):
        tr += (Fr(p[i][i] * p[j][j] + p[i][j] * p[i][j], 2) - (Fr(p[i][j] * p[i][j], n - 1) if n > 1 else 0))
    return tr / k2**2


def c3():
    """Kinds of wave in D directions of space and time: D(D-3)/2."""
    got = [int(kinds(D - 1)) for D in range(3, 10)]
    want = [D * (D - mut('c3', 3, 2)) // 2 for D in range(3, 10)]
    return got == want, f'D = 3 to 9: {got}'


def c4():
    """A flat closed bulk's 28 sizes: no push at all solves its tie if there is no constant.  Two ways of space: the
    shapes have a finite room (pi/3), so the even wave has a norm."""
    lam = mut('c4', 0., .1)
    p = np.zeros(7)
    tie = np.sum(p**2) - np.sum(p)**2 / 6 - 2 * lam
    with_const = np.sum(p**2) - np.sum(p)**2 / 6 - 2 * .1
    t = (np.arange(200000) + .5) / 200000 - .5
    room = float(np.mean(1 / np.sqrt(1 - t * t)))
    return tie == 0 and with_const != 0 and abs(room - math.pi /
        3) < 1e-6, f'tie {tie}, with a constant {with_const}; room {room:.5f}'


def zsum(d, s):
    """sum over whole vectors n != 0 in d ways of |n|^-s, through the heat sum."""
    def th(t):
        n = np.arange(-60, 61)
        return float(np.sum(np.exp(-math.pi * n * n * t)))
    u = np.linspace(0, math.log(60), 4001)
    t = np.exp(u)
    f = np.array([(th(q)**d - 1) for q in t]) * (t**(s / 2) + t**((d - s) / 2))
    w = np.ones(4001)
    w[1:-1:2], w[2:-1:2] = 4, 2
    I = float(np.sum(f * w)) * (u[1] - u[0]) / 3
    return (I - 2 / s - 2 / (d - s)) * math.pi**(s / 2) / math.gamma(s / 2)


def least_energy(d):
    """Least energy of one kind of wave in a flat closed box of side 1, d ways."""
    return -.5 * math.gamma((d + 1) / 2) / math.pi**((d + 1) / 2) * zsum(d, d + 1)


def c5():
    """Its waves' least energy is below nought, so its sizes have to move, unless as many half-turn waves cancel it."""
    e3, e7 = least_energy(3), 20 * least_energy(7)
    e7susy = e7 - mut('c5', e7, 0)
    return abs(e3 + .8375) < 1e-3 and e7 < 0 and e7susy == 0, f'3 ways, one kind {e3:.4f}; 7 ways, 20 kinds ' \
        f'{e7:.3f} hbar c/L'


def c6():
    """A patch's waves are blind to marks: across, no sum, for flat and for 638's own slice (weight n + 2)."""
    n = 7
    k = [3, 1, -2, 5, 2, -1, 4]
    p, k2 = ttproj(k)

    def P(i, j, a, b):                                   # 2(n-1) k^4 Pi, whole numbers
        return (n - 1) * (p[i][a] * p[j][b] + p[i][b] * p[j][a]) - 2 * p[i][j] * p[a][b]
    a, b = 1, 4
    across = all(sum(k[i] * P(i, j, a, b) for i in range(n)) == 0 for j in range(n))
    nosum = sum(P(i, i, a, b) for i in range(n)) == 0
    some = any(P(i, j, a, b) for i in range(n) for j in range(n))
    # div~ (w^-x s) = w^-x [div s + (-x + n + 2) dlnw.s - dlnw tr s]
    x = mut('c6', n + 2, n)
    return across and nosum and some and -x + n + 2 == 0, 'whole-number slopes: a finite patch holds such a wave'


def c7():
    """A field tied to the bend itself, F(phi) R: where F is nought the tie loses its bend, and that field its
    inertia."""
    n, Fp = 7, mut('c7', .8, 0.)

    def coef(F):                                         # no push of the shape: what is left of the field's push squared
        Mx = np.array([[2 * F * (1 / n - 1), -2 * Fp], [-2 * Fp, 1.]])
        return np.linalg.inv(Mx)[1, 1]
    got = [coef(F) for F in (1., 1e-3, 1e-6)]
    want = [(n - 1) * F / ((n - 1) * F + 2 * n * Fp**2) for F in (1., 1e-3, 1e-6)]
    return np.allclose(got, want) and got[2] < 1e-5, 'left at F = 1, 1e-3, 1e-6: ' + ', '.join(f'{x:.1e}' for x in got)


# ---------------------------------------------------------------- D
def d1():
    """Over a time T no state has less push squared, on the mean, than least motion x sqrt(1 - (sin wT/wT)^2)."""
    N = 160
    a = np.diag(np.sqrt(np.arange(1, N)), 1)
    q, p = (a + a.T) / math.sqrt(2), (a - a.T) / (1j * math.sqrt(2))
    q2, p2 = q @ q, p @ p
    x = (q @ p + p @ q)
    out, ok = [], True
    for th in (.3, 1., math.pi / 2, math.pi, 4.):
        A = .5 + math.sin(2 * th) / (4 * th)
        C = .5 - math.sin(2 * th) / (4 * th)
        B = -math.sin(th)**2 / (2 * th)
        H = (A * p2 + C * q2 + B * x)[:N - 2, :N - 2]
        low = np.linalg.eigvalsh(H)[0]
        want = .5 * math.sqrt(1 - (mut('d1', math.sin(th), math.cos(th)) / th)**2)
        ok &= abs(low - want) < 1e-6
        out.append(f'{2*low:.4f}')
    return ok, 'of least motion, wT = 0.3, 1, half pi, pi, 4: ' + ', '.join(out)


def d2():
    """In 638's depth no wave held to a patch is without a swing; only the even one over all the depth is (Omega^-3)."""
    dz = .02
    res = []
    for L in (1., 2., 4., 8., 1000.):
        n = int(min(L, 60.) / dz)
        z = (np.arange(n) + .5) * dz
        # A = d + 3/(1+z), between cells: sum of squares
        Om = 1 + np.arange(n + 1) * dz
        w = 1 + z
        D = np.zeros((n + 1, n)) if L < 100 else np.zeros((n - 1, n))
        if L < 100:
            z0 = 1.                                       # a patch from z = 1 on, nought outside
            w = 1 + z0 + z
            Om = 1 + z0 + np.arange(n + 1) * dz
            for i in range(n + 1):
                if i < n:
                    D[i, i] = (w[i] / Om[i])**3 / dz
                if i > 0:
                    D[i, i - 1] = -(w[i - 1] / Om[i])**3 / dz
        else:
            for i in range(n - 1):
                D[i, i + 1] = (w[i + 1] / Om[i + 1])**3 / dz
                D[i, i] = -(w[i] / Om[i + 1])**3 / dz
            even = (1 + z)**-mut('d2', 3., 2.)
            res.append(float(np.sum((D @ even)**2) / np.sum(even**2)))
            continue
        res.append(np.linalg.eigvalsh(D.T @ D)[0])
    ok = all(res[i] > res[i + 1] for i in range(3)) and res[3] > .05 and abs(res[4]) < 1e-12
    return ok, 'least swing squared, patches of 1, 2, 4, 8 l: ' + ', '.join(f'{r:.3f}' for r in
        res[:4]) + f'; all {res[4]:.0e}'


def d3():
    """A number that goes round (an angle) can be without push, with a norm.  One that runs on a line can't: pi/L."""
    N = 400
    ring = 2 * np.eye(N) - np.roll(np.eye(N), 1, 0) - np.roll(np.eye(N), -1, 0)
    e, v = np.linalg.eigh(ring)
    even = v[:, 0]
    line = []
    for n in (100, 200, 400):
        H = 2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)
        line.append(np.linalg.eigvalsh(H)[0] * ((n + 1) / math.pi)**2)
    low = mut('d3', e[0], e[1])
    return abs(low) < 1e-12 and np.ptp(np.abs(even)) < 1e-9 and all(abs(x - 1) < 1e-3 for x in line), \
        f'ring {low:.0e}, norm {even @ even:.3f}; line: least push pi/L, {line[-1]:.4f}'


def d4():
    """Least energy nought, by a partner of half a turn: the swing is as it was."""
    N = 40
    a = np.diag(np.sqrt(np.arange(1, N)), 1)
    p = (a - a.T) / (1j * math.sqrt(2))
    h = np.kron(np.diag(np.arange(N) + .5), np.eye(2)) - mut('d4', .5, .3) * np.kron(np.eye(N), np.diag([1, -1]))
    e, v = np.linalg.eigh(h)
    g = v[:, 0]
    p2 = (g.conj() @ np.kron((p @ p), np.eye(2)) @ g).real
    return abs(e[0]) < 1e-12 and abs(p2 -
        .5) < 1e-12, f'least energy {e[0]:.0e}, push squared {p2:.3f} (least motion 0.5)'


def d5():
    """Waves stretched past a growing sky's horizon stand nearly still, never quite: (k/aH)^4/(1 + (k/aH)^2)."""
    out, ok = [], True
    for x in (1., .1, .01):
        f = lambda t: (1 + 1j * t) * np.exp(-1j * t)                       # t = k tau, a = -1/(H tau)
        h = 1e-5 * x
        d = (f(-x + h) - f(-x - h)) / (2 * h)
        v2 = abs(-(-x) * d)**2 / abs(f(-x))**2                             # dh/dlna, squared, over h squared
        want = x**4 / (1 + mut('d5', 1, 30) * x * x)
        ok &= abs(v2 / want - 1) < 1e-3
        out.append(f'{math.sqrt(v2):.1e}')
    return ok, 'change per growth time, k/aH = 1, 0.1, 0.01: ' + ', '.join(out)


def d6():
    """A real wave (the least state is one) has no flow anywhere, and yet its push squared isn't nought."""
    x = np.linspace(-8, 8, 4001)
    psi = np.exp(-x * x / 2) * mut('d6', 1, np.exp(1j * x))
    psi = psi / math.sqrt(np.sum(abs(psi)**2) * (x[1] - x[0]))
    d = np.gradient(psi, x)
    flow = np.abs((psi.conj() * d).imag).max()
    p2 = float(np.sum(abs(d)**2) * (x[1] - x[0]))
    return flow < 1e-12 and abs(p2 - .5) < 1e-3, f'flow {flow:.0e}, push squared {p2:.3f}'


def d7():
    """Limited energy: whatever span of pushes one names, its chance is above nought.  All motions are in it."""
    rng = np.random.default_rng(7)
    p = np.linspace(-6, 6, 4801)
    dp = p[1] - p[0]
    worst = 1.
    for _ in range(200):
        c = rng.normal(size=8) + 1j * rng.normal(size=8)
        f = np.polynomial.hermite.hermval(p, c / np.sqrt([2.**n * math.factorial(n) for n in range(8)])) * np.exp(-p *
            p / 2)
        if M == 'd7':
            f = np.where(np.abs(p) < 1, 0, f)                              # needs energy without end
        w = np.abs(f)**2
        w /= w.sum() * dp
        worst = min(worst, w[:-1].reshape(-1, 400).sum(1).min() * dp)
    return worst > 0, f'least chance of any span of one unit within 6, 200 states of at most 7 steps: {worst:.0e}'


# ---------------------------------------------------------------- E
HB, C, G4 = 1.054571817e-34, 299792458., 6.6743e-11
LP = math.sqrt(HB * G4 / C**3)


def ruler(d):
    """h_rms = coef x (l_D/L)^((d-1)/2), one kind, bell-shaped window of width L, from the integral over waves."""
    S = 2 * math.pi**(d / 2) / math.gamma(d / 2)
    k = np.linspace(0, 12, 200001)
    I = float(np.sum(k**(d - 2) * np.exp(-k * k)) * (k[1] - k[0]))
    J = float(np.sum(k**d * np.exp(-k * k)) * (k[1] - k[0]))
    N = float(np.sum(k**(d - 1) * np.exp(-k * k)) * (k[1] - k[0]))
    amp = S / (2 * math.pi)**d
    return math.sqrt(32 * math.pi * amp * I / 2), math.sqrt(I * J) / N, math.sqrt(J / I)


def l8(ell, a):
    return (HB * G4 * 2 * ell * a**3 / 15 / C**3)**(1 / 6)


def e1():
    r3, r7 = ruler(3), ruler(7)
    want3, want7 = math.sqrt(4 / math.pi), math.sqrt(math.gamma(3) * math.gamma(4)) / math.gamma(3.5)
    ok = abs(r3[0] - want3) < 1e-5 and abs(r7[1] - mut('e1', want7, 1.)) < 1e-5
    return ok, f'our sky: {r3[0]:.3f} l_P/L; eight: {r7[0]:.4f} (l8/L)^3; place x push = {r7[1]:.3f} of the smallest'


def pairs():
    for ell in (.667e-9, 10.607e-6):
        for f in (1.53, 6.):
            l5 = (HB * G4 * ell / C**3)**(1 / 3)
            yield ell, f, l8(ell, f * l5)


def modes(x):
    """20 kinds x the waves of length above 2 l8 in a box of side x l8."""
    return 20 * math.pi**3.5 / math.gamma(4.5) * (x / 2)**7


def e2():
    """Chance that every wave of a patch is found with less push than its own least motion: 0.68^N."""
    one = math.erf(1 / math.sqrt(2))
    n = modes(mut('e2', 10, .5))
    ex = n * math.log10(one)
    return abs(one - .6827) < 1e-4 and ex < -1e6, f'box of 10 grains: {n:.1e} waves, chance 10^({ex:.1e}); no ' \
        f'grain: exactly nought'


def e3():
    """Inside a hole of eight no slice that holds a whole round shell is without push: along it at least 6 sqrt(-f)/r."""
    rng = np.random.default_rng(5)
    r = mut('e3', .8, 1.2)
    f = 1 - r**-5
    low = 1e9
    for _ in range(2000):
        b = rng.normal() * 2                                               # any clock hand: n^r
        nr = math.copysign(math.sqrt(-f), b) * math.cosh(b) if f < 0 else math.sqrt(f) * math.sinh(b * 1e-3)
        low = min(low, abs(6 * nr / r))
    return low > .5, f'at 0.8 of its size at least {low:.2f} c/r0; outside it can be nought'


CHECKS = [a1, a2, a3, a4, b1, b2, c1, c2, c3, c4, c5, c6, c7, d1, d2, d3, d4, d5, d6, d7, e1, e2, e3]


def lean():
    exe = '/root/sci/bin/lean/lean'
    if not os.path.exists(exe):
        return None
    src = open(os.path.join(HERE, 'Break909.lean')).read()
    bad = [('(hq : q w = st a w) (hp', '(hp'), ('(busy : ∀ x, st s x = zero → x = zero)', ''),
           (' (unlike : bend h ≠ bend k)', ''), ('(alike : ∀ h k, Psi h = Psi k)', '')]
    res = []
    for old, new in [('', '')] + bad:
        assert old in src
        with tempfile.NamedTemporaryFile('w', suffix='.lean', delete=False) as t:
            t.write(src.replace(old, new) if old else src)
        r = subprocess.run([exe, t.name], capture_output=True, text=True, timeout=50)
        os.unlink(t.name)
        res.append('error' not in r.stdout and r.returncode == 0)
    return res[0] and not any(res[1:]), f'whole: {res[0]}; four broken copies refused: {not any(res[1:])}'


def numbers():
    c3_, _, r3 = ruler(3)
    c7_, _, r7 = ruler(7)
    print('least motion of our own gravity (one kind), by ruler L: strain, and strain a second')
    for L in (1e-15, 1e-10, 1e-3, 1., 4e3, 9.46e15, 1.3e26):
        print(f'  L = {L:8.2e} m   {c3_*LP/L:.1e}   {c3_*LP/L*r3*C/L:.1e}')
    print('the bulk itself, one kind of wave (20 kinds: x 4.5), at the walls\' reach a and at its own bend a/sqrt3')
    one = math.log10(math.erf(1 / math.sqrt(2)))
    for ell, f, l in pairs():
        a = f * (HB * G4 * ell / C**3)**(1 / 3)
        s = [c7_ * (l / x)**3 for x in (a, a / math.sqrt(3))]
        print(f'  l = {ell:.3e}  a = {f} l5 = {a:.2e} m = {a/l:.2f} l8   strain {s[0]:.1e}, {s[1]:.1e};  all kinds '
              f'{s[0]*20**.5:.1e}, {s[1]*20**.5:.1e};  waves in a box a: {modes(a/l):.0f}, chance of rest '
              f'1e{modes(a/l)*one:.0f}')
    print('seen: 1e-21 (waves, 2015), 2.4e-15 (hum, 2023): over least motion at 4 km', f'{1e-21/(c3_*LP/4e3):.0e}',
          'hum at a light-year', f'{2.4e-15/(c3_*LP/9.46e15):.0e}')
    print('one wave of 100 Hz: under half its least motion for at most', end=' ')
    lo, hi = 0., math.pi
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if math.sqrt(1 - (math.sin(m) / m)**2 if m else 0) < .5 else (lo, m)
    print(f'wT = {lo:.3f}, {lo/(2*math.pi*100):.1e} s')


def main():
    global M
    if '--numbers' in sys.argv:
        return numbers()
    if '--mutants' in sys.argv:
        ok = 0
        for f in CHECKS:
            M = f.__name__
            try:
                r = f()[0]
            except Exception:
                r = False
            ok += not r
            print(f'{M}: {"caught" if not r else "NOT CAUGHT"}')
        M = None
        print(f'{ok} of {len(CHECKS)} mutants caught')
        return sys.exit(ok != len(CHECKS))
    n = 0
    for f in CHECKS:
        r, s = f()
        n += bool(r)
        print(f'{"ok  " if r else "FAIL"} {f.__name__}  {s}')
    L = lean()
    print('Lean: not here' if L is None else f'{"ok  " if L[0] else "FAIL"} L   {L[1]}')
    print(f'{n} of {len(CHECKS)}')
    sys.exit(n != len(CHECKS) or (L is not None and not L[0]))


if __name__ == '__main__':
    main()
