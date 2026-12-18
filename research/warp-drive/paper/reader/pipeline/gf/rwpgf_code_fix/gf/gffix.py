"""WP-GF: the partition-of-unity weights of production's g-hat taken EXACTLY zero where they are identically zero.

The defect (WP-GF report, section 1).  prodbg.ProdBackground.cell_jets blends, on a cell of element (i, j), the
neighbour polynomials G_i'j' with the weights chi_i' psi_j', chi_l = Phi_(l-1) - Phi_l (Phi_0 = 1, Phi_n = 0), and keeps
a neighbour wherever its weight's Taylor model is not identically zero (nz_cells).  Where Phi_l = 1 on the whole cell,
phi_jet returns the exact constant 1 (rad 0), but chi = 1 - Phi is formed as Phi * (-1.0) + 1.0 in TMK arithmetic,
whose error model adds 2U sum|c| = 2^-52 to the radius of the product by -1.0 although every operation is exact.  The
weight is then 0 +- 2.2e-16 instead of 0, nz_cells keeps the neighbour, and the neighbour's polynomial is re-expanded
on the cell mapped into ITS chart, far outside that element's box (sigma' up to 2.70, t' up to 2.73), where a Chebyshev
series of degree 104-136 is astronomically large.  2.2e-16 times that is a radius of order 1e-4 to 1e+6 in the fields:
the enclosure stays valid but is inflated, and where it reaches R ~ 0 the reciprocal of R^2 refuses the cell.

The fix: in this copy of cell_jets, a neighbour is dropped on a cell where its weight is identically zero there, decided
from the same outward-rounded hulls phi_jet uses (Phi_l == 0 where hi <= 0, Phi_l == 1 where lo >= 1), not from the
weight's Taylor model.  Proof that the result still encloses g-hat's jets at every point of the cell: on such a cell
Phi_(l-1) and Phi_l are the same constant (0 or 1) at every point (the hull contains s at every point, and Phi = 0 on
s <= 0, 1 on s >= 1, def:appc-pou), so chi_l = 0 there, with all its derivatives (Phi is C-infinity and flat on both
sides: Phi^(k) = 0 for s <= 0 and s >= 1, k >= 1); the term chi psi (G_i'j' - G_ij) is then the zero function on the
cell (G_i'j' is a polynomial, finite everywhere) and its jet is exactly 0.  Dropping it leaves P = G_ij + the sum of
the other terms, which is what the original computes for that term up to its spurious radius.  Everything else is the
original code, line for line (selftest_gf.py checks the copy against prodbg's source).  On a cell where no weight is
identically zero but inexact, the set of neighbours and every operation are the original's, so the jets are the same
floats (same batch composition: neighbour sets per cell are equal, so every array is computed the same way).

Use: install('all') makes every ProdBackground use the fixed cell_jets in this process; install('off') restores the
original.  fixed() is a context manager for one call.  prodbg must be the copy this was made from (md5 0cb8e30e)."""
import os, sys, time, hashlib, contextlib
import numpy as np

PRODBG_MD5 = '0cb8e30eaf989b55a3b7b0cb1e7dcd11'
_ORIG = {}


def _pb():
    import prodbg as PB
    got = hashlib.md5(open(PB.__file__, 'rb').read()).hexdigest()
    if got != PRODBG_MD5:
        raise SystemExit('gffix: prodbg.py has md5 %s; this fix was made for %s' % (got, PRODBG_MD5))
    return PB


class Refused(Exception):
    """a cell the fixed engine cannot bound at the deepest split allowed: its element is not written"""


def phi_const(sT):
    """per cell: 0.0 where Phi(s) == 0 on the whole cell, 1.0 where Phi(s) == 1, nan elsewhere (phi_jet's own masks)"""
    rho, lo, hi = sT._hull3()
    out = np.full(len(lo), np.nan)
    out[hi <= 0] = 0.0
    out[lo >= 1] = 1.0
    return out


def chi_zero(K, l, n, nc):
    """cells (of nc) where chi_l = Phi_(l-1) - Phi_l is identically zero (K[l]: phi_const of Phi_l; Phi_0 = 1, Phi_n = 0)"""
    if l - 1 == 0 and l == n:                     # no strip in this direction: chi_1 = 1
        return np.zeros(nc, bool)
    a = np.ones(nc) if l - 1 == 0 else np.asarray(K[l - 1], float)
    b = np.zeros(nc) if l == n else np.asarray(K[l], float)
    return np.isfinite(a) & np.isfinite(b) & (a == b)


def cell_jets_gf(self, cells, N, M=(8, 8, 7)):
    PB = sys.modules['prodbg']                                                                          # GF
    LAYOUTS, VLAY, C3, BJet, qball, A_Q, FIELDS = PB.LAYOUTS, PB.VLAY, PB.C3, PB.BJet, PB.qball, PB.A_Q, PB.FIELDS  # GF
    phi_jet, nz_cells, seed_jets, MUTANT = PB.phi_jet, PB.nz_cells, PB.seed_jets, PB.MUTANT                    # GF
    t0 = time.process_time()
    cells = np.asarray(cells, float)
    nc = len(cells)
    L = LAYOUTS[self.case.lay]; E = self.E
    t, s, x = C3.cell_vars(cells)
    XI = qball(E['m'])
    XI = t * qball(E['h']) + qball(E['m'])
    Ut = XI.sinh() * qball(A_Q) + (-1.0)
    Vt = s * qball(E['hv']) + qball(E['mv'])
    uj = BJet.var(0, Ut, N); vj = BJet.var(1, Vt, N); xj = BJet.var(2, x, N)
    w = (uj + 1.0) * (-500.0)
    xij = -((w + (w * w + 1.0).sqrt()).log())
    tj, sj = self.chart_jets(self.i, self.j, xij, vj)
    P = self.poly_own(cells, N, M, tj, sj, xj)
    G0 = {k: BJet(P[k].c.copy(), N) for k in FIELDS}             # G_ij on the cells, kept apart from the sum P
    t1 = time.process_time()
    # the partition: Phi_l in xi (l = 1..nxi-1) and in v
    Phx = [None]
    Kx = [None]                                                  # GF: Kx, Kv the exact constants of Phi_l per cell
    for l in range(1, len(L['c']) + 1):
        cl, d = L['c'][l - 1], L['d']
        sT = (XI + qball(-(cl - d))) * qball(1 / (2 * d))
        sJ = (xij + qball(-(cl - d))) * qball(1 / (2 * d))
        Phx.append(phi_jet(sT, sJ, N))
        Kx.append(phi_const(sT))                                 # GF
    Phv = [None]
    Kv = [None]                                                  # GF
    for l in range(1, len(VLAY['c']) + 1):
        cl, d = VLAY['c'][l - 1], VLAY['d']
        sT = (Vt + qball(-(cl - d))) * qball(1 / (2 * d))
        sJ = (vj + qball(-(cl - d))) * qball(1 / (2 * d))
        Phv.append(phi_jet(sT, sJ, N))
        Kv.append(phi_const(sT))                                 # GF
    nxi, nv = len(L['c']) + 1, len(VLAY['c']) + 1

    def chi(Ph, l, n):
        a = None if l - 1 == 0 else Ph[l - 1]
        b = None if l == n else Ph[l]
        if a is None and b is None:
            return 'one'
        if a is None:
            return b * (-1.0) + 1.0
        if b is None:
            return a
        return a - b
    nstrip = 0
    nzero = 0                                                    # GF: the (neighbour, cell) pairs dropped
    for i2 in range(1, nxi + 1):
        for j2 in range(1, nv + 1):
            if (i2, j2) == (self.i, self.j) or MUTANT == 'noblend':
                continue
            cx, cv = chi(Phx, i2, nxi), chi(Phv, j2, nv)
            wgt = cv if isinstance(cx, str) else (cx if isinstance(cv, str) else cx * cv)
            sel = nz_cells(wgt)
            zw = (chi_zero(Kx, i2, nxi, nc) if nxi > 1 else np.zeros(nc, bool)) | (chi_zero(Kv, j2, nv, nc) if nv > 1 else np.zeros(nc, bool))  # GF
            nzero += int(np.isin(sel, np.nonzero(zw)[0]).sum())                                                                   # GF
            sel = sel[~zw[sel]]                                                                                                    # GF
            if len(sel) == 0:
                continue
            nstrip += len(sel)
            t2j, s2j = self.chart_jets(i2, j2, xij, vj, sel)
            xjs = BJet(xj.c[:, sel], N)
            G2 = self.poly_other(i2, j2, cells[sel], N, M, t2j, s2j, xjs)
            ws = BJet(wgt.c[:, sel], N)
            for k in FIELDS:
                own = BJet(G0[k].c[:, sel], N)                 # G_ij itself, not P (which holds earlier terms)
                cur = BJet(P[k].c[:, sel], N)
                P[k].c[:, sel] = (cur + ws * (G2[k] - own)).c
    t2 = time.process_time()
    Rs, Ws, info = seed_jets(Ut, Vt, uj, N)
    e = vj + (-0.5); e2 = e * e; e4 = e2 * e2
    F = {'R': Rs + e4 * P['R'], 'W': Ws + e4 * P['W'], 'm': e4 * P['m'], 'n': e4 * P['n'], 's': e4 * P['s']}
    self.diag = dict(ncells=nc, strip_cells=nstrip, t_poly=t1 - t0, t_blend=t2 - t1, t_seed=time.process_time() - t2, seed=info)
    self.diag['gf_dropped'] = nzero                              # GF
    return F, (Ut, Vt, x)


def residue_cells(bg, cells):
    """per cell, the number of neighbours whose weight is identically zero on the cell but whose Taylor model is not
    exactly zero (the cells the fix changes), and whether any neighbour is kept with a genuine weight.  Cheap: no
    polynomial is formed (the partition only)."""
    PB = _pb()
    from bjet import BJet
    cells = np.asarray(cells, float); nc = len(cells); N = 1
    L = PB.LAYOUTS[bg.case.lay]; E = bg.E; qb = PB.qball
    t, s, x = PB.C3.cell_vars(cells)
    XI = t * qb(E['h']) + qb(E['m'])
    Ut = XI.sinh() * qb(PB.A_Q) + (-1.0)
    Vt = s * qb(E['hv']) + qb(E['mv'])
    uj = BJet.var(0, Ut, N); vj = BJet.var(1, Vt, N)
    w = (uj + 1.0) * (-500.0)
    xij = -((w + (w * w + 1.0).sqrt()).log())
    Phx = [None]; Kx = [None]; Phv = [None]; Kv = [None]
    for l in range(1, len(L['c']) + 1):
        cl, d = L['c'][l - 1], L['d']
        sT = (XI + qb(-(cl - d))) * qb(1 / (2 * d)); sJ = (xij + qb(-(cl - d))) * qb(1 / (2 * d))
        Phx.append(PB.phi_jet(sT, sJ, N)); Kx.append(phi_const(sT))
    for l in range(1, len(PB.VLAY['c']) + 1):
        cl, d = PB.VLAY['c'][l - 1], PB.VLAY['d']
        sT = (Vt + qb(-(cl - d))) * qb(1 / (2 * d)); sJ = (vj + qb(-(cl - d))) * qb(1 / (2 * d))
        Phv.append(PB.phi_jet(sT, sJ, N)); Kv.append(phi_const(sT))
    nxi, nv = len(L['c']) + 1, len(PB.VLAY['c']) + 1

    def chi(Ph, l, n):
        a = None if l - 1 == 0 else Ph[l - 1]; b = None if l == n else Ph[l]
        if a is None and b is None: return 'one'
        if a is None: return b * (-1.0) + 1.0
        if b is None: return a
        return a - b
    resid = np.zeros(nc, int); genuine = np.zeros(nc, int); who = {}
    for i2 in range(1, nxi + 1):
        for j2 in range(1, nv + 1):
            if (i2, j2) == (bg.i, bg.j): continue
            cx, cv = chi(Phx, i2, nxi), chi(Phv, j2, nv)
            wgt = cv if isinstance(cx, str) else (cx if isinstance(cv, str) else cx * cv)
            nzm = np.zeros(nc, bool); nzm[PB.nz_cells(wgt)] = True
            zw = chi_zero(Kx, i2, nxi, nc) | chi_zero(Kv, j2, nv, nc)
            resid += nzm & zw; genuine += nzm & ~zw
            who[(i2, j2)] = (int((nzm & zw).sum()), int((nzm & ~zw).sum()))
    return resid, genuine, who


def install(mode):
    """'all': every ProdBackground of this process uses the fixed cell_jets; 'off': the original"""
    PB = _pb()
    if 'cell_jets' not in _ORIG:
        _ORIG['cell_jets'] = PB.ProdBackground.cell_jets
    if mode == 'all':
        PB.ProdBackground.cell_jets = cell_jets_gf
    elif mode == 'off':
        PB.ProdBackground.cell_jets = _ORIG['cell_jets']
    else:
        raise ValueError(mode)


def active():
    PB = sys.modules.get('prodbg')
    return PB is not None and PB.ProdBackground.cell_jets is cell_jets_gf


@contextlib.contextmanager
def fixed():
    was = active()
    install('all')
    try:
        yield
    finally:
        install('all' if was else 'off')
