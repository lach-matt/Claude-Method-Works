import re
src = open('levelP.py').read().split('\n')
# anchor 1: before "        PIDX2 = {}; C1W2 = {}"
i1 = [i for i, l in enumerate(src) if l.startswith('        PIDX2 = {}; C1W2 = {}')][0]
blk1 = r'''
        P19ON = os.environ.get('P19', '0') == '1'
        P19X = [float(s_) for s_ in os.environ.get('P19_X', '0.17').split(',')]
        P19OM = [float(s_) for s_ in os.environ.get('P19_OM', '0.68').split(',')]
        k0_ = 1 / (2 * O2 * zlb); km_ = np.maximum(k0_, k2p_)
        def gP19(mu, x, n, s2, s3, mode, uf):
            wp = wpr(mu); lD, lJ = lDJ(mu, x, n, s2, s3, rf=T_FACE); m1 = math.sqrt(mu)
            u = (u1w(mu, x) if U1ON else 1.0)
            if mode == 'old':
                return gUDJ(mu, x, n, s2, s3, rf=T_FACE)
            if mode == 'A':
                up = uf * u
                gU = R ** -3 * kk2 * ((up + 6 * Ddg) * (m1 + np.sqrt(wp)) ** 2 + dgam ** 2 / up * (lD + lJ + np.sqrt(2 * wp)) ** 2)
                gD = R ** -3 * k2p_ * (mu * (up + 6 * Ddg) + dgam ** 2 / up * lD ** 2)
                gJ = R ** -3 * kk2 * ((up + 6 * Ddg) * wp + dgam ** 2 / up * (lJ + np.sqrt(2 * wp)) ** 2)
                return gU, gD, gJ
            kmx = km_ if mode in ('Q', 'QB') else kk2
            if uf == 0:
                lD7, lJ7 = lDJ(mu, x, UFAM, rf=T_FACE)
                X_ = (m1 * np.sqrt(k2p_) + np.sqrt(wp * kmx)) ** 2
                Y_ = dgam ** 2 * (lD7 * np.sqrt(k2p_) + (lJ7 + np.sqrt(2 * wp)) * np.sqrt(kmx)) ** 2
                up = np.sqrt(Y_ / X_)
            else:
                up = uf * u
            gQ = R ** -3 * ((up + 6 * Ddg) * (m1 * np.sqrt(k2p_) + np.sqrt(wp * kmx)) ** 2
                            + dgam ** 2 / up * (lD * np.sqrt(k2p_) + (lJ + np.sqrt(2 * wp)) * np.sqrt(kmx)) ** 2)
            return gQ, None, None
        P19S = []
        if P19ON:
            for mu in MUS:
                for x in P19X:
                    specs_ = [('one', 1, 1.0, 1.0), ('G', 7, 1.0, 1.0)] + ([('W2', 49, 1.0, 1.0)] if N >= 6 else []) + [('w%g' % w_, 7, w_, w_) for w_ in P19OM]
                    for lab_, n_, s2_, s3_ in specs_:
                        for mode_, uf_ in (('old', 1.0), ('A', 2 ** -0.5), ('AQ', 2 ** -0.5), ('Q', 2 ** -0.5), ('Q', 0.0)):
                            key_ = (lab_, mode_, uf_)
                            gs_ = gP19(mu, x, n_, s2_, s3_, mode_, uf_)
                            for kind_, g_ in zip(('pU', 'pD', 'pJ'), gs_):
                                if g_ is None: continue
                                PIDX[(mu, x, key_, kind_)] = len(ex1); ex1.append(RSr(np.log(g_)))
                            P19S.append((mu, x, key_))
'''.split('\n')
src[i1:i1] = blk1
# anchor 2: before "            for (mu_, x_, tg_, kind) in PIDX2:" (first occurrence after C1W loop)
i2 = [i for i, l in enumerate(src) if l.startswith('            for (mu_, x_, tg_, kind) in PIDX2:')][0]
blk2 = r'''
            if P19ON:
                outP = {}
                def p19c(i_):
                    A_ = parr(i_, None)
                    if ALT is not None: A_ = perface(A_, parr(i_, ALT))
                    if mu_ in ALTM:
                        lWm, lFm = ALTM[mu_]; A_ = perface(A_, np.sqrt(CSH3 * np.exp(lWm + rep(lFm[i_]))).reshape(sh))
                    return A_
                for (mu_, x_, key_) in P19S:
                    iU = PIDX[(mu_, x_, key_, 'pU')]
                    U_ = p19c(iU)
                    if (mu_, x_, key_, 'pD') in PIDX:
                        iD, iJ = PIDX[(mu_, x_, key_, 'pD')], PIDX[(mu_, x_, key_, 'pJ')]
                        DJ_ = p19c(iD) + p19c(iJ)
                        W_ = np.minimum(U_, DJ_)
                        fracDJ = float((DJ_ < U_).mean())
                    else:
                        W_ = U_; fracDJ = None
                    outP[(mu_, x_, key_)] = (W_.ravel(), fracDJ)
                res19 = {}
                for (mu_, x_, key_), (W_, fr_) in outP.items():
                    old_ = outP[(mu_, x_, (key_[0], 'old', 1.0))][0]
                    res19['%g|%g|%s|%s|%g' % (mu_, x_) + key_] = dict(max=float(np.log10(W_.max() / old_.max())), med=float(np.median(np.log10(W_ / old_))),
                                                                     mn=float(np.log10(W_ / old_).min()), mx=float(np.log10(W_ / old_).max()), fracDJ=fr_)
                # pointwise diagnostics at the old one-word sup point
                ip_ = int(np.argmax(outP[(MUS[0], P19X[0], ('one', 'old', 1.0))][0]))
                res19['pt'] = dict(k0_share=float(np.median(k0_ / kk2)), k0_share_q=[float(np.quantile(k0_ / kk2, q_)) for q_ in (0.05, 0.25, 0.5, 0.75, 0.95)],
                                   u1_med=float(np.median(u1w(MUS[0], P19X[0]))), Ddg_med=float(np.median(Ddg)), Ddg_max=float(Ddg.max()), dgam_med=float(np.median(dgam)))
                # zeroth order, first way, pointwise optimum in both: old 2 (X (8 d^2 X + 2 k1))^(1/2), new min_u max((u + 4d) X, k1/u)
                XSo = 1 / (2 * O2 * zlb); oldS = 2 * np.sqrt(XSo * (8 * Ddg ** 2 * XSo + 2 * kk1))
                uS = -2 * Ddg + np.sqrt(4 * Ddg ** 2 + kk1 / XSo); newS = kk1 / uS
                rS = 0.5 * np.log10(newS / oldS); itS = R ** -3 * oldS
                res19['CS1'] = dict(med=float(np.median(rS)), q=[float(np.quantile(rS, q_)) for q_ in (0.05, 0.5, 0.95)], at_sup=float(rS[int(np.argmax(itS))]))
                # zeroth order, second way f, pointwise optimum in both (log grid on u)
                for mu_ in MUS:
                    m_ = mu_ * zfr ** 2
                    ug = np.exp(np.linspace(np.log(1e-4), np.log(1e4), 801))[:, None]
                    D2_ = Ddg ** 2
                    W1o = XSo * ug + (8 * D2_ * XSo + 2 * kk1) / ug
                    W2o = np.maximum(6 * m_ * kk2 * (ug + 8 * D2_ / ug) + 2 * kk1 / ug, 7 * m_ * kk2 * (ug + 8 * D2_ / ug))
                    ub = ug + 4 * Ddg
                    W1n = np.maximum(ub * XSo, kk1 / ug)
                    W2n = np.maximum(kk1 / ug + 6 * m_ * ub * k2p_, 7 * m_ * ub * km_)
                    fo = np.minimum(W1o, W2o).min(axis=0); fn = np.minimum(W1n, W2n).min(axis=0)
                    rF = 0.5 * np.log10(fn / fo); itF = R ** -3 * fo
                    res19['CSf|%g' % mu_] = dict(med=float(np.median(rF)), q=[float(np.quantile(rF, q_)) for q_ in (0.05, 0.5, 0.95)], at_sup=float(rF[int(np.argmax(itF))]))
                row.setdefault('p19', {})['%d' % N] = res19
                print('[%s] P19 u* %.2f N %d:' % (TAG, ust, N), flush=True)
                for k_, v_ in res19.items():
                    print('  P19', k_, json.dumps(v_), flush=True)
                json.dump(res19, open('p19_%s_%d_%s.json' % (TAG, N, '%.2f' % ust), 'w'), indent=1)
                sys.exit(0)
'''.split('\n')
src[i2:i2] = blk2
open('levelP.py', 'w').write('\n'.join(src))
print(i1, i2)
