"""RIG-COND (copied into rig3f by RIG-FAST; share_plan takes N, so jets of order N > 2 work): order-K Taylor-model enclosures of the background's fields on arbitrary cell LISTS (cells.py has tensor-
product blocks only).  Same construction as cells.enclose_tmk_tp (local Chebyshev re-expansion in arb, rounded
outward; the terms of total degree <= K exactly as monomials, the rest and every radius into the remainder), per cell.
cells: array (nc, 3, 2) of [lo, hi] in (t, sigma, x), endpoints on the 2^-24 grid (exact centres and half-widths)."""
import numpy as np
import ball as BL
from ball import U, ETA
import bjet as BJ
import cells as CL
import tmk as TK


def monomial_index(Kk):
    """the order of the monomials in a TMK of order Kk (as cells.enclose_tmk_tp reads it)"""
    return TK._tables(Kk)[0]


def enclose_tmk_list(bg, k, a, cells, M=(8, 8, 7), batch=256):
    Kk = TK.K
    idx = monomial_index(Kk)
    Cd = bg.dcoef(k, a)
    nt, ns, nx = Cd.shape
    nc = len(cells)
    T0, T1, T2 = CL._cheb2mono(M[0], Kk), CL._cheb2mono(M[1], Kk), CL._cheb2mono(M[2], Kk)
    mi, ni, li = np.meshgrid(np.arange(M[0]), np.arange(M[1]), np.arange(M[2]), indexing='ij')
    mask = (mi + ni + li) <= Kk
    c = np.zeros((len(idx), nc)); rad = np.zeros(nc)
    cnt = M[0] * M[1] * M[2]
    for b0 in range(0, nc, batch):
        cb = cells[b0:b0 + batch]
        Bt = BL.stack([CL.remat_c(lo, hi, nt - 1, M[0]) for lo, hi in cb[:, 0]])
        Bs = BL.stack([CL.remat_c(lo, hi, ns - 1, M[1]) for lo, hi in cb[:, 1]])
        Bx = BL.stack([CL.remat_c(lo, hi, nx - 1, M[2]) for lo, hi in cb[:, 2]])
        D = BL.einsum('ijk,cim->cmjk', Cd, Bt)
        D = BL.einsum('cmjk,cjn->cmnk', D, Bs)
        D = BL.einsum('cmnk,ckl->cmnl', D, Bx)
        Dm, Dr = D.mid, D.rad
        DL = Dm * mask
        C3 = np.einsum('cmnl,mi,nj,lk->cijk', DL, T0, T1, T2, optimize=True)
        A3 = np.einsum('cmnl,mi,nj,lk->c', np.abs(DL), np.abs(T0), np.abs(T1), np.abs(T2), optimize=True)
        sl = slice(b0, b0 + len(cb))
        for q, al in enumerate(idx):
            c[q, sl] = C3[(slice(None),) + tuple(al)]
        hi = (np.abs(Dm) * (~mask)).sum(axis=(1, 2, 3)) + Dr.sum(axis=(1, 2, 3))
        tot = (np.abs(Dm) + Dr).sum(axis=(1, 2, 3))
        rad[sl] = hi * (1 + (cnt + 8) * U) + (cnt + 8) * U * (A3 + tot) + ETA
    return TK.TMK(c, rad)


def cell_vars(cells):
    c = 0.5 * (cells[:, :, 0] + cells[:, :, 1]); h = 0.5 * (cells[:, :, 1] - cells[:, :, 0])
    assert np.all(c - h == cells[:, :, 0]) and np.all(c + h == cells[:, :, 1]), 'cell endpoints must give exact centres'
    return [TK.var(c[:, i], h[:, i], i) for i in range(3)]


def cell_jets_tmk_list(bg, cells, N, M=(8, 8, 7)):
    """jets in (u, v, x) of the five fields over each cell of the list, coefficients order-K TMKs (TK.K) of shape (nc,);
    returns (F, (U, V, X))"""
    idx = BJ.basis(N)[0]
    t, s, x = cell_vars(cells)
    Ut = ((t + 1.0) * CL.CHART.h + CL.CHART.xa).sinh() * CL.CHART.a + (-1.0)
    Vt = (s * (CL.CHART.vb - CL.CHART.va) + (CL.CHART.va + CL.CHART.vb)) / 2.0
    tj = CL.t_of_u_jet(Ut, N); sj = CL.s_of_v_jet(Vt, N); xj = BJ.BJet.var(2, x, N)
    F = {}
    for k in CL.FIELDS:
        d = {a: enclose_tmk_list(bg, k, a, cells, M) for a in idx}
        F[k] = BJ.compose_chart(d, tj, sj, xj, N)
    return F, (Ut, Vt, x)


# ---------------- shared contractions: cells that share t-intervals and (t, sigma)-rectangles ----------------
def _uniq(rows):
    u, inv = np.unique(rows, axis=0, return_inverse=True)
    return u, inv.ravel()


def share_plan(cells, bg, M=(8, 8, 7), N=2):
    """the distinct t-intervals, sigma-intervals, x-intervals and (t, sigma)-rectangles of a cell list, with the arb
    re-expansion matrices of each distinct interval for every background degree in use.
    RIG-FAST: the matrices of the highest degree are computed first and the lower degrees are their leading rows
    (cells.remat_c); each is also kept transposed and contiguous, with its |mid|, for the matrix products below."""
    ut, it = _uniq(cells[:, 0, :]); us, is_ = _uniq(cells[:, 1, :]); ux, ix = _uniq(cells[:, 2, :])
    up_, ip = _uniq(np.column_stack([it, is_]))
    pre = dict(ut=ut, it=it, us=us, is_=is_, ux=ux, ix=ix, up=up_, ip=ip, Bt={}, Bs={}, Bx={}, mm={})
    shapes = {bg.dcoef(k, a).shape for k in CL.FIELDS for a in BJ.basis(N)[0]}
    for ax, (ivs, key, Mx) in enumerate(((ut, 'Bt', M[0]), (us, 'Bs', M[1]), (ux, 'Bx', M[2]))):
        degs = sorted({sh[ax] for sh in shapes})
        for lo, hi in ivs:
            CL.remat_c(lo, hi, degs[-1] - 1, Mx)
        for n in degs:
            pre[key][n] = BL.stack([CL.remat_c(lo, hi, n - 1, Mx) for lo, hi in ivs])
    # matrix forms: t and sigma transposed to (interval, M, n); x as (interval, n, M) with the two radius weights
    e = 2 * U
    for n, B in pre['Bt'].items():
        m = np.ascontiguousarray(B.mid.transpose(0, 2, 1)); r = np.ascontiguousarray(B.rad.transpose(0, 2, 1))
        pre['mm']['t', n] = (m, np.abs(m), r)
    for n, B in pre['Bs'].items():
        m = np.ascontiguousarray(B.mid.transpose(0, 2, 1)); r = np.ascontiguousarray(B.rad.transpose(0, 2, 1))
        pre['mm']['s', n] = (m, np.abs(m), r)
    for n, B in pre['Bx'].items():
        am = np.abs(B.mid)
        pre['mm']['x', n] = (B.mid, B.rad + (n + 2) * e * am, am + B.rad)
    return pre


def enclose_tmk_shared(bg, k, a, cells, pre, M=(8, 8, 7), tchunk=64):
    """as enclose_tmk_list (the same enclosure formula per cell; sums may associate differently, every bound is outward), with the t-contraction done once per
    distinct t-interval and the sigma-contraction once per distinct (t, sigma)-rectangle.
    RIG-FAST: each ball contraction is done with matrix products (BLAS) on contiguous arrays instead of ball.einsum;
    the radius is ball.einsum's, term for term: |A| (r_B + (n + 2) e |B|) + r_A (|B| + r_B), e = 2U, rounded up by
    ball._up(., 2n + 12) (n the length of the contraction; the bound gamma_n sum |a||b| on a dot product's error holds
    for any order of summation, with or without FMA, so BLAS's order is covered).  The t-contraction is one product
    (intervals x M0, nt) @ (nt, ns nx); the sigma-contraction a batched product per rectangle on (ns, M0 nx); the
    x-contraction a batched product per cell on (M1 M0, nx).  The axes of D come out as (n, m, l) instead of (m, n, l),
    and cells.tmk_from_D forms the Taylor model reading them in that order."""
    Kk = TK.K
    idx = monomial_index(Kk)
    Cd = bg.dcoef(k, a)
    nt, ns, nx = Cd.shape
    M0, M1, M2 = M
    e = 2 * U
    Btm, Bta, Btr = pre['mm']['t', nt]; Bsm, Bsa, Bsr = pre['mm']['s', ns]; Bxm, Bxw1, Bxw2 = pre['mm']['x', nx]
    up_, ip, ix = pre['up'], pre['ip'], pre['ix']
    # t: Dt[u, m, (j, k)] = sum_i Bt[u, i, m] Cd[i, j, k]
    C2m = Cd.mid.reshape(nt, ns * nx); C2a = np.abs(C2m); C2r = Cd.rad.reshape(nt, ns * nx)
    W1 = C2r + (nt + 2) * e * C2a; W2 = C2a + C2r
    nP = len(up_)
    Pm = np.empty((nP, M1, M0, nx)); Pr = np.empty((nP, M1, M0, nx))
    nu = len(pre['ut'])
    for u0 in range(0, nu, tchunk):
        u1 = min(nu, u0 + tchunk); q = u1 - u0
        sel = np.nonzero((up_[:, 0] >= u0) & (up_[:, 0] < u1))[0]
        if len(sel) == 0: continue
        Dm = (Btm[u0:u1].reshape(q * M0, nt) @ C2m).reshape(q, M0, ns, nx)
        Dr = Bta[u0:u1].reshape(q * M0, nt) @ W1 + Btr[u0:u1].reshape(q * M0, nt) @ W2
        Dr = BL._up(Dr, 2 * nt + 12).reshape(q, M0, ns, nx)
        # sigma: for each rectangle p = (u, s): P[p, n, (m, k)] = sum_j Bs[s, j, n] Dt[u, m, j, k]
        Xm = np.ascontiguousarray(Dm.transpose(0, 2, 1, 3)).reshape(q, ns, M0 * nx)
        Xa = np.abs(Xm); Xr = np.ascontiguousarray(Dr.transpose(0, 2, 1, 3)).reshape(q, ns, M0 * nx)
        X1 = Xr + (ns + 2) * e * Xa; X2 = Xa + Xr
        g = up_[sel, 0] - u0; sg = up_[sel, 1]
        Pm[sel] = np.matmul(Bsm[sg], Xm[g]).reshape(len(sel), M1, M0, nx)
        pr = np.matmul(Bsa[sg], X1[g]) + np.matmul(Bsr[sg], X2[g])
        Pr[sel] = BL._up(pr, 2 * ns + 12).reshape(len(sel), M1, M0, nx)
    # x: D[c, (n, m), l] = sum_k P[ip[c], n, m, k] Bx[ix[c], k, l]
    Pm2 = Pm.reshape(nP, M1 * M0, nx); Pr2 = Pr.reshape(nP, M1 * M0, nx)
    Pa2 = np.abs(Pm2)
    Dm = np.matmul(Pm2[ip], Bxm[ix])
    Dr = np.matmul(Pa2[ip], Bxw1[ix]) + np.matmul(Pr2[ip], Bxw2[ix])
    Dr = BL._up(Dr, 2 * nx + 12)
    c, rad = CL.tmk_from_D(Dm.reshape(len(cells), -1), Dr.reshape(len(cells), -1), M, Kk, 'nml')   # columns (n, m, l)
    return TK.TMK(c, rad)


def cell_jets_tmk_shared(bg, cells, N, M=(8, 8, 7)):
    """cell_jets_tmk_list with shared contractions (the same enclosures up to rounding inside the radii; cost per distinct interval, not per cell)"""
    idx = BJ.basis(N)[0]
    pre = share_plan(cells, bg, M, N)
    t, s, x = cell_vars(cells)
    Ut = ((t + 1.0) * CL.CHART.h + CL.CHART.xa).sinh() * CL.CHART.a + (-1.0)
    Vt = (s * (CL.CHART.vb - CL.CHART.va) + (CL.CHART.va + CL.CHART.vb)) / 2.0
    tj = CL.t_of_u_jet(Ut, N); sj = CL.s_of_v_jet(Vt, N); xj = BJ.BJet.var(2, x, N)
    F = {}
    for k in CL.FIELDS:
        d = {a: enclose_tmk_shared(bg, k, a, cells, pre, M) for a in idx}
        F[k] = BJ.compose_chart(d, tj, sj, xj, N)
    return F, (Ut, Vt, x)
