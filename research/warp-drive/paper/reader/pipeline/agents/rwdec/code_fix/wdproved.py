"""W-DEC: WP-F's EntryAleph (wpfrun.py over pb/, PORT-B's proved code, unaltered) behind switches.  Every switch's default
reproduces PORT-B / WP-F exactly (selftest: the default build's tables and node values equal WP-F's, bit for bit).

Switches (env WD_<NAME>, or a dict):
  SEL1   'same' (default: the first-order steps use the zeroth-order forms SEL, PORT-B)  |  'own': a separate per-piece
         form for the first-order steps (lem:tl5-hfj-forms: two families of forms per face, one for the zeroth-order
         and one for the first-order steps), chosen among the same candidates to minimise the piece's
         w0^6 max(FT1L2, Kr^2 FT7L2) (float heuristic; every choice is valid).
  SEL0   'old' (default: SEL from cs.py's If/Ih, PORT-B)  |  'pi1': SEL from cs3's If3/Ih3 (the third way's tables).
  U1     'pb' only (PORT-B's u1 rule with its scanned s_u); see ZETA1 for the interpolated factor.
  REF    0 (default) | n: n further rounds of cover refinement driven by the ENTRY's lead (C_1^Pi n = 1 and Gamma, krec's
         K_rec^r C_1^Gamma, g1 C_S^h, C_S^f with the third way), the hot pieces within RTOL of the largest piece bound.
  MAXC   cover cell cap for REF (default 60000).
  QLEV   minimum query levels (default 3, WP-F's)   QTOP  cells bisected per level (default 16)   QMAX  max levels (8)
  QTOL   0 (default: WP-F's stop, at QLEV once every cell is finite) | d: go on past QLEV while the last two levels lowered
         log10 W by d or more in all (up to QMAX)
  O2     ('cov2': as 'cov' with o2_cover -- the largest enclosure over source cells that cover the cell, not only one
         that contains it; equal to 'cov' on the base build)
  O2     'off' (default: frak z', r_sharp, z1u, z2u read from the lookup table sup_s1_S_o2.npz, PORT-B)  |  'cov': on the
         cover cells evaluated by wdo2cov.py (and on every cell contained in one, refinement kids included) frak z' and
         r_sharp are min(table, the cell's own order-2 enclosure), the same theorem and code as the table's  |  'covq': also
         z1u, z2u, r_sharp on every query cell, min(table, the query cell's own order-2 enclosure)
  CANDS  'pb' (default: PORT-B's 169 forms, a 13 x 13 grid of step 0.5)  |  'fine': those plus a grid of step 0.125 over
         the used forms' box padded by 0.5 (the scans of SEL0 'pi1' and SEL1 'own' run over all of them)
  ZETA0  'off' (default: u0 = rule C)  |  FILE: u0 = zeta0 u0^C, zeta0 the trilinear interpolant in FILE (wdzeta.py)
  YF     'pb' (default: y0^h = 0.01 mu^-2, PORT-B)  |  t: y0^h = t mu^-2 (one number in (0, mu^-2], lem:tl5-hff-zero)
  ZETA1  'off' (default: u1 = PORT-B's rule)  |  FILE: u1 = zeta1 times PORT-B's rule (wdzeta.py)
  COVER  'own' (default: PORT-B's cover, its 64 x 32 x 8 grid refined 12 rounds on the zeroth-order bounds)  |  FILE: the
         cells in FILE['cover_boxes'] (e.g. the base build's cover, saved in o2cov_s1_A_base.npz), no refinement; any
         set of cells covering D^kappa is a cover, and these are the base build's, which cover it
ZETA0 and YF change the cover's zeroth-order enclosures, so they build their own cache (out/build_s1_A_<z0>_<yf>.pkl).
The build (cover, Q, face terms, tables) is cached in out/build_<tag>.npz so variants that change only post-build
choices do not rebuild."""
import os, sys, math, time, json, pickle
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import wpfrun as WR
PR, EP2, FC, CL, PH = WR.PR, WR.EP2, WR.FC, WR.CL, WR.PH
import cs3, cs as CS
import wdzeta as WZ
O2NM = ('zp', 'rsharp', 'z1u', 'z2u')


def o2_source(fn):
    """the per-cover-cell order-2 enclosures written by wdo2cov.py: (boxes, {name: upper})"""
    z = np.load(fn)
    idx = z['idx']
    return np.asarray(z['cover_boxes'][idx], float), {k: np.asarray(z[k], float) for k in O2NM}


def o2_contain(src_bx, vals, bx, names=('zp', 'rsharp'), chunk=256):
    """per box: the least value over the source boxes that contain it (+inf where none).  Each source value is an upper
    bound at every point of its box (supbb's theorem on that box), hence at every point of any box it contains."""
    out = {k: np.full(len(bx), np.inf) for k in names}
    fin = np.ones(len(src_bx), bool)
    for k in names:
        fin &= np.isfinite(vals[k])
    S_ = src_bx[fin]; V = {k: vals[k][fin] for k in names}
    for i0 in range(0, len(bx), chunk):
        q = bx[i0:i0 + chunk]
        m = np.ones((len(q), len(S_)), bool)
        for ax in range(3):
            m &= (S_[None, :, ax, 0] <= q[:, None, ax, 0]) & (S_[None, :, ax, 1] >= q[:, None, ax, 1])
        for k in names:
            out[k][i0:i0 + chunk] = np.where(m, V[k][None, :], np.inf).min(axis=1)
    return out


def o2_cover(src_bx, vals, bx, names=('zp', 'rsharp'), chunk=128):
    """per box: the largest value over the source boxes that meet it in positive volume, where those source boxes cover
    it (+inf where they do not, or where one of them has no finite value).  The sources have disjoint interiors (cells of
    one cover), so they cover the box exactly when the volumes of their intersections with it add up to its volume: the
    union of the closed intersections is then closed and of full measure in the box, hence the box.  Every point of the box
    lies in some source, where that source's value bounds the quantity, so the largest of them bounds it on the box.
    The volume test runs in floats with a relative tolerance 1e-9; the coordinates are dyadic (CL.snap), the sums exact
    to that tolerance; a shortfall reads as not covered (+inf), so the test errs only toward the table."""
    out = {k: np.full(len(bx), np.inf) for k in names}
    fin = np.ones(len(src_bx), bool)
    for k in names:
        fin &= np.isfinite(vals[k])
    S_ = src_bx
    for i0 in range(0, len(bx), chunk):
        q = bx[i0:i0 + chunk]
        lo = np.maximum(S_[None, :, :, 0], q[:, None, :, 0]); hi = np.minimum(S_[None, :, :, 1], q[:, None, :, 1])
        ext = np.clip(hi - lo, 0.0, None)                       # (q, S, 3)
        vol = ext.prod(axis=2)
        meet = vol > 0
        qv = (q[:, :, 1] - q[:, :, 0]).prod(axis=1)
        covered = np.abs(vol.sum(axis=1) - qv) <= 1e-9 * qv
        okf = ~(meet & ~fin[None, :]).any(axis=1)
        good = covered & okf & (qv > 0)
        for k in names:
            vk = np.where(fin, vals[k], 0.0)
            m_ = np.where(meet, vk[None, :], -np.inf).max(axis=1)
            out[k][i0:i0 + chunk] = np.where(good, m_, np.inf)
    return out


def cands_fine(cands, used, step=0.125, pad=0.5):
    """a grid of step `step` over the box of the forms in use, padded by `pad` (FLOAT choice: any list is admissible)"""
    u = np.asarray([cands[c] for c in used], float)
    lo = u.min(0) - pad; hi = u.max(0) + pad
    g1 = np.arange(lo[0], hi[0] + 1e-9, step); g2 = np.arange(lo[1], hi[1] + 1e-9, step)
    return [(float(a), float(b)) for a in g1 for b in g2]
rup, rdn = WR.rup, WR.rdn
U53 = 2.0 ** -53
DEF = dict(COVER='own', SEL1='same', SEL0='old', U1='pb', REF=0, MAXC=60000, RTOL=0.02, QLEV=3, QTOP=16, QMAX=8, RTARGET='ent', LEAF='wpf',
           QTOL=0.0, O2='off', CANDS='pb', ZETA0='off', YF='pb', ZETA1='off', O2FILE='o2cov_s1_A_base.npz')
# the leaves: WP-F's (the record's rule row: theta 0.6875, x 0.2, s1 = k_s1) and RC7cr's rule row (rpflt/run/levelV_s1_4_-2.0_
# vq_dDK_RC7cr.json 'rule' 1|-s: theta 0.75, x 0.17, s1 field 13; same pair, s_b, mu; R22, R22Q as WP-F's)
LEAVES = dict(wpf=None, rc7cr=dict(x=0.17, s1=9.690654421936087e-05))


def switches_from_env():
    sw = dict(DEF)
    for k, v in DEF.items():
        e = os.environ.get('WD_' + k)
        if e is not None:
            sw[k] = type(v)(e) if not isinstance(v, str) else e
    return sw


ATTRS = ('bg', 'dom', 'seed', 'mu', 'mu_up', 'par', 'rule', 'Z0', 'g1', 'g1lo', 'y0h', 'CE0f', 'CE0h', 'Qcover', 'cands',
         'slabs', 'bgrid', 'FTf', 'FTh', 'SEL', 'status', 'W4S', 'cover', 'covvals', 'h', 'su', 'b1', 'b7', 'Iface', 'FT1',
         'FT7', 'pstatus', 'b1L', 'b7L', 'su2', 'b1L2', 'b7L2', 'inP', 'inL', 'T3')


class EntryW(WR.EntryAleph):
    """EntryAleph with the switches; SEL1 is the first-order steps' form per piece (SEL1 is SEL by default)"""
    sw = DEF

    # ------------------------------------------------------------ cache
    def save(self, fn):
        D = {k: getattr(self, k) for k in ATTRS if k not in ('bg', 'dom') and hasattr(self, k)}
        with open(fn, 'wb') as f:
            pickle.dump(D, f, protocol=4)

    @classmethod
    def load(cls, fn, bg, dom, prov, tab2):
        E = cls.__new__(cls)
        with open(fn, 'rb') as f:
            D = pickle.load(f)
        for k, v in D.items(): setattr(E, k, v)
        E.bg, E.dom, E.prov, E._want_k = bg, dom, prov, False
        E.tab2 = tab2 if isinstance(tab2, EP2.Table) else EP2.Table(tab2)
        import entry_p0 as EP0                    # the module state EntryPi3.__init__ sets (cellbounds through cs3 and its
        EP0.CS = cs3; EP0.T2 = cs3.T2shim         # tier-2 shim); a restored build must carry it too, or refine_ent's kids lack W3f
        return E

    # ------------------------------------------------------------ helpers
    def _cell_pieces(self, bx):
        """for cover cells: slab range k0..k1 and threshold range j0..j1 (as EntryP0.__init__)"""
        K, J = len(self.slabs) - 1, len(self.bgrid)
        tr = FC.tau_ranges(bx)
        k0 = np.clip(np.searchsorted(self.slabs, tr[0], side='right') - 1, 0, K - 1)
        k1 = np.clip(np.searchsorted(self.slabs, np.minimum(tr[1], self.dom.US_HI), side='left') - 1, 0, K - 1)
        j0 = np.clip(np.searchsorted(self.bgrid, tr[2], side='left'), 0, J - 1)
        j1 = np.clip(np.searchsorted(self.bgrid, np.minimum(tr[3], self.dom.VSTAR), side='left'), 0, J - 1)
        return k0, k1, j0, j1

    def _piece_max(self, val, k0, k1, j0, j1):
        K, J = len(self.slabs) - 1, len(self.bgrid)
        W = np.zeros((K, J))
        for dk in range(int((k1 - k0).max()) + 1):
            for dj in range(int((j1 - j0).max()) + 1):
                m = (k0 + dk <= k1) & (j0 + dj <= j1)
                np.maximum.at(W, (k0[m] + dk, j0[m] + dj), val[m])
        return W

    def _ft(self, v):
        return FC.FaceTable(self.cover, v, self.slabs, self.bgrid).FT

    # ------------------------------------------------------------ the switches after the build
    def apply(self, sw, log=print):
        """the post-build switches: O2 (cover), ZETA1, CANDS, SEL0, SEL1; then the tables of every form in use"""
        self.sw = dict(DEF, **sw)
        T = time.time()
        if self.sw['O2'] in ('cov', 'covq', 'cov2'):
            self.apply_o2(os.path.join(WR.OUT, self.sw['O2FILE']), log, cover=self.sw['O2'] == 'cov2')
        if self.sw['ZETA1'] != 'off':
            self.zeta1 = WZ.Zeta.load(os.path.join(WR.OUT, self.sw['ZETA1']))
            self._z1c = None
            self._rebrackets()
            zl, zh = self._z1range(self.Iface)
            log('ZETA1 %s: u1 = zeta1 x PORT-B rule; zeta1 on the cover cells in [%.4g, %.4g], median spread zhi/zlo %.4f' % (
                self.zeta1.name, zl.min(), zh.max(), float(np.median(zh / zl))))
            self.T3['FT1L2'] = {}; self.T3['FT7L2'] = {}
        if self.sw['O2'] in ('cov', 'covq', 'cov2') or self.sw['ZETA1'] != 'off' or self.sw.get('LEAF', 'wpf') != 'wpf':
            self.T3['FT1L2'] = {}; self.T3['FT7L2'] = {}          # the first-order tables are re-formed below
        Q, bx = self.Qcover, self.cover
        K, J = self.SEL.shape
        k0, k1, j0, j1 = self._cell_pieces(bx)
        nbase = len(self.cands)
        if self.sw['CANDS'] == 'fine':
            used = sorted(set(int(c) for c in np.unique(self.SEL)))
            self.cands = list(self.cands) + cands_fine(self.cands, used)
            log('CANDS fine: %d candidate forms (PORT-B %d)' % (len(self.cands), nbase))
        allc = range(len(self.cands))
        self.SEL1 = self.SEL
        if self.sw['SEL0'] == 'pi1':
            best = np.full((K, J), np.inf); SEL = np.zeros((K, J), int)
            for ic in allc:
                v0sq, w0sq, _, _ = cs3.form_v0w0(Q, *self.cands[ic])
                v4 = rup(v0sq * v0sq, 2); w4 = rup(w0sq * w0sq, 2)
                ftf = self._ft(rup(v4 * Q['If3'], 2)); fth = self._ft(rup(v4 * Q['Ih3'], 2))
                W4 = self._piece_max(w4, k0, k1, j0, j1)
                score = W4 * np.maximum(self.g1 ** 2 * self.CE0h[1] * fth, self.CE0f[1] * ftf)
                b_ = score < best; best[b_] = score[b_]; SEL[b_] = ic
            self.SEL = SEL
            log('SEL0 pi1: %d forms selected on If3/Ih3 among %d; %.0fs' % (len(np.unique(SEL)), len(self.cands), time.time() - T))
        if self.sw['SEL1'] == 'own':
            Kr = np.asarray(self.Iface['K'], float)
            Kr2 = self._piece_max(np.where(np.isfinite(Kr), Kr, 0.0) ** 2, k0, k1, j0, j1)
            best = np.full((K, J), np.inf); SEL1 = np.zeros((K, J), int)
            for ic in allc:
                v0sq, w0sq, _, _ = cs3.form_v0w0(Q, *self.cands[ic])
                v6 = rup(v0sq * v0sq * v0sq, 3); w6 = rup(w0sq * w0sq * w0sq, 3)
                f1 = self._ft(rup(v6 * self.b1L2, 2)); f7 = self._ft(rup(v6 * self.b7L2, 2))
                W6 = self._piece_max(w6, k0, k1, j0, j1)
                score = W6 * np.maximum(f1, Kr2 * f7)
                b_ = score < best; best[b_] = score[b_]; SEL1[b_] = ic
            self.SEL1 = SEL1
            log('SEL1 own: %d first-order forms selected among %d (zeroth order keeps %d); %.0fs' % (
                len(np.unique(SEL1)), len(self.cands), len(np.unique(self.SEL)), time.time() - T))
        # every form in use has its tables (all four re-formed for a form whose first-order tables were cleared)
        for c in set(int(c) for c in np.unique(self.SEL)) | set(int(c) for c in np.unique(self.SEL1)):
            if c not in self.T3['FTf3'] or c not in self.T3['FT1L2'] or c not in self.T3['FTh3'] or c not in self.T3['FT7L2']:
                self._tables_for(c)

    def apply_o2(self, fn, log=print, cover=False):
        """frak z' and r_sharp on the cover: min(table, the order-2 enclosure of a source cell containing the cell); with
        cover=True (O2 'cov2') min(table, the largest enclosure over the source cells that cover the cell, o2_cover)"""
        T = time.time()
        self.o2src = o2_source(fn)
        v = (o2_cover if cover else o2_contain)(*self.o2src, self.cover)
        I = self.Iface
        zp0, rs0 = I['zp'].copy(), I['rs'].copy()
        I['zp'] = np.minimum(I['zp'], v['zp']); I['rs'] = np.minimum(I['rs'], v['rsharp'])
        self.o2v = dict(zp=v['zp'], rs=v['rsharp'])
        hit = np.isfinite(v['zp'])
        self._rebrackets()
        log('O2 cov%s: %d of %d cover cells inside a source cell (%d sources); on them frak z\' median %.3f dec, r_sharp median %.3f dec '
            'below the table; %.0fs' % ('2 (covered by sources)' if cover else '', hit.sum(), len(self.cover), len(self.o2src[0]),
                                        float(np.median(np.log10(I['zp'][hit] / zp0[hit]))) if hit.any() else 0.0,
                                        float(np.median(np.log10(I['rs'][hit] / rs0[hit]))) if hit.any() else 0.0, time.time() - T))

    def _z1range(self, I):
        bx = I['_bx']
        if getattr(self, '_z1c', None) is not None and self._z1c[0] is bx:
            return self._z1c[1]
        r = self.zeta1.range_boxes(bx)
        self._z1c = (bx, r)
        return r

    def _u1(self, I, kd, su):
        u1, u1i = WR.EntryAleph._u1(self, I, kd, su)
        if getattr(self, 'zeta1', None) is None:
            return u1, u1i
        zl, zh = self._z1range(I)
        return rup(u1 * zh, 2), rup(u1i / zl, 2)     # R-W-DEC: rup(., 1) is the identity in binary64 (1 + 2^-53 rounds to 1); 2 moves at least one ulp up

    def _tables_for(self, c):
        Q = self.Qcover
        v0sq = cs3.form_v0w0(Q, *self.cands[c])[0]
        v4 = rup(v0sq * v0sq, 2); v6 = rup(v0sq * v0sq * v0sq, 3)
        self.T3['FTf3'][c] = self._ft(rup(v4 * Q['If3'], 2)); self.T3['FTh3'][c] = self._ft(rup(v4 * Q['Ih3'], 2))
        self.T3['FT1L2'][c] = self._ft(rup(v6 * self.b1L2, 2)); self.T3['FT7L2'][c] = self._ft(rup(v6 * self.b7L2, 2))

    # ------------------------------------------------------------ further cover refinement on the entry's lead
    def refine_ent(self, phi_sup, rounds, rtol, max_cells, log=print):
        """bisect, in t, sigma and x, the cover cells that set the face-table entries of the pieces whose bound of the
        weighted entry is within rtol of the largest; recompute Q, the face terms and the brackets (same u1 rule, same
        s_u, s_u2) on the kids; rebuild the tables in use.  Float heuristics choose where; every table stays an upper
        bound (a finer cover of D^kappa)."""
        K, J = self.SEL.shape
        A1 = np.repeat(self.slabs[1:][:, None], J, axis=1); B1 = np.repeat(self.bgrid[None, :], K, axis=0)
        ph = np.asarray(phi_sup(np.minimum(A1.ravel(), self.dom.US_HI), np.minimum(B1.ravel(), self.dom.VSTAR)), float).reshape(K, J)
        T = time.time()
        for r in range(rounds):
            bx, Q, I = self.cover, self.Qcover, self.Iface
            k0, k1, j0, j1 = self._cell_pieces(bx)
            Kr = np.where(np.isfinite(I['K']), I['K'], 0.0)
            Kr2 = self._piece_max(Kr ** 2, k0, k1, j0, j1)
            used0 = [int(c) for c in np.unique(self.SEL)]; used1 = [int(c) for c in np.unique(self.SEL1)]
            # per piece: the squared bound of each entry term (C_E0 w0^k FT, Kr^2 for Gamma), and per cell its share
            Fm = np.zeros((K, J)); cellv = {}
            for c in sorted(set(used0) | set(used1)):
                v0sq, w0sq, _, _ = cs3.form_v0w0(Q, *self.cands[c])
                v4 = rup(v0sq * v0sq, 2); v6 = rup(v0sq * v0sq * v0sq, 3)
                w4 = self._piece_max(rup(w0sq * w0sq, 2), k0, k1, j0, j1); w6 = self._piece_max(rup(w0sq ** 3, 3), k0, k1, j0, j1)
                vals = {}
                if c in used0:
                    m0 = self.SEL == c
                    vf, vh = rup(v4 * Q['If3'], 2), rup(v4 * Q['Ih3'], 2)
                    vals['f'] = (vf, self.CE0f[1] * w4, m0); vals['h'] = (vh, self.g1 ** 2 * self.CE0h[1] * w4, m0)
                if c in used1:
                    m1 = self.SEL1 == c
                    vals['1'] = (rup(v6 * self.b1L2, 2), self.CE0f[1] * w6, m1)
                    vals['7'] = (rup(v6 * self.b7L2, 2), self.CE0f[1] * w6 * Kr2, m1)
                for nm, (v, wgt, msk) in vals.items():
                    ft = self._ft(v)
                    sc_ = np.where(msk, wgt * ft, 0.0)
                    Fm = np.maximum(Fm, sc_)
                    cellv[(c, nm)] = (v, ft, wgt, msk)
            sc = 0.5 * ph + 0.5 * np.log(np.maximum(Fm, 1e-300))
            hp = np.argwhere(sc >= sc.max() - math.log1p(rtol))
            tr = FC.tau_ranges(bx)
            hot = np.zeros(len(bx), bool)
            for (k, j) in hp:
                m = (tr[1] >= self.slabs[k]) & (tr[0] <= self.slabs[k + 1]) & (tr[2] <= self.bgrid[j])
                for (c, nm), (v, ft, wgt, msk) in cellv.items():
                    if not msk[k, j]: continue
                    if wgt[k, j] * ft[k, j] < Fm[k, j] / (1 + rtol) ** 2: continue
                    hot |= m & (v >= ft[k, j] / (1 + rtol) ** 2)
            log('  refine_ent %d: %d cells, %d hot pieces, %d hot cells, best piece bound exp(%.4f); %.0fs' % (
                r, len(bx), len(hp), hot.sum(), sc.max(), time.time() - T))
            if not hot.any() or len(bx) + 7 * hot.sum() > max_cells: break
            hb = bx[hot]; mid = CL.snap(0.5 * (hb[:, :, 0] + hb[:, :, 1]))
            kids = []
            for bits in range(8):
                c_ = hb.copy()
                for ax in range(3):
                    if (bits >> ax) & 1: c_[:, ax, 0] = mid[:, ax]
                    else: c_[:, ax, 1] = mid[:, ax]
                kids.append(c_)
            kids = np.concatenate(kids)
            may, _ = self.dom.flags(kids); kids = kids[may]
            par = np.tile(np.nonzero(hot)[0], 8)[may]          # each kid's parent (a kid lies in its parent)
            Qk = self.cellbounds(kids, tier=True)
            assert np.all(Qk['k2p_valid'])
            Ik = self.face_terms(kids)
            if getattr(self, 'o2v', None) is not None:          # O2: a kid inherits its parent's order-2 enclosure
                Ik['zp'] = np.minimum(Ik['zp'], self.o2v['zp'][par]); Ik['rs'] = np.minimum(Ik['rs'], self.o2v['rs'][par])
            keep = ~hot
            cat = lambda A_, B_: (tuple(np.concatenate([a[keep], b]) for a, b in zip(A_, B_)) if isinstance(A_, tuple)
                                  else np.concatenate([A_[keep], B_]))
            self.Qcover = {k_: cat(Q[k_], Qk[k_]) for k_ in Q}
            self.Iface = {k_: cat(I[k_], Ik[k_]) for k_ in I if k_ != '_bx'}
            self.cover = np.concatenate([bx[keep], kids]); self.Iface['_bx'] = self.cover
            if getattr(self, 'o2v', None) is not None:
                self.o2v = {k_: np.concatenate([v_[keep], v_[par]]) for k_, v_ in self.o2v.items()}
            self._rebrackets()
        # the tables of the forms in use on the final cover
        self.T3 = {nm: {} for nm in self.T3}
        for c in set(int(c) for c in np.unique(self.SEL)) | set(int(c) for c in np.unique(self.SEL1)):
            self._tables_for(c)
        log('  refine_ent: %d cover cells, %.0fs' % (len(self.cover), time.time() - T))

    def _rebrackets(self):
        I = self.Iface
        e1, e7 = self._ells(I)
        kL = I['kdirL']
        self.b1L2, self.b7L2 = self._br(I, kL[0], kL, self.su2, e1), self._br(I, kL[0], kL, self.su2, e7)

    # ------------------------------------------------------------ per query cell (EntryPi3.terms2 with SEL1)
    def terms2(self, bx):
        sw = getattr(self, 'sw', DEF)
        if self.SEL1 is self.SEL and sw.get('O2', 'off') != 'covq' and sw.get('CANDS', 'pb') == 'pb':
            return WR.EntryAleph.terms2(self, bx)
        tr = FC.tau_ranges(bx)
        t1lo, t1hi, t2lo, t2hi = tr[:4]
        self._want_k = True
        Q = self.cellbounds(bx, soft=True)
        self._want_k = False
        P = self.tab2.upper(bx, ['z1u', 'z2u', 'rsharp'])
        if sw.get('O2', 'off') == 'covq':                   # the query cell's own order-2 enclosures (min with the table)
            import wdo2cov
            parts = [wdo2cov.evaluate(self.bg, bx[i:i + 64]) for i in range(0, len(bx), 64)]
            for k in ('z1u', 'z2u', 'rsharp'):
                P[k] = np.minimum(P[k], np.concatenate([p_[k] for p_ in parts]))
        n = len(bx)
        spec0 = dict(CSf3=(self.CE0f, 4, self.T3['FTf3']), CSh3=(self.CE0h, 4, self.T3['FTh3']))
        spec1 = dict(C1L2=(self.CE0f, 6, self.T3['FT1L2']), C1GL2=(self.CE0f, 6, self.T3['FT7L2']))
        o = {k: np.zeros(n) for k in list(spec0) + list(spec1)}
        cache = {}
        for i in range(n):
            if Q['fail'][i]:
                for k in o: o[k][i] = np.inf
                continue
            for (k, j) in self._pieces(t1lo[i], t1hi[i], t2lo[i], t2hi[i]):
                for spec, SELx in ((spec0, self.SEL), (spec1, self.SEL1)):
                    c = int(SELx[k, j])
                    if c not in cache:
                        cache[c] = cs3.form_v0w0(Q, *self.cands[c])[1]
                    w2 = cache[c][i]
                    wp = {4: w2 ** 2 * (1 + 4 * U53), 6: w2 ** 3 * (1 + 6 * U53)}
                    for key, (ce, p, ft) in spec.items():
                        v = ce[1] * wp[p] * ft[c][k, j]
                        s = math.sqrt(v) * (1 + 4 * U53) if v >= 0 else np.inf
                        o[key][i] = max(o[key][i], s)
        mu = self.mu_up; sm = math.sqrt(mu) * (1 + 2 * WR.UR)
        s1 = self.prov['s1'].up(); xq = self.prov['xpsiq'].up()
        i1s = 1.0 / rdn(1.0 - s1, 1)
        xPq = xq + s1 * (1 - xq)
        Kr = Q['Krecr'][0]
        o['krec_Pi1L2'] = rup(rup(Kr * o['C1GL2'], 2) + P['z1u'] * sm * o['C1L2'] + P['z2u'] * mu * o['CSh3'] + i1s * mu * P['rsharp'] * o['CSh3'], 8)
        o['C1G_Pi1L2'] = rup(Kr * o['C1GL2'], 2)
        o['entry_Pi1L2'] = rup(np.maximum.reduce([rup(self.g1 * o['CSh3'], 2), o['CSf3'], o['C1L2'], o['krec_Pi1L2']]) / rdn(1.0 - xPq, 2), 2)
        o['CP0_Pi1'] = np.maximum(rup(self.g1 * o['CSh3'], 2), o['CSf3'])
        o['CSh3_g1'] = rup(self.g1 * o['CSh3'], 2)
        i1q = 1.0 / rdn(1.0 - xq, 1)
        o['entry_txtPi1L2'] = rup(np.maximum.reduce([rup(self.g1 * o['CSh3'], 2), o['CSf3'], o['C1L2'], o['krec_Pi1L2']]) * i1q, 2)
        o['CP0_txt'] = o['CP0_Pi1']
        return o, tr


def set_leaf(E, leaf, st, log=print):
    """the stub's scalar letters at another leaf of the same mu and pair: x^psi = x R22, x^psi_q = x R22Q (R22Q = WP-F's
    x^psi_q / x), s1; the first-order brackets and their tables are re-formed (the letter-free parts are unchanged)"""
    L = LEAVES[leaf]
    if L is None:
        return
    R22 = st.scal('w_R22'); R22Q = (1.0 - 1.0 / st.scal('x_fx')) / st.x
    x, s1 = L['x'], L['s1']
    E.prov = dict(E.prov)
    E.prov['s1'] = EP2.Provider('s1', 'FLOAT', 'leaf %s s1' % leaf, scalar=(s1, s1))
    E.prov['xpsi'] = EP2.Provider('xpsi', 'FLOAT', 'leaf %s x R22' % leaf, scalar=(x * R22, x * R22))
    E.prov['xpsiq'] = EP2.Provider('xpsiq', 'FLOAT', 'leaf %s x R22Q' % leaf, scalar=(x * R22Q, x * R22Q))
    assert s1 <= 2e-4
    E._rebrackets()
    log('leaf %s: x %g, s1 %.10g, x^psi %.6g, x^psi_q %.6g; first-order brackets re-formed (apply re-forms their tables)'
        % (leaf, x, s1, x * R22, x * R22Q))


def build_tag(sw):
    """the cache tag of the build: 'base' (PORT-B's u0 rule and y0^h) or the ZETA0 / YF pair"""
    cv = '' if sw.get('COVER', 'own') == 'own' else '_cv' + os.path.splitext(sw['COVER'])[0].split('_')[-1]
    if sw.get('ZETA0', 'off') == 'off' and sw.get('YF', 'pb') == 'pb':
        return 'base' + cv
    z = 'off' if sw.get('ZETA0', 'off') == 'off' else os.path.splitext(sw['ZETA0'])[0]
    return '%s_yf%s%s' % (z, sw.get('YF', 'pb'), cv)


def build(bg, dom, SEED, DOM, MUD, prov, wt, sw, log, cache=None, st=None):
    """EntryW as WP-F builds EntryAleph (wpfrun.main), ported; cached after port(); the switches applied.  ZETA0 installs
    the zeta0 factor in cs/cs3 cell_terms (also for the query's cells); YF sets y0^h = YF mu^-2"""
    tab = 'sup_s%d_S_o2.npz' % SEED
    z0 = None if sw.get('ZETA0', 'off') == 'off' else WZ.Zeta.load(os.path.join(WR.OUT, sw['ZETA0']))
    WZ.install(z0)
    yf = WR.YF[(SEED, DOM)] if sw.get('YF', 'pb') == 'pb' else float(sw['YF'])
    if z0 is not None or sw.get('YF', 'pb') != 'pb':
        log('zeroth-order choices: u0 = %s, y0^h = %g mu^-2' % ('rule C' if z0 is None else 'zeta0 x rule C (%s)' % z0.name, yf))
    if cache and os.path.exists(cache):
        E = EntryW.load(cache, bg, dom, prov, tab)
        log('build restored from %s (%d cover cells)' % (cache, len(E.cover)))
    else:
        import wprov                                                     # R-WPF fix: the case's s_flat (g1 = 1 + 2 s_flat), not 3e-4
        cov = sw.get('COVER', 'own'); nref = 12; g0 = FC.grid_boxes
        if cov != 'own':                                                 # a given cover (no refinement): the cells of a file
            given = np.asarray(np.load(os.path.join(WR.OUT, cov))['cover_boxes'], float)
            def gb(t0, t1, nt, ns, nx, _g=given, _g0=g0):
                return _g.copy() if (nt, ns, nx) == (64, 32, 8) else _g0(t0, t1, nt, ns, nx)
            FC.grid_boxes = gb; nref = 0
            log('COVER: the %d cells of %s, no refinement' % (len(given), cov))
        try:
            E = EntryW(bg, dom, (64, 32, 8), SEED, MUD, wprov.CASES[(SEED, DOM)][3], prov, tab, h='2e-4', rule='C', Z0=6.7,
                       y0h_frac=yf,
                       phi_sup=lambda a_, b_: wt.sup_arr(a_, b_), nref=nref, rtol=0.02, max_cells=60000, log=log)
        finally:
            FC.grid_boxes = g0
        E.port(log)
        if cache:
            E.save(cache); log('build cached in %s' % cache)
    if sw.get('LEAF', 'wpf') != 'wpf':
        set_leaf(E, sw['LEAF'], st, log)
    E.apply(sw, log)
    if int(sw.get('REF', 0)) > 0:
        E.refine_ent(lambda a_, b_: wt.sup_arr(a_, b_), int(sw['REF']), float(sw.get('RTOL', 0.02)), int(sw.get('MAXC', 60000)), log)
    return E


def query(E, dom, wt, mu, sw, log, keys=('entry_txtPi1L2', 'entry_Pi1L2')):
    """WP-F's query loop (wpfrun.main) with QLEV / QTOP / QMAX: W = sup mu^-2 e^(phi/2) entry over leaves covering D^kappa"""
    pref = 1.0 / (mu * mu) * (1 + 6 * PR.U53)
    t0, t1 = dom.t_range()
    QG = 8
    boxes = FC.grid_boxes(t0, t1, QG, QG, QG)
    may, _ = dom.flags(boxes); boxes = boxes[may]
    def W(o_, tr_, key):
        ph = wt.sup_arr(tr_[1], tr_[3])
        return pref * np.exp(0.5 * ph) * (1 + 4 * PR.U53) * o_[key] * (1 + 4 * PR.U53)
    o, tr = E.terms2(boxes)
    hist = []
    QLEV, QTOP, QMAX = int(sw['QLEV']), int(sw['QTOP']), int(sw['QMAX'])
    for lev in range(QMAX + 1):
        wm = W(o, tr, keys[0]); fin = np.isfinite(wm)
        hist.append(dict(level=lev, cells=len(boxes), infinite=int((~fin).sum()),
                         **{k: (float(np.max(W(o, tr, k))) if fin.all() else float('inf')) for k in keys}))
        log('query level %d: %s' % (lev, json.dumps(hist[-1])))
        QTOL = float(sw.get('QTOL', 0.0))
        settled = QTOL <= 0 or (len(hist) >= 3 and math.log10(hist[-3][keys[0]] / hist[-1][keys[0]]) < QTOL)
        if (lev >= QLEV and fin.all() and settled) or lev == QMAX: break
        hot = ~fin
        fi = np.nonzero(fin)[0]
        hot[fi[np.argsort(-wm[fi])[:QTOP]]] = True
        top = np.nonzero(hot)[0][:1024]
        hb = boxes[top]; m = CL.snap(0.5 * (hb[:, :, 0] + hb[:, :, 1]))
        kids = []
        for bits in range(8):
            c_ = hb.copy()
            for ax in range(3):
                if (bits >> ax) & 1: c_[:, ax, 0] = m[:, ax]
                else: c_[:, ax, 1] = m[:, ax]
            kids.append(c_)
        kids = np.concatenate(kids); mk, _ = dom.flags(kids); kids = kids[mk]
        ok_, tk_ = E.terms2(kids)
        keep = np.ones(len(boxes), bool); keep[top] = False
        boxes = np.concatenate([boxes[keep], kids])
        o = {k: np.concatenate([o[k][keep], ok_[k]]) for k in o}
        tr = tuple(np.concatenate([a[keep], b]) for a, b in zip(tr, tk_))
    wq = W(o, tr, keys[0]); i_ = int(np.argmax(wq))
    res = dict(levels=hist, W=float(wq.max()), log10W=math.log10(float(wq.max())),
               log10W_all={k: math.log10(float(W(o, tr, k).max())) for k in keys},
               at_W={k: float(o[k][i_]) for k in ('CSf3', 'CSh3_g1', 'C1L2', 'C1G_Pi1L2', 'krec_Pi1L2', keys[0]) if k in o},
               at_W_box=boxes[i_].tolist())
    lead = np.argmax(np.stack([o['CSh3_g1'], o['CSf3'], o['C1L2'], o['krec_Pi1L2']]), axis=0)
    res['lead_frac'] = dict(zip(('g1CSh', 'CSf', 'C1', 'krec'), [float(np.mean(lead == k)) for k in range(4)]))
    order = np.argsort(-wq)[:64]
    res['top_boxes'] = boxes[order]; res['top_W'] = wq[order]
    return res
