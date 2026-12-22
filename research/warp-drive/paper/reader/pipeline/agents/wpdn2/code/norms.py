#!/usr/bin/env python3
"""WP-DN2: eps0 = |g' - ghat|, eps1 = |D-hat(g' - ghat)| (k-hat norms: Frobenius in a ghat-orthonormal frame,
lem:tl5-xt-gauge) in a REGULAR form: no factor of the frame is singular at x = +-1, so the forms can be evaluated
in ball arithmetic on cells that reach the axis.  Derivation (report, section "Regular forms"):

ghat = h + e^{2 psi_1} dphi_1^2 + e^{2 psi_2} dphi_2^2 (warped product over the base (u, v, x)), psi_i = ghat_{i+1}/2,
h = -2 Om^2 (du dv + dv du) + G (dx - b du)^2,  G = e^{ghat_1} = tau^2/(1-x^2), tau = R e^{-(P+Q)}/2,  b = (1-x^2) s.
Null frame e3 = d_u + b d_x, e4 = d_v, fx = G^{-1/2} d_x = sigma y d_x (sigma = 1/tau, y = sqrt(1-x^2)); n3 = e3/(sqrt2
Om), n4 = e4/(sqrt2 Om) differ from e0 = (e3+e4)/(2 Om), e1 = (e4-e3)/(2 Om) by a Euclidean rotation, so the k-hat
Frobenius norm may be taken in (n3, n4, fx, f1, f2).  A = g' - ghat has no fibre-base or fibre-fibre cross terms, so
  |D-hat A|^2 = |D^h A_B|^2 + sum_i |d alpha_i|^2 + 2 sum_i |(A_B - alpha_i h)(., grad psi_i)|^2,   alpha_i = A(f_i,f_i),
  |A|^2       = |A_B|^2 + alpha_1^2 + alpha_2^2.
Components (all regular):  A(e3,e3) = e^{dg1} tau^2 y^2 ds^2,  A(e3,e4) = -2 Om^2 (e^{2 dW} - 1),  A(e3,fx) =
-y e^{dg1} tau ds,  A(fx,fx) = e^{dg1} - 1,  A(e4,.) = 0 otherwise;  alpha_1 = e^{dg2} - 1, alpha_2 = e^{dg3} - 1,
dg1 = 2 log(1 + dR/R) - 2(dP + dQ), dg2 = 2 log(1+dR/R) + 2 dP, dg3 = 2 log(1+dR/R) + 2 dQ  (log(4(1-x^2)) and
log((1+-x)/2) cancel in the differences).  The only singular factors are fx(psi_1) ~ sqrt(1-x)/sqrt(1+x) and
fx(psi_2) ~ sqrt(1+x)/sqrt(1-x); they meet only alpha_x - alpha_i = e^{dg_{i+1}}(e^{z_i} - 1) with z_1 = -2(1+x) dm,
z_2 = -2(1-x) dn (since 2P+Q = (1+x)m, P+2Q = (1-x)n), and A(e3,fx), which carries y: the products are written
below with the factors cancelled (SX_i, SY_i).
"""
import os, sys
from flint import arb, ctx
HERE = os.path.dirname(os.path.abspath(__file__))


class D1:
    """value and gradient (d_u, d_v, d_x), over arb"""
    __slots__ = ('a', 'g')

    def __init__(self, a, g=None):
        self.a = arb(a)
        self.g = [arb(0)] * 3 if g is None else [arb(t) for t in g]

    def __add__(s, o):
        if isinstance(o, D1):
            return D1(s.a + o.a, [s.g[i] + o.g[i] for i in range(3)])
        return D1(s.a + o, s.g)
    __radd__ = __add__

    def __neg__(s):
        return D1(-s.a, [-t for t in s.g])

    def __sub__(s, o):
        return s + (-o)

    def __rsub__(s, o):
        return (-s) + o

    def __mul__(s, o):
        if isinstance(o, D1):
            return D1(s.a * o.a, [s.a * o.g[i] + o.a * s.g[i] for i in range(3)])
        return D1(s.a * o, [t * o for t in s.g])
    __rmul__ = __mul__

    def inv(s):
        i = 1 / s.a
        return D1(i, [-t * i * i for t in s.g])

    def __truediv__(s, o):
        if isinstance(o, D1):
            return s * o.inv()
        return D1(s.a / o, [t / o for t in s.g])

    def __rtruediv__(s, o):
        return s.inv() * o

    def exp(s):
        e = s.a.exp()
        return D1(e, [t * e for t in s.g])

    def log(s):
        return D1(s.a.log(), [t / s.a for t in s.g])


def phi(z):
    """(e^z - 1)/z, with |phi(z) - 1| <= |z| (e - 2) < |z| for |z| <= 1"""
    if z.contains(0):
        m = abs(z)
        m = m.mid() + m.rad()
        assert m <= 1
        return 1 + arb(0, 1) * m
    return (z.exp() - 1) / z


def sqrt_nonneg(a):
    lo = a.mid() - a.rad()
    hi = a.mid() + a.rad()
    if lo < 0:
        lo = arb(0)
    return lo.sqrt().union(hi.sqrt())


def eps_sq(hat, dl, dm, dn, x, drop=None):
    """eps0^2, eps1^2 (balls) at a point or over a cell.
    hat: D1 of R, P, Q, W, s (ghat's fields; P, Q with their u-, v-, x-derivatives);
    dl: D1 of dR, dP, dQ, dW, ds (dev - hat); dm, dn: values of m' - mhat, n' - nhat; x: ball in [-1, 1].
    drop: negative controls ('sigma': drop the frame factor sigma of fx; 'y': drop y in A(e3, fx))."""
    y2 = 1 - x * x
    Y2 = D1(y2, [0, 0, -2 * x])
    y = sqrt_nonneg(y2)
    if drop == 'y':
        y = arb(1)
    Rh, Ph, Qh, Wh, sh = hat['R'], hat['P'], hat['Q'], hat['W'], hat['s']
    dR, dP, dQ, dW, ds = dl['R'], dl['P'], dl['Q'], dl['W'], dl['s']
    lr = (1 + dR / Rh).log()
    dg1 = 2 * lr - 2 * (dP + dQ)
    dg2 = 2 * lr + 2 * dP
    dg3 = 2 * lr + 2 * dQ
    E1 = dg1.exp()
    ax = E1 - 1
    a1 = dg2.exp() - 1
    a2 = dg3.exp() - 1
    tau = Rh * (-(Ph + Qh)).exp() / 2
    sig = 1 / tau.a
    if drop == 'sigma':
        sig = arb(1)
    Om2 = (2 * Wh).exp()
    O2 = Om2.a
    O = O2.sqrt()
    A33 = E1 * tau * tau * Y2 * ds * ds
    A34 = -2 * Om2 * ((2 * dW).exp() - 1)
    Y3 = E1 * tau * ds
    s0, sv, sx = sh.a, sh.g[1], sh.g[2]
    d4 = lambda F: F.g[1]
    d3 = lambda F: F.g[0] + y2 * s0 * F.g[2]
    dxf = lambda F: sig * y * F.g[2]
    a33, a34, axx = A33.a, A34.a, ax.a
    a3x = -y * Y3.a
    d4A3x = -y * Y3.g[1]
    d3A3x = -y * (Y3.g[0] + y2 * s0 * Y3.g[2] - x * s0 * Y3.a)
    dxA3x = -sig * (y2 * Y3.g[2] - x * Y3.a)
    Wv = Wh.g[1]
    e3W = Wh.g[0] + y2 * s0 * Wh.g[2]
    fxW = sig * y * Wh.g[2]
    zt = (-2 * Wh.a).exp() * tau.a * y * sv / 4
    Zp, Zm = fxW + zt, fxW - zt
    R0 = Rh.a
    Ru, Rv, Rx = Rh.g
    g1v = 2 * Rv / R0 - 2 * (Ph.g[1] + Qh.g[1])
    g1u = 2 * Ru / R0 - 2 * (Ph.g[0] + Qh.g[0])
    bx = -2 * x * s0 + y2 * sx
    kap = (g1u + y2 * s0 * (2 * Rx / R0 - 2 * (Ph.g[2] + Qh.g[2])) + 2 * x * s0) / 2 + bx
    T = [
        (d4(A33) - 4 * O2 * Zp * a3x, 3, 1),                       # T_433
        (d4(A34) - 2 * Wv * a34, 3, 2),                            # T_434
        (d4A3x - 2 * O2 * Zp * axx - Zp * a34, 2, 2),              # T_43x
        (d4(ax), 1, 1),                                            # T_4xx
        (d3(A33) - 4 * e3W * a33, 3, 1),                           # T_333
        (d3(A34) - 2 * e3W * a34 - 2 * O2 * Zm * a3x, 3, 2),       # T_334
        (d3A3x - 2 * e3W * a3x - Zm * a33, 2, 2),                  # T_33x
        (-2 * O2 * Zm * axx - Zm * a34, 2, 2),                     # T_34x
        (d3(ax) - 2 * Zm * a3x, 1, 1),                             # T_3xx
        (dxf(A33) - 2 * kap * a3x - 2 * Zm * a33, 2, 1),           # T_x33
        (dxf(A34) - (Zm + Zp) * a34 - g1v * a3x / 2, 2, 2),        # T_x34
        (dxA3x - kap * axx - Zm * a3x - g1v / (4 * O2) * a33 - kap / (2 * O2) * a34, 1, 2),   # T_x3x
        (-g1v * axx / 2 - g1v / (4 * O2) * a34, 1, 2),             # T_x4x
        (dxf(ax) - g1v / (2 * O2) * a3x, 0, 1),                    # T_xxx
    ]
    s1 = arb(0)
    for t, k, mlt in T:
        s1 += mlt * t * t / (2 * O2) ** k
    s2 = arb(0)
    for al in (a1, a2):
        s2 += (d3(al) * d3(al) + d4(al) * d4(al)) / (2 * O2) + dxf(al) * dxf(al)
    # warped part with the singular factors cancelled
    r2 = 2 * Rx / R0
    G2x = (1 + x) * (r2 + 2 * Ph.g[2]) + 1          # (1+x) d_x ghat_2
    Y2G2x = y2 * (r2 + 2 * Ph.g[2]) + (1 - x)       # (1-x^2) d_x ghat_2
    G3x = (1 - x) * (r2 + 2 * Qh.g[2]) - 1          # (1-x) d_x ghat_3
    Y2G3x = y2 * (r2 + 2 * Qh.g[2]) - (1 + x)       # (1-x^2) d_x ghat_3
    e4p = [Rv / R0 + Ph.g[1], Rv / R0 + Qh.g[1]]
    e3p = [Ru / R0 + Ph.g[0] + s0 * Y2G2x / 2, Ru / R0 + Qh.g[0] + s0 * Y2G3x / 2]
    SX = [-dg2.a.exp() * phi(-2 * (1 + x) * dm) * dm * sig * y * G2x,
          -dg3.a.exp() * phi(-2 * (1 - x) * dn) * dn * sig * y * G3x]
    SY = [-sig * Y3.a * Y2G2x / 2, -sig * Y3.a * Y2G3x / 2]
    if drop == 'cancel':      # control: the cancelled factor sqrt(1+x)/sqrt(1-x) wrongly taken as 1
        SX = [-dg2.a.exp() * phi(-2 * (1 + x) * dm) * dm * sig * (1 + x) * G2x,
              -dg3.a.exp() * phi(-2 * (1 - x) * dn) * dn * sig * (1 - x) * G3x]
    s3 = arb(0)
    r2 = arb(2).sqrt()
    for i, al in enumerate((a1.a, a2.a)):
        Cx = -e4p[i] * a3x / (2 * O2) + SX[i]
        C3 = -(e4p[i] * a33 + e3p[i] * (a34 + 2 * al * O2)) / (2 * r2 * O * O2) + SY[i] / (r2 * O)
        C4 = -e4p[i] * (a34 + 2 * al * O2) / (2 * r2 * O * O2)
        s3 += 2 * (Cx * Cx + C3 * C3 + C4 * C4)
    e0 = (a33 / (2 * O2)) * (a33 / (2 * O2)) + 2 * (a34 / (2 * O2)) * (a34 / (2 * O2)) + a3x * a3x / O2 \
        + axx * axx + a1.a * a1.a + a2.a * a2.a
    return e0, s1 + s2 + s3


def dK(hat, dl, x):
    """|K1bar(v,x) - K1(g_N)(v,x)| <= sqrt2 (|dW_v| + e^{What} sigma y |dW_x| + (y/4) e^{-What} tau
    |s_v - e^{-dW}(1 + dR/R) e^{-(dP+dQ)} (s_v + ds_v)|)  (W_x = 0 on N1; the (3/2) R_v/R terms are the data's in both)"""
    y = sqrt_nonneg(1 - x * x)
    Rh, Ph, Qh, Wh, sh = hat['R'], hat['P'], hat['Q'], hat['W'], hat['s']
    dR, dP, dQ, dW, ds = dl['R'], dl['P'], dl['Q'], dl['W'], dl['s']
    tau = Rh.a * (-(Ph.a + Qh.a)).exp() / 2
    sig = 1 / tau
    t1 = abs(dW.g[1])
    t2 = Wh.a.exp() * sig * y * abs(dW.g[2])
    t3 = y / 4 * (-Wh.a).exp() * tau * abs(sh.g[1] - (-dW.a).exp() * (1 + dR.a / Rh.a) * (-(dP.a + dQ.a)).exp()
                                         * (sh.g[1] + ds.g[1]))
    return arb(2).sqrt() * (t1 + t2 + t3)


def build_PQ(m, n, Pu, x):
    """P, Q as D1 from m, n (D1, their u-slot unused) and the u-derivatives Pu, Qu (pair): 2P+Q = (1+x)m, P+2Q = (1-x)n"""
    X = D1(x, [0, 0, 1])
    P = (2 * (1 + X) * m - (1 - X) * n) / 3
    Qq = (2 * (1 - X) * n - (1 + X) * m) / 3
    P.g[0], Qq.g[0] = Pu[0], Pu[1]
    return P, Qq


def check_vs_b6(npts=6, drop=None, seed_=1, verbose=False):
    """the regular forms against b6.point (coordinate Christoffels, WP-DN1/R-WP-DN1) at interior points with random
    hat fields and perturbations of size 1e-3; returns the largest relative difference of eps0 and eps1"""
    import random
    sys.path.insert(0, os.path.join(HERE, 'base'))
    import b6
    rnd = random.Random(seed_)
    r = lambda s: arb(rnd.uniform(-1, 1)) * s
    worst = arb(0)
    for p in range(npts):
        x = arb(rnd.uniform(-0.95, 0.95))
        F = {'R': (10 + r(0.5), [r(1), r(0.3), r(0.2)]), 'm': (r(0.02), [r(0.05), r(0.05), r(0.05)]),
             'n': (r(0.02), [r(0.05), r(0.05), r(0.05)]), 'W': (r(0.4) - 0.35, [r(0.01), r(0.01), r(0.01)]),
             's': (r(0.01), [r(0.02), r(0.02), r(0.02)])}
        Dd = {k: (r(1e-3), [r(1e-3), r(1e-3), r(1e-3)]) for k in F}
        # b6 side
        Xb = b6.D1(x, [arb(0), arb(0), arb(1)])
        def b6fields(add):
            G = {k: b6.D1(F[k][0] + (Dd[k][0] if add else 0), [F[k][1][i] + (Dd[k][1][i] if add else 0) for i in range(3)])
                 for k in F}
            P = (2 * (1 + Xb) * G['m'] - (1 - Xb) * G['n']) / 3
            Qf = (2 * (1 - Xb) * G['n'] - (1 + Xb) * G['m']) / 3
            lnR = G['R'].log()
            g1 = 2 * lnR - 2 * (P + Qf) - (4 * (1 - Xb * Xb)).log()
            g2 = 2 * lnR + ((1 + Xb) / 2).log() + 2 * P
            g3 = 2 * lnR + ((1 - Xb) / 2).log() + 2 * Qf
            return {'g1': g1, 'g2': g2, 'g3': g3, 'W': G['W'], 'b': (1 - Xb * Xb) * G['s'], 'R': G['R'].a,
                    'Rv': G['R'].g[1]}
        ref = b6.point(b6fields(True), b6fields(False), x)
        # regular side
        mk = lambda k, add: D1(F[k][0] + (Dd[k][0] if add else 0), [F[k][1][i] + (Dd[k][1][i] if add else 0) for i in range(3)])
        X = D1(x, [0, 0, 1])
        def PQ(add):
            m, n = mk('m', add), mk('n', add)
            return (2 * (1 + X) * m - (1 - X) * n) / 3, (2 * (1 - X) * n - (1 + X) * m) / 3
        Ph, Qh = PQ(False)
        Pp, Qp = PQ(True)
        hat = {'R': mk('R', False), 'P': Ph, 'Q': Qh, 'W': mk('W', False), 's': mk('s', False)}
        dl = {'R': mk('R', True) - hat['R'], 'P': Pp - Ph, 'Q': Qp - Qh, 'W': mk('W', True) - hat['W'],
              's': mk('s', True) - hat['s']}
        e0, e1 = eps_sq(hat, dl, Dd['m'][0], Dd['n'][0], x, drop=drop)
        d0 = abs(e0 - ref['eps0'] * ref['eps0']) / (ref['eps0'] * ref['eps0'])
        d1 = abs(e1 - ref['eps1'] * ref['eps1']) / (ref['eps1'] * ref['eps1'])
        if verbose:
            print('x %s eps0 %s / %s  eps1 %s / %s' % (x.str(5), e0.sqrt().str(12), ref['eps0'].str(12),
                                                        e1.sqrt().str(12), ref['eps1'].str(12)))
        for d in (d0, d1):
            u = d.mid() + d.rad()
            worst = worst if u < worst else u
    return worst


if __name__ == '__main__':
    ctx.prec = 256
    w = check_vs_b6(verbose=True)
    print('regular forms vs b6.point: worst relative difference %s' % w.str(5))
    for dr in ('sigma', 'y', 'cancel'):
        print('control drop=%s: %s' % (dr, check_vs_b6(drop=dr).str(5)))
