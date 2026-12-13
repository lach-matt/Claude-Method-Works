
    # ---------------- G0f: the intrinsic Sobolev choice E of P-GRD3 (lem:tl5-hft-leaf, lem:tl5-hft-face) ----------------
    CE = {2: 0.8942, 3: 3.6375, 4: 15.710}       # C_(E,r)^2, series with tail (ce.py); the file prints the 2j1<3000 sums
    RS_ = lambda f: np.asarray(f).reshape(sh)
    DU2 = RS_(du2); DV2 = RS_(2 * c * O2); RXX = RS_(R ** 2 * np.exp(-2 * (Pp + Qq))); BR2 = RS_(bb ** 2 * e2z * R ** 2 * np.exp(-2 * (Pp + Qq)))
    M11 = RS_(R ** 2 * np.exp(2 * Pp)); M22 = RS_(R ** 2 * np.exp(2 * Qq))
    SEED1 = RS_(np.log(2 * O2 / (c * R ** 2))); SEED2 = RS_(np.log(2 * c * O2 / R ** 2))
    def mvals(t1, t2, a, vsl=slice(None)):
        A2 = np.exp(t1)[:, None, None]; B2 = np.exp(t2)[:, None, None]
        aa = DU2[a][vsl][None] / A2; dd = RXX[a][vsl][None]; off2 = BR2[a][vsl][None] / A2
        vq = DV2[a][vsl][None] / B2; mm1 = M11[a][vsl][None]; mm2 = M22[a][vsl][None]
        hm = 0.5 * (aa + dd); disc = np.sqrt((0.5 * (aa - dd)) ** 2 + off2)
        lo = np.maximum(hm - disc, 1e-300)
        lmax = np.maximum(np.maximum(hm + disc, vq), np.maximum(mm1, mm2))
        lmin = np.minimum(np.minimum(lo, vq), np.minimum(mm1, mm2))
        return np.log(lmax), np.log(lmin)
    GC = np.arange(-6, 6.001, 0.25); GT1, GT2 = [x.ravel() for x in np.meshgrid(GC, GC, indexing='ij')]
    GF = np.arange(-0.25, 0.2501, 0.05); GF1, GF2 = [x.ravel() for x in np.meshgrid(GF, GF, indexing='ij')]
    FACE_LAST = [None]                                                       # G0t: the (t1, t2) chosen per face by the last faceopt
    def faceopt(k, LG, ftype, extra=()):
        """per face Sigma_1(a, b): (alpha, beta, rho = 1) minimising max_x w0(p)^k * sup_face v0^k g; returns per-point
        log w0^k, per-face log sup v0^k g (and for each extra weight), the log face condition number and edge flags"""
        nu, nv, nx = sh
        lW = np.zeros(sh); lF = np.zeros((nu, nv)); lFx = [np.zeros((nu, nv)) for _ in extra]; lkf = np.zeros((nu, nv)); edge = 0; TSEL = np.zeros((nu, nv, 2))
        for a in range(nu):
            c1 = np.median(SEED1[a]); c2 = np.median(SEED2[a])
            lmx, lmn = mvals(c1 + GT1, c2 + GT2, a)
            lw = -(k / 2) * lmn.min(axis=2)
            if ftype == 'past':
                lf = np.maximum.accumulate(((k / 2) * lmx + LG[a][None]).max(axis=2), axis=1)
            else:
                lf = np.broadcast_to(((k / 2) * lmx[:, 0, :] + LG[a][0][None]).max(axis=1)[:, None], lw.shape)
            ib = np.argmin(lw + lf, axis=0)
            for b in range(nv):
                t1 = c1 + GT1[ib[b]] + GF1; t2 = c2 + GT2[ib[b]] + GF2
                vs = slice(0, b + 1) if ftype == 'past' else slice(None)
                lmx2, lmn2 = mvals(t1, t2, a)
                lwb = -(k / 2) * lmn2[:, b, :].min(axis=1)
                if ftype == 'past':
                    lfb = ((k / 2) * lmx2[:, :b + 1, :] + LG[a][None, :b + 1]).max(axis=(1, 2))
                else:
                    lfb = ((k / 2) * lmx2[:, 0, :] + LG[a][0][None]).max(axis=1)
                j = int(np.argmin(lwb + lfb)); TSEL[a, b, 0] = t1[j]; TSEL[a, b, 1] = t2[j]
                if abs(GT1[ib[b]]) >= 5.99 or abs(GT2[ib[b]]) >= 5.99:
                    edge += 1
                lW[a, b] = -(k / 2) * lmn2[j, b, :]
                lF[a, b] = lfb[j]
                for e_, LGx in enumerate(extra):
                    lFx[e_][a, b] = (((k / 2) * lmx2[j, :b + 1, :] + LGx[a][:b + 1]).max() if ftype == 'past'
                                     else ((k / 2) * lmx2[j, 0, :] + LGx[a][0]).max())
                fs = slice(0, b + 1)
                lkf[a, b] = 0.5 * (lmx2[j, fs, :].max() - lmn2[j, fs, :].min())
        FACE_LAST[0] = TSEL
        return lW.ravel(), lF, lFx, lkf, edge
    def face4opt():
        """level 4, face Sigma_1(t, v*): minimise [w0^6 R^1.5]_t [v0^6 R^-3]_t^(1/2) [v0^6 R^-3 max(..)]_t^(1/2), scaled so w0 >= 1"""
        nu, nv, nx = sh
        R3 = RS_(R ** -3); R15 = RS_(R ** 1.5); mx3 = RS_(np.maximum(1 + 18 * Ddg ** 2, 2 * dgam ** 2)); mx2 = RS_(np.maximum(1 + 8 * Ddg ** 2, 2 * dgam ** 2))
        out = {k_: np.zeros(nu) for k_ in ('x3', 'x4', 'mt', 't3', 't2', 'v6', 'v4', 'kf', 't30', 't31')}
        A30 = RS_(1 + 18 * Ddg ** 2); A31 = RS_(2 * dgam ** 2)
        out['m_nodes'] = np.zeros(sh); out['v6R3'] = np.zeros(sh)
        for a in range(nu):
            c1 = np.median(SEED1[a]); c2 = np.median(SEED2[a])
            def obj(t1, t2):
                lmx, lmn = mvals(t1, t2, a)
                o = ((-3 * lmn + np.log(R15[a])[None]).max(axis=(1, 2)) + 0.5 * (3 * lmx + np.log(R3[a])[None]).max(axis=(1, 2))
                     + 0.5 * (3 * lmx + np.log(R3[a] * mx3[a])[None]).max(axis=(1, 2)))
                return o, lmx, lmn
            o, _, _ = obj(c1 + GT1, c2 + GT2); i = int(np.argmin(o))
            o2, lmx, lmn = obj(c1 + GT1[i] + GF1, c2 + GT2[i] + GF2); j = int(np.argmin(o2))
            lmx, lmn = lmx[j], lmn[j]
            sc = lmn.max(); lmx = lmx - sc; lmn = lmn - sc                       # w0 >= 1 on the face
            out['x3'][a] = np.exp((3 * lmx + np.log(R3[a])).max()); out['x4'][a] = np.exp((4 * lmx + np.log(R3[a])).max())
            out['mt'][a] = np.exp((-3 * lmn + np.log(R15[a])).max()); out['m_nodes'][a] = np.exp(-3 * lmn + np.log(R15[a])); out['v6R3'][a] = np.exp(3 * lmx + np.log(R3[a]))
            out['t3'][a] = np.exp((3 * lmx + np.log(R3[a] * mx3[a])).max()); out['t2'][a] = np.exp((2 * lmx + np.log(R3[a] * mx2[a])).max())
            out['v6'][a] = np.exp(3 * lmx.max()); out['v4'][a] = np.exp(2 * lmx.max()); out['kf'][a] = np.exp(0.5 * (lmx.max() - lmn.min()))
            out['t30'][a] = np.exp((3 * lmx + np.log(R3[a] * A30[a])).max()); out['t31'][a] = np.exp((3 * lmx + np.log(R3[a] * A31[a])).max())
        return out
    t0f = time.time()
    gS = RS_(np.log(R ** -3 * ((1 + 8 * Ddg ** 2) / (2 * O2 * zlb) + 2 * kk1)))
    lW_CS, lF_CS, _, lkf_CS, ed1 = faceopt(4, gS, 'past')
    CS_E = np.sqrt(6 * CE[2] * np.exp(lW_CS + np.repeat(lF_CS[:, :, None], sh[2], axis=2).ravel()))
    lW_S0, lF_S0, _, _, ed2 = faceopt(4, np.zeros(sh), 'Sa')
    C00_E = np.sqrt(86 * np.pi ** 2 * 6 * CE[2] * np.exp(lW_S0 + np.repeat(lF_S0[:, :, None], sh[2], axis=2).ravel()))
    F4 = face4opt()
    lW_p, lF_p, _, lkf_p, _ = faceopt(4, np.zeros(sh), 'past')
    # seed condition numbers (computed): pointwise at the point's own seed, and over the face with the seed at its tip
    lmx_s = []; lkseed = np.zeros(sh)
    for a in range(sh[0]):
        for b in range(sh[1]):
            lmx_, lmn_ = mvals(SEED1[a, b], SEED2[a, b], a)
            lkseed[a, b] = 0.5 * (lmx_[0, b] - lmn_[0, b])
    lkfseed = np.zeros(sh[:2])
    for a in range(sh[0]):
        for b in range(sh[1]):
            lmx_, lmn_ = mvals(np.array([np.median(SEED1[a, b])]), np.array([np.median(SEED2[a, b])]), a)
            lkfseed[a, b] = 0.5 * (lmx_[0, :b + 1].max() - lmn_[0, :b + 1].min())
    KAPPA = dict(point_seed_max=float(np.exp(lkseed.max())), point_seed_med=float(np.exp(np.median(lkseed))),
                 face_seed_max=float(np.exp(lkfseed.max())), face_seed_med=float(np.exp(np.median(lkfseed))),
                 face_opt_CS_max=float(np.exp(lkf_CS.max())), face_opt_CS_med=float(np.exp(np.median(lkf_CS))), face_opt_pure_max=float(np.exp(lkf_p.max())), face_opt_pure_med=float(np.exp(np.median(lkf_p))),
                 face4_max=float(F4['kf'].max()), face4_med=float(np.median(F4['kf'])), edges=ed1 + ed2,
                 merged_w4v4_max=float(np.log10((w2.reshape(sh) ** 2 * cummax_v((v2 ** 2).reshape(sh))[:, :, None]).max())),
                 E_w4v4_max=float(np.log10(np.exp(lW_p.reshape(sh) + np.repeat(lF_p[:, :, None], sh[2], axis=2)).max())),
                 merged_w4v4_med=float(np.log10(np.median(w2.reshape(sh) ** 2 * cummax_v((v2 ** 2).reshape(sh))[:, :, None]))),
                 E_w4v4_med=float(np.log10(np.median(np.exp(lW_p.reshape(sh) + np.repeat(lF_p[:, :, None], sh[2], axis=2))))),
                 CS_ratio=float(np.log10(np.max(CS_E) / np.max(CS))), C00_ratio=float(np.log10(np.max(C00_E) / np.max(C00))))
    print('[%s] u* %.2f E faces %.0f s: kappa %s' % (TAG, ust, time.time() - t0f, {k_: round(v_, 3) for k_, v_ in KAPPA.items()}), flush=True)
    row['kappa'] = KAPPA
