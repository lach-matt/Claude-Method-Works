"""P-GRD27: write levelM.py = levelL.py (md5 4adf4f75, SCOPE-L) + P-GRD26's P10x diagnostic + two switches, all off by default.
P27_S4=1 : level four, the products whose factor at a point is not a second derivative take s_P' (orders zero and one),
           bounded without the factor of absorption: C_P' = max(C_P^0, C_1); the type-D part takes s_P'; the part with
           k2 >= N - 1, k4 <= m_P (Phi_1 = D^2 Psi_B) keeps P; the rest takes P' = max(k_A s_P^0, k_B s_P').
P27_S2=1 : (with or without P27_S4) the count by kinds: the rest split as c^(r) P' + c^(v) k_B s_P^0 + c^(1) s_P^0
           + c^(Z) k_B s_P' (values and values; Phi_2 = D Psi_K with factor 1; Phi_2 = Psi_C with factor k_B).
Lemma A is SCOPE-L's SL_SCH=2 SL_K1L2=1 (unchanged here).
The parts with rho and eta_0 (K^D_rho, K^D_0) are unchanged.
"""
import hashlib
OUT_ = 'levelM.py'
src = open('levelL_4adf4f75.py').read()
assert hashlib.md5(src.encode()).hexdigest().startswith('4adf4f75')
def rep(old, new, count=1):
    global src
    assert src.count(old) == count, (old[:80], src.count(old))
    src = src.replace(old, new)

# globals
rep("""SL_K1L2 = os.environ.get('SL_K1L2', '0') == '1'; SL_KRS = float(os.environ.get('SL_KRS', '1')); SL_NWF = os.environ.get('SL_NWF', '0') == '1'
""", """SL_K1L2 = os.environ.get('SL_K1L2', '0') == '1'; SL_KRS = float(os.environ.get('SL_KRS', '1')); SL_NWF = os.environ.get('SL_NWF', '0') == '1'
P27_S4 = os.environ.get('P27_S4', '0') == '1'; P27_S2 = os.environ.get('P27_S2', '0') == '1'; P27_ON = P27_S4 or P27_S2; P27STAT = {}   # P-GRD27
""")

# P-GRD26's P10x (diagnostic only)
rep("""                            d['Y1u'] = np.where(tk_, Y1n_, d['Y1u'])
""", """                            d['Y1u'] = np.where(tk_, Y1n_, d['Y1u'])
                            try:                                                         # P-GRD26 P10x: P10 at every level x
                                uMx_ = (vr_ * 2 * G2_).max(axis=1) * (7 * sig_x / Y1po_) ** 2
                                cx_ = np.log10(np.sqrt(mu * uMx_ * vr_.max(axis=1)) / Y1n_)
                                cxp_ = cx_ + np.log10(np.broadcast_to(X1o_ / d['X1u'], cx_.shape))
                                SK_STAT.setdefault('p10x', {})['%g|%g' % (mu, x)] = [(float(cx_[tk_].min()) if np.any(tk_) else None),
                                                                                    (float(cxp_[tk_].min()) if np.any(tk_) else None), float(np.mean(tk_))]
                            except Exception as e__:
                                SK_STAT['p10x_err'] = repr(e__)
""")

# C_P' at level four: no factor of absorption, no recovery entry
rep("""                    d['ent'] = (CP0v, C1, krec)                                      # G0s: the entries of C_P^v (= s_*'s at N = 4)
""", """                    d['ent'] = (CP0v, C1, krec)                                      # G0s: the entries of C_P^v (= s_*'s at N = 4)
                    d['CPp'] = np.maximum(CP0v, C1)                                  # P-GRD27: C_P' (s_P' has orders zero and one only)
""")

# the counts by kind (level four)
rep("""                    row.setdefault('cD', {}).setdefault('%d' % N, {})['%g|%g' % (mu, sb)] = dict(
                        cD=[float(np.median(c_)) for c_ in cD], cD7=[float(np.median(c_)) for c_ in cD7], csm=[float(np.median(c_)) for c_ in csm])
""", """                    row.setdefault('cD', {}).setdefault('%d' % N, {})['%g|%g' % (mu, sb)] = dict(
                        cD=[float(np.median(c_)) for c_ in cD], cD7=[float(np.median(c_)) for c_ in cD7], csm=[float(np.median(c_)) for c_ in csm])
                    if P27_ON and N == 4:                                        # P-GRD27: the products of level four by the kinds of Phi_1, Phi_2
                        mP27 = min(1, N - 4); L27 = Bm.L
                        b1le = lambda ka, kb: (0.0 if kb == 0 else 2 * sum(math.comb(kb, j_) * L27[j_] for j_ in range(1, kb + 1) if kb - j_ <= ka + 1))
                        b1gt = lambda ka, kb: (0.0 if kb == 0 else 2 * sum(math.comb(kb, j_) * L27[j_] for j_ in range(1, kb + 1) if kb - j_ > ka + 1))
                        cB27 = [sum(m_ * Bm.lm(c_[0]) * Bm.lm(c_[2]) for c_, m_ in CG.comps(n, 4) if c_[1] >= N - 1 and c_[3] <= mP27) + 0 * L27[1] for n in range(N + 1)]
                        cF27 = [CG.S(n, 4, [Bm.lm, None, Bm.lm, Bm.b2]) - 1 for n in range(N + 1)]
                        cC27 = [sb * C2.c3(n, Bm) for n in range(N + 1)]
                        cV27 = [5 * CG.S(n, 5, [Bm.lm, None, Bm.lm, Bm.R, None])
                                + 16 * sum(m_ * Bm.lh(c_[0]) * Bm.lh(c_[1]) * (Bm.b1(c_[2]) - 1) * (Bm.b1(c_[3]) - 1) for c_, m_ in CG.comps(n, 4)) for n in range(N + 1)]
                        cO27 = [16 * sum(m_ * Bm.lh(c_[0]) * Bm.lh(c_[1]) * (b1le(c_[2], c_[3]) + b1le(c_[3], c_[2])) for c_, m_ in CG.comps(n, 4)) + 0 * L27[1] for n in range(N + 1)]
                        cZ27 = [16 * sum(m_ * Bm.lh(c_[0]) * Bm.lh(c_[1]) * (b1gt(c_[2], c_[3]) + b1gt(c_[3], c_[2])) for c_, m_ in CG.comps(n, 4)) + 0 * L27[1] for n in range(N + 1)]
                        cR27 = [cF27[n] - cB27[n] + cC27[n] for n in range(N + 1)]
                        err27 = max(float(np.max(np.abs(cB27[n] + cR27[n] + cV27[n] + cO27[n] + cZ27[n] - (csm[n] - cD[n])) / np.maximum(np.abs(csm[n] - cD[n]), 1e-300))) for n in range(N + 1))
                        assert err27 < 1e-9, ('P27 kinds do not add up', err27)
                        w727 = lambda cc_: [sum(mu ** ((j - jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * cc_[jj] for jj in range(j + 1)) for j in range(N + 1)]
                        if P27_S2:
                            bK27 = dict(B=w727(cB27), R=w727([cR27[n] + 1 for n in range(N + 1)]), V=w727(cV27), O=w727(cO27), Z=w727(cZ27))
                        else:
                            bK27 = dict(B=w727(cB27), R=w727([csm[n] - cD[n] - cB27[n] + 1 for n in range(N + 1)]))
                        q27 = lambda c_: [float(np.min(c_)), float(np.median(c_)), float(np.max(c_))]
                        P27STAT.setdefault('kinds', {})['%g|%g' % (mu, sb)] = dict(err=err27, cB=[q27(c_ + 0 * L27[1]) for c_ in cB27], cR=[q27(c_ + 0 * L27[1]) for c_ in cR27],
                                                                                 cV=[q27(c_ + 0 * L27[1]) for c_ in cV27], cO=[q27(c_) for c_ in cO27], cZ=[q27(c_) for c_ in cZ27],
                                                                                 cD=[q27(c_ + 0 * L27[1]) for c_ in cD], csm=[q27(c_ + 0 * L27[1]) for c_ in csm])
""")

# K^D with the kinds
rep("""                            KD = KDf(dd['CP'], KK); KD0 = KDf(dd['CP0'], KK0)
""", """                            KD = KDf(dd['CP'], KK); KD0 = KDf(dd['CP0'], KK0)
                            if P27_ON and N == 4 and gk == '':                       # P-GRD27: s_P', P' and the kinds in K^D
                                CPp_ = dd['CPp']; KKp_ = np.maximum(CP0v * dd['kA'], CPp_ * kB)
                                KDn_ = np.sqrt(sum((aD[j] * CPp_ + bK27['B'][j] * KK + bK27['R'][j] * KKp_
                                                    + ((bK27['V'][j] * kB * CP0v + bK27['O'][j] * CP0v + bK27['Z'][j] * kB * CPp_) if P27_S2 else 0)) ** 2
                                                   for j in range(N + 1)))
                                if x == XD:
                                    P27STAT.setdefault('KD', {})['%g|%g' % (mu, sb)] = dict(
                                        new_over_old_max=float(np.log10(KDn_.max() / KD.max())), new_over_old_med=float(np.median(np.log10(KDn_ / KD))),
                                        CPp_over_CP_med=float(np.median(np.log10(CPp_ / dd['CP']))), KKp_over_KK_med=float(np.median(np.log10(KKp_ / KK))))
                                KD = KDn_
""")

# record
rep("""    row['sl'] = dict(env={k_: os.environ.get(k_) for k_ in ('SL_DG', 'SL_AAS', 'SL_AAC', 'SL_SCH', 'SL_K1L2', 'SL_KRS', 'SL_NWF')})
""", """    row['sl'] = dict(env={k_: os.environ.get(k_) for k_ in ('SL_DG', 'SL_AAS', 'SL_AAC', 'SL_SCH', 'SL_K1L2', 'SL_KRS', 'SL_NWF')})
    if P27_ON:
        row['p27'] = dict(env={k_: os.environ.get(k_) for k_ in ('P27_S4', 'P27_S2')}, stat=P27STAT)
""")
open(OUT_, 'w').write(src)
print(OUT_, hashlib.md5(src.encode()).hexdigest())
