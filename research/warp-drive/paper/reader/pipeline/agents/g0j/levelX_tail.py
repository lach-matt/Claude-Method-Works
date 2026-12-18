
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
        ex1 = [RSr(np.log(g1f(L2M[mu], K1M[mu][N - 1]))) for mu in MUS] + [RSr(np.log(g1x(mu, K1M[mu][N - 1]))) for mu in MUS]
        lW_C1, lF_C1, lFx_C1, lkf_C1, ed3 = faceopt(6, RSr(np.log(g1f(L2, k1))), 'past', ex1)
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
        out = {}
        for mu in MUS:
            Bn = bulkN(N, B4, C, mu, geo, True)
            EoN = np.tile(Eo4, (1, N + 1)); EiN = np.tile(Ei4, (1, N + 1))
            t0r = time.time()
            ar0 = (1 - THETA) * LF.ray_rates(Bn, EoN, EiN, RTS).reshape((len(RTS),) + sh).max(axis=3)   # rays of B_N itself
            wu = np.zeros(len(uu)); wu[1:] += np.diff(uu) / 2; wu[:-1] += np.diff(uu) / 2
            wv = np.zeros(len(vv)); wv[1:] += np.diff(vv) / 2; wv[:-1] += np.diff(vv) / 2
            RATES = {}
            ah_o, ah_i, _, _ = LF.lp_rates(ar0, RTS, uu, vv)
            for (t1, t2) in PAIRS:
                if abs(t1 - t2) < 1e-12:
                    RATES[(t1, t2)] = (ah_o / (1 - t1), ah_i / (1 - t2))
                else:
                    bo, bi, _, _ = LF.lp_rates(ar0, RTS, uu, vv, wu / (1 - t1), wv / (1 - t2))
                    RATES[(t1, t2)] = (bo / (1 - t1), bi / (1 - t2))
            print('[%s] u* %.2f N %d mu %g: rays + %d LPs %.0f s' % (TAG, ust, N, mu, len(PAIRS), time.time() - t0r), flush=True)
            sigN = np.sqrt(sum(mu ** j * sum(qq[j][jj] * (7 / mu) ** (jj / 2) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
            conv_s = Snorm(sigN * ric, one2)
            k1m = K1M[mu]; k1mu = k1m[N - 1]; C1n = C1n_E[mu]; C10m = C10n_E[mu]
            if N == 4:
                Kc = 1.2 * K0 * SQ(7)
                krec = 1.2 * (K0 * SQ(7) * (C1n + z1 * math.sqrt(mu) * C1n + z2 * mu * CSx) + mu * r0 * CSx)
                krecr = Kc * (1 + z1 * math.sqrt(mu)) * C1rx
                krec0 = 1.2 * (K0 * SQ(7) * ((1 + z1 * math.sqrt(mu)) * C10m + z2 * mu * C00x) + mu * r0 * C00x)
                CP = 2 * np.maximum.reduce([2 * CSx, C1n, krec]); CPr = 2 * np.maximum(C1rx, krecr + k2); CP0 = 2 * np.maximum.reduce([2 * C00x, C10m, krec0])
                CsW = CP
                CPold = 2 * np.maximum.reduce([2 * CSx, C1n, 4 * k1m[0] * np.maximum(CSx, C1n)])
            else:
                fct = k1m[mP] * SQ(2 * Mm(mP))
                CP = 2 * np.maximum.reduce([2 * CSx, C1n, fct * np.maximum(CSx, C1n)])
                CPr = 2 * np.maximum(C1rx, fct * C1rx + k2)
                CP0 = 2 * np.maximum.reduce([2 * C00x, C10m, fct * np.maximum(C00x, C10m)])
                fN = k1m[N - 4] * SQ(2 * Mm(N - 4))
                CsW = 2 * np.maximum.reduce([2 * CSx, C1n, fN * np.maximum(CSx, C1n)])
                CsrW = 2 * np.maximum(C1rx, fN * C1rx + k2)
                CsW0 = 2 * np.maximum.reduce([2 * C00x, C10m, fN * np.maximum(C00x, C10m)])
                CPold = CP
            kA = 2 * k1mu + 2
            integ = lambda Fo, Fi: np.trapezoid(face(Fo), uu) + np.trapezoid(Fi.reshape(sh).max(axis=(0, 2)), vv)
            if N == 4:
                sq = math.sqrt(mu)
                w1 = 6 * (2 * sq * Lk[1]) ** 2 + 36 * (4 * sq * Lk[1] + 2 * mu * Lk[2]) ** 2
                w2_ = 6 * (7 * sq * Lk[1]) ** 2 + 36 * (14 * sq * Lk[1] + 10 * mu * Lk[1] ** 2 + 7 * mu * Lk[2]) ** 2
                w1t, w2t = face(w1), face(w2_)
                lamt = 2 * (face(k1mu) + 1); lamt2 = 2 * (face(k1m[2]) + 1)
                X1 = np.sqrt(FQ['px3'] * (1 + w1t)); X2 = np.sqrt(FQ['px4h']) * (SQ(602) * lamt + np.sqrt(2 * w2t)); X2p = np.sqrt(FQ['px4h']) * SQ(602) * sig_t
                Y1 = np.sqrt(FQ['t3']) * (1 + 7 * lamt2); Y1p = 7 * np.sqrt(FQ['t3']) * sig_t; Y1pp = np.pi * np.sqrt(98 * FQ['v6']); Y2 = np.sqrt(FQ['t2']); Y2pp = np.pi * np.sqrt(686 * FQ['v4'])
                wS = Om_t * mt * kk2t; wR = Om_t * mt * np.sqrt(kk2t); wE = Om_t * mt
                CSN = {}
                for th in thl:
                    nu = mu ** th; k1n = K1M[nu]; fn = k1n[0] * 4; C10v = C10n_E[nu]
                    CSN[th] = (2 * np.maximum(C1rx, fn * C1rx + k2), 2 * np.maximum.reduce([2 * C00x, C10v, fn * np.maximum(C00x, C10v)]))
            # per (sb, theta/option, hyp): the phi-free parts
            PRE = []
            for sb in SBLIST:
                g1 = 1 + 2 * sb
                kB = np.maximum(zfr, g1)
                KK = np.maximum(2 * CSx * kA, CP * kB); KKr = CPr * kB; KK0 = np.maximum(2 * C00x * kA, CP0 * kB)
                Bm = C2.Nat(Lk, LR, sb, mu)
                csm = [C2.c2(n, Bm) + sb * C2.c3(n, Bm) for n in range(N + 1)]
                GJ = {'': np.sqrt(sum(sum(mu ** ((j - jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * (csm[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))}
                if 'c9' in HYPS:                                               # hypothetical: c^nat_j(mu) -> 9 * 2^j in g_J
                    GJ['c9'] = np.sqrt(sum(sum(mu ** ((j - jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * (9 * 2 ** jj + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                if 'nw' in HYPS:
                    GJ['nw'] = np.sqrt(sum(sum(mu ** ((j - jj) / 2) * qq[j][jj] * (csm[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                if N == 4:
                    cMq1 = 480 + 96 * g1 * (SQ(5) + 0.25 + SQ(5)) * sb; cMq2 = 4 + 4 * g1 * sb * (2 + g1 * sb)
                    SMint = wS * (cMq1 * X1 * Y1 + cMq2 * X2 * Y2)
                    RMRi = wR * (cMq1 * X1 * Y1p + cMq2 * X2p * Y2); RM0i = wR * (cMq1 * X1 * Y1pp + cMq2 * X2 * Y2pp); EMi = wE * cMq2 * X2p * Y2pp
                else:
                    SMint = RMRi = RM0i = EMi = None
                THP = {}
                for th in thl:
                    if N == 4:
                        nu = mu ** th
                        Bn_ = C2.Nat(Lk, LR, sb, nu)
                        csn = [C2.c2(n, Bn_) + sb * C2.c3(n, Bn_) for n in range(N + 1)]
                        k3n_ = 1.6 * np.max(np.array([csn[j] + sum(nu ** ((j - jj) / 2) * bl[j][jj] * (csn[jj] + 1) for jj in range(j)) for j in range(N)]), axis=0)
                        gRq_ = nu ** -0.5 * np.sqrt(sum(sum(mu ** ((j - th * jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * (csn[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                        THP[th] = (k3n_, gRq_)
                for gk, gx in GJ.items():
                    ao = f0 * CP + f2o * gx * KK; ai = f1 * CP + f2i * gx * KK
                    Rrho = mu ** -1.5 * integ(f0 * CPr + f2o * gx * KKr, f1 * CPr + f2i * gx * KKr)
                    R0 = mu ** -1.5 * integ(f0 * CP0 + f2o * gx * KK0, f1 * CP0 + f2i * gx * KK0)
                    for th in thl:
                        if N == 4:
                            nu = mu ** th
                            k3n, gRq = THP[th]
                            conv_r = Snorm(0.25 * np.minimum(gRq, mu ** -0.5 * gx) * k2, one2)
                            Csrn, Cs0n = CSN[th]
                            lr_s = math.log(4 * nu ** -2 * Csrn.max()); le_s = math.log(4 * nu ** -2 * Cs0n.max())
                        else:
                            if th == 0.0:          # option (a): k3 at mu = 1, unweighted rho/eta0 constants, eps_(w,s)
                                B1 = C2.Nat(Lk, LR, sb, 1.0)
                                cs1 = [C2.c2(n, B1) + sb * C2.c3(n, B1) for n in range(N + 1)]
                                k3n = 1.6 * np.max(np.array([cs1[j] + sum(bl[j][jj] * (cs1[jj] + 1) for jj in range(j)) for j in range(N)]), axis=0)
                                gR = np.sqrt(sum(mu ** j * sum(qq[j][jj] * 7 ** (jj / 2) * (cs1[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                                conv_r = Snorm(0.25 * gR * k2, one2)
                                lr_s = math.log(4 * Csru.max()); le_s = math.log(4 * Cs0u.max())
                            else:                  # option (b)
                                k3n = 1.6 * np.max(np.array([csm[j] + sum(mu ** ((j - jj) / 2) * bl[j][jj] * (csm[jj] + 1) for jj in range(j)) for j in range(N)]), axis=0)
                                conv_r = Snorm(0.25 * mu ** -0.5 * gx * k2, one2)
                                lr_s = math.log(4 * mu ** (-N / 2) * CsrW.max()); le_s = math.log(4 * mu ** (-N / 2) * CsW0.max())
                        s0 = min(sb, 1 / (2 * k3n.max()))
                        PRE.append(dict(sb=sb, gk=gk, th=th, ao=ao, ai=ai, Rrho=Rrho, R0=R0, conv_r=conv_r, s0=s0, lr_s=lr_s, le_s=le_s, k3=float(k3n.max()),
                                        SMint=SMint, RMRi=RMRi, RM0i=RM0i, EMi=EMi))
            for (t1, t2) in PAIRS:
                a_o, a_i = RATES[(t1, t2)]
                Phio = np.concatenate([[0], np.cumsum(0.5 * (a_o[1:] + a_o[:-1]) * np.diff(uu))])
                Phii = np.concatenate([[0], np.cumsum(0.5 * (a_i[1:] + a_i[:-1]) * np.diff(vv))])
                phi = Phio[:, None] + Phii[None, :]
                L = (Phio[-1] + Phii[-1]) / math.log(10) + math.log10(2)
                lef = (phi / 2)[:, :, None]; ephi_t = phi[:, -1] / 2
                lsupW = (np.log(CsW).reshape(sh) - N / 2 * math.log(mu) + lef).max()
                capv = min(t1 * c1coef, t2 * c2coef)
                cache = {}
                for P in PRE:
                    keyS = (P['sb'], P['gk'])
                    if keyS not in cache:
                        lSF = -1.5 * math.log(mu) + logadd(logtrap((np.log(P['ao']).reshape(sh) + lef).max(axis=(1, 2)), uu), logtrap((np.log(P['ai']).reshape(sh) + lef).max(axis=(0, 2)), vv))
                        if N == 4:
                            lSM = -1.5 * math.log(mu) + logtrap(ephi_t + np.log(P['SMint']), uu)
                            rMr = mu ** -1.5 * math.exp(logtrap(ephi_t + np.log(P['RMRi']), uu))
                            rM0 = mu ** -1.5 * math.exp(logtrap(ephi_t + np.log(P['RM0i']), uu))
                            eMc = mu ** -1.5 * math.exp(logtrap(ephi_t + np.log(P['EMi']), uu))
                            lStot = logadd(lSF, lSM)
                        else:
                            lSM = None; rMr = rM0 = eMc = 0.0; lStot = lSF
                        cache[keyS] = (lSF, lSM, rMr, rM0, eMc, lStot)
                    lSF, lSM, rMr, rM0, eMc, lStot = cache[keyS]
                    s1 = min(P['s0'] / 2, cstar * KAP / 2, capv)
                    for r in RBUD:
                        eta_ = 1 - max(t1, t2) - r
                        if eta_ <= 0.02:
                            continue
                        Kc_ = 4 * eta_ ** -1.5 * (1 + eta_ ** -0.5)          # closing: Kc_ eps S <= 0.1 (delta_w <= eps)
                        Ka_ = eta_ ** -0.5 + 1 / eta_                        # A_v <= Ka_ eps
                        lclose = math.log(0.1 / Kc_) - lStot
                        leps_s = math.log(s1 / (4 * Ka_)) - lsupW
                        leps = min(lclose, leps_s)
                        eta0 = min(0.5 * s1, (r / 2) / (P['R0'] + rM0), s1 / math.exp(P['le_s']))
                        lh = math.log(0.5) + leps
                        lrho = min(lh - math.log(P['conv_r'] + eMc * eta0), math.log((r / 2) / (P['Rrho'] + rMr)), math.log(s1) - P['lr_s'])
                        lf = math.log(0.5) + leps - math.log(conv_s)
                        LN = math.log(10)
                        if RULE:
                            rt2 = math.log((r / 2) / (P['Rrho'] + rMr)); rt3 = math.log(s1) - P['lr_s']
                            for cr in CRS:
                                for sp in SPLITS:
                                    lf_ = math.log(sp) + leps - math.log(conv_s)
                                    cvr = P['conv_r'] * (8 * s1 if WSHARP else 1.0)          # thm:tl5-hfw: (1/4) g k2 -> 2 s_1^v g k2
                                    rt1 = math.log(1 - sp) + leps - math.log(cr * cvr + eMc * eta0)
                                    lr_ = min(rt1, rt2, rt3); by = int(np.argmin([rt1, rt2, rt3]))
                                    mm = min(lf_, lr_) / LN
                                    kk = (cr, P['gk'] or '-')
                                    rec = (mm, lf_ / LN, lr_ / LN, by, math.log10(eta0), P['th'], t1, t2, r, P['sb'], mu, sp, (lclose - leps_s) / LN, s1, eta_,
                                           rt1 / LN, rt2 / LN, rt3 / LN, math.log10(cr * cvr), math.log10(max(eMc * eta0, 1e-300)), (math.log(0.5) + lclose - math.log(conv_s)) / LN)
                                    if kk not in RBEST or mm > RBEST[kk][0]:
                                        RBEST[kk] = rec
                                    kk2 = (cr, P['gk'] or '-', P['th'], sp)
                                    if kk2 not in RBEST2 or mm > RBEST2[kk2][0]:
                                        RBEST2[kk2] = rec
                            continue
                        key = '%s|%g|%g|%g|%g|%g|%g' % (P['gk'] or '-', P['th'], t1, t2, r, P['sb'], mu)
                        out[key] = [round(lf / LN, 3), round(lrho / LN, 3), round(math.log10(eta0), 3), round((math.log(8 * SQ(2)) + lStot) / LN, 3),
                                    round(lSF / LN, 3), (round(lSM / LN, 3) if lSM is not None else None), s1, P['k3'], round((lclose - leps_s) / LN, 3),
                                    round((math.log(0.5) + lclose - math.log(conv_s)) / LN, 3), round(L, 3), round(eta_, 3)]
            if RULE:
                kb = RBEST.get((1.0, '-'))
                print('[%s] u* %.2f N %d mu %g: rule best so far min(f, rho) %.2f (f %.2f rho %.2f by %d) th %g t1 %.4g t2 %g r %g sb %g mu %g split %g' % ((TAG, ust, N, mu) + tuple(kb[:4]) + tuple(kb[5:12])), flush=True)
                continue
            bk = max(((k, v) for k, v in out.items() if k.startswith('-|') and k.endswith('|%g' % mu)), key=lambda kv: kv[1][0])
            print('[%s] u* %.2f N %d mu %g: best %s f %.1f rho %.1f eta0 %.1f Mw %.1f (SF %.1f SM %s) s1 %.1e gap %+.1f L %.1f eta %.2f' % (
                TAG, ust, N, mu, bk[0], bk[1][0], bk[1][1], bk[1][2], bk[1][3], bk[1][4], bk[1][5], bk[1][6], bk[1][8], bk[1][10], bk[1][11]), flush=True)
        row[str(N)] = out
    if RULE:
        row['rule'] = {'%g|%s' % k: v for k, v in RBEST.items()}
        row['rule_th'] = {'%g|%s|%g|%g' % k: v for k, v in RBEST2.items()}
    res['%.2f' % ust] = row
    json.dump(res, open('levelV_%s_%s_%s%s.json' % (TAG, sys.argv[2].replace(',', ''), sys.argv[3].replace(',', '_'), os.environ.get('G0H_TAG', '')), 'w'), default=float)
