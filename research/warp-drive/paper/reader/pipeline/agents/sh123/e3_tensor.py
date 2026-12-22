#!/usr/bin/env python3
"""E3 (scoping, floating point): the explicit energy constant of the linearised vacuum operator in wave gauge relative
to the approximant, Lh = box h + 2 Riem.h (+ Ric terms, the residual), with the curvature and frame terms bounded
WITHOUT sign, and the principal part by the signed deformation form of E2.

Per point: the multiplier X = d_v + c(u) Lb (c = f(-u)/2, the seed's static Killing field), the X-adapted orthonormal
frame (e0 = X/|X|, e1 = (d_v - c Lb)/|X|, e2 = d_x/sqrt(Gx), e3, e4 on the circles), the Riemann frame components from
the warped structure (vacuum assumed: Ric[g3] = H_A + H_B, H_psi = Hess psi + dpsi dpsi), the operator norm ||M|| of
h -> 2 R_{A C B D} h^{CD} on symmetric 2-tensors (15 x 15, k-norm), and |nabla X|_k.  The bulk of the tensor energy
(principal deformation + |nabla_X h| (||M|| |h| + ||N|| |nabla h|) + the zeroth-order flux's own growth) is bounded by
the four flux densities with globally optimised Young splits; then a_o, a_i and F^2 = exp(2 int a_o + 2 int a_i).

  On Pi with the Richardson approximant, on Pi with the seed (comparison), and on the seed over the target
  D = [-10, -1.1] x [1/2, 7/2] (a proxy: the wave's contribution measured on Pi as the approximant/seed ratio).
"""
import sys, itertools
import numpy as np
import sympy as sp
from numpy.polynomial import chebyshev as Ch
sys.path.insert(0, '.')
import e2_vectorfield as E2

NPZ = E2.NPZ


def cheb_eval_all(C, t, sig, x):
    """F and all derivatives of order <= 2 in (t, sigma, x) on the tensor grid"""
    out = {}
    for d in [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (2, 0, 0), (1, 1, 0), (1, 0, 1), (0, 2, 0), (0, 1, 1),
              (0, 0, 2)]:
        A = C
        for ax, pts in ((0, t), (1, sig), (2, x)):
            Cd = Ch.chebder(A, m=d[ax], axis=ax) if d[ax] else A
            Cm = np.moveaxis(Cd, ax, 0)
            V = Ch.chebvander(pts, Cm.shape[0] - 1)
            A = np.moveaxis(np.tensordot(V, Cm, axes=(1, 0)), 0, ax)
        out[d] = A
    return out


def jets_from_cheb(C, t, sig, x):
    """value, first derivatives (u, v, x), second derivatives dict {(a, b)} in (u, v, x)"""
    xi = E2.xi_a + (t + 1) * E2.h_xi
    phi1 = (1.0 / (E2.a_ch * E2.h_xi * np.cosh(xi)))[:, None, None]
    phi2 = (-(phi1[:, 0, 0] ** 2) * E2.h_xi * np.tanh(xi))[:, None, None]
    k = 40.0 / 21
    F = cheb_eval_all(C, t, sig, x)
    f = F[(0, 0, 0)]
    d1 = (phi1 * F[(1, 0, 0)], k * F[(0, 1, 0)], F[(0, 0, 1)])
    d2 = {(0, 0): phi1 ** 2 * F[(2, 0, 0)] + phi2 * F[(1, 0, 0)], (0, 1): k * phi1 * F[(1, 1, 0)],
          (0, 2): phi1 * F[(1, 0, 1)], (1, 1): k * k * F[(0, 2, 0)], (1, 2): k * F[(0, 1, 1)], (2, 2): F[(0, 0, 2)]}
    for (a, b) in list(d2):
        d2[(b, a)] = d2[(a, b)]
    return f, d1, d2


def seed_jets(u, v, nx):
    """exact seed: R, W with first and second derivatives in (u, v); m = n = s = 0"""
    Rs, us, vs = sp.symbols('R u v')
    E = (Rs + 1) ** 2 * us ** 2 * sp.exp(vs - 2 * us - 2 * Rs) / (2 * Rs ** 2 * (us - 1) ** 2)
    W = sp.log(E) / 2
    dR = {0: -2 * E, 1: (Rs ** 2 - 1) / (2 * Rs ** 2)}
    def D(expr, a):
        return sp.diff(expr, [us, vs][a]) + sp.diff(expr, Rs) * dR[a]
    Rd1 = [dR[0], dR[1]]
    Wd1 = [D(W, 0), D(W, 1)]
    Rd2 = {(a, b): D(Rd1[a], b) for a in range(2) for b in range(2)}
    Wd2 = {(a, b): D(Wd1[a], b) for a in range(2) for b in range(2)}
    lam = lambda e: sp.lambdify((Rs, us, vs), e, 'numpy')
    R, _, _, _ = E2.seed_fields(u, v)
    U, V = np.meshgrid(u, v, indexing='ij')
    Wv = lam(W)(R, U, V)
    ex = lambda A: A[:, :, None] * np.ones((1, 1, nx))
    Rj = (ex(R), tuple(ex(lam(Rd1[a])(R, U, V) * np.ones_like(U)) for a in range(2)) + (ex(0 * U),),
          {**{(a, b): ex(lam(Rd2[(a, b)])(R, U, V) * np.ones_like(U)) for a in range(2) for b in range(2)},
           **{(a, 2): ex(0 * U) for a in range(3)}, **{(2, a): ex(0 * U) for a in range(3)}})
    Wj = (ex(Wv), tuple(ex(lam(Wd1[a])(R, U, V) * np.ones_like(U)) for a in range(2)) + (ex(0 * U),),
          {**{(a, b): ex(lam(Wd2[(a, b)])(R, U, V) * np.ones_like(U)) for a in range(2) for b in range(2)},
           **{(a, 2): ex(0 * U) for a in range(3)}, **{(2, a): ex(0 * U) for a in range(3)}})
    z = ex(0 * U)
    Zj = (z, (z, z, z), {(a, b): z for a in range(3) for b in range(3)})
    return Rj, Wj, Zj


def geometry(Rj, mj, nj, Wj, sj, X3, U3):
    """frame quantities at every node: Q-form (E2), Riemann frame components -> ||M||, |nabla X|_k / |X|, div X"""
    R, Rd, Rdd = Rj; m, md, mdd = mj; n, nd, ndd = nj; W, Wd, Wdd = Wj; s, sd, sdd = sj
    X = X3
    g, dg, lgd, E2W, Gx, beta, betad = E2.metric_and_derivs(R, m, n, W, s, Rd, md, nd, Wd, sd, X)
    shape = R.shape
    # P, Q and second derivatives
    def PQ(mm, nn, sgn):
        """sgn = +1: P = (2(1+x)m - (1-x)n)/3 ; sgn = -1: Q = (2(1-x)n - (1+x)m)/3"""
        a1, b1 = (1 + X, 1 - X) if sgn > 0 else (1 - X, 1 + X)
        F0, Fd, Fdd = mm if sgn > 0 else nn
        G0, Gd, Gdd = nn if sgn > 0 else mm
        val = (2 * a1 * F0 - b1 * G0) / 3
        d1 = [(2 * a1 * Fd[c] - b1 * Gd[c]) / 3 for c in range(3)]
        d1[2] = d1[2] + sgn * (2 * F0 + G0) / 3
        d2 = {}
        for a in range(3):
            for b in range(3):
                e = (2 * a1 * Fdd[(a, b)] - b1 * Gdd[(a, b)]) / 3
                if a == 2:
                    e = e + sgn * (2 * Fd[b] + Gd[b]) / 3
                if b == 2:
                    e = e + sgn * (2 * Fd[a] + Gd[a]) / 3
                d2[(a, b)] = e
        return val, d1, d2
    P, Pd, Pdd = PQ((m, md, mdd), (n, nd, ndd), +1)
    Q, Qd, Qdd = PQ((m, md, mdd), (n, nd, ndd), -1)
    def lnR_jets():
        d1 = [Rd[c] / R for c in range(3)]
        d2 = {(a, b): Rdd[(a, b)] / R - Rd[a] * Rd[b] / R ** 2 for a in range(3) for b in range(3)}
        return d1, d2
    l1, l2 = lnR_jets()
    Ad = [l1[c] + Pd[c] for c in range(3)]; Ad[2] = Ad[2] + 1 / (2 * (1 + X))
    Bd = [l1[c] + Qd[c] for c in range(3)]; Bd[2] = Bd[2] - 1 / (2 * (1 - X))
    Add = {k: l2[k] + Pdd[k] for k in l2}; Add[(2, 2)] = Add[(2, 2)] - 1 / (2 * (1 + X) ** 2)
    Bdd = {k: l2[k] + Qdd[k] for k in l2}; Bdd[(2, 2)] = Bdd[(2, 2)] - 1 / (2 * (1 - X) ** 2)
    # Christoffels of the 3D block
    gm = np.moveaxis(g, (0, 1), (-2, -1)); gi = np.linalg.inv(gm)
    Gam = np.zeros(shape + (3, 3, 3))       # Gam[..., c, a, b] = Gamma^c_ab
    low = np.zeros(shape + (3, 3, 3))       # Gamma_{d a b}
    for d_ in range(3):
        for a in range(3):
            for b in range(3):
                low[..., d_, a, b] = 0.5 * (dg[a, b, d_] + dg[b, a, d_] - dg[d_, a, b])
    Gam = np.einsum('...cd,...dab->...cab', gi, low)
    def hess(Fd, Fdd):
        H = np.zeros(shape + (3, 3))
        for a in range(3):
            for b in range(3):
                H[..., a, b] = Fdd[(a, b)] - sum(Gam[..., c, a, b] * Fd[c] for c in range(3)) + Fd[a] * Fd[b]
        return H
    HA = hess(Ad, Add); HB = hess(Bd, Bdd)
    # frame in the block: columns are coordinate components (u, v, x)
    c = (1 - 1 / U3 ** 2) / 2
    normX = np.sqrt(4 * c * E2W)
    e = np.zeros(shape + (3, 3))           # e[..., A, a]
    # X = d_v + c (d_u + beta d_x); Y = d_v - c (d_u + beta d_x)
    e[..., 0, 0] = c / normX; e[..., 0, 1] = 1 / normX; e[..., 0, 2] = c * beta / normX
    e[..., 1, 0] = -c / normX; e[..., 1, 1] = 1 / normX; e[..., 1, 2] = -c * beta / normX
    e[..., 2, 2] = 1 / np.sqrt(Gx)
    eta = np.diag([-1.0, 1.0, 1.0])
    HAf = np.einsum('...Aa,...ab,...Bb->...AB', e, HA, e)
    HBf = np.einsum('...Aa,...ab,...Bb->...AB', e, HB, e)
    Ric3 = HAf + HBf
    scal = np.einsum('AB,...AB->...', eta, Ric3)
    S = Ric3 - (scal / 4)[..., None, None] * eta
    dAdB = np.einsum('...a,...ab,...b->...', np.stack(Ad, -1), gi, np.stack(Bd, -1))
    # full 5D frame Riemann R[A,B,C,D], A..D in 0..4
    Rm = np.zeros(shape + (5, 5, 5, 5))
    for A_, B_, C_, D_ in itertools.product(range(3), repeat=4):
        Rm[..., A_, B_, C_, D_] = (eta[A_, C_] * S[..., B_, D_] - eta[A_, D_] * S[..., B_, C_]
                                   + eta[B_, D_] * S[..., A_, C_] - eta[B_, C_] * S[..., A_, D_])
    for (k_, H) in ((3, HAf), (4, HBf)):
        for A_ in range(3):
            for B_ in range(3):
                val = -H[..., A_, B_]
                Rm[..., A_, k_, B_, k_] = val; Rm[..., k_, A_, k_, B_] = val
                Rm[..., A_, k_, k_, B_] = -val; Rm[..., k_, A_, B_, k_] = -val
    val = -dAdB
    Rm[..., 3, 4, 3, 4] = val; Rm[..., 4, 3, 4, 3] = val; Rm[..., 3, 4, 4, 3] = -val; Rm[..., 4, 3, 3, 4] = -val
    eps5 = np.array([-1.0, 1, 1, 1, 1])
    HS = np.sqrt(np.sum(Rm ** 2, axis=(-4, -3, -2, -1)))
    # the map h -> 2 R_{A C B D} eps_C eps_D h_{CD} on Sym(5), orthonormal basis
    basis = []
    for A_ in range(5):
        for B_ in range(A_, 5):
            Bm = np.zeros((5, 5))
            if A_ == B_:
                Bm[A_, A_] = 1.0
            else:
                Bm[A_, B_] = Bm[B_, A_] = 1 / np.sqrt(2)
            basis.append(Bm)
    basis = np.array(basis)                      # (15, 5, 5)
    Rme = Rm * eps5[None, :, None, None] * eps5[None, None, None, :]   # eps_C eps_D, indices A C B D
    # (Lh)_{AB} = 2 sum_{C,D} R[A,C,B,D] eps_C eps_D h_{CD}
    Lb = 2 * np.einsum('...ACBD,kCD->...kAB', Rme, basis)
    Mmat = np.einsum('jAB,...kAB->...jk', basis, Lb)
    Mnorm = np.linalg.norm(Mmat.reshape((-1, 15, 15)), ord=2, axis=(1, 2)).reshape(shape)
    # nabla X: (nabla_a X)^b = d_a X^b + Gamma^b_{a c} X^c in the block; circles: X(A), X(B)
    Xv = np.stack([c * np.ones(shape), np.ones(shape), c * beta], -1)
    dXc = np.zeros(shape + (3, 3))     # dXc[..., a, b] = d_a X^b
    cu = 1 / U3 ** 3                   # dc/du
    dXc[..., 0, 0] = cu
    for a in range(3):
        dXc[..., a, 2] = c * betad[a]
    dXc[..., 0, 2] = dXc[..., 0, 2] + cu * beta
    nab = dXc + np.einsum('...bac,...c->...ab', Gam, Xv)          # (nabla_a X)^b
    nab_low = np.einsum('...ab,...bc->...ac', nab, gm)           # (nabla_a X)_c
    nabf = np.einsum('...Aa,...ac,...Cc->...AC', e, nab_low, e)
    XA = np.einsum('...a,...a->...', Xv, np.stack(Ad, -1)); XB = np.einsum('...a,...a->...', Xv, np.stack(Bd, -1))
    nXk = np.sqrt(np.sum(nabf ** 2, axis=(-2, -1)) + XA ** 2 + XB ** 2)
    divX = np.einsum('...aa->...', nab) + XA + XB
    return dict(g=g, dg=dg, lgd=lgd, E2W=E2W, Gx=Gx, beta=beta, betad=betad, c=c, normX=normX, Mnorm=Mnorm, HS=HS,
                nXk=nXk, divX=divX, R=R)


def tensor_rates(G, u, v, r, kap, s1, s2, band):
    """a_o(u), a_i(v) for the tensor energy, with the principal form from E2 and signless lower-order terms"""
    shape = G['R'].shape
    U3 = u[:, None, None] * np.ones(shape)
    c = G['c']; A = 1.0
    al = E2.rates(G['g'], G['dg'], G['lgd'], G['E2W'], G['Gx'], G['beta'], G['betad'], 1.0, c, 1 / U3 ** 3, [r])[r]
    E2W = G['E2W']; Gx = G['Gx']
    # lambda_k: max of |grad psi|_k^2 against N = M_L + r M_Lb in basis (psi_Lb, psi_v, psi_x)
    ex = E2W / Gx
    N = np.stack([r * c, A * np.ones(shape), (c + r * A) * ex], -1)
    Gk = np.stack([2 * c ** 2 / G['normX'] ** 2, 2 / G['normX'] ** 2, 1 / Gx], -1)    # diagonal? cross terms cancel
    lam_k = np.max(Gk / N, axis=-1)
    Mn = G['Mnorm']; Nn = 2 * G['nXk'] / G['normX']
    cX = Mn * s1 / 2 + Nn / 2 + kap / s2
    c0 = Mn / (2 * s1) + kap * s2 + kap * np.abs(G['divX'])
    w = 2 * E2W
    coef_TL = al + w * (cX * 2 * A + (Nn / 2) * lam_k)
    coef_TLb = r * al + w * (cX * 2 * c + (Nn / 2) * lam_k * r)
    coef_ZL = w * c0 / (kap * (c + r * A))
    coef_ZLb = w * r * c0 / (kap * (c + r * A))
    ao_d = np.maximum(coef_TL, coef_ZL); ai_d = np.maximum(coef_TLb, coef_ZLb)
    ao_d = np.where(band[None, None, :], ao_d, 0); ai_d = np.where(band[None, None, :], ai_d, 0)
    a_o = ao_d.max(axis=(1, 2)); a_i = ai_d.max(axis=(0, 2))
    iu = np.argsort(u)
    Iu = np.trapezoid(a_o[iu], u[iu]); Iv = np.trapezoid(a_i, v)
    return (2 * Iu + 2 * Iv) / np.log(10), Iu, Iv


def optimise(G, u, v, band):
    best = None
    for r in (0.5, 1, 2, 3, 5):
        for kap in (0.3, 1, 3, 10, 30):
            for s1 in (0.1, 0.3, 1, 3):
                for s2 in (0.3, 1, 3):
                    e, Iu, Iv = tensor_rates(G, u, v, r, kap, s1, s2, band)
                    if best is None or e < best[0]:
                        best = (e, r, kap, s1, s2, Iu, Iv)
    return best


def main():
    nt, ns = 61, 37
    t = np.cos(np.pi * np.arange(nt) / (nt - 1))[::-1]
    sig = np.cos(np.pi * np.arange(ns) / (ns - 1))[::-1]
    nxg = 33
    xg = np.cos(np.pi * (np.arange(nxg) + 0.5) / nxg)[::-1]
    xs = np.concatenate(([-1 + 1e-4], xg, [1 - 1e-4]))
    u = -1 + E2.a_ch * np.sinh(E2.xi_a + (t + 1) * E2.h_xi)
    v = (21 * sig + 43) / 40
    X3 = xs[None, None, :] * np.ones((nt, ns, 1))
    U3 = u[:, None, None] * np.ones((1, ns, len(xs)))
    band_all = np.ones(len(xs), bool); band_half = np.abs(xs) <= 0.5
    # the approximant
    Zc = np.load(NPZ)
    J = {k: jets_from_cheb(Zc[k], t, sig, xs) for k in ('R', 'm', 'n', 'W', 's')}
    Ga = geometry(J['R'], J['m'], J['n'], J['W'], J['s'], X3, U3)
    # the seed on the same nodes
    Rj, Wj, Zj = seed_jets(u, v, len(xs))
    Gs = geometry(Rj, Zj, Zj, Wj, Zj, X3, U3)
    for tag, G in (('seed on Pi', Gs), ('approximant on Pi', Ga)):
        print('%s: ||2 Riem.|| on Sym(5): max %.3f; |Riem|_HS max %.3f (seed check: sqrt(72)/R^4 at min R = %.3f); '
              '2|nabla X|_k/|X| max %.3f; |div X| max %.3g'
              % (tag, G['Mnorm'].max(), G['HS'].max(), np.sqrt(72) / G['R'].min() ** 4,
                 (2 * G['nXk'] / G['normX']).max(), np.abs(G['divX']).max()))
        for bname, band in (('|x|<=1/2', band_half), ('all x', band_all)):
            b = optimise(G, u, v, band)
            print('   %-9s tensor energy: log10 F^2 = %.2f (r = %g, kappa = %g, s1 = %g, s2 = %g; int a_o du = %.2f, '
                  'int a_i dv = %.2f)' % (bname, b[0], b[1], b[2], b[3], b[4], b[5], b[6]))
    # ratio of the curvature operator norms, approximant / seed, on Pi (how much the wave adds)
    ratio = Ga['Mnorm'] / Gs['Mnorm']
    print('approximant / seed: ||2 Riem.|| ratio on Pi: max %.3f, median %.3f; at the axes (x = -1+1e-4, 1-1e-4): '
          'max %.3f, %.3f' % (ratio.max(), np.median(ratio), ratio[:, :, 0].max(), ratio[:, :, -1].max()))
    # the seed over the whole target region D = [-10, -1.1] x [1/2, 7/2]
    uD = -1.1 - (8.9) * (1 - np.cos(np.pi * np.arange(41) / 40)) / 2
    uD = np.sort(uD)
    vD = np.linspace(0.5, 3.5, 49)
    X3D = xs[None, None, :] * np.ones((len(uD), len(vD), 1))
    U3D = uD[:, None, None] * np.ones((1, len(vD), len(xs)))
    RjD, WjD, ZjD = seed_jets(uD, vD, len(xs))
    GD = geometry(RjD, ZjD, ZjD, WjD, ZjD, X3D, U3D)
    b = optimise(GD, uD, vD, band_all)
    print('seed over D = [-10, -1.1] x [1/2, 7/2]: ||2 Riem.|| max %.3f; tensor energy log10 F^2 = %.2f '
          '(int a_o du = %.2f, int a_i dv = %.2f; r = %g, kappa = %g)' % (GD['Mnorm'].max(), b[0], b[5], b[6], b[1], b[2]))
    for vmax in (1.6, 2.5, 3.5):
        sel = vD <= vmax + 1e-9
        GDs = {k: (val[:, sel] if (isinstance(val, np.ndarray) and val.ndim >= 3 and val.shape[1] == len(vD)) else val)
               for k, val in GD.items()}
        GDs['g'] = GD['g'][:, :, :, sel]; GDs['dg'] = GD['dg'][:, :, :, :, sel]
        GDs['lgd'] = [q[:, sel] for q in GD['lgd']]; GDs['betad'] = [q[:, sel] for q in GD['betad']]
        b = optimise(GDs, uD, vD[sel], band_all)
        print('   seed, v <= %.1f: log10 F^2 = %.2f' % (vmax, b[0]))


if __name__ == '__main__':
    main()
