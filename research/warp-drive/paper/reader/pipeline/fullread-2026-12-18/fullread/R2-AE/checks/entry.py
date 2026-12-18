#!/usr/bin/env python3
"""R2-AE second reading of RR67-m1: the entry (p, q, r) = (3, 9, 27) of the second-kind table of values at the
points of G (96-tables.md:13153), recomputed from the text alone (87-ten-l5.md sec:tl5-formula, def:tl5-jets,
lem:tl5-centre, lem:tl5-jet-enclosure; 96-tables.md sec:tab-d-tables preamble).

Written without reading the referee's scripts.  Exact integers / Fractions for the printed coefficients and the
rational coordinates t, sigma; mpmath interval arithmetic (iv) at 300 bits for everything else, so that the interval
the rules give (an interval with real endpoints) is enclosed to ~1e-80.  Products use the endpoint rule (iv's a*b
takes min/max of the four endpoint products; a*a is NOT a square), sums the endpoint rule.

Usage: python3 entry.py [--kind 1|2] [--p P --q Q --r R] [--variant NAME]
"""
import sys, argparse, pickle, os
from fractions import Fraction
from mpmath import iv, mp

iv.prec = 300
mp.prec = 300

TAB = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/96-tables.md'
FIELDS = ['R', 'm', 'n', 'W', 's']
N1, N2, N3 = 24, 30, 15


def parse(kind):
    L = open(TAB, encoding='utf-8').read().split('\n')
    # first table: lines 4897..8307 (1-based), second: 8311..12358 ; find by markers
    i1 = L.index('*First table.*')
    i2 = L.index('*Second table.*')
    i3 = [k for k, s in enumerate(L) if s.startswith('#### The constants of the fields')][0]
    lo, hi = (i1 + 1, i2) if kind == 1 else (i2 + 1, i3)
    Z = {F: [None] * 25 for F in FIELDS}
    cur = None
    buf = []
    def flush():
        if cur is not None:
            F, i = cur
            assert len(buf) == 496, (F, i, len(buf))
            Z[F][i] = [[buf[j * 16 + k] for k in range(16)] for j in range(31)]
    for s in L[lo:hi]:
        s = s.strip()
        if not s:
            continue
        if ', i = ' in s and s.endswith(':'):
            flush()
            F, rest = s.split(', i = ')
            cur = (F, int(rest[:-1]))
            buf = []
            continue
        buf.extend(int(w.replace('\u2212', '-')) for w in s.split())
    flush()
    for F in FIELDS:
        assert all(Z[F][i] is not None for i in range(25)), F
    return Z


def dmap(c):
    """eq:tl5-cheb-derivative: c'_i = (2/(1+delta_i0)) sum_{i'>i, i'-i odd} i' c_i'  (exact)."""
    n = len(c)
    out = []
    for i in range(n):
        s = sum(ip * c[ip] for ip in range(i + 1, n, 2))
        out.append(s if i == 0 else 2 * s)
    return out


def dmap_axis(Z, axis):
    # Z: nested list [i][j][k]
    I, J, K = len(Z), len(Z[0]), len(Z[0][0])
    if axis == 0:
        out = [[[0] * K for _ in range(J)] for _ in range(I)]
        for j in range(J):
            for k in range(K):
                v = dmap([Z[i][j][k] for i in range(I)])
                for i in range(I):
                    out[i][j][k] = v[i]
        return out
    if axis == 1:
        out = [[[0] * K for _ in range(J)] for _ in range(I)]
        for i in range(I):
            for k in range(K):
                v = dmap([Z[i][j][k] for j in range(J)])
                for j in range(J):
                    out[i][j][k] = v[j]
        return out
    out = [[dmap(Z[i][j]) for j in range(J)] for i in range(I)]
    return out


def fq(fr):
    fr = Fraction(fr)
    return iv.mpf(fr.numerator) / fr.denominator


def lo_(I):
    return mp.make_mpf(I._mpi_[0])


def hi_(I):
    return mp.make_mpf(I._mpi_[1])


def cheb_vals_frac(t, n):
    T = [Fraction(1), Fraction(t)]
    while len(T) < n + 1:
        T.append(2 * t * T[-1] - T[-2])
    return T[:n + 1]


def cheb_vals_iv(x, n):
    T = [iv.mpf(1), x]
    while len(T) < n + 1:
        T.append(2 * x * T[-1] - T[-2])
    return T[:n + 1]


def fact(k):
    r = 1
    for i in range(2, k + 1):
        r *= i
    return r


GAMMAS = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (2, 0, 0), (1, 1, 0), (1, 0, 1), (0, 2, 0), (0, 1, 1), (0, 0, 2)]


def point(p, q, r):
    t = Fraction(2 * p - 23, 24)
    sg = Fraction(2 * q - 23, 24)
    c = iv.cos(iv.pi / 32)
    d = [(1 - c) * fq(Fraction(3, 2) ** k) for k in range(10)] + [fq(Fraction(1, 4))]
    xs = []
    for k in range(10):  # x_0..x_9: midpoints of [-1+d_k, -1+d_{k+1}]
        xs.append(-1 + (d[k] + d[k + 1]) / 2)
    for rr in range(8):
        xs.append(fq(Fraction(-3, 4) + Fraction(2 * rr + 1, 1) * Fraction(3, 32)))
    for k in range(9, -1, -1):  # x_18..x_27: midpoints of [1-d_{k+1}, 1-d_k], k = 9..0
        xs.append(1 - (d[k] + d[k + 1]) / 2)
    # increasing check
    for a, b in zip(xs, xs[1:]):
        assert hi_(a) < lo_(b)
    return t, sg, xs[r]


def enclosures(Z, t, sg, x):
    """J^F_gamma(c) for |gamma|<=2, as iv intervals; returns dict (F, gamma) -> iv."""
    Tt = cheb_vals_frac(t, N1)
    Ts = cheb_vals_frac(sg, N2)
    Tx = cheb_vals_iv(x, N3)
    eps0 = Fraction(5, 10 ** 19)
    # radii: (eps0/gamma!) prod_d sum_l (1^(g_d)_{n_d})_l |T_l(c_d)|
    def ones(n, a):
        v = [1] * (n + 1)
        for _ in range(a):
            v = dmap(v)
        return v
    # Theta sanity (lem:tl5-rounding)
    th = {(n, a): sum(ones(n, a)) for n in (24, 30, 15) for a in (0, 1, 2)}
    assert [th[(24, a)] for a in (0, 1, 2)] == [25, 4900, 586040], th
    assert [th[(30, a)] for a in (0, 1, 2)] == [31, 9455, 1754848], th
    assert [th[(15, a)] for a in (0, 1, 2)] == [16, 1240, 59024], th
    def rsum_frac(n, a, T):
        return sum(Fraction(o) * abs(Tl) for o, Tl in zip(ones(n, a), T))
    def rsum_iv(n, a, T):
        s = iv.mpf(0)
        for o, Tl in zip(ones(n, a), T):
            s += o * abs(Tl)
        return s
    J = {}
    cache = {}
    for F in FIELDS:
        for g in GAMMAS:
            Zg = Z[F]
            for ax in range(3):
                for _ in range(g[ax]):
                    Zg = dmap_axis(Zg, ax)
            # contract i (t) and j (sigma) exactly
            A = [Fraction(0)] * 16
            for i in range(25):
                for j in range(31):
                    w = Tt[i] * Ts[j]
                    row = Zg[i][j]
                    for k in range(16):
                        if row[k]:
                            A[k] += w * row[k]
            val = iv.mpf(0)
            for k in range(16):
                val += fq(A[k]) * Tx[k]
            gf = fact(g[0]) * fact(g[1]) * fact(g[2])
            Ft = val / (10 ** 18 * gf)
            rad = fq(eps0 / gf * rsum_frac(N1, g[0], Tt) * rsum_frac(N2, g[1], Ts)) * rsum_iv(N3, g[2], Tx)
            # J = [Ft - r, Ft + r]; Ft, rad are thin enclosures of exact reals; take the outer hull
            J[(F, g)] = iv.mpf([lo_(Ft - rad), hi_(Ft + rad)])
    return J


def evaluate(J, t, x, variant=None):
    """Order-0 jet (interval) evaluation of eq:tl5-chain, -derivatives, -frame-derivatives, -components in the
    order fixed in sec:tl5-formula. Returns dict ab -> interval, plus intermediates."""
    q = fq
    third = q(Fraction(1, 3))
    a_ = q(Fraction(1, 500))
    asinh = lambda z: iv.log(z + iv.sqrt(iv.mpf(z) * z + 1))
    xi_a = -asinh(1500)
    xi_b = -asinh(50)
    h = (xi_b - xi_a) / 2
    xi = xi_a + (q(t) + 1) * h
    exi = iv.exp(xi)
    emxi = iv.exp(-xi)
    cosh = (exi + emxi) / 2
    sinh = (exi - emxi) / 2
    tanh = sinh * (1 / cosh)
    phi1 = 1 / (cosh * h * a_)
    phi2 = -(phi1 * phi1) * tanh * h
    c4021 = q(Fraction(40, 21))
    D = {}
    for F in FIELDS:
        g = lambda gg: J[(F, gg)]
        F0 = g((0, 0, 0))
        Ft, Fs, Fx = g((1, 0, 0)), g((0, 1, 0)), g((0, 0, 1))
        Ftt, Fts, Ftx = 2 * g((2, 0, 0)), g((1, 1, 0)), g((1, 0, 1))
        Fss, Fsx, Fxx = 2 * g((0, 2, 0)), g((0, 1, 1)), 2 * g((0, 0, 2))
        D[F] = {
            '': F0, 'x': Fx, 'xx': Fxx,
            'u': phi1 * Ft,
            'uu': phi1 * phi1 * Ftt + phi2 * Ft,
            'uv': c4021 * phi1 * Fts,
            'ux': phi1 * Ftx,
            'v': c4021 * Fs,
            'vv': c4021 * c4021 * Fss,
            'vx': c4021 * Fsx,
        }
    R, m, n, W, s = (D[F] for F in FIELDS)
    xq = x
    one = iv.mpf(1)
    w = (one + xq) * (one - xq)
    invR = 1 / R['']
    ell = {}
    for aa in ('u', 'v', 'x'):
        ell[aa] = R[aa] * invR
    for ab, (aa, bb) in {'uu': ('u', 'u'), 'uv': ('u', 'v'), 'vv': ('v', 'v'), 'ux': ('u', 'x'),
                         'vx': ('v', 'x'), 'xx': ('x', 'x')}.items():
        ell[ab] = R[ab] * invR - ell[aa] * ell[bb]
    Sd, Pd, Qd = {}, {}, {}
    for aa in ('u', 'v', 'uu', 'uv', 'vv'):
        Sd[aa] = ((one + xq) * m[aa] + (one - xq) * n[aa]) * third
        Pd[aa] = (2 * (one + xq) * m[aa] - (one - xq) * n[aa]) * third
        Qd[aa] = (2 * (one - xq) * n[aa] - (one + xq) * m[aa]) * third
    def Sx_(mm, nn, mx, nx):
        return (mm - nn + (one + xq) * mx + (one - xq) * nx) * third
    def Px_(mm, nn, mx, nx):
        return (2 * mm + nn + 2 * (one + xq) * mx - (one - xq) * nx) * third
    def Qx_(mm, nn, mx, nx):
        return (-2 * nn - mm + 2 * (one - xq) * nx - (one + xq) * mx) * third
    Sd['x'] = Sx_(m[''], n[''], m['x'], n['x'])
    Pd['x'] = Px_(m[''], n[''], m['x'], n['x'])
    Qd['x'] = Qx_(m[''], n[''], m['x'], n['x'])
    Sd['xx'] = (2 * m['x'] - 2 * n['x'] + (one + xq) * m['xx'] + (one - xq) * n['xx']) * third
    Pd['xx'] = (4 * m['x'] + 2 * n['x'] + 2 * (one + xq) * m['xx'] - (one - xq) * n['xx']) * third
    Qd['xx'] = (-4 * n['x'] - 2 * m['x'] + 2 * (one - xq) * n['xx'] - (one + xq) * m['xx']) * third
    for aa in ('u', 'v'):
        Sd[aa + 'x'] = Sx_(m[aa], n[aa], m[aa + 'x'], n[aa + 'x'])
        Pd[aa + 'x'] = Px_(m[aa], n[aa], m[aa + 'x'], n[aa + 'x'])
        Qd[aa + 'x'] = Qx_(m[aa], n[aa], m[aa + 'x'], n[aa + 'x'])
    zeta, A, B = {}, {}, {}
    for aa in ('u', 'v', 'uu', 'uv', 'vv', 'ux', 'vx'):
        zeta[aa] = ell[aa] - Sd[aa]
        A[aa] = ell[aa] + Pd[aa]
        B[aa] = ell[aa] + Qd[aa]
    invw = 1 / w
    inv1p = 1 / (one + xq)
    inv1m = 1 / (one - xq)
    zeta['x'] = ell['x'] - Sd['x'] + xq * invw
    A['x'] = ell['x'] + Pd['x'] + inv1p / 2
    B['x'] = ell['x'] + Qd['x'] - inv1m / 2
    zeta['xx'] = ell['xx'] - Sd['xx'] + (one + xq * xq) * invw * invw
    A['xx'] = ell['xx'] + Pd['xx'] - inv1p * inv1p / 2
    B['xx'] = ell['xx'] + Qd['xx'] - inv1m * inv1m / 2
    b = {'': w * s['']}
    for aa in ('u', 'v', 'uv', 'vv'):
        b[aa] = w * s[aa]
    b['x'] = w * s['x'] - 2 * xq * s['']
    for aa in ('u', 'v'):
        b[aa + 'x'] = w * s[aa + 'x'] - 2 * xq * s[aa]
    b['xx'] = w * s['xx'] - 4 * xq * s['x'] - 2 * s['']
    S0 = ((one + xq) * m[''] + (one - xq) * n['']) * third
    mu = 2 * iv.sqrt(w) * iv.exp(S0) * invR
    O2 = iv.exp(2 * W[''])
    invO2 = 1 / O2
    th = (1 / mu) * invO2 / 4
    rho = (R[''] * R['']) * (R[''] * R['']) / iv.sqrt(72)
    bb = b['']
    # scalars
    om = W['v']
    omb = W['u'] + bb * W['x']
    k = zeta['v']
    Yz = zeta['u'] + bb * zeta['x']
    kb = zeta['u'] + bb * zeta['x'] + b['x']
    eta = mu * W['x']
    tau = th * b['v']
    # frame derivatives
    Lk = zeta['vv']
    Yk = zeta['uv'] + bb * zeta['vx']
    Lkb = zeta['uv'] + b['v'] * zeta['x'] + bb * zeta['vx'] + b['vx']
    Lomb = W['uv'] + b['v'] * W['x'] + bb * W['vx']
    Ykb = zeta['uu'] + b['u'] * zeta['x'] + bb * zeta['ux'] + b['ux'] + bb * (zeta['ux'] + b['x'] * zeta['x']
                                                                             + bb * zeta['xx'] + b['xx'])
    Leta = mu * (W['vx'] - zeta['v'] * W['x'])
    Yeta = mu * (W['ux'] + bb * W['xx'] - Yz * W['x'])
    Eeta = mu * mu * (W['xx'] - zeta['x'] * W['x'])
    Ltau = tau * (zeta['v'] - 2 * om) + th * b['vv']
    Ytau = tau * (Yz - 2 * omb) + th * (b['uv'] + bb * b['vx'])
    Etau = mu * (tau * (zeta['x'] - 2 * W['x']) + th * b['vx'])
    # Ric[g3]
    if variant == 'squares-as-ranges':
        sq = lambda z: z ** 2
    else:
        sq = lambda z: z * z
    Ric = {
        'LL': -Lk + 2 * om * k - sq(k),
        'YY': -Ykb + 2 * omb * kb - sq(kb),
        'LE': -Leta + Ltau + 2 * k * tau,
        'YE': -Yeta - Ytau - 2 * kb * tau,
        'LY': -Lkb - 2 * Lomb - k * kb + O2 * (2 * Eeta + 2 * Etau + 4 * sq(eta) + 8 * eta * tau - 4 * sq(tau)),
        'EE': -2 * Eeta - 2 * sq(eta) - 2 * sq(tau) + (Lkb + Yk + 2 * k * kb) * invO2 / 2,
    }
    M = {'LL': [], 'YY': [], 'LY': [], 'EE': [], 'LE': [], 'YE': []}
    psis = {}
    for psi in (A, B):
        pL = psi['v']
        pY = psi['u'] + bb * psi['x']
        pE = mu * psi['x']
        LpL = psi['vv']
        LpY = psi['uv'] + b['v'] * psi['x'] + bb * psi['vx']
        YpY = psi['uu'] + b['u'] * psi['x'] + bb * psi['ux'] + bb * (psi['ux'] + b['x'] * psi['x'] + bb * psi['xx'])
        LpE = mu * (psi['vx'] - zeta['v'] * psi['x'])
        YpE = mu * (psi['ux'] + bb * psi['xx'] - Yz * psi['x'])
        EpE = mu * mu * (psi['xx'] - zeta['x'] * psi['x'])
        hLY = LpY - 2 * O2 * (eta + tau) * pE
        hEE = EpE - (kb * pL + k * pY) * invO2 / 2
        box = -hLY * invO2 + hEE
        M['LL'].append(LpL - 2 * om * pL + pL * pL)
        M['YY'].append(YpY - 2 * omb * pY + pY * pY)
        M['LY'].append(hLY + pL * pY)
        M['EE'].append(hEE + pE * pE)
        M['LE'].append(LpE - (eta + tau) * pL + pL * pE)
        M['YE'].append(YpE - (eta - tau) * pY + pY * pE)
        psis[len(psis)] = dict(pL=pL, pY=pY, pE=pE, box=box)
    N = {key: Ric[key] - M[key][0] - M[key][1] for key in Ric}
    if variant == 'collected':
        # orientation only, NOT the text's order: the 1/(2 Omega^2) terms of N(E,E) collected into one product
        pa, pb = psis[0], psis[1]
        EpEA = mu * mu * (A['xx'] - zeta['x'] * A['x']); EpEB = mu * mu * (B['xx'] - zeta['x'] * B['x'])
        coll = Lkb + Yk + 2 * k * kb + kb * (pa['pL'] + pb['pL']) + k * (pa['pY'] + pb['pY'])
        N['EE'] = (-2 * Eeta - 2 * sq(eta) - 2 * sq(tau) + coll * invO2 / 2
                   - EpEA - pa['pE'] * pa['pE'] - EpEB - pb['pE'] * pb['pE'])
    def dprod(P1, P2):
        return -(P1['pL'] * P2['pY'] + P1['pY'] * P2['pL']) * invO2 / 2 + P1['pE'] * P2['pE']
    pA, pB = psis[0], psis[1]
    f = {
        'll': N['LL'] * rho,
        'ln': N['LY'] * invO2 / 2 * rho,
        'nn': N['YY'] * invO2 * invO2 / 4 * rho,
        'lx': N['LE'] * rho,
        'nx': N['YE'] * invO2 / 2 * rho,
        'xx': N['EE'] * rho,
        '11': -(pA['box'] + dprod(pA, pA) + dprod(pA, pB)) * rho,
        '22': -(pB['box'] + dprod(pB, pB) + dprod(pA, pB)) * rho,
    }
    extra = dict(R0=R[''], Ric=Ric, N=N, M=M, rho=rho)
    return f, extra


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--kind', type=int, default=2)
    ap.add_argument('--p', type=int, default=3)
    ap.add_argument('--q', type=int, default=9)
    ap.add_argument('--r', type=int, default=27)
    ap.add_argument('--variant', default=None)
    a = ap.parse_args()
    cache = '/tmp/claude-0/s/973586964190/scratchpad/fullread/R2-AE/work/Z%d.pkl' % a.kind
    if os.path.exists(cache):
        Z = pickle.load(open(cache, 'rb'))
    else:
        Z = parse(a.kind)
        pickle.dump(Z, open(cache, 'wb'))
    u = 1e-5 if a.kind == 1 else 1e-7
    t, sg, x = point(a.p, a.q, a.r)
    J = enclosures(Z, t, sg, x)
    xe = x
    if a.variant and a.variant.startswith('xfloat'):
        # replicate a float64 enclosure of x widened by k ulps each side (k from the variant name, default 2)
        import numpy as np
        kk = int(a.variant[6:] or 2)
        xf = float(mp.mpf(lo_(x)))
        lo, hi = np.float64(xf), np.float64(xf)
        for _ in range(kk):
            lo = np.nextafter(lo, -np.inf); hi = np.nextafter(hi, np.inf)
        xe = iv.mpf([mp.mpf(float(lo)), mp.mpf(float(hi))])
        print('x enclosure width %s' % mp.nstr(hi_(xe) - lo_(xe), 5))
    if a.variant and a.variant.startswith('xhw'):
        # x enclosed by [x - h, x + h] about the exact x, h given in the variant name (e.g. xhw1.7e-16)
        hh = mp.mpf(a.variant[3:])
        xe = iv.mpf([lo_(x) - hh, hi_(x) + hh])
        print('x enclosure half-width %s' % mp.nstr(hh, 5))
    f, extra = evaluate(J, t, xe, a.variant)
    print('kind %d point (p,q,r)=(%d,%d,%d): t=%s sigma=%s x=%s' % (a.kind, a.p, a.q, a.r, t, sg, mp.nstr(lo_(x), 15)))
    print('J^R_0 lower end = %s' % mp.nstr(lo_(extra['R0']), 10))
    worst = 0
    for ab, I in f.items():
        lo, hi = lo_(I), hi_(I)
        mx = max(abs(lo), abs(hi))
        worst = max(worst, mx / u)
        print('  f_%s in [%s, %s]  width %s  max|I|/u = %s' % (ab, mp.nstr(lo, 12), mp.nstr(hi, 12),
                                                              mp.nstr(hi - lo, 6), mp.nstr(mx / u, 12)))
    import math
    print('max over ab of max|I|/u = %s ; smallest integer v = %d' % (mp.nstr(worst, 12), int(mp.ceil(worst))))


if __name__ == '__main__':
    main()
