
    # ---------------- G0h: P-GRD5 (sec:tl5-hfv) ----------------
    THETAS = [float(x) for x in os.environ.get('G0H_THETAS', '0,0.25,0.5,0.75,1').split(',')]
    TH2 = [float(x) for x in os.environ.get('G0H_TH2', '0.003,0.01,0.03,0.1,0.2,0.3,0.5').split(',')]
    RBUD = [float(x) for x in os.environ.get('G0H_R', '0.01,0.03,0.1,0.2').split(',')]
    HYPS = os.environ.get('G0H_HYPS', ',nw').split(',')
    SQ2h = SQ(2) + 0.5
    c1coef = float((np.minimum(c, KAP) / (c + KAP)).min()) / SQ2h          # cap on Sigma_1 per unit vartheta_1
    c2coef = float((KAP * c / (1 + KAP * c)).min()) / SQ2h                # cap on Sigma_2 per unit vartheta_2
    PAIRS = []
    for t2 in TH2:
        t1m = max(1e-3, min(0.95, t2 * c2coef / c1coef))
        PAIRS.append((t1m, t2)); PAIRS.append((t2, t2))
    PAIRS = sorted(set(PAIRS))
    Aco = 1 / zlb + 1 / c
    f2old = 2 * O * np.sqrt(1 + Aco)
    f2mask = (c / zlb ** 2 + 1 / zlb) <= 2                                  # lem:tl5-hfv-conv as fixed (c3506861): split only there
    f2o = np.where(f2mask, SQ(2) * O * np.sqrt(Aco * (1 + c * Aco)), f2old); f2i = np.where(f2mask, SQ(2) * O * np.sqrt(1 / Aco + c), f2old)
    row['caps'] = dict(c1coef=c1coef, c2coef=c2coef, cstar_kap_half=float(cstar * KAP / 2), pairs=PAIRS, f2mask_frac=float(f2mask.mean()),
                       f2o_ratio_max=float(np.log10((f2o / f2old).max())), f2o_ratio_min=float(np.log10((f2o / f2old).min())), f2i_ratio_min=float(np.log10((f2i / f2old).min())))
    print('[%s] u* %.2f: cap per unit vartheta: Sigma_1 %.3e Sigma_2 %.3e; c_* kappa/2 %.2e; %d pairs' % (TAG, ust, c1coef, c2coef, cstar * KAP / 2, len(PAIRS)), flush=True)
    RULE = os.environ.get('G0H_RULE') == '1'
    WSHARP = os.environ.get('G0I_W', '1') == '1'
    CRS = [float(x) for x in os.environ.get('G0H_CR', '1,0.1,0.01,0.001').split(',')]
    SPLITS = [float(x) for x in os.environ.get('G0H_SPLIT', '0.5,0.3,0.1,0.03,0.01,0.003,0.001').split(',')]
    RBEST, RBEST2 = {}, {}
    for N in NLIST:
        C, qq, a, b, bl = couplings(N, q, ex, geo, GQr, GXr)
        al = COUPL_AL[0]
        Krec = np.maximum(1 / nX, 1 / np.sqrt(q['lamM']))
        DZ2 = ex['HS'] * np.maximum(nX, Kmax)
        r0 = (8 / 3) * ex['Rc'] + SQ(2) * ex['C1']
        K0 = (SQ(3) + 8 / 3) * Krec
        Kz = K0 * SQ(7) * (3 * DZ1 + 2 * DZ2)
        alph = [SQ(2) * np.max(np.array(a[:j + 1]), axis=0) for j in range(N)]
        k1j = [1.2 * (K0 + Kz + r0 + (4 / 3) * alph[j]) for j in range(N)]
        k1 = k1j[N - 1]
        q1 = np.max(np.array(b[:N]), axis=0); k2 = 1.6 * q1
        xp0 = np.maximum(q['pi_T'], q['pi_E'])
        rD = np.clip(q['dpi'] / np.maximum(q['pitot'] * GQr[1], 1e-30), 0.3, 3.0)
        X_ = lambda s: xp0 * GXr[s]
        Lk = [np.zeros_like(c)]
        for k in range(1, N + 1):
            Lk.append(np.maximum(Lk[-1], np.maximum.reduce([X_(k - 1), 1.5 * rD * X_(k), 1.5 * rD ** 2 * X_(k + 1)])))
        LR = [ex['HS']] + [3 * rD ** 2 * X_(k + 1) + 2 * ex['HS'] * X_(k - 1) for k in range(1, N + 1)]
        L2 = Lk[2]
        Mm = lambda m: sum(7 ** j for j in range(m + 2))
        mP = min(1, N - 4)
        f0 = kap0 / c + 0.5 * nX * ex['C0'] * (1 / zlb + 1 / c); f1 = kap0 + 0.5 * nX * ex['C0']
        thl = THETAS if N == 4 else [0.0, 1.0]           # N >= 6: options (a), (b) of def:tl5-hft-constants
        NUS = sorted(set([mu ** th for mu in MUS for th in thl] + list(MUS)))
        def k1weighted(nu):
            sq = math.sqrt(nu); alphm = []
            for j in range(N):
                cand = [sum(nu ** ((jp + 1 - jj) / 2) * al[jp][jj] for jj in range(jp + 1)) for jp in range(j + 1)]
                alphm.append(SQ(2) * np.max(np.array(cand), axis=0))
            return [1.2 * (K0 + sq * Kz + sq * r0 + (4 / 3) * alphm[j]) for j in range(N)]
        K1M = {nu: k1weighted(nu) for nu in NUS}
        L2M = {nu: np.maximum(nu * Lk[1], nu ** 1.5 * Lk[2]) for nu in NUS}
        g1f = lambda L2_, k1_: R ** -3 * kk2 * ((1 + 18 * Ddg ** 2) * (1 + 6 * L2_) ** 2 + 4 * dgam ** 2 * (72 * L2_ ** 2 + 8 * (k1_ + 1) ** 2))
        RSr = lambda f: np.asarray(f).reshape(sh)
        rep = lambda F2d: np.repeat(F2d[:, :, None], sh[2], axis=2).ravel()
        t0n = time.time()
        # P-GRD7 (lem:tl5-hfx-c1): C_1^x^2 = 6 C_E3^2 w0^6 sup v0^6 R^-3 k2 ((1 + 18|D dg|^2)(1 + sqrt(w'))^2 + 4|dg|^2 (2 sqrt43 (k1mu + 1) + sqrt(2 w'))^2)
        def wpr(mu):
            return 6 * (2 * mu * Lk[1]) ** 2 + 36 * (4 * mu * Lk[1] + 2 * mu ** 1.5 * Lk[2]) ** 2
        def g1x(mu, k1_):
            wp = wpr(mu)
            return R ** -3 * kk2 * ((1 + 18 * Ddg ** 2) * (1 + np.sqrt(wp)) ** 2 + 4 * dgam ** 2 * (2 * SQ(43) * (k1_ + 1) + np.sqrt(2 * wp)) ** 2)
        XL = [0.0, 1e-3, 3e-3, 0.01, 0.03, 0.1, 0.25]
        L2REC = os.environ.get('G0K_L2', '0') == '1'
        def g1y(mu, k1_, x):
            wp = wpr(mu)
            term = (k1_ + 2 * SQ(43) * x) / (1 - x) if L2REC else SQ(43) * (k1_ + 2 * x) / (1 - x)    # lem:tl5-hfy-abs (or the l2 hypothetical)
            return R ** -3 * kk2 * ((1 + 18 * Ddg ** 2) * (1 + np.sqrt(wp)) ** 2 + 4 * dgam ** 2 * (term + np.sqrt(2 * wp)) ** 2)
        ex1 = [RSr(np.log(g1f(L2M[mu], K1M[mu][N - 1]))) for mu in MUS] + [RSr(np.log(g1x(mu, K1M[mu][N - 1]))) for mu in MUS]
        YIDX = {}
        for mu in MUS:
            for x in XL:
                YIDX[(mu, x)] = len(ex1); ex1.append(RSr(np.log(g1y(mu, K1M[mu][N - 1], x))))
        lW_C1, lF_C1, lFx_C1, lkf_C1, ed3 = faceopt(6, RSr(np.log(g1f(L2, k1))), 'past', ex1)
        C1S = float(os.environ.get('G0I_C1S', '1'))
        C1Y = {k_: C1S * np.sqrt(6 * CE[3] * np.exp(lW_C1 + rep(lFx_C1[i_]))) for k_, i_ in YIDX.items()}
        C1g_E = np.sqrt(258 * CE[3] * np.exp(lW_C1 + rep(lF_C1)))
        C1n_E = {mu: np.sqrt(258 * CE[3] * np.exp(lW_C1 + rep(lFx_C1[i]))) for i, mu in enumerate(MUS)}
        C1x_E = {mu: np.sqrt(6 * CE[3] * np.exp(lW_C1 + rep(lFx_C1[len(MUS) + i]))) for i, mu in enumerate(MUS)}
        XATT = {}
        for mu in MUS:
            wp = wpr(mu); k1_ = K1M[mu][N - 1]
            Tw = (1 + 18 * Ddg ** 2) * (1 + np.sqrt(wp)) ** 2; Tk = 4 * dgam ** 2 * (2 * SQ(43) * (k1_ + 1) + np.sqrt(2 * wp)) ** 2
            Tk0 = 4 * dgam ** 2 * (2 * SQ(43) * (k1_ + 1)) ** 2
            itg = R ** -3 * kk2 * (Tw + Tk) * v2 ** 3
            ip = int(np.argmax(itg))
            XATT[mu] = dict(ratio_max=float(np.log10(C1x_E[mu].max() / C1n_E[mu].max())), ratio_med=float(np.median(np.log10(C1x_E[mu] / C1n_E[mu]))),
                            C1x_over_CS=float(np.log10(C1x_E[mu].max() / CS_E.max())), C1n_over_CS=float(np.log10(C1n_E[mu].max() / CS_E.max())),
                            share_k=float(Tk[ip] / (Tw[ip] + Tk[ip])), share_k0=float(Tk0[ip] / (Tw[ip] + Tk[ip])), wp=float(wp[ip]), wp_max=float(wp.max()),
                            k2=float(np.log10(kk2[ip])), k2_z_share=float((1 / zlb[ip]) / (1 / zlb[ip] + max(1 / c[ip], 1 / KAP))),
                            dgam=float(dgam[ip]), k1=float(k1_[ip]), Ddg=float(Ddg[ip]),
                            br_sqrt=float(0.5 * np.log10(Tw[ip] + Tk[ip])), k2_sqrt=float(0.5 * np.log10(kk2[ip])))
        row.setdefault('xatt', {})['%d' % N] = {'%g' % m: v for m, v in XATT.items()}
        if os.environ.get('G0J_X', '1') == '1':
            C1n_E = C1x_E                                                     # thm:tl5-hfx: C_1^x in place of C_1^nat everywhere
        C1S = float(os.environ.get('G0I_C1S', '1'))                       # hypothetical: C_1^E scaled (C_1 against C_S)
        C1n_E = {mu: C1S * v_ for mu, v_ in C1n_E.items()}; C1g_E = C1S * C1g_E
        ex2 = [RSr(2 * np.log(1 + 6 * L2M[nu])) for nu in NUS]
        lW_C10, lF_C10, lFx_C10, _, ed4 = faceopt(6, RSr(2 * np.log(1 + 6 * L2)), 'Sa', ex2)
        C10g_E = np.sqrt(516 * np.pi ** 2 * CE[3] * np.exp(lW_C10 + rep(lF_C10)))
        C10n_E = {nu: np.sqrt(516 * np.pi ** 2 * CE[3] * np.exp(lW_C10 + rep(lFx_C10[i]))) for i, nu in enumerate(NUS)}
        lW_C1r, lF_C1r, _, _, ed5 = faceopt(6, RSr(np.log(R ** -3 * 32 * dgam ** 2 * k2 ** 2)), 'past')
        C1r_E = np.sqrt(258 * CE[3] * np.exp(lW_C1r + rep(lF_C1r + np.log(np.maximum(facearea, 1e-300)))))
        print('[%s] u* %.2f N %d: E constants %.0f s' % (TAG, ust, N, time.time() - t0n), flush=True)
        CSx, C00x, C1rx = CS_E, C00_E, C1r_E
        if N == 4:
            P4 = 1 + 12 * 16 + 144 * 256
            sig_t = 2 * face(k2) * np.sqrt(facearea[:, -1])
            Om_t = face(2 * O2 * np.sqrt(1 + c / KAP)); kk2t = face(kk2); mt = F4['mt']
            FQ = dict(px3=12 * CE[3] * F4['x3'], px4h=6 * CE[4] * F4['x4'], t3=F4['t3'], t2=F4['t2'], v6=F4['v6'], v4=F4['v4'])
            z1 = 3 * DZ1; z2 = 2 * DZ2
        else:
            fN4 = lambda k1v: k1v * SQ(2 * Mm(N - 4))
            Csu = 2 * np.maximum.reduce([2 * CSx, C1g_E, fN4(k1j[N - 4]) * np.maximum(CSx, C1g_E)])
            Csru = 2 * np.maximum(C1rx, fN4(k1j[N - 4]) * C1rx + k2)
            Cs0u = 2 * np.maximum.reduce([2 * C00x, C10g_E, fN4(k1j[N - 4]) * np.maximum(C00x, C10g_E)])
%%BODY%%
        row[str(N)] = out
    if RULE:
        row['rule'] = {'%g|%s' % k: v for k, v in RBEST.items()}
        row['rule_th'] = {'%g|%s|%g|%g' % k: v for k, v in RBEST2.items()}
    res['%.2f' % ust] = row
    json.dump(res, open('levelV_%s_%s_%s%s.json' % (TAG, sys.argv[2].replace(',', ''), sys.argv[3].replace(',', '_'), os.environ.get('G0H_TAG', '')), 'w'), default=float)
