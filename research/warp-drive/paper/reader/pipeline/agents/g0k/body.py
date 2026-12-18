        out = {}
        for mu in MUS:
            Bn = bulkN(N, B4, C, mu, geo, True)
            EoN = np.tile(Eo4, (1, N + 1)); EiN = np.tile(Ei4, (1, N + 1))
            t0r = time.time()
            ar0 = (1 - THETA) * LF.ray_rates(Bn, EoN, EiN, RTS).reshape((len(RTS),) + sh).max(axis=3)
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
            print('[%s] u* %.2f N %d mu %g: rays + LPs %.0f s' % (TAG, ust, N, mu, time.time() - t0r), flush=True)
            sigN = np.sqrt(sum(mu ** j * sum(qq[j][jj] * (7 / mu) ** (jj / 2) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
            conv_s = Snorm(sigN * ric, one2)
            k1m = K1M[mu]; k1mu = k1m[N - 1]; C10m = C10n_E[mu]
            integ = lambda Fo, Fi: np.trapezoid(face(Fo), uu) + np.trapezoid(Fi.reshape(sh).max(axis=(0, 2)), vv)
            # ---- the x-dependent constants (lem:tl5-hfy-abs), one set per level x of XL ----
            XC = {}
            for x in XL:
                fx = 1 / (1 - x); C1 = C1Y[(mu, x)]; C1rx_ = C1rx / (2 * (1 - x))          # 2k2 -> k2/(1 - x) in C_(1,rho)
                d = dict(C1=C1)
                if N == 4:
                    krec = 1.2 * (K0 * SQ(7) * (C1 + z1 * math.sqrt(mu) * C1 + z2 * mu * CSx) + mu * r0 * CSx)
                    krecr = 1.2 * K0 * SQ(7) * (1 + z1 * math.sqrt(mu)) * C1rx_
                    krec0 = 1.2 * (K0 * SQ(7) * ((1 + z1 * math.sqrt(mu)) * C10m + z2 * mu * C00x) + mu * r0 * C00x)
                    d['CP'] = fx * np.maximum.reduce([2 * CSx, C1, krec]); d['CPr'] = fx * np.maximum(C1rx_, krecr + k2)
                    d['CP0'] = fx * np.maximum.reduce([2 * C00x, C10m, krec0]); d['CsW'] = d['CP']
                    lamt = (face(k1mu) + 2 * x) / (1 - x); lamt2 = (face(k1m[2]) + 2 * x) / (1 - x)
                    sig_x = face(k2) * np.sqrt(facearea[:, -1]) / (1 - x)
                    sq = math.sqrt(mu)
                    w1 = 6 * (2 * sq * Lk[1]) ** 2 + 36 * (4 * sq * Lk[1] + 2 * mu * Lk[2]) ** 2
                    w2_ = 6 * (7 * sq * Lk[1]) ** 2 + 36 * (14 * sq * Lk[1] + 10 * mu * Lk[1] ** 2 + 7 * mu * Lk[2]) ** 2
                    w1t, w2t = face(w1), face(w2_)
                    d['X1'] = np.sqrt(FQ['px3'] * (1 + w1t)); d['X2'] = np.sqrt(FQ['px4h']) * (SQ(602) * lamt + np.sqrt(2 * w2t)); d['X2p'] = np.sqrt(FQ['px4h']) * SQ(602) * sig_x
                    d['Y1'] = np.sqrt(FQ['t3']) * (1 + 7 * lamt2); d['Y1p'] = 7 * np.sqrt(FQ['t3']) * sig_x
                    d['CSN'] = {}
                    for th in thl:
                        nu = mu ** th; fn = K1M[nu][0] * 4; C10v = C10n_E[nu]
                        d['CSN'][th] = (fx * np.maximum(C1rx_, fn * C1rx_ + k2), fx * np.maximum.reduce([2 * C00x, C10v, fn * np.maximum(C00x, C10v)]))
                else:
                    fct = k1m[mP] * SQ(2 * Mm(mP)); fN = k1m[N - 4] * SQ(2 * Mm(N - 4)); fNu = k1j[N - 4] * SQ(2 * Mm(N - 4))
                    d['CP'] = fx * np.maximum.reduce([2 * CSx, C1, fct * np.maximum(CSx, C1)])
                    d['CPr'] = fx * np.maximum(C1rx_, fct * C1rx_ + k2)
                    d['CP0'] = fx * np.maximum.reduce([2 * C00x, C10m, fct * np.maximum(C00x, C10m)])
                    d['CsW'] = fx * np.maximum.reduce([2 * CSx, C1, fN * np.maximum(CSx, C1)])
                    d['CsrW'] = fx * np.maximum(C1rx_, fN * C1rx_ + k2)
                    d['CsW0'] = fx * np.maximum.reduce([2 * C00x, C10m, fN * np.maximum(C00x, C10m)])
                    d['Csru'] = fx * np.maximum(C1rx_, fNu * C1rx_ + k2)
                    d['Cs0u'] = fx * np.maximum.reduce([2 * C00x, C10g_E, fNu * np.maximum(C00x, C10g_E)])
                d['kA'] = (k1mu + 2 * x) / (1 - x)
                XC[x] = d
            if N == 4:
                Y1pp = np.pi * np.sqrt(98 * FQ['v6']); Y2 = np.sqrt(FQ['t2']); Y2pp = np.pi * np.sqrt(686 * FQ['v4'])
                wS = Om_t * mt * kk2t; wR = Om_t * mt * np.sqrt(kk2t); wE = Om_t * mt
            # per sb: the x-dependent arrays; per (sb, theta): the scalars
            PRE = []
            for sb in SBLIST:
                g1 = 1 + 2 * sb
                kB = np.maximum(zfr, g1)
                Bm = C2.Nat(Lk, LR, sb, mu)
                csm = [C2.c2(n, Bm) + sb * C2.c3(n, Bm) for n in range(N + 1)]
                GJ = {'': np.sqrt(sum(sum(mu ** ((j - jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * (csm[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))}
                if 'c9' in HYPS:
                    GJ['c9'] = np.sqrt(sum(sum(mu ** ((j - jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * (9 * 2 ** jj + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                if 'nw' in HYPS:
                    GJ['nw'] = np.sqrt(sum(sum(mu ** ((j - jj) / 2) * qq[j][jj] * (csm[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                if N == 4:
                    cMq1 = 480 + 96 * g1 * (SQ(5) + 0.25 + SQ(5)) * sb; cMq2 = 4 + 4 * g1 * sb * (2 + g1 * sb)
                THP = {}
                for th in thl:
                    if N == 4:
                        nu = mu ** th
                        Bn_ = C2.Nat(Lk, LR, sb, nu)
                        csn = [C2.c2(n, Bn_) + sb * C2.c3(n, Bn_) for n in range(N + 1)]
                        k3n_ = 1.6 * np.max(np.array([csn[j] + sum(nu ** ((j - jj) / 2) * bl[j][jj] * (csn[jj] + 1) for jj in range(j)) for j in range(N)]), axis=0)
                        gRq_ = nu ** -0.5 * np.sqrt(sum(sum(mu ** ((j - th * jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * (csn[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                        THP[th] = (k3n_, gRq_)
                    elif th == 0.0:
                        B1 = C2.Nat(Lk, LR, sb, 1.0)
                        cs1 = [C2.c2(n, B1) + sb * C2.c3(n, B1) for n in range(N + 1)]
                        k3n_ = 1.6 * np.max(np.array([cs1[j] + sum(bl[j][jj] * (cs1[jj] + 1) for jj in range(j)) for j in range(N)]), axis=0)
                        gR_ = np.sqrt(sum(mu ** j * sum(qq[j][jj] * 7 ** (jj / 2) * (cs1[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                        THP[th] = (k3n_, gR_)
                    else:
                        k3n_ = 1.6 * np.max(np.array([csm[j] + sum(mu ** ((j - jj) / 2) * bl[j][jj] * (csm[jj] + 1) for jj in range(j)) for j in range(N)]), axis=0)
                        THP[th] = (k3n_, None)
                for gk, gx in GJ.items():
                    XA = {}
                    for x in XL:
                        dd = XC[x]
                        KK = np.maximum(2 * CSx * dd['kA'], dd['CP'] * kB); KKr = dd['CPr'] * kB; KK0 = np.maximum(2 * C00x * dd['kA'], dd['CP0'] * kB)
                        e = dict(ao=f0 * dd['CP'] + f2o * gx * KK, ai=f1 * dd['CP'] + f2i * gx * KK,
                                 Rrho=mu ** -1.5 * integ(f0 * dd['CPr'] + f2o * gx * KKr, f1 * dd['CPr'] + f2i * gx * KKr),
                                 R0=mu ** -1.5 * integ(f0 * dd['CP0'] + f2o * gx * KK0, f1 * dd['CP0'] + f2i * gx * KK0))
                        if N == 4:
                            e['SMint'] = wS * (cMq1 * dd['X1'] * dd['Y1'] + cMq2 * dd['X2'] * Y2)
                            e['RMRi'] = wR * (cMq1 * dd['X1'] * dd['Y1p'] + cMq2 * dd['X2p'] * Y2)
                            e['RM0i'] = wR * (cMq1 * dd['X1'] * Y1pp + cMq2 * dd['X2'] * Y2pp)
                            e['EMi'] = wE * cMq2 * dd['X2p'] * Y2pp
                        XA[x] = e
                    for th in thl:
                        k3n, gaux = THP[th]
                        if N == 4:
                            nu = mu ** th
                            conv_r = Snorm(0.25 * np.minimum(gaux, mu ** -0.5 * gx) * k2, one2)
                            lrs = {x: math.log(4 * nu ** -2 * XC[x]['CSN'][th][0].max()) for x in XL}; les = {x: math.log(4 * nu ** -2 * XC[x]['CSN'][th][1].max()) for x in XL}
                        elif th == 0.0:
                            conv_r = Snorm(0.25 * gaux * k2, one2)
                            lrs = {x: math.log(4 * XC[x]['Csru'].max()) for x in XL}; les = {x: math.log(4 * XC[x]['Cs0u'].max()) for x in XL}
                        else:
                            conv_r = Snorm(0.25 * mu ** -0.5 * gx * k2, one2)
                            lrs = {x: math.log(4 * mu ** (-N / 2) * XC[x]['CsrW'].max()) for x in XL}; les = {x: math.log(4 * mu ** (-N / 2) * XC[x]['CsW0'].max()) for x in XL}
                        s0 = min(sb, 1 / (2 * k3n.max()))
                        PRE.append(dict(sb=sb, gk=gk, th=th, XA=XA, conv_r=conv_r, s0=s0, lrs=lrs, les=les, k3=float(k3n.max())))
            for (t1, t2) in PAIRS:
                a_o, a_i = RATES[(t1, t2)]
                Phio = np.concatenate([[0], np.cumsum(0.5 * (a_o[1:] + a_o[:-1]) * np.diff(uu))])
                Phii = np.concatenate([[0], np.cumsum(0.5 * (a_i[1:] + a_i[:-1]) * np.diff(vv))])
                phi = Phio[:, None] + Phii[None, :]
                lef = (phi / 2)[:, :, None]; ephi_t = phi[:, -1] / 2
                LSUP = {x: (np.log(XC[x]['CsW']).reshape(sh) - N / 2 * math.log(mu) + lef).max() for x in XL}
                capv = min(t1 * c1coef, t2 * c2coef)
                cache = {}
                for P in PRE:
                    s1 = min(P['s0'] / 2, cstar * KAP / 2, capv)
                    xa = min(s1 * P['k3'], 0.25)
                    xl = min(x for x in XL if x >= xa - 1e-15)
                    if XFIX is not None:
                        xl = XFIX
                    keyS = (P['sb'], P['gk'], xl)
                    if keyS not in cache:
                        e = P['XA'][xl]
                        lSF = -1.5 * math.log(mu) + logadd(logtrap((np.log(e['ao']).reshape(sh) + lef).max(axis=(1, 2)), uu), logtrap((np.log(e['ai']).reshape(sh) + lef).max(axis=(0, 2)), vv))
                        if N == 4:
                            lSM = -1.5 * math.log(mu) + logtrap(ephi_t + np.log(e['SMint']), uu)
                            rMr = mu ** -1.5 * math.exp(logtrap(ephi_t + np.log(e['RMRi']), uu))
                            rM0 = mu ** -1.5 * math.exp(logtrap(ephi_t + np.log(e['RM0i']), uu))
                            eMc = mu ** -1.5 * math.exp(logtrap(ephi_t + np.log(e['EMi']), uu))
                            lStot = logadd(lSF, lSM)
                        else:
                            lSM = None; rMr = rM0 = eMc = 0.0; lStot = lSF
                        cache[keyS] = (lSF, lSM, rMr, rM0, eMc, lStot, e['Rrho'], e['R0'])
                    lSF, lSM, rMr, rM0, eMc, lStot, Rrho, R0 = cache[keyS]
                    lsupW = LSUP[xl]
                    for r in RBUD:
                        eta_ = 1 - max(t1, t2) - r
                        if eta_ <= 0.02:
                            continue
                        Kc_ = 4 * eta_ ** -1.5 * (1 + eta_ ** -0.5); Ka_ = eta_ ** -0.5 + 1 / eta_
                        lclose = math.log(0.1 / Kc_) - lStot
                        leps_s = math.log(s1 / (4 * Ka_)) - lsupW
                        leps = min(lclose, leps_s)
                        eta0 = min(0.5 * s1, (r / 2) / (R0 + rM0), s1 / math.exp(P['les'][xl]))
                        LN = math.log(10)
                        rt2 = math.log((r / 2) / (Rrho + rMr)); rt3 = math.log(s1) - P['lrs'][xl]
                        for cr in CRS:
                            for sp in SPLITS:
                                lf_ = math.log(sp) + leps - math.log(conv_s)
                                cvr = P['conv_r'] * 4 * s1 / (1 - xl)          # thm:tl5-hfw with 2k2 -> k2/(1 - x): 2 s1 g k2 -> s1 g k2/(1 - x)
                                rt1 = math.log(1 - sp) + leps - math.log(cr * cvr + eMc * eta0)
                                lr_ = min(rt1, rt2, rt3); by = int(np.argmin([rt1, rt2, rt3]))
                                mm = min(lf_, lr_) / LN
                                kk = (cr, P['gk'] or '-')
                                rec = (mm, lf_ / LN, lr_ / LN, by, math.log10(eta0), P['th'], t1, t2, r, P['sb'], mu, sp, (lclose - leps_s) / LN, s1, eta_,
                                       rt1 / LN, rt2 / LN, rt3 / LN, math.log10(cr * cvr), math.log10(max(eMc * eta0, 1e-300)), (math.log(0.5) + lclose - math.log(conv_s)) / LN,
                                       xa, xl, (lSF + math.log(8 * SQ(2))) / LN, (lSM / LN if lSM is not None else None))
                                if kk not in RBEST or mm > RBEST[kk][0]:
                                    RBEST[kk] = rec
                                kk2 = (cr, P['gk'] or '-', P['th'], sp)
                                if kk2 not in RBEST2 or mm > RBEST2[kk2][0]:
                                    RBEST2[kk2] = rec
            kb = RBEST.get((1.0, '-'))
            print('[%s] u* %.2f N %d mu %g: rule best so far %.2f (f %.2f rho %.2f) th %g t2 %g sb %g mu %g split %g x %.3g' % (TAG, ust, N, mu, kb[0], kb[1], kb[2], kb[5], kb[7], kb[9], kb[10], kb[11], kb[21]), flush=True)
