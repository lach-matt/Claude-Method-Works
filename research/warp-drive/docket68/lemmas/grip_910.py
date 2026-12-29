#!/usr/bin/env python3
"""grip_910.py -- entries 8167942643 and 8168548800 checked: the anchor with its inputs, the sweep, a field of the bulk
as the tie; the bound on a wall's load, the heavy wall's weight, and lines that take the ions' push away.

Page: GRIP-910.md.  Lengths L = 3.97744e-10 m, rates c/L, light w = 10.3 (5.11 keV), stresses in U0 = Bc^2/mu0.
Guide: the light, electrons and positives are grip_906.py's own (loaded from beside this file or from docket68/lemmas);
new here: an anchor by the plain law of springs (shear 168103.24 F, no first modulus, weight 50336206.48 F, free at both
outer faces, filling the gap), to fourth order in the step, for its sound is 0.035 L long; rub against the room or the
ions; the loss shared out by the powers.  Bulk: the odd field of least cost by finite volumes in depth and short ways.
Run: python3 grip_910.py [--selftest | --control | --mutants] [names]        (numpy, scipy; under a minute each)
"""

import importlib.util, math, os, sys, time
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
from scipy.linalg import eigh_tridiagonal

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name):
    for d in (HERE,):
        if os.path.exists(p := os.path.join(d, name + '.py')):
            s = importlib.util.spec_from_file_location(name, p)
            m = importlib.util.module_from_spec(s)
            s.loader.exec_module(m)
            return m
    raise SystemExit(name + '.py not found')


G = load('grip_906')
X_ = {}  # mutants switch one thing each
LI, RO, w, LU, KS = G.LI, G.RO, G.w, G.LU, G.KS
SH, RH = 168103.24, 50336206.48  # their shear and weight, in U0
T = dict(q=(0.032920904, 0.065005799), tie=(0.02250, 0.07195), anc=(0.55018, 0.89102), base=(0.57268, 0.96298))
T.update(up=(0.57704, 0.97026), add=(0.69852, 1.05218))
HC, GN, MP_ = 1.0545718e-34 * 2.99792458e8, 6.6743e-11, 1.67262192e-27
LP2, C0 = 2.6121e-70, 2.99792458e8
near = lambda a, b, t: abs(a - b) <= t * abs(b)
F = lambda z: np.where(z < 11, G.N5((z - LI) / 0.1), G.N5((RO + 1 - z) / 0.1)) * (z > LI) * (z < RO + 1)


def grid(h, fine=2e-5):
    def grow(a, b, s, top):
        r = [0.0]
        while r[-1] < abs(b - a):
            r.append(r[-1] + min(top, max(s, 0.05 * r[-1])))
        return a + (b - a) * np.array(r) / r[-1]
    P = [np.linspace(LI + 1, RO, round((RO - LI - 1) / h) + 1)]
    for a, s in ((LI, 1), (RO + 1, -1)):
        P += [a + s * np.linspace(0.2, 1, round(0.8 / h) + 1), a + s * grow(0, 0.2, fine, h)]
        P.append(grow(a, 2.0 if s > 0 else 40.0, fine, 0.02))
    x = np.unique(np.round(np.concatenate(P), 10))
    return x[np.r_[True, np.diff(x) > 1e-9]]


class Hooke(G.Wave):
    """rub: how the electrons are braked, A(1-N) + add, against the 'room' or the 'ions'"""

    def __init__(s, x, rh=RH, sh=SH, gam=1e-4, Gam=1e-6, A=0.1, add=0.0, to='room'):
        ions = to == 'ions'
        super().__init__(x, K=KS, gam=gam, tap=0.1, nut=A * ions, skin=(1.0, add) if ions and add else None)
        n, d, h, I = s.n, s.d, s.h, sp.diags
        fl, fr = np.r_[0, d] / 2 / s.vol, np.r_[d, 0] / 2 / s.vol
        side = lambda f: fl * f(x - 1e-7) + fr * f(x + 1e-7)
        blk = lambda r, c: s.A[s.off[r] : s.off[r] + n, s.off[c] : s.off[c] + n].diagonal()
        s.pn, s.sn = (blk('ez', 'xz') / 1j / w).real, blk('ez', 'uz').real
        c, z = G.MU / G.MP, KS * G.TU**2 / (G.MP * G.ME) - 1j * w * gam
        s.off = dict(s.off)
        for a in ('ax', 'az', 'tx', 'tz'):
            s.off[a] = s.N
            s.N += n - 1 if a in s.half else n
        t = ([], [])

        def put(i, r, cc, m):
            m = sp.coo_matrix(m)
            t[i].append((m.row + s.off[r], m.col + s.off[cc], m.data.astype(complex)))
        a, k = lambda *q: put(0, *q), lambda *q: put(1, *q)
        gap = I([-np.ones(n - 1), np.ones(n - 1)], [-1, 0], shape=(n, n - 1))
        up = I([-1 / d, 1 / d], [0, 1], shape=(n - 1, n))
        fh, fn = F(h), side(F)
        s.rhh, s.rhn, m = rh * fh, rh * fn, sh * X_.get('shear', 1)
        ih, in_ = (1 / np.where(r > 0, r, 1) for r in (s.rhh, s.rhn))
        W, eq = -w * w - 1j * w * Gam, X_.get('equal', 1)
        one, on = np.ones(n - 1), np.ones(n)
        a('xx', 'ax', I(-z * one)), a('xz', 'az', I(-z * on))
        a('ax', 'ax', I(W + ih * s.ph / c * z * eq)), a('ax', 'xx', I(-ih * s.ph / c * z * eq))
        a('az', 'az', I(W + in_ * s.pn / c * z * eq)), a('az', 'xz', I(-in_ * s.pn / c * z * eq))
        if not X_.get('second'):  # takes the step's error out of the sound's pace
            d1 = I([-one, one], [0, 1], shape=(n - 1, n))
            d2 = I([-np.ones(n - 2), np.ones(n - 2)], [0, 1], shape=(n - 2, n - 1))
            a('az', 'az', -W / 12 * I(in_) @ d1.T @ I(s.rhh) @ d1)
            a('ax', 'ax', -W / 12 * I(ih) @ d2.T @ I(s.rhn[1:-1]) @ d2)
        # T_rr = 2 m a_r', T_ff = 2 m a_r/r, T_rz = m (a_z' + i k a_r), T_zz = 2 m i k a_z
        g, div = I(np.r_[0, 1 / s.vol[1:-1], 0]) @ gap, I(1 / x / s.vol) @ gap @ I(h)
        a('ax', 'ax', -I(ih / h) @ up @ I(2 * x * m * fn) @ g + I(ih / h / h * 2 * m * fh)), k('ax', 'tx', I(-1j * ih))
        a('tx', 'tx', I(one)), a('tx', 'az', -I(m * fh) @ up), k('tx', 'ax', I(-1j * m * fh))
        a('az', 'tx', -I(in_) @ div), k('az', 'tz', I(-1j * in_))
        a('tz', 'tz', I(on)), k('tz', 'az', I(-2j * m * fn))
        if not ions:
            wall = lambda y: (y > LI) & (y < LI + 1) | (y > RO) & (y < RO + 1)
            r = lambda y: np.where(wall(y), A * (1 - F(y)) + add, 0)
            a('ux', 'ux', I(r(h))), a('uz', 'uz', I(r(x)))
        out = []
        for M, q in zip((s.A, s.B), t):
            M = M.tocoo()
            r, cc, v = map(np.concatenate, zip(*([(M.row, M.col, M.data)] + q)))
            out.append(sp.csc_matrix((v, (r, cc)), shape=(s.N, s.N)))
        s.A, s.B = out

    def powers(s, gam=1e-4, Gam=1e-6, R=None):
        """what the ties, the anchor and a rub of one against the ions take, the last wall by wall; weighted by R(b)"""
        ux, uz, xx, xz, ax, az = (s.get(a) for a in ('ux', 'uz', 'xx', 'xz', 'ax', 'az'))
        dh, dn, x = s.h * s.d, s.x * s.vol, s.x
        S = lambda f, a, k, b: float(np.sum(dh * f * np.abs(a) ** 2) + np.sum(dn * k * np.abs(b) ** 2))
        tie = gam * G.MP * w * w * S(s.ph, xx - ax, s.pn, xz - az)
        anc = Gam * G.MU * w * w * S(s.rhh, ax, s.rhn, az)
        Rh, Rn = (R(G.back(z, 0.1)['b']) if R else 1.0 for z in (s.h, x))
        rub = [S(s.sh * i * Rh, ux + 1j * w * xx, s.sn * j * Rn, uz + 1j * w * xz)
               for i, j in ((s.h < 11, x < 11), (s.h > 11, x > 11))]
        return tie, anc, rub


def both(x, q0=(0.032921, 0.065006), turns=3, **kw):
    r = []
    for sg, q in zip((1, -1), q0):
        g = Hooke(x, **kw)
        r.append((g.solve(q, sg, turns), g))
    return r


L2 = lambda r: [G.loss(q) for q, _ in r]
GRID = {}


def base(h=None):  # the mutants run on a coarser step, on which the right version passes too (--control)
    h = h or (6e-4 if X_ else 4e-4)
    if h not in GRID:
        GRID[h] = (x := grid(h)), both(x)
    return GRID[h]


# ---- the guide
def a1():
    """their inputs, turned round"""
    rest = RH * G.UN
    each, bud, pace = rest / G.REST, rest / G.BUDGET, math.sqrt(SH / RH)
    y = np.linspace(LI, RO + 1, 200001)
    room = 2 * math.pi * float(np.sum(F(y) * y) * (y[1] - y[0])) * LU**2
    kg = rest / C0**2 * room
    n = rest / (1.67492750e-27 * C0**2)
    pf = 1.0545718e-34 * (3 * math.pi**2 * n) ** (1 / 3)
    u = np.linspace(0, pf, 20001) + pf / 40000
    P = float(np.sum(u[:-1] ** 4 / np.hypot(u[:-1], 1.6749275e-27 * C0)) * pf / 20000) * C0
    P /= 3 * math.pi**2 * 1.0545718e-34**3
    ok = near(each, 29083, 1e-4) and near(rest, 7.804e32, 2e-4) and near(pace, 0.05779, 1e-4)
    ok &= near(pace * math.sqrt(2), 0.08173, 1e-4) and near(bud, 5100, 2e-3) and near(P / G.BUDGET, 13, 0.05)
    return ok, (
        f'{each:.0f} protons each, {rest:.4g} J/m^3 = {bud:.0f} budgets; paces {pace:.5f}, {pace*2**.5:.5f}; shear '
        f'{SH*G.UN:.3g} Pa = {SH*G.UN/G.BUDGET:.0f} budgets; {rest/C0**2:.2g} kg/m^3, {kg:.2f} kg per metre of guide; '
        f'the positives\' own {G.REST:.2g} J/m^3, {G.REST/G.BUDGET:.2f}; as cold neutrons it would push with {P:.2g} '
        f'Pa, '
        f'{P/G.BUDGET:.0f} budgets; sound {2*math.pi*pace/w*LU*1e12:.0f} pm long'
    )


def a2():
    """q, loss and its two parts"""
    ok, o = True, []
    for h in (6e-4,) if X_ else (4e-4, 3e-4):
        r = base(h)[1]
        for i, (q, g) in enumerate(r):
            t, a, _ = g.powers()
            l = G.loss(q)
            t, a = l * t / (t + a), l * a / (t + a)
            ok &= near(q.real, T['q'][i], 5e-5) and near(l, T['base'][i], 2e-3)
            ok &= near(t, T['tie'][i], 4e-3) and near(a, T['anc'][i], 2e-3)
            o.append(f'step {h:g}: q {q.real:.7f}, loss {l:.5f} = {t:.5f} + {a:.5f}')
    return ok, '; '.join(o)


def a3():
    """the sweep, against the room and against the ions; 2e-5 through the walls, run and summed"""
    (x, b), o = base(), []
    b0 = L2(b)
    want = [[u - v for u, v in zip(T[k], T['base'])] for k in ('up', 'add')]
    (room, add), ions = want, [0, 0]
    if not X_.get('sum'):
        room = [u - v for u, v in zip(L2(both(x, A=100)), b0)]
        ions = [u - v for u, v in zip(L2(both(x, A=100, to='ions')), L2(both(x, A=0.1, to='ions')))]
        add = [u - v for u, v in zip(L2(both(x, add=2e-5)), b0)]
    one = []
    for (q, g), l in zip(b, b0):
        t, a, r = g.powers()
        one.append([l * v / (t + a) for v in r])
    s = [2e-5 * sum(v) * X_.get('sum', 1) for v in one]
    use = ions if X_.get('ions') else room
    ok = all(near(u, v, 0.02) for u, v in zip(use, want[0])) and all(near(u, v, 2e-3) for u, v in zip(add, want[1]))
    ok &= all(near(u, v, 0.01) for u, v in zip(s, want[1])) and max(ions) < 2e-5
    return ok, (
        f'A 0.1 to 100 against the room +{room[0]:.5f}, +{room[1]:.5f} (theirs +{want[0][0]:.5f}, +{want[0][1]:.5f}), '
        f'against the ions +{ions[0]:.0e}, +{ions[1]:.0e}; 2e-5 through the walls +{add[0]:.5f}, +{add[1]:.5f} (theirs '
        f'+{want[1][0]:.5f}, +{want[1][1]:.5f}), summed on the wave without it +{s[0]:.5f}, +{s[1]:.5f}; per unit of '
        f'rub '
        f'and metre, inner and outer wall: with {one[0][0]:.3g}, {one[0][1]:.4g}; against {one[1][0]:.4g}, '
        f'{one[1][1]:.3g}'
    )


def a4():
    """the same sum with loose nuclei's own rates, and what 2e-5 is beside them"""
    P = load('grip_869')
    B = np.geomspace(27, 95, 30)
    R = np.array([P.nu(P.NE, b) * (P.low(P.NE, b)[1] if not X_.get('rest') else 1) for b in B])
    f = lambda b: np.interp(b, B, R, left=0)
    o = []
    for q, g in base()[1]:
        t, a, r = g.powers(R=f)
        o.append(G.loss(q) * sum(r) / (t + a))
    face = [P.nu(P.NE, b) * P.low(P.NE, b)[1] for b in P.FACES]
    ok = near(o[0], 1.3e4, 0.15) and near(o[1], 2.2e4, 0.15)
    return ok, (
        f'loose nuclei take {o[0]:.3g}, {o[1]:.3g} per metre (GRIP-869: 1.3e4, 2.2e4); their rub at the inner and outer '
        f'face {face[0]:.2f}, {face[1]:.2f}; 2e-5 is one loose nucleus in {face[1]/2e-5:.0f} (with, outer wall) and in '
        f'{face[0]/2e-5:.0f} (against, inner); a cold crystal\'s 0.08, 60 are {0.08/6290:.1e}, {60/4430:.1e} of rub'
    )


def a5():
    """the anchor rings: its weight changed a little, and its echo gone"""
    x, o, r = base()[0], [], {}
    fs = (0.9992, 1.0015, 1.0036) if not X_.get('mute') else (0.99999, 1.00001)
    for f in fs:
        r[f] = L2(both(x, rh=RH * f))
        o.append(f'weight x {f}: {r[f][0]:.3g}, {r[f][1]:.3g}')
    v = [z[0] for z in r.values()]
    ok = min(v) < 0.5 and max(v) > 100
    for y in (0.1,):
        a = L2(both(x, Gam=y))
        ok &= 4e3 < a[0] < 7e3 and 7e3 < a[1] < 1.1e4
        o.append(f'Gamma {y}: {a[0]:.2g}, {a[1]:.2g}')
    pace = math.sqrt(SH / RH)
    trip = (RO + 1 - LI) / pace
    o.append(f'sound crosses in {trip:.0f} L/c, so {1/(1e-6*trip):.0f} times before Gamma stills it; 0.15% of weight is '
             f'{0.00075*(RO+1-LI)*LU*1e12:.0f} pm of its {(RO+1-LI)*LU*1e9:.1f} nm')
    return ok, '; '.join(o)


# ---- the bulk; stiffness over M c^2, M the field's whole weight per ion, both sides
def geo(a, b, h):
    r = [0.0]
    while r[-1] < b - a:
        r.append(r[-1] + h * 1.15 ** len(r))
    return a + (b - a) * np.array(r) / r[-1]


def tie(nw, D, h, l=1e4, nz=24, nr=16, even=False, term=0.0):
    """least cost of a swing of one averaged over |z| < D and a ball |w| < h in nw short ways of reach 1; even:
    not nailed
    to the sheet, but with a spring term there"""
    z = np.r_[D * np.linspace(0, 1, nz + 1), geo(D, 60 * l, D / nz)[1:]]
    r = np.r_[h * np.linspace(0, 1, nr + 1), geo(h, 60, h / nr)[1:]]
    zc, rc, dz = (z[1:] + z[:-1]) / 2, (r[1:] + r[:-1]) / 2, np.diff(z)
    om = {1: 2, 2: 2 * math.pi, 3: 4 * math.pi}[nw]
    vol, ar = om * np.diff(r**nw) / nw, om * r[1:-1] ** (nw - 1)
    c, wc = np.polynomial.legendre.leggauss(10)
    c, t = (c + 1) / 2, (np.arange(10) + 0.5) / 20 * math.pi
    if nw == 3:
        s = (np.sqrt(1 - c * c)[:, None] * (np.cos(t) + np.sin(t)) + c[:, None]).ravel()
        wt = np.repeat(wc / 2, 10) / 10
    else:
        s, wt = (np.ones(1), np.ones(1)) if nw == 1 else (np.cos(t) + np.sin(t), np.ones(10) / 10)
    W = lambda Z, R: np.tensordot((1 + Z[..., None] / l + R[..., None] * s) ** -(nw + 3.0), wt, 1)
    M = lambda a, b: np.meshgrid(a, b, indexing='ij')
    Z, R = M(zc, rc)
    mu = W(Z, R) * dz[:, None] * vol
    kz = W(*M(z[1:-1], rc)) * vol / np.diff(zc)[:, None]
    kr = W(*M(zc, r[1:-1])) * dz[:, None] * ar / np.diff(rc)
    I = np.arange(mu.size).reshape(mu.shape)
    K = sp.coo_matrix((np.r_[kz.ravel(), kr.ravel()], (np.r_[I[:-1].ravel(), I[:, :-1].ravel()],
        np.r_[I[1:].ravel(), I[:, 1:].ravel()])), shape=(mu.size,) * 2).tocsr()
    K = K + K.T
    d = np.asarray(K.sum(1)).ravel()
    skin = W(0 * rc, rc) * vol
    d[I[0]] += skin * (term if even else 1 / zc[0])
    f = ((Z < D) & (R < h)) * mu
    f = f.ravel() / f.sum()
    return mu.sum() / l / X_.get('sides', 1), 1 / float(f @ spl.spsolve((sp.diags(d) - K).tocsc() / mu.sum(), f))


def b1():
    """6 M c^2/(D l), and the walls' room 2 a^3/15"""
    o, ok = [], True
    for D in (1e-3, 1e-2, 0.1):
        room, k = tie(3, D * 1e4, 3.0)
        o.append(f'D = {D} l: {k*D*1e8/6*X_.get("six",1):.3f}')
        ok &= near(k * D * 1e8 / 6 * X_.get('six', 1), 1, {1e-3: 0.02, 1e-2: 0.03, 0.1: 0.35}[D])
    ok &= near(room, 1 / 15, 0.03)
    return ok, f'stiffness x D l/(6 M c^2): {"; ".join(o)}; room per side {room:.4f} l a^3 (1/15 = {1/15:.4f})'


CAP = 0.4 / (10 * math.pi / 3)  # an even slab |z| < D
WIDE = 4 / 15 * 2 / 15 / (10 * math.pi / 3) * 3  # the heavy wall's own weight, thickness t


def b2():
    """a ball of radius h in one, two and three short ways"""
    o, ok = [], True
    for nw in (1, 2, 3):
        k = [tie(nw, 1.0, h)[1] * 1e4 / 6 for h in (0.1, 0.01, 1e-3, 1e-4)]
        o.append(f'{nw}: ' + ', '.join(f'{v:.4f}' for v in k))
        r = k[2] / k[3]
        ok &= (near(r, 1, 0.01), 1.05 < r < 1.3, near(r, 10, 0.1))[nw - 1 + X_.get('ways', 0)]
    far = tie(3, 10.0, 1e-3)[1] * 1e5 / 6
    ok &= near(far, 1 / (1 + CAP / (1e-3 * 100)), 0.05)
    e = [tie(3, 1.0, h, l=30.0, even=True, term=2.58 / 30)[1] * 900 / 5.16 for h in (0.1, 1e-3, 1e-4)]
    ok &= near(e[0], 1, 0.1) and near(e[1] / e[2], 5.6, 0.15)
    return ok, (
        f'D = a, h = 0.1, 0.01, 0.001, 0.0001 a, share of 6Mc^2/(D l) left, by short ways: {"; ".join(o)}; D = 10 a, '
        f'h = 0.001 a: {far:.3f}, law 1/(1 + {CAP:.4f} a^3/(h D^2)) = {1/(1+CAP/0.1):.3f}; a like-sided field held only '
        f'by a leak\'s spring 2.58/l on the whole sheet: 2 x 2.58 M c^2/l^2 times {e[0]:.3f}, {e[1]:.3f}, {e[2]:.3f} '
        f'for '
        f'h = 0.1, 0.001, 0.0001 a (l = 30 a); with the field\'s own M^2: 2(b - 2 + sqrt(4 + M^2)) = '
        f'{2*(2.58-2+math.sqrt(4-2.73)):.2f}'
    )


ELLS = (0.667e-9, 10.607e-6)


def b3():
    """our own sizes: smallest; largest l"""
    o, ok = [], True
    for l, tev in zip(ELLS, (1100, 8.9)):
        l5 = (LP2 * l) ** (1 / 3)
        t = HC / (tev * 1.602176634e-7)
        tl, th = HC / (1.9 * 1.602176634e-7), HC / ((5800 if l < 1e-8 else 46) * 1.602176634e-7)
        g = [(LP2 * 2 * l * (a * l5) ** 3 / 15) ** (1 / 6) for a in (1.53, 6)]
        a = [1.53 * l5, 6 * l5]
        soft = max(WIDE * A**3 / (H * th**2) for A, H in zip(a, g))
        M = KS * t * l / 3 / C0**2
        half = WIDE * a[1] ** 3 / t**2
        ok &= soft * X_.get('thin', 1) < 1e-6 and 1.4 < a[0] / g[0] < 4 and 1.4 < a[1] / g[1] < 4
        o.append(f'l {l:.3g} m: walls\' reach a {a[0]:.1e} to {a[1]:.1e}, grain of the eight {g[0]:.1e} to {g[1]:.1e} m '
            f'({g[0]/a[0]:.2f}, {g[1]/a[1]:.2f} a); our plane\'s thickness {t:.1e} ({th:.0e} to {tl:.0e}) m; tie '
            f'softer by '
            f'{soft:.0e} at most, by half at a width of {half:.1e} m; the leak\'s spring over it {3.41/3*t/l:.1e}; '
            f'field\'s weight for 5.56e13 N/m {M/MP_:.2g} protons = {M*C0**2/1.602e-19:.2g} eV')
    ok &= near(M / MP_, 0.0286, 0.03)
    return ok, '; '.join(o)


def b4():
    """no free wave of the bulk's fields for q > 0: their waves' weight^2 along us starts at nought"""
    def low(m2, b=None, R=200.0, n=6000):
        z = np.expm1(np.linspace(0, math.log(1 + R), n + 1))
        zc, dz = (z[1:] + z[:-1]) / 2, np.diff(z)
        W, Wf = (1 + zc) ** -3, (1 + z[1:-1]) ** -3
        k, mu = Wf / np.diff(zc), W * dz
        d = np.r_[k, 0] + np.r_[0, k] + m2 * (1 + zc) ** -5 * dz
        d[0] += 1 / zc[0] if b is None else b
        return eigh_tridiagonal(d / mu, -k / np.sqrt(mu[1:] * mu[:-1]), select='i', select_range=(0, 0))[0][0]
    b = X_.get('leak', 2.58)
    r = [low(0, 0), low(0), low(-2.73, b), low(-2.73), low(-2.73, 0.6)]
    edge = 2 - math.sqrt(4 - 2.69)
    z = np.r_[np.linspace(0, 1e-3, 41), 1e-3 * np.exp(np.linspace(0, math.log(2e6), 4001))[1:]]
    zc, dz = (z[1:] + z[:-1]) / 2, np.diff(z)
    c = (1 + z[1:-1]) ** -3 / np.diff(zc)
    f = np.where(zc < 1e-3, dz, 0) / 1e-3
    A = sp.diags([-c, np.r_[c, 0] + np.r_[0, c] - 2.73 * (1 + zc) ** -5 * dz + b * (np.arange(len(zc)) == 0), -c],
        [-1, 0, 1])
    hold = 2 / float(f @ spl.spsolve(A.tocsc(), f))
    ok = r[0] > -1e-6 and min(r[1:4]) > 0 and r[4] < -1e-3 and near(edge, 0.86, 0.01) and near(hold, 3.41, 0.01)
    return ok, (
        f'lowest weight^2, 1/l^2, box 200 l: gravity\'s {r[0]:.0e}, odd {r[1]:.0e}, the leaking field\'s {r[2]:.0e}, '
        f'odd '
        f'{r[3]:.0e}; at a leak of 0.6 {r[4]:.2g}: runs away (edge 2 - sqrt(4 + M^2) = {edge:.3f}, record 0.86); the '
        f'leak\'s hold on an even field {hold:.3f} M c^2/l^2 (2(b - edge))'
    )


def b5():
    """what a tie of gravity's strength can bear, lump to lump"""
    Ma, d = 29083 * MP_, G.NS ** (-1 / 3)
    k = lambda r, l: GN * MP_ * Ma / r**3 * (1 + 4 * l / (3 * math.pi * r) * X_.get('near', 1))
    v = [[k(r, l) for l in ELLS] for r in (d, 0.84e-15)]
    turn = 1.602e-19 * 94 * G.BC * w * C0 / LU
    ok = v[1][1] < 1e-4 and near(KS / v[1][1], 1.1e18, 0.1) and 3e11 < turn < 7e11
    return ok, (
        f'at the ions\' own spacing ({d*1e12:.3f} pm) {v[0][0]:.0e}; {v[0][1]:.0e} N/m, lumps as small as a proton '
        f'{v[1][0]:.0e}; {v[1][1]:.0e}: short of 5.56e13 by {KS/v[0][0]:.0e}; {KS/v[0][1]:.0e} and {KS/v[1][0]:.0e}; '
        f'{KS/v[1][1]:.0e}; the lines\' sideways hold on a proton that swings with the light, e B w = {turn:.1e} N/m; '
        f'a proton\'s own least swing on 5.56e13 N/m {math.sqrt(1.0545718e-34/2/math.sqrt(KS*MP_))*1e12:.3f} pm'
    )


# ---- the newer entry: the bound, the depth weight, and lines that take the push away
def load_on(a, b, n=200001):
    """the ions' push at rest through a wall, by Gauss's law; electrons free of force"""
    y = np.linspace(a, b, n)[1:-1]
    m, d, e = (y[1:] + y[:-1]) / 2, np.diff(y), 1e-6
    D = lambda z: (lambda r: z * r['t'] * r['E0'])(G.back(z))
    r = G.back(m)
    return m, d, (r['sg'] + X_.get('gauss', 1) * (D(m + e) - D(m - e)) / 2 / e / m) * r['E0']


def c1():
    """|int f dr| <= 2S(1 + ln(R/l))"""
    o, ok = [], True
    for (a, b), want in zip(((LI, LI + 1), (RO, RO + 1)), (7.5623e28, None)):
        m, d, f = load_on(a, b)
        I, k = float(np.sum(f * d)) * G.UN, 2 * (1 + math.log(b / a))
        S = float(np.max(np.abs(np.cumsum(m * f * d)) / 2 / m)) * G.UN
        ok &= S * k >= abs(I) and (want is None or near(-I, want, 2e-5) and near(-I / k, 3.3186e28, 5e-5))
        ok &= want is None or near(98e9 * k / abs(I), 2.96e-18, 3e-3)
        o.append(f'{"inner" if want else "outer"} wall: {I:+.5g} Pa, S over {abs(I)/k:.5g}, for this push\'s own shape '
            f'over '
                 f'{S:.4g}; 98 GPa bears {98e9*k/abs(I):.3g}')
    rng = np.random.default_rng(910)
    y, top = np.linspace(1, 1.15, 4001), 0
    for _ in range(300):  # any stresses within S = 1: f follows from the balance
        q = [np.tanh(sum(rng.normal() * 2 * np.cos(rng.uniform(0, 60) * y + rng.uniform(0, 7)) for _ in range(4)))
             for _ in range(2)]
        f = -np.gradient(q[0], y) - (q[0] - q[1]) / y
        top = max(top, abs(np.sum((f[1:] + f[:-1]) / 2 * np.diff(y))) / 2 / (1 + math.log(1.15)))
    return ok and top <= 1.001, '; '.join(o) + f'; 300 random stresses use up to {top:.2f} of the bound'


def c2():
    """the heavy wall's depth weight and l t/(3 L^2)"""
    v = np.linspace(0, 20, 200001)
    g, h = 2 * np.tanh(v) / np.cosh(v) ** 2, 1 / np.cosh(v) ** 4
    I = lambda f: float(np.sum((f[1:] + f[:-1]) / 2) * (v[1] - v[0]))
    # own sum: least cost with that weight, nought on the sheet, by finite volumes; t/l = 1e-4
    y = np.r_[np.linspace(0, 20, 4001), geo(20, 60 / 1e-4, 0.02)[1:]]
    c, d = (y[1:] + y[:-1]) / 2, np.diff(y)
    k = np.r_[1 / c[0], (1 + 1e-4 * y[1:-1]) ** -3 / np.diff(c)]
    f = 2 * np.tanh(c) / np.cosh(np.minimum(c, 300)) ** 2 * d
    f /= f.sum()
    A = sp.diags([-k[1:], k + np.r_[k[1:], 0], -k[1:]], [-1, 0, 1])
    own = float(f @ spl.spsolve(A.tocsc(), f)) / 2
    ok = near(I(g), 1, 1e-6) and near(I(h) / 2, 1 / 3, 1e-6) and near(own * X_.get('both', 1), 1 / 3, 2e-3)
    return ok, (
        f'weight sums to {I(g):.6f}; half of sech^4\'s sum {I(h)/2:.6f}; own sum {own:.5f} l t/L^2; as an even slab of '
        f'D = 2t; with a ball of radius h: times 1 + {WIDE:.4f} a^3/(h t^2)'
    )


def turned(n=200001):
    """the inner wall with lines along the guide added, so that the lines turn through it and nothing is pushed"""
    x = np.linspace(LI, LI + 1, n)
    W, D, _ = G.wide(x)
    H, jz = G.CC * W / x, G.CC * D / x
    s = 2 * jz * H * X_.get('hoop', 1)  # d(Hz^2)/dx = -2 jz Hphi
    dx = x[1] - x[0]
    Hz2 = np.r_[np.cumsum(((s[1:] + s[:-1]) / 2 * dx)[::-1])[::-1], 0]
    return x, H, np.sqrt(Hz2), jz


def c3():
    """what field takes the ions' push away, and what it asks"""
    x, H, Hz, jz = turned()
    jp = np.where(Hz > 1e-3, jz * H / np.maximum(Hz, 1e-9), 0)
    i = (x > LI + 0.02) & (x < LI + 0.99)
    push = -np.gradient(Hz**2 / 2, x) - np.gradient(H**2 * x * x / 2, x) / x**2
    j = np.hypot(jz, jp)
    sg = G.OP**2 / G.MU
    pace = float((j[i] / sg).max())
    core = Hz[0]
    flux = math.pi * (LI * LU) ** 2 * core * G.BC
    b1 = np.abs(base()[1][1][1].get('b1')) ** 2
    h = base()[1][1][1].h
    k = (h > LI) & (h < LI + 1)
    ang = np.interp(h[k], x, np.degrees(np.arctan2(Hz, H)))
    w_ = b1[k] * h[k] * np.diff(base()[0])[k]
    ok = np.abs(push[i]).max() < 1e-3 * (jz * H).max() and pace < 0.5 and near(core * G.BC, 4.35e11, 0.02)
    m, d, f = load_on(LI, LI + 1)
    r = G.back(m)
    left = 1 - f / r['E0'] / r['sg']  # ions that drift with the electrons leave this much of the current
    return ok, (
        f'lines along the core: {core:.2f} Bc = {core*G.BC:.3g} T, a push of {core**2/2*G.UN:.3g} Pa; most force left '
        f'{np.abs(push[i]).max()/(jz*H).max():.0e} of what was; current along the lines at a pace of {pace:.3f} at most '
        f'(across them it was {np.abs(r["v"]).max():.3f}); part round the guide {core*G.BC/G.MU0:.2g} A/m; poles for '
        f'that '
        f'flux at each end {flux/4.13566770e-15:.2g}; light against: its lines in the wall are turned by '
        f'{np.sum(ang*w_)/np.sum(w_):.1f} degrees on average; ions let go: {100*left.max():.1f} in 100 of the current '
        f'left '
        f'at the most'
    )


def c4():
    """the load isn't gone: where it goes"""
    x, H, Hz, _ = turned()
    I = 2 * math.pi * G.CC * G.BC * LU / G.MU0
    S = 98e9
    B = math.sqrt(2 * G.MU0 * S)
    R = G.MU0 * I / 2 / math.pi / B
    r0 = (RO + 1) * LU
    E = G.MU0 * I * I / 4 / math.pi * math.log(R / r0)
    near_ = math.pi * G.UN * LU**2 * (G.CC**2 * math.log(RO / (LI + 1)) + Hz[0] ** 2 * LI**2)
    # flat section: sum of outward and round stress of the lines' core against the hoop outside
    core = 2 * math.pi * G.UN * LU**2 * float(np.sum((Hz**2 * x)[1:]) * (x[1] - x[0]) + Hz[0] ** 2 * LI**2 / 2)
    ring = 2 * math.pi * R * R * B * B / 2 / G.MU0 * X_.get('far', 1)
    V = E / 3 / S
    ok = near(core, ring, 0.01) and near(I, 6.31e9, 5e-3)
    return ok, (
        f'current {I:.3g} A; its lines are down to what 98 GPa bears, {B:.0f} T, {R:.2f} m out; round load on the '
        f'holder '
        f'there {ring:.4g} N per metre, twice the core\'s push summed over it {core:.4g}; lines between {E:.2g} J per '
        f'metre '
        f'(in the guide itself {near_:.2g}); least room for a holder at 98 GPa {V:.0f} m^3, {3.51*V:.0f} t of diamond '
        f'per '
        f'metre'
    )


CHECKS = [
    ('A1', 'their inputs', a1),
    ('A2', 'q and loss', a2),
    ('A3', 'the sweep', a3),
    ('A4', 'loose nuclei', a4),
    ('A5', 'the anchor rings', a5),
    ('B1', 'the tie\'s stiffness', b1),
    ('B2', 'short ways', b2),
    ('B3', 'our sizes', b3),
    ('B4', 'no free wave', b4),
    ('B5', 'gravity\'s strength', b5),
    ('C1', 'the bound', c1),
    ('C2', 'the depth weight', c2),
    ('C3', 'lines that turn', c3),
    ('C4', 'where the load goes', c4),
]
MUTANTS = [
    ('shear', 1.01, a2, 'the anchor 1 in 100 stiffer'),
    ('second', 1, a2, 'the plain step: the sound at a wrong pace'),
    ('equal', 0, a2, 'the anchor not pushed back'),
    ('ions', 1, a3, 'the sweep\'s rub against the ions'),
    ('sum', 2, a3, 'the sum over the walls doubled'),
    ('rest', 1, a4, 'loose nuclei\'s rub on the rest weight only'),
    ('mute', 1, a5, 'no change of weight to speak of'),
    ('six', 2, b1, '3 in place of 6'),
    ('sides', 2, b1, 'the room of one side halved'),
    ('ways', -1, b2, 'the law of one short way fewer'),
    ('thin', 1e4, b3, 'a plane a hundred times thinner'),
    ('leak', 0.5, b4, 'a leak under the edge'),
    ('near', 0, b5, 'without the depth\'s extra pull'),
    ('gauss', -1, c1, 'the ions\' number by a wrong Gauss\'s law'),
    ('both', 2, c2, 'one side of the sheet only'),
    ('hoop', 0.5, c3, 'core lines too weak'),
    ('far', 0.5, c4, 'half the load lost on the way'),
]


def main():
    t, bad = time.time(), 0
    arg = sys.argv[1] if len(sys.argv) > 1 else '--selftest'
    if arg == '--control':
        X_['none'] = 1
    if arg == '--mutants':
        for k, v, f, why in MUTANTS:
            if sys.argv[2:] and k not in sys.argv[2:]:
                continue
            X_.clear(), GRID.clear()
            X_[k] = v
            try:
                ok = f()[0]
            except Exception as e:
                ok, why = False, why + f' (stopped: {type(e).__name__})'
            bad += bool(ok)
            print(('MISSED ' if ok else 'caught ') + why, flush=True)
        X_.clear()
        print(f'{bad} missed, {time.time()-t:.0f} s')
        return bad
    for n, what, f in CHECKS:
        if sys.argv[2:] and n not in sys.argv[2:]:
            continue
        t1 = time.time()
        ok, s = f()
        bad += not ok
        print(f'{"ok  " if ok else "FAIL"} {n:3}{what}: {s} [{time.time()-t1:.1f} s]', flush=True)
    print(f'{bad} failed, {time.time()-t:.0f} s')
    return bad


if __name__ == '__main__':
    sys.exit(1 if main() else 0)
