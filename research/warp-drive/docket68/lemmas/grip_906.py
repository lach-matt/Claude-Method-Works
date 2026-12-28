#!/usr/bin/env python3
"""grip_906.py -- entry 8167108305 checked: the grip with an anchor that can move, the crossing at 0.168 pm, the bulk.

Page: GRIP-906.md.  Own code; nothing imported from grip_869.py.  Lengths L = 3.97744e-10 m, rates c/L, fields
Bc = 4.414e9 T, light w = 10.3 (5.11 keV).  q = k^2 - w^2.  Read: the guide's sizes and the thread's figures (THREAD).
Guide: the ring wave as one sparse problem in k at the light's own w: fields on two interleaved grids, electrons that
drift and have weight, positives on springs, the anchors' swing (free weights, or a layer whose energy is
P tr(F^T F)/det F), the vacuum with one loop.  k comes from shifted inverse steps.
Bulk: the extra pull of a bent depth by its own waves; the same with walls, by finite volumes in (u; w1, w2, w3).
Run: python3 grip_906.py [--selftest | --mutants] [names]        (numpy, scipy; under a minute each)
"""

import itertools, math, sys, time, warnings
from fractions import Fraction
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
from scipy.integrate import quad
from scipy.interpolate import CubicSpline
from scipy.linalg import eigh_tridiagonal
from scipy.special import erf, j1, jv, y1, yv

warnings.filterwarnings('ignore', category=RuntimeWarning)
X_ = {}  # mutants switch one thing each
AL, BC, MU0 = 1 / 137.035999, 4.41400528e9, 1.25663706e-6
ME, HB, C0, MP = 9.1093837e-31, 1.054571817e-34, 299792458.0, 1836.15267
LU = 3.97744e-10
TU, LC = LU / C0, HB / ME / C0
MU = LU / LC  # e Bc / m in c/L
w = 0.01 * MU
CC, LI, RO, OP = 718.7, 6.687, 16.13, 1000.0
UN, BUDGET = BC**2 / MU0, 1.53e29
PM = 1e-12 / LU
KS = 5.56e13
THREAD = dict(q=(0.032747, 0.065124), per=(224, 720), big=(0.573, 0.963), small=(0.0280, 0.0809))
THREAD.update(gam=(5.51e5, 8.91e5), cross=0.168, step=3.75, slab=60.51, far=19.095)


def near(a, b, tol):
    return abs(a - b) <= tol * abs(b)


# ---- the vacuum, one loop, by a plain sum in log s
_s = np.exp(np.linspace(-22, 4.6, 4001))
_e = np.exp(-_s) * math.log(_s[1] / _s[0]) * AL / 2 / math.pi


def loop(b):
    z = b * _s
    sm, y = z < 0.03, np.clip(z, 0.03, 300)
    f = np.where(sm, -4 * z**3 / 45 + 4 * z**5 / 315, 1 / np.tanh(y) - y / np.sinh(y) ** 2 - 2 * z / 3)
    g = np.where(sm, -4 * z**2 / 15 + 4 * z**4 / 63, 2 * (y / np.tanh(y) - 1) / np.sinh(y) ** 2 - 2 / 3)
    return b + np.sum(_e * f / _s), 1 + np.sum(_e * g)


_b = np.r_[0, np.geomspace(1e-4, 400, 900)]
_h = np.array([(0, 1)] + [loop(b) for b in _b[1:]])
HB_, HP_, BH_ = CubicSpline(_b, _h[:, 0]), CubicSpline(_b, _h[:, 1]), CubicSpline(_h[:, 0], _b)

# ---- the guide at rest
N5 = lambda t: (lambda t: t * t * (6 - 8 * t + 3 * t * t))(np.clip(t, 0, 1))  # the thread's taper


def wide(x):
    """W, its slope, and which wall"""
    s = np.where((x >= LI) & (x <= LI + 1), 1, np.where((x >= RO) & (x <= RO + 1), -1, 0))
    u = np.clip(np.where(x < LI + 1, x - LI, np.where(x > RO, RO + 1 - x, 1.0)), 0, 1)
    return u**4 * (35 - 84 * u + 70 * u**2 - 20 * u**3), s * 140 * u**3 * (1 - u) ** 3, s


def back(x, tap=0.0, d=0.0, sm=0.0):
    """fields, electrons' charge sg, drift v; tap: the taper; d, sm: the gas's edge at the gap drawn in, smeared"""
    x = np.asarray(x, float)
    W, D, s = wide(x)
    h, j, N = CC * W / x, CC * D / x, (s != 0) * 1.0
    if tap:
        N = N * np.where(x < 11, N5((x - LI) / tap), N5((RO + 1 - x) / tap))
    if d or sm:
        a = np.where(x < 11, LI + 1 - x, x - RO)
        f = 0.5 * (1 + erf((a - d) / sm)) if sm else (a >= d) * 1.0
        N = np.where((x > LI) & (x < RO + 1) & (f > 1e-9), f, 0)
    sg = OP**2 / MU * N
    v = -np.divide(j, sg, out=np.zeros_like(x), where=sg > 0)
    be = BH_(h)  # the field in the electrons' own frame
    for _ in range(12):
        q = np.maximum(be, 1e-9)
        t = HB_(q) / q
        be = h / t * np.sqrt(np.maximum(1 - v * v, 0))
    b, q = h / t, np.maximum(be, 1e-3)
    return dict(h=h, j=j, N=N, sg=sg, v=v, b=b, E0=v * b, t=t, L2=(HP_(q) - t) / q**2)


def grid(cut=0.15, dw=1e-3, dg=0.01, fine=2e-5, edge=0.0):
    """cut: walls from there on; cut = 0: all, with empty room on both sides; edge: finest at the gap's faces"""
    def grow(a, b, h, top):
        r = [0.0]
        while r[-1] < abs(b - a):
            r.append(r[-1] + min(top, max(h, 0.05 * r[-1])))
        return a + (b - a) * np.array(r) / r[-1]
    P = [np.linspace(LI + 1, RO, round((RO - LI - 1) / dg) + 1)]
    A = cut or 0.2
    for a, s in ((LI, 1), (RO + 1, -1)):
        P.append(a + s * np.linspace(A, 1, round((1 - A) / dw) + 1))
        if not cut:
            P += [a + s * grow(0, A, fine, dw), grow(a, 2.0 if s > 0 else 40.0, fine, 0.02)]
        if edge:
            P += [grow(a + s, a + s - s * 0.05, edge, dw), grow(a + s, a + s + s * 0.05, edge, dg)]
    x = np.unique(np.round(np.concatenate(P), 10))
    return x[np.r_[True, np.diff(x) > 1e-9]]


class Wave:
    """K: spring in N/m, None: positives held fast; gam: the spring's rub; Gam: the anchor's; weigh: electrons' weight;
    anc: None (fixed), ('free', protons per positive), ('layer', P in Bc^2/mu0); nut: rub at the weak faces, against
    the positives; skin: (depth, rub) at the gap's faces"""
    half = {'ex', 'b1', 'ux', 'xx', 'ax', 'tx'}

    def __init__(s, x, K=None, gam=0.0, Gam=0.0, weigh=1.0, anc=None, tap=0.0, nut=0.0, skin=None, **edge):
        n, d, h = len(x), np.diff(x), (x[1:] + x[:-1]) / 2
        s.x, s.h, s.d, s.n = x, h, d, n
        B = lambda z: back(z, tap, **edge)
        H, L, R = B(h), B(x - 1e-7), B(x + 1e-7)
        dl, dr = np.r_[0, d] / 2, np.r_[d, 0] / 2
        vol = s.vol = dl + dr
        fl, fr = dl / vol, dr / vol
        mean = lambda k: fl * L[k] + fr * R[k]
        slope = lambda f, z, e=1e-6: (f(z + e) - f(z - e)) / 2 / e
        side = lambda f: fl * f(x - 2e-6) * (L['sg'] > 0) + fr * f(x + 2e-6) * (R['sg'] > 0)
        D0 = lambda z: (lambda r: z * r['t'] * r['E0'])(B(z))
        rho = lambda z: slope(D0, z) / z * X_.get('gauss', 1)
        sh, sn, vh, b0 = H['sg'], mean('sg'), H['v'], H['b']
        vn = np.divide(fl * L['sg'] * L['v'] + fr * R['sg'] * R['v'], sn, out=np.zeros(n), where=sn > 0)
        ph, pn = (sh + rho(h)) * (sh > 0), sn + side(rho)  # positives
        s.ph, s.sh = ph, sh
        I, dia = sp.diags, sp.diags
        up = dia([-1 / d, 1 / d], [0, 1], shape=(n - 1, n))
        toh = dia([0.5 * np.ones(n - 1)] * 2, [0, 1], shape=(n - 1, n))
        ton = dia([fl[1:], fr[:-1]], [-1, 0], shape=(n, n - 1))
        one, on = np.ones(n - 1), np.ones(n)
        gap = dia([-one, one], [-1, 0], shape=(n, n - 1))
        div = I(1 / x / vol) @ gap @ I(h)
        names = ['ex', 'b1', 'ez', 'ux', 'uz', 'n1'] + ['xx', 'xz'] * (K is not None) + ['ax', 'az'] * bool(anc)
        names += ['tx', 'tz'] * bool(anc and anc[0] == 'layer')
        s.off, k = {}, 0
        for a in names:
            s.off[a] = k
            k += n - 1 if a in s.half else n
        s.N, T = k, ([], [])

        def put(which, r, c, m):
            m = sp.coo_matrix(m)
            T[which].append((m.row + s.off[r], m.col + s.off[c], m.data.astype(complex)))
        a, kk = lambda *z: put(0, *z), lambda *z: put(1, *z)  # (A + k B) y = 0
        t, L2, E0 = H['t'], H['L2'], H['E0']
        m1, m2, ee, em = t + L2 * b0**2, -L2 * b0 * E0, t - L2 * E0**2, L2 * E0 * b0
        kk('ex', 'ex', I(1j * one)), a('ex', 'ez', -up), a('ex', 'b1', I(-1j * w * one))
        kk('b1', 'b1', I(-1j * m1)), kk('b1', 'ex', I(-1j * m2))
        a('b1', 'ex', I(1j * w * ee)), a('b1', 'b1', I(1j * w * em)), a('b1', 'ux', I(sh))
        a('ez', 'b1', div @ I(m1)), a('ez', 'ex', div @ I(m2)), a('ez', 'ez', I(1j * w * mean('t')))
        a('ez', 'uz', I(sn)), a('ez', 'n1', I(vn))
        # electrons: weight, drift, push
        gh, gn, ha = (1 - vh**2) ** -0.5 * weigh, (1 - vn**2) ** -0.5 * weigh, X_.get('hall', 1)
        rub = lambda z, q, c: nut * (1 - q) * (c > 0) * (np.minimum(abs(z - LI), abs(z - RO - 1)) <= max(tap, 1e-9))
        nh, nn = rub(h, H['N'], sh), rub(x, mean('N'), sn)
        if skin:
            on_ = lambda z: skin[1] * (((z > LI + 1 - skin[0]) & (z < LI + 1)) | ((z > RO) & (z < RO + skin[0])))
            nh, nn = nh + on_(h), nn + on_(x)
        a('ux', 'ux', I(-1j * w * gh + nh)), kk('ux', 'ux', I(1j * vh * gh)), a('ux', 'ex', I(MU * one))
        a('ux', 'b1', I(-MU * vh)), a('ux', 'uz', -MU * ha * I(b0) @ toh)
        a('uz', 'uz', I(-1j * w * gn**3 + nn)), kk('uz', 'uz', I(1j * vn * gn**3)), a('uz', 'ez', I(MU * on))
        a('uz', 'ux', I(gn**3 * side(lambda z: slope(lambda y: B(y)['v'], z))) @ ton + MU * ha * ton @ I(b0))
        a('n1', 'n1', I(-1j * w * on)), kk('n1', 'n1', I(1j * vn)), a('n1', 'ux', div @ I(sh))
        kk('n1', 'uz', I(1j * sn))
        if K is not None:
            c, z = MU / MP, K * TU**2 / (MP * ME) - 1j * w * gam
            r1, r2 = (np.divide(p, q, out=0 * p, where=q > 0) / MP * r for p, q, r in ((sh, ph, nh), (sn, pn, nn)))
            a('ux', 'xx', I(1j * w * nh)), a('uz', 'xz', I(1j * w * nn))
            a('xx', 'ux', I(-r1)), a('xz', 'uz', I(-r2))
            a('b1', 'xx', I(1j * w * ph)), a('ez', 'xz', I(1j * w * pn))
            dE = slope(lambda y: B(y)['E0'], h) * (sh > 0)
            a('xx', 'xx', I(z - w * w - c * dE - 1j * w * r1)), a('xx', 'ex', I(-c * one))
            a('xx', 'xz', -1j * w * c * I(b0) @ toh), a('xz', 'xx', 1j * w * c * ton @ I(b0))
            a('xz', 'xz', I(z - w * w - 1j * w * r2)), a('xz', 'ez', I(-c * on))
        if anc:
            f = lambda z: anc[1] * np.where(z < 11, N5((z - LI) / tap), N5((RO + 1 - z) / tap)) * (z > LI) * (z < RO + 1)
            if anc[0] == 'free':
                rh, rn = anc[1] * ph / c, anc[1] * pn / c
            else:
                P, Pn = f(h), fl * f(x - 1e-7) + fr * f(x + 1e-7)
                rh, rn = 4 * P, 4 * Pn
            ih, in_ = (1 / np.where(r > 0, r, 1) for r in (rh, rn))
            G, eq = -w * w - 1j * w * Gam, X_.get('equal', 1)
            a('xx', 'ax', I(-z * one)), a('xz', 'az', I(-z * on))
            a('ax', 'ax', I(G + ih * ph / c * z * eq)), a('ax', 'xx', I(-ih * ph / c * z * eq))
            a('az', 'az', I(G + in_ * pn / c * z * eq)), a('az', 'xz', I(-in_ * pn / c * z * eq))
        if anc and anc[0] == 'layer':  # T_ij = P (3 d_j a_i + 2 d_i a_j - div a), light's pace lengthwise
            g = (I(np.r_[0, 1 / vol[1:-1], 0]) @ gap).tocsr()
            out, xn, sx = I(ih / h) @ up @ I(x), I(1 / x) @ ton, I(ih / h)
            a('ax', 'ax', -out @ I(Pn) @ (4 * g - xn) + sx @ I(P) @ (4 * I(1 / h) - toh @ g))
            kk('ax', 'az', out @ I(1j * Pn) - 1j * sx @ I(P) @ toh), kk('ax', 'tx', I(-1j * ih))
            a('tx', 'tx', I(one)), a('tx', 'az', -3 * I(P) @ up), kk('tx', 'ax', I(-2j * P))
            a('az', 'az', -I(in_) @ div @ I(2 * P) @ up), kk('az', 'ax', -I(in_) @ div @ I(3j * P))
            kk('az', 'tz', I(-1j * in_))
            a('tz', 'tz', I(on)), a('tz', 'ax', I(Pn) @ (g + xn)), kk('tz', 'az', I(-4j * Pn))
        s.A, s.B = (sp.csc_matrix((v, (r, c_)), shape=(k, k)) for r, c_, v in (map(np.concatenate, zip(*z)) for z in T))

    def solve(s, q, sg=1, turns=6):
        """the wave whose k lies nearest; the shift moves on to the root found"""
        y = np.zeros(s.N, complex)
        G = (s.h > LI + 1) & (s.h < RO)
        for a in ('ex', 'b1'):
            y[s.off[a] : s.off[a] + s.n - 1][G] = 1 / s.h[G]
        for _ in range(turns):
            k0 = sg * np.sqrt(w * w + q * (1 + 1e-6) + 0j)
            lu, old = spl.splu((s.A + k0 * s.B).tocsc()), 0
            for _ in range(8):
                z = lu.solve(-(s.B @ y))
                i = np.abs(z).argmax()
                m = z[i] / (y[i] or 1e-300)
                y, z = z / z[i], None
                if abs(m - old) < 1e-11 * abs(m):
                    break
                old = m
            q2 = (k0 + 1 / m) ** 2 - w * w
            if abs(q2 - q) < 1e-11:
                break
            q = q2
        s.y = y
        return q2

    def get(s, a):
        return s.y[s.off[a] : s.off[a] + (s.n - 1 if a in s.half else s.n)]


loss = lambda q: 2 * np.sqrt(w * w + q + 0j).imag / LU  # power, per metre
WAYS = ((1, 0.0330), (-1, 0.0653))  # with, against the inner wall's current
NS = OP**2 / MU**2 / (4 * math.pi * AL) / LC**3  # electrons per m^3
TURN = w * w * MP * ME / TU**2  # the spring on which a proton just swings with the light
REST = NS * MP * ME * C0**2  # one proton's weight per positive, J/m^3


def both(q0=(0.0330, 0.0653), x=None, **kw):
    x = grid() if x is None else x
    r = []
    for sg, q in zip((1, -1), q0):
        g = Wave(x, **kw)
        r.append((g.solve(q, sg), g))
    return r


# ---- checks: the grip
def a1():
    """anchors held fast"""
    bare = [q.real for q, _ in both((0.0277, 0.0497), weigh=1e-9)]
    r = [q for q, _ in both(K=KS, gam=1e-4, weigh=1e-9)]
    f = [q for q, _ in both(K=KS, gam=1e-4)]
    per = [loss(q) * 1e4 for q in r]
    z = np.linspace(LI + 0.05, LI + 0.95, 4001)
    b = back(z)
    low = 1 + CubicSpline(z, z * b['t'] * b['E0'])(z, 1) / z / b['sg']
    ok = near(low.min(), 0.94161, 1e-4)
    ok &= all(near(a.real, b_, 1e-3) and near(c, d, 5e-3) for a, b_, c, d in zip(r, THREAD['q'], per, THREAD['per']))
    return ok, (
        f'q {r[0].real:.6f}, {r[1].real:.6f} (positives held fast: {bare[0]:.5f}, {bare[1]:.5f}), loss {per[0]:.1f}, '
        f'{per[1]:.1f} per metre and unit width; with the electrons\' weight q {f[0].real:.5f}, {f[1].real:.5f}, loss '
        f'{loss(f[0])*1e4:.1f}, {loss(f[1])*1e4:.1f}; least n+/n {low.min():.5f}'
    )


def a2():
    """the thread's four trial rates as gamma times one number plus Gamma times another"""
    o, ok = [], True
    for big, small, per in zip(THREAD['big'], THREAD['small'], THREAD['per']):
        B = (big - small) / 0.99e-6
        A = big - B * 1e-6
        ok &= near(A * 1e4, per, 0.005)
        o.append(f'{A*1e4:.1f} x gamma + {B:.3g} x Gamma; left for faces and all else {A-per*1e-4:+.0e} (rounding 6e-5)')
    return ok, '; '.join(o)


def a3():
    """a spring between proton and anchor: what the anchor weighs"""
    need = KS / TURN
    o, ok = [f'under {need:.0f} protons each ({need*REST:.2g} J/m^3) the spring changes sign'], near(need, 552, 2e-3)
    for m, q0 in ((3e4, (0.0329, 0.065)), (5e3, (0.0324, 0.0635)), (1e3, (0.0302, 0.0564)), (200, (0.02, 0.0281))):
        a = both(q0, K=KS, gam=1e-4, anc=('free', m))
        b = both([q.real for q, _ in a], K=KS, Gam=1e-7, anc=('free', m))
        o.append(f'{m:.0f}: q {a[0][0].real:.4f}, {a[1][0].real:.4f}, gamma x {loss(a[0][0])*1e4:.0f}, '
                 f'{loss(a[1][0])*1e4:.0f}, Gamma x {loss(b[0][0])*1e7:.2g}, {loss(b[1][0])*1e7:.2g}')
        if m == 3e4:
            ok &= near(loss(a[1][0]) * 1e4, 719, 2e-3) and near(loss(b[1][0]) * 1e7, 7290, 0.02)
        if m == 200:
            ok &= near(a[1][0].real, 0.0281, 0.02)
    return ok, '; '.join(o) + f'; 3e4 protons each: {3e4*REST:.2g} J/m^3, {3e4*REST/BUDGET:.0f} budgets'


def layer(P0, q0, x, **kw):
    return both(q0, x, K=KS, anc=('layer', P0), tap=0.1, **kw)


def a4():
    """an even layer as anchor, tapered as the thread says: sound along it runs at light's own pace"""
    x, o, ok = grid(cut=0), [], True
    for P0, q0 in ((84009.0, (0.0358, 0.0385)), (1.5e7, (0.03298, 0.06514))):
        a, b = layer(P0, q0, x, gam=1e-4), layer(P0, q0, x, Gam=1e-7)
        c = [loss(q) * 1e7 for q, _ in b]
        o.append(f'{P0*UN:.2g} Pa ({4*P0*MU/MP/(OP**2/MU):.3g} protons each): q {a[0][0].real:.4f}, {a[1][0].real:.4f}, '
                 f'gamma x {loss(a[0][0])*1e4:.0f}, {loss(a[1][0])*1e4:.0f}, Gamma x {c[0]:.2g}, {c[1]:.2g}')
        ok &= (1.2e8 < c[0] < 1.8e8 and 5e8 < c[1] < 7e8) if P0 < 1e6 else (4e5 < c[0] < 7e5 and 3e6 < c[1] < 5e6)
    return ok, '; '.join(o)


# ---- checks: the crossing
def c1():
    """what a cold fluid needs, where the wave's rate meets the gas's"""
    N = (w / OP) ** 2
    t = min(z.real for z in np.roots([3, -8, 6, 0, -N]) if abs(z.imag) < 1e-12 and z.real > 0)
    at, n = 0.1 * t / PM, N * NS
    step = n ** (-1 / 3) * 1e12
    kf = (3 * math.pi**2 * n) ** (1 / 3)
    p = kf * LC
    E = math.hypot(1, p)
    lam, scr = 2 * math.pi / kf * 1e12, LC * 1e12 / math.sqrt(4 * AL / math.pi * p * E)
    way = p / E / w / PM
    skin = NS * 0.1 * LU * (2 * t**3 - 2 * t**4 + 0.6 * t**5)
    b = CC * 35 * (0.1 * t) ** 4 / LI
    lb = LC * 1e12 / math.sqrt(b)
    f = lambda z: 0.1 * z / PM - (N5(z) * NS) ** (-1 / 3) * 1e12
    lo, hi = 1e-3, 0.5
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) < 0 else (lo, m)
    b2 = back(np.array([LI + 1 - 1e-6]))['b'][0]
    ok = near(at, THREAD['cross'], 5e-3) and near(step, THREAD['step'], 5e-3)
    return ok, (
        f'crossing at {at:.4f} pm, step {step:.3f} pm; one electron there for each {1e12/math.sqrt(skin):.0f} pm '
        f'squared '
        f'of face; own wavelength {lam:.1f} pm, screening {scr:.1f}, way in one radian of light {way:.1f}; field '
        f'{b*BC:.1f} T, level {lb/1000:.0f} nm wide; step = depth only {0.1*lo/PM:.1f} pm in; at the gap: '
        f'{LC*1e12/math.sqrt(b2):.3f} pm, step {NS**(-1/3)*1e12:.3f}'
    )


def c2():
    """how much light gets to the weak faces, and what any rubbing there can take"""
    x, o = grid(cut=0), []
    r = both(K=KS, gam=1e-4, tap=0.1, x=x)
    cut = both(K=KS, gam=1e-4)
    ok = max(abs(a[0] - b[0]) for a, b in zip(r, cut)) < 2e-5  # the outer walls left out or in
    for (q, g), n in zip(r, ('with', 'against')):
        b = np.abs(g.get('b1'))
        z = [b[np.abs(g.h - LI - u).argmin()] / b.max() for u in (0.5, 0.3, 0.1)]
        ok &= z[2] < 1e-30
        o.append(f'{n}: field left at 0.5, 0.3, 0.1 L of the inner wall ' + ', '.join(f'{v:.0e}' for v in z))
    held = [loss(q) for q, _ in both(tap=0.1, x=x, q0=(0.02796, 0.04982), nut=10.0)]
    o.append(f'anchors fast, rub 10 at the weak faces: {held[0]:.0e}, {held[1]:.0e} per metre')
    ok &= max(held) < 1e-60
    top = [0, 0]
    for nu in (0.1, 1.0, 10.0, 100.0):
        a = [loss(q) for q, _ in layer(1.5e7, (0.03298, 0.06514), x, nut=nu)]
        top = [max(p, q) for p, q in zip(top, a)]
        o.append(f'anchors loose, rub {nu:g}: {a[0]:.1e}, {a[1]:.1e}')
    ok &= 5e-7 < top[0] < 3e-6 and 4e-6 < top[1] < 2e-5
    a = [loss(q) for q, _ in layer(1e6, (0.0326, 0.0633), x, nut=10.0)]
    b = [loss(q) * 1e7 for q, _ in layer(1e6, (0.0326, 0.0633), x, Gam=1e-7)]
    s = [p / q * THREAD['gam'][i] for i, (p, q) in enumerate(zip(a, b))]
    o.append(f'a layer 15 times lighter: {a[0]:.1e}, {a[1]:.1e}, Gamma x {b[0]:.2g}, {b[1]:.2g}; at the thread\'s '
        f'Gamma share '
             f'{s[0]:.0e}, {s[1]:.0e}')
    ok &= max(s) < 1e-4
    return ok, '; '.join(o)


def c3():
    """the gas's edge where the light is: moved, smeared, or made to rub"""
    x, o, ok = grid(edge=1e-5), [], True
    q0 = [(q.real, loss(q)) for q, _ in both(K=KS, gam=1e-4, x=x)]
    for d, sm in ((0.04, 0), (0.18, 0), (0, 0.18)):
        r = [(q.real, loss(q)) for q, _ in both(K=KS, gam=1e-4, x=x, d=d * PM, sm=sm * PM)]
        c = [a / b - 1 for p, z in zip(r, q0) for a, b in zip(p, z)]
        ok &= max(map(abs, c)) < 1e-3
        o.append(f'in by {d}, smeared {sm} pm: q {c[0]:+.0e}, {c[2]:+.0e}, loss {c[1]:+.0e}, {c[3]:+.0e}')
    a, b = ([loss(q) for q, _ in both((0.02796, 0.04982), x, skin=(z, 1.0))] for z in (0.18 * PM, 0.99))
    ok &= 0.01 < a[0] / b[0] < 0.03 and a[1] < a[0]
    o.append(f'a skin of 0.18 pm takes {100*a[0]/b[0]:.1f}, {100*a[1]/b[1]:.1f} in 100 of what the whole wall\'s rub '
        f'takes')
    return ok, '; '.join(o)


# ---- checks: the bulk, lengths in l
gx, gw = np.polynomial.legendre.leggauss(24)


def extra(r, h=0.0, force=True):
    """the extra pull over the massless tensor one; source and test each a weighted slab |u| <= h"""
    def f(m):
        A = 2 / math.pi**2 / m / (j1(m) ** 2 + y1(m) ** 2)
        if h:
            U = 1 + h * (gx + 1) / 2
            z = U**2 * (y1(m) * jv(2, m * U) - j1(m) * yv(2, m * U)) * math.pi * m / 2
            A *= (np.sum(gw * z / U**3) / np.sum(gw / U**3)) ** 2
        return A * math.exp(-m * r) * (1 + m * r if force else 1)
    o = dict(limit=400, epsrel=1e-10)
    return X_.get('third', 4 / 3) * sum(quad(f, a, b, **o)[0] for a, b in ((1e-9, 1), (1, 20 / r), (20 / r, 60 / r)))


def b1():
    s, m = extra(1, 0.1), extra(1)
    f, p = extra(25 / 10.607), extra(25 / 10.607, force=False)
    far, close = extra(50, force=False) * 2500, extra(0.003, force=False) * 0.003
    ok = near(100 * s, THREAD['slab'], 1e-4) and near(100 * f, THREAD['far'], 1e-4)
    ok &= near(far, 2 / 3, 0.02) and near(close, 4 / 3 / math.pi, 5e-3)
    return ok, (
        f'slab at r = l {100*s:.2f}% in force, {100*extra(1, 0.1, False):.1f}% in potential (no width: {100*m:.2f}%); '
        f'25 um, l 10.607 um: {100*f:.3f}% in force, {100*p:.2f}% in '
        f'potential; far off x r^2 {far:.3f}, close by x r {close:.4f} (4/3pi = {4/3/math.pi:.4f})'
    )


def b2():
    """what is left of the walls at each depth: weight s^(n-1)/(1+s)^(n+3), s the sum of n walls' numbers"""
    beta = lambda a, b: Fraction(math.factorial(a - 1) * math.factorial(b - 1), math.factorial(a + b - 1))
    r = []
    for n in (1, 2, 3):
        p = n + 3 + X_.get('power', 0)
        s2 = beta(n + 2, p - n - 2) / beta(n, p - n)
        r.append(s2 * n * Fraction(2, n * (n + 1)))
    room = 8 * Fraction(1, 2) * beta(3, 3)
    return r == [1, 2, 3] and room == Fraction(2,
        15), f'second moment for 1, 2, 3 walls: {[str(v) for v in r]}; room {room} a^3'


def pair(nw, a, h=0.1, nh=5, nz=30, top=60.0, wt=200.0, nc=11, p=7.0, nl=70, src=None, pin=False):
    """the bulk with nw walls and with none: rates and weights of the source's spread, by finite volumes"""
    q = np.expm1(np.linspace(0, 1, nz + 1) * math.log((1 + top) / (1 + h))) * (1 + h) + h
    ez, ew = np.r_[np.linspace(0, h, nh + 1), q[1:]], np.sinh(np.linspace(0, 1, nc + 1) * p) / math.sinh(p) * wt * a
    z, c, dz, dw = (ez[1:] + ez[:-1]) / 2, (ew[1:] + ew[:-1]) / 2, np.diff(ez), np.diff(ew)
    trip = list(itertools.combinations_with_replacement(range(nc), nw))
    at, Nz, Nt, pw = {t: i for i, t in enumerate(trip)}, len(z), len(trip), nw + 3
    many = [math.factorial(nw) / math.prod(math.factorial(t.count(k)) for k in set(t)) for t in trip]
    W = np.array([[c[i] for i in t] for t in trip])
    dV, S = np.array([math.prod(dw[i] for i in t) for t in trip]) * many, W.sum(1) / a
    mu = (1 + z[:, None] + S) ** -pw * dz[:, None] * dV
    C = mu.sum()
    kz = (1 + ez[1:-1, None] + S) ** -pw * dV / np.diff(z)[:, None] / C
    mu, I = mu / C, np.arange(Nz * Nt).reshape(Nz, Nt)
    T = [(I[:-1].ravel(), I[1:].ravel(), kz.ravel())]
    for j, t in enumerate(trip):  # one wall's number up by one
        for k in set(t) - {nc - 1}:
            rest = list(t)
            rest.remove(k)
            face = math.prod(dw[i] for i in rest) * many[j] * t.count(k) / (c[k + 1] - c[k]) / C
            i = at[tuple(sorted(rest + [k + 1]))]
            T.append((I[:, j], I[:, i], (1 + z + (W[j].sum() - c[k] + ew[k + 1]) / a) ** -pw * dz * face))
    r, k, v = map(np.concatenate, zip(*T))
    N, sm = Nz * Nt, np.sqrt(mu.ravel())
    K = sp.coo_matrix((v, (r, k)), shape=(N, N)).tocsr()
    K = K + K.T
    H = (sp.diags(1 / sm) @ (sp.diags(np.asarray(K.sum(1)).ravel()) - K) @ sp.diags(1 / sm)).tocsc()
    m5, k5 = mu.sum(1), kz.sum(1)
    g = (z < h) * 1.0 if src is None else src(z)
    g = g / np.sum(m5 * g)
    e5, V = eigh_tridiagonal((np.r_[k5, 0] + np.r_[0, k5]) / m5, -k5 / np.sqrt(m5[1:] * m5[:-1]))
    five = np.maximum(e5, 0), (V.T @ (np.sqrt(m5) * (g - 1))) ** 2
    G = g[:, None] * np.ones(Nt)
    if pin:
        G = np.zeros((Nz, Nt))
        G[:, 0] = g / np.sum(mu[:, 0] * g)
    lu = spl.splu(H + sp.identity(N, format='csc'), permc_spec='MMD_AT_PLUS_A', options=dict(SymmetricMode=True))
    y = (G.ravel() - 1) * sm
    n0 = np.linalg.norm(y)
    Q, al, be = [y / n0], [], []
    for _ in range(nl):
        y = lu.solve(Q[-1])
        al.append(y @ Q[-1])
        for _ in (0, 1):
            y -= np.array(Q).T @ (np.array(Q) @ y)
        be.append(np.linalg.norm(y))
        if be[-1] < 1e-13:
            break
        Q.append(y / be[-1])
    e, V = eigh_tridiagonal(np.array(al), np.array(be[: len(al) - 1]))
    var = float(np.sum(m5 * g * g) - 1)
    mom = float((mu * (W**2).sum(1) / (a * (1 + z[:, None])) ** 2).sum())
    return (np.maximum(1 / e - 1, 0), n0**2 * V[0] ** 2), five, var, mom


def pull(s, r, force):
    x = np.sqrt(s[0]) * r
    return 4 / 3 * np.sum(s[1] * np.exp(-x) * (1 + x if force else 1))


RS = np.geomspace(0.02, 20, 90)


def b3():
    """0 <= R8 - R5 <= 2 (a/l)^2 Var g (with n walls n/3 of it), pulls and heat"""
    ok, o = True, []
    c, low = X_.get('bound', 1), 1
    for nw, a in ((1, 1.0), (1, 0.03), (3, 1.0), (3, 0.3), (3, 0.1), (3, 0.03)):
        e8, e5, var, mom = pair(nw, a)
        top = 2 * a * a * var * nw / 3 * c
        d = np.array([[pull(e8, r, f) - pull(e5, r, f) for f in (0, 1)] for r in RS]) / top
        heat = max(np.sum(e8[1] * np.exp(-t * e8[0])) - np.sum(e5[1] * np.exp(-t * e5[0])) for t in np.geomspace(1e-3,
            30, 60))
        low = min(low, d.min())
        ok &= d.min() > -1e-3 and d.max() <= 1 and heat <= 0.75 * top
        o.append(f'{nw} wall(s), a = {a} l (Var {var:.2f}, moment {mom:.2f}): {d[:,0].max():.3f} potential, '
            f'{d[:,1].max():.3f} force')
    return ok, f'greatest share of the bound (least {low:.0e}): ' + '; '.join(o)


def b4():
    """small walls: R8 - R5 -> 2 (a/l)^2 sum of m r e^(-m r); and stuff pinned where the walls cross"""
    src, a = lambda z: 1 / (1 + z * z) ** 2, 0.003
    e8, e5, var, _ = pair(1, a, nc=80, p=8.0, wt=1000.0, nz=60, nh=6, src=src)
    top, x = 2 / 3 * a * a * var, np.sqrt(e5[0])
    d = [max(pull(e8, r, f) - pull(e5, r, f) for r in RS) / top for f in (0, 1)]
    l = [max(np.sum(e5[1] * np.exp(-x * r) * (x * r) ** (1 + f)) for r in RS) / var for f in (0, 1)]
    ok = all(near(u, v, 0.06) for u, v in zip(d, l)) and l[0] < math.exp(-1) and l[1] < 4 * math.exp(-2)
    e8, e5, *_ = pair(3, 0.03, nc=9, nz=22, nh=3, pin=True)
    s = [(pull(e8, r, 0) - pull(e5, r, 0)) / (2 * 0.03**2 / r**2) for r in (1, 3, 10)]
    ok &= all(0.2 < v < 1 for v in s)
    return ok, (
        f'one wall, a = {a}: {d[0]:.3f}, {d[1]:.3f} of the bound, law {l[0]:.3f}, {l[1]:.3f}, never over '
        f'{math.exp(-1):.3f}, '
        f'{4*math.exp(-2):.3f}; pinned at the crossing, over 2a^2/r^2 at r = 1, 3, 10: ' + ', '
        ''.join(f'{v:.2f}' for v in s)
    )


CHECKS = [
    ('A1', 'anchors held fast', a1),
    ('A2', 'the trial rates taken apart', a2),
    ('A3', 'what the anchor weighs', a3),
    ('A4', 'an even layer as anchor', a4),
    ('C1', 'a fluid at the crossing?', c1),
    ('C2', 'the weak faces', c2),
    ('C3', 'the edge at the gap', c3),
    ('B1', 'the extra pull', b1),
    ('B2', 'the second moment', b2),
    ('B3', 'the bound', b3),
    ('B4', 'small walls, pinned stuff', b4),
]
MUTANTS = [
    ('hall', 0.5, a1, 'half the push of the lines on moving electrons'),
    ('gauss', -3, a1, 'positives put in by a wrong Gauss\'s law'),
    ('equal', 0, a3, 'the anchor not pushed back'),
    ('equal', 0, a4, 'the same for the layer'),
    ('third', 1.0, b1, 'a massless wave\'s share for the heavy ones'),
    ('power', 1, b2, 'one wall too many in the weight'),
    ('bound', 0.1, b3, 'a bound ten times tighter'),
]


def main():
    t, bad = time.time(), 0
    arg = sys.argv[1] if len(sys.argv) > 1 else '--selftest'
    if arg == '--mutants':
        for k, v, f, why in MUTANTS:
            X_.clear()
            X_[k] = v
            try:
                ok = f()[0]
            except Exception as e:
                ok, why = False, why + f' (stopped: {type(e).__name__})'
            bad += bool(ok)
            print(('MISSED ' if ok else 'caught ') + why, flush=True)
        X_.clear()
        print(f'{len(MUTANTS)-bad} of {len(MUTANTS)} caught, {time.time()-t:.0f} s')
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
