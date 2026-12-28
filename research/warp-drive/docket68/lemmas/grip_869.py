#!/usr/bin/env python3
"""grip_869.py -- the layered guide's walls: do the positives add up, what grips them, how electrons tied to strong lines
knock into them, and what light does when the positives can move.

Page: GRIP-869.md.  Goes on from metal_869.py; own code, nothing imported from it.  Lengths L = 3.97744e-10 m, rates c/L,
fields Bc = 4.414e9 T, light w = 10.3 (5.11 keV); knocks in hbar = m = c = 1.  Lines run round, the current along.
Computed: Gauss's law with the vacuum's own answer; the lowest level's spinors; knock rates in closed form, by the golden
rule at any drift, and with moving screening; a crystal's regular part; the ring wave 'across' with drifting electrons,
sprung positives and the vacuum in crossed fields, solved in the round.  Read: the guide's sizes; the thread's figures
(THREAD); astro-ph/9909100, (33)-(40), (A.8).  Recalled: crystal energy, a nuclear force's reach and stiffness.
Assumed: even gas; each positive on its own spring, the same all ways; T = 0.
Run: python3 grip_869.py [--selftest | --mutants] [names]      (numpy, scipy; under a minute each)
"""

import itertools, math, sys, time
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.special import exp1

X_ = {}  # mutants switch one thing each
AL, BC, MU0, EPS0 = 1 / 137.035999, 4.41400528e9, 1.25663706e-6, 8.8541878e-12
E, ME, HB, C0, MP = 1.602176634e-19, 9.1093837e-31, 1.054571817e-34, 299792458.0, 1836.15267
LU, LC = 3.97744e-10, HB / ME / C0
TU, MC = LU / C0, LU / LC
w = 0.01 * MC
CC, LI, RO = 718.7, 6.687, 16.13
PUSH = E * C0 * BC  # newton on one charge at pace 1 in a field Bc
THREAD = dict(low=-0.1470, at=7.125, gate=491.57, low1000=0.94161, push=2.93, poles=(6.921, 16.815), K=6.5e10)
THREAD.update(Kbig=5.56e13, nu=((0.822, 0.0365), (1.927, 0.395)))
gl = np.polynomial.legendre.leggauss


def near(a, b, tol):
    return abs(a - b) <= tol * abs(b)


# ---- the vacuum: h(b) from one loop
def _hvac(b, _q=gl(3000)):
    s = np.exp(_q[0] * 17 - 7)
    z = b * s
    c = np.minimum(z, 300)
    f = np.where(z < 2e-2, -4 * z**3 / 45 + 12 * z**5 / 945, 1 / np.tanh(c) - c / np.sinh(c) ** 2 - 2 * z / 3)
    return b + AL / 2 / math.pi * np.sum(17 * _q[1] * np.exp(-s) / s * f)


_b = np.concatenate([[0], np.geomspace(1e-3, 300, 700)])
_h = np.array([0] + [_hvac(q) for q in _b[1:]])
HB_, BH_ = CubicSpline(_b, _h), CubicSpline(_h, _b)
H1_ = HB_.derivative()


# ---- the walls at rest
def shape(x):
    """W and its two slopes, and which wall (1 inner, -1 outer, 0 gap)"""
    s = np.where(x < LI + 1, 1, np.where(x > RO, -1, 0))
    u = np.clip(np.where(s > 0, x - LI, np.where(s < 0, RO + 1 - x, 1.0)), 0, 1)
    W = 35 * u**4 - 84 * u**5 + 70 * u**6 - 20 * u**7
    return W, 140 * u**3 * (1 - u) ** 3 * s, 420 * u**2 * (1 - u) ** 2 * (1 - 2 * u) * (s != 0), s


def rest(x, Op=None, beta=None):
    """h, j, electrons' charge sg, pace v, positives per electron rn, b, E0, vacuum t = D/E = H/B and its slope.
    Op: an even gas; beta: electrons only where the current is, all at one pace"""
    x = np.asarray(x, float)
    W, D, DD, s = shape(x)
    h, j = CC * W / x, CC * D / x
    if beta:
        sg, v, rn = np.abs(j) / beta, -s * beta, np.where(s != 0, 1 - beta**2, 0)
    else:
        sg = Op**2 / MC * (s != 0)
        sd = np.where(s != 0, sg, 1)
        v = -j / sd * (s != 0)
        rn = np.where(
            s != 0, 1 - X_.get('gauss', 1) * CC**2 * ((D**2 + W * DD) / x - W * D / x**2) / (x * sd**2), 0
        )
    g = np.sqrt(np.maximum(1 - v * v, 0))
    bi = BH_(h)
    for _ in range(6):
        bi = np.maximum(
            g * h * bi / HB_(np.maximum(bi, 1e-9)), 1e-9
        )  # the field the electrons see in their own frame
    t = HB_(bi) / bi
    b = h / t
    return dict(x=x, h=h, j=j, sg=sg, v=v, rn=rn, b=b, E0=v * b, t=t, L2=-(H1_(bi) - t) / bi**2, s=s)


XI, XO = np.linspace(LI + 1e-3, LI + 1 - 1e-6, 40001), np.linspace(RO + 1e-6, RO + 1 - 1e-3, 40001)


def slope(f, x):
    return CubicSpline(x, f)(x, 1)


O2 = lambda K, M=MP: K * TU**2 / (M * ME)  # a spring, N/m, as a rate squared


# ---- checks: what stands still
def g1():
    """Gauss's law for an even gas, from the fields themselves, against the thread's formula and figures"""
    o, ok = [], True
    for Op in (475, 1000):
        for x in (XI, XO):
            r = rest(x, Op)
            D = r['t'] * r['E0']  # E0 = v B from E + v x B = 0; D and H share t
            gauss = 1 + slope(x * D, x) / x / r['sg']  # rho = n+ - n = div D
            ok &= np.max(np.abs(gauss - r['rn'])) < 1e-4
            i = gauss.argmin()
            if x is XI:
                o.append(f'{Op}: least n+/n {gauss[i]:.4f} at x = {x[i]:.3f}, most {gauss.max():.3f}')
                ok &= near(gauss[i], THREAD['low'] if Op < 500 else THREAD['low1000'], 1e-3)
                ok &= Op > 500 or abs(x[i] - THREAD['at']) < 1e-3
            ok &= abs(np.trapezoid(D * 0 + (gauss - 1) * r['sg'] * x, x)) < 1e-3 * np.trapezoid(r['sg'] * x, x)
    gate = brentq(lambda O: rest(XI, O)['rn'].min(), 400, 700, xtol=1e-8)
    pace = np.abs(rest(XI, gate)['v']).max()
    return (
        ok and near(gate, THREAD['gate'], 1e-5),
        '; '.join(o) + f'; none below nought from {gate:.2f} up, pace {pace:.3f}',
    )


def g2():
    """an uneven gas: x v H = u gives n+ x = (u^2 - (xH)^2)'/2u, so W^2 (1 - v^2) must not fall from edge to gap"""
    ok, rng = True, np.random.default_rng(1)
    W, D, _, _ = shape(XI)
    u = XI - LI
    for _ in range(40):  # any pace that falls to nought at the gap's face
        a, p, q = rng.uniform(0.2, 0.999), rng.uniform(0.2, 4), rng.uniform(1, 9)
        v = a * u**p * (1 - u**q)
        sg = CC * D / XI / v
        npos = sg - slope(XI * v * CC * W / XI, XI) / XI
        rise = slope(W**2 * (1 - v**2), XI)
        m = (u > 0.05) & (u < 0.95)
        ok &= (
            np.max(np.abs(npos * XI * 2 * XI * v * (CC * W / XI) - CC**2 * rise)[m])
            < 1e-3 * CC**2 * np.abs(rise).max()
        )
    amp = 2 * math.pi * CC * BC / MU0 * LU
    least = amp / E / C0
    even = [Op**2 / MC * math.pi * ((LI + 1) ** 2 - LI**2) / (2 * math.pi * CC) for Op in (491.57, 1000)]
    b = float(rest(np.array([LI + 1 - 1e-6]), beta=0.5)['b'][0])
    ok &= near(even[0], 2.346, 2e-3) and near(least, 1.314e20, 2e-3)
    return ok, (
        f'one pace all through: n+/n = 1 - pace^2 at every place, the rest a sheet on the gap\'s face; least number '
        f'I/ec = {least:.3g} per metre and wall (not reached); at pace p: 1/p of it; an even gas has {even[0]:.2f} '
        f'(491.57), {even[1]:.2f} (1000) of it; push up to {b*PUSH:.1f} p newton (p = .225: {b*PUSH*.225:.1f}, '
        f'p = .933: {b*PUSH*.933:.1f})'
    )


def g3():
    """pushes, and what is known to grip"""
    o, ok, pk = [], True, {}
    for Op in (475, 491.57, 1000):
        r = rest(XI, Op)
        F = np.abs(r['E0']) * PUSH
        pk[Op] = F.max()
        i, dF = F.argmax(), np.abs(slope(F, XI)).max() / LU
        jp = F[np.argmax(r['j'])]
        work = np.trapezoid(F, XI) * LU / E / 1e9
        o.append(
            f'{Op}: {F[i]:.2f} N at {XI[i]:.3f} ({jp:.2f} at the current\'s peak), {work:.2f} GeV across, steepest '
            f'{dF:.3g} N/m'
        )
    n = 1000**2 / MC**2 / (4 * math.pi * AL) / LC**3
    a = (3 / 4 / math.pi / n) ** (1 / 3)
    ke = E * E / 4 / math.pi / EPS0
    kc = n * E * E / 3 / EPS0
    pc = 0.896 * n * ke / a
    load = [
        abs(np.trapezoid(rest(x, 1000)['j'] * rest(x, 1000)['b'] * rest(x, 1000)['rn'], x)) * BC**2 / MU0
        for x in (XI, XO)
    ]
    d = n ** (-1 / 3)
    strong = 40e6 * E / 1e-30
    ok &= near(pk[1000], THREAD['push'], 2e-3) and kc > THREAD['K'] > dF and pc < 1e-4 * load[1]
    u = math.sqrt(HB / 2 / (MP * ME * math.sqrt(kc / MP / ME)))
    return ok, '; '.join(o) + (
        f'; 1000: neighbours {d:.2g} m apart, their spring {kc:.3g} N/m (a proton shakes by {u/d:.2f} of a step), '
        f'their energy {pc:.2g} Pa, load {load[0]:.2g} and {load[1]:.2g}; iron {pc*26**(2/3):.1g}; the strong '
        f'force {strong:.1g} N/m but e^-{d/1.4e-15:.0f} at that distance'
    )


# ---- knocks: the lowest level, hbar = m = c = 1
NE = 1000**2 / MC**2 / (4 * math.pi * AL)  # electrons per (hbar/mc)^3 at 1000


def low(n, b):
    p = 2 * math.pi**2 * n / b
    mu = math.hypot(1, p)
    return p, mu, 2 * AL / math.pi * b * mu / p


def spinor(p):
    """lowest level, spin against the lines: H = alpha_z p + beta on (upper down, lower down)"""
    ev, U = np.linalg.eigh(np.array([[1, -p], [-p, -1]], float))
    return U[:, 1]


def wt(p, q):
    return (spinor(p) @ spinor(q)) ** 2


def J(k2, b):
    a = k2 / 2 / b
    return math.exp(a) * (1 + a) * exp1(a) - 1  # int ds s e^(-s/2b)/(s + k2)^2


def nu(n, b, f=None, g=None):
    """knock rate across, c/L, one loose unit charge per electron; f, g: weights forward and back"""
    p, mu, k2 = low(n, b)
    f, g = (wt(p, p), wt(p, -p)) if f is None else (f, g)
    if X_.get('swap'):
        f, g = g, f
    return n * math.pi * AL**2 * mu / p**3 * (f * J(k2, b) + g * J(k2 + 4 * p * p, b)) * MC


def rub(n, b, v, u2=None, w0=0.0, Nq=100, Nf=32, Np=120):
    """friction on the gas over mu v, c/L, golden rule at any drift v across, screening as at rest.
    u2, w0: only what a sprung crystal leaves uneven, 1 - exp(-q^2 u2), each knock paying one shake w0"""
    p, mu, k2 = low(n, b)
    q, wq = gl(Nq)
    lq = math.log(math.sqrt(28 * b) / 1e-3)
    q = 1e-3 * np.exp(lq * (q + 1) / 2)
    wq = wq * lq / 2 * q
    c, wc = gl(Nf)
    y, wy = gl(Np)
    tot = 0
    for a, wa in zip((c + 1) * math.pi / 4, wc * math.pi / 4):
        om = np.maximum(q * v * math.cos(a) - w0, 0)
        lo = np.sqrt(np.clip(mu - om, 1, None) ** 2 - 1)
        pp = lo[:, None] + (p - lo)[:, None] * (y + 1) / 2
        E0 = np.hypot(1, pp)
        E1 = E0 + om[:, None]
        for s in (1, -1):
            p1 = s * np.sqrt(E1**2 - 1)
            q2 = q[:, None] ** 2 + (p1 - pp) ** 2
            f = 0.5 * (1 + (pp * p1 + 1) / E0 / E1) * E1 / np.abs(p1) / (q2 + k2) ** 2
            f = f if u2 is None else f * (1 - np.exp(-q2 * u2))
            tot += wa * np.sum(wq * q * q * math.cos(a) * np.exp(-q * q / 2 / b) * (p - lo) * (f @ wy))
    return AL**2 * b / math.pi * 2 * tot / math.pi / (mu * v) * MC


def moving(n, b, v, eta=0.03, Nq=60, Nf=14, Nz=420):
    """the same with the gas's own moving screening (a filled one-way sea, all of it): Im(-1/eps)"""
    p, mu, _ = low(n, b)
    q, wq = gl(Nq)
    lq = math.log(math.sqrt(28 * b) / 1e-3)
    q = 1e-3 * np.exp(lq * (q + 1) / 2)
    wq = wq * lq / 2 * q
    c, wc = gl(Nf)
    y, wy = gl(32)
    tot = 0
    for a, wa in zip((c + 1) * math.pi / 4, wc * math.pi / 4):
        om = q * v * math.cos(a)
        lz = np.linspace(np.log(om * 0.02), np.log(3 * om * mu / p + 3 * p + 30), Nz)
        qz = np.exp(lz)[..., None]
        z = (om * (1 + 1j * eta))[None, :, None]
        lo = np.maximum(-p, p - qz)
        pp = lo + (p - lo) * (y + 1) / 2
        E0, E1 = np.hypot(1, pp), np.hypot(1, pp + qz)
        d = E1 - E0
        P = (
            b
            / 4
            / math.pi**2
            * np.sum(
                0.5 * (1 + (pp * (pp + qz) + 1) / E0 / E1) * (p - lo) * wy / 2 * (1 / (d - z) + 1 / (d + z)), -1
            )
        )
        q2 = q**2 + qz[..., 0] ** 2
        im = (-1 / (1 + 4 * math.pi * AL / q2 * np.exp(-q * q / 2 / b) * P)).imag / q2 * qz[..., 0]
        tot += wa * np.sum(wq * q * q * math.cos(a) * np.sum((im[1:] + im[:-1]) / 2 * np.diff(lz, axis=0), 0))
    return AL / 2 / math.pi**2 * 8 * tot / (mu * v) * MC


def rows(n, b, v, lat, turn, G=16):
    """what a perfect crystal's regular part still rubs, over mu v, c/L: the lines along a cube's edge"""
    p, mu, k2 = low(n, b)
    H = np.array(list(itertools.product(range(-G, G + 1), repeat=3)))
    H = H[H.sum(1) % 2 == 0] if lat == 'bcc' else H[(H[:, 0] % 2 == H[:, 1] % 2) & (H[:, 1] % 2 == H[:, 2] % 2)]
    H = H * 2 * math.pi * (n / (2 if lat == 'bcc' else 4)) ** (1 / 3)
    gx, gz, g2 = H[:, 0] * math.cos(turn) + H[:, 1] * math.sin(turn), H[:, 2], H[:, 0] ** 2 + H[:, 1] ** 2
    o = gx * v
    k = (o > 0) & (np.abs(gz) > o) & (g2 < 60 * b)
    gx, gz, g2, o = gx[k], gz[k], g2[k], o[k]
    tot = 0
    for s in (1, -1):  # E(p + gz) - E(p) = o
        pp = (-gz + s * o * np.sqrt(1 + 4 / (gz**2 - o**2))) / 2
        p1 = pp + gz
        E0, E1 = np.hypot(1, pp), np.hypot(1, p1)
        ok = (np.abs(E1 - E0 - o) < 1e-6) & (np.abs(pp) < p) & (np.abs(p1) > p)
        im = b / 4 / math.pi * 0.5 * (1 + (pp * p1 + 1) / E0 / E1) / np.abs(p1 / E1 - pp / E0)
        tot += np.sum((gx * (4 * math.pi * AL / (g2 + gz**2 + k2)) ** 2 * np.exp(-g2 / 2 / b) * im)[ok])
    return n * tot / (mu * v) * MC


FACES = [float(rest(np.array([x]), 1000)['b'][0]) for x in (LI + 1 - 1e-7, RO + 1e-7)]
BMID = float(rest(np.array([LI + 0.5]), 1000)['b'][0])  # where the drift is fastest
VMID = 0.2254


def g4():
    """which weight goes with which knock, and the four rates"""
    p, mu, k2 = low(NE, FACES[0])
    f, g = wt(p, p), wt(p, -p)
    ok = near(f, 1, 1e-12) and near(g, 1 / mu**2, 1e-9)
    # the paper's (40), n = n' = 0: b/2p^2 (E^2 + 1 + s p^2) with transfer p - s p
    ok &= near((mu**2 + 1 + p * p) / 2 / mu**2, f, 1e-12) and near((mu**2 + 1 - p * p) / 2 / mu**2, g, 1e-9)
    r = [[nu(NE, b, *z) for b in FACES] for z in ((1 / mu**2, 1), (None, None))]
    r[0][1] = nu(NE, FACES[1], 1 / low(NE, FACES[1])[1] ** 2, 1)
    for a, t in zip(r, THREAD['nu']):
        ok &= all(near(u, v, 2e-3) for u, v in zip(a, t))
    # and its (32), for motion along the lines, has the same two weights: [(E+1)^2 + s p^2]^2 / 4 (E+1)^2 p^2
    s32 = [((mu + 1) ** 2 + s * p * p) ** 2 / 4 / (mu + 1) ** 2 / mu**2 for s in (1, -1)]
    ok &= near(s32[0], f, 1e-12) and near(s32[1], g, 1e-9)
    al = []
    for b in FACES:  # along the lines only a turn back counts, 2p each time
        P, M_, K2 = low(NE, b)
        a = (K2 + 4 * P * P) / 2 / b
        al.append(8 * math.pi * AL**2 * NE / M_ / P * (1 / a - math.exp(a) * exp1(a)) / 2 / b * MC)
    p2, mu2, k22 = low(NE, FACES[1])
    return ok, (
        f'b {FACES[0]:.1f}, {FACES[1]:.1f}; p {p:.3f}, {p2:.3f}, E {mu:.3f}, {mu2:.3f}; weights forward {f:.3f}, back '
        f'{g:.4f} and {1/mu2**2:.4f} = 1/E^2; swapped (A.8): {r[0][0]:.3f}, {r[0][1]:.4f}; (40): {r[1][0]:.4f}, '
        f'{r[1][1]:.4f} c/L; along the lines {al[0]:.3f}, {al[1]:.4f}; share from back knocks '
        f'{g*J(k2+4*p*p,FACES[0])/(J(k2,FACES[0])+g*J(k2+4*p*p,FACES[0])):.3f}'
    )


def g5():
    """a gas that drifts: golden rule from slow to full pace; its own moving screening; a crystal"""
    ok, o = True, []
    for b in FACES:
        s = rub(NE, b, 1e-3)
        ok &= near(s, nu(NE, b), 2e-3)
        o.append(f'b {b:.1f}: slow {s:.4f}')
    a, m = rub(NE, BMID, VMID), [moving(NE, BMID, v) for v in (0.01, VMID)]
    s = nu(NE, BMID)
    ok &= near(a, s, 0.1) and near(m[1], s, 0.1)
    o.append(f'b {BMID:.1f}: at rest {s:.3f}, at full pace {a:.3f}, moving screening {m[0]:.3f}, {m[1]:.3f}')
    top = math.sqrt(2 * BMID) * VMID
    c = []
    for K in (THREAD['Kbig'], 2e12):
        w0 = math.sqrt(O2(K)) / MC
        u2 = 1 / (2 * MP * w0)
        c.append((rub(NE, BMID, VMID, u2, w0) / a, w0 / math.sqrt(2 * BMID), w0 * 511))
    r = [
        max(rows(NE, b, v, lat, t) for t in (0, 0.4, 0.785)) / nu(NE, b)
        for lat in ('bcc', 'fcc')
        for b, v in ((BMID, VMID), (FACES[0], 0.05))
    ]
    ok &= 0.01 < c[0][0] < 0.06 and r[0] < 1e-4 and r[1] == 0
    x = low(NE, BMID)[1]
    heat = x * a / MC * VMID**2 * MC * 511
    slide = BMID * MC / (x * a * VMID) * TU
    ok &= near(slide, 1.5e-13, 0.1)
    return ok, '; '.join(o) + (
        f'; a knock can take q v = {top:.1f} mc^2 from the drift, a proton\'s spring asks {c[0][2]:.0f} keV; share left '
        f'by a sprung crystal at full pace: {c[0][0]:.3f} at 5.56e13 N/m, {c[1][0]:.2f} at 2e12, dying out under '
        f'paces of {c[0][1]:.3f}, {c[1][1]:.4f}; by its regular part {r[0]:.0e} (bcc), {r[2]:.0e} (fcc), '
        f'{r[1]:.0e} at the face; loose nuclei: {heat:.0f} keV of heat per electron each L/c, '
        f'1 L across the wall in {slide:.2g} s'
    )


# ---- the ring wave: y = x h, e = i E_z; electrons drift, positives swing on springs
class Guide:
    """K: spring per positive (N/m) or None (held fast); M: weight in electrons' per charge; wid: share lost per L/c"""

    def __init__(s, Op=1000, K=None, M=MP, wid=0.0, cut=0.15, n=2500, m=500, beta=None):
        xs, ds, s.seg, i = [], [], [], 0
        for a, b, k in ((LI + cut, LI + 1, n), (LI + 1, RO, m), (RO, RO + 1 - cut, n)):
            q = (b - a) / k
            xs.append(a + q * (np.arange(k) + 0.5))
            ds.append(np.full(k, q))
            s.seg.append((i, i + k))
            i += k
        x = s.x = np.concatenate(xs)
        s.d = np.concatenate(ds)
        r = s.r = rest(x, Op, beta)
        s.wall = r['s'] != 0
        s.G = -X_.get('hall', 1) * r['sg'] / r['b']
        s.dG, dE = np.zeros_like(x), np.zeros_like(x)
        for a, b in (s.seg[0], s.seg[2]):
            s.dG[a:b], dE[a:b] = slope(x[a:b] * s.G[a:b], x[a:b]), slope(r['E0'][a:b], x[a:b])
        E0, B, L2 = r['E0'], r['b'], r['L2']
        s.err, s.g, s.mi = r['t'] + L2 * E0**2, -L2 * E0 * B, r['t'] - L2 * B**2
        s.ar = s.ka = s.az = 0 * x
        if K is not None:
            wp = (Op**2 * r['rn'] if beta is None else r['sg'] * r['rn'] * MC) / M * s.wall
            s.Om = B * MC / M
            s.dz = O2(K, M) - w * w - 1j * w * wid + 0 * x
            s.dr = s.dz - dE * MC / M * X_.get('lean', 1)
            det = s.dr * s.dz - (w * s.Om) ** 2
            s.az, s.ar, s.ka, s.wp = wp * s.dz / det, wp * s.dr / det, wp * w * s.Om / det * X_.get('mix', 1), wp
            s.err = s.err + s.az

    def A(s, q, sg):
        k, x, v = sg * np.sqrt(w * w + q + 0j), s.x, s.r['v']
        D, c = s.err * s.mi + s.g**2, s.G / w - s.ka
        Eh, Ee, Bh, Be = (s.mi * k / w - s.g) / D, s.mi * c / D, (s.err + s.g * k / w) / D, s.g * c / D
        a = s.G - w * s.ka  # both charges' answer to E outward
        return (
            a * Eh,
            x * (a * Ee + v * s.dG / x / (w - k * v) - w * s.r['t'] - w * s.ar),
            (w * Bh - k * Eh) / x,
            w * Be - k * Ee,
            k,
            (Eh, Ee, Bh, Be),
        )

    def parts(s, q, sg):
        a11, a12, a21, a22 = s.A(q, sg)[:4]
        m, p = (a11 + a22) / 2, (a11 - a22) / 2
        r = np.sqrt(p * p + a12 * a21 + 0j)
        r = np.where(r.real < 0, -r, r)
        z = r * s.d
        u, f = np.exp(1j * z.imag) / 2, np.exp(-2 * z.real - 1j * z.imag) / 2  # e^z and e^-z over e^(Re z)
        c, h = u + f, np.where(np.abs(z) > 1e-9, (u - f) / np.where(np.abs(z) > 1e-9, r, 1), s.d * np.exp(-z.real))
        T = (np.array([[c + p * h, a12 * h], [a21 * h, c - p * h]]) * np.exp(m * s.d)).transpose(2, 0, 1)

        def blind(i, sn):  # in the empty edge the wave dies (or, if it runs, runs out)
            l = m[i] + sn * r[i]
            u, v = np.array([a12[i], l - a11[i]]), np.array([l - a22[i], a21[i]])
            u = u if np.abs(u).max() > np.abs(v).max() else v
            return u / u[np.abs(u).argmax()]

        return T, blind, z

    def F(s, q, sg=1):
        T, blind, _ = s.parts(q, sg)
        while len(T) > 1:
            T = np.concatenate([T, np.eye(2)[None]]) if len(T) % 2 else T
            T = T[1::2] @ T[::2]
        v, u = T[0] @ blind(0, 1), blind(-1, -1)
        return v[0] * u[1] - v[1] * u[0]

    def wave(s, q, sg=1):
        """h, e, E outward, b along the lines, through the guide"""
        T, blind, z = s.parts(q, sg)
        N, mid = len(s.x), (s.seg[1][0] + s.seg[1][1]) // 2
        P, L = np.zeros((N, 2), complex), np.zeros(N)
        v, a = blind(0, 1), 0.0
        for i in range(mid):
            P[i], L[i] = v, a
            v = T[i] @ v
            c = np.abs(v).max()
            v, a = v / c, a + math.log(c) + z[i].real
        P[:mid] *= np.exp(np.clip(L[:mid] - a, -600, 0))[:, None]
        left = v
        v, a = blind(N - 1, -1), 0.0
        for i in range(N - 1, mid - 1, -1):
            v = np.linalg.solve(T[i], v)
            c = np.abs(v).max()
            v, a = v / c, a + math.log(c) - z[i].real
            P[i], L[i] = v, a
        c = left[0] / v[0]
        P[mid:] *= np.exp(np.clip(L[mid:] - a, -600, 0))[:, None] * c
        Eh, Ee, Bh, Be = s.A(q, sg)[5]
        h, e = P[:, 0] / s.x, P[:, 1]
        return h, e, Eh * h + Ee * e, Bh * h + Be * e, abs(left[1] - c * v[1]) / np.abs(left).max()


def newton(g, q, sg=1, n=50):
    q = complex(q)
    p = q * (1 + 1e-4) + 1e-6j
    fp = g.F(p, sg)
    for _ in range(n):
        fq = g.F(q, sg)
        if fq == fp or abs(q - p) < 1e-12 * max(abs(q), 1e-3):
            break
        p, q, fp = q, q - fq * (q - p) / (fq - fp), fq
    return q


loss = lambda q: 2 * np.sqrt(w * w + q + 0j).imag / LU  # power, per metre
Q0 = {1: 0.0277164, -1: 0.0496606}  # with, against the inner wall's current; positives held fast
GLOW = 2 / 3 * AL * 5110 / 938.272e6 * w  # a lone swinging proton's own light
KNOCK = lambda: nu(NE, FACES[0]) * low(NE, FACES[0])[1] / MP  # loose electrons' rubbing, handed to a proton


def follow(K, sg, wid, **kw):
    """the nodeless wave, from positives held fast down to the spring K"""
    q = Q0[sg]
    for k in np.geomspace(max(K, 3e14), K, max(2, int(6 * math.log10(max(K, 3e14) / K)) + 2)):
        q = newton(Guide(K=k, wid=wid, n=900, m=250, **kw), q, sg)
    return newton(Guide(K=K, wid=wid, **kw), q, sg)


def flow(g, f):
    h, e, Er, dB, off = f
    return np.sum((Er * np.conj(h)).real * g.x * g.d)


def g6():
    """positives held fast: the waves, and what loose nuclei take from them; the uneven gas"""
    ok, o = True, []
    for sg in (1, -1):
        g = Guide()
        q = newton(g, Q0[sg] * 1.02, sg).real
        f = g.wave(q, sg)
        h, e, Er, dB, off = f
        n_, b = NE, g.r['b']
        i = g.wall & (b > 27)
        R = np.zeros_like(b)
        R[i] = np.interp(b[i], (B := np.geomspace(27, 95, 30)), [nu(n_, z) * low(n_, z)[1] / MC for z in B])
        vr, vz = np.abs(e / b) ** 2, np.abs((Er - g.r['v'] * dB) / b) ** 2
        take = lambda A, B_: np.sum(g.r['sg'] * (A * vr + B_ * vz) * g.x * g.d) / abs(flow(g, f)) / LU
        a = take(R, R)
        c = []
        for K in (
            THREAD['Kbig'],
            2e12,
        ):  # a cold sprung crystal: friction F(v), F/v across the drift, dF/dv along it
            w0, S = math.sqrt(O2(K)) / MC, [np.zeros_like(b), np.zeros_like(b)]
            for lo, hi in ((LI + 0.4, LI + 1), (RO, RO + 0.5)):
                z = np.linspace(lo + 1e-4, hi - 1e-4, 25)
                p_ = rest(z, 1000)
                m_ = np.array([low(NE, y)[1] for y in p_['b']]) / MC
                fr = [
                    np.array(
                        [
                            u * rub(NE, y, u, 1 / (2 * MP * w0), w0, 40, 12, 40)
                            for y, u in zip(p_['b'], np.abs(p_['v']) * h_ + 1e-9)
                        ]
                    )
                    for h_ in (0.98, 1, 1.02)
                ]
                u, k = np.abs(p_['v']) + 1e-9, (g.x > lo) & (g.x < hi)
                S[0][k] = np.interp(g.x[k], z, m_ * fr[1] / u)
                S[1][k] = np.interp(g.x[k], z, m_ * (fr[2] - fr[0]) / (0.04 * u))
            c.append(take(*S))
        ok &= near(q, {1: 0.02772, -1: 0.04966}[sg], 1e-3) and off < 1e-8 and 1e4 < a < 3e4
        ok &= c[0] < 0.1 * a
        o.append(
            f'{"with" if sg > 0 else "against"}: q {q:.4f}, loose nuclei take {a:.2g} per metre, a cold crystal on '
            f'springs of 5.56e13 {c[0]:.1e}, of 2e12 {c[1]:.1e}'
        )
    for be in (0.225, 0.933):
        r = []
        for sg in (1, -1):
            g = Guide(beta=be)
            qs = np.linspace(0.004, 0.2, 40)
            F = [g.F(q, sg).real for q in qs]
            r += [newton(g, (a + b) / 2, sg).real for a, b, u, v in zip(qs, qs[1:], F, F[1:]) if u * v < 0]
        ok &= len(r) >= 2
        o.append(f'uneven gas, pace {be}: q ' + ', '.join(f'{q:.4f}' for q in r))
    return ok, '; '.join(o)


def walls(M=MP):
    """rates squared in both walls, per weight-over-charge M"""
    r = [rest(x, 1000) for x in (XI[200:], XO[:-200])]
    j = lambda f: np.concatenate(f)
    return (
        j([z['b'] for z in r]) * MC / M,
        j([slope(z['E0'], z['x']) for z in r]) * MC / M,
        1e6 / M * j([z['rn'] for z in r]),
        j([z['x'] for z in r]),
    )


def g7():
    """where a tied proton swings in step with the light, and the springs that keep that out of the walls"""
    Om, gr, wp, x = walls()
    d = O2(THREAD['K']) - w * w
    det = (d - gr * X_.get('lean', 1)) * d - (w * Om) ** 2
    c = x[1:][det[1:] * det[:-1] < 0]
    ok = len(c) == 2 and all(abs(a - b) < 1.5e-3 for a, b in zip(c, THREAD['poles']))
    top = lambda g: ((g + np.sqrt(g * g + 4 * (w * Om) ** 2)) / 2).max() + w * w
    N = lambda o2, M=MP: o2 * M * ME / TU**2
    k1, k2, k0 = N(top(gr)), N(top(gr - wp)), N(w * w)
    big = O2(THREAD['Kbig']) - w * w
    A = np.array([[big - gr, w * Om], [w * Om, 0 * gr + big]]).transpose(
        2, 0, 1
    )  # its two answers, both ways round
    chi = (wp / np.abs(np.linalg.eigvalsh(A)).min(1)).max()
    ok &= near(chi, 0.01, 0.01)
    soft = lambda M, K: min(
        ((w * w - O2(K, M) + g - p) * (w * w - O2(K, M)) - (w * O) ** 2).min() for O, g, p, _ in (walls(M),)
    )
    hold = np.abs(gr).max() * MP * ME / TU**2
    heavy = brentq(lambda M: soft(M, hold), 6e3, 6e4)
    light = [
        N(((g + np.sqrt(g**2 + 4 * (w * O) ** 2)) / 2).max() + w * w, M)
        for M in (1, 206.77)
        for O, g, p, _ in (walls(M),)
    ]
    ok &= near(k1, 6.31e11, 5e-3) and near(k2, 4.23e11, 5e-3)
    return ok, (
        f'at 6.5e10 N/m: x = {c[0]:.4f}, {c[-1]:.4f}; none in the walls above {k1:.3g}; no swallowing place above '
        f'{k2:.3g}; the edges turn light back above {k0:.3g} N/m; largest answer at 5.56e13: {chi:.4f}; a spring must '
        f'top {hold:.3g} to hold at all; on that spring none for positives over {heavy:.3g} electron weights = '
        f'{heavy*ME/1.66053907e-27:.1f} atomic units a charge; muons, positrons: {light[1]:.3g}, {light[0]:.3g}'
    )


def share(g, q, sg):
    """how much of the wave's flow runs in the gap"""
    f = g.wave(q, sg)
    a, b = g.seg[1]
    return np.sum((f[2] * np.conj(f[0])).real[a:b] * (g.x * g.d)[a:b]) / flow(g, f)


def g8():
    """stiff springs: the nodeless wave's q, and its loss per unit of width"""
    ok, o = True, [f'widths: own light {GLOW:.2g}, loose electrons {KNOCK():.2g} c/L']
    last = {1: 0, -1: 0}
    for K in (5.56e13, 1e13, 2e12, 7e11):
        for sg in (1, -1):
            q = follow(K, sg, 1e-3)
            q2 = newton(Guide(K=K, wid=2e-3), q, sg)
            ok &= near(loss(q2), 2 * loss(q), 0.02) and q.real > last[sg]
            last[sg] = q.real
            gap = share(Guide(K=K), q.real, sg)
            c = loss(q) * 1e3
            o.append(
                f'{K:.3g} {"with" if sg > 0 else "against"}: q {q.real:.4g}, loss {c*GLOW:.1e} to {c*KNOCK():.1e}/m, '
                f'{100*gap:.0f}% in the gap'
            )
            if K == 5.56e13:
                ok &= near(q.real, {1: 0.03275, -1: 0.06512}[sg], 2e-3)
    for sg in (1, -1):  # walls that turn light back everywhere hold waves under q = 0 too
        q, z = newton(Guide(K=7e11, wid=1e-3), -0.08 + 1e-5j, sg), newton(Guide(), -0.24 + 1e-7j, sg)
        ok &= -0.1 < q.real < 0 and near(z.real, {1: -0.2487, -1: -0.2301}[sg], 1e-3)
        o.append(
            f'next wave down: {z.real:.3f} held fast, {q.real:.3f} at 7e11, loss there {loss(q)*1e3:.1e}/m x width'
        )
    return ok, '; '.join(o)


def seek(
    g, sg, st=(-0.05 + 0.01j, -0.08 + 0.03j, -0.3 + 0.05j, 0.03 + 0.001j, 0.3 + 0.05j, 1 + 0.1j, 6 + 0.5j, 20 + 1j)
):
    r = []
    for q in st:
        with np.errstate(all='ignore'):
            q = newton(g, q, sg, 40)
            if np.isfinite(q) and abs(g.F(q, sg)) < 1e-5 * abs(g.F(q * 1.01, sg)) and loss(q) > -1e-3:
                r.append(q)
    return min(r, key=loss) if r else None


def g9():
    """soft springs: is any wave held?"""
    ok, o = True, []
    g = Guide(K=THREAD['K'], wid=KNOCK())
    c = g.G / w - g.ka
    ee = (g.err - c**2 / g.err).real
    at = [ee[np.abs(g.x - z).argmin()] for z in (LI + 0.99, LI + 0.3, LI + 0.17)]
    far = g.wall & np.all([np.abs(g.x - z) > 0.01 for z in THREAD['poles']], 0)
    ok &= min(ee[far]) > 1  # denser than the gap all through the walls (but at the rings): nothing turns light back
    o.append(f'6.5e10: walls as glass of {at[0]:.2f}, {at[1]:.1f}, {at[2]:.0f} (gap side to edge)')
    for sg in (1, -1):
        L = []
        for wid in (1e-3, 1e-2):
            for cut in (0.15, 0.2):
                q = seek(Guide(K=THREAD['K'], wid=wid, cut=cut, n=3000), sg)
                L.append(loss(q))
        ok &= min(L) > 1e6 and max(L) < 1.1 * min(L)
        g = Guide(K=THREAD['K'], wid=KNOCK(), n=6000)
        q = seek(g, sg)
        h, e, Er, dB, off = g.wave(q, sg)
        P = (
            w
            * (g.az.imag * abs(Er) ** 2 + g.ar.imag * abs(e) ** 2 + 2 * g.ka.imag * (Er * np.conj(e)).real)
            * g.x
            * g.d
        )
        ring = (
            sum(P[np.abs(g.x - z) < 0.03].sum() for z in THREAD['poles']) / abs(flow(g, (h, e, Er, dB, off))) / LU
        )
        ok &= ring < 0.1 * loss(q)
        o.append(
            f'{"with" if sg > 0 else "against"}: least lossy q {q:.3f}, {loss(q):.2g}/m (width and edge change it by '
            f'{100*(max(L)/min(L)-1):.0f}%), the two rings take {100*ring/loss(q):.2g}% of that'
        )
    for K in (5e11, 3e11, 1.2e11):
        r = [
            [loss(seek(Guide(K=K, wid=z, n=8000), sg, (-0.07 + 1e-4j, -0.05 + 0.01j))) for z in (3e-3, 1e-2)]
            for sg in (1, -1)
        ]
        o.append(f'{K:.2g}: ' + ', '.join(f'{a:.1e} to {b:.1e}' for a, b in r) + '/m at widths .003, .01')
        ok &= all(
            near(b / a, 10 / 3, 0.05) if K > 4.3e11 else b / a < 3 for a, b in r
        )  # swallowed with no knocks below
    return ok, '; '.join(o)


def g10():
    """heavy positives on the weakest spring that holds: a held wave again?"""
    ok, o = True, []
    for M in (1.7e4, 3e4):
        for sg in (1, -1):
            q = newton(Guide(K=3.3e10, M=M, wid=1e-3), -0.06 + 1e-5j, sg)
            q2 = newton(Guide(K=3.3e10, M=M, wid=2e-3), q, sg)
            gap = share(Guide(K=3.3e10, M=M), q.real, sg)
            ok &= -0.1 < q.real < 0 and gap > 0.95 and near(loss(q2), 2 * loss(q), 0.02)
            o.append(
                f'{M*ME/1.66053907e-27:.1f} units a charge, {"with" if sg > 0 else "against"}: q {q.real:.4f}, '
                f'{loss(q)*1e3:.1e}/m x width, {100*gap:.0f}% in the gap'
            )
    return ok, '; '.join(o)


def in_time(q, sg, K, M=MP, N=12000, cut=0.2):
    """nearest free swing to the light's, from the motion in time: fields on two interleaved grids, each positive's two
    places and two speeds, the electrons' charge; the vacuum's crossed part left out"""
    k = sg * math.sqrt(w * w + q)
    xn = np.linspace(LI + cut, RO + 1 - cut, N + 1)
    d = xn[1] - xn[0]
    xh, x, n = (xn[1:] + xn[:-1]) / 2, xn[1:-1], N - 1
    a, b = rest(xh, 1000), rest(x, 1000)
    for r in (a, b):
        r['G'], r['p'], r['eta'] = -r['sg'] / r['b'], r['sg'] * r['rn'], H1_(r['b'])
    step = lambda z: (rest(z + 1e-5, 1000)['E0'] - rest(z - 1e-5, 1000)['E0']) / 2e-5 * (rest(z, 1000)['s'] != 0)
    D_, I = lambda v: sp.diags(v), sp.identity(N)
    av = sp.diags([0.5 * np.ones(n), 0.5 * np.ones(n)], [0, -1], shape=(N, n))
    dn = sp.diags([np.ones(n) / d, -np.ones(n) / d], [0, -1], shape=(N, n))
    c, o2 = MC / M, O2(K, M)
    lean = np.where(np.abs(xh - LI - 1) < 2e-5, 0, step(xh)) * c
    Z = None
    curl = D_(1 / x) @ (-dn.T) @ D_(xh * a['eta'])
    drift = D_(b['G']) @ av.T
    rho = D_(1 / x) @ (-dn.T) @ D_(xh * a['G']) @ av
    # order: E out, b, i E_z, charge, then positives: speed out, along; place out, along
    A = [
        [Z, D_(k * a['eta'] / a['t']), D_(a['G'] / a['t']) @ av, Z, D_(a['p'] / a['t']), Z, Z, Z],
        [k * I, Z, dn, Z, Z, Z, Z, Z],
        [
            D_(1 / b['t']) @ drift,
            -D_(1 / b['t']) @ (curl + D_(b['v']) @ drift),
            Z,
            D_(b['v'] / b['t']),
            Z,
            D_(1 / b['t']) @ av.T @ D_(a['p']),
            Z,
            Z,
        ],
        [k * drift, -k * D_(b['v']) @ drift, rho, D_(k * b['v']), Z, Z, Z, Z],
        [c * I, Z, Z, Z, Z, D_(-c * a['b']), D_(lean - o2), Z],
        [Z, Z, c * av, Z, D_(-c * a['b']), Z, Z, o2 * I],
        [Z, Z, Z, Z, -I, Z, Z, Z],
        [Z, Z, Z, Z, Z, I, Z, Z],
    ]
    return spl.eigs(sp.bmat(A, format='csc'), k=1, sigma=w + 1e-7, return_eigenvectors=False)[0]


def g11():
    """the same waves from the motion in time"""
    ok, o = True, []
    for K, M, q0, sg in ((1e13, MP, 0.0613, 1), (2e12, MP, 2.125, -1), (3.3e10, 3e4, -0.0407, 1)):
        q = newton(Guide(K=K, M=M, cut=0.2), q0, sg).real
        r = in_time(q, sg, K, M)
        off = abs(r - w) * 2 * w / max(abs(q), 0.03)  # as a share of q
        ok &= off < 0.01
        o.append(
            f'{K:.2g} N/m, {M*ME/1.66053907e-27:.1f} units, q {q:.4f}: rate off by {abs(r-w):.0e}, {100*off:.2g}% of q'
        )
    return ok, '; '.join(o)


CHECKS = [
    ('G1', 'positives in an even gas', g1),
    ('G2', 'an uneven gas', g2),
    ('G3', 'pushes and grips', g3),
    ('G4', 'weights of the knocks', g4),
    ('G5', 'a drifting gas, a crystal', g5),
    ('G6', 'positives held fast', g6),
    ('G7', 'where they swing in step', g7),
    ('G8', 'stiff springs', g8),
    ('G9', 'soft springs', g9),
    ('G10', 'heavy positives', g10),
    ('G11', 'the same in time', g11),
]
MUTANTS = [
    ('gauss', -1, g1, 'the wrong sign in Gauss\'s law'),
    ('swap', 1, g4, 'the two weights swapped'),
    ('swap', 1, g5, 'the same against the golden rule'),
    ('hall', 0, g6, 'the electrons\' mixed part left out'),
    ('lean', 0, g7, 'the slope of the standing field left out'),
    ('mix', 0, g8, 'the positives\' mixed part left out'),
    ('mix', -1, g9, 'the positives turning the wrong way'),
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
        print(f'{"ok  " if ok else "FAIL"} {n:4}{what}: {s} [{time.time()-t1:.1f} s]', flush=True)
    print(f'{bad} failed, {time.time()-t:.0f} s')
    return bad


if __name__ == '__main__':
    sys.exit(1 if main() else 0)
