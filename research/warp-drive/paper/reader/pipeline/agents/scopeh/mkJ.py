"""SCOPE-H: build levelJ.py from levelI_src.py (= p24n/levelI.py, md5 f285cc9d) with switches for the candidates scoped
here. With every SH_* switch off levelJ.py computes what levelI.py computes.

SH_ROT=1  the zeroth-order step's second way, rotation-resolved (candidate Z1):
          sum over the six rotations of |L_Z Psi|^2 <= th^-1 Lam_M |nabla-slash Psi|^2 + (1-th)^-1 4 d^2 |Psi|^2,
          Lam_M = R^2 max(e^-2(P+Q), e^2P, e^2Q) the largest eigenvalue of M (lem:tl5-hf-fields (a)), d^2 = 6 max|DZ|^2,
          |nabla-slash Psi|^2 <= k_par P_1, |Psi|^2 <= k_0^j P_0; for T, |D_T Psi|^2 <= (1 + c/k') P_1;
          the word's own |D_dg Psi|^2 and the leaf part joined in one eigenvalue (lamtop), the parts P_0 and P_1 apart
          (a maximum, not a sum, also in the class of h). th from a grid, pointwise. Kept as a third way beside the two.
SH_JNT=1  (alone, without SH_ROT) only the joint eigenvalue of beta |D_dg Psi|^2 + b |D Psi|^2 against P_1 in place of the
          sum beta k_gamma + b k_2' (candidate Z2), the full gradient kept.
SH_DUMP=1 dump the geometry and the zeroth-order constants (npz) for the pointwise analysis.
"""
import ast, hashlib, os
s = open('levelI_src.py').read()
assert hashlib.md5(s.encode()).hexdigest() == 'f285cc9dd0e9b8f76e7d1aac2aa6c45f', 'source is not p24n/levelI.py'

def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, (n, old[:100])
    s = s.replace(old, new)

# 1. the SCOPE-H helpers, after the SD geometry print
rep("""    print('[SD] geometry %s' % SD_GEO, flush=True)
""", """    print('[SD] geometry %s' % SD_GEO, flush=True)
    # ---- SCOPE-H: the zeroth-order step, rotation-resolved (no effect unless an SH_* switch is set) ----
    SH_ROT = os.environ.get('SH_ROT', '0') == '1'; SH_JNT = os.environ.get('SH_JNT', '0') == '1'
    SH_KEEP = os.environ.get('SH_KEEP', '1') == '1'
    SH_THS = [float(a_) for a_ in os.environ.get('SH_THS', '0.3,0.5,0.7,0.8,0.9,0.95,0.98,0.995').split(',')]
    SH_DDF = float(os.environ.get('SH_DDF', '1'))                                  # d^2 = 6 max|DZ|^2 times this (1: the bound)
    SH_STAT = {}
    if SH_ROT or SH_JNT:
        assert os.environ.get('SD_K1', '0') == '1', 'SH_ROT / SH_JNT need k_gamma (SD_K1=1)'
    def sh_lamtop(b_, l_, KL_):
        # largest eigenvalue of b |D_dg Psi|^2 + l |nabla-slash Psi|^2 against P_1 (the weights c, k', c + k' times O^2)
        T_ = b_ * SD_KG + l_ * KL_; D_ = b_ * l_ * (1 + KAP / c) * KL_
        return T_ / 2 + np.sqrt(np.maximum(T_ * T_ / 4 - D_, 0.0))
    def sh_jnt(b_, g_):
        # largest eigenvalue of b |D_dg Psi|^2 + g |D Psi|^2 against P_1: |D Psi|^2 = |w+|^2/2 + |w-|^2/2 + |nabla Psi|^2
        # weighted diag (1/(2c), 1/(2k'), 1/(c+k'))/O^2; dg = (1, -sqrt(k'/c), s e_x) in weighted coordinates (3 x 3 secular)
        d1 = g_ / (2 * c * O2); d2 = g_ / (2 * KAP * O2); d3 = g_ / ((c + KAP) * O2)
        v1 = b_ * 1.0; v2 = b_ * KAP / c; v3 = b_ * KAP ** 2 * bb ** 2 * e2z / ((c + KAP) * O2)
        lo_ = np.maximum.reduce([d1, d2, d3, b_ * SD_KG]); hi_ = np.maximum.reduce([d1, d2, d3]) + b_ * SD_KG
        for _i in range(60):                                                        # root of 1 = sum v_i/(lam - d_i) above max d_i
            m_ = 0.5 * (lo_ + hi_)
            f_ = v1 / np.maximum(m_ - d1, 1e-300) + v2 / np.maximum(m_ - d2, 1e-300) + v3 / np.maximum(m_ - d3, 1e-300)
            up_ = f_ > 1; lo_ = np.where(up_, m_, lo_); hi_ = np.where(up_, hi_, m_)
        return hi_
    def sh_w2(al_, be_, XSv, kmv, mu_, t_, W2f_o, W2h_o):
        LAM_ = Kmax ** 2; KL_ = SD_KPAR; DD2_ = 6 * DZ1 ** 2 * SH_DDF; KT_ = 1 + c / KAP; DT2_ = 4 * ex['DT'] ** 2
        mz_ = mu_ * zfr ** 2
        if SH_JNT and not SH_ROT:
            def W2f_(u_):
                a_ = al_(u_); b_ = be_(u_)
                nw_ = np.maximum(sh_jnt(b_, 6 * mz_ * a_), 7 * mz_ * kmv * a_)
                return np.minimum(nw_, W2f_o(u_))
            def W2h_(u_):
                a_ = al_(u_); b_ = be_(u_)
                nw_ = np.maximum(sh_jnt(b_, 6 * mz_ * a_), np.maximum(6 * mz_ * XSv * a_ + t_ * a_ * XSv, sh_jnt(t_ * b_, 6 * mz_ * a_)))
                return np.minimum(nw_, W2h_o(u_))
            return W2f_, W2h_
        def W2f_(u_):
            a_ = al_(u_); b_ = be_(u_); best_ = None
            for th_ in SH_THS:
                lr_ = mu_ * a_ * LAM_ / th_; z0_ = mu_ * a_ * DD2_ * 4 / (1 - th_) * XSv
                E1_ = np.maximum(sh_lamtop(b_, lr_, KL_), z0_)
                EB_ = mu_ * a_ * np.maximum(np.maximum(LAM_ * KL_, KT_) / th_, (4 * DD2_ + DT2_) / (1 - th_) * XSv)
                m_ = np.maximum(E1_, EB_)
                best_ = m_ if best_ is None else np.minimum(best_, m_)
            return np.minimum(best_, W2f_o(u_)) if SH_KEEP else best_
        def W2h_(u_):
            a_ = al_(u_); b_ = be_(u_); best_ = None
            for th_ in SH_THS:
                lr_ = mu_ * a_ * LAM_ / th_; z0_ = mu_ * a_ * DD2_ * 4 / (1 - th_) * XSv
                E1_ = np.maximum(sh_lamtop(b_, lr_, KL_), z0_)
                E0_ = np.maximum(sh_lamtop(t_ * b_, lr_, KL_), t_ * a_ * XSv + z0_)
                m_ = np.maximum(E1_, E0_)
                best_ = m_ if best_ is None else np.minimum(best_, m_)
            return np.minimum(best_, W2h_o(u_)) if SH_KEEP else best_
        return W2f_, W2h_
""")

# 2. the new second way in the integrands of C_S^(f,j) and C_S^(h,j) (rfn_u's mk_), and a candidate weight for it
rep("""                            return FW_, (lambda u_: np.minimum(FW_(u_), W2f_(u_))), (lambda u_: np.minimum(FW_(u_), W2h_(u_)))
""", """                            if (SH_ROT or SH_JNT) and U_B0 and U_A0:                     # SCOPE-H
                                W2f_, W2h_ = sh_w2(al_, be_, XSv, kmv, mu_, t_, W2f_, W2h_)
                            return FW_, (lambda u_: np.minimum(FW_(u_), W2f_(u_))), (lambda u_: np.minimum(FW_(u_), W2h_(u_)))
""")
rep("""                        cands_ = [uold_, 0.5 * uold_, c1_, c2_]
""", """                        cands_ = [uold_, 0.5 * uold_, c1_, c2_]
                        if SH_ROT:                                                   # SCOPE-H: the balance of the new class E1
                            cands_ = cands_ + [np.sqrt(kk1 / (mu_ * Kmax ** 2 * SD_KPAR / 0.7)), np.sqrt(kk1 / (mu_ * Kmax ** 2 * SD_KPAR / 0.7)) * 3,
                                               np.sqrt(kk1 / (mu_ * 24 * DZ1 ** 2 * XS_ / 0.3))]
""")

# 3. the dump
rep("""                row.setdefault('rf', {})['%d' % N] = {'%g' % m_: v_['info'] for m_, v_ in RFS.items()}
""", """                row.setdefault('rf', {})['%d' % N] = {'%g' % m_: v_['info'] for m_, v_ in RFS.items()}
                if os.environ.get('SH_DUMP') == '1':                                  # SCOPE-H: the pointwise analysis
                    dd_ = dict(c=c, O2=O2, zlb=zlb, zl=zl, nX=nX, Kmax=Kmax, DT=ex['DT'], Ddg=Ddg, bb=bb, e2z=e2z, R=R, kg=SD_KG, k1=SD_KK1,
                               k2p=k2p_, kmu=kmu_, XS=XS_, zfr=zfr, kpar=SD_KPAR, lamM=q['lamM'], P21LG=np.asarray(P21LG) * np.ones_like(c),
                               KAP=np.array(KAP), DZ1=np.array(DZ1), L0V=np.array(L0V), G1X=np.array(G1X), sh=np.array(sh))
                    for m_, v_ in RFS.items():
                        t__ = v_['info']['t']; dd_['CSh_%g' % m_] = v_['CSh']; dd_['CSf_%g' % m_] = v_['CSf']; dd_['t_%g' % m_] = np.array(t__)
                        dd_['rho_%g' % m_] = np.array(v_['info']['rho'])
                        if 'un' in RFB[(m_, t__)]:
                            dd_['un_%g' % m_] = RFB[(m_, t__)]['un']
                    np.savez_compressed('shdump_%s_%d_%s%s.npz' % (TAG, N, sys.argv[3], os.environ.get('G0H_TAG', '')), **dd_)
                    if os.environ.get('SH_EXIT') == '1':
                        json.dump(row.get('rf', {}), open('shrf_%s_%d_%s%s.json' % (TAG, N, sys.argv[3], os.environ.get('G0H_TAG', '')), 'w'), default=float)
                        print('[SH] dump written, exit', flush=True); sys.exit(0)
""")

# ---------------- v2: level four (S_M levers), the exact count of E_1's column, the S_M split ----------------
# 4. face4opt: also keep v0^4 R^-3 at the nodes (no value changes)
rep("""        out['m_nodes'] = np.zeros(sh); out['v6R3'] = np.zeros(sh)
""", """        out['m_nodes'] = np.zeros(sh); out['v6R3'] = np.zeros(sh); out['v4R3'] = np.zeros(sh)    # SCOPE-H: v4R3
""")
rep("""            out['t30'][a] = np.exp((3 * lmx + np.log(R3[a] * A30[a])).max()); out['t31'][a] = np.exp((3 * lmx + np.log(R3[a] * A31[a])).max())
""", """            out['t30'][a] = np.exp((3 * lmx + np.log(R3[a] * A30[a])).max()); out['t31'][a] = np.exp((3 * lmx + np.log(R3[a] * A31[a])).max())
            out['v4R3'][a] = np.exp(2 * lmx + np.log(R3[a]))                                  # SCOPE-H
""")
# 5. switches for level four and the small items (beside the SH helpers)
rep("""    SH_STAT = {}
""", """    SH_STAT = {}
    SH_SM = os.environ.get('SH_SM', '0') == '1'                                    # level four: the products with no factor at a point
    SH_SMR = os.environ.get('SH_SMR', '0') == '1'                                  # ... route B: each part against its own energy (k_2', k_0, k_gamma, k_mu)
    SH_YCOL = os.environ.get('SH_YCOL', '0') == '1'                                # ... the column of the second derivatives in Y_1 (k_dir)
    SH_EX1 = os.environ.get('SH_EX1', '0') == '1'                                  # the exact count of E_1's column (x^Pi, no (1 - h)^-1)
    SH_UGS = np.exp(np.linspace(math.log(0.01), math.log(1e5), 97))
""")
# 6. the exact count in sdY
rep("""            lDg = SD_G1 * K_ * nl_ * (R22F(mu) * x + HMAX)
            lJg = (math.sqrt(mu) * (SD_LZ * DZP + dgam * RS) + SD_G1 * s3 * FA * SQ(43 * n / 2) * ALM[mu]
                   + SD_G1 * nl_ * (R22F(mu) * x * (kp - K_ + 2) + HMAX * (kp - K_ + 2 * xr_)) + dgam * np.sqrt(2 * wp))
""", """            if SH_EX1:                                                       # SCOPE-H: x^Pi = x^psi + h (1 - x^psi), no (1 - h)^-1 (r_sharp, couplings)
                lDg = SD_G1 * K_ * nl_ * (R22F(mu) * x + HMAX * (1 - xr_))
                lJg = (math.sqrt(mu) * (SD_LZ * DZP + dgam * RS * (1 - HMAX)) + SD_G1 * s3 * SQ(43 * n / 2) * ALM[mu]
                       + SD_G1 * nl_ * (R22F(mu) * x * (kp - K_ + 2) + HMAX * (1 - xr_) * (kp - K_)) + dgam * np.sqrt(2 * wp))
            else:
                lDg = SD_G1 * K_ * nl_ * (R22F(mu) * x + HMAX)
                lJg = (math.sqrt(mu) * (SD_LZ * DZP + dgam * RS) + SD_G1 * s3 * FA * SQ(43 * n / 2) * ALM[mu]
                       + SD_G1 * nl_ * (R22F(mu) * x * (kp - K_ + 2) + HMAX * (kp - K_ + 2 * xr_)) + dgam * np.sqrt(2 * wp))
""")
# 7. the S_M levers on X_1, Y_1, X_2 (per x), after the u-constants' diagnostics
rep("""                                            lamt_602=float((SQ(602) * lamt).max()), lamt2_7=float((1 + 7 * lamt2).max()), t31_over_t3=float(np.log10((FQ['t31'] / FQ['t3']).max())))
""", """                                            lamt_602=float((SQ(602) * lamt).max()), lamt2_7=float((1 + 7 * lamt2).max()), t31_over_t3=float(np.log10((FQ['t31'] / FQ['t3']).max())))
                        if SH_SM:                                                        # SCOPE-H: the S_M levers, each a min with the old constant
                            nf_ = sh[0]; rsh_ = lambda a_: (np.reshape(a_, sh) if np.size(a_) == np.prod(sh) else np.broadcast_to(a_, sh)).reshape(nf_, -1); fmx_ = lambda a_: rsh_(a_).max(axis=1)
                            kkf_ = kk2t; X1o_ = d['X1u'].copy(); Y1o_ = d['Y1u'].copy(); X2o_ = d['X2u'].copy()
                            if SH_SMR:                                                   # first derivatives against k_2', the rest against k_mu
                                r2p_ = np.sqrt(fmx_(k2p_) / kkf_); rmu_ = np.sqrt(fmx_(kmu_) / kkf_)
                                d['X1u'] = np.minimum(d['X1u'], np.sqrt(FQ['px3'] / 2) * (r2p_ + np.sqrt(w1t) * rmu_))
                                d['X2u'] = np.minimum(d['X2u'], np.sqrt(FQ['px4h']) * (fmx_(lG * np.sqrt(k2p_) + lJG * np.sqrt(kmu_)) / np.sqrt(kkf_) + sq * np.sqrt(w2t) * rmu_))
                            vr_ = rsh_(F4['v6R3']); D_ = rsh_(Ddg); LG_ = rsh_(P21LG * np.ones_like(c)); G2_ = rsh_(dgam ** 2)
                            kpf_ = rsh_(k2p_) if SH_SMR else kkf_[:, None]
                            if SH_YCOL:                                                  # the column of D^2 Psi_B along the curves (V_2: 49 words)
                                xr2_ = x * R22[mu] if os.environ.get('P23REC', '0') == '1' else x
                                nl2_ = P21NL * 7 / (1 - xr2_); kp2_ = k1m[2]
                                if SH_EX1:
                                    lDg2_ = SD_G1 * KSK * nl2_ * (R22F(mu) * x + HMAX * (1 - xr2_))
                                    lJg2_ = (sq * (SD_LZ * DZP + dgam * RS * (1 - HMAX)) + SD_G1 * SQ(49 / 2) * ALM2[mu]
                                             + SD_G1 * nl2_ * (R22F(mu) * x * (kp2_ - KSK + 2) + HMAX * (1 - xr2_) * (kp2_ - KSK)))
                                else:
                                    lDg2_ = SD_G1 * KSK * nl2_ * (R22F(mu) * x + HMAX)
                                    lJg2_ = (sq * (SD_LZ * DZP + dgam * RS) + SD_G1 * FA * SQ(49 / 2) * ALM2[mu]
                                             + SD_G1 * nl2_ * (R22F(mu) * x * (kp2_ - KSK + 2) + HMAX * (kp2_ - KSK + 2 * xr2_)))
                                LP2_ = rsh_((np.sqrt(SD_LEAD * SD_KDIR) + lDg2_ * np.sqrt(k2p_) + lJg2_ * np.sqrt(kmu_)) ** 2)
                            bY_ = None; bU_ = None
                            for u_ in SH_UGS:
                                for fm_ in (1, 2):
                                    cA_ = (u_ + 18 * D_ ** 2 / u_) if fm_ == 1 else (u_ + 6 * D_ + 6 * LG_); cB_ = (2.0 if fm_ == 1 else 1.0) / u_
                                    p1_ = mu * (vr_ * cA_ * kpf_).max(axis=1) / kkf_
                                    if SH_YCOL:
                                        p2_ = (vr_ * cB_ * LP2_).max(axis=1) / kkf_
                                    else:
                                        p2_ = (vr_ * cB_ * G2_).max(axis=1) * l2 ** 2
                                    o_ = p1_ + p2_
                                    if bY_ is None:
                                        bY_ = o_; bU_ = np.full(nf_, u_)
                                    else:
                                        k_ = o_ < bY_; bY_ = np.where(k_, o_, bY_); bU_ = np.where(k_, u_, bU_)
                            Y1n_ = np.sqrt(bY_); tk_ = Y1n_ < d['Y1u']
                            d['Y1u'] = np.where(tk_, Y1n_, d['Y1u'])
                            d['Y1pu'] = np.where(tk_, 7 * np.sqrt((vr_ * 2 * G2_).max(axis=1) / bU_) * sig_x, d['Y1pu'])   # the part with rho at the new weight (|dg^1| <= |dg|)
                            if x == XD:
                                q_ = lambda a_: [float(np.quantile(a_, p__)) for p__ in (0, 0.5, 1)]
                                PATT[mu]['shsm'] = dict(X1=q_(np.log10(d['X1u'] / X1o_)), Y1=q_(np.log10(d['Y1u'] / Y1o_)), X2=q_(np.log10(d['X2u'] / X2o_)),
                                                        Y1_new_share=float(tk_.mean()), uY=q_(bU_), k2p_over_k2=q_(fmx_(k2p_) / kkf_), kmu_over_k2=q_(fmx_(kmu_) / kkf_))
""")
# 8. Y_2 with its own weight and the energies apart
rep("""                Y1pp = np.pi * np.sqrt(98 * FQ['v6']); Y2 = np.sqrt(FQ['t2']); Y2pp = np.pi * np.sqrt(686 * FQ['v4'])
""", """                Y1pp = np.pi * np.sqrt(98 * FQ['v6']); Y2 = np.sqrt(FQ['t2']); Y2pp = np.pi * np.sqrt(686 * FQ['v4'])
                if SH_SM and SH_SMR:                                                     # SCOPE-H: Y_2 with a weight u, |Psi_B|^2 <= k_0^j P_0, |D_dg Psi_B|^2 <= k_gamma P_1
                    nf_ = sh[0]; rsh_ = lambda a_: (np.reshape(a_, sh) if np.size(a_) == np.prod(sh) else np.broadcast_to(a_, sh)).reshape(nf_, -1)
                    v4_ = rsh_(F4['v4R3']); D_ = rsh_(Ddg); LG_ = rsh_(P21LG * np.ones_like(c)); k0f_ = rsh_(k0u_); kgf_ = rsh_(SD_KG); b2_ = None
                    for u_ in SH_UGS:
                        for fm_ in (1, 2):
                            cA_ = (u_ + 8 * D_ ** 2 / u_) if fm_ == 1 else (u_ + 4 * D_ + 4 * LG_); cB_ = (2.0 if fm_ == 1 else 1.0) / u_
                            o_ = (v4_ * np.maximum(cA_ * k0f_, cB_ * kgf_)).max(axis=1) / kk2t
                            b2_ = o_ if b2_ is None else np.minimum(b2_, o_)
                    Y2o_ = Y2.copy(); Y2 = np.minimum(Y2, np.sqrt(b2_))
                    SH_STAT['Y2'] = [float(np.quantile(np.log10(Y2 / Y2o_), p__)) for p__ in (0, 0.5, 1)]
""")
# 9. the S_M split at the optimum
rep("""                    lSF0, lSM0, rMr, rM0, eMc, lStot0, Rrho0, R00 = cache[keyS]; lSM = lSM0
""", """                    lSF0, lSM0, rMr, rM0, eMc, lStot0, Rrho0, R00 = cache[keyS]; lSM = lSM0
                    SHAB = None                                                          # SCOPE-H: the two parts of S_M
""")
rep("""                            lSM = -1.5 * math.log(mu) + logtrap(ephi_t + np.log(q3u * eU['SMu'][0] + q4u * eU['SMu'][1]), uu)
""", """                            lSM = -1.5 * math.log(mu) + logtrap(ephi_t + np.log(q3u * eU['SMu'][0] + q4u * eU['SMu'][1]), uu)
                            SHAB = ((-1.5 * math.log(mu) + logtrap(ephi_t + np.log(q3u * eU['SMu'][0]), uu)) / math.log(10),
                                    (-1.5 * math.log(mu) + logtrap(ephi_t + np.log(q4u * eU['SMu'][1]), uu)) / math.log(10))
""")
rep("""                                  rfd = dict(route='s', SFoi=cacheO.get(keyS), **capd)
""", """                                  rfd = dict(route='s', SFoi=cacheO.get(keyS), **capd)
                                  if SHAB is not None:
                                      rfd['SMab'] = SHAB; rfd['lsupW'] = lsupW / math.log(10)                  # SCOPE-H
""")

# 10. the SCOPE-H record
rep("""            print('[SD] N %d rec %s' % (N, row['sd']['%d' % N]['rec']), flush=True)
""", """            print('[SD] N %d rec %s' % (N, row['sd']['%d' % N]['rec']), flush=True)
        row.setdefault('sh', {})['%d' % N] = dict(stat=SH_STAT, env={k_: os.environ.get(k_) for k_ in ('SH_ROT', 'SH_JNT', 'SH_KEEP', 'SH_THS', 'SH_DDF', 'SH_SM', 'SH_SMR', 'SH_YCOL', 'SH_EX1', 'SD_LEAD', 'SH_CSTAR')})
""")

# 11. the old S_M beside the new (for the bracket of Z1 alone)
rep("""                            kkf_ = kk2t; X1o_ = d['X1u'].copy(); Y1o_ = d['Y1u'].copy(); X2o_ = d['X2u'].copy()
""", """                            kkf_ = kk2t; X1o_ = d['X1u'].copy(); Y1o_ = d['Y1u'].copy(); X2o_ = d['X2u'].copy(); d['SMold'] = (X1o_, Y1o_, X2o_)
""")
rep("""                    Y2o_ = Y2.copy(); Y2 = np.minimum(Y2, np.sqrt(b2_))
""", """                    Y2o_ = Y2.copy(); Y2 = np.minimum(Y2, np.sqrt(b2_)); SH_Y2O = Y2o_
""")
rep("""                Y1pp = np.pi * np.sqrt(98 * FQ['v6']); Y2 = np.sqrt(FQ['t2']); Y2pp = np.pi * np.sqrt(686 * FQ['v4'])
""", """                Y1pp = np.pi * np.sqrt(98 * FQ['v6']); Y2 = np.sqrt(FQ['t2']); Y2pp = np.pi * np.sqrt(686 * FQ['v4']); SH_Y2O = Y2
""")
rep("""                                e['SMu'] = (wS * cMq1 * dd['X1u'] * dd['Y1u'], wS * cMq2 * dd['X2u'] * Y2)            # x q_3, x q_4
""", """                                e['SMu'] = (wS * cMq1 * dd['X1u'] * dd['Y1u'], wS * cMq2 * dd['X2u'] * Y2)            # x q_3, x q_4
                                if 'SMold' in dd:                                                                    # SCOPE-H
                                    e['SMu_o'] = (wS * cMq1 * dd['SMold'][0] * dd['SMold'][1], wS * cMq2 * dd['SMold'][2] * SH_Y2O)
""")
rep("""                            SHAB = ((-1.5 * math.log(mu) + logtrap(ephi_t + np.log(q3u * eU['SMu'][0]), uu)) / math.log(10),
                                    (-1.5 * math.log(mu) + logtrap(ephi_t + np.log(q4u * eU['SMu'][1]), uu)) / math.log(10))
""", """                            SHAB = ((-1.5 * math.log(mu) + logtrap(ephi_t + np.log(q3u * eU['SMu'][0]), uu)) / math.log(10),
                                    (-1.5 * math.log(mu) + logtrap(ephi_t + np.log(q4u * eU['SMu'][1]), uu)) / math.log(10))
                            if 'SMu_o' in eU:
                                SHAB = SHAB + ((-1.5 * math.log(mu) + logtrap(ephi_t + np.log(q3u * eU['SMu_o'][0]), uu)) / math.log(10),
                                               (-1.5 * math.log(mu) + logtrap(ephi_t + np.log(q4u * eU['SMu_o'][1]), uu)) / math.log(10))
""")
# 12. SH_CSTAR (RIG-S2, 2026-12-05): c_* at u* in the caps, not at the grid's last node. The theta_1 grid (PAIRS) is
#     formed before the override, so the candidate thresholds are unchanged and only capv, c_* kappa/2 and HMAX move.
rep("""    cstar = c.min()
""", """    cstar = c.min()
    SH_CST = os.environ.get('SH_CSTAR'); cstar_grid = cstar                       # SCOPE-H: c_* at u* (RIG-S2)
""")
rep("""    PAIRS = sorted(set(PAIRS))
""", """    PAIRS = sorted(set(PAIRS))
    if SH_CST is not None:                                                         # SCOPE-H: the caps with c_* at u*, after PAIRS
        cstar = min(cstar, float(SH_CST)); cs_ = cstar
        if os.environ.get('P23TH', '0') == '1':
            c1coef = min(c1coef, 2 * cs_ * KAP / (cs_ ** 2 + KAP ** 2)); c2coef = min(c2coef, 2 * KAP * cs_ / (1 + (KAP * cs_) ** 2))
        else:
            c1coef = min(c1coef, min(cs_, KAP) / (cs_ + KAP) / SQ2h); c2coef = min(c2coef, KAP * cs_ / (1 + KAP * cs_) / SQ2h)
        print('[SH] SH_CSTAR: c_* %.10g (grid %.10g); Sigma_1 %.10e Sigma_2 %.10e; c_* kappa/2 %.10e' % (cstar, cstar_grid, c1coef, c2coef, cstar * KAP / 2), flush=True)
""")
ast.parse(s)
open('levelJ.py.tmp', 'w').write(s)
os.replace('levelJ.py.tmp', 'levelJ.py')
print('levelJ md5', hashlib.md5(s.encode()).hexdigest())
