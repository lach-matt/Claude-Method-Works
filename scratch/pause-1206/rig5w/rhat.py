"""RIG-S2: |R^| (= Lam^R_0, the k-norm of the background's Riemann tensor) enclosed on cells or at points, from ball
jets of order 2 of the five fields (natural interval extension of g0/geom's formulas; the inverse metric in closed form:
g^uv = -1/(2 e^2W), g^vx = -b/(2 e^2W), g^xx = 1/Gx, g^phi_i phi_i = 1/g_phi_i phi_i).  The coordinate formula divides by
w = 1 - x^2, so cells must stay off the axes (the regular form at x = +-1 is not built yet; asserted by Ball.recip)."""
import numpy as np
import ball as BL
from ball import Ball
import bjet as BJ
import tm as TMm


def metric_jets(F, X):
    R, m, n, W, s = F['R'], F['m'], F['n'], F['W'], F['s']
    P = ((1.0 + X) * m * 2.0 - (1.0 - X) * n) / 3.0
    Q = ((1.0 - X) * n * 2.0 - (1.0 + X) * m) / 3.0
    w = 1.0 - X * X
    R2 = R * R
    Gx = R2 * ((P + Q) * (-2.0)).exp() / (w * 4.0)
    b = w * s
    E2W = (W * 2.0).exp()
    g = {(0, 0): Gx * b * b, (0, 1): E2W * (-2.0), (0, 2): Gx * b * (-1.0), (2, 2): Gx,
         (3, 3): R2 * (1.0 + X) * (P * 2.0).exp() / 2.0, (4, 4): R2 * (1.0 - X) * (Q * 2.0).exp() / 2.0}
    return g, b, E2W, Gx


def _arr(gj, order, npts, ar=BL):
    """value / first / second coordinate derivatives as balls (npts, [5,]*order, 5, 5)"""
    out = ar.zeros((npts,) + (5,) * order + (5, 5))
    import itertools
    for dirs in itertools.product(range(3), repeat=order):
        a = [0, 0, 0]
        for d_ in dirs:
            a[d_] += 1
        for (mu, nu), J in gj.items():
            v = J.deriv_value(tuple(a)).reshape(npts)
            out[(slice(None),) + dirs + (mu, nu)] = v
            out[(slice(None),) + dirs + (nu, mu)] = v
    return out


def rnorm(F, Xb, Ub, chunk=3000):
    """F: dict of BJet (order >= 2) with coefficient balls (K, *shape); Xb, Ub: balls of x and u (shape).  Returns
    (upper, lower) arrays of |R^| over each cell (point)."""
    import sys as _s
    ar = BL if isinstance(Xb, Ball) else _s.modules[type(Xb).__module__]
    shape = Xb.shape; npts = int(np.prod(shape))
    N = F['R'].N
    Ff = {k: BJ.BJet(v.c.reshape(v.c.shape[0], npts), N) for k, v in F.items()}
    Xf = Xb.reshape(npts); Uf = Ub.reshape(npts)
    up = np.zeros(npts); lo = np.zeros(npts)
    for s0 in range(0, npts, chunk):
        sl = slice(s0, min(npts, s0 + chunk)); n = sl.stop - sl.start
        Fs = {k: BJ.BJet(v.c[:, sl], N) for k, v in Ff.items()}
        X = BJ.BJet.var(2, Xf[sl], N)
        gj, b, E2W, Gx = metric_jets(Fs, X)
        G = _arr(gj, 0, n, ar); dG = _arr(gj, 1, n, ar); ddG = _arr(gj, 2, n, ar)
        E = E2W.val; bb = b.val; gxx = Gx.val
        Gi = ar.zeros((n, 5, 5))
        h = (E * 2.0).recip()
        Gi[:, 0, 1] = -h; Gi[:, 1, 0] = -h
        Gi[:, 1, 2] = -(bb * h); Gi[:, 2, 1] = -(bb * h)
        Gi[:, 2, 2] = gxx.recip(); Gi[:, 3, 3] = gj[(3, 3)].val.recip(); Gi[:, 4, 4] = gj[(4, 4)].val.recip()
        low = (ar.einsum('pmsn->psmn', dG) + ar.einsum('pnsm->psmn', dG) - dG) * 0.5
        Gam = ar.einsum('prs,psmn->prmn', Gi, low)
        dlow = (ar.einsum('pcmsn->pcsmn', ddG) + ar.einsum('pcnsm->pcsmn', ddG) - ddG) * 0.5
        dGi = -ar.einsum('pab,pcbe->pcae', Gi, ar.einsum('pcbd,pde->pcbe', dG, Gi))
        dGam = ar.einsum('pcrs,psmn->pcrmn', dGi, low) + ar.einsum('prs,pcsmn->pcrmn', Gi, dlow)
        Rup = (ar.einsum('pmrns->prsmn', dGam) - ar.einsum('pnrms->prsmn', dGam)
               + ar.einsum('prml,plns->prsmn', Gam, Gam) - ar.einsum('prnl,plms->prsmn', Gam, Gam))
        Rdn = ar.einsum('par,prbcd->pabcd', G, Rup)
        u = Uf[sl]
        c = (1.0 - (u * u).recip()) * 0.5
        nX = (c * E).sqrt() * 2.0
        Ef = ar.zeros((n, 5, 5))
        rn = nX.recip()
        Ef[:, 0, 0] = c * rn; Ef[:, 0, 1] = rn; Ef[:, 0, 2] = c * bb * rn
        Ef[:, 1, 0] = -(c * rn); Ef[:, 1, 1] = rn; Ef[:, 1, 2] = -(c * bb * rn)
        Ef[:, 2, 2] = gxx.sqrt().recip(); Ef[:, 3, 3] = gj[(3, 3)].val.sqrt().recip(); Ef[:, 4, 4] = gj[(4, 4)].val.sqrt().recip()
        Rf = ar.einsum('pabcd,pAa->pAbcd', Rdn, Ef)
        Rf = ar.einsum('pAbcd,pBb->pABcd', Rf, Ef)
        Rf = ar.einsum('pABcd,pCc->pABCd', Rf, Ef)
        Rf = ar.einsum('pABCd,pDd->pABCD', Rf, Ef)
        a_up = Rf.absup().reshape(n, -1); a_lo = Rf.abslo().reshape(n, -1)
        # RIG-AUD2: m squares (one rounding each) summed in any order (E1: gamma_m), then rounded outward with depth
        # m + 2 (E2), ETA for underflowing squares (E4); sqrt and the product within (1 + 4U)
        m = a_up.shape[1]; Uu = 2.0 ** -53
        s_up = (a_up ** 2).sum(axis=1) * (1 + 2 * (m + 2) * Uu) + 1e-300
        s_lo = np.maximum((a_lo ** 2).sum(axis=1) * (1 - 2 * (m + 2) * Uu) - 1e-300, 0.0)
        up[sl] = np.sqrt(s_up) * (1 + 4 * Uu) + 1e-300
        lo[sl] = np.sqrt(s_lo) * (1 - 4 * Uu)
    return up.reshape(shape), lo.reshape(shape)
