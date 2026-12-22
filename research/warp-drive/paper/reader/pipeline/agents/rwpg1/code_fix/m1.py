"""WP-G1 m1 adapter (SCOPE-P section 7.3 task 5, R-WP-PROV m1): G's per-cell inputs formed by their producers on G's own
cells, behind SLAB-G's provider interface (lib/provider.py: names, cell, corners, scalar, rates, label, labels).

M1Provider(base, table, ...) wraps G's base provider -- SLAB-G's stub (GridFloatProvider, x at the evaluator's 15 Gauss
nodes) or WP-PROV2's SlabStore (the store's letters on the store's x pieces, the stub elsewhere) -- and serves, per G cell
and per x node or x piece of the base, the names the producers can form:

  zfr        the frame sup z (PORT-B sup_s1_A_o1.npz 'zfr' upper end, PROVED), max over the order-1 boxes meeting the cell
  f2o, f2i   the f port (fport.py): f_2 of 87:5826, the branch of lem:tl5-hfv-conv (87:6394-6400) decided per cell by
             outward bounds, and the j-forms of lem:tl5-hfj-conv (87:9236-9244, used by the closing at 9271) with
             n = min(zb/c, 1).  Inputs: c = (1 - u^-2)/2 exact on the cell's polygon, Om = |T|/(2 sqrt c) (|T| = 2 sqrt(c)
             Om, def:tl5-hf-frame, 87:4562) with |T| in PORT-B's nT enclosure, the weights zb, z (weights.py; a CHOICE,
             enclosed).  PROVED for that choice of weights.
  f0, f1     87:5825-5826: kap0/c + (1/2)|T| ||C_(.0)|| (1/zb + 1/c) and kap0 + (1/2)|T| ||C_(.0)||, kap0 from PORT-B's
             pi2_s1_A.npz (PROVED), ||C_(.0)|| from c0prod.py's table where the table covers the cell (PROVED); where it
             does not, f0, f1 are the base's (FLOAT) and the fall-back is counted.
  C1, krec, CP0  (optional) from a per-box table of WPF's EntryAleph.terms2 with the store's letters (C1L2, krec_Pi1L2,
             CP0_Pi1), served where the table's boxes cover the cell; otherwise the base's (FLOAT), counted.
  unit inputs (mode 'unit'): xpsiq = 0, C1r = 1, krecr = k2 = 0, C10 = 1, krec0 = 0, CP00 = 0, so that WPP's products give
             C_(P,rho)^v = C_(P,0)^v = 1, K_rho = K_0 = k_B and b_ro = b_0o = f0 + f2o K^D(1, k_B): G's own factor of R_rho
             and R_0, with C_(inf,rho), C_(inf,0) (F's side) taken out (rowc.py).

Every other name, scalar and rate is the base's.  A cell's polygon (C.dom.polygon) bounds the (u, v) region (as
SlabStore does); a cell no order-1 box meets (outside D^kappa) takes the base's values, counted.  corners() (refinement
only, never a bound) returns the base's corners where the base has the name, else the cell's upper end at the corners.

Box lookup: PORT-B's order-1 boxes are closed boxes in the chart (t, sigma, x) partitioning D^kappa x [-1, 1]
(selftest S0 checks the volume and containment); the chart maps u -> t (increasing; float, widened 1e-12 relative and
1e-15 absolute) and v -> sigma = (2v - 4)/3 (exact).  For each cell and x interval [a, b] (a node: a = b) the value
served is the max (upper ends) or min (lower ends) over the boxes meeting [t0, t1] x [s0, s1] x [a, b]."""
import os, sys, hashlib, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fport as FP           # noqa: E402
import weights as WT         # noqa: E402

DATA = os.path.join(HERE, '..', 'data')
O1 = os.path.join(DATA, 'sup_s1_A_o1.npz')
PI2 = os.path.join(DATA, 'pi2_s1_A.npz')
MD5 = {'sup_s1_A_o1.npz': 'fe9cfe91', 'pi2_s1_A.npz': 'd77e61ca'}       # prefixes, data/SOURCE.md5 holds the full sums

CH_A = None


def md5(fn):
    return hashlib.md5(open(fn, 'rb').read()).hexdigest()


def _chart():
    global CH_A
    if CH_A is None:
        sys.path.insert(0, os.path.join(HERE, 'g0'))
        import sources as S0
        CH_A = S0.Chart(-10.0, -1.1, 0.5, 3.5)
    return CH_A


def t_lo_hi(u0, u1):
    """an enclosure of t(u) over [u0, u1] (t increasing in u): float, widened 1e-12 relative + 1e-15"""
    ch = _chart()
    t = lambda u: (np.arcsinh((np.asarray(u, float) + 1) / ch.a) - ch.xa) / ch.h - 1
    a, b = t(u0), t(u1)
    return a - 1e-12 * np.abs(a) - 1e-15, b + 1e-12 * np.abs(b) + 1e-15


def s_lo_hi(v0, v1):
    v0 = np.asarray(v0, float); v1 = np.asarray(v1, float)
    return (2 * v0 - 4) / 3 - 1e-15, (2 * v1 - 4) / 3 + 1e-15


def c_iv(u0, u1):
    """c = (1 - u^-2)/2 on [u0, u1] subset (-inf, -1): decreasing in u, so [c(u1), c(u0)], outward"""
    lo = FP.dn(FP.dn(0.5 * (1 - 1 / (np.asarray(u1, float) ** 2))))
    hi = FP.up(FP.up(0.5 * (1 - 1 / (np.asarray(u0, float) ** 2))))
    return FP.IV(lo, hi)


class BoxTable:
    """per-box values on PORT-B's order-1 cover: kap0 (up), nT (lo, up), zfr (up), and optional extra columns"""
    def __init__(self, o1=O1, pi2=PI2, c0=None, extra=None):
        z1 = np.load(o1); zp = np.load(pi2)
        self.src = {os.path.basename(o1): md5(o1), os.path.basename(pi2): md5(pi2)}
        b = np.asarray(z1['boxes'], float)
        assert np.array_equal(b, np.asarray(zp['boxes'], float)), 'o1 and pi2 on different boxes'
        names = [str(x) for x in z1['names']]
        self.b = b
        self.col = dict(kap0_up=np.asarray(zp['kap0_up'], float),
                        nT_up=np.asarray(z1['up'][names.index('nT')], float),
                        nT_lo=np.asarray(z1['lo'][names.index('nT')], float),
                        zfr_up=np.asarray(z1['up'][names.index('zfr')], float))
        if c0 is not None:                                       # c0prod table on the same boxes
            zc = np.load(c0)
            assert np.array_equal(np.asarray(zc['boxes'], float), b), 'C0 table on other boxes'
            assert 'src' in zc.files and ("'o1': '%s'" % md5(o1)) in str(zc['src']), \
                'C0 table made on another order-1 table (R-WP-G1)'
            self.col['C0_up'] = np.asarray(zc['C0_up'], float)  # NaN where not computed
            self.src[os.path.basename(c0)] = md5(c0)
        self.extra = None
        if extra is not None:                                    # (boxes (k, 3, 2), {name: (k,) upper ends}, label, path)
            eb, ev, el, ep = extra
            self.extra = (np.asarray(eb, float), {k: np.asarray(v, float) for k, v in ev.items()}, el)
            self.src[os.path.basename(ep)] = md5(ep)
        # group by t-interval for the lookup
        self.order = np.argsort(b[:, 0, 0], kind='stable')
        self.t0s = b[self.order, 0, 0]
        self.tmaxw = float(np.max(b[:, 0, 1] - b[:, 0, 0]))

    def meet(self, T0, T1, S0, S1):
        """indices of boxes meeting [T0, T1] x [S0, S1] (closed)"""
        b = self.b
        hi = np.searchsorted(self.t0s, T1, side='right')
        lo = np.searchsorted(self.t0s, T0 - self.tmaxw - 1e-12, side='left')
        cand = self.order[lo:hi]
        m = (b[cand, 0, 1] >= T0) & (b[cand, 1, 0] <= S1) & (b[cand, 1, 1] >= S0)
        return cand[m]

    @staticmethod
    def xmask(bx, xs):
        """(len(bx), m) boxes meeting each x interval"""
        a = np.array([p[0] for p in xs]); c = np.array([p[1] for p in xs])
        return (bx[:, 2, 0][:, None] <= c[None, :]) & (bx[:, 2, 1][:, None] >= a[None, :])


class M1Provider:
    SERVE = ('zfr', 'f2o', 'f2i', 'f0', 'f1')
    UNIT = dict(xpsiq=0.0, C1r=1.0, krecr=0.0, k2=0.0, C10=1.0, krec0=0.0, CP00=0.0)

    def __init__(self, base, table, xs=None, f2form='j', nrule='zb/c', mode='plain', serve=None, check_cover=True):
        """base: G's provider; table: BoxTable; xs: the x intervals of the base's last axis (default: the base's
        pieces if it has them, else the evaluator's 15 Gauss nodes as points); f2form 'j' (lem:tl5-hfj-conv) or 'branch'
        (lem:tl5-hfv-conv alone); mode 'plain' or 'unit' (see the module text)."""
        from slabg import IV
        self.IV = IV
        self.base = base; self.T = table; self.f2form = f2form; self.nrule = nrule; self.mode = mode
        if xs is None:
            if hasattr(base, 'pieces'):
                xs = [(float(a), float(b)) for a, b in base.pieces]
            else:
                nx = 15
                xg = np.cos(np.pi * (np.arange(nx) + 0.5) / nx)[::-1]
                xs = [(float(x), float(x)) for x in xg]
        self.xs = xs; self.m = len(xs)
        self.serve = tuple(serve) if serve is not None else self.SERVE
        if 'C0_up' not in table.col:
            self.serve = tuple(k for k in self.serve if k not in ('f0', 'f1'))
        self.extra_names = tuple(table.extra[1]) if table.extra is not None else ()
        self.label = base.label
        self.labels = dict(base.labels)
        # R-WP-G1 m: PROVED only when the x axis is covered by intervals (the store's pieces); at points of x (the stub's
        # 15 nodes) the served values enclose the forms at those x only, so they are 'computed'
        self.x_points = all(a_ == b_ for a_, b_ in xs)
        for k in self.serve:
            self.labels[k] = 'computed' if self.x_points else 'PROVED'
        for k in self.extra_names:
            self.labels[k] = table.extra[2]
        if mode == 'unit':
            for k in self.UNIT:
                self.labels[k] = 'PROVED'                       # exact constants by construction
        self._cache = {}
        self.stats = dict(cells=0, outside=0, nobox=0, c0_fall=0, extra_served=0, extra_fall=0, branch_yes=0,
                          branch_no=0, branch_open=0, j_dominated=0, j_not=0, cpu=0.0)

    def effective_labels(self):
        """R-WP-G1 m: the served names' labels, weakened to the base's where any cell fell back to the base"""
        L = dict(self.labels)
        if self.stats['outside'] or self.stats['nobox']:
            for k in ('f2o', 'f2i', 'zfr'):
                if k in self.serve:
                    L[k] = self.base.labels.get(k, self.base.label)
        if self.stats['c0_fall']:
            for k in ('f0', 'f1'):
                if k in self.serve:
                    L[k] = self.base.labels.get(k, self.base.label)
        return L

    # ---- interface
    def names(self):
        return sorted(set(self.base.names()) | set(self.serve) | set(self.extra_names)
                      | (set(self.UNIT) if self.mode == 'unit' else set()))

    def scalar(self, name):
        return self.base.scalar(name)

    def rates(self):
        return self.base.rates()

    def corners(self, name, C, ids):
        if self.mode == 'unit' and name in self.UNIT:
            return np.full((len(ids), 4, 1), self.UNIT[name])
        try:
            return self.base.corners(name, C, ids)
        except Exception:
            iv = self.cell(name, C, ids)
            return np.repeat(np.asarray(iv.hi, float)[:, None, :], 4, axis=1)

    def cell(self, name, C, ids):
        ids = np.asarray(ids, int)
        if self.mode == 'unit' and name in self.UNIT:
            v = self.UNIT[name]
            return self.IV(np.full((len(ids), 1), v), np.full((len(ids), 1), v))
        if name in self.serve or name in self.extra_names:
            o = self._forms(C, ids)
            if name in o:
                lo, hi, fall = o[name]
                if fall.any():
                    b = self.base.cell(name, C, ids[fall]) if name in self.base.names() else None
                    if b is None:
                        raise KeyError('%s: no producer value and no base value on %d cells' % (name, int(fall.sum())))
                    blo = np.broadcast_to(np.asarray(b.lo, float), (int(fall.sum()), self.m))
                    bhi = np.broadcast_to(np.asarray(b.hi, float), (int(fall.sum()), self.m))
                    lo = lo.copy(); hi = hi.copy()
                    lo[fall] = blo; hi[fall] = bhi
                return self.IV(lo, hi)
        return self.base.cell(name, C, ids)

    # ---- the forms on a batch of cells
    def _key(self, C, ids):
        return (id(C), ids.dtype.str, ids.shape, ids.tobytes())

    def _forms(self, C, ids):
        key = self._key(C, ids)
        e = self._cache.get(key)
        if e is not None and e[0] is C:
            return e[1]
        t0 = time.process_time()
        o = self._forms1(C, ids)
        self.stats['cpu'] += time.process_time() - t0
        if len(self._cache) > 16:
            self._cache.clear()
        self._cache[key] = (C, o)
        return o

    def _forms1(self, C, ids):
        n, m = len(ids), self.m
        T = self.T
        U0, U1, V0, V1 = [np.empty(n) for _ in range(4)]
        out_cell = np.zeros(n, bool)
        for r, i in enumerate(ids):
            u0, u1, v0, v1 = C.u0[i], C.u1[i], C.v0[i], C.v1[i]
            P = C.dom.polygon(u0, u1, v0, v1)
            if not P:
                out_cell[r] = True; U0[r], U1[r], V0[r], V1[r] = float(u0), float(u1), float(v0), float(v1)
                continue
            us = [float(p[0]) for p in P]; vs = [float(p[1]) for p in P]
            U0[r], U1[r], V0[r], V1[r] = min(us), max(us), min(vs), max(vs)
        T0, T1 = t_lo_hi(U0, U1); S0, S1 = s_lo_hi(V0, V1)
        kap = np.full((n, m), np.nan); nTl = np.full((n, m), np.nan); nTu = np.full((n, m), np.nan)
        zfr = np.full((n, m), np.nan); C0 = np.full((n, m), np.nan)
        ex = {k: np.full((n, m), np.nan) for k in self.extra_names}
        for r in range(n):
            if out_cell[r]:
                continue
            bi = T.meet(T0[r], T1[r], S0[r], S1[r])
            if len(bi) == 0:
                continue
            xm = T.xmask(T.b[bi], self.xs)                     # (k, m)
            any_ = xm.any(axis=0)
            def red(col, how):
                a = np.where(xm, col[bi][:, None], -np.inf if how == 'max' else np.inf)
                v = a.max(axis=0) if how == 'max' else a.min(axis=0)
                return np.where(any_, v, np.nan)
            kap[r] = red(T.col['kap0_up'], 'max'); nTu[r] = red(T.col['nT_up'], 'max')
            nTl[r] = red(T.col['nT_lo'], 'min'); zfr[r] = red(T.col['zfr_up'], 'max')
            if 'C0_up' in T.col:
                cc = T.col['C0_up'][bi]
                a = np.where(xm, cc[:, None], -np.inf)
                v = np.where(any_, a.max(axis=0), np.nan)
                hasnan = (xm & np.isnan(cc)[:, None]).any(axis=0)
                C0[r] = np.where(hasnan, np.nan, v)
            if self.extra_names:
                eb, ev, _ = T.extra
                emask = self._extra_cover(eb, T0[r], T1[r], S0[r], S1[r])
                for k in self.extra_names:
                    ex[k][r] = np.where(emask[1], np.max(np.where(emask[0], ev[k][:, None], -np.inf), axis=0), np.nan)
        self.stats['cells'] += n; self.stats['outside'] += int(out_cell.sum())
        self.red_last = dict(T0=T0, T1=T1, S0=S0, S1=S1, kap=kap.copy(), nTl=nTl.copy(), nTu=nTu.copy(), zfr=zfr.copy())  # R-WP-G1
        nob = np.isnan(kap); self.stats['nobox'] += int(nob.sum())
        good = ~nob
        o = {}
        # c, zb, z on the cell (independent of x), broadcast over m
        c = c_iv(U0, U1)
        zl_lo, zl_hi, zb_lo, zb_hi = WT.weights_box(U0, U1, V0, V1)
        bc = lambda a: np.repeat(np.asarray(a, float)[:, None], m, axis=1)
        cI = FP.IV(bc(c.lo), bc(c.hi)); zbI = FP.IV(bc(zb_lo), bc(zb_hi)); zI = FP.IV(bc(zl_lo), bc(zl_hi))
        fill = lambda a, v: np.where(good, a, v)
        nT = FP.IV(fill(nTl, 1.0), fill(nTu, 1.0))
        kapI = FP.IV(np.zeros((n, m)), fill(kap, 0.0))            # kap0: an upper end only (lower end 0)
        Om = nT / (FP.TWO * cI.sqrt())
        C0ok = good & ~np.isnan(C0)
        C0I = FP.IV(np.zeros((n, m)), np.where(C0ok, C0, 0.0))
        P = FP.fport(kapI, nT, C0I, zbI, cI, Om)
        self.stats['branch_yes'] += int((P['branch'][good] == 1).sum()); self.stats['branch_no'] += int((P['branch'][good] == 0).sum())
        self.stats['branch_open'] += int((P['branch'][good] == -1).sum())
        if self.f2form == 'j':
            J = FP.fjport(Om, cI, zbI, zI, self.nrule, P['f2o'], P['f2i'])
            f2o, f2i = J['f2oj'], J['f2ij']
            self.stats['j_dominated'] += int(J['dominated'][good].sum()); self.stats['j_not'] += int((~J['dominated'][good]).sum())
        else:
            f2o, f2i = P['f2o'], P['f2i']
        fall = ~good
        o['f2o'] = (f2o.lo, f2o.hi, fall)
        o['f2i'] = (f2i.lo, f2i.hi, fall)
        o['zfr'] = (np.zeros((n, m)), np.where(good, zfr, 0.0), fall)
        if 'f0' in self.serve:
            f0f = ~C0ok
            self.stats['c0_fall'] += int((f0f & good).sum())
            o['f0'] = (P['f0'].lo, P['f0'].hi, f0f)
            o['f1'] = (P['f1'].lo, P['f1'].hi, f0f)
        for k in self.extra_names:
            ok = ~np.isnan(ex[k])
            self.stats['extra_served'] += int(ok.sum()); self.stats['extra_fall'] += int((~ok).sum())
            o[k] = (np.zeros((n, m)), np.where(ok, ex[k], 0.0), ~ok)
        # rows with any fall-back are re-read from the base per row in cell(); make the masks per row (n,) -> rows
        for k in list(o):
            lo, hi, f = o[k]
            fr = f.any(axis=1) if f.ndim == 2 else f
            o[k] = (np.asarray(lo, float), np.asarray(hi, float), fr)
        return o

    def _extra_cover(self, eb, T0, T1, S0, S1):
        """(mask (k, m) of extra boxes meeting the cell x each x interval, covered (m,)): covered when the extra boxes
        meeting the cell contain its whole (t, sigma) rectangle and the x interval -- checked by volume of the
        intersections (the extra boxes being disjoint, as WPF's query cells are)"""
        m = (eb[:, 0, 0] <= T1) & (eb[:, 0, 1] >= T0) & (eb[:, 1, 0] <= S1) & (eb[:, 1, 1] >= S0)
        xm = self.T.xmask(eb, self.xs) & m[:, None]
        cov = np.zeros(self.m, bool)
        if m.any():
            it = (np.minimum(eb[:, 0, 1], T1) - np.maximum(eb[:, 0, 0], T0)) * (np.minimum(eb[:, 1, 1], S1) - np.maximum(eb[:, 1, 0], S0))
            need = (T1 - T0) * (S1 - S0)
            for j in range(self.m):
                sel = xm[:, j]
                if sel.any():
                    a, b = self.xs[j]
                    xl = np.minimum(eb[sel, 2, 1], b) - np.maximum(eb[sel, 2, 0], a)
                    if b > a:
                        cov[j] = np.sum(it[sel] * np.maximum(xl, 0)) >= need * (b - a) * (1 - 1e-12)
                    else:
                        cov[j] = np.sum(it[sel]) >= need * (1 - 1e-12)
        return xm, cov
