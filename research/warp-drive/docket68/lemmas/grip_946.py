#!/usr/bin/env python3
"""grip_946.py -- entries 8174411802 and 8174716199 checked: long bends of both walls, two ways; the tension and the
twist that close them, the slip they allow; the anchor's ring; the wave in the gap and what its walls may take; what
holds both walls; how a stretched solid's sound differs from an unstretched one's.

Page: GRIP-946.md.  Lengths L = 3.97744e-10 m, fields Bc (4.414e9 T) or Bc/mu0, costs Bc^2/mu0 L^2 per length and per
bend^2 without the factor pi (their common units).  The guide, its rooms and a wall's cost in our own form come from
grip_916.py, the vacuum's one loop from grip_906.py, the anchor from grip_910.py (beside this file or in
docket68/lemmas); new here: Newcomb's form between the two meeting places, the gap by 40 digits, a frame that turns the
least, the ring wave with one loop, a banded solid with fine steps where the walls slip, a stretched and twisted solid
in the gap, Murnaghan's solid by straight differences of its energy.
Run: python3 grip_946.py [--selftest | --mutants | --words] [names]     (numpy, scipy, mpmath; under a minute each)
"""

import importlib.util, math, os, re, sys, time
import mpmath as mp
import numpy as np
import scipy.sparse as sp
from scipy.integrate import solve_ivp
from scipy.linalg import LinAlgError, cho_solve_banded, cholesky_banded, eigh_tridiagonal
from scipy.optimize import brentq

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
LEM = HERE
X_, _M, N_ = {}, {}, {}  # mutants' switches; modules; numbers for the page


def load(name):
    if name not in _M:
        p = next(q for d in (HERE, LEM) if os.path.exists(q := os.path.join(d, name + '.py')))
        s = importlib.util.spec_from_file_location(name, p)
        _M[name] = importlib.util.module_from_spec(s)
        s.loader.exec_module(_M[name])
    return _M[name]


g = load('grip_916')
LI, A2, RO, CC, UN, LU = g.LI, g.A2, g.RO, g.CC, g.UN, g.LU
TN = math.pi * UN * LU**2 / 1e12  # common units to TN
SH, PACE = 168103.24, math.sqrt(2 * 168103.24 / 50336206.48)  # their anchor's shear; its lengthwise sound
near = lambda a, b, t: abs(a - b) <= t * abs(b)
GX, GW = np.polynomial.legendre.leggauss(96)


def page(**kw):  # numbers the page and the reply print
    N_.update(kw)


def guide(far=None):
    E = g.Guide(gap=0.0) if far is None else g.Guide(far)
    if far is None:
        E.gap = 0.0
    return E


def quad(f, a, b, n=6):
    e, t = np.linspace(a, b, n + 1), 0.0
    for p, q in zip(e, e[1:]):
        t += float(np.sum(GW * f((p + q) / 2 + (q - p) / 2 * GX))) * (q - p) / 2
    return t


# ---- long bends
def meets(E, k):
    """where the bend's pitch is the lines' own, in the inner and in the outer wall"""
    F = lambda f: lambda r: float((lambda z: k * z[1] + z[0] / r)(f(r)))
    return brentq(F(E.inner), LI + 1e-9, A2, xtol=1e-14), brentq(F(E.outer), RO, RO + 1 - 1e-9, xtol=1e-14)


def slopes(fld, k, r):
    h, Z, _ = fld(r)
    k2, F = k * k + 1 / r**2, k * Z + h / r
    return r * F * F / k2, k * k * r**3 * F * F / (1 + k * k * r * r) + 2 * k * k / (r * k2 * k2) * (
        k * k * Z * Z - h * h / r**2)


def gap_rows(E, k):
    """what each face costs when both are moved by one, with that wall's end term; to 40 digits"""
    mp.mp.dps = 40
    a, b, C, z, q = mp.mpf(A2), mp.mpf(RO), mp.mpf(CC), mp.mpf(E.gap), mp.mpf(k)
    p = abs(q)
    I, K = (lambda x: mp.besseli(1, x)), (lambda x: mp.besselk(1, x))
    dI, dK = (lambda x: mp.besseli(0, x) - I(x) / x), (lambda x: -mp.besselk(0, x) - K(x) / x)
    fa, fb = q * z + C / a**2, q * z + C / b**2
    d = p * (dI(p * a) * dK(p * b) - dI(p * b) * dK(p * a))
    s, t = (fa * dK(p * b) - fb * dK(p * a)) / d, (fb * dI(p * a) - fa * dI(p * b)) / d
    psi = lambda x: s * I(p * x) + t * K(p * x)
    end = lambda x: (q * q * x * x * z * z - C * C / x**2) / (1 + q * q * x * x)
    return end(a) - a * psi(a) * fa, b * psi(b) * fb - end(b)


gap_net = lambda E, k: sum(gap_rows(E, k))


def slipping(E, k):
    """both walls moved by one between the two meeting places, nothing outside them"""
    r1, r2 = meets(E, k)
    return quad(lambda r: slopes(E.inner, k, r)[1], r1, A2) + quad(lambda r: slopes(E.outer, k, r)[1], RO,
        r2) + float(gap_net(E, k))


def sums(E):
    """int x h^2, int x^2 h Z, and the gap's part of the second; h round the guide, Z along it"""
    a = 1 if X_.get('swap') else 0
    A = quad(lambda r: r * E.inner(r)[a] ** 2, LI, A2) + quad(lambda r: r * E.outer(r)[a] ** 2, RO, RO + 1)
    A += CC**2 * math.log(RO / A2) if not a else E.gap**2 * (RO**2 - A2**2) / 2
    G_ = CC * E.gap * (RO**2 - A2**2) / 2
    B = sum(quad(lambda r: r * r * f(r)[0] * f(r)[1], x, x + 1) for f, x in ((E.inner, LI), (E.outer, RO)))
    return A, B + G_, G_


def fourth():
    """the k^4 of the least bias by hand: 3 int r^3 (Z^2 + h^2) of the walls, C^2 (b^2 - a^2) and the gap's own law,
    psi1 = -(C/2) x ln x + a x + b/x"""
    E = guide()
    al, be = np.linalg.solve([[1, -1 / A2**2], [1, -1 / RO**2]], CC / 2 * (np.log([A2, RO]) + 1))
    gap = CC**2 * (RO**2 - A2**2) + CC * quad(lambda x: -CC / 2 * x * np.log(x) + al * x + be / x, A2, RO)
    return gap, gap + sum(3 * quad(lambda r: r**3 * (f(r)[0] ** 2 + f(r)[1] ** 2), x, x + 1)
                          for f, x in ((E.inner, LI), (E.outer, RO)))


def a1():
    """W = -k^2 int x h^2 + 2 k^3 int x^2 h Z + o(k^3), k from below"""
    ok, o = True, []
    two = X_.get('cube', 1) * X_.get('two', 2)  # sign and factor asked about
    for far in (None, 45.0, 60.0):
        E = guide(far)
        A, B, G_ = sums(E)
        r = []
        for k in (-0.005, -0.0025, -0.00125, -0.0006):
            w = slipping(E, k)
            r.append(((w + k * k * A) / (two * k**3 * B), (w + k * k * A - two * k**3 * B) / k**4))
        lim = r[-1][0] + (r[-1][0] - r[-2][0]) * 0.0006 / 0.00065  # a straight line in k, carried on to nought
        ok &= near(lim, 1, 0.01) and near(r[-1][1], r[-2][1], 0.01)
        o.append(f'bias {E.far:.2f}: ratio of what is left after the first term to the second '
                 + ', '.join(f'{z[0]:.3f}' for z in r) + f' -> {lim:.4f}; rest/k^4 {r[-1][1]:.4g}')
        if far is None:
            page(A=A, B=B, D=r[-1][1], reach=2 * B / r[-1][1])
        if far == 60.0:
            p, q = (gap_net(E, z) for z in (1e-4, -1e-4))
            odd, eve = float((p - q) / 2 / mp.mpf(1e-4) ** 3), float((p + q) / 2 / mp.mpf(1e-4) ** 2)
            ok &= near(odd, two * G_, 1e-5) and near(eve, -CC**2 * math.log(RO / A2), 2e-5)
            o.append(f'gap alone at 60, k = +-1e-4: odd part/k^3 {odd:.8g} (2 int x^2 h Z = {2*G_:.8g}), even '
                     f'part/k^2 {eve:.8g}')
    gap, D = fourth()
    k = mp.mpf('1e-4')
    num = float((gap_net(guide(), k) + k**2 * mp.mpf(CC) ** 2 * mp.log(mp.mpf(RO) / mp.mpf(A2))) / k**4)
    ok &= near(num, gap, 1e-4)
    page(D0=D)
    return ok, '; '.join(o) + f'; the gap at k^4: {num:.6g}, by hand {gap:.6g}; all of it {D:.6g}'


def fold(D, O):
    p = D[0]
    for a, o in zip(D[1:], O):
        p = a - o * o / p
    return float(p)


def least(E, k, n=400):
    """2 x 2 in the two gap faces, each wall's inside at its best, lines in core and outside free to come along;
    our own form"""
    def mesh(a, b, s):
        e = np.r_[0, np.geomspace(1e-9, 1, n)]
        return np.unique(np.r_[s - (s - a) * e, s + (b - s) * e])
    ri, ro = meets(E, k) if k < 0 else (LI, RO + 1)
    z = lambda B2: 0 * B2
    c, P, out = g.rooms(E, k, 1)
    D, O = g.block(E.inner, k, 1, z, mesh(LI, A2, ri))
    D[0] += c
    a = fold(D, O)
    D, O = g.block(E.outer, k, 1, z, mesh(RO, RO + 1, ro))
    D[-1] += out
    b = fold(D[::-1], O[::-1])
    return np.array([[a + P[0, 0], P[0, 1]], [P[0, 1], b + P[1, 1]]])


def a2():
    """the least cost, both signs; the string that would hold it"""
    ok, o = True, []
    T = 3264507067936.3 / 1e12 * X_.get('thrust', 1)
    for far, top in ((None, 1.0006), (60.0, 1.0991)):
        E = guide(far)
        A = sums(E)[0]
        ok &= near(A * TN, T, 1e-6)
        r = {k: least(E, k).sum() for k in (-0.05, -0.02, -0.0025, 0.0025, 0.05)}
        ok &= all(near(r[k], slipping(E, k), 1e-4) for k in r if k < 0) and min(r[0.0025], r[0.05]) > 0
        m = max((-least(E, k).sum() / k**2 / A, k) for k in -np.geomspace(0.0006, 0.05, 41))
        ok &= near(m[0], top, 2e-4)
        law = 2 * E.far**2 * (RO + 1) ** 2 - A
        o.append(f'bias {E.far:.2f}: push {A*TN:.5f} TN; least cost ' + ', '.join(f'{v:.4g} at {k}' for k, v in
            r.items()) + f'; string asked for, over the push: {m[0]:.4f} at most (kL = {m[1]:.4f}), {m[0]*A*TN:.4f} TN;'
            f' for k over nought +k^2 x {law:.4g}')
        page(**{('t43' if far is None else 't60'): m[0] * A * TN})
        if far is None:
            page(push=A * TN, sect=A * TN * 1e12 / 98e9, press=A * TN * 1e12 / math.pi / (RO**2 - A2**2) / LU**2)
    return ok, '; '.join(o) + f'; {N_["sect"]:.1f} m^2 at 98 GPa; over the gap\'s section {N_["press"]:.2g} Pa'


def theirs(E, k, hw):
    r1, r2 = meets(E, k)
    st, ds = lambda r, c: g.W((r - c) / 2 / hw + 0.5), lambda r, c: g.dW(np.clip((r - c) / 2 / hw + 0.5, 0, 1)) / 2 / hw

    def seg(f, a, b, s, d):
        return quad(lambda r: (lambda z: z[0] * d(r) ** 2 + z[1] * s(r) ** 2)(slopes(f, k, r)), a, b, 1)
    one, nul = (lambda r: 1 + 0 * r), (lambda r: 0 * r)
    end = lambda x, f: float(g.newcomb(type('Z', (), dict(inner=staticmethod(f))), k, 1, x)[2])
    P = g.rooms(E, k, 1)[1]
    a = seg(E.inner, r1 - hw, r1 + hw, lambda r: st(r, r1), lambda r: ds(r, r1)) + seg(E.inner, r1 + hw, A2, one, nul)
    b = seg(E.outer, r2 - hw, r2 + hw, lambda r: 1 - st(r, r2), lambda r: ds(r, r2)) + seg(E.outer, RO, r2 - hw, one,
        nul)
    return a + end(A2, E.inner) + P[0, 0], P[0, 1], b - end(RO, E.outer) + P[1, 1]


def a3():
    """their matrix; how thin the slip has to be"""
    E = guide()
    m = theirs(E, -0.05, 0.005 * X_.get('half', 1))
    tot = lambda k, h: (lambda z: z[0] + 2 * z[1] + z[2])(theirs(E, k, h))
    ok = all(near(u, v, 3e-6) for u, v in zip(m, (3463.11, -3722.76, 3685.07))) and near(tot(-0.05, 0.005), -297.34,
        2e-5)
    thin = tot(-0.05, 1e-6)
    ok &= near(thin, slipping(E, -0.05), 1e-3)
    w = {k: 2 * brentq(lambda h: tot(k, h), 1e-5, 0.09) * LU * 1e12 for k in (-0.05, -0.02, -0.01, -0.005)}
    skin = math.sqrt(1836.15) / g.OP * LU * 1e12
    ok &= max(w.values()) < skin
    page(equal=m[0] + 2 * m[1] + m[2], thin=thin, slip=w[-0.05], slip1=w[-0.01], skin=skin)
    return ok, (f'{m[0]:.2f}, {m[1]:.2f}, {m[2]:.2f}; as one {m[0]+2*m[1]+m[2]:.2f}, with no width {thin:.2f}; nothing '
                f'gained if the slip is as wide as ' + ', '.join(f'{v:.1f} pm at {k}' for k, v in w.items())
                + f'; ions go with the lines down to {skin:.0f} pm')


def a4():
    """the same law by push and twist alone: a frame that turns the least along their helix"""
    mp.mp.dps = 30
    x, q = mp.mpf('1e-6'), mp.mpf('0.7')

    def frame(z):  # the least turn that takes the axis to the tangent
        X, Y = -x * q * mp.sin(q * z), -x * q * mp.cos(q * z)
        n = mp.sqrt(1 + X * X + Y * Y)
        a, b, c = X / n, Y / n, 1 / n
        return (1 - a * a / (1 + c), -a * b / (1 + c), -a), (-a * b / (1 + c), 1 - b * b / (1 + c), -b)
    h, z = mp.mpf('1e-8'), mp.mpf('0.3')
    d1p = [(u - v) / 2 / h for u, v in zip(frame(z + h)[0], frame(z - h)[0])]
    turn = float(sum(u * v for u, v in zip(d1p, frame(z)[1])) / x**2 / q**3) * X_.get('turn', 1)
    ok, o = near(turn, 0.5, 1e-6), []
    for far in (None, 60.0):
        A, B, _ = sums(guide(far))
        F, M = math.pi * A, -2 * math.pi * B  # what cancels the push, and the twist int r h Z dS, on a cut
        left = [math.pi / 2 * -A + F / 2, math.pi / 2 * 2 * B + M * turn]  # k^2, k^3, per xi^2
        ok &= abs(left[0]) < 1e-9 * F and abs(left[1]) < 1e-5 * abs(M)
        o.append(f'bias {43.47 if far is None else far}: {F*UN*LU**2/1e12:.5f} TN, {M*UN*LU**3:.2f} N m, left at k^2, '
                 f'k^3 '
                 f'{left[0]/F:.0e}, {left[1]/M:.0e}')
        if far is None:
            ok &= near(M * UN * LU**3, -1334.41, 1e-5)
            e = A / (2 * SH * (RO**2 - A2**2))
            ok &= near(e, 0.00627, 1e-3)
            page(mom=M * UN * LU**3, strain=100 * e)
    return ok, f'd1\'.d2 = {turn:.7f} xi^2 k^3; ' + '; '.join(o) + (f'; strain if that shear fills the gap (stretch '
        f'modulus twice the shear) {N_["strain"]:.4f} in 100, {2*SH*N_["strain"]/100*UN:.2g} Pa')


def a5():
    """the slip's fourth-order term, and the least tie of the faces for long bends"""
    E, k = guide(), 1e-4
    p = [float(v) / k**2 for v in gap_rows(E, k)]
    p[0] -= quad(lambda r: r * E.inner(r)[0] ** 2, LI, A2)
    p[1] -= quad(lambda r: r * E.outer(r)[0] ** 2, RO, RO + 1)
    p = np.array(p)
    c0 = -float(g.rooms(E, -1e-6, 1)[1][0, 1])  # the gap's own hold on its width
    D, EI = fourth()[1], SH * (RO**4 - A2**4) / 2 * X_.get('bend', 1)
    left = lambda t: D + EI - p @ np.linalg.solve([[c0 + t * A2, -c0], [-c0, c0 + t * RO]], p)
    t = brentq(left, 1e-2, 1e3)
    t0 = brentq(lambda t: left(t) - EI, 1e-2, 1e3)
    ok = near(p.sum(), -sums(E)[0], 1e-5) and near(t, 1.350, 5e-4)
    page(tie0=t, tiebare=t0, stiff=EI / D)
    return ok, (f'fourth order: lines {D:.5g}, the solid\'s own bending {EI:.5g}, slip -{(D+EI-left(1.0)):.4g}/tie at '
                f'one; least tie {t:.4f} Bc^2/mu0 per L; without the solid\'s bending {t0:.1f}')


# ---- the anchor and the light
def b1():
    """the anchor's ring at 1.0015 of its weight"""
    h = load('grip_910')
    f0, q0 = X_.get('weight', 1.0015), (0.03337, 0.06573)
    run = lambda st, f=f0, **kw: h.L2(h.both(h.grid(st), q0=q0, rh=h.RH * f, **kw))
    if X_:
        a = run(4e-4)
        return near(a[0], 126.5, 0.02), f'{a}'
    c, i = run(4e-4), run(4e-4, to='ions')
    a, b, u = run(2e-4), run(1.4e-4), run(2e-4, f0 + 2e-6)
    lim = [q + (q - p) * 1.96 / 2.04 for p, q in zip(a, b)]
    per = [math.log(q / p) / 2 for p, q in zip(a, u)]  # per part in a million of weight
    T = ((132.50, 208.35), (130.71, 202.78))
    off = [[math.log(t / l) / p for t, l, p in zip(s, lim, per)] for s in T]
    ok = near(lim[0], 131.75, 0.003) and near(lim[1], 207.2, 0.003) and max(abs(v) for s in off for v in s) < 1
    ok &= all(near(p, q, 5e-5) for p, q in zip(c, i))
    page(ring1=lim[0], ring2=lim[1], per=100 * per[0])
    return ok, (f'loss {a[0]:.2f}, {a[1]:.2f} at step 2e-4, {b[0]:.2f}, {b[1]:.2f} at 1.4e-4, carried on to nought '
                f'{lim[0]:.1f}, {lim[1]:.1f}; brake against the ions in place of the room: '
                f'{i[0]/c[0]-1:+.0e}, {i[1]/c[1]-1:+.0e} of it; a millionth of weight more: '
                f'{100*per[0]:.1f}, {100*per[1]:.1f} in 100; theirs lie off ours by '
                + '; '.join(f'{s[0]:+.2f}, {s[1]:+.2f}' for s in off) + ' millionths of weight')


def b2():
    """the ring wave in the gap with one loop, and the gap's lines at 43.471"""
    G = load('grip_906')
    w, n = G.w, 20001
    x = np.linspace(A2, RO, n)
    d, m = x[1] - x[0], (x[1:] + x[:-1]) / 2

    def vac(r):
        h = CC / r
        b = G.BH_(h)
        return (h / b, G.HP_(b)) if not X_.get('plain') else (1 + 0 * r, 1 + 0 * r)
    t, hp = vac(x)
    K, W_ = 1 / (m * vac(m)[0]) / d, np.r_[0.5, np.ones(n - 2), 0.5] * d
    Q, R = W_ / (x * t), w * w * W_ / (x * hp)
    e, V = eigh_tridiagonal((R - np.r_[K, 0] - np.r_[0, K]) / Q, K / np.sqrt(Q[1:] * Q[:-1]), select='i',
        select_range=(n - 1, n - 1))
    psi = V[:, 0] / np.sqrt(Q)
    k = math.sqrt(e[0])
    al = (psi[0] ** 2 / A2 + psi[-1] ** 2 / RO) / float(np.sum(Q * k / w * psi**2))  # power, per Rs/Z0
    shape = (1 / A2 + 1 / RO) / math.log(RO / A2)
    Z0 = 376.730313668
    rs = -math.log(0.9) * LU / al * Z0 * 1e9 * X_.get('field', 1)
    E, sg = g.Guide(43.471), g.OP**2 / g.MU  # lines along the gap when the outer wall's electrons have weight and turn

    def f(r, y):
        h, _, jz = E.outer(np.array(r))
        p = -jz * h / y[0]
        for _ in range(30):
            v2 = (p / sg) ** 2 + (jz / sg) ** 2
            p = (-jz * h + X_.get('swirl', 1) * g.OP**2 / g.MU**2 * (p / sg) ** 2 / r / math.sqrt(1 - v2)) / y[0]
        return [float(p)]
    z = solve_ivp(f, (RO + 1, RO), [43.471], rtol=1e-11, atol=1e-12, method='DOP853', max_step=0.002).y[0, -1]
    ok = near(al, 0.25993678, 3e-8) and near(rs, 60.74, 1e-4) and near(z, 0.24319, 2e-5)
    page(al=al, rs=rs, shape=shape)
    return ok, (f'loss of power x L = {al:.8f} Rs/Z0 (shape 1/x, plain vacuum: {shape:.6f}); q = {k*k-w*w:.5f}; 90 in '
                f'100 over 1 m: {rs:.3f} nano-ohm; lines along the gap at 43.471: {z:.5f} Bc (without the turning '
                f'{E.gap:.5f}); inner wall\'s share {psi[0]**2/A2/(psi[0]**2/A2+psi[-1]**2/RO):.2f}')


def b3():
    """what known surfaces have, and what our own older walls would be as one"""
    Z0, al, C0, hc = 376.730313668, 0.25993678, 299792458.0, 1.23984198e-9  # keV m
    f = 5.11 / hc * C0
    over = 5110 / 3.0e-3  # twice niobium's gap, some 3 meV (recalled)
    ne, lam = 1.848e6 * 6.02214e23 * 4 / 9.0122, hc / 5.11
    dl = 2.8179403e-15 * lam**2 * ne / 2 / math.pi
    beta = 4.369 * 1.848 * 100 * (5 / 5.11) ** 3 * lam / 4 / math.pi  # beryllium, 4.369 cm^2/g at 5 keV
    be = Z0 * beta / math.sqrt(2 * dl) * X_.get('light', 1)
    eq = lambda loss: loss * LU / al * Z0
    rub = [60.74e-9 / eq(v) for v in (6290, 4430)]
    loose, cold = [eq(v) for v in (1.3e4, 2.2e4)], [eq(v) for v in (0.08, 60)]
    ok = near(f, 1.236e18, 1e-3) and near(be, 1.1e-3, 0.05) and 1e-5 < rub[0] < 3e-5
    ok &= near(cold[0], 46e-9, 0.02) and near(loose[0], 7.5e-3, 0.02)
    page(be=be * 1e3, cold1=cold[0] * 1e9, cold2=cold[1] * 1e6, loose1=loose[0] * 1e3, loose2=loose[1] * 1e3,
         beover=be / 60.74e-9, rub1=rub[0], rub2=rub[1])
    return ok, (f'light at {f:.3g} Hz, {f/1.3e9:.2g} times a cavity\'s, {over:.2g} times over niobium\'s pairs; '
                f'polished '
                f'beryllium: delta {dl:.3g}, beta {beta:.3g}, Rs {be*1e3:.2f} milli-ohm, {be/60.74e-9:.2g} times too '
                f'much; our older walls as one Rs: 60.74 nano-ohm is a rub of {rub[0]:.2g}, {rub[1]:.2g}; loose nuclei '
                f'{loose[0]*1e3:.1f}, {loose[1]*1e3:.1f} milli-ohm; a cold held crystal {cold[0]*1e9:.0f} nano-ohm, '
                f'{cold[1]*1e6:.0f} micro-ohm')


def b4():
    """walls that move: what 40 nano-ohm alone leaves, and how often a light rub still meets a ring"""
    al = 0.25993678 * 40e-9 / 376.730313668 / LU
    held, tot = math.exp(-al), -math.log(0.9130)
    trip = (RO + 1 - LI) / math.sqrt(SH / 50336206.48)
    comb = lambda G_, f: 5.2e3 * math.sinh(G_ * trip) / (math.cosh(G_ * trip) - math.cos(f))  # an echo's comb
    ok = 0.4 < comb(1e-6, math.pi) < 0.5 or bool(X_)
    a = 1e-11 * trip * X_.get('rub', 1)
    share = 2 * math.asin(min(1, math.sqrt(5.2e3 * a / 2 / 0.1))) / math.pi  # of all weights: more than 0.1 per metre
    ok &= near(held, 0.9330, 1e-4) and 1e-3 < share < 1e-2
    hb = 1.054571817e-34
    ion, swing = g.NI ** (-1 / 3) * 1e15, math.sqrt(hb / 2 / math.sqrt(5.56e13 * g.MP)) * 1e15
    page(held=100 * held, extra=tot - al, share=100 * share, space=ion, swing=swing)
    return ok, (f'40 nano-ohm on walls that stay: {al:.5f} per metre, {100*held:.2f} in 100 left after 1 m; theirs '
                f'91.30, so {tot-al:.4f} per metre is the moving walls\' and the rest; between rings a rub of 1e-6 '
                f'takes '
                f'{comb(1e-6, math.pi):.2f}, 1e-11 {comb(1e-11, math.pi):.1e} per metre, over 0.1 at {100*share:.1f} in '
                f'100 of all weights; 25.23 fm beside {ion:.0f} fm from ion to ion, {swing:.0f} fm of a proton\'s own '
                f'least swing on 5.56e13 N/m')


# ---- both walls free
def c1():
    """a spring that feels the width only; weight; the rate"""
    M = least(guide(), -0.05)
    S = np.array([[1, -1], [-1, 1 + X_.get('grip', 0)]])
    v = [float(np.ones(2) @ (M + z * S) @ np.ones(2)) for z in (0, 1e3, 1e9)]
    e = float(np.linalg.eigvalsh(M + 1e9 * S)[0])
    ok = near(v[0], v[1], 1e-9) and near(v[0], v[2], 1e-5) and e < 0
    E1 = g.Guide(gap=1e-3)
    r = [max((g.growth(E1, k, 1, walls=2, n=1201, heavy=h), k) for k in -np.linspace(0.03, 0.07, 9)) for h in (1, 29084)]
    ok &= near(r[0][0], 1.06e-3, 0.02) and r[1][0] > 0
    page(rate=r[0][0], heavy=r[1][0])
    return ok, (f'as one {v[0]:.2f} whatever the spring (0, 1e3, 1e9: {v[1]:.2f}, {v[2]:.2f}), least root {e:.1f}; rate '
                f'{r[0][0]:.3g} at kL = {r[0][1]:.3f}, with the anchor\'s weight {r[1][0]:.2g}')


def rows_of(r, d):
    h, s_ = np.stack([1 - g.T5 + 0 * r, g.T5 + 0 * r], -1), np.stack([-1 / d + 0 * r, 1 / d + 0 * r], -1)

    def row(**c):
        z = np.zeros(r.shape + (6,))
        for a, v in c.items():
            for i in (0, 1):
                z[..., 3 * i + 'uvw'.index(a[1])] += (np.zeros(r.shape) + v) * (h if a[0] == 'c' else s_)[..., i]
        return z
    return row


def strains(row, r, k):  # shift (U cos, -V sin, -W sin) of f + kz; twice each stretch squared, each shear squared
    return ((row(du=1.0), 2), (row(cu=1 / r, cv=-1 / r), 2), (row(cw=-k), 2), (row(cu=1 / r, dv=1.0, cv=-1 / r), 1),
            (row(dw=1.0, cu=k), 1), (row(cv=k, cw=1 / r), 1))


def banded(E, k, mu, n=240, ng=30):
    """lines, walls, and a solid of shear mu(r) that goes with the lines in the walls: does every bend cost?"""
    def mesh(a, b, s):
        e = np.geomspace(1e-4, 0.3, n)
        z = np.unique(np.clip(np.r_[np.linspace(a, b, 81), s, s - e, s + e], a, b))
        return z[np.r_[True, np.diff(z) > 1e-7]]
    ri, ro = meets(E, k)
    xi, xo = mesh(LI, A2, ri), mesh(RO, RO + 1, ro)
    x = np.r_[xi, np.linspace(A2, RO, ng + 1)[1:], xo[1:]]
    nw, N = len(xi) - 1, len(x)
    d = np.diff(x)[:, None]
    r = x[:-1, None] + d * g.T5
    tag = np.r_[np.ones(nw), np.zeros(ng), 2 * np.ones(len(xo) - 1)]
    row, c = rows_of(r, d), g.W5 * d * r
    dot = lambda a, b, s: np.einsum('eq,eqi,eqj->eij', s, a, b)
    K = sum(dot(q, q, s * mu(r) * c) for q, s in strains(row, r, k))
    for t, f in ((1, E.inner), (2, E.outer)):
        on = (tag == t)[:, None] * c
        Bt, Bz, jz = f(np.where((tag == t)[:, None], r, (LI if t == 1 else RO) + 0.5))
        F, al = k * Bz + Bt / r, jz / Bz
        u, e = row(cu=1.0), row(cv=Bz, cw=-Bt)
        X, Y = row(cu=jz - Bt / r, du=Bt), row(cu=-jz * Bt / Bz + Bz / r, du=Bz)
        q2, q3, Z = k * e + X, (1 / r)[..., None] * e - Y, X * Bz[..., None] - Y * Bt[..., None]
        K = K + dot(u, u, F * F * on) + dot(q2, q2, on) + dot(q3, q3, on)
        for a, b, s in ((e, u, al * F * on), (u, Z, al * on / 2)):
            K = K - dot(a, b, s) - dot(b, a, s)
    co, P, out = g.rooms(E, k, 1)
    i, j = 3 * nw, 3 * (nw + ng)
    idx = 3 * np.arange(N - 1)[:, None] + np.arange(6)
    a, b = np.repeat(idx[:, :, None], 6, 2).ravel(), np.repeat(idx[:, None, :], 6, 1).ravel()
    M = sp.coo_matrix((np.r_[K.ravel(), co, P[0, 0], P[1, 1], P[0, 1], P[0, 1], out],
        (np.r_[a, 0, i, j, i, j, 3 * N - 3], np.r_[b, 0, i, j, j, i, 3 * N - 3])), shape=(3 * N,) * 2).tocsc()
    keep = np.array([i, j])
    rest = np.setdiff1d(np.arange(3 * N), keep)
    A, B = M[rest][:, rest], M[rest][:, keep]
    s = sp.diags(1 / np.sqrt(np.abs(A.diagonal()) + 1e-300))
    A = (s @ A @ s).tocoo()
    ab, low = np.zeros((6, len(rest))), A.row >= A.col
    np.add.at(ab, (A.row[low] - A.col[low], A.col[low]), A.data[low])
    try:
        L = cholesky_banded(ab, lower=True)
    except LinAlgError:
        return False
    B = s @ B.toarray()
    return bool(np.linalg.eigvalsh(M[keep][:, keep].toarray() - B.T @ cho_solve_banded((L, True), B))[0] > 0)


def enough(f, lo, hi, it=24):
    if not f(hi):
        return float('inf')
    if f(lo):
        return 0.0
    for _ in range(it):
        z = math.sqrt(lo * hi)
        lo, hi = (lo, z) if f(z) else (z, hi)
    return hi


def filling(k, K, kind, tie, F=0.0, T=0.0, n=81):
    """a field in the gap alone, tied to both faces by a normal spring; kind: 'slopes' (all of them cost) or 'strain'
    (a solid: turning is free), stretched by a pull F and twisted by T (over pi); every piece at its best"""
    x = np.linspace(A2, RO, n)
    d = np.diff(x)[:, None]
    r = x[:-1, None] + d * g.T5
    w, row = g.W5 * d * r, rows_of(r, d)
    q, one = row(cu=1 / r, cv=-1 / r), np.ones(r.shape)
    if X_.get('kind', kind) == 'strain':
        rows = [(a, K * s * one) for a, s in strains(row, r, k)]
        S, tau = F / (RO**2 - A2**2), 2 * T / (RO**4 - A2**4)
        rows += [(row(cu=k), S * one), (row(cv=k), S * one), (row(cw=k), S * one), (q, 2 * tau * k * r * r),
                 (row(cw=1.0), 2 * tau * k * one)]
    else:
        rows = [(a, K * s * one) for a, s in ((row(du=1.0), 1), (row(dv=1.0), 1), (row(dw=1.0), 1), (q, 2),
            (row(cw=1 / r), 1), (row(cu=k), 1), (row(cv=k), 1), (row(cw=k), 1))]
    e, M = sum(np.einsum('eq,eqi,eqj->eij', w * s, a, a) for a, s in rows), np.zeros((3 * n,) * 2)
    for i in range(n - 1):
        M[3 * i : 3 * i + 6, 3 * i : 3 * i + 6] += e[i]
    M[0, 0] += tie * A2
    M[-3, -3] += tie * RO
    B = np.zeros((3 * n, 2))
    B[0, 0], B[-3, 1] = -tie * A2, -tie * RO
    return np.diag([tie * A2, tie * RO]) - B.T @ np.linalg.solve(M, B)


def c2():
    """what would hold both walls: a field or a solid in the gap, bare or stretched and twisted"""
    E, M = guide(), {}
    A, B, _ = sums(E)

    def holds(k, K, kind, tie, **kw):
        if k not in M:
            M[k] = least(E, k)
        return bool(np.linalg.eigvalsh(M[k] + filling(k, K, kind, tie, **kw))[0] > 0)
    law = A / (RO**2 - A2**2)
    a = [enough(lambda K: holds(k, K, 'slopes', 1e7), 1, 1e8) for k in (-0.05, -0.01, -0.0025)]
    b = [enough(lambda K: holds(k, K, 'strain', 1e7), 1, 1e8) for k in (-0.05, -0.01, -0.0025)]
    kc = enough(lambda k: holds(-k, SH, 'strain', 1e7), 2e-3, 0.05)
    ok = near(a[2], law, 2e-3) and near(a[0], 992, 0.01) and near(b[0], 3937, 0.01) and b[2] > 1e6 and 0.005 < kc < 0.015
    pull = dict(F=A * X_.get('pull', 1), T=-2 * B)
    c = {k: enough(lambda q: holds(k, SH, 'strain', q, **pull), 1e-3, 1e7, 40) for k in (-0.05, -0.02, -0.01, -0.005,
        -0.003)}
    top = max((enough(lambda q: holds(k, SH, 'strain', q, **pull), 1e-3, 1e7, 40), k) for k in -np.linspace(0.044,
        0.064, 6))
    ok &= holds(0.003, SH, 'strain', 1.36, **pull) and holds(0.05, SH, 'strain', 1.36, **pull)
    ok &= near(c[-0.003], 1.504, 0.01) and near(top[0], 19.7, 0.02)
    ion = top[0] * UN / LU**2 / g.NI
    page(law=a[2], tie=top[0], solid=b[0], kc=kc, nm=2 * math.pi / max(kc, 1e-9) * LU * 1e9, ion=ion, tie3=c[-0.003],
        tie1=c[-0.01])
    return ok, (f'gap alone, firm ties; all slopes cost: from {a[0]:.0f}, {a[1]:.0f}, {a[2]:.0f} Bc^2/mu0 at kL = '
                f'-0.05, '
                f'-0.01, -0.0025 (by hand push/area {law:.0f}); a bare solid: from {b[0]:.0f}, {b[1]:.3g}, {b[2]:.2g}; '
                f'one of 168103 holds nothing under |kL| = {kc:.4f}, longer than {N_["nm"]:.0f} nm; stretched and '
                f'twisted by theirs it does, with ties from ' + ', '.join(f'{v:.3g} at {k}' for k, v in c.items())
                + f'; {top[0]:.1f} at the worst ({top[1]:.3f}), {ion:.1e} N/m an ion of a wall')


def c3():
    """a solid in the walls alone, tied to the lines there; and what a crystal of nuclei has"""
    E = g.Guide(gap=1e-3)
    wall = lambda mu: lambda r: mu * np.where(r < A2, g.N5((r - LI) / 0.1), np.where(r > RO, g.N5((RO + 1 - r) / 0.1),
        0)) * X_.get('stiff', 1) + 1e-13
    t = max(enough(lambda mu: banded(E, k, wall(mu), n=480), 1e-10, 1e-2, 14) for k in (-0.05, -0.04, -0.03))
    q2, hb = 2.30707755e-28, 1.054571817e-34
    o = []
    for Z, A, name in ((1, 1, 'protons'), (6, 12, 'carbon')):
        n = g.NI / Z
        a = (3 / 4 / math.pi / n) ** (1 / 3)
        o.append((0.1194 * n * Z * Z * q2 / a / UN, a / (hb**2 / (A * g.MP * Z * Z * q2)), name))
    ev = min(g.even(E, k, 1, 2, n=201) / k**2 for k in (-0.3, -0.1, -0.05, -0.01, -0.001))  # both as one, no slip
    ok = 5e-7 < t < 2e-6 and ev > 0 and o[1][0] > 1e3 * t and o[0][1] < 10 < 1000 < o[1][1]
    page(trace=t, tracepa=t * UN, carbon=o[1][0], wigner=o[0][1])
    return ok, (f'enough from {t:.1e} Bc^2/mu0 = {t*UN:.1e} Pa, {t*UN/5.35e11:.0e} times diamond\'s; moved with no slip '
                f'both cost at least k^2 x {ev:.3g}; crystal of ' + ', '.join(f'{z[2]}: {z[0]:.1e} Bc^2/mu0, spacing '
                f'over own swing length {z[1]:.2g}' for z in o))


# ---- a stretched solid's sound
def sound(e, nu, lam, mu, l, m, n, d):
    """rho0 W^2 for a small wave along d (unstretched places) on a solid stretched by e along 3, pulled in by nu e
    across: Murnaghan's energy, second differences in the whole deformation"""
    mp.mp.dps = 40

    def U(F):
        C = F.T * F
        E = (C - mp.eye(3)) / 2
        t1, t2, t3 = (mp.fsum((E**p)[i, i] for i in range(3)) for p in (1, 2, 3))
        I2, I3 = (t1**2 - t2) / 2, (t1**3 - 3 * t1 * t2 + 2 * t3) / 6
        return lam / 2 * t1**2 + mu * t2 + (l + 2 * m) / 3 * t1**3 - 2 * m * t1 * I2 + n * I3
    F0, h = mp.diag([1 - nu * e, 1 - nu * e, 1 + e]), mp.mpf('1e-9')

    def bump(i, k, s, t):
        G = F0.copy()
        for q in range(3):
            G[i, q] += s * h * d[q]
            G[k, q] += t * h * d[q]
        return U(G)
    G = mp.matrix(3, 3)
    for i in range(3):
        for k in range(3):
            G[i, k] = (bump(i, k, 1, 1) - bump(i, k, 1, -1) - bump(i, k, -1, 1) + bump(i, k, -1, -1)) / 4 / h**2
    return mp.eigsy((G + G.T) / 2, eigvals_only=True)[2]


def d1():
    """which first correction the radial sound takes, and by which constants"""
    e, ok = mp.mpf('1e-8'), True
    c = X_.get('two_l', 2)
    # any solid, straight across the pull
    lam, mu, l, m, n = map(mp.mpf, ('1.3', '0.9', '-3.1', '-7.8', '-8.9'))
    nu = lam / 2 / (lam + mu)
    got = (sound(e, nu, lam, mu, l, m, n, (1, 0, 0)) - sound(0, nu, lam, mu, l, m, n, (1, 0, 0))) / e
    want = 2 * (l * (1 - 2 * nu) - 2 * nu * m - nu * (lam + 2 * mu))
    ok &= abs(got - want) < 1e-5
    # theirs: no first Lame constant, so no pulling in; straight across, and tilted by k_z/k
    w, H = 10.3, RO - A2
    K = w / PACE  # the sound's own wave number
    s = w / K
    tilt = (mp.sqrt(1 - mp.mpf(s) ** 2), 0, mp.mpf(s))
    f = lambda d, *q: float((sound(e, 0, 0, 1, *q, d) - sound(0, 0, 0, 1, *q, d)) / e)
    a = [f((1, 0, 0), *q) for q in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))]
    t = [f(tilt, *q) for q in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))]
    ok &= all(abs(u - v) < 1e-5 for u, v in zip(a, (0, c, 0, 0)))
    ok &= all(abs(u - v) < 1e-5 for u, v in zip(t, (6 * s * s, c + 6 * s * s, 10 * s * s, 6 * s * s)))
    E_ = N_.get('strain') or 100 * sums(guide())[0] / (2 * SH * (RO**2 - A2**2))
    E_ /= 100
    ph = K * H  # radians of sound across the gap
    third = {q: -ph / 2 * E_ * q for q in (-1.8, -0.33, -3.3)}  # q = C112/C11
    none = -ph / 2 * E_ * (3 * s * s + 2 * s * s)  # stress and shape alone, with k_z's own stretch
    step = ph * 0.00075
    page(phase=ph, third=third[-1.8], none=-none, step=step, tilt=s * s, ringw=200 * math.pi / ph,
        know=step / (ph / 2 * E_), wave=2 * math.pi / K * LU
        * 1e12, off=100 * E_ * 1.8)
    ok &= near(ph, 1064, 0.002) and third[-1.8] > 5 > 0.2 > abs(none)
    return ok, (f'any solid, across the pull: {float(got):.6f} e, law {float(want):.6f} e; first Lame constant nought, '
                f'shear one: across {a[0]:.6f}; + {a[1]:.4f} l, {a[2]-a[0]:.4f} m, {a[3]-a[0]:.4f} n; tilted by '
                f'{s*s:.5f}: {t[0]:.5f} (6 x tilt), + {t[1]-t[0]:.4f} l, {t[2]-t[0]:.5f} m (4 x tilt), '
                f'{t[3]-t[0]:.5f} n; '
                f'{ph:.0f} radians of sound across the gap, {2*math.pi/K*LU*1e12:.0f} pm long; at {100*E_:.4f} in 100 a '
                f'C112/C11 of -1.8 (-0.33 to -3.3) moves them by {third[-1.8]:.1f} ({third[-0.33]:.1f} to '
                f'{third[-3.3]:.0f}), all else by {none:.2f}; 0.15 in 100 of weight by {step:.2f}; ring to ring '
                f'{200*math.pi/ph:.2f} in 100 of weight')


CHECKS = [('A1', 'long bends', a1), ('A2', 'the string', a2), ('A3', 'their matrix', a3), ('A4', 'push and twist', a4),
          ('A5', 'the slip', a5), ('B1', 'the ring', b1), ('B2', 'the gap\'s wave', b2), ('B3', 'known surfaces', b3),
          ('B4', 'walls that move', b4), ('C1', 'width and weight', c1), ('C2', 'a filling', c2),
          ('C3', 'a trace in the walls', c3), ('D1', 'a stretched solid', d1)]
MUTANTS = [
    ('cube', -1, a1, 'the cubic term with the other sign'),
    ('two', 1, a1, 'the cubic term without its 2'),
    ('swap', 1, a1, 'lines along the guide in the first term'),
    ('thrust', 3.2689 / 3.264507, a2, 'the push with the vacuum\'s loop in a sum without it'),
    ('half', 0.98, a3, 'their step 2 in 100 thinner'),
    ('turn', -1, a4, 'a frame that turns the other way'),
    ('bend', 0, a5, 'the solid without its own bending'),
    ('weight', 1.001502, b1, 'two millionths more weight'),
    ('plain', 1, b2, 'the vacuum without its loop'),
    ('field', 2, b2, 'loss of field taken for loss of power'),
    ('swirl', 0, b2, 'electrons that turn for nothing'),
    ('light', 2, b3, 'beryllium twice as lossy'),
    ('rub', 100, b4, 'a hundred times the rub'),
    ('grip', 1e-3, c1, 'a spring that feels more than the width'),
    ('kind', 'strain', c2, 'a solid where all slopes should cost'),
    ('kind', 'slopes', c2, 'the other way round'),
    ('pull', 0.5, c2, 'half the pull'),
    ('stiff', 100, c3, 'a hundred times the stiffness'),
    ('two_l', 1, d1, 'l without its 2'),
]
# text on the page: the number behind it, how near
WORDS = [('423,647', 'A', 1e-5), ('217,692', 'B', 1e-5), ('1.906e8', 'D0', 1e-3), ('0.0023', 'reach', 0.03),
         ('3.26451', 'push', 1e-5), ('−1334.41', 'mom', 1e-5), ('0.6266', 'strain', 1e-4), ('3.2665', 't43', 1e-4),
         ('3.588', 't60', 1e-3), ('33 m²', 'sect', 0.02), ('3.3e28', 'press', 0.02), ('−297.34', 'equal', 2e-5),
         ('−445', 'thin', 1e-3), ('12.0 pm', 'slip', 0.01), ('4.6 pm', 'slip1', 0.01), ('17 pm', 'skin', 0.01),
         ('1.3496', 'tie0', 1e-4), ('28 times', 'stiff', 0.02), ('40.2', 'tiebare', 2e-3), ('131.7, 207.2', 'ring1',
             1e-3),
         ('2.4 in 100', 'per', 0.03), ('60.74', 'rs', 1e-4), ('0.25993678', 'al', 1e-7), ('0.2592', 'shape', 2e-4),
         ('1.1 mΩ', 'be', 0.05), ('46 nΩ', 'cold1', 0.02), ('35 μΩ', 'cold2', 0.02), ('7.5, 13 mΩ', 'loose1', 0.02),
         ('1.7e-5', 'rub1', 0.03), ('2.4e-5', 'rub2', 0.03), ('93.30', 'held', 1e-4), ('0.022', 'extra', 0.03),
         ('0.4 in 100', 'share', 0.1), ('178 fm', 'space', 0.01), ('13 fm', 'swing', 0.03), ('0.00106', 'rate', 0.01),
         ('9e-6', 'heavy', 0.05), ('2,107', 'law', 2e-3), ('20 at the worst', 'tie', 0.01), ('3,937', 'solid', 2e-3),
         ('0.0088', 'kc', 0.01), ('283 nm', 'nm', 0.01), ('1.1e7', 'ion', 0.03), ('3.0 at −0.01', 'tie1', 0.02),
         ('1e-6', 'trace', 0.2), ('0.0095', 'carbon', 0.02), ('3.8', 'wigner', 0.02), ('1064', 'phase', 1e-3),
         ('6.0', 'third', 0.01), ('0.11', 'none', 0.03), ('0.80', 'step', 0.01), ('0.0067', 'tilt', 0.01),
         ('0.24', 'know', 0.02), ('0.59', 'ringw', 0.01), ('20 and 14 pm', 'wave', 0.03), ('1.1 in 100', 'off', 0.03)]


def words():
    for _, _, f in CHECKS:
        f()
    find = lambda n: next(q for d in (HERE, os.path.join(HERE, '..')) if os.path.exists(q := os.path.join(d, n)))
    p = open(find('GRIP-946.md'), encoding='utf-8').read()
    flat, bad = ' '.join(p.split()), []
    for s, k, tol in WORDS:
        v = float(re.match(r'[−\d.,e-]*\d', s).group().split(', ')[0].replace('−', '-').replace(',', ''))
        if s not in flat:
            bad.append('not on the page: ' + s)
        if not near(v, N_[k], tol):
            bad.append(f'page {s}, sum {N_[k]:.6g}')
    ls = p.rstrip('\n').split('\n')
    bad += [f'line {i+1} is {len(x)} long' for i, x in enumerate(ls) if len(x) > 121 and not x.startswith('|')]
    end = p.split('**For M, in plain words.**')
    if len(ls) > 90 or len(end) != 2 or len(end[-1].split()) > 150 or 'No second reader yet.' not in p:
        bad.append(f'form: {len(ls)} lines, closing words {len(end[-1].split())}')
    for w in ('at rest', 'motionless', 'undisturbed', 'static bulk', 'quiet bulk'):
        if w in flat:
            bad.append('house word: ' + w)
    n = 0
    for x in open(find('GRIP-946.tsv'), encoding='utf-8').read().rstrip('\n').split('\n')[1:]:
        c = x.split('\t')
        n += 1
        if len(c) != 6 or ' '.join(c[3].split()) not in ' '.join(
                open(os.path.join(LEM, '..', c[1]), encoding='utf-8').read().split()):
            bad.append('quote not found: ' + c[0])
    print('\n'.join(bad) or 'words ok', f'({len(ls)} lines, {len(end[-1].split())} closing words, {len(WORDS)} numbers, '
          f'{n} quotes)')
    return len(bad)


def main():
    t, bad = time.time(), 0
    arg = sys.argv[1] if len(sys.argv) > 1 else '--selftest'
    if arg == '--words':
        return words()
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
