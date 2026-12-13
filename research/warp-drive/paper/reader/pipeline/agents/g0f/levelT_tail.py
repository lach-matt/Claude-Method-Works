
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
        f0 = kap0 / c + 0.5 * nX * ex['C0'] * (1 / zlb + 1 / c); f1 = kap0 + 0.5 * nX * ex['C0']; f2 = 2 * O * np.sqrt(1 + 1 / zlb + 1 / c)
        kB = np.maximum(zfr, 2.0)
        # weighted recovery constants for every mu (needed before the face optimisation of C1)
        K1M, L2M = {}, {}
        for mu in MUS:
            sq = math.sqrt(mu); alphm = []
            for j in range(N):
                cand = [sum(mu ** ((jp + 1 - jj) / 2) * al[jp][jj] for jj in range(jp + 1)) for jp in range(j + 1)]
                alphm.append(SQ(2) * np.max(np.array(cand), axis=0))
            K1M[mu] = [1.2 * (K0 + sq * Kz + sq * r0 + (4 / 3) * alphm[j]) for j in range(N)]
            L2M[mu] = np.maximum(mu * Lk[1], mu ** 1.5 * Lk[2])
        g1f = lambda L2_, k1_: R ** -3 * kk2 * ((1 + 18 * Ddg ** 2) * (1 + 6 * L2_) ** 2 + 4 * dgam ** 2 * (72 * L2_ ** 2 + 8 * (k1_ + 1) ** 2))
        # ---- merged Sobolev constants (as G0e) ----
        SOB = {}
        C1face = cummax_v(g1f(L2, k1).reshape(sh) * (v2 ** 3).reshape(sh))
        C1g = np.sqrt(258 * CS3SQ * P3 * w2.reshape(sh) ** 3 * C1face[:, :, None]).ravel()
        C10g = np.sqrt(516 * np.pi ** 2 * CS3SQ * P3 * w2.reshape(sh) ** 3 * ((v2 ** 3 * (1 + 6 * L2) ** 2).reshape(sh)[:, 0, :].max(axis=1))[:, None, None]).ravel()
        C1r = np.sqrt(258 * CS3SQ * P3 * w2.reshape(sh) ** 3 * (cummax_v((v2 ** 3 * R ** -3 * 32 * dgam ** 2 * k2 ** 2).reshape(sh)) * facearea)[:, :, None]).ravel()
        C1n_M = {mu: np.sqrt(258 * CS3SQ * P3 * w2.reshape(sh) ** 3 * cummax_v((v2 ** 3 * g1f(L2M[mu], K1M[mu][N - 1])).reshape(sh))[:, :, None]).ravel() for mu in MUS}
        C10n_M = {mu: np.sqrt(516 * np.pi ** 2 * CS3SQ * P3 * w2.reshape(sh) ** 3 * ((v2 ** 3 * (1 + 6 * L2M[mu]) ** 2).reshape(sh)[:, 0, :].max(axis=1))[:, None, None]).ravel() for mu in MUS}
        SOB['M'] = dict(CS=CS, C00=C00, C1g=C1g, C10g=C10g, C1r=C1r, C1n=C1n_M, C10n=C10n_M)
        # ---- intrinsic choice E (lem:tl5-hft-face), face constants optimised per face ----
        t0n = time.time()
        RSr = lambda f: np.asarray(f).reshape(sh)
        ex1 = [RSr(np.log(g1f(L2M[mu], K1M[mu][N - 1]))) for mu in MUS]
        lW_C1, lF_C1, lFx_C1, lkf_C1, ed3 = faceopt(6, RSr(np.log(g1f(L2, k1))), 'past', ex1)
        rep = lambda F2d: np.repeat(F2d[:, :, None], sh[2], axis=2).ravel()
        C1g_E = np.sqrt(258 * CE[3] * np.exp(lW_C1 + rep(lF_C1)))
        C1n_E = {mu: np.sqrt(258 * CE[3] * np.exp(lW_C1 + rep(lFx_C1[i]))) for i, mu in enumerate(MUS)}
        ex2 = [RSr(2 * np.log(1 + 6 * L2M[mu])) for mu in MUS]
        lW_C10, lF_C10, lFx_C10, _, ed4 = faceopt(6, RSr(2 * np.log(1 + 6 * L2)), 'Sa', ex2)
        C10g_E = np.sqrt(516 * np.pi ** 2 * CE[3] * np.exp(lW_C10 + rep(lF_C10)))
        C10n_E = {mu: np.sqrt(516 * np.pi ** 2 * CE[3] * np.exp(lW_C10 + rep(lFx_C10[i]))) for i, mu in enumerate(MUS)}
        lW_C1r, lF_C1r, _, _, ed5 = faceopt(6, RSr(np.log(R ** -3 * 32 * dgam ** 2 * k2 ** 2)), 'past')
        C1r_E = np.sqrt(258 * CE[3] * np.exp(lW_C1r + rep(lF_C1r + np.log(np.maximum(facearea, 1e-300)))))
        SOB['E'] = dict(CS=CS_E, C00=C00_E, C1g=C1g_E, C10g=C10g_E, C1r=C1r_E, C1n=C1n_E, C10n=C10n_E)
        print('[%s] u* %.2f N %d: E constants %.0f s (edges %d); log10 max C1g M %.2f E %.2f, CS M %.2f E %.2f, kappa_face(C1) max %.2f med %.2f' % (
            TAG, ust, N, time.time() - t0n, ed3 + ed4 + ed5, np.log10(C1g.max()), np.log10(C1g_E.max()), np.log10(CS.max()), np.log10(CS_E.max()),
            np.exp(lkf_C1.max()), np.exp(np.median(lkf_C1))), flush=True)
        # P-GRD's mu-free C_inf^(N-4) (unweighted), per Sobolev choice
        def cinf_u(Sb, m):
            fct = k1j[m] * SQ(2 * Mm(m))
            return (2 * np.maximum.reduce([2 * Sb['CS'], Sb['C1g'], fct * np.maximum(Sb['CS'], Sb['C1g'])]),
                    2 * np.maximum(Sb['C1r'], fct * Sb['C1r'] + k2),
                    2 * np.maximum.reduce([2 * Sb['C00'], Sb['C10g'], fct * np.maximum(Sb['C00'], Sb['C10g'])]))
        CINFU = {s_: cinf_u(SOB[s_], N - 4) for s_ in SOB}
        # level-4 face quantities, per Sobolev choice
        if N == 4:
            P4 = 1 + 12 * 16 + 144 * 256
            sig_t = 2 * face(k2) * np.sqrt(facearea[:, -1])
            Om_t = face(2 * O2 * np.sqrt(1 + c / KAP)); kk2t = face(kk2)
            FQ = {'M': dict(px3=P3 * face(v2 ** 3 * R ** -3), px4h=P4 * face(v2 ** 4 * R ** -3) / 2, mt=face(np.maximum(1, np.sqrt(w2)) ** 6 * R ** 1.5),
                            t3=face(v2 ** 3 * R ** -3 * np.maximum(1 + 18 * Ddg ** 2, 2 * dgam ** 2)), t2=face(v2 ** 2 * R ** -3 * np.maximum(1 + 8 * Ddg ** 2, 2 * dgam ** 2)),
                            v6=face(v2 ** 3), v4=face(v2 ** 2)),
                  'E': dict(px3=12 * CE[3] * F4['x3'], px4h=6 * CE[4] * F4['x4'], mt=F4['mt'], t3=F4['t3'], t2=F4['t2'], v6=F4['v6'], v4=F4['v4'])}
            Bt_ = {}
        out = {}
        for mu in MUS:
            rk = RC.get((N, '%.2f' % ust, mu))
            if rk is None:
                Bn = bulkN(N, B4, C, mu, geo, True)
                a_o, a_i, Aint, Bint = lp_level(Bn, Eo4, Ei4, N, sh, uu, vv)
                src_ = 'LP'
            else:
                a_o, a_i = np.array(rk[0]), np.array(rk[1]); src_ = 'cache'
            Phio = np.concatenate([[0], np.cumsum(0.5 * (a_o[1:] + a_o[:-1]) * np.diff(uu))])
            Phii = np.concatenate([[0], np.cumsum(0.5 * (a_i[1:] + a_i[:-1]) * np.diff(vv))])
            phi = Phio[:, None] + Phii[None, :]
            L = (Phio[-1] + Phii[-1]) / math.log(10) + math.log10(2)
            lef = (phi / 2)[:, :, None]
            sigN = np.sqrt(sum(mu ** j * sum(qq[j][jj] * (7 / mu) ** (jj / 2) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
            conv_s = Snorm(sigN * ric, one2)
            lSFNL = logadd(logtrap((lfuG + phi / 2).max(axis=1), uu), logtrap((lfvG + phi / 2).max(axis=0), vv))
            lMwG = (math.log(4 * SQ(2) * 9 * 2 ** N) + lSFNL - 1.5 * math.log(mu)) / math.log(10)
            out['G0b|-|-|%g' % mu] = dict(mu=mu, L=L, logMw=lMwG, logf=math.log10(0.1 / (1 + SQ(2))) - lMwG - math.log10(conv_s), conv_s=conv_s, src=src_,
                                          a_o=list(a_o), a_i=list(a_i))
            k1m = K1M[mu]; k1mu = k1m[N - 1]
            def Cset(Sb):
                C1n = Sb['C1n'][mu]; C10n = Sb['C10n'][mu]; CSx, C00x, C1rx = Sb['CS'], Sb['C00'], Sb['C1r']
                fct = k1m[mP] * SQ(2 * Mm(mP))
                CP = 2 * np.maximum.reduce([2 * CSx, C1n, fct * np.maximum(CSx, C1n)])
                CPr = 2 * np.maximum(C1rx, fct * C1rx + k2)
                CP0 = 2 * np.maximum.reduce([2 * C00x, C10n, fct * np.maximum(C00x, C10n)])
                fN = k1m[N - 4] * SQ(2 * Mm(N - 4))
                CsW = 2 * np.maximum.reduce([2 * CSx, C1n, fN * np.maximum(CSx, C1n)])
                CsrW = 2 * np.maximum(C1rx, fN * C1rx + k2)
                CsW0 = 2 * np.maximum.reduce([2 * C00x, C10n, fN * np.maximum(C00x, C10n)])
                kA = 2 * k1mu + 2
                KK = np.maximum(2 * CSx * kA, CP * kB); KKr = CPr * kB; KK0 = np.maximum(2 * C00x * kA, CP0 * kB)
                return dict(CP=CP, CPr=CPr, CP0=CP0, KK=KK, KKr=KKr, KK0=KK0, C1n=C1n, CSx=CSx, CsW=CsW, CsrW=CsrW, CsW0=CsW0)
            CSET = {s_: Cset(SOB[s_]) for s_ in SOB}
            LSUPW = {s_: (np.log(CSET[s_]['CsW']).reshape(sh) - N / 2 * math.log(mu) + lef).max() for s_ in SOB}
            if N == 4:
                sq = math.sqrt(mu)
                w1 = 6 * (2 * sq * Lk[1]) ** 2 + 36 * (4 * sq * Lk[1] + 2 * mu * Lk[2]) ** 2
                w2_ = 6 * (7 * sq * Lk[1]) ** 2 + 36 * (14 * sq * Lk[1] + 10 * mu * Lk[1] ** 2 + 7 * mu * Lk[2]) ** 2
                w1t, w2t = face(w1), face(w2_)
                lamt = 2 * (face(k1mu) + 1)
                lw = phi[:, -1] / 2 + np.log(Om_t)
                XY = {}
                for s_, F_ in FQ.items():
                    X1 = np.sqrt(F_['px3'] * (1 + 49 * w1t)); X2 = np.sqrt(F_['px4h']) * (SQ(602) * lamt + np.sqrt(14 * w2t)); X2p = np.sqrt(F_['px4h']) * SQ(602) * sig_t
                    Y1 = np.sqrt(F_['t3']) * (1 + 7 * lamt); Y1p = 7 * np.sqrt(F_['t3']) * sig_t; Y1pp = np.pi * np.sqrt(98 * F_['v6']); Y2 = np.sqrt(F_['t2']); Y2pp = np.pi * np.sqrt(686 * F_['v4'])
                    XY[s_] = dict(X1=X1, X2=X2, X2p=X2p, Y1=Y1, Y1p=Y1p, Y1pp=Y1pp, Y2=Y2, Y2pp=Y2pp, lwt=lw + np.log(F_['mt']))
            for sb in SBLIST:
                B1 = C2.Nat(Lk, LR, sb, 1.0); Bm = C2.Nat(Lk, LR, sb, mu)
                cs1 = [C2.c2(n, B1) + sb * C2.c3(n, B1) for n in range(N + 1)]
                csm = [C2.c2(n, Bm) + sb * C2.c3(n, Bm) for n in range(N + 1)]
                # option (a): k3 at mu = 1 (s1^nat); option (b): k3^nat(mu) with mu^((|C|-|J|)/2) on Q_CJ
                k3s = 1.6 * np.max(np.array([cs1[j] + sum(bl[j][jj] * (cs1[jj] + 1) for jj in range(j)) for j in range(N)]), axis=0)
                k3m = 1.6 * np.max(np.array([csm[j] + sum(mu ** ((j - jj) / 2) * bl[j][jj] * (csm[jj] + 1) for jj in range(j)) for j in range(N)]), axis=0)
                s1a = min(min(sb, 1 / (2 * k3s.max())) / 2, cstar * KAP / 2, s_th)
                s1b = min(min(sb, 1 / (2 * k3m.max())) / 2, cstar * KAP / 2, s_th)
                gJ = np.sqrt(sum(sum(mu ** ((j - jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * (csm[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                cspt = [c2pt(n, Bm) + sb * c3pt(n, Bm) for n in range(N + 1)]
                gJpt = np.sqrt(sum(sum(mu ** ((j - jj) / 2) * qq[j][jj] * (cspt[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                gJnw = np.sqrt(sum(sum(mu ** ((j - jj) / 2) * qq[j][jj] * (csm[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                gR = np.sqrt(sum(mu ** j * sum(qq[j][jj] * 7 ** (jj / 2) * (cs1[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                conv_ra = Snorm(0.25 * gR * k2, one2)
                if N == 4:
                    if sb not in Bt_:
                        Btf = C2.Nat([face(L_) for L_ in Lk], [face(L_) for L_ in LR], sb, 1.0)
                        Bt_[sb] = C2.c3(4, Btf)
                    c3t = Bt_[sb]
                    if (sb, mu) not in Bt_:
                        Bt_[(sb, mu)] = C2.c3(4, C2.Nat([face(L_) for L_ in Lk], [face(L_) for L_ in LR], sb, mu))
                    c3tw = Bt_[(sb, mu)]
                VARS = [('M', 'a', ''), ('M', 'b', ''), ('E', 'a', ''), ('E', 'b', ''), ('E', 'a', 'nw'), ('E', 'b', 'nw'), ('E', 'a', 'pt'), ('E', 'b', 'pt')]
                if N == 4:
                    VARS += [('E', 'a', 'c96'), ('E', 'b', 'c96'), ('E', 'a', 'pt+c96'), ('E', 'b', 'pt+c96')]
                if N == 4:
                    VARS += [('E', 'a', 'c3w'), ('E', 'b', 'c3w')]
                if os.environ.get('G0F_VARS') == 'l4hyp':
                    VARS = [v_ for v_ in VARS if v_[0] == 'E' and v_[2] in ('', 'c3w')]
                if os.environ.get('G0F_VARS') == 'proved':
                    VARS = [v_ for v_ in VARS if v_[2] == '' or v_[2] == 'pt']
                for s_, opt, hyp in VARS:
                    cs_ = CSET[s_]
                    gJx = gJnw if 'nw' in hyp else (gJpt if 'pt' in hyp else gJ)
                    ao = f0 * cs_['CP'] + f2 * gJx * cs_['KK']; ai = f1 * cs_['CP'] + f2 * gJx * cs_['KK']
                    lSF = -1.5 * math.log(mu) + logadd(logtrap((np.log(ao).reshape(sh) + lef).max(axis=(1, 2)), uu), logtrap((np.log(ai).reshape(sh) + lef).max(axis=(0, 2)), vv))
                    integ = lambda Fo, Fi: np.trapezoid(face(Fo), uu) + np.trapezoid(Fi.reshape(sh).max(axis=(0, 2)), vv)
                    Rrho = mu ** -1.5 * integ(f0 * cs_['CPr'] + f2 * gJx * cs_['KKr'], f1 * cs_['CPr'] + f2 * gJx * cs_['KKr'])
                    R0 = mu ** -1.5 * integ(f0 * cs_['CP0'] + f2 * gJx * cs_['KK0'], f1 * cs_['CP0'] + f2 * gJx * cs_['KK0'])
                    lSM = None; rMr = rM0 = eMc = 0.0
                    if N == 4:
                        c3x = c3tw if 'c3w' in hyp else c3t
                        cM1 = (96 if 'c96' in hyp else 480) + 49 * sb * c3x; cM2 = 4 + 49 * sb * c3x
                        Z = XY[s_]
                        lSM = -1.5 * math.log(mu) + logtrap(Z['lwt'] + np.log((cM1 * Z['X1'] * Z['Y1'] + cM2 * Z['X2'] * Z['Y2']) * kk2t), uu)
                        rMr = mu ** -1.5 * math.exp(logtrap(Z['lwt'] + np.log(np.sqrt(kk2t) * (cM1 * Z['X1'] * Z['Y1p'] + cM2 * Z['X2p'] * Z['Y2'])), uu))
                        rM0 = mu ** -1.5 * math.exp(logtrap(Z['lwt'] + np.log(np.sqrt(kk2t) * (cM1 * Z['X1'] * Z['Y1pp'] + cM2 * Z['X2'] * Z['Y2pp'])), uu))
                        eMc = mu ** -1.5 * math.exp(logtrap(Z['lwt'] + np.log(cM2 * Z['X2p'] * Z['Y2pp']), uu))
                    ptd = {}
                    if s_ == 'E' and hyp in ('', 'nw'):
                        lo3 = np.log(ao).reshape(sh) + lef; ip = int(np.argmax(lo3)); L10 = np.log10
                        CSGr = np.broadcast_to(CSG, ao.shape)
                        top = (csm[N] + 1) * (1 if 'nw' in hyp else 7 ** (N / 2))
                        ptd = dict(ephi=float(lo3.ravel()[ip] / np.log(10) - L10(ao[ip])), ao=float(L10(ao[ip])), f0CP=float(L10(f0[ip] * cs_['CP'][ip])),
                                   f2gK=float(L10(f2[ip] * gJx[ip] * cs_['KK'][ip])), gJ=float(L10(gJx[ip])), top=float(L10(top[ip])), cN=float(L10(csm[N][ip])),
                                   KK=float(L10(cs_['KK'][ip])), A=float(L10(2 * cs_['CSx'][ip] * (2 * k1mu[ip] + 2))), B=float(L10(cs_['CP'][ip] * np.broadcast_to(kB, ao.shape)[ip])),
                                   CP=float(L10(cs_['CP'][ip])), CS=float(L10(cs_['CSx'][ip])), C1=float(L10(cs_['C1n'][ip])), k1=float(L10(k1mu[ip])),
                                   k1P=float(L10(k1m[mP][ip])), kB=float(L10(np.broadcast_to(kB, ao.shape)[ip])), f2=float(L10(f2[ip])), CSG=float(L10(CSGr[ip])),
                                   Ob=float(L10((O / np.sqrt(c))[ip])), u=float(uu[np.unravel_index(ip, sh)[0]]), v=float(vv[np.unravel_index(ip, sh)[1]]))
                        if N == 4:
                            Z = XY[s_]; it = int(np.argmax(Z['lwt'] + np.log((cM1 * Z['X1'] * Z['Y1'] + cM2 * Z['X2'] * Z['Y2']) * kk2t)))
                            at = lambda z: z[it] if np.ndim(z) else z
                            ptd['SM'] = dict(u=float(uu[it]), ephi=float(phi[it, -1] / 2 / np.log(10)), Om=float(L10(Om_t[it])), m=float(L10(FQ[s_]['mt'][it])),
                                             cM1=float(L10(at(cM1))), X1=float(L10(Z['X1'][it])), Y1=float(L10(Z['Y1'][it])), X2=float(L10(Z['X2'][it])), Y2=float(L10(Z['Y2'][it])),
                                             lam=float(L10(lamt[it])), k2=float(L10(kk2t[it])), px3=float(L10(FQ[s_]['px3'][it])), t3=float(L10(FQ[s_]['t3'][it])))
                    lStot = lSF if lSM is None else logadd(lSF, lSM)
                    lMw = math.log(8 * SQ(2)) + lStot
                    lclose = math.log(0.1 / (8 * (2 + SQ(2)))) - lStot
                    Csu, Csru, Cs0u = CINFU[s_]
                    if opt == 'a':
                        s1 = s1a; conv_r = conv_ra
                        eta = min(0.5 * s1, (1 / 80) / (R0 + rM0), s1 / (4 * Cs0u.max()))
                        lrho_s = math.log(s1 / (4 * Csru.max()))
                    else:
                        s1 = s1b; conv_r = Snorm(0.25 * mu ** -0.5 * gJx * k2, one2)
                        eta = min(0.5 * s1, (1 / 80) / (R0 + rM0), s1 / (4 * mu ** (-N / 2) * cs_['CsW0'].max()))
                        lrho_s = math.log(s1 / (4 * mu ** (-N / 2) * cs_['CsrW'].max()))
                    leps_s = math.log(s1 / (4 * (2 + SQ(2)))) - LSUPW[s_]
                    leps = min(lclose, leps_s)
                    lf = math.log(0.5) + leps - math.log(conv_s)
                    lh = math.log(0.5) + leps
                    lrho = min(lh - math.log(conv_r + eMc * eta), math.log((1 / 80) / (Rrho + rMr)), lrho_s)
                    LN = math.log(10)
                    out['%s|%s|%s|%g|%g' % (s_, opt, hyp or '-', sb, mu)] = dict(
                        mu=mu, sb=sb, src=src_, L=L, pt=ptd, logMw=lMw / LN, logSF=lSF / LN, logSM=(lSM / LN if lSM is not None else None),
                        logf=lf / LN, logrho=lrho / LN, logeta=math.log10(eta), s1=s1, k3=float((k3s if opt == 'a' else k3m).max()),
                        lclose=lclose / LN, leps_s=leps_s / LN, bind='closing' if lclose <= leps_s else 's_*', gap=(lclose - leps_s) / LN,
                        logf_close=(math.log(0.5) + lclose - math.log(conv_s)) / LN, lsupW=LSUPW[s_] / LN, conv_s=conv_s, conv_r=conv_r,
                        mx=dict(CS=float(cs_['CSx'].max()), C1n=float(cs_['C1n'].max()), CP=float(cs_['CP'].max()), KK=float(cs_['KK'].max()),
                                gJ=float(gJx.max()), CsW=float(cs_['CsW'].max())))
            sel = [(k, v) for k, v in out.items() if k.endswith('|1e-06|%g' % mu) and not k.startswith('G0b') and k.split('|')[2] == '-']
            print('[%s] u* %.2f N %d mu %g (%s): log F2 %.2f | ' % (TAG, ust, N, mu, src_, L) + ' | '.join(
                '%s%s: Mw %.1f f %.1f rho %.1f eta %.1f s1 %.0e [%s %+.1f]' % (k.split('|')[0], k.split('|')[1], v['logMw'], v['logf'], v['logrho'], v['logeta'], v['s1'], v['bind'], v['gap'])
                for k, v in sel) + ' | G0b-type %.1f f %.1f' % (out['G0b|-|-|%g' % mu]['logMw'], out['G0b|-|-|%g' % mu]['logf']), flush=True)
        row[str(N)] = out
    res['%.2f' % ust] = row
    json.dump(res, open('levelT_%s_%s_%s.json' % (TAG, sys.argv[2].replace(',', ''), sys.argv[3].replace(',', '_')), 'w'), indent=1, default=float)
