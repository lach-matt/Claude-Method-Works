"""RIG-FAST: rig3c/cells3.py with only share_plan taking N (for timing the OLD code at jet orders N > 2).  RIG-COND: order-K Taylor-model enclosures of the background's fields on arbitrary cell LISTS (cells.py has tensor-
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
    re-expansion matrices of each distinct interval for every background degree in use"""
    ut, it = _uniq(cells[:, 0, :]); us, is_ = _uniq(cells[:, 1, :]); ux, ix = _uniq(cells[:, 2, :])
    up_, ip = _uniq(np.column_stack([it, is_]))
    pre = dict(ut=ut, it=it, us=us, is_=is_, ux=ux, ix=ix, up=up_, ip=ip, Bt={}, Bs={}, Bx={})
    shapes = {bg.dcoef(k, a).shape for k in CL.FIELDS for a in BJ.basis(N)[0]}
    for (nt, ns, nx) in shapes:
        if nt not in pre['Bt']: pre['Bt'][nt] = BL.stack([CL.remat_c(lo, hi, nt - 1, M[0]) for lo, hi in ut])
        if ns not in pre['Bs']: pre['Bs'][ns] = BL.stack([CL.remat_c(lo, hi, ns - 1, M[1]) for lo, hi in us])
        if nx not in pre['Bx']: pre['Bx'][nx] = BL.stack([CL.remat_c(lo, hi, nx - 1, M[2]) for lo, hi in ux])
    return pre


def enclose_tmk_shared(bg, k, a, cells, pre, M=(8, 8, 7), tchunk=64):
    """as enclose_tmk_list (the same enclosure formula per cell; sums may associate differently, every bound is outward), with the t-contraction done once per
    distinct t-interval and the sigma-contraction once per distinct (t, sigma)-rectangle"""
    Kk = TK.K
    idx = monomial_index(Kk)
    Cd = bg.dcoef(k, a)
    nt, ns, nx = Cd.shape
    Bt, Bs, Bx = pre['Bt'][nt], pre['Bs'][ns], pre['Bx'][nx]
    up_, ip, ix = pre['up'], pre['ip'], pre['ix']
    T0, T1, T2 = CL._cheb2mono(M[0], Kk), CL._cheb2mono(M[1], Kk), CL._cheb2mono(M[2], Kk)
    mi, ni, li = np.meshgrid(np.arange(M[0]), np.arange(M[1]), np.arange(M[2]), indexing='ij')
    mask = (mi + ni + li) <= Kk
    cnt = M[0] * M[1] * M[2]
    nP = len(up_)
    Pm = np.zeros((nP, M[0], M[1], nx)); Pr = np.zeros_like(Pm)
    nu = len(pre['ut'])
    for u0 in range(0, nu, tchunk):
        Dt = BL.einsum('ijk,uim->umjk', Cd, Bt[u0:u0 + tchunk])
        sel = np.nonzero((up_[:, 0] >= u0) & (up_[:, 0] < u0 + tchunk))[0]
        if len(sel) == 0: continue
        Dp = BL.einsum('pmjk,pjn->pmnk', Dt[up_[sel, 0] - u0], Bs[up_[sel, 1]])
        Pm[sel], Pr[sel] = Dp.mid, Dp.rad
    D = BL.einsum('cmnk,ckl->cmnl', BL.Ball(Pm[ip], Pr[ip]), Bx[ix])
    Dm, Dr = D.mid, D.rad
    DL = Dm * mask
    C3 = np.einsum('cmnl,mi,nj,lk->cijk', DL, T0, T1, T2, optimize=True)
    A3 = np.einsum('cmnl,mi,nj,lk->c', np.abs(DL), np.abs(T0), np.abs(T1), np.abs(T2), optimize=True)
    c = np.zeros((len(idx), len(cells)))
    for q, al in enumerate(idx):
        c[q] = C3[(slice(None),) + tuple(al)]
    hi = (np.abs(Dm) * (~mask)).sum(axis=(1, 2, 3)) + Dr.sum(axis=(1, 2, 3))
    tot = (np.abs(Dm) + Dr).sum(axis=(1, 2, 3))
    rad = hi * (1 + (cnt + 8) * U) + (cnt + 8) * U * (A3 + tot) + ETA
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
