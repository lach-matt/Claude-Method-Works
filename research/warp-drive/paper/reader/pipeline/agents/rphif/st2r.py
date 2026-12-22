def stage2r(S1, Sd, kmax, kmin, mu, nsup, psup, timing, Xm3, rhoP, nb=4, full=False, mutant=None, lim=2.0e6, mu_cut=1e-2):
    """PHI-F (PHIC_S2ROWS, the default; 0 = stage2t, the adopted copy): stage2t with every phase-box column and the top
    terms restricted to the rows on which they can be nonzero.  All complex words of a row (J, m) have the length k minus
    the number of Cartan letters of J (_row_len); X^(q,alpha)_w = sum over U with |U| >= |alpha| vanishes identically
    when |w| < |alpha| (stage 1 never writes a_alpha(v) for |alpha| > |v|), so the columns of order a = |alpha| take only
    the rows of length >= a, and only the words J that have such rows; the rows and words left out give exact zeros in
    stage2t (F, its slopes and Rem all 0, so |c| is bounded by 0).  The top terms likewise take only |alpha| = k and the
    rows of length k.  What changes is the order of the floating sums over the columns, which stage2t's rounding factors
    cover in any order.
    stage2t: the cover of stage2c with first-order models in w = (theta1, theta2, delta_t, delta_sigma, delta_x) in [-1, 1]^5
    (phase box phi0 + d theta, cell centre + half-widths delta): c^(q,alpha)_MN(w) = c0 + cj.w + [-rc, rc]; |c| bounded by
    a linear function where c has one sign on the box (else by its sup); Y_MN linear; G_J^2 = sum_MN Y^2 and the root
    over the words bounded on the box by the quadratic form (Q0 + 2 sum_j |sum Y0 Y_j| + sum (sum_j |Y_j|)^2).
    Terms (q, alpha) whose weight's power of mu is at most mu_cut (only when mu < 1) are bounded without the phases:
    c <= sum over the word's complex expansion of |coefficient| (|X0| + sum|X1| + Xr), |z|^e <= 1."""
    t0 = time.time(); tX = tP = tB = 0.0; c0 = time.process_time(); cP = cB = 0.0
    Lmid, Lrad, Amid, Arad, Llin, Alin = S1['Lmid'], S1['Lrad'], S1['Amid'], S1['Arad'], S1['Llin'], S1['Alin']
    idx = S1['idx']; NA = len(idx)
    alen = np.array([sum(a) for a in idx]); a3 = np.array([a[2] for a in idx])
    apos = {a: i for i, a in enumerate(idx)}
    aplus = np.array([apos.get((a[0], a[1], a[2] + 1), -1) for a in idx])
    nc = Lmid[0].shape[-1]
    off = np.array([FMODE1[M] + FMODE1[N_] for (M, N_) in CIJ])
    m1w = {k: np.array([sum(SGN[L][0] for L in w if L) for w in itertools.product(range(5), repeat=k)]) for k in range(kmax + 1)}
    boxes, d = phase_boxes(nb, full)
    slot = (C11, C22) if Sd.side == 'A' else (C22, C11)
    Xc, Xlin, Xe = Xm3
    Xh = Xlin[2]
    Xe = Xe + np.abs(Xlin[0]) + np.abs(Xlin[1])
    Xlo = Xc - np.abs(Xh) - Xe; Xhi = Xc + np.abs(Xh) + Xe
    Xlo = Xlo * (1 - 4 * UR) - ETA; Xhi = Xhi * (1 + 4 * UR) + ETA
    from scipy.sparse import csr_matrix as _csr
    res = {}
    X0n, X1n, Xrn = {}, {}, {}
    for kk in range(0, kmax + 1):
        CWk = list(itertools.product(range(5), repeat=kk))
        nw = len(CWk)
        X0 = np.zeros((nw, NA, 8, 15, nc), complex); X1 = np.zeros((3, nw, NA, 8, 15, nc), complex)
        Xr = np.zeros((nw, NA, 8, 15, nc)); Xa = np.zeros((nw, NA, 8, 15, nc))
        for m in range(0, kk + 1):
            n = kk - m
            for Us in _subsets(kk, m):
                cpos = [p_ for p_ in range(kk) if p_ not in Us]
                vi = np.array([S1['wid'][m][tuple(w[p_] for p_ in Us)] for w in CWk])
                ui = np.array([S1['wid'][n][tuple(w[p_] for p_ in cpos)] for w in CWk])
                qa = m1w[m][vi]; ql = m1w[n][ui][:, None] + off[None, :]
                ex = np.where(qa[:, None] * ql < 0, np.minimum(np.abs(qa)[:, None], np.abs(ql)), 0)
                am_ = alen <= m                                                   # a_alpha(v) = 0 for |alpha| > |v|
                a0 = Amid[m][vi][:, am_, None, None, :]; a1 = Alin[m][:, vi][:, :, am_, None, None, :]; ar = Arad[m][vi][:, am_, None, None, :]
                l0 = Lmid[n][ui][:, None]; l1 = Llin[n][:, ui][:, :, None]; lr = Lrad[n][ui][:, None]
                p0, p1, pr = _tmmul(a0, a1, ar, l0, l1, lr)
                g0, gx, gr = _powtm(Xc[None, None, :], Xh[None, None, :], Xe[None, None, :], Xlo[None, None, :], Xhi[None, None, :],
                                    ex[:, :, None])
                q0, q1, qr = _mulx(p0, p1, pr, g0[:, None, None], gx[:, None, None], gr[:, None, None])
                X0[:, am_] += q0; X1[:, :, am_] += q1; Xr[:, am_] += qr; Xa[:, am_] += np.abs(q0) + np.abs(q1).sum(axis=0)
                del p0, p1, pr, q0, q1, qr
        Xr = Xr + 4 * (2 ** kk + 2) * UR * Xa
        X0n[kk] = X0; X1n[kk] = X1; Xrn[kk] = Xr
    tX = time.time() - t0; cX = time.process_time() - c0
    for k in range(max(kmin, 1), kmax + 1):
        nJ = 7 ** k
        Z = np.zeros((NA, 8, nc)); P8 = np.zeros((NA, 8))                       # weights and their powers of mu
        for ia in range(NA):
            if alen[ia] > k:
                continue
            Z[ia, :6] = mu ** ((k - alen[ia]) / 2) * nsup[ia]; P8[ia, :6] = mu ** ((k - alen[ia]) / 2)
            if alen[ia] < k:
                for i_ in range(2):
                    Z[ia, 6 + i_] = mu ** ((k - alen[ia] - 1) / 2) / (a3[ia] + 1) * psup[i_, aplus[ia]]
                    P8[ia, 6 + i_] = mu ** ((k - alen[ia] - 1) / 2)
        if mutant == 'drop_q5':
            Z[:, 5] = 0.0
        live = (Z.reshape(NA * 8, nc) > 0).any(axis=1)
        boxc = np.nonzero(live & ((P8.reshape(-1) > mu_cut) | (mu >= 1.0)))[0]
        lowc = np.nonzero(live & ~((P8.reshape(-1) > mu_cut) | (mu >= 1.0)))[0]
        NB, NL = len(boxc), len(lowc)
        ZB = Z.reshape(NA * 8, nc)[boxc]; ZL = Z.reshape(NA * 8, nc)[lowc]
        X0 = np.concatenate([X0n[n] for n in range(k + 1)]); nw = X0.shape[0]
        X0 = X0.reshape(nw, NA * 8, 15 * nc)
        X1 = np.concatenate([X1n[n] for n in range(k + 1)], axis=1).reshape(3, nw, NA * 8, 15 * nc)
        Xr = np.concatenate([Xrn[n] for n in range(k + 1)]).reshape(nw, NA * 8, 15 * nc)
        rlen = _row_len(k, Sd.side)
        bia = boxc // 8
        grp = []
        for a_ in sorted(set(alen[bia].tolist())):
            cg = boxc[alen[bia] == a_]
            g = dict(a=a_, nb=len(cg), ZB=Z.reshape(NA * 8, nc)[cg])
            g['X0b'] = np.ascontiguousarray(X0[:, cg]).reshape(nw, -1)
            g['X1b'] = np.ascontiguousarray(X1[:, :, cg]).reshape(3, nw, -1)
            g['Xrb'] = np.ascontiguousarray(Xr[:, cg]).reshape(nw, -1)
            g['Xab'] = np.abs(g['X0b']) + np.abs(g['X1b']).sum(axis=0)
            grp.append(g)
        XL = None
        if NL:
            XL = (np.abs(X0[:, lowc]) + np.abs(X1[:, :, lowc]).sum(axis=0) + Xr[:, lowc]).reshape(nw, -1)
        del X0, X1, Xr
        ak = np.nonzero(alen == k)[0]; NAk = len(ak)
        A0 = np.concatenate([Amid[n] for n in range(k + 1)])[:, ak].reshape(nw, -1)
        A1 = np.concatenate([Alin[n] for n in range(k + 1)], axis=1)[:, :, ak].reshape(3, nw, -1)
        Ar = np.concatenate([Arad[n] for n in range(k + 1)])[:, ak].reshape(nw, -1)
        Aa = np.abs(A0) + np.abs(A1).sum(axis=0)
        M, Mabs, rowJ, rowm1, rowm2 = expansion_matrix(k, Sd.side)
        wtop = [(np.where(alen == k, np.minimum(a3 + 1, 2), 0)[:, None] * psup[i_] * rhoP[i_][None, :])[ak] for i_ in range(2)]
        assert np.all(np.diff(rowJ) >= 0)
        starts = np.searchsorted(rowJ, np.arange(nJ + 1))
        nrJmax = int(np.diff(starts).max())
        gam = 4 * (nrJmax + 8) * UR
        mL1 = (np.abs(rowm1) + np.abs(rowm2)).astype(float)
        GJb = np.zeros((len(boxes), nJ, nc))
        W0 = np.zeros((len(boxes), nc)); Wj = np.zeros((len(boxes), 5, nc)); W2 = np.zeros((len(boxes), nc))
        per_row = max(1, NB) * 15 * nc
        Jc = max(1, int(lim / (per_row * (len(rowJ) / nJ))))
        for J0 in range(0, nJ, Jc):
            tp0 = time.time(); cp0 = time.process_time()
            J1 = min(nJ, J0 + Jc)
            r0, r1 = starts[J0], starts[J1]
            nr = r1 - r0
            nJc = J1 - J0
            if nr == 0:
                GJb[:, J0:J1] = ETA
                continue
            Mr = M[r0:r1]; Mar = Mabs[r0:r1]
            jl = rowJ[r0:r1] - J0
            rl = rlen[r0:r1]
            Sg = _csr((np.ones(nr), (jl, np.arange(nr))), shape=(nJc, nr))
            # the low terms: phase-free, |z|^e <= 1
            YL = np.zeros((nJc, 15, nc))
            if NL:
                CL_ = ((Sg @ Mar) @ XL).reshape(nJc, NL, 15, nc) * (1 + (8 * nw + 16) * UR)
                YL = np.einsum('jbRx,bx->jRx', _tt_apply(CL_, absval=True), ZL) * (1 + 2 * (NL + 4) * UR)
            live_g = []
            for g in grp:
                sel = np.nonzero(rl >= g['a'])[0]
                if len(sel) == 0:
                    continue
                Ju, jinv = np.unique(jl[sel], return_inverse=True)
                nrg = len(sel); nJg = len(Ju); NBg = g['nb']; shg = (nJg, NBg, 15, nc)
                Sgg = _csr((np.ones(nrg), (jinv, np.arange(nrg))), shape=(nJg, nrg))
                Mg = Mr[sel]; Mag = Mar[sel]
                G0 = (Mg @ g['X0b']).reshape(nrg, NBg, 15, nc)
                G1 = np.stack([(Mg @ g['X1b'][i]) for i in range(3)]).reshape(3, nrg, NBg, 15, nc)
                Gr = (Mag @ g['Xrb'] + (8 * nw + 8) * UR * (Mag @ g['Xab'])).reshape(nrg, NBg, 15, nc)
                e = 0.5 * np.abs(rowm1[r0:r1][sel, None] + off[None, :]).astype(float)
                g0, gx, gr = _powtm(Xc[None, None, :], Xh[None, None, :], Xe[None, None, :], Xlo[None, None, :], Xhi[None, None, :], e[:, :, None])
                P0, P1, Pr = _mulx(G0, G1, Gr, g0[:, None], gx[:, None], gr[:, None])
                del G0, G1, Gr
                H0 = _tt_apply(P0)
                H1 = np.stack([_tt_apply(P1[i]) for i in range(3)])
                Hr = _tt_apply(Pr + 16 * UR * (np.abs(P0) + np.abs(P1).sum(axis=0)), absval=True) * (1 + 32 * UR)
                del P0, P1, Pr
                aH0 = np.abs(H0); sH1 = np.abs(H1).sum(axis=0)
                ml = mL1[r0:r1][sel][:, None, None, None]
                remrow = (0.5 * d * d * ml ** 2) * aH0 + (d * ml + 0.5 * d * d * ml ** 2) * sH1 + Hr + gam * (1 + 2 * d * ml) * (aH0 + sH1)
                Rem = (Sgg @ remrow.reshape(nrg, -1)).reshape(shg) * (1 + 16 * UR)
                del remrow, aH0, sH1, Hr
                HH = np.concatenate([H0.reshape(nrg, -1)] + [H1[i].reshape(nrg, -1) for i in range(3)], axis=1)
                del H1
                live_g.append(dict(Ju=Ju, jinv=jinv, nrg=nrg, shg=shg, cols=NBg * 15 * nc, HH=HH, H0f=H0.reshape(nrg, -1), Rem=Rem,
                                   m1=rowm1[r0:r1][sel].astype(float), m2=rowm2[r0:r1][sel].astype(float), ZB=g['ZB']))
                del H0
            selt = np.nonzero(rl >= k)[0]
            top = None
            if len(selt) and NAk:
                Jut, jinvt = np.unique(jl[selt], return_inverse=True)
                nrt = len(selt); nJt = len(Jut)
                Mt = Mr[selt]; Mat = Mar[selt]
                Q0 = (Mt @ A0).reshape(nrt, NAk, nc); Q1 = np.stack([(Mt @ A1[i]) for i in range(3)]).reshape(3, nrt, NAk, nc)
                Qr = (Mat @ Ar + (8 * nw + 8) * UR * (Mat @ Aa)).reshape(nrt, NAk, nc)
                ea = 0.5 * np.abs(rowm1[r0:r1][selt]).astype(float)
                h0, hx, hr = _powtm(Xc[None, :], Xh[None, :], Xe[None, :], Xlo[None, :], Xhi[None, :], ea[:, None])
                Q0, Q1, Qr = _mulx(Q0, Q1, Qr, h0[:, None], hx[:, None], hr[:, None])
                aQ0 = np.abs(Q0); sQ1 = np.abs(Q1).sum(axis=0); mla = mL1[r0:r1][selt][:, None, None]
                shA = (nJt, NAk, nc)
                Sgt = _csr((np.ones(nrt), (jinvt, np.arange(nrt))), shape=(nJt, nrt))
                RemA = (Sgt @ ((0.5 * d * d * mla ** 2) * aQ0 + (d * mla + 0.5 * d * d * mla ** 2) * sQ1 + Qr
                               + gam * (1 + 2 * d * mla) * (aQ0 + sQ1)).reshape(nrt, -1)).reshape(shA) * (1 + 16 * UR)
                QQ = np.concatenate([Q0.reshape(nrt, -1)] + [Q1[i].reshape(nrt, -1) for i in range(3)], axis=1)
                top = dict(Ju=Jut, jinv=jinvt, nrg=nrt, shA=shA, colsA=NAk * nc, QQ=QQ, Q0f=Q0.reshape(nrt, -1), RemA=RemA,
                           m1=rowm1[r0:r1][selt].astype(float), m2=rowm2[r0:r1][selt].astype(float))
                del Q0, Q1, Qr, aQ0, sQ1
            tp1 = time.time(); tP += tp1 - tp0; cp1 = time.process_time(); cP += cp1 - cp0
            for ib, (p1_, p2_) in enumerate(boxes):
                Y0 = YL.copy()
                Yj = np.zeros((5, nJc, 15, nc))
                for g in live_g:
                    ph = np.exp(1j * (g['m1'] * p1_ + g['m2'] * p2_)); ar_ = np.arange(g['nrg']); nJg = len(g['Ju'])
                    E0 = _csr((ph, (g['jinv'], ar_)), shape=(nJg, g['nrg']))
                    E1 = _csr((1j * d * g['m1'] * ph, (g['jinv'], ar_)), shape=(nJg, g['nrg']))
                    E2 = _csr((1j * d * g['m2'] * ph, (g['jinv'], ar_)), shape=(nJg, g['nrg']))
                    F = (E0 @ g['HH']).real
                    sh = g['shg']; cols = g['cols']
                    cj = np.empty((5,) + sh)
                    cj[0] = (E1 @ g['H0f']).real.reshape(sh); cj[1] = (E2 @ g['H0f']).real.reshape(sh)
                    for i in range(3):
                        cj[2 + i] = F[:, (i + 1) * cols:(i + 2) * cols].reshape(sh)
                    h0_, hj_ = _lin_abs(F[:, :cols].reshape(sh), cj, g['Rem'])
                    Y0[g['Ju']] += np.einsum('jbRx,bx->jRx', h0_, g['ZB'])
                    Yj[:, g['Ju']] += np.einsum('ljbRx,bx->ljRx', hj_, g['ZB'])
                if top is not None:
                    t_ = top
                    ph = np.exp(1j * (t_['m1'] * p1_ + t_['m2'] * p2_)); ar_ = np.arange(t_['nrg']); nJt = len(t_['Ju'])
                    E0 = _csr((ph, (t_['jinv'], ar_)), shape=(nJt, t_['nrg']))
                    E1 = _csr((1j * d * t_['m1'] * ph, (t_['jinv'], ar_)), shape=(nJt, t_['nrg']))
                    E2 = _csr((1j * d * t_['m2'] * ph, (t_['jinv'], ar_)), shape=(nJt, t_['nrg']))
                    FA = (E0 @ t_['QQ']).real
                    shA = t_['shA']; colsA = t_['colsA']
                    caj = np.empty((5,) + shA)
                    caj[0] = (E1 @ t_['Q0f']).real.reshape(shA); caj[1] = (E2 @ t_['Q0f']).real.reshape(shA)
                    for i in range(3):
                        caj[2 + i] = FA[:, (i + 1) * colsA:(i + 2) * colsA].reshape(shA)
                    a0_, aj_ = _lin_abs(FA[:, :colsA].reshape(shA), caj, t_['RemA'])
                    for i_ in range(2):
                        Y0[t_['Ju'], slot[i_]] += np.einsum('jax,ax->jx', a0_, wtop[i_])
                        Yj[:, t_['Ju'], slot[i_]] += np.einsum('ljax,ax->ljx', aj_, wtop[i_])
                Y0 = Y0 * (1 + 2 * (NA * 8 + 8) * UR) + ETA
                Yj_abs = np.abs(Yj).sum(axis=0) * (1 + 2 * (NA * 8 + 8) * UR)
                q0 = np.einsum('R,jRx->jx', CMUL, Y0 ** 2)
                qj = np.einsum('R,jRx,ljRx->ljx', CMUL, Y0, Yj)
                q2 = np.einsum('R,jRx->jx', CMUL, Yj_abs ** 2)
                junk = 64 * UR * (q0 + q2 + np.einsum('R,jRx->jx', CMUL, Y0 * Yj_abs))
                GJ2 = q0 + 2 * np.abs(qj).sum(axis=0) + q2 + junk
                GJb[ib, J0:J1] = np.sqrt(GJ2 * (1 + 8 * UR)) * (1 + 4 * UR)
                W0[ib] += q0.sum(axis=0) + junk.sum(axis=0)
                Wj[ib] += qj.sum(axis=1)
                W2[ib] += q2.sum(axis=0)
            tB += time.time() - tp1; cB += time.process_time() - cp1
            del live_g, top
        Gdom = GJb.max(axis=0)
        GJ = Gdom if full else Gdom[word_orbits(k)].max(axis=0)
        Gw2 = W0 + 2 * np.abs(Wj).sum(axis=1) + W2
        Gw = np.sqrt(Gw2.max(axis=0) * (1 + (64 + 2 * nJ) * UR)) * (1 + 4 * UR)
        res[k] = dict(GJ=GJ, Gmax=GJ.max(axis=0), Garg=GJ.argmax(axis=0), Gw=Gw, Gbox=GJb.max(axis=1), Gwbox=np.sqrt(Gw2),
                      NB=NB, NL=NL)
    timing['stage2t'] = time.time() - t0; timing['stage2t_X'] = tX; timing['stage2t_prep'] = tP; timing['stage2t_boxes'] = tB
    timing['cpu_stage2t'] = time.process_time() - c0; timing['cpu_stage2t_X'] = cX; timing['cpu_stage2t_prep'] = cP
    timing['cpu_stage2t_boxes'] = cB; timing['stage2'] = 'stage2r'
    return res




