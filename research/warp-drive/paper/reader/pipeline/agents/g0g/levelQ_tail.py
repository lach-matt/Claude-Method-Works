
    THETAS = [float(x) for x in os.environ.get('G0G_THETAS', '0,0.25,0.5,0.75,1').split(',')]
    HYPS = os.environ.get('G0G_HYPS', ',k2,m,Om,all3,602,nw,pt').split(',')
    for N in NLIST:
        assert N == 4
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
        mP = 0
        f0 = kap0 / c + 0.5 * nX * ex['C0'] * (1 / zlb + 1 / c); f1 = kap0 + 0.5 * nX * ex['C0']; f2 = 2 * O * np.sqrt(1 + 1 / zlb + 1 / c)
        kB = np.maximum(zfr, 2.0)
        NUS = sorted(set([mu ** th for mu in MUS for th in THETAS] + list(MUS)))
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
        ex1 = [RSr(np.log(g1f(L2M[mu], K1M[mu][N - 1]))) for mu in MUS]
        lW_C1, lF_C1, lFx_C1, lkf_C1, ed3 = faceopt(6, RSr(np.log(g1f(L2, k1))), 'past', ex1)
        C1n_E = {mu: np.sqrt(258 * CE[3] * np.exp(lW_C1 + rep(lFx_C1[i]))) for i, mu in enumerate(MUS)}
        ex2 = [RSr(2 * np.log(1 + 6 * L2M[nu])) for nu in NUS]
        lW_C10, lF_C10, lFx_C10, _, ed4 = faceopt(6, RSr(2 * np.log(1 + 6 * L2)), 'Sa', ex2)
        C10n_E = {nu: np.sqrt(516 * np.pi ** 2 * CE[3] * np.exp(lW_C10 + rep(lFx_C10[i]))) for i, nu in enumerate(NUS)}
        lW_C1r, lF_C1r, _, _, ed5 = faceopt(6, RSr(np.log(R ** -3 * 32 * dgam ** 2 * k2 ** 2)), 'past')
        C1r_E = np.sqrt(258 * CE[3] * np.exp(lW_C1r + rep(lF_C1r + np.log(np.maximum(facearea, 1e-300)))))
        print('[%s] u* %.2f N 4: E constants %.0f s (edges %d)' % (TAG, ust, time.time() - t0n, ed3 + ed4 + ed5), flush=True)
        # level-4 face quantities (E), the hypothetical face means (R^3-weighted over the nodes of Sigma_1(t, v*))
        P4 = 1 + 12 * 16 + 144 * 256
        sig_t = 2 * face(k2) * np.sqrt(facearea[:, -1])
        Omn = RSr(2 * O2 * np.sqrt(1 + c / KAP)); k2n = RSr(kk2); mn = F4['m_nodes']; Rw = RSr(R ** 3)
        fmean = lambda F: (F * Rw).sum(axis=(1, 2)) / Rw.sum(axis=(1, 2))
        Om_t = Omn.max(axis=(1, 2)); kk2t = k2n.max(axis=(1, 2)); mt = F4['mt']
        MEAN = dict(Om=fmean(Omn), k2=fmean(k2n), k2h=fmean(np.sqrt(k2n)), m=fmean(mn), all3=fmean(Omn * mn * k2n), all3h=fmean(Omn * mn * np.sqrt(k2n)), all3e=fmean(Omn * mn))
        FQ = dict(px3=12 * CE[3] * F4['x3'], px4h=6 * CE[4] * F4['x4'], t3=F4['t3'], t2=F4['t2'], v6=F4['v6'], v4=F4['v4'])
        row['faceratios'] = {k_: float(np.log10(np.max(v_[0] / v_[1]))) for k_, v_ in dict(Om=(Om_t, MEAN['Om']), k2=(kk2t, MEAN['k2']), m=(mt, MEAN['m']),
                                                                                            all3=(Om_t * mt * kk2t, MEAN['all3'])).items()}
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
            out['G0b|-|-|-|%g' % mu] = dict(mu=mu, L=L, logMw=lMwG, logf=math.log10(0.1 / (1 + SQ(2))) - lMwG - math.log10(conv_s), conv_s=conv_s, src=src_,
                                            a_o=list(a_o), a_i=list(a_i))
            k1m = K1M[mu]; k1mu = k1m[N - 1]
            CSx, C00x, C1rx, C1n = CS_E, C00_E, C1r_E, C1n_E[mu]
            fct = k1m[0] * 4
            CP = 2 * np.maximum.reduce([2 * CSx, C1n, fct * np.maximum(CSx, C1n)])
            C10m = C10n_E[mu]
            CPr = 2 * np.maximum(C1rx, fct * C1rx + k2)
            CP0 = 2 * np.maximum.reduce([2 * C00x, C10m, fct * np.maximum(C00x, C10m)])
            CsW = CP                                   # C_(inf,mu)^(0) = C_P^nat at N = 4 (m_P = 0)
            kA = 2 * k1mu + 2
            KK = np.maximum(2 * CSx * kA, CP * kB); KKr = CPr * kB; KK0 = np.maximum(2 * C00x * kA, CP0 * kB)
            lsupW = (np.log(CsW).reshape(sh) - 2 * math.log(mu) + lef).max()
            integ = lambda Fo, Fi: np.trapezoid(face(Fo), uu) + np.trapezoid(Fi.reshape(sh).max(axis=(0, 2)), vv)
            sq = math.sqrt(mu)
            w1 = 6 * (2 * sq * Lk[1]) ** 2 + 36 * (4 * sq * Lk[1] + 2 * mu * Lk[2]) ** 2
            w2_ = 6 * (7 * sq * Lk[1]) ** 2 + 36 * (14 * sq * Lk[1] + 10 * mu * Lk[1] ** 2 + 7 * mu * Lk[2]) ** 2
            w1t, w2t = face(w1), face(w2_)
            lamt = 2 * (face(k1mu) + 1); lamt2 = 2 * (face(k1m[2]) + 1)
            ephi_t = phi[:, -1] / 2
            # nu-dependent smallness constants
            CSN = {}
            for th in THETAS:
                nu = mu ** th; k1n = K1M[nu]; fn = k1n[0] * 4; C10v = C10n_E[nu]
                CSN[th] = (2 * np.maximum(C1rx, fn * C1rx + k2), 2 * np.maximum.reduce([2 * C00x, C10v, fn * np.maximum(C00x, C10v)]))
            for sb in SBLIST:
                g1 = 1 + 2 * sb; G0C_ = SQ(5) + 0.25
                cMq1 = 480 + 96 * g1 * (G0C_ + SQ(5)) * sb; cMq2 = 4 + 4 * g1 * sb * (2 + g1 * sb)
                Bm = C2.Nat(Lk, LR, sb, mu)
                csm = [C2.c2(n, Bm) + sb * C2.c3(n, Bm) for n in range(N + 1)]
                gJ = np.sqrt(sum(sum(mu ** ((j - jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * (csm[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                GJ = {'': gJ}
                if 'nw' in HYPS:
                    GJ['nw'] = np.sqrt(sum(sum(mu ** ((j - jj) / 2) * qq[j][jj] * (csm[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                if 'pt' in HYPS:
                    cspt = [c2pt(n, Bm) + sb * c3pt(n, Bm) for n in range(N + 1)]
                    GJ['pt'] = np.sqrt(sum(sum(mu ** ((j - jj) / 2) * qq[j][jj] * (cspt[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                SF = {}
                for gk, gx in GJ.items():
                    ao = f0 * CP + f2 * gx * KK; ai = f1 * CP + f2 * gx * KK
                    lSF = -1.5 * math.log(mu) + logadd(logtrap((np.log(ao).reshape(sh) + lef).max(axis=(1, 2)), uu), logtrap((np.log(ai).reshape(sh) + lef).max(axis=(0, 2)), vv))
                    Rrho = mu ** -1.5 * integ(f0 * CPr + f2 * gx * KKr, f1 * CPr + f2 * gx * KKr)
                    R0 = mu ** -1.5 * integ(f0 * CP0 + f2 * gx * KK0, f1 * CP0 + f2 * gx * KK0)
                    SF[gk] = (lSF, Rrho, R0)
                for th in THETAS:
                    nu = mu ** th
                    Bn_ = C2.Nat(Lk, LR, sb, nu) if th > 0 else C2.Nat(Lk, LR, sb, 1.0)
                    csn = [C2.c2(n, Bn_) + sb * C2.c3(n, Bn_) for n in range(N + 1)]
                    k3n = 1.6 * np.max(np.array([csn[j] + sum(nu ** ((j - jj) / 2) * bl[j][jj] * (csn[jj] + 1) for jj in range(j)) for j in range(N)]), axis=0)
                    s1 = min(min(sb, 1 / (2 * k3n.max())) / 2, cstar * KAP / 2, s_th)
                    gRq = nu ** -0.5 * np.sqrt(sum(sum(mu ** ((j - th * jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * (csn[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                    Csrn, Cs0n = CSN[th]
                    CONVR = {gk: Snorm(0.25 * np.minimum(gRq, mu ** -0.5 * gx) * k2, one2) for gk, gx in GJ.items()}
                    for hyp in HYPS:
                        gk = hyp if hyp in ('nw', 'pt') else ''
                        lSF, Rrho, R0 = SF[gk]; conv_r = CONVR[gk]
                        r602 = 2.0 if hyp == '602' else 602.0
                        X1 = np.sqrt(FQ['px3'] * (1 + w1t)); X2 = np.sqrt(FQ['px4h']) * (math.sqrt(r602) * lamt + np.sqrt(2 * w2t)); X2p = np.sqrt(FQ['px4h']) * math.sqrt(r602) * sig_t
                        Y1 = np.sqrt(FQ['t3']) * (1 + 7 * lamt2); Y1p = 7 * np.sqrt(FQ['t3']) * sig_t; Y1pp = np.pi * np.sqrt(98 * FQ['v6']); Y2 = np.sqrt(FQ['t2']); Y2pp = np.pi * np.sqrt(686 * FQ['v4'])
                        Omx = MEAN['Om'] if hyp == 'Om' else Om_t; mx_ = MEAN['m'] if hyp == 'm' else mt
                        k2x = MEAN['k2'] if hyp == 'k2' else kk2t; k2hx = MEAN['k2h'] if hyp == 'k2' else np.sqrt(kk2t)
                        wS = Omx * mx_ * k2x; wR = Omx * mx_ * k2hx; wE = Omx * mx_
                        if hyp == 'all3':
                            wS, wR, wE = MEAN['all3'], MEAN['all3h'], MEAN['all3e']
                        lSM = -1.5 * math.log(mu) + logtrap(ephi_t + np.log(wS * (cMq1 * X1 * Y1 + cMq2 * X2 * Y2)), uu)
                        rMr = mu ** -1.5 * math.exp(logtrap(ephi_t + np.log(wR * (cMq1 * X1 * Y1p + cMq2 * X2p * Y2)), uu))
                        rM0 = mu ** -1.5 * math.exp(logtrap(ephi_t + np.log(wR * (cMq1 * X1 * Y1pp + cMq2 * X2 * Y2pp)), uu))
                        eMc = mu ** -1.5 * math.exp(logtrap(ephi_t + np.log(wE * cMq2 * X2p * Y2pp), uu))
                        lStot = logadd(lSF, lSM)
                        lMw = math.log(8 * SQ(2)) + lStot
                        lclose = math.log(0.1 / (8 * (2 + SQ(2)))) - lStot
                        leps_s = math.log(s1 / (4 * (2 + SQ(2)))) - lsupW
                        leps = min(lclose, leps_s)
                        eta = min(0.5 * s1, (1 / 80) / (R0 + rM0), s1 / (4 * nu ** -2 * Cs0n.max()))
                        lh = math.log(0.5) + leps
                        lrho = min(lh - math.log(conv_r + eMc * eta), math.log((1 / 80) / (Rrho + rMr)), math.log(s1 / (4 * nu ** -2 * Csrn.max())))
                        lf = math.log(0.5) + leps - math.log(conv_s)
                        LN = math.log(10)
                        # what sets rho (for the report)
                        rcands = [lh - math.log(conv_r + eMc * eta), math.log((1 / 80) / (Rrho + rMr)), math.log(s1 / (4 * nu ** -2 * Csrn.max()))]
                        ecands = [math.log(0.5 * s1), math.log((1 / 80) / (R0 + rM0)), math.log(s1 / (4 * nu ** -2 * Cs0n.max()))]
                        d = dict(mu=mu, sb=sb, th=th, src=src_, L=L, logMw=lMw / LN, logSF=lSF / LN, logSM=lSM / LN, logf=lf / LN, logrho=lrho / LN,
                                 logeta=math.log10(eta), s1=s1, k3=float(k3n.max()), lclose=lclose / LN, leps_s=leps_s / LN,
                                 bind='closing' if lclose <= leps_s else 's_*', gap=(lclose - leps_s) / LN, logf_close=(math.log(0.5) + lclose - math.log(conv_s)) / LN,
                                 rho_by=int(np.argmin(rcands)), eta_by=int(np.argmin(ecands)), conv_s=conv_s, conv_r=conv_r)
                        if hyp == '' and th in (0.0, 1.0):
                            it = int(np.argmax(ephi_t + np.log(wS * (cMq1 * X1 * Y1 + cMq2 * X2 * Y2))))
                            L10 = np.log10
                            d['SMparts'] = dict(u=float(uu[it]), ephi=float(ephi_t[it] / np.log(10)), Om=float(L10(Om_t[it])), m=float(L10(mt[it])), k2=float(L10(kk2t[it])),
                                                t1=float(L10(cMq1 * X1[it] * Y1[it])), t2=float(L10(cMq2 * X2[it] * Y2[it])), X1=float(L10(X1[it])), Y1=float(L10(Y1[it])),
                                                X2=float(L10(X2[it])), Y2=float(L10(Y2[it])), lam=float(L10(lamt[it])), lam2=float(L10(lamt2[it])),
                                                X2a=float(L10(np.sqrt(FQ['px4h'][it]) * math.sqrt(r602) * lamt[it])), X2b=float(L10(np.sqrt(FQ['px4h'][it] * 2 * w2t[it]))),
                                                meanOm=float(L10(MEAN['Om'][it])), meanm=float(L10(MEAN['m'][it])), meank2=float(L10(MEAN['k2'][it])))
                        out['q|%s|%g|%g|%g' % (hyp or '-', th, sb, mu)] = d
            sel = [(k, v) for k, v in out.items() if k.startswith('q|-|') and k.endswith('|%g' % mu)]
            bestk = max(sel, key=lambda kv: kv[1]['logf'])
            print('[%s] u* %.2f mu %g (%s): log F2 %.2f | best %s: Mw %.1f (SF %.1f SM %.1f) f %.1f rho %.1f eta %.1f s1 %.0e [%s %+.1f] | G0b-type %.1f f %.1f' % (
                TAG, ust, mu, src_, L, bestk[0], bestk[1]['logMw'], bestk[1]['logSF'], bestk[1]['logSM'], bestk[1]['logf'], bestk[1]['logrho'], bestk[1]['logeta'],
                bestk[1]['s1'], bestk[1]['bind'], bestk[1]['gap'], out['G0b|-|-|-|%g' % mu]['logMw'], out['G0b|-|-|-|%g' % mu]['logf']), flush=True)
        row[str(N)] = out
    res['%.2f' % ust] = row
    json.dump(res, open('levelQ_%s_%s_%s%s.json' % (TAG, sys.argv[2].replace(',', ''), sys.argv[3].replace(',', '_'), os.environ.get('G0G_TAG', '')), 'w'), indent=1, default=float)
