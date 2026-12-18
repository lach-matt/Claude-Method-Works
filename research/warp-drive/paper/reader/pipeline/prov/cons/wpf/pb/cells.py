"""RIG-S2 (RIG-FAST version, same API): the background's fields and their derivatives enclosed on cells (and at points), outward rounded.

Background: G0's provisional approximant, F(t, sigma, x) = sum C_ijk T_i(t) T_j(sigma) T_k(x) for F in (R, m, n, W, s),
degrees (40, 48, 15), with the chart t = (arsinh((u+1)/a) - xa)/h - 1, sigma = (2v - va - vb)/(vb - va) of
g0/sources.Chart(-10, -1.1, 0.5, 3.5); the binary64 numbers C_ijk, a, xa, h, va, vb ARE the background (exact dyadics).

Cells are products of intervals in (t, sigma, x).  For an interval [c - r, c + r] the re-expansion
T_i(c + r tau) = sum_m B_im T_m(tau) is computed exactly in arb (300 bits) by the three-term recurrence, truncated to
m < M with the tail sum_(m >= M) |B_im| added to the radius of the m = 0 entry (|T_m| <= 1), and rounded outward to
balls.  The derivative tensors d^alpha F have Chebyshev coefficients from the recurrence d_(j-1) = d_(j+1) + 2j c_j in
ball arithmetic.  On a cell, d^alpha F = sum D_mnl T_m(tau) T_n(s) T_l(xi) + (tails), so its range lies in
D_000 +- (rad(D_000) + sum_(mnl != 000) |D_mnl|); at a point (r = 0) the same gives the value as a thin ball."""
import sys, os, math, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'g0'))
import sources as S0
from flint import arb, ctx
import ball as BL
from ball import Ball, U, ETA
import bjet as BJ

ctx.prec = 300
HERE = os.path.dirname(os.path.abspath(__file__))
APP = {1: os.path.join(HERE, '..', 'g0', 'appC_R528_264_40_48.npz'), 2: os.path.join(HERE, '..', 'g0', 'appC2_R528_264_40_48.npz')}
FIELDS = ('R', 'm', 'n', 'W', 's')
CHART = S0.Chart(-10.0, -1.1, 0.5, 3.5)


def a2ball(x):
    """arb -> (mid, rad) floats with rad an upper bound of |x - mid|"""
    m = float(x.mid())
    r = float((x - arb(m)).abs_upper())
    return m, r * (1 + 4 * U) + (ETA if r > 0 else 0.0)


def remat(lo, hi, n, M):
    """balls B[i, m] (i <= n, m < M) for the interval [lo, hi] (floats, exact): T_i(c + r tau) = sum_m B_im T_m(tau) +
    tail_i(tau), |tail_i| <= the radius added to B_i0.
    RIG-FAST: the same arb operations on every entry that can be nonzero, skipping those that are exactly zero (row i
    has no entries beyond m = i: T_i(c + r tau) has degree i in tau), with 2c and 2r formed once (exact doublings, so
    2c * x is the same arb operation as before); the result is identical to rig2's remat, entry for entry."""
    c = (arb(lo) + arb(hi)) / 2; r = (arb(hi) - arb(lo)) / 2
    c2 = 2 * c; r2 = 2 * r
    L = n + 1
    Z = arb(0)
    prev = [Z] * (L + 1); prev[0] = arb(1)                     # T_0
    cur = [Z] * (L + 1); cur[0] = c; cur[1] = r                # T_1
    rows = [prev[:], cur[:]]
    for i in range(1, n):
        tb = [Z] * (L + 1)                                     # tau * cur in the Chebyshev basis (cur = row i)
        tb[1] += cur[0]
        for m in range(1, i + 1):
            if cur[m] == 0:
                continue
            h = cur[m] / 2
            tb[m + 1] += h; tb[m - 1] += h
        nxt = [c2 * cur[m] + r2 * tb[m] - prev[m] for m in range(i + 2)] + [Z] * (L - i - 1)
        rows.append(nxt); prev, cur = cur, nxt
    mid = np.zeros((L, M)); rad = np.zeros((L, M))
    for i in range(L):
        row = rows[i]
        for m in range(min(M, L, i + 1)):
            mid[i, m], rad[i, m] = a2ball(row[m])
        tail = arb(0)
        for m in range(M, i + 1):
            tail += abs(row[m])
        rad[i, 0] += float(tail.upper()) * (1 + 4 * U) if M <= L else 0.0
    return Ball(mid, rad)


def _remat_rig2(lo, hi, n, M):
    """rig2's remat, kept for the identity test (t_fast)"""
    c = (arb(lo) + arb(hi)) / 2; r = (arb(hi) - arb(lo)) / 2
    L = n + 1
    prev = [arb(0)] * (L + 1); prev[0] = arb(1)                 # T_0
    cur = [arb(0)] * (L + 1); cur[0] = c; cur[1] = r            # T_1
    rows = [prev[:], cur[:]]
    for i in range(1, n):
        tb = [arb(0)] * (L + 1)                                 # tau * cur in the Chebyshev basis
        tb[1] += cur[0]
        for m in range(1, L):
            if cur[m] == 0:
                continue
            tb[m + 1] += cur[m] / 2; tb[m - 1] += cur[m] / 2
        nxt = [2 * c * cur[m] + 2 * r * tb[m] - prev[m] for m in range(L + 1)]
        rows.append(nxt); prev, cur = cur, nxt
    mid = np.zeros((L, M)); rad = np.zeros((L, M))
    for i in range(L):
        row = rows[i]
        for m in range(min(M, L)):
            mid[i, m], rad[i, m] = a2ball(row[m])
        tail = arb(0)
        for m in range(M, L + 1):
            tail += abs(row[m])
        rad[i, 0] += float(tail.upper()) * (1 + 4 * U) if M <= L else 0.0
    return Ball(mid, rad)


_RM = {}
_RMX = {}
def remat_c(lo, hi, n, M):
    """remat, cached.  RIG-FAST: the rows i <= n of remat(lo, hi, n', M) for n' > n are remat(lo, hi, n, M) exactly (row i
    is T_i's re-expansion, which has no entries beyond m = i, so the arb operations and the tails are the same), so a
    lower degree is served as a slice of the highest degree already computed for the interval"""
    k = (float(lo), float(hi), n, M)
    if k not in _RM:
        kx = (float(lo), float(hi), M)
        nx_ = _RMX.get(kx, -1)
        if nx_ > n:
            B = _RM[(kx[0], kx[1], nx_, M)]
            _RM[k] = Ball(B.mid[:n + 1].copy(), B.rad[:n + 1].copy())
        else:
            _RM[k] = remat(lo, hi, n, M)
            _RMX[kx] = n
    return _RM[k]


def chebder_ball(c, axis):
    """derivative coefficients of a ball Chebyshev tensor along axis"""
    c = c.moveaxis(axis, 0)
    n = c.shape[0] - 1
    if n == 0:
        return BL.zeros((1,) + c.shape[1:]).moveaxis(0, axis)
    d = BL.zeros((n + 1,) + c.shape[1:])
    for j in range(n, 0, -1):
        t = c[j] * float(2 * j)
        if j + 1 <= n:
            t = t + d[j + 1]
        d[j - 1] = t
    d = d[:n].copy()
    d[0] = d[0] * 0.5
    return d.moveaxis(0, axis)


class Background:
    def __init__(self, seed):
        Z = np.load(APP[seed])
        self.C = {k: Ball(Z[k].astype(float)) for k in FIELDS}
        self.deg = Z['R'].shape
        self._D = {}

    def dcoef(self, k, a):
        key = (k, tuple(a))
        if key not in self._D:
            if sum(a) == 0:
                self._D[key] = self.C[k]
            else:
                ax = next(i for i in range(3) if a[i] > 0)
                b = list(a); b[ax] -= 1
                self._D[key] = chebder_ball(self.dcoef(k, b), ax)
        return self._D[key]

    def enclose(self, k, a, tI, sI, xI, M=(8, 8, 7), point=False):
        """tensor-product cells (lists of (lo, hi)) -> Ball (nT, nS, nX) enclosing d^a F_k over each cell (point=True:
        the intervals are points and the result is the value)"""
        Cd = self.dcoef(k, a)
        nt, ns, nx = Cd.shape
        Mt, Ms, Mx = (1, 1, 1) if point else M
        Bt = BL.stack([remat_c(lo, hi, nt - 1, Mt) for lo, hi in tI])
        Bs = BL.stack([remat_c(lo, hi, ns - 1, Ms) for lo, hi in sI])
        Bx = BL.stack([remat_c(lo, hi, nx - 1, Mx) for lo, hi in xI])
        out_m = np.zeros((len(tI), len(sI), len(xI))); out_r = np.zeros_like(out_m)
        CH = max(1, 2000000 // (Mt * Ms * Mx * len(sI) * len(xI)))
        for a0 in range(0, len(tI), CH):
            D = BL.einsum('ijk,aim->amjk', Cd, Bt[a0:a0 + CH])
            D = BL.einsum('amjk,bjn->ambnk', D, Bs)
            D = BL.einsum('ambnk,ckl->ambncl', D, Bx)          # (a, m, b, n, c, l)
            c0 = D[:, 0, :, 0, :, 0]
            tot = (np.abs(D.mid) + D.rad).sum(axis=(1, 3, 5))
            cnt = Mt * Ms * Mx
            rest = tot - np.abs(c0.mid)
            rr = (rest + c0.rad) * (1 + (cnt + 6) * U) + ETA
            out_m[a0:a0 + CH] = c0.mid; out_r[a0:a0 + CH] = rr
        return Ball(out_m, out_r)


def t_of_u_jet(Uball, N, chart=CHART):
    """the jet of t(u) = (arsinh((u+1)/a) - xa)/h - 1 in (u, v, x) at u in Uball (u < -1: arsinh(z) = -log(w + sqrt(w^2+1)),
    w = -z > 0)"""
    u = BJ.BJet.var(0, Uball, N)
    w = (-(u + 1.0)) / chart.a
    xi = -((w + (w * w + 1.0).sqrt()).log())
    return (xi - chart.xa) / chart.h - 1.0


def s_of_v_jet(Vball, N, chart=CHART):
    v = BJ.BJet.var(1, Vball, N)
    return (v * 2.0 - (chart.va + chart.vb)) / (chart.vb - chart.va)


def u_of_t_ball(tb, chart=CHART):
    """u(t) = -1 + a sinh(xa + (t+1) h) for a ball t"""
    return (((BL.asball(tb) + 1.0) * chart.h + chart.xa).sinh() * chart.a) + (-1.0)


def v_of_s_ball(sb, chart=CHART):
    return (BL.asball(sb) * (chart.vb - chart.va) + (chart.va + chart.vb)) / 2.0


def cell_jets(bg, tI, sI, xI, N, M=(8, 8, 7), point=False, pre=None):
    """jets in (u, v, x) of the five fields over the tensor-product cells (or at the points): dict k -> BJet with
    coefficient balls of shape (K, nT, nS, nX)"""
    idx = BJ.basis(N)[0]
    tlo = np.array([a for a, b in tI]); thi = np.array([b for a, b in tI])
    ulo = u_of_t_ball(tlo).lower(); uhi = u_of_t_ball(thi).upper()        # u increasing in t
    Ub = BL.from_interval(ulo, uhi) if not point else u_of_t_ball(tlo)
    slo = np.array([a for a, b in sI]); shi = np.array([b for a, b in sI])
    Vb = BL.from_interval(v_of_s_ball(slo).lower(), v_of_s_ball(shi).upper()) if not point else v_of_s_ball(slo)
    xlo = np.array([a for a, b in xI]); xhi = np.array([b for a, b in xI])
    Xb = BL.from_interval(xlo, xhi) if not point else Ball(xlo)
    shp = (len(tI), len(sI), len(xI))
    Ug = Ub.reshape(-1, 1, 1).broadcast_to(shp); Vg = Vb.reshape(1, -1, 1).broadcast_to(shp); Xg = Xb.reshape(1, 1, -1).broadcast_to(shp)
    tj = t_of_u_jet(Ug, N); sj = s_of_v_jet(Vg, N); xj = BJ.BJet.var(2, Xg, N)
    F = {}
    for k in FIELDS:
        d = {a: (pre[(k, a)] if pre is not None and (k, a) in pre else bg.enclose(k, a, tI, sI, xI, M, point)) for a in idx}
        F[k] = BJ.compose_chart(d, tj, sj, xj, N)
    return F, (Ug, Vg, Xg)


def lobatto_cells(lo, hi, n):
    """n cells between Chebyshev-Lobatto points of [lo, hi] (widths shrinking towards the ends)"""
    k = np.arange(n + 1)
    p = 0.5 * (lo + hi) - 0.5 * (hi - lo) * np.cos(np.pi * k / n)
    p[0], p[-1] = lo, hi
    return [(float(p[i]), float(p[i + 1])) for i in range(n)]


# ---------------- first-order Taylor models on general cell lists ----------------
import tm as TMm
SNAP = 2.0 ** -24


def snap(x):
    return np.round(np.asarray(x, float) / SNAP) * SNAP


def enclose_tm(bg, k, a, cells, M=(8, 8, 7), batch=400):
    """cells: array (nc, 3, 2) of [lo, hi] per axis (endpoints on the 2^-24 grid, so centres and half-widths are exact).
    Returns a TM over each cell in its normalised coordinates delta = (p - centre)/halfwidth."""
    Cd = bg.dcoef(k, a)
    nt, ns, nx = Cd.shape
    nc = len(cells)
    mid = np.zeros(nc); g = np.zeros((3, nc)); rad = np.zeros(nc)
    for b0 in range(0, nc, batch):
        cb = cells[b0:b0 + batch]
        Bt = BL.stack([remat_c(lo, hi, nt - 1, M[0]) for lo, hi in cb[:, 0]])
        Bs = BL.stack([remat_c(lo, hi, ns - 1, M[1]) for lo, hi in cb[:, 1]])
        Bx = BL.stack([remat_c(lo, hi, nx - 1, M[2]) for lo, hi in cb[:, 2]])
        D = BL.einsum('ijk,cim->cmjk', Cd, Bt)
        D = BL.einsum('cmjk,cjn->cmnk', D, Bs)
        D = BL.einsum('cmnk,ckl->cmnl', D, Bx)
        d0, dt, ds, dx = D[:, 0, 0, 0], D[:, 1, 0, 0], D[:, 0, 1, 0], D[:, 0, 0, 1]
        tot = (np.abs(D.mid) + D.rad).sum(axis=(1, 2, 3))
        others = tot - (np.abs(d0.mid) + np.abs(dt.mid) + np.abs(ds.mid) + np.abs(dx.mid)) + (d0.rad + dt.rad + ds.rad + dx.rad)
        cnt = M[0] * M[1] * M[2]
        sl = slice(b0, b0 + len(cb))
        mid[sl] = d0.mid; g[0, sl] = dt.mid; g[1, sl] = ds.mid; g[2, sl] = dx.mid
        rad[sl] = np.maximum(others, 0) * (1 + (cnt + 8) * U) + 4 * U * tot + ETA
    return TMm.TM(mid, g, rad)


def cell_jets_tm(bg, cells, N, M=(8, 8, 7)):
    """jets in (u, v, x) of the five fields over each cell, coefficients first-order Taylor models in the cell's
    normalised coordinates; returns (F, (U, V, X)) with U, V, X TMs of shape (nc,)"""
    idx = BJ.basis(N)[0]
    c = 0.5 * (cells[:, :, 0] + cells[:, :, 1]); h = 0.5 * (cells[:, :, 1] - cells[:, :, 0])
    assert np.all(c - h == cells[:, :, 0]) and np.all(c + h == cells[:, :, 1]), 'cell endpoints must give exact centres'
    t = TMm.var(c[:, 0], h[:, 0], 0); s = TMm.var(c[:, 1], h[:, 1], 1); x = TMm.var(c[:, 2], h[:, 2], 2)
    Ut = ((t + 1.0) * CHART.h + CHART.xa).sinh() * CHART.a + (-1.0)
    Vt = (s * (CHART.vb - CHART.va) + (CHART.va + CHART.vb)) / 2.0
    tj = t_of_u_jet(Ut, N); sj = s_of_v_jet(Vt, N); xj = BJ.BJet.var(2, x, N)
    F = {}
    for k in FIELDS:
        d = {a: enclose_tm(bg, k, a, cells, M) for a in idx}
        F[k] = BJ.compose_chart(d, tj, sj, xj, N)
    return F, (Ut, Vt, x)


def enclose_tm_tp(bg, k, a, tI, sI, xI, M=(8, 8, 7)):
    """as enclose_tm on the tensor-product cells tI x sI x xI (interval endpoints on the 2^-24 grid), sharing the
    contractions: TM of shape (nT, nS, nX)"""
    Cd = bg.dcoef(k, a)
    nt, ns, nx = Cd.shape
    Bt = BL.stack([remat_c(lo, hi, nt - 1, M[0]) for lo, hi in tI])
    Bs = BL.stack([remat_c(lo, hi, ns - 1, M[1]) for lo, hi in sI])
    Bx = BL.stack([remat_c(lo, hi, nx - 1, M[2]) for lo, hi in xI])
    shp = (len(tI), len(sI), len(xI))
    mid = np.zeros(shp); g = np.zeros((3,) + shp); rad = np.zeros(shp)
    CH = max(1, 2000000 // (M[0] * M[1] * M[2] * len(sI) * len(xI)))
    cnt = M[0] * M[1] * M[2]
    for a0 in range(0, len(tI), CH):
        D = BL.einsum('ijk,aim->amjk', Cd, Bt[a0:a0 + CH])
        D = BL.einsum('amjk,bjn->ambnk', D, Bs)
        D = BL.einsum('ambnk,ckl->ambncl', D, Bx)
        d0, dt, ds, dx = D[:, 0, :, 0, :, 0], D[:, 1, :, 0, :, 0], D[:, 0, :, 1, :, 0], D[:, 0, :, 0, :, 1]
        tot = (np.abs(D.mid) + D.rad).sum(axis=(1, 3, 5))
        others = tot - (np.abs(d0.mid) + np.abs(dt.mid) + np.abs(ds.mid) + np.abs(dx.mid)) + (d0.rad + dt.rad + ds.rad + dx.rad)
        sl = slice(a0, a0 + CH)
        mid[sl] = d0.mid; g[0, sl] = dt.mid; g[1, sl] = ds.mid; g[2, sl] = dx.mid
        rad[sl] = np.maximum(others, 0) * (1 + (cnt + 8) * U) + 4 * U * tot + ETA
    return TMm.TM(mid, g, rad)


def cell_jets_tm_tp(bg, tI, sI, xI, N, M=(8, 8, 7)):
    """cell_jets_tm on tensor-product cells; TMs of shape (nT, nS, nX)"""
    idx = BJ.basis(N)[0]
    shp = (len(tI), len(sI), len(xI))
    def cv(I, i):
        lo = np.array([p for p, q in I]); hi = np.array([q for p, q in I])
        c = 0.5 * (lo + hi); h = 0.5 * (hi - lo)
        assert np.all(c - h == lo) and np.all(c + h == hi), 'interval endpoints must give exact centres'
        sh = [1, 1, 1]; sh[i] = -1
        v = TMm.var(c, h, i).reshape(tuple(sh))
        return v.broadcast_to(shp)
    t = cv(tI, 0); s = cv(sI, 1); x = cv(xI, 2)
    Ut = ((t + 1.0) * CHART.h + CHART.xa).sinh() * CHART.a + (-1.0)
    Vt = (s * (CHART.vb - CHART.va) + (CHART.va + CHART.vb)) / 2.0
    tj = t_of_u_jet(Ut, N); sj = s_of_v_jet(Vt, N); xj = BJ.BJet.var(2, x, N)
    F = {}
    for k in FIELDS:
        d = {a: enclose_tm_tp(bg, k, a, tI, sI, xI, M) for a in idx}
        F[k] = BJ.compose_chart(d, tj, sj, xj, N)
    return F, (Ut, Vt, x)


# ---------------- Taylor models of order K (tmk.py) on tensor-product cells ----------------
import tmk as TK


def _cheb2mono(M, K):
    """T[m, j]: coefficient of tau^j in T_m(tau), m < M, j <= K (integers, exact in binary64)"""
    T = np.zeros((max(M, 2), max(M, K + 1) + 1))
    T[0, 0] = 1.0; T[1, 1] = 1.0
    for m in range(2, M):
        T[m, 1:] = 2 * T[m - 1, :-1]; T[m] -= T[m - 2]
    return T[:M, :K + 1]


_POST = {}
def _post_tables(M, Kk, order):
    """for D with its polynomial axes flattened in the given order ('mnl' = (t, sigma, x), or 'nml'): TQ[p, q] the
    coefficient of the monomial idx[q] (|idx[q]| <= K) contributed by the masked term p (m + n + l <= K):
    T0[m, i] T1[n, j] T2[l, k], exact integers; WZ[p] = (mask w0[m] w1[n] w2[l], not mask, 1), w the row sums of |T|"""
    key = (M, Kk, order)
    if key not in _POST:
        idx = TK._tables(Kk)[0]
        T = [_cheb2mono(M[0], Kk), _cheb2mono(M[1], Kk), _cheb2mono(M[2], Kk)]
        w = [np.abs(t).sum(1) for t in T]
        ax = {'m': 0, 'n': 1, 'l': 2}
        dims = [M[ax[ch]] for ch in order]
        g = np.meshgrid(*[np.arange(d) for d in dims], indexing='ij')
        e = {ch: g[i].ravel() for i, ch in enumerate(order)}           # e['m'] = the t-degree of each flattened term
        mm, nn, ll = e['m'], e['n'], e['l']
        mask = (mm + nn + ll) <= Kk
        TQ = np.zeros((len(mm), len(idx)))
        for q, (i, j, k) in enumerate(idx):
            TQ[:, q] = mask * T[0][mm, i] * T[1][nn, j] * T[2][ll, k]
        WZ = np.stack([mask * w[0][mm] * w[1][nn] * w[2][ll], (~mask).astype(float), np.ones(len(mm))], axis=1)
        assert np.all(np.abs(TQ) < 2.0 ** 50) and np.all(WZ < 2.0 ** 50)          # exact integers
        _POST[key] = (TQ, WZ)
    return _POST[key]


def tmk_from_D(Dm2, Dr2, M, Kk, order):
    """the order-K Taylor model of each cell from its local Chebyshev coefficients D (balls; rows = cells, columns = the
    flattened polynomial axes in `order`): c = the monomials of the terms of degree <= K, exactly as rig2's
    enclose_tmk_tp forms them (C3 = sum DL T0 T1 T2), and the same radius
        rad = hi (1 + (cnt + 8)U) + (cnt + 8)U (A3 + tot) + ETA,  hi = sum_(not mask)|D| + sum rad(D),
        tot = sum |D| + sum rad(D),  A3 = sum_(mask) |D| w0 w1 w2.
    RIG-FAST: the four sums and the monomial extraction are two matrix products (TQ and WZ, exact integer tables); each
    output is a sum of at most cnt products, whose error gamma_cnt sum|D||TQ| <= gamma_cnt A3 (|TQ| <= mask w0 w1 w2
    entrywise), covered by (cnt + 8)U A3 for any order of summation (E1); the computed A3, hi, tot are float sums of
    nonnegative terms, low by at most gamma_(cnt+1) relative, covered by the same factors."""
    TQ, WZ = _post_tables(M, Kk, order)
    cnt = M[0] * M[1] * M[2]
    C = Dm2 @ TQ                                       # (cells, KC)
    Z = np.abs(Dm2) @ WZ                               # A3, sum_(not mask)|D|, sum|D|
    rs = Dr2.sum(axis=1)
    hi = Z[:, 1] + rs
    tot = Z[:, 2] + rs
    rad = hi * (1 + (cnt + 8) * U) + (cnt + 8) * U * (Z[:, 0] + tot) + ETA
    return np.ascontiguousarray(C.T), rad


def _mmrad(La, Lr, Rm, Rr, n, e=2 * U):
    """the radius of the ball matrix product L @ R (L = (mid, |mid| = La, rad = Lr), R = (Rm, Rr)), as ball.einsum forms
    it: |L| (r_R + (n + 2) e |R|) + r_L (|R| + r_R), rounded up by ball._up(., 2n + 12); n = the contraction length"""
    Ra = np.abs(Rm)
    return BL._up(La @ (Rr + (n + 2) * e * Ra) + Lr @ (Ra + Rr), 2 * n + 12)


def enclose_tmk_tp(bg, k, a, tI, sI, xI, M=(8, 8, 7)):
    """d^a F_k over the tensor-product cells as order-K Taylor models (TK.K) in each cell's normalised coordinates: the
    local Chebyshev re-expansion's terms of total degree <= K exactly as monomials, the others and every radius into rad.
    RIG-FAST: the three ball contractions are matrix products on contiguous arrays (t: (A M0, nt) @ (nt, ns nx);
    sigma: (B M1, ns) @ (ns, A M0 nx); x: (B M1 A M0, nx) @ (nx, C M2)), each with ball.einsum's radius (_mmrad), and
    the Taylor model is formed by tmk_from_D; the enclosure formula is rig2's."""
    Kk = TK.K
    Cd = bg.dcoef(k, a)
    nt, ns, nx = Cd.shape
    M0, M1, M2 = M
    Bt = BL.stack([remat_c(lo, hi, nt - 1, M0) for lo, hi in tI])
    Bs = BL.stack([remat_c(lo, hi, ns - 1, M1) for lo, hi in sI])
    Bx = BL.stack([remat_c(lo, hi, nx - 1, M2) for lo, hi in xI])
    A, B, C = len(tI), len(sI), len(xI)
    idx = TK._tables(Kk)[0]
    c = np.zeros((len(idx), A, B, C)); rad = np.zeros((A, B, C))
    CH = max(1, 2000000 // (M0 * M1 * M2 * B * C))
    # sigma and x operands, shared by every chunk
    BsL = Bs.mid.transpose(0, 2, 1).reshape(B * M1, ns); BsLa = np.abs(BsL); BsLr = Bs.rad.transpose(0, 2, 1).reshape(B * M1, ns)
    BxR = np.ascontiguousarray(Bx.mid.transpose(1, 0, 2)).reshape(nx, C * M2)
    BxRr = np.ascontiguousarray(Bx.rad.transpose(1, 0, 2)).reshape(nx, C * M2)
    C2m = Cd.mid.reshape(nt, ns * nx); C2r = Cd.rad.reshape(nt, ns * nx)
    for a0 in range(0, A, CH):
        a1 = min(A, a0 + CH); q = a1 - a0
        # t: D1[a, m, j, k] = sum_i Bt[a, i, m] Cd[i, j, k]
        L = np.ascontiguousarray(Bt.mid[a0:a1].transpose(0, 2, 1)).reshape(q * M0, nt)
        Lr = np.ascontiguousarray(Bt.rad[a0:a1].transpose(0, 2, 1)).reshape(q * M0, nt)
        D1m = L @ C2m; D1r = _mmrad(np.abs(L), Lr, C2m, C2r, nt)
        # sigma: D2[b, n, a, m, k] = sum_j Bs[b, j, n] D1[a, m, j, k]
        R = np.ascontiguousarray(D1m.reshape(q, M0, ns, nx).transpose(2, 0, 1, 3)).reshape(ns, q * M0 * nx)
        Rr = np.ascontiguousarray(D1r.reshape(q, M0, ns, nx).transpose(2, 0, 1, 3)).reshape(ns, q * M0 * nx)
        D2m = BsL @ R; D2r = _mmrad(BsLa, BsLr, R, Rr, ns)
        # x: D3[b, n, a, m, c, l] = sum_k D2[b, n, a, m, k] Bx[c, k, l]
        L2 = D2m.reshape(B * M1 * q * M0, nx); L2r = D2r.reshape(B * M1 * q * M0, nx)
        D3m = L2 @ BxR; D3r = _mmrad(np.abs(L2), L2r, BxR, BxRr, nx)
        # cells (a, b, c) by rows, the polynomial axes (m, n, l) by columns
        Dm2 = np.ascontiguousarray(D3m.reshape(B, M1, q, M0, C, M2).transpose(2, 0, 4, 3, 1, 5)).reshape(q * B * C, M0 * M1 * M2)
        Dr2 = np.ascontiguousarray(D3r.reshape(B, M1, q, M0, C, M2).transpose(2, 0, 4, 3, 1, 5)).reshape(q * B * C, M0 * M1 * M2)
        cq, rq = tmk_from_D(Dm2, Dr2, M, Kk, 'mnl')
        c[:, a0:a1] = cq.reshape(len(idx), q, B, C); rad[a0:a1] = rq.reshape(q, B, C)
    return TK.TMK(c, rad)


def cell_jets_tmk_tp(bg, tI, sI, xI, N, M=(8, 8, 7)):
    """jets in (u, v, x) of the five fields over tensor-product cells, coefficients order-K Taylor models (TK.K);
    returns (F, (U, V, X)), TMKs of shape (nT, nS, nX).
    RIG-FAST: t, u(t) and the jet of t(u) are formed on shape (nT, 1, 1) (sigma on (1, nS, 1), x on (1, 1, nX)) and
    broadcast in the composition: the same operations on the same numbers, once per interval instead of per cell."""
    idx = BJ.basis(N)[0]
    shp = (len(tI), len(sI), len(xI))
    def cv(I, i):
        lo = np.array([p for p, q in I]); hi = np.array([q for p, q in I])
        c = 0.5 * (lo + hi); h = 0.5 * (hi - lo)
        assert np.all(c - h == lo) and np.all(c + h == hi), 'interval endpoints must give exact centres'
        sh = [1, 1, 1]; sh[i] = -1
        return TK.var(c, h, i).reshape(tuple(sh))
    t = cv(tI, 0); s = cv(sI, 1); x = cv(xI, 2)
    Ut = ((t + 1.0) * CHART.h + CHART.xa).sinh() * CHART.a + (-1.0)
    Vt = (s * (CHART.vb - CHART.va) + (CHART.va + CHART.vb)) / 2.0
    tj = t_of_u_jet(Ut, N); sj = s_of_v_jet(Vt, N); xj = BJ.BJet.var(2, x, N)
    F = {}
    D = enclose_tmk_tp_all(bg, idx, tI, sI, xI, M)
    for k in FIELDS:
        F[k] = BJ.compose_chart({a: D[(k, a)] for a in idx}, tj, sj, xj, N)
    return F, (Ut.broadcast_to(shp), Vt.broadcast_to(shp), x.broadcast_to(shp))


def enclose_tmk_tp_all(bg, alphas, tI, sI, xI, M=(8, 8, 7)):
    """enclose_tmk_tp for every field and every alpha in alphas: dict (k, alpha) -> TMK (nT, nS, nX)"""
    shapes = [bg.dcoef(k, a).shape for k in FIELDS for a in alphas]
    for ax, (I, Mx) in enumerate(((tI, M[0]), (sI, M[1]), (xI, M[2]))):      # highest degree first (remat_c slices)
        nmax = max(sh[ax] for sh in shapes)
        for lo, hi in I:
            remat_c(lo, hi, nmax - 1, Mx)
    return {(k, a): enclose_tmk_tp(bg, k, a, tI, sI, xI, M) for k in FIELDS for a in alphas}
