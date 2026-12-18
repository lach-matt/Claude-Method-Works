"""Lemma F (level 0, and the level-3 surcharge), evaluated in floating point (computed).

Pointwise: the bulk of the total current J = -T[h](X, .) + |h|_k^2 Z, multiplied by 2 Omega^2, is bounded by the 5 x 5
form n^T Bm n in n = (n+, n-, n2, nc, n0) = (|w+|, |w-|, |nabla_2 h|, |(nabla_3 h, nabla_4 h)|, |h|), w+- = (nabla_0 +-
nabla_1) h, and the flux densities are e_o = n^T Eo n, e_i = n^T Ei n.  The admissible rates at a point are
K(p) = {(a_o, a_i) >= 0 : a_o Eo + a_i Ei - 2 Omega^2 Bm >= 0}.  With phi(u, v) = A(u) + B(v), A' = a_o, B' = a_i,
2 Omega^2 div(e^{-phi} J) <= 0, so every flux is bounded by e^{A+B} times the data:  F0^2 = 2 e^{A + B}.
The LP minimises A(u*) + B(v*) over a_o(u), a_i(v) with (a_o(u), a_i(v)) in an inner polygon of K(u, v) (sup over x)."""
import numpy as np
from scipy.optimize import linprog
from jets import Jet
import geom as Gm


def c_jet(U, N, cadd=None):
    """c(u) = f(-u)/2 [+ cadd(u)] as a jet in (u, v, x) (u-dependence only)"""
    u = Jet.var(0, U, N)
    c = (1 - 1 / (u * u)) * 0.5
    if cadd is not None:
        c = c + cadd(u)
    return c


def pointwise(F, U, V, Xc, N=2, cadd=None, full=True, chunk=6000):
    """F: dict of jets (order >= N) of R, m, n, W, s on arrays U, V, Xc (same shape).  Returns dict of flat arrays."""
    shape = U.shape
    Xj = Jet.var(2, Xc, N)
    gj, bj, E2Wj = Gm.metric_jets({k: F[k].trunc(N) for k in F}, Xj, N)
    cj = c_jet(U, N, cadd)
    # log sqrt|g| for divergences: sqrt|g| = 2 e^{2W} * sqrt(Gx g33 g44)
    lsg = (2 * E2Wj).log() + 0.5 * (gj[(2, 2)] * gj[(3, 3)] * gj[(4, 4)]).log()
    divL = lsg.d(1).val
    divLb = lsg.d(0).val + bj.d(2).val + bj.val * lsg.d(2).val
    D = Gm.deriv_arrays(gj, N, 2)
    npts = D[0].shape[0]
    # multiplier components and their derivatives (u, v, x)
    Xu, Xv, Xx = cj, None, cj * bj
    Xvec = np.zeros((npts, 5)); dX = np.zeros((npts, 5, 5))     # dX[p, mu, rho] = d_mu X^rho
    Xvec[:, 0] = cj.val.ravel(); Xvec[:, 1] = 1.0; Xvec[:, 2] = Xx.val.ravel()
    for k in range(3):
        dX[:, k, 0] = cj.d(k).val.ravel()
        dX[:, k, 2] = Xx.d(k).val.ravel()
    out = {k: np.zeros(npts) for k in ('O2', 'c', 'nX', 'divL', 'divLb', 'q3', 'q4', 'mp', 'mm', 'm2', 'mc',
                                         'mpF', 'mmF', 'm2F', 'mcF', 'lA', 'lAc', 'lAF', 'lK1', 'k2', 'kc', 'lK1F',
                                         'k2F', 'kcF', 'aN', 'HS', 'ricN', 'piN')}
    out['QP'] = np.zeros((npts, 3, 3)); out['omL'] = np.zeros((npts, 4)); out['omLb'] = np.zeros((npts, 4))
    out['divL'] = divL.ravel(); out['divLb'] = divLb.ravel()
    bflat = bj.val.ravel(); cflat = cj.val.ravel(); E2Wf = E2Wj.val.ravel()
    DM = Gm.DMAT
    V8 = Gm.VIDX
    for s0 in range(0, npts, chunk):
        sl = slice(s0, min(npts, s0 + chunk))
        G, dG, ddG = D[0][sl], D[1][sl], D[2][sl]
        Gi, Gam, Rdn, dGam = Gm.riemann(G, dG, ddG)
        E, nX = Gm.frame(G, cflat[sl], bflat[sl], E2Wf[sl])
        Rf = Gm.to_frame4(Rdn, E)
        eta = np.diag(Gm.ETA)
        Ricf = np.einsum('pCACB,C->pAB', Rf, eta)
        out['HS'][sl] = np.sqrt(np.sum(Rf ** 2, axis=(1, 2, 3, 4)))
        out['ricN'][sl] = np.sqrt(np.sum(Ricf ** 2, axis=(1, 2)))
        # nabla X, pi^X
        Xs = Xvec[sl]
        nab = dX[sl] + np.einsum('prmc,pc->pmr', Gam, Xs)            # (nabla_mu X)^rho
        nab_dn = np.einsum('pmr,prs->pms', nab, G)                   # (nabla_mu X)_sigma
        pi = nab_dn + np.swapaxes(nab_dn, 1, 2)
        pif = Gm.to_frame2(pi, E)
        out['piN'][sl] = np.sqrt(np.sum(pif ** 2, axis=(1, 2)))
        # e0 = X/|X|: nabla_mu e0 = nabla_mu X/|X| - X d_mu|X|/|X|^2,  |X|^2 = -g(X,X)
        dnX2 = -2 * np.einsum('pms,ps->pm', nab_dn, Xs)              # d_mu(-g(X,X)) = -2 g(nabla_mu X, X)
        dnX = dnX2 / (2 * nX[:, None])
        nab_e0 = nab / nX[:, None, None] - np.einsum('pr,pm->pmr', Xs, dnX) / nX[:, None, None] ** 2
        # omega_i(e_A) = g(nabla_{e_A} e0, e_i)
        om = np.einsum('pAm,pmr,prs,pis->pAi', E, nab_e0, G, E)      # [p, A, i] (i = 0..4; i = 0 ~ 0)
        acc = om[:, 0, 1:]                                           # a_i
        Kmat = om[:, 1:, 1:]                                         # K_{gamma i}, gamma = 1..4
        out['aN'][sl] = np.linalg.norm(acc, axis=1)
        # principal form: -1/2 (Pi^{AB} - 1/2 tr pi eta^{AB}) on directions A, B
        Pi_up = pif * eta[None, :, None] * eta[None, None, :]
        trpi = np.einsum('pAA,A->p', pif, eta)
        S5 = -0.5 * (Pi_up - 0.5 * trpi[:, None, None] * np.diag(eta)[None])
        Mw = np.array([[0.5, 0.5, 0.0], [0.5, -0.5, 0.0], [0.0, 0.0, 1.0]])
        out['QP'][sl] = np.einsum('ia,pij,jb->pab', Mw, S5[:, :3, :3], Mw)
        out['q3'][sl] = S5[:, 3, 3]; out['q4'][sl] = S5[:, 4, 4]
        # operators
        Rcal, Cs = Gm.sym_ops(Rf, Ricf)
        Mp = Rcal - 0.5 * Cs[1]; Mm = Rcal + 0.5 * Cs[1]
        sub = np.ix_(range(Mp.shape[0]), V8, V8)
        out['mp'][sl] = Gm.opnorm(Mp[:, V8][:, :, V8]); out['mm'][sl] = Gm.opnorm(Mm[:, V8][:, :, V8])
        out['m2'][sl] = Gm.opnorm(Cs[2][:, V8][:, :, V8])
        m3 = Gm.opnorm(Cs[3][:, Gm.MIX3][:, :, V8]); m4 = Gm.opnorm(Cs[4][:, Gm.MIX4][:, :, V8])
        out['mc'][sl] = np.sqrt(m3 ** 2 + m4 ** 2)
        if full:
            out['mpF'][sl] = Gm.opnorm(Mp); out['mmF'][sl] = Gm.opnorm(Mm); out['m2F'][sl] = Gm.opnorm(Cs[2])
            out['mcF'][sl] = np.sqrt(Gm.opnorm(Cs[3]) ** 2 + Gm.opnorm(Cs[4]) ** 2)
        # acceleration form  A(A) = 1/2 sum_i a_i D_i(A, A)
        Aform = 0.5 * np.einsum('pi,ijk->pjk', acc, np.array(DM))
        out['lA'][sl] = Gm.symeig_absmax(Aform[:, V8][:, :, V8])
        mixall = Gm.MIX3 + Gm.MIX4
        out['lAc'][sl] = Gm.symeig_absmax(Aform[:, mixall][:, :, mixall])
        out['lAF'][sl] = Gm.symeig_absmax(Aform)
        K1form = np.einsum('pi,ijk->pjk', Kmat[:, 0, :], np.array(DM))
        out['lK1'][sl] = Gm.symeig_absmax(K1form[:, V8][:, :, V8]); out['lK1F'][sl] = Gm.symeig_absmax(K1form)
        K2form = np.einsum('pi,ijk->pjk', Kmat[:, 1, :], np.array(DM))
        out['k2'][sl] = Gm.opnorm(K2form[:, V8][:, :, V8]); out['k2F'][sl] = Gm.opnorm(K2form)
        k3 = Gm.opnorm(np.einsum('pi,ijk->pjk', Kmat[:, 2, :], np.array(DM)))
        k4 = Gm.opnorm(np.einsum('pi,ijk->pjk', Kmat[:, 3, :], np.array(DM)))
        out['kc'][sl] = np.sqrt(k3 ** 2 + k4 ** 2); out['kcF'][sl] = out['kc'][sl]
        # omega(L), omega(Lb): L = sqrt(c) Omega (e0 + e1), Lb = (Omega/sqrt c)(e0 - e1)
        O = np.sqrt(E2Wf[sl]); sc = np.sqrt(cflat[sl])
        out['omL'][sl] = (sc * O)[:, None] * (om[:, 0, 1:] + om[:, 1, 1:])
        out['omLb'][sl] = (O / sc)[:, None] * (om[:, 0, 1:] - om[:, 1, 1:])
        out['O2'][sl] = E2Wf[sl]; out['c'][sl] = cflat[sl]; out['nX'][sl] = nX
    out['shape'] = shape
    return out


def lamD(om, V=True):
    """max |eig| of sum_i om_i D_i on V (or Sym^2)"""
    M = np.einsum('pi,ijk->pjk', om, np.array(Gm.DMAT))
    if V:
        M = M[:, Gm.VIDX][:, :, Gm.VIDX]
    return Gm.symeig_absmax(M)


def assemble(geo, zL, zLb, dv_zL, du_zLb, full=False):
    """Bm (5x5), Eo, Ei (diagonal) per point, given zeroth-order weights (flat arrays) and their derivatives"""
    O2, c, nX = geo['O2'], geo['c'], geo['nX']
    O = np.sqrt(O2); sc = np.sqrt(c)
    sfx = 'F' if full else ''
    mp, mm, m2, mc = geo['mp' + sfx], geo['mm' + sfx], geo['m2' + sfx], geo['mc' + sfx]
    lA = geo['lAF'] if full else geo['lA']
    lAc = geo['lAF'] if full else geo['lAc']
    lK1 = geo['lK1' + sfx]; k2 = geo['k2' + sfx]; kc = geo['kc' + sfx]
    Q = geo['QP']
    npts = len(O2)
    B = np.zeros((npts, 5, 5))
    B[:, 0, 0] = Q[:, 0, 0] + nX * (0.5 * lA + 0.25 * lK1)
    B[:, 1, 1] = Q[:, 1, 1] + nX * (0.5 * lA + 0.25 * lK1)
    B[:, 2, 2] = Q[:, 2, 2] + nX * lA
    B[:, 3, 3] = np.maximum(geo['q3'], geo['q4']) + nX * lAc
    B[:, 0, 1] = np.abs(Q[:, 0, 1])
    B[:, 0, 2] = np.abs(Q[:, 0, 2]) + nX * k2 / 4
    B[:, 1, 2] = np.abs(Q[:, 1, 2]) + nX * k2 / 4
    B[:, 0, 3] = nX * kc / 4; B[:, 1, 3] = nX * kc / 4
    B[:, 0, 4] = nX * mp / 2 + zL * sc * O
    B[:, 1, 4] = nX * mm / 2 + zLb * O / sc
    B[:, 2, 4] = nX * m2 / 2; B[:, 3, 4] = nX * mc / 2
    omZ = zL[:, None] * geo['omL'] + zLb[:, None] * geo['omLb']
    divZ = zL * geo['divL'] + zLb * geo['divLb'] + dv_zL + du_zLb
    B[:, 4, 4] = lamD(omZ, V=not full) + divZ
    B = np.triu(B) + np.triu(B, 1).transpose(0, 2, 1)
    B = 2 * O2[:, None, None] * B
    Eo = np.stack([c * O2, 0 * O2, c * O2, c * O2, 2 * O2 * zLb], -1)
    Ei = np.stack([0 * O2, O2, O2, O2, 2 * O2 * zL], -1)
    return B, Eo, Ei


def ray_rates(B, Eo, Ei, ts):
    """a_o(t) on the boundary of K along a_i = t a_o, for each t in ts: lambda_max of D^{-1/2} B D^{-1/2}, D = Eo + t Ei"""
    out = np.zeros((len(ts), B.shape[0]))
    for k, t in enumerate(ts):
        Dd = Eo + t * Ei
        s = 1 / np.sqrt(Dd)
        M = s[:, :, None] * B * s[:, None, :]
        out[k] = np.maximum(np.linalg.eigvalsh(M)[:, -1], 0.0)
    return out


def lp_rates(arate, ts, u, v, wu=None, wv=None):
    """arate[t, iu, jv] (already maxed over x).  Inner polygon of K at each (u, v) from the sampled boundary points
    (a(t), t a(t)); minimise int a_o du + int a_i dv (trapezoid).  Returns a_o, a_i, A, B."""
    nt, nu, nv = arate.shape
    if wu is None:
        wu = np.zeros(nu); wu[1:] += np.diff(u) / 2; wu[:-1] += np.diff(u) / 2
    if wv is None:
        wv = np.zeros(nv); wv[1:] += np.diff(v) / 2; wv[:-1] += np.diff(v) / 2
    rows, cols, vals, rhs = [], [], [], []
    r = 0
    lb = np.zeros(nu + nv)
    for i in range(nu):
        for j in range(nv):
            A = arate[:, i, j]; Bv = ts * A
            order = np.argsort(A)
            A, Bv = A[order], Bv[order]
            # keep the lower-left convex chain (Pareto front)
            pts = [(A[0], Bv[0])]
            for a, b in zip(A[1:], Bv[1:]):
                if b < pts[-1][1] - 1e-15:
                    pts.append((a, b))
            lb[i] = max(lb[i], pts[0][0]); lb[nu + j] = max(lb[nu + j], pts[-1][1])
            for (a0, b0), (a1, b1) in zip(pts[:-1], pts[1:]):
                if a1 - a0 < 1e-14:
                    continue
                sl = (b1 - b0) / (a1 - a0)          # negative
                # a_i >= b0 + sl (a_o - a0)  <=>  sl a_o - a_i <= -b0 + sl a0
                rows += [r, r]; cols += [i, nu + j]; vals += [sl, -1.0]; rhs.append(-b0 + sl * a0); r += 1
    from scipy.sparse import csr_matrix
    Aub = csr_matrix((vals, (rows, cols)), shape=(r, nu + nv))
    cvec = np.concatenate([wu, wv])
    res = linprog(cvec, A_ub=Aub, b_ub=np.array(rhs), bounds=list(zip(lb, [None] * (nu + nv))), method='highs')
    if not res.success:
        raise RuntimeError(res.message)
    a_o, a_i = res.x[:nu], res.x[nu:]
    return a_o, a_i, float(wu @ a_o), float(wv @ a_i)


def separable_global(arate, ts, u, v):
    """for comparison: a single ratio t for all points (the scoping report's global split)"""
    best = None
    wu = np.zeros(len(u)); wu[1:] += np.diff(u) / 2; wu[:-1] += np.diff(u) / 2
    wv = np.zeros(len(v)); wv[1:] += np.diff(v) / 2; wv[:-1] += np.diff(v) / 2
    for k, t in enumerate(ts):
        a_o = arate[k].max(axis=1); a_i = t * arate[k].max(axis=0)
        A, B = wu @ a_o, wv @ a_i
        if best is None or A + B < best[0]:
            best = (A + B, t, A, B)
    return best
