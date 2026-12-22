#!/usr/bin/env python3
"""E2 (scoping, floating point): the five-dimensional vector-field energy constant for the wave operator of an explicit
metric of the class, on the chart Pi of sec:tl5-objects, up to the axes.

For T^2-invariant psi(u, v, x) and a multiplier X = A L + B Lb (L = d_v, Lb = d_u + beta d_x, beta = (1 - x^2) s),
J = T(X, .), T the energy-momentum tensor of box_g psi = 0.  Stokes on [u0, u] x [v0, v] x S^3 (no boundary at the axes,
J^x = 0 there) gives
    F_out(u) + F_in(v) = data - int div J sqrt|g|,    F_out = int T(X, L) R^3/4 dv dx,  F_in = int T(X, Lb) R^3/4 du dx,
    T(X, L) = A psi_v^2 + B e^{2W} psi_x^2/G_x,   T(X, Lb) = B psi_Lb^2 + A e^{2W} psi_x^2/G_x,  sqrt|g| = 2 e^{2W} R^3/4.
Pointwise, 2 e^{2W} |div J| <= alpha T(X, L) + r alpha T(X, Lb), with alpha the spectral radius of N^{-1/2} Q N^{-1/2},
Q = 2 e^{2W} (1/2) pi_{mu nu} T^{mu nu} as a quadratic form in (psi_Lb, psi_v, psi_x), N = M_L + r M_Lb.  Then
a_o(u) = sup_{v,x} alpha, a_i(v) = sup_{u,x} r alpha and F^2 = exp(2 int a_o du + 2 int a_i dv) (linest5.py E7).
The quadratic form is signed: it vanishes identically when X is a Killing field.

  C0 control: on the seed (exact Tangherlini in the gauge), X = d_v + (f(-u)/2) d_u is Killing: rates ~ rounding.
  C1 control: on the seed, X = d_v + d_u is not Killing: rates O(1).
  P1: on the Richardson approximant of the second kind (data/rcert5_C3R.npz), X1 = d_v + Lb and X2 = d_v + (f(-u)/2) Lb,
      bands |x| <= 1/2, 0.8, 0.95, 1 (the axes included).
"""
import sys
import numpy as np
from numpy.polynomial import chebyshev as Ch

NPZ = '/home/user/Claude-Method-Works/research/warp-drive/docket68/n1star/data/rcert5_C3R.npz'
a_ch = 1.0 / 500
xi_a, xi_b = -np.arcsinh(1500.0), -np.arcsinh(50.0)
h_xi = (xi_b - xi_a) / 2


def chart(t, sig):
    xi = xi_a + (t + 1) * h_xi
    u = -1 + a_ch * np.sinh(xi)
    v = (21 * sig + 43) / 40
    phi1 = 1.0 / (a_ch * h_xi * np.cosh(xi))          # dt/du
    return u, v, phi1


def eval_fields(C, t, sig, x):
    """F, F_t, F_sigma, F_x on the tensor grid (t, sig, x) for a Chebyshev tensor C[i, j, k]"""
    def along(Cc, ax, pts, der):
        Cd = Ch.chebder(Cc, m=der, axis=ax) if der else Cc
        # evaluate along axis ax: move ax to front
        Cm = np.moveaxis(Cd, ax, 0)
        V = Ch.chebvander(pts, Cm.shape[0] - 1)       # (npts, deg+1)
        out = np.tensordot(V, Cm, axes=(1, 0))
        return np.moveaxis(out, 0, ax)
    res = {}
    for name, d in (('f', (0, 0, 0)), ('t', (1, 0, 0)), ('s', (0, 1, 0)), ('x', (0, 0, 1))):
        A = C
        A = along(A, 0, t, d[0])
        A = along(A, 1, sig, d[1])
        A = along(A, 2, x, d[2])
        res[name] = A
    return res


def metric_and_derivs(R, m, n, W, s, Rd, md, nd, Wd, sd, X):
    """returns dict of 3x3 orbit-block metric g_ab (a, b in u, v, x), its derivatives dg[c][a][b] (c in u, v, x),
    and log(g11 g22) with its derivatives.  Rd etc are tuples (d_u, d_v, d_x)."""
    P = (2 * (1 + X) * m - (1 - X) * n) / 3
    Q = (2 * (1 - X) * n - (1 + X) * m) / 3
    Pd = [(2 * (1 + X) * md[c] - (1 - X) * nd[c]) / 3 for c in range(3)]
    Qd = [(2 * (1 - X) * nd[c] - (1 + X) * md[c]) / 3 for c in range(3)]
    Pd[2] = Pd[2] + (2 * m + n) / 3
    Qd[2] = Qd[2] + (-2 * n - m) / 3
    w = 1 - X ** 2
    beta = w * s
    betad = [w * sd[0], w * sd[1], w * sd[2] - 2 * X * s]
    S_ = P + Q
    Sd = [Pd[c] + Qd[c] for c in range(3)]
    Gx = R ** 2 * np.exp(-2 * S_) / (4 * w)
    Gxd = [Gx * (2 * Rd[c] / R - 2 * Sd[c]) for c in range(3)]
    Gxd[2] = Gxd[2] + Gx * (2 * X / w)
    E2W = np.exp(2 * W)
    E2Wd = [2 * E2W * Wd[c] for c in range(3)]
    shape = R.shape
    g = np.zeros((3, 3) + shape)
    dg = np.zeros((3, 3, 3) + shape)      # dg[c, a, b] = d_c g_ab
    # g = -4 e^{2W} du dv + Gx (dx - beta du)^2:  g_uu = Gx beta^2, g_uv = -2 e^{2W}, g_ux = -Gx beta, g_xx = Gx
    g[0, 0] = Gx * beta ** 2
    g[0, 1] = g[1, 0] = -2 * E2W
    g[0, 2] = g[2, 0] = -Gx * beta
    g[2, 2] = Gx
    for c in range(3):
        dg[c, 0, 0] = Gxd[c] * beta ** 2 + 2 * Gx * beta * betad[c]
        dg[c, 0, 1] = dg[c, 1, 0] = -2 * E2Wd[c]
        dg[c, 0, 2] = dg[c, 2, 0] = -(Gxd[c] * beta + Gx * betad[c])
        dg[c, 2, 2] = Gxd[c]
    # g11 g22 = R^4 (1 - x^2) e^{2(P+Q)}/4 ; log derivative
    lgd = [4 * Rd[c] / R + 2 * Sd[c] for c in range(3)]
    lgd[2] = lgd[2] - 2 * X / w
    return g, dg, lgd, E2W, Gx, beta, betad


def rates(g, dg, lgd, E2W, Gx, beta, betad, Acoef, Bcoef, Bcoef_u, rlist):
    """alpha(r) for each r in rlist on the grid; X = A d_v + B (d_u + beta d_x), A const, B = B(u)"""
    shape = g.shape[2:]
    Xu = Bcoef * np.ones(shape)
    Xv = Acoef * np.ones(shape)
    Xx = Bcoef * beta
    Xvec = [Xu, Xv, Xx]
    # dX[c][rho] = d_c X^rho
    dX = [[np.zeros(shape) for _ in range(3)] for _ in range(3)]
    dX[0][0] = Bcoef_u * np.ones(shape)
    for c in range(3):
        dX[c][2] = Bcoef * betad[c]
    dX[0][2] = dX[0][2] + Bcoef_u * beta
    # pi_ab = X^c d_c g_ab + g_cb d_a X^c + g_ac d_b X^c  (a, b in u, v, x)
    pi = np.zeros((3, 3) + shape)
    for a in range(3):
        for b in range(3):
            acc = sum(Xvec[c] * dg[c, a, b] for c in range(3))
            acc = acc + sum(g[c, b] * dX[a][c] for c in range(3)) + sum(g[a, c] * dX[b][c] for c in range(3))
            pi[a, b] = acc
    # inverse of the 3x3 block
    gm = np.moveaxis(g, (0, 1), (-2, -1))
    gi = np.linalg.inv(gm)
    pim = np.moveaxis(pi, (0, 1), (-2, -1))
    piup = gi @ pim @ gi
    # full trace: block trace + phi part X(log g11 g22)
    trpi = np.einsum('...ab,...ab->...', gi, pim) + sum(Xvec[c] * lgd[c] for c in range(3))
    K = 0.5 * (piup - 0.5 * gi * trpi[..., None, None])       # div J = psi_a K^{ab} psi_b (coordinate gradient)
    # to the basis (psi_Lb, psi_v, psi_x): psi_u = psi_Lb - beta psi_x
    Smat = np.zeros(shape + (3, 3))
    Smat[..., 0, 0] = 1; Smat[..., 1, 1] = 1; Smat[..., 2, 2] = 1; Smat[..., 0, 2] = -beta
    Kp = np.swapaxes(Smat, -1, -2) @ K @ Smat
    Qf = 2 * E2W[..., None, None] * Kp
    ex = E2W / Gx
    out = {}
    for r in rlist:
        Nd = np.stack([r * Bcoef * np.ones(shape), Acoef * np.ones(shape), (Bcoef + r * Acoef) * ex], axis=-1)
        sq = 1.0 / np.sqrt(Nd)
        M = sq[..., :, None] * Qf * sq[..., None, :]
        ev = np.linalg.eigvalsh(0.5 * (M + np.swapaxes(M, -1, -2)))
        out[r] = np.max(np.abs(ev), axis=-1)
    return out


def gronwall(alpha_r, r, u, v, band):
    """a_o(u) = sup over (v, x in band) alpha, a_i(v) = sup over (u, x in band) r alpha; exponent log10 F^2"""
    al = np.where(band[None, None, :], alpha_r, 0.0)
    a_o = al.max(axis=(1, 2))
    a_i = (r * al).max(axis=(0, 2))
    iu = np.argsort(u)
    Iu = np.trapezoid(a_o[iu], u[iu])
    Iv = np.trapezoid(a_i, v)
    return (2 * Iu + 2 * Iv) / np.log(10), Iu, Iv, a_o, a_i


def seed_fields(u, v):
    """exact seed in the gauge: R, W and derivatives on the (u, v) grid (u < -1)"""
    from mpmath import mp, mpf, exp
    mp.dps = 20
    U, V = np.meshgrid(u, v, indexing='ij')
    R = np.zeros_like(U)
    for i in range(U.shape[0]):
        for j in range(U.shape[1]):
            uu, vv = U[i, j], V[i, j]
            rhs = np.exp(vv - 2 * uu) * (uu + 1) / (uu - 1)
            lo, hi = 1e-12, 60.0
            for _ in range(120):
                mid = 0.5 * (lo + hi)
                if np.exp(2 * mid) * (mid - 1) / (mid + 1) > rhs:
                    hi = mid
                else:
                    lo = mid
            R[i, j] = 0.5 * (lo + hi)
    E2W = (R + 1) ** 2 * U ** 2 * np.exp(V - 2 * U - 2 * R) / (2 * R ** 2 * (U - 1) ** 2)
    W = 0.5 * np.log(E2W)
    Rv = (1 - 1 / R ** 2) / 2
    Ru = -2 * E2W
    Wv = 0.5 * (2 * Rv / (R + 1) + 1 - 2 * Rv - 2 * Rv / R)
    Wu = 0.5 * (2 * Ru / (R + 1) + 2 / U - 2 - 2 * Ru - 2 * Ru / R - 2 / (U - 1))
    return R, W, (Ru, Rv), (Wu, Wv)


def main():
    nt, ns, nx = int(sys.argv[1]) if len(sys.argv) > 1 else 81, 49, 49
    t = np.cos(np.pi * np.arange(nt) / (nt - 1))[::-1]
    sig = np.cos(np.pi * np.arange(ns) / (ns - 1))[::-1]
    x = np.cos(np.pi * (np.arange(nx) + 0.5) / nx)[::-1]          # Chebyshev-Gauss: interior, up to 0.9995
    xs = np.concatenate(([-0.999999], x, [0.999999]))               # the axes themselves, to 1e-6
    u, v, phi1 = chart(t, sig[:1] * 0)                               # u(t)
    _, v, _ = chart(t[:1] * 0, sig)
    u = -1 + a_ch * np.sinh(xi_a + (t + 1) * h_xi)
    phi1 = 1.0 / (a_ch * h_xi * np.cosh(xi_a + (t + 1) * h_xi))
    print('Pi: u in [%.3f, %.3f], v in [%.3f, %.3f]; grid %d x %d x %d (x to the axes at 1e-6)'
          % (u.min(), u.max(), v.min(), v.max(), nt, ns, len(xs)))
    rlist = [0.05, 0.1, 0.2, 0.35, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0, 5.0, 8.0]
    X3 = xs[None, None, :]
    U3 = u[:, None, None] * np.ones((1, ns, len(xs)))
    fu = 1 - 1 / u ** 2
    bands = {'|x|<=1/2': np.abs(xs) <= 0.5, '|x|<=0.8': np.abs(xs) <= 0.8, '|x|<=0.95': np.abs(xs) <= 0.95,
             'all x (axes incl.)': np.ones_like(xs, dtype=bool)}

    def report(tag, g, dg, lgd, E2W, Gx, beta, betad, A, Bfun, Bfun_u):
        Bc = Bfun[:, None, None] * np.ones((1, ns, len(xs)))
        Bcu = Bfun_u[:, None, None] * np.ones((1, ns, len(xs)))
        al = rates(g, dg, lgd, E2W, Gx, beta, betad, A, Bc, Bcu, rlist)
        for bname, band in bands.items():
            best = None
            for r in rlist:
                e, Iu, Iv, a_o, a_i = gronwall(al[r], r, u, v, band)
                if best is None or e < best[0]:
                    best = (e, r, Iu, Iv, a_o.max(), a_i.max())
            print('   %-28s %-20s log10 F^2 = %8.3f  (r = %.2f; int a_o du = %.3f, int a_i dv = %.3f; '
                  'max a_o = %.3g, max a_i = %.3g)' % (tag, bname, best[0], best[1], best[2], best[3], best[4], best[5]))
        return al

    # ---- controls on the seed
    R, W, Rd2, Wd2 = seed_fields(u, v)
    R3 = R[:, :, None] * np.ones((1, 1, len(xs)))
    W3 = W[:, :, None] * np.ones((1, 1, len(xs)))
    Z = np.zeros_like(R3)
    Rd = (Rd2[0][:, :, None] + Z, Rd2[1][:, :, None] + Z, Z)
    Wd = (Wd2[0][:, :, None] + Z, Wd2[1][:, :, None] + Z, Z)
    zz = (Z, Z, Z)
    g, dg, lgd, E2W, Gx, beta, betad = metric_and_derivs(R3, Z, Z, W3, Z, Rd, zz, zz, Wd, zz, X3)
    print('C0/C1: the seed (exact), on the same (u, v) nodes:')
    report('seed, X = d_v + (f/2) d_u', g, dg, lgd, E2W, Gx, beta, betad, 1.0, fu / 2, (1 / u ** 3) * np.ones_like(u))
    report('seed, X = d_v + d_u', g, dg, lgd, E2W, Gx, beta, betad, 1.0, np.ones_like(u), np.zeros_like(u))

    # ---- the approximant
    Zc = np.load(NPZ)
    F = {k: eval_fields(Zc[k], t, sig, xs) for k in ('R', 'm', 'n', 'W', 's')}
    P1 = phi1[:, None, None]
    def d(k):
        return (P1 * F[k]['t'], (40.0 / 21) * F[k]['s'], F[k]['x'])
    g, dg, lgd, E2W, Gx, beta, betad = metric_and_derivs(F['R']['f'], F['m']['f'], F['n']['f'], F['W']['f'],
                                                          F['s']['f'], d('R'), d('m'), d('n'), d('W'), d('s'), X3)
    print('min R on the grid: %.4f; max |s| = %.3f; max |P|, |Q|: %.3f' %
          (F['R']['f'].min(), np.abs(F['s']['f']).max(),
           np.abs((2 * (1 + X3) * F['m']['f'] - (1 - X3) * F['n']['f']) / 3).max()))
    print('P1: the Richardson approximant (second kind) on Pi:')
    al1 = report('approx., X1 = d_v + Lb', g, dg, lgd, E2W, Gx, beta, betad, 1.0, np.ones_like(u), np.zeros_like(u))
    al2 = report('approx., X2 = d_v + (f/2) Lb', g, dg, lgd, E2W, Gx, beta, betad, 1.0, fu / 2,
                 (1 / u ** 3) * np.ones_like(u))
    # where is the X2 rate largest?
    r0 = 1.0
    A2 = al2[r0]
    i, j, k = np.unravel_index(np.argmax(A2), A2.shape)
    print('   X2, r = 1: largest alpha %.3f at u = %.4f, v = %.4f, x = %.4f; median %.3f' %
          (A2.max(), u[i], v[j], xs[k], np.median(A2)))
    # axis behaviour: max over (u, v) of alpha at the outermost x nodes
    for kk in (0, 1, 2, len(xs) // 2, -3, -2, -1):
        print('   X2, r = 1: max_{u,v} alpha at x = %+.6f: %.4f' % (xs[kk], A2[:, :, kk].max()))
    # norm conversion between the X2 energy and the X1 energy: B = f(-u)/2 on the ingoing flux
    print('   X2 -> X1 norm factor on Pi: max 2/f(-u) = %.2f (at u = %.2f)' % ((2 / fu).max(), u[np.argmax(2 / fu)]))


if __name__ == '__main__':
    main()
