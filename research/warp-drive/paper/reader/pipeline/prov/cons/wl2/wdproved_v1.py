"""W-DEC: WP-F's EntryAleph (wpfrun.py over pb/, PORT-B's proved code, unaltered) behind switches.  Every switch's default
reproduces PORT-B / WP-F exactly (selftest: the default build's tables and node values equal WP-F's, bit for bit).

Switches (env WD_<NAME>, or a dict):
  SEL1   'same' (default: the first-order steps use the zeroth-order forms SEL, PORT-B)  |  'own': a separate per-piece
         form for the first-order steps (lem:tl5-hfj-forms: two families of forms per face, one for the zeroth-order
         and one for the first-order steps), chosen among the same candidates to minimise the piece's
         w0^6 max(FT1L2, Kr^2 FT7L2) (float heuristic; every choice is valid).
  SEL0   'old' (default: SEL from cs.py's If/Ih, PORT-B)  |  'pi1': SEL from cs3's If3/Ih3 (the third way's tables).
  U1     'pb' (default: u1 = s_u ((k_dir^L + mu k2')/(mu k2'))^1/2, one scanned s_u)  |  'b': u1 = s_u (b_rule/F)^1/2,
         b_rule = (k_dir^L^1/2 + 6 |D d_gam|-free part ...) see _u1b; one scanned s_u.
  REF    0 (default) | n: n further rounds of cover refinement driven by the ENTRY's lead (C_1^Pi n = 1 and Gamma, krec's
         K_rec^r C_1^Gamma, g1 C_S^h, C_S^f with the third way), the hot pieces within RTOL of the largest piece bound.
  MAXC   cover cell cap for REF (default 60000).
  QLEV   minimum query levels (default 3, WP-F's)   QTOP  cells bisected per level (default 16)   QMAX  max levels (8)
The build (cover, Q, face terms, tables) is cached in out/build_<tag>.npz so variants that change only post-build
choices do not rebuild."""
import os, sys, math, time, json, pickle
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import wpfrun as WR
PR, EP2, FC, CL, PH = WR.PR, WR.EP2, WR.FC, WR.CL, WR.PH
import cs3, cs as CS
rup, rdn = WR.rup, WR.rdn
U53 = 2.0 ** -53
DEF = dict(SEL1='same', SEL0='old', U1='pb', REF=0, MAXC=60000, RTOL=0.02, QLEV=3, QTOP=16, QMAX=8, RTARGET='ent', LEAF='wpf')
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
        self.sw = dict(DEF, **sw)
        T = time.time()
        Q, bx = self.Qcover, self.cover
        K, J = self.SEL.shape
        k0, k1, j0, j1 = self._cell_pieces(bx)
        allc = range(len(self.cands))
        self.SEL1 = self.SEL
        if self.sw['SEL0'] == 'pi1':
            best = np.full((K, J), np.inf); SEL = np.zeros((K, J), int); W4S = np.zeros((K, J))
            for ic in allc:
                v0sq, w0sq, _, _ = cs3.form_v0w0(Q, *self.cands[ic])
                v4 = rup(v0sq * v0sq, 2); w4 = rup(w0sq * w0sq, 2)
                ftf = self._ft(rup(v4 * Q['If3'], 2)); fth = self._ft(rup(v4 * Q['Ih3'], 2))
                W4 = self._piece_max(w4, k0, k1, j0, j1)
                score = W4 * np.maximum(self.g1 ** 2 * self.CE0h[1] * fth, self.CE0f[1] * ftf)
                b_ = score < best; best[b_] = score[b_]; SEL[b_] = ic; W4S[b_] = W4[b_]
                self.T3['FTf3'][ic] = ftf; self.T3['FTh3'][ic] = fth
            self.SEL = SEL
            log('SEL0 pi1: %d forms selected on If3/Ih3; %.0fs' % (len(np.unique(SEL)), time.time() - T))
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
                self.T3['FT1L2'][ic] = f1; self.T3['FT7L2'][ic] = f7
            self.SEL1 = SEL1
            log('SEL1 own: %d first-order forms selected (zeroth order keeps %d); %.0fs' % (
                len(np.unique(SEL1)), len(np.unique(self.SEL)), time.time() - T))
        # every form in use has its tables
        for c in set(int(c) for c in np.unique(self.SEL)) | set(int(c) for c in np.unique(self.SEL1)):
            if c not in self.T3['FTf3'] or c not in self.T3['FT1L2']:
                self._tables_for(c)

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
            Qk = self.cellbounds(kids, tier=True)
            assert np.all(Qk['k2p_valid'])
            Ik = self.face_terms(kids)
            keep = ~hot
            cat = lambda A_, B_: (tuple(np.concatenate([a[keep], b]) for a, b in zip(A_, B_)) if isinstance(A_, tuple)
                                  else np.concatenate([A_[keep], B_]))
            self.Qcover = {k_: cat(Q[k_], Qk[k_]) for k_ in Q}
            self.Iface = {k_: cat(I[k_], Ik[k_]) for k_ in I if k_ != '_bx'}
            self.cover = np.concatenate([bx[keep], kids]); self.Iface['_bx'] = self.cover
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
        if self.SEL1 is self.SEL:
            return WR.EntryAleph.terms2(self, bx)
        tr = FC.tau_ranges(bx)
        t1lo, t1hi, t2lo, t2hi = tr[:4]
        self._want_k = True
        Q = self.cellbounds(bx, soft=True)
        self._want_k = False
        P = self.tab2.upper(bx, ['z1u', 'z2u', 'rsharp'])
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
        o['entry_Pi1L2'] = rup(np.maximum.reduce([rup(self.g1 * o['CSh3'], 1), o['CSf3'], o['C1L2'], o['krec_Pi1L2']]) / rdn(1.0 - xPq, 2), 2)
        o['CP0_Pi1'] = np.maximum(rup(self.g1 * o['CSh3'], 1), o['CSf3'])
        o['CSh3_g1'] = rup(self.g1 * o['CSh3'], 1)
        i1q = 1.0 / rdn(1.0 - xq, 1)
        o['entry_txtPi1L2'] = rup(np.maximum.reduce([rup(self.g1 * o['CSh3'], 1), o['CSf3'], o['C1L2'], o['krec_Pi1L2']]) * i1q, 2)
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
    for c in list(E.T3['FT1L2'].keys()):
        Q = E.Qcover
        v0sq = cs3.form_v0w0(Q, *E.cands[c])[0]; v6 = rup(v0sq * v0sq * v0sq, 3)
        E.T3['FT1L2'][c] = E._ft(rup(v6 * E.b1L2, 2)); E.T3['FT7L2'][c] = E._ft(rup(v6 * E.b7L2, 2))
    log('leaf %s: x %g, s1 %.10g, x^psi %.6g, x^psi_q %.6g; first-order tables re-formed (only the L2 variants are current)'
        % (leaf, x, s1, x * R22, x * R22Q))


def build(bg, dom, SEED, DOM, MUD, prov, wt, sw, log, cache=None, st=None):
    """EntryW as WP-F builds EntryAleph (wpfrun.main), ported; cached after port(); the switches applied"""
    tab = 'sup_s%d_S_o2.npz' % SEED
    if cache and os.path.exists(cache):
        E = EntryW.load(cache, bg, dom, prov, tab)
        log('build restored from %s (%d cover cells)' % (cache, len(E.cover)))
    else:
        E = EntryW(bg, dom, (64, 32, 8), SEED, MUD, 3e-4, prov, tab, h='2e-4', rule='C', Z0=6.7,
                   y0h_frac=WR.YF[(SEED, DOM)],
                   phi_sup=lambda a_, b_: wt.sup_arr(a_, b_), nref=12, rtol=0.02, max_cells=60000, log=log)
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
        if (lev >= QLEV and fin.all()) or lev == QMAX: break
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
