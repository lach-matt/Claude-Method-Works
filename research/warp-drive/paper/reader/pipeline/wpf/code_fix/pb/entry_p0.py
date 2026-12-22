"""RIG-S3 builder A, item 5: the entry C_P^(0,Pi)(p) = max(g1 C_S^(h,Pi)(p), C_S^(f,Pi)(p)) for bnbW.py (interface of
EntryDemo: upper(bx, tr), lower_point(pt, tl, th), status), PROVED for the stated choices (cs.py's docstring).

Face tables.  For each candidate form c = (t1, t2) and each of f, h, a FaceTable of v0^2(c)^2 * I (I = cs' If or Ih,
form-independent) over a cover of D^kappa: FT_c[k, j] bounds sup over Sigma_1(a, b) for a in slab k and b <= b_j.
The form of a face is a function of the face only: c(a, b) := SEL[k(a), j(b)], k(a) the slab of a, j(b) the least j with
b <= b_j (on a slab boundary either neighbour is admissible, and both are counted).  So for p in D^kappa with
(tau1(p), tau2(p)) in piece (k, j):  C_S^f(p)^2 <= CE0f^2 w0(p; c)^4 FT^f_c[k, j], likewise h with CE0h, c = SEL[k, j].
A cell of p's takes the maximum over the pieces its tau-box meets.  SEL is chosen (float heuristics, any choice is valid)
to minimise the piece's max(g1^2 CE0h^2 FT^h, CE0f^2 FT^f) times the largest w0^4 of the cover cells meeting it."""
import math, time
import numpy as np
import cells as CL, cells3 as C3, ball as BL, face as FC, tier2 as T2, cs as CS
from ball import U as UR

U53 = 2.0 ** -53


class EntryP0:
    def __init__(self, bg, dom, face_grid, seed, mu_dec, sflat, rule='A', Z0=None, y0h_frac=1.0, t_offsets=None, log=print,
                 phi_sup=None, nref=0, rtol=0.02, max_cells=150000):
        self.bg, self.dom, self.seed, self.mu = bg, dom, seed, float(mu_dec)
        self.mu_up = self.mu * (1 + 2 * UR)
        self.par = CS.par_for(seed, dom.ustar)
        self.rule, self.Z0 = rule, Z0
        self.g1 = (1 + 2 * sflat) * (1 + 2 * UR); self.g1lo = (1 + 2 * sflat) * (1 - 2 * UR)
        y0 = CS.mu_inv_pow(mu_dec, 2); y1 = CS.mu_inv_pow(mu_dec, 1); y0h = y0 * y0h_frac
        while y0h > y0: y0h = math.nextafter(y0h, 0.0)
        self.y0h = y0h
        T = time.time()
        self.CE0f = CS.ce0sq(y0, y1); self.CE0h = CS.ce0sq(y0h, y1)
        log('C_(E,0)(y)^2 in [%.12e, %.12e], C_(E,0)(y^h)^2 in [%.12e, %.12e] (y0 = %.6e, y1 = %.6e, y0h = %.6e); %.0fs'
            % (self.CE0f + self.CE0h + (y0, y1, y0h, time.time() - T)))
        t0, t1 = dom.t_range()
        bx = FC.grid_boxes(t0, t1, *face_grid)
        may, _ = dom.flags(bx); bx = bx[may]
        T = time.time()
        Q = self.cellbounds(bx, tier=True)
        self.Qcover = Q
        assert np.all(Q['k2p_valid']), "k2' = 50/Om^2 needs 1/c <= 100 on every cover cell"
        log('cover: %d cells, jets + tier2 + terms %.0fs; If max %.4g, Ih max %.4g; branch B (f) on %.1f%% of cells; '
            'u0 (upper) min/median/max %.3g/%.3g/%.3g' % (len(bx), time.time() - T, Q['If'].max(), Q['Ih'].max(),
            100 * Q['branchB_f'].mean(), Q['u0'][0].min(), np.median(Q['u0'][0]), Q['u0'][0].max()))
        # candidate forms around the program's seed form (t1, t2) = (log(2 Om^2/(c R^2)), log(2 c Om^2/R^2)), medians
        s1 = np.median(np.log(Q['DU2'][1] / Q['M11'][1])); s2 = np.median(np.log(Q['VQ'][1] / Q['M11'][1]))
        offs = t_offsets if t_offsets is not None else np.arange(-3.0, 3.001, 0.5)
        self.cands = [(float(s1 + a), float(s2 + b)) for a in offs for b in offs]
        slabs = np.concatenate([[-10.0 - 1e-9], np.linspace(-10.0, dom.US_HI, 4 * face_grid[0] + 1)[1:-1], [dom.US_HI + 1e-9]])
        bgrid = np.concatenate([np.linspace(0.5, dom.VSTAR, 4 * face_grid[1] + 1)[1:-1], [dom.VSTAR + 1e-9]])
        self.slabs, self.bgrid = slabs, bgrid
        tr = FC.tau_ranges(bx)
        K, J = len(slabs) - 1, len(bgrid)
        k0 = np.clip(np.searchsorted(slabs, tr[0], side='right') - 1, 0, K - 1)
        k1 = np.clip(np.searchsorted(slabs, np.minimum(tr[1], dom.US_HI), side='left') - 1, 0, K - 1)
        j0 = np.clip(np.searchsorted(bgrid, tr[2], side='left'), 0, J - 1)
        j1 = np.clip(np.searchsorted(bgrid, np.minimum(tr[3], dom.VSTAR), side='left'), 0, J - 1)
        T = time.time()
        self.FTf, self.FTh = [], []
        best = np.full((K, J), np.inf); SEL = np.zeros((K, J), int); W4S = np.zeros((K, J))
        for ic, (a1, a2) in enumerate(self.cands):
            v0sq, w0sq, _, _ = CS.form_v0w0(Q, a1, a2)
            v4 = CS.rup(v0sq * v0sq, 2); w4 = CS.rup(w0sq * w0sq, 2)
            ftf = FC.FaceTable(bx, CS.rup(v4 * Q['If'], 2), slabs, bgrid); fth = FC.FaceTable(bx, CS.rup(v4 * Q['Ih'], 2), slabs, bgrid)
            self.FTf.append(ftf.FT); self.FTh.append(fth.FT)
            W4 = np.zeros((K, J))
            for dk in range(int((k1 - k0).max()) + 1):
                for dj in range(int((j1 - j0).max()) + 1):
                    m = (k0 + dk <= k1) & (j0 + dj <= j1)
                    np.maximum.at(W4, (k0[m] + dk, j0[m] + dj), w4[m])
            score = W4 * np.maximum(self.g1 ** 2 * self.CE0h[1] * fth.FT, self.CE0f[1] * ftf.FT)
            better = score < best; best[better] = score[better]; SEL[better] = ic; W4S[better] = W4[better]
        self.SEL = SEL
        self.FTf = np.array(self.FTf); self.FTh = np.array(self.FTh)
        used = np.unique(SEL)
        log('face tables: %d candidate forms x (f, h), %d slabs x %d thresholds, %.0fs; %d forms selected' % (
            len(self.cands), K, J, time.time() - T, len(used)))
        self.status = ('PROVED for the stated choices: C_P^(0,Pi) = max(g1 C_S^(h,Pi), C_S^(f,Pi)), forms constant per face '
                       '(per-piece choice of %d candidates), u0 rule %s%s, y0h = %.3g mu^-2; (1 - x^Pi_q)^-1 NOT included'
                       % (len(self.cands), rule, '' if Z0 is None else ' (Z0 = %g)' % Z0, y0h_frac))
        self.W4S = W4S; self.cover = bx
        if nref > 0 and phi_sup is not None:
            self._refine(phi_sup, nref, rtol, max_cells, log)

    NFAIL = 0

    def _tables(self, bx, Q, cs):
        """the face tables of the forms cs over the cover (bx, Q): {c: (FTf, FTh, vf, vh)}"""
        out = {}
        for c in cs:
            v0sq = CS.form_v0w0(Q, *self.cands[c])[0]; v4 = CS.rup(v0sq * v0sq, 2)
            vf = CS.rup(v4 * Q['If'], 2); vh = CS.rup(v4 * Q['Ih'], 2)
            out[c] = (FC.FaceTable(bx, vf, self.slabs, self.bgrid).FT, FC.FaceTable(bx, vh, self.slabs, self.bgrid).FT, vf, vh)
        return out

    def _refine(self, phi_sup, nref, rtol, max_cells, log):
        """adaptive face tables (float heuristics decide WHERE to refine; every table stays an upper bound): the pieces whose
        bound mu^-2 e^(phi_sup/2) (CE0 W4 FT)^(1/2) is within rtol of the largest, and in them the cover cells within rtol of
        the table, are bisected in t, sigma and x and re-enclosed (order-1 jets, tier 2)"""
        bx, Q = self.cover, self.Qcover
        K, J = self.SEL.shape
        used = [int(c) for c in np.unique(self.SEL)]
        A1 = np.repeat(self.slabs[1:][:, None], J, axis=1); B1 = np.repeat(self.bgrid[None, :], K, axis=0)
        ph = np.asarray(phi_sup(np.minimum(A1.ravel(), self.dom.US_HI), np.minimum(B1.ravel(), self.dom.VSTAR)), float).reshape(K, J)
        cf, chh = self.CE0f[1], self.g1 ** 2 * self.CE0h[1]
        T = time.time()
        for r in range(nref):
            tb = self._tables(bx, Q, used)
            Ff = np.zeros((K, J)); Fh = np.zeros((K, J))
            for c in used:
                m = self.SEL == c; Ff[m] = tb[c][0][m]; Fh[m] = tb[c][1][m]
            Fm = np.maximum(cf * Ff, chh * Fh)
            sc = 0.5 * ph + 0.5 * np.log(np.maximum(self.W4S * Fm, 1e-300))
            hp = np.argwhere(sc >= sc.max() - math.log1p(rtol))
            tr = FC.tau_ranges(bx)
            hot = np.zeros(len(bx), bool)
            for (k, j) in hp:
                c = int(self.SEL[k, j])
                m = (tr[1] >= self.slabs[k]) & (tr[0] <= self.slabs[k + 1]) & (tr[2] <= self.bgrid[j])
                val = np.maximum(cf * tb[c][2], chh * tb[c][3])
                hot |= m & (val >= Fm[k, j] / (1 + rtol) ** 2)
            log('  refine %d: %d cells, %d hot pieces, %d hot cells, best piece bound exp(%.4f); %.0fs' % (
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
            keep = ~hot
            bx = np.concatenate([bx[keep], kids])
            Q = {k_: (tuple(np.concatenate([a[keep], b]) for a, b in zip(Q[k_], Qk[k_])) if isinstance(Q[k_], tuple)
                      else np.concatenate([Q[k_][keep], Qk[k_]])) for k_ in Q}
        tb = self._tables(bx, Q, used)
        self.FTf = np.zeros((len(self.cands), K, J)); self.FTh = np.zeros((len(self.cands), K, J))
        for c in used:
            self.FTf[c] = tb[c][0]; self.FTh[c] = tb[c][1]
        self.cover, self.Qcover, self.covvals = bx, Q, {c: (tb[c][2], tb[c][3]) for c in used}
        self.status += '; face tables refined adaptively (%d cover cells)' % len(bx)
        log('  refined face tables: %d cover cells, %.0fs' % (len(bx), time.time() - T))

    TUPK = ('DU2', 'RXX', 'BR2', 'D2', 'VQ', 'M11', 'M22', 'iR3', 'u0')
    ARRK = ('If', 'Ih', 'If_lo', 'Ih_lo')

    def _failed(self, n):
        """the record of cells whose enclosure failed (TMK reciprocal of a range containing 0): no bounds; upper() gives them
        +inf, so the branch and bound bisects them"""
        nan = np.full(n, np.nan)
        Q = {k: (nan.copy(), nan.copy()) for k in self.TUPK}
        Q.update({k: nan.copy() for k in self.ARRK})
        Q.update(k2p_valid=np.ones(n, bool), branchB_f=np.zeros(n, bool), fail=np.ones(n, bool))
        return Q

    def _eval(self, bx, tier, soft=False):
        try:
            N = 1 if tier else 0
            F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(self.bg, bx, N)
            if tier:
                T2b = T2.cell_bounds(self.bg, bx, N=1, F=(F, (Ut, Vt, Xt)))
            else:
                z = np.zeros(len(bx)); T2b = {k: (z, z) for k in T2.NAMES2}
            Q = CS.cell_terms(F, Xt, Ut, Vt, T2b, self.par, self.mu_up, self.y0h * (1 + 2 * UR), self.rule, self.Z0)
            out = {k: (tuple(np.ravel(np.broadcast_to(a, (len(bx),))) for a in v) if isinstance(v, tuple) else np.ravel(np.broadcast_to(v, (len(bx),))))
                   for k, v in Q.items()}
            out['fail'] = np.zeros(len(bx), bool)
            return out
        except AssertionError:
            if len(bx) == 1:
                EntryP0.NFAIL += 1
                if soft: return self._failed(1)
                raise RuntimeError('a single cell fails its enclosure: %s' % bx.tolist())
            h = len(bx) // 2
            A, B = self._eval(bx[:h], tier, soft), self._eval(bx[h:], tier, soft)
            return {k: (tuple(np.concatenate([a, b]) for a, b in zip(A[k], B[k])) if isinstance(A[k], tuple) else np.concatenate([A[k], B[k]])) for k in A}

    def cellbounds(self, bx, tier=False, batch=1024, soft=False):
        outs = [self._eval(bx[b0:b0 + batch], tier, soft) for b0 in range(0, len(bx), batch)]
        return {k: (tuple(np.concatenate([o[k][i] for o in outs]) for i in range(len(outs[0][k]))) if isinstance(outs[0][k], tuple)
                    else np.concatenate([o[k] for o in outs])) for k in outs[0]}

    def _pieces(self, t1lo, t1hi, t2lo, t2hi):
        K, J = self.SEL.shape
        k0 = int(np.clip(np.searchsorted(self.slabs, t1lo, side='right') - 1, 0, K - 1))
        k1 = int(np.clip(np.searchsorted(self.slabs, min(t1hi, self.dom.US_HI), side='left') - 1, 0, K - 1))
        j0 = int(np.clip(np.searchsorted(self.bgrid, t2lo, side='left'), 0, J - 1))
        j1 = int(np.clip(np.searchsorted(self.bgrid, min(t2hi, self.dom.VSTAR), side='left'), 0, J - 1))
        return [(k, j) for k in range(k0, k1 + 1) for j in range(j0, j1 + 1)]

    def upper(self, bx, tr):
        t1lo, t1hi, t2lo, t2hi = tr[:4]
        Q = self.cellbounds(bx, soft=True)
        out = np.zeros(len(bx))
        cache = {}
        for i in range(len(bx)):
            if Q['fail'][i]:
                out[i] = np.inf; continue
            best = 0.0
            for (k, j) in self._pieces(t1lo[i], t1hi[i], t2lo[i], t2hi[i]):
                c = int(self.SEL[k, j])
                if c not in cache:
                    cache[c] = CS.form_v0w0(Q, *self.cands[c])[1]
                w4 = cache[c][i] ** 2 * (1 + 4 * U53)
                vf = self.CE0f[1] * w4 * self.FTf[c, k, j]; vh = self.CE0h[1] * w4 * self.FTh[c, k, j]
                if not (vf >= 0 and vh >= 0):                       # NaN (no enclosure): no bound
                    best = np.inf; break
                best = max(best, math.sqrt(vf) * (1 + 4 * U53), self.g1 * math.sqrt(vh) * (1 + 4 * U53))
            out[i] = best
        return out

    def lower_point(self, pt, tl, th):
        """a proved lower bound of C_P^(0,Pi)(p) for these choices: w0(p)'s lower bound times the probe lower bound of the
        face supremum (face.face_probe_cells), each with the form of p's piece"""
        tp, sp, xp = pt
        P = np.array([[[tp, tp], [sp, sp], [xp, xp]]])
        Qp = self.cellbounds(P, tier=True)
        pcs = self._pieces(tl[0], th[0], tl[1], th[1])
        if len(pcs) != 1: return 0.0
        k, j = pcs[0]; c = int(self.SEL[k, j])
        w0lo = CS.form_v0w0(Qp, *self.cands[c])[3][0]
        Qr = FC.face_probe_cells(tl[0], th[0], tl[1])
        if getattr(self, 'covvals', None) is not None and c in self.covvals:
            tr = FC.tau_ranges(self.cover)
            m = np.nonzero((tr[1] >= self.slabs[k]) & (tr[0] <= self.slabs[k + 1]) & (tr[2] <= self.bgrid[j]))[0]
            if len(m):
                val = np.maximum(self.CE0f[1] * self.covvals[c][0][m], self.g1 ** 2 * self.CE0h[1] * self.covvals[c][1][m])
                top = m[np.argsort(-val)[:12]]
                cb = self.cover[top]
                vx = []
                for i_ in range(len(top)):
                    _, v_ = FC.uv_balls(np.array([0.5 * (cb[i_, 0, 0] + cb[i_, 0, 1])]), np.array([0.5 * (cb[i_, 1, 0] + cb[i_, 1, 1])]))
                    vx.append((0.5 * (float(np.asarray(v_.lower())[0]) + float(np.asarray(v_.upper())[0])), 0.5 * (cb[i_, 2, 0] + cb[i_, 2, 1])))
                Qx = FC.face_probe_cells_vx(tl[0], th[0], tl[1], vx)
                if len(Qx): Qr = np.concatenate([Qr.reshape(-1, 3, 2), Qx]) if len(Qr) else Qx
        If_lo = float(Qp['If_lo'][0]); Ih_lo = float(Qp['Ih_lo'][0])
        v0lo_p = CS.form_v0w0(Qp, *self.cands[c])[2][0]
        sf = v0lo_p ** 2 * If_lo; sh = v0lo_p ** 2 * Ih_lo
        if len(Qr):
            Qq = self.cellbounds(Qr, tier=True)
            v0l = CS.form_v0w0(Qq, *self.cands[c])[2]
            sf = max(sf, float((v0l ** 2 * Qq['If_lo']).max())); sh = max(sh, float((v0l ** 2 * Qq['Ih_lo']).max()))
        w4 = w0lo ** 2 * (1 - 4 * U53)
        lf = math.sqrt(max(self.CE0f[0] * w4 * sf, 0.0)); lh = math.sqrt(max(self.CE0h[0] * w4 * sh, 0.0))
        return max(lf, self.g1lo * lh) * (1 - 8 * U53)
