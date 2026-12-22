"""RIG-S1 helpers for levelS.py: the exact graded quantities interpolated from a lattice (lamexc.py output), the fields'
derivatives (zfields.py output), the tilted domain D^kappa with phi(tau1, tau2), and the interpolants fixed in advance."""
import glob, os, math, numpy as np
from scipy.interpolate import RegularGridInterpolator


def lattice(dirpat, gridnpz):
    """assemble lamexc chunk files on their lattice: returns (tg, sg, xg), dict of arrays (nt, ns, nx, ...) and a mask of
    the filled nodes"""
    G = np.load(gridnpz); tg, sg, xg = G['tg'], G['sg'], G['xg']
    files = sorted(glob.glob(dirpat))
    out = {}; filled = np.zeros((len(tg), len(sg)), bool)
    for fn in files:
        Z = np.load(fn)
        it, js = int(Z['it']), Z['js']; nx = len(xg)
        for k in ('nP', 'nProt', 'XgE', 'XgErot', 'Qd', 'bP', 'nG', 'bG', 'LR', 'bLR', 'dZ', 'ddZ', 'zfr', 'piT', 'piE', 'dpiT', 'dpiE', 'nX'):
            a = Z[k]
            a = a.reshape(a.shape[:-1] + (len(js), nx))                    # (..., ns_chunk, nx)
            if k not in out:
                out[k] = np.full((len(tg), len(sg), nx) + a.shape[:-2], np.nan)
            out[k][it, js] = np.moveaxis(np.moveaxis(a, -2, 0), -1, 1)
        filled[it, js] = True
    return (tg, sg, xg), out, filled


def exact_graded(L, N=4, use_bounds_s3=True):
    """from the lattice arrays: Lam_k (k = 1..N), LR_k (k = 0..N), the couplings' growth ratios gq[s], gx[s] (s <= 3),
    and flags saying which entries are exact sups and which are bounds"""
    nP, nG, bG, XgE, Qd = L['nP'], L['nG'], L['bG'], L['XgE'], L['Qd']
    Qd = Qd.mean(axis=-1) if Qd.ndim == 5 else Qd                         # (nt, ns, nx, SP+1) (phase-invariant)
    SP = nP.shape[3] - 1
    per_s = []
    for s in range(min(SP, 3) + 1):
        parts = [nP[..., s, :].max(axis=-1)]
        for f in range(3):
            g = nG[..., f, s, :].max(axis=-1)
            if s == 3 or not np.any(g):
                g = bG[..., f, s]
            parts.append(g)
        per_s.append(np.maximum.reduce(parts))
    Lam = [np.zeros(nP.shape[:3])]
    for k in range(1, N + 1):
        Lam.append(np.maximum(Lam[-1], per_s[k - 1]))
    LR = [L['LR'][..., k] if (k <= 3 and np.any(L['LR'][..., k] > 0)) else L['bLR'][..., k] for k in range(N + 1)]   # exact where computed, else the bound
    Xg = [np.maximum(nP[..., s, 0], XgE[..., s]) for s in range(SP + 1)]
    gq = [Qd[..., s] / Qd[..., 0] for s in range(SP + 1)]
    gx = [Xg[s] / Xg[0] for s in range(SP + 1)]
    return dict(Lam=Lam, LR=LR, gq=gq, gx=gx, Xg=Xg, Qd=[Qd[..., s] for s in range(SP + 1)])


def interp_to(lat, arr, tf, sf, xf, log=True):
    """lattice (tg, sg, xg) values -> the nodes of the tensor grid (tf, sf, xf), x clipped, t and s clipped (constant
    extension), log-linear (as growthmodel.to_fine)"""
    tg, sg, xg = lat
    pts = np.stack(np.meshgrid(np.clip(tf, tg.min(), tg.max()), np.clip(sf, sg.min(), sg.max()), np.clip(xf, xg.min(), xg.max()),
                               indexing='ij'), -1).reshape(-1, 3)
    if log:
        f = RegularGridInterpolator((tg, sg, xg), np.log(np.maximum(arr, 1e-300)))
        return np.exp(f(pts))
    f = RegularGridInterpolator((tg, sg, xg), arr)
    return f(pts)


def Phi_fun(nodes, rates):
    """the exact integral of the piecewise-linear rate through (nodes, rates), from nodes[0]; constant rate beyond the last
    node; vectorised in tau"""
    nodes = np.asarray(nodes, float); r = np.asarray(rates, float)
    cum = np.concatenate([[0.0], np.cumsum(0.5 * (r[1:] + r[:-1]) * np.diff(nodes))])
    def F(tau):
        tau = np.asarray(tau, float)
        i = np.clip(np.searchsorted(nodes, tau, side='right') - 1, 0, len(nodes) - 2)
        h = nodes[i + 1] - nodes[i]; d = tau - nodes[i]
        val = cum[i] + r[i] * d + (r[i + 1] - r[i]) * d ** 2 / (2 * h)
        beyond = tau > nodes[-1]
        val = np.where(beyond, cum[-1] + r[-1] * (tau - nodes[-1]), val)
        return val
    return F


def tilt(uu, vv, a_o, a_i, ustar, vstar, kap, kapp, sh):
    """D^kappa = {tau1 <= u*, tau2 <= v*} in [-10, u*] x [1/2, v*], tau1 = u + kap'(v - 1/2), tau2 = v + kap(u + 10).
    Returns lef (nu, nv, 1): phi(tau1, tau2)/2 at the nodes, -inf outside D^kappa; FO(L3) (nu,): per face tau1 = uu[i]
    the sup over the face of L3 + phi/2 (L3 a log integrand on the nodes, interpolated linearly in u along the face);
    FI(L3) (nv,): per face tau2 = vv[j], interpolated in v"""
    Fo = Phi_fun(uu, a_o); Fi = Phi_fun(vv, a_i)
    U2, V2 = np.meshgrid(uu, vv, indexing='ij')
    t1 = U2 + kapp * (V2 - 0.5); t2 = V2 + kap * (U2 + 10)
    inside = (t1 <= ustar + 1e-12) & (t2 <= vstar + 1e-12)
    lef = np.where(inside, 0.5 * (Fo(t1) + Fi(t2)), -np.inf)[:, :, None]
    def FO(L3):
        out = np.full(len(uu), -np.inf)
        for i, t in enumerate(uu):
            u_ = t - kapp * (vv - 0.5)                                         # the face tau1 = t at the v-nodes
            ok = (u_ >= uu[0] - 1e-12)
            k = np.clip(np.searchsorted(uu, u_, side='right') - 1, 0, len(uu) - 2)
            w = np.clip((u_ - uu[k]) / (uu[k + 1] - uu[k]), 0.0, 1.0)
            jj = np.arange(len(vv))
            val = (1 - w)[:, None] * L3[k, jj] + w[:, None] * L3[k + 1, jj]
            tau2 = vv + kap * (u_ + 10)
            ok &= tau2 <= vstar + 1e-12
            wt = 0.5 * (Fo(np.full_like(vv, t)) + Fi(tau2))
            v_ = np.where(ok[:, None], val + wt[:, None], -np.inf)
            out[i] = v_.max()
        return out
    def FI(L3):
        out = np.full(len(vv), -np.inf)
        for j, t in enumerate(vv):
            v_ = t - kap * (uu + 10)
            ok = (v_ >= vv[0] - 1e-12)
            k = np.clip(np.searchsorted(vv, v_, side='right') - 1, 0, len(vv) - 2)
            w = np.clip((v_ - vv[k]) / (vv[k + 1] - vv[k]), 0.0, 1.0)
            ii = np.arange(len(uu))
            val = (1 - w)[:, None] * L3[ii, k] + w[:, None] * L3[ii, k + 1]
            tau1 = uu + kapp * (v_ - 0.5)
            ok &= tau1 <= ustar + 1e-12
            wt = 0.5 * (Fo(tau1) + Fi(np.full_like(uu, t)))
            vv_ = np.where(ok[:, None], val + wt[:, None], -np.inf)
            out[j] = vv_.max()
        return out
    return lef, FO, FI, inside, (t1, t2), (Fo, Fi)


def admissible_factor(Braw, EoN, EiN, Ao, Ai, chunk=4000):
    """max over the points of lambda_max(D^-1/2 Braw D^-1/2), D = Ao EoN + Ai EiN (per point); <= 1 means admissible"""
    n = Braw.shape[0]; lam = np.zeros(n)
    for s0 in range(0, n, chunk):
        sl = slice(s0, min(n, s0 + chunk))
        D = Ao[sl, None] * EoN[sl] + Ai[sl, None] * EiN[sl]
        s = 1 / np.sqrt(D)
        M = s[:, :, None] * Braw[sl] * s[:, None, :]
        lam[sl] = np.linalg.eigvalsh(M)[:, -1]
    return lam


def lp_rates_tilt(arate, ts, uu, vv, ustar, vstar, kap, kapp, wu=None, wv=None):
    """lemmaF.lp_rates with the rates as functions of (tau1, tau2): at each node p of D^kappa the point
    (a_o(tau1(p)), a_i(tau2(p))), a_o and a_i piecewise linear through their values at the u- and v-nodes (constant beyond the
    last node), must lie above the inner polygon of the sampled boundary points of p (arate[t, iu, jv], maxed over x)"""
    from scipy.optimize import linprog
    from scipy.sparse import csr_matrix
    nt, nu, nv = arate.shape
    if wu is None:
        wu = np.zeros(nu); wu[1:] += np.diff(uu) / 2; wu[:-1] += np.diff(uu) / 2
    if wv is None:
        wv = np.zeros(nv); wv[1:] += np.diff(vv) / 2; wv[:-1] += np.diff(vv) / 2
    def weights(nodes, tau):
        k = int(np.clip(np.searchsorted(nodes, tau, side='right') - 1, 0, len(nodes) - 2))
        w = float(np.clip((tau - nodes[k]) / (nodes[k + 1] - nodes[k]), 0.0, 1.0))
        return [(k, 1 - w), (k + 1, w)]
    rows, cols, vals, rhs = [], [], [], []; r = 0
    for i in range(nu):
        for j in range(nv):
            t1 = uu[i] + kapp * (vv[j] - 0.5); t2 = vv[j] + kap * (uu[i] + 10)
            if t1 > ustar + 1e-12 or t2 > vstar + 1e-12:
                continue
            wo = weights(uu, t1); wi = weights(vv, t2)
            A = arate[:, i, j]; Bv = ts * A
            order = np.argsort(A); A, Bv = A[order], Bv[order]
            pts = [(A[0], Bv[0])]
            for a, b in zip(A[1:], Bv[1:]):
                if b < pts[-1][1] - 1e-15:
                    pts.append((a, b))
            # a_o(tau1) >= pts[0][0], a_i(tau2) >= pts[-1][1]
            for (k, w) in wo:
                rows.append(r); cols.append(k); vals.append(-w)
            rhs.append(-pts[0][0]); r += 1
            for (k, w) in wi:
                rows.append(r); cols.append(nu + k); vals.append(-w)
            rhs.append(-pts[-1][1]); r += 1
            for (a0, b0), (a1, b1) in zip(pts[:-1], pts[1:]):
                if a1 - a0 < 1e-14:
                    continue
                sl = (b1 - b0) / (a1 - a0)
                for (k, w) in wo:
                    rows.append(r); cols.append(k); vals.append(sl * w)
                for (k, w) in wi:
                    rows.append(r); cols.append(nu + k); vals.append(-w)
                rhs.append(-b0 + sl * a0); r += 1
    Aub = csr_matrix((vals, (rows, cols)), shape=(r, nu + nv))
    res = linprog(np.concatenate([wu, wv]), A_ub=Aub, b_ub=np.array(rhs), bounds=[(0, None)] * (nu + nv), method='highs')
    if not res.success:
        raise RuntimeError(res.message)
    return res.x[:nu], res.x[nu:]
