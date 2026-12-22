def stage2t(S1, Sd, kmax, kmin, mu, nsup, psup, timing, Xm3, rhoP, nb=4, full=False, mutant=None, lim=2.0e6, mu_cut=1e-2):
    """the cover of stage2c with first-order models in w = (theta1, theta2, delta_t, delta_sigma, delta_x) in [-1, 1]^5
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
        X0b = np.ascontiguousarray(X0[:, boxc]).reshape(nw, -1); X1b = np.ascontiguousarray(X1[:, :, boxc]).reshape(3, nw, -1)
        Xrb = np.ascontiguousarray(Xr[:, boxc]).reshape(nw, -1)
        Xab = np.abs(X0b) + np.abs(X1b).sum(axis=0)
        XL = None
        if NL:
            XL = (np.abs(X0[:, lowc]) + np.abs(X1[:, :, lowc]).sum(axis=0) + Xr[:, lowc]).reshape(nw, -1)
        del X0, X1, Xr
        A0 = np.concatenate([Amid[n] for n in range(k + 1)]).reshape(nw, -1)
        A1 = np.concatenate([Alin[n] for n in range(k + 1)], axis=1).reshape(3, nw, -1)
        Ar = np.concatenate([Arad[n] for n in range(k + 1)]).reshape(nw, -1)
        Aa = np.abs(A0) + np.abs(A1).sum(axis=0)
        M, Mabs, rowJ, rowm1, rowm2 = expansion_matrix(k, Sd.side)
        wtop = [np.where(alen == k, np.minimum(a3 + 1, 2), 0)[:, None] * psup[i_] * rhoP[i_][None, :] for i_ in range(2)]
        assert np.all(np.diff(rowJ) >= 0)
        starts = np.searchsorted(rowJ, np.arange(nJ + 1))
        nrJmax = int(np.diff(starts).max())
        gam = 4 * (nrJmax + 8) * UR
        mL1 = (np.abs(rowm1) + np.abs(rowm2)).astype(float)
        GJb = np.zeros((len(boxes), nJ, nc))
        W0 = np.zeros((len(boxes), nc)); Wj = np.zeros((len(boxes), 5, nc)); W2 = np.zeros((len(boxes), nc))
        per_row = max(1, NB) * 15 * nc
        Jc = max(1, int(lim / (per_row * (len(rowJ) / nJ))))
        cols = NB * 15 * nc
        for J0 in range(0, nJ, Jc):
            tp0 = time.time(); cp0 = time.process_time()
            J1 = min(nJ, J0 + Jc)
            r0, r1 = starts[J0], starts[J1]
            nr = r1 - r0
            nJc = J1 - J0
            sh = (nJc, NB, 15, nc)
            if nr == 0:
                GJb[:, J0:J1] = ETA
                continue
            Mr = M[r0:r1]; Mar = Mabs[r0:r1]
            jl = rowJ[r0:r1] - J0
            Sg = _csr((np.ones(nr), (jl, np.arange(nr))), shape=(nJc, nr))
            # the low terms: phase-free, |z|^e <= 1
            YL = np.zeros((nJc, 15, nc))
            if NL:
                CL_ = ((Sg @ Mar) @ XL).reshape(nJc, NL, 15, nc) * (1 + (8 * nw + 16) * UR)
                YL = np.einsum('jbRx,bx->jRx', _tt_apply(CL_, absval=True), ZL) * (1 + 2 * (NL + 4) * UR)
            G0 = (Mr @ X0b).reshape(nr, NB, 15, nc)
            G1 = np.stack([(Mr @ X1b[i]) for i in range(3)]).reshape(3, nr, NB, 15, nc)
            Gr = (Mar @ Xrb + (8 * nw + 8) * UR * (Mar @ Xab)).reshape(nr, NB, 15, nc)
            e = 0.5 * np.abs(rowm1[r0:r1, None] + off[None, :]).astype(float)
            g0, gx, gr = _powtm(Xc[None, None, :], Xh[None, None, :], Xe[None, None, :], Xlo[None, None, :], Xhi[None, None, :], e[:, :, None])
            P0, P1, Pr = _mulx(G0, G1, Gr, g0[:, None], gx[:, None], gr[:, None])
            del G0, G1, Gr
            H0 = _tt_apply(P0)
            H1 = np.stack([_tt_apply(P1[i]) for i in range(3)])
            Hr = _tt_apply(Pr + 16 * UR * (np.abs(P0) + np.abs(P1).sum(axis=0)), absval=True) * (1 + 32 * UR)
            del P0, P1, Pr
            aH0 = np.abs(H0); sH1 = np.abs(H1).sum(axis=0)
            ml = mL1[r0:r1][:, None, None, None]
            remrow = (0.5 * d * d * ml ** 2) * aH0 + (d * ml + 0.5 * d * d * ml ** 2) * sH1 + Hr + gam * (1 + 2 * d * ml) * (aH0 + sH1)
            Rem = (Sg @ remrow.reshape(nr, -1)).reshape(sh) * (1 + 16 * UR)
            del remrow, aH0, sH1, Hr
            HH = np.concatenate([H0.reshape(nr, -1)] + [H1[i].reshape(nr, -1) for i in range(3)], axis=1)
            H0f = H0.reshape(nr, -1)
            del H1
            Q0 = (Mr @ A0).reshape(nr, NA, nc); Q1 = np.stack([(Mr @ A1[i]) for i in range(3)]).reshape(3, nr, NA, nc)
            Qr = (Mar @ Ar + (8 * nw + 8) * UR * (Mar @ Aa)).reshape(nr, NA, nc)
            ea = 0.5 * np.abs(rowm1[r0:r1]).astype(float)
            h0, hx, hr = _powtm(Xc[None, :], Xh[None, :], Xe[None, :], Xlo[None, :], Xhi[None, :], ea[:, None])
            Q0, Q1, Qr = _mulx(Q0, Q1, Qr, h0[:, None], hx[:, None], hr[:, None])
            aQ0 = np.abs(Q0); sQ1 = np.abs(Q1).sum(axis=0); mla = mL1[r0:r1][:, None, None]
            shA = (nJc, NA, nc)
            RemA = (Sg @ ((0.5 * d * d * mla ** 2) * aQ0 + (d * mla + 0.5 * d * d * mla ** 2) * sQ1 + Qr
                          + gam * (1 + 2 * d * mla) * (aQ0 + sQ1)).reshape(nr, -1)).reshape(shA) * (1 + 16 * UR)
            QQ = np.concatenate([Q0.reshape(nr, -1)] + [Q1[i].reshape(nr, -1) for i in range(3)], axis=1)
            Q0f = Q0.reshape(nr, -1)
            del Q1, Qr, aQ0, sQ1
            m1c = rowm1[r0:r1].astype(float); m2c = rowm2[r0:r1].astype(float); ar_ = np.arange(nr)
            colsA = NA * nc
            tp1 = time.time(); tP += tp1 - tp0; cp1 = time.process_time(); cP += cp1 - cp0
            for ib, (p1_, p2_) in enumerate(boxes):
                ph = np.exp(1j * (m1c * p1_ + m2c * p2_))
                E0 = _csr((ph, (jl, ar_)), shape=(nJc, nr))
                E1 = _csr((1j * d * m1c * ph, (jl, ar_)), shape=(nJc, nr))
                E2 = _csr((1j * d * m2c * ph, (jl, ar_)), shape=(nJc, nr))
                F = (E0 @ HH).real
                cj = np.empty((5,) + sh)
                cj[0] = (E1 @ H0f).real.reshape(sh); cj[1] = (E2 @ H0f).real.reshape(sh)
                for i in range(3):
                    cj[2 + i] = F[:, (i + 1) * cols:(i + 2) * cols].reshape(sh)
                h0_, hj_ = _lin_abs(F[:, :cols].reshape(sh), cj, Rem)
                Y0 = np.einsum('jbRx,bx->jRx', h0_, ZB) + YL
                Yj = np.einsum('ljbRx,bx->ljRx', hj_, ZB)
                FA = (E0 @ QQ).real
                caj = np.empty((5,) + shA)
                caj[0] = (E1 @ Q0f).real.reshape(shA); caj[1] = (E2 @ Q0f).real.reshape(shA)
                for i in range(3):
                    caj[2 + i] = FA[:, (i + 1) * colsA:(i + 2) * colsA].reshape(shA)
                a0_, aj_ = _lin_abs(FA[:, :colsA].reshape(shA), caj, RemA)
                for i_ in range(2):
                    Y0[:, slot[i_]] += np.einsum('jax,ax->jx', a0_, wtop[i_])
                    Yj[:, :, slot[i_]] += np.einsum('ljax,ax->ljx', aj_, wtop[i_])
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
            del HH, H0, H0f, QQ, Q0, Q0f, Rem, RemA
        Gdom = GJb.max(axis=0)
        GJ = Gdom if full else Gdom[word_orbits(k)].max(axis=0)
        Gw2 = W0 + 2 * np.abs(Wj).sum(axis=1) + W2
        Gw = np.sqrt(Gw2.max(axis=0) * (1 + (64 + 2 * nJ) * UR)) * (1 + 4 * UR)
        res[k] = dict(GJ=GJ, Gmax=GJ.max(axis=0), Garg=GJ.argmax(axis=0), Gw=Gw, Gbox=GJb.max(axis=1), Gwbox=np.sqrt(Gw2),
                      NB=NB, NL=NL)
    timing['stage2t'] = time.time() - t0; timing['stage2t_X'] = tX; timing['stage2t_prep'] = tP; timing['stage2t_boxes'] = tB
    timing['cpu_stage2t'] = time.process_time() - c0; timing['cpu_stage2t_X'] = cX; timing['cpu_stage2t_prep'] = cP
    timing['cpu_stage2t_boxes'] = cB
    return res

