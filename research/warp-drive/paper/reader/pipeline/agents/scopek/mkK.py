"""SCOPE-K: write levelK.py = levelJ.py (md5 f8fc0999) + SK_* switches; every switch off reproduces levelJ.py."""
import hashlib
src = open('levelJ_f8fc0999.py').read()
assert hashlib.md5(src.encode()).hexdigest().startswith('f8fc0999')
def rep(old, new, count=1):
    global src
    assert src.count(old) == count, (old[:80], src.count(old))
    src = src.replace(old, new)
# P1: SK_JNT, the joint k_dir: lambda_max of the k-Gram matrix of the five columns of X_gamma (blocks {E0, E1} and {f_j})
rep("    SH_STAT = {}\n",
"""    SH_STAT = {}
    SK_JNT = os.environ.get('SK_JNT', '0'); SK_STAT = {}; SH_STAT['sk'] = SK_STAT   # SCOPE-K
    if SK_JNT != '0':
        assert os.environ.get('SD_KD', '0') != '1', 'SK_JNT is formed with k_gamma and k~_gamma'
        _kt = 1 + KAP / c; _mx = R ** -2 * np.exp(2 * (Pp + Qq))                   # M^-1 along dx: dx is the eigendirection R^2 e^(-2(P+Q))
        assert np.all(_mx <= SD_IL * (1 + 1e-9)), 'M^-1 along dx > lambda_M^-1'
        _klp = SD_KE1 * SD_GL2 * (_mx if SK_JNT == '1' else SD_IL) + _kt * SD_TRM      # k_l' (exact dg^par . M^-1 dg^par), or k_l (SK_JNT=2)
        _a11 = SD_IT2 * SD_KG; _a12 = SD_IT2 * (1 - KAP / c); _a22 = SD_IT2 * _kt + _klp   # k(dg,dg), k(dg,dg~), k(dg~,dg~) + sum_ab k(v_ab,v_ab)
        _lA = (_a11 + _a22) / 2 + np.sqrt((_a11 - _a22) ** 2 / 4 + _a12 ** 2)
        _KJ = np.maximum(_lA, SD_KG * SD_IL)                                        # the block {f_j}: k_gamma M^-1; k(dg, v_ab) = 0, so no coupling
        _rJ = _KJ / SD_KDIR; _q = lambda a_: [float(np.quantile(a_, p_)) for p_ in (0, 0.01, 0.1, 0.5, 0.9, 1)]
        SK_STAT.update(jnt=SK_JNT, joint_over_text=_q(_rJ), frac_gt1=float(np.mean(_rJ > 1 + 1e-12)), Rblock_leads=float(np.mean(SD_KG * SD_IL >= _lA)),
                       klp_over_kl=_q(_klp / (SD_KE1 * SD_GL2 * SD_IL + _kt * SD_TRM)), kap_over_c=_q(KAP / c * np.ones_like(c)))
        print('[SK] joint k_dir / text: %s; > 1 at %.4f; R block leads at %.4f' % (SK_STAT['joint_over_text'], SK_STAT['frac_gt1'], SK_STAT['Rblock_leads']), flush=True)
        SD_KDIR = np.minimum(SD_KDIR, _KJ)
""")
# P2: SK_ULO, the lower end of the upsilon grid at N >= 6 (the upper end stays 7)
rep("""            UGR = [math.exp(k_ * math.log(7) / T_UDV) for k_ in (range(-T_UDV, T_UDV + 1) if not T_UWIDE else range(-3 * T_UDV, 3 * T_UDV + 1))]   # [1/7, 7] (hypothetical: [7^-3, 7^3])
""", """            UGR = [math.exp(k_ * math.log(7) / T_UDV) for k_ in (range(-T_UDV, T_UDV + 1) if not T_UWIDE else range(-3 * T_UDV, 3 * T_UDV + 1))]   # [1/7, 7] (hypothetical: [7^-3, 7^3])
            if os.environ.get('SK_ULO'):                                    # SCOPE-K: upsilon in [SK_ULO, 7]
                _ulo = float(os.environ['SK_ULO']); _k0 = int(math.floor(math.log(_ulo) / math.log(7) * T_UDV))
                UGR = sorted(set([_ulo] + [math.exp(k_ * math.log(7) / T_UDV) for k_ in range(_k0 + 1, T_UDV + 1)]))
""")
# P3: SK_X1, the remainders of X_1 against P_0 (k_0^j for k_2^j: 1; pointwise (k_2' + w1 k_0^j)^1/2: 2)
rep("""                                d['X1u'] = np.minimum(d['X1u'], np.sqrt(FQ['px3'] / 2) * (r2p_ + np.sqrt(w1t) * rmu_))
""", """                                d['X1u'] = np.minimum(d['X1u'], np.sqrt(FQ['px3'] / 2) * (r2p_ + np.sqrt(w1t) * rmu_))
                                SK_X1 = os.environ.get('SK_X1', '0')
                                if SK_X1 != '0':                                         # SCOPE-K: R'_(J,B) is a sum of monomials in Psi_C (zeroth order)
                                    X1s_ = d['X1u'].copy()
                                    if SK_X1 == '1':
                                        r0_ = np.sqrt(fmx_(k0u_) / kkf_); X1k_ = np.sqrt(FQ['px3'] / 2) * (r2p_ + np.sqrt(w1t) * r0_)
                                    else:                                                # |a + b| <= (k_2' P_1)^1/2 + (w1 k_0^j P_0)^1/2 <= (k_2' + w1 k_0^j)^1/2 (P_1 + P_0)^1/2
                                        X1k_ = np.sqrt(FQ['px3'] / 2) * np.sqrt(fmx_(k2p_ + w1 * k0u_) / kkf_)
                                    d['X1u'] = np.minimum(d['X1u'], X1k_)
                                    if x == XD:
                                        SK_STAT.setdefault('x1', {})['%g' % mu] = [float(np.quantile(np.log10(d['X1u'] / X1s_), p__)) for p__ in (0, 0.5, 1)]
""")
# P4: SK_YP, the admissible rule on products: X^Om_1 Y'_o <= X^u_1 [k_2]^1/2 Y'_o (the part with rho of S_M's product)
rep("""                                        o_ = np.where(ypn_ <= Y1po_, o_, np.inf)
""", """                                        o_ = np.where((ypn_ * d['X1u'] <= Y1po_ * X1o_) if os.environ.get('SK_YP', '0') == '1' else (ypn_ <= Y1po_), o_, np.inf)
""")
# P5: SK_YT, the admissibility test and the chosen option's part with rho in the text's forms: new c_1 (dg^1)^2, old 2 |dg|^2 / u_M
rep("""                            Y1po_ = d['Y1pu'].copy()
""", """                            Y1po_ = d['Y1pu'].copy()
                            SK_YT = os.environ.get('SK_YT', '0') == '1'
                            if SK_YT:                                                    # SCOPE-K: u_M per face from the old part, |dg|^2 = |dg~|^2 + |dg^par|^2
                                uM_ = (vr_ * 2 * G2_).max(axis=1) * (7 * sig_x / Y1po_) ** 2
                                Ypt_o_ = 7 * np.sqrt((vr_ * 2 * rsh_(SD_GT ** 2 + SD_GL2)).max(axis=1) / uM_) * sig_x
                                g1v_ = (vr_ * rsh_(SD_G1 ** 2)).max(axis=1)
""")
rep("""                                        o_ = np.where((ypn_ * d['X1u'] <= Y1po_ * X1o_) if os.environ.get('SK_YP', '0') == '1' else (ypn_ <= Y1po_), o_, np.inf)
""", """                                        if SK_YT:
                                            ypt_ = 7 * np.sqrt(g1v_ * (2.0 if fm_ == 1 else 1.0) / u_) * sig_x
                                            o_ = np.where((ypt_ * d['X1u'] <= Ypt_o_ * X1o_) if os.environ.get('SK_YP', '0') == '1' else (ypt_ <= Ypt_o_), o_, np.inf)
                                        else:
                                            o_ = np.where((ypn_ * d['X1u'] <= Y1po_ * X1o_) if os.environ.get('SK_YP', '0') == '1' else (ypn_ <= Y1po_), o_, np.inf)
""")
rep("""                            d['Y1pu'] = np.where(tk_, 7 * np.sqrt((vr_ * 2 * G2_).max(axis=1) / bU_) * sig_x, d['Y1pu'])   # the part with rho at the new weight (|dg^1| <= |dg|)
""", """                            d['Y1pu'] = np.where(tk_, 7 * np.sqrt((vr_ * 2 * G2_).max(axis=1) / bU_) * sig_x, d['Y1pu'])   # the part with rho at the new weight (|dg^1| <= |dg|)
                            if SK_YT:                                                    # SCOPE-K: the text's part with rho of the chosen option
                                d['Y1pu'] = np.where(tk_, 7 * np.sqrt(g1v_ * np.where(bF_ == 1, 2.0, 1.0) / bU_) * sig_x, d['Y1pu'])
                                if x == XD:
                                    SK_STAT.setdefault('yt', {})['%g' % mu] = dict(textold_over_evalold=[float(np.quantile(np.log10(Ypt_o_ / Y1po_), p__)) for p__ in (0, 0.5, 1)],
                                                                                  u=[float(np.quantile(bU_, p__)) for p__ in (0, 0.5, 1)], uM=[float(np.quantile(uM_, p__)) for p__ in (0, 0.5, 1)],
                                                                                  form2=float(np.mean(bF_ == 2)), new_share=float(tk_.mean()))
""")
# P6: the joint ratio at the suprema of k_rec (level four, x = XD) and of the entry M^(2) (level six), keyed by mu|t1|t2(|x)
rep("""        SD_KDIR = np.minimum(SD_KDIR, _KJ)
""", """        SD_KDIR = np.minimum(SD_KDIR, _KJ); SKA['rJ'] = _rJ
""")
rep("""    SK_JNT = os.environ.get('SK_JNT', '0'); SK_STAT = {}; SH_STAT['sk'] = SK_STAT   # SCOPE-K
""", """    SK_JNT = os.environ.get('SK_JNT', '0'); SK_STAT = {}; SH_STAT['sk'] = SK_STAT   # SCOPE-K
    SKA = {}
""")
rep("""                            PATT[mu]['krec_sup']['kinds'] = kd_
""", """                            PATT[mu]['krec_sup']['kinds'] = kd_
                            if 'rJ' in SKA:                                              # SCOPE-K: the joint ratio at k_rec's supremum
                                try:
                                    SK_STAT.setdefault('rJ_krec_sup', {})['%g|%g|%g' % (mu, t1, t2)] = float(bsh_(SKA['rJ'])[ip_])
                                except Exception as e__:
                                    SK_STAT['rJ_err4'] = repr(e__)
""")
rep("""                                    PATT[mu]['n17']['%g' % x]['h_lead_frac'] = float((B_(krn_h) >= B_(krn_f)).mean())
""", """                                    PATT[mu]['n17']['%g' % x]['h_lead_frac'] = float((B_(krn_h) >= B_(krn_f)).mean())
                                    if 'rJ' in SKA:                                      # SCOPE-K: the joint ratio at the supremum of the entry M^(N-4)
                                        try:
                                            SK_STAT.setdefault('rJ_M2_sup', {})['%g|%g|%g|%g' % (mu, t1, t2, x)] = float(B_(SKA['rJ'])[int(np.argmax(B_(Mn(N - 4))))])
                                        except Exception as e__:
                                            SK_STAT['rJ_err6'] = repr(e__)
""")
# P7: SK_THC, the third way with its theta chosen apart for the two transfers (into the words W = J'B by lem (a), into B' by lem (b);
# for h, into the words J with |J| = 1 and into h): max(min_theta E1, min_theta EB) in place of min_theta max(E1, EB)
rep("""    SH_DDF = float(os.environ.get('SH_DDF', '1'))                                  # d^2 = 6 max|DZ|^2 times this (1: the bound)
""", """    SH_DDF = float(os.environ.get('SH_DDF', '1'))                                  # d^2 = 6 max|DZ|^2 times this (1: the bound)
    SK_THC = os.environ.get('SK_THC', '0') == '1'                                  # SCOPE-K: theta per transfer in the third way
""")
rep("""                m_ = np.maximum(E1_, EB_)
                best_ = m_ if best_ is None else np.minimum(best_, m_)
            return np.minimum(best_, W2f_o(u_)) if SH_KEEP else best_
""", """                m_ = np.maximum(E1_, EB_)
                best_ = m_ if best_ is None else np.minimum(best_, m_)
                if SK_THC:
                    bE1_ = E1_ if th_ == SH_THS[0] else np.minimum(bE1_, E1_); bE2_ = EB_ if th_ == SH_THS[0] else np.minimum(bE2_, EB_)
            if SK_THC:
                best_ = np.minimum(best_, np.maximum(bE1_, bE2_))
            return np.minimum(best_, W2f_o(u_)) if SH_KEEP else best_
""")
rep("""                m_ = np.maximum(E1_, E0_)
                best_ = m_ if best_ is None else np.minimum(best_, m_)
            return np.minimum(best_, W2h_o(u_)) if SH_KEEP else best_
""", """                m_ = np.maximum(E1_, E0_)
                best_ = m_ if best_ is None else np.minimum(best_, m_)
                if SK_THC:
                    bE1_ = E1_ if th_ == SH_THS[0] else np.minimum(bE1_, E1_); bE2_ = E0_ if th_ == SH_THS[0] else np.minimum(bE2_, E0_)
            if SK_THC:
                best_ = np.minimum(best_, np.maximum(bE1_, bE2_))
            return np.minimum(best_, W2h_o(u_)) if SH_KEEP else best_
""")
# P8: print the rest of the joint record
rep("""        print('[SK] joint k_dir / text: %s; > 1 at %.4f; R block leads at %.4f' % (SK_STAT['joint_over_text'], SK_STAT['frac_gt1'], SK_STAT['Rblock_leads']), flush=True)
""", """        print('[SK] joint k_dir / text: %s; > 1 at %.4f; R block leads at %.4f' % (SK_STAT['joint_over_text'], SK_STAT['frac_gt1'], SK_STAT['Rblock_leads']), flush=True)
        try:
            _tq = lambda a_: [float(np.quantile(np.broadcast_to(a_, SD_KDIR.shape), p_)) for p_ in (0, 0.5, 1)]
            SK_STAT.update(kG_q=_tq(SD_KG), kt_q=_tq(_kt), T2kG_q=_tq(SD_IT2 * SD_KG), Rb_q=_tq(SD_KG * SD_IL), a22_q=_tq(_a22), klp_q=_tq(_klp), cross_q=_tq(_a12))
            print('[SK] k_l/k_l_text %s; kappa/c %s; k_gamma %s; |T|^-2 k_g %s; k_g/lam_M %s; a22 %s; k_l %s; a12 %s' % (SK_STAT['klp_over_kl'], SK_STAT['kap_over_c'],
                  SK_STAT['kG_q'], SK_STAT['T2kG_q'], SK_STAT['Rb_q'], SK_STAT['a22_q'], SK_STAT['klp_q'], SK_STAT['cross_q']), flush=True)
        except Exception as e__:
            SK_STAT['print_err'] = repr(e__)
""")
# P9: diagnostic only, what is left in X_1 Y_1 at x = XD: the share of Y_1^2's first part (u-weighted, |D Psi_B|^2) and of X_1's remainder
rep("""                            d['Y1u'] = np.where(tk_, Y1n_, d['Y1u'])
""", """                            d['Y1u'] = np.where(tk_, Y1n_, d['Y1u'])
                            if x == XD and ('%g' % mu) not in SK_STAT.get('p9', {}):          # SCOPE-K P9: diagnostic only
                                try:
                                    u2_ = bU_[:, None]; f2_ = bF_[:, None]; qq_ = lambda a_: [float(np.quantile(a_, p__)) for p__ in (0, 0.5, 1)]
                                    cA2_ = np.where(f2_ == 1, u2_ + 18 * D_ ** 2 / u2_, u2_ + 6 * D_ + 6 * LG_); cB2_ = np.where(f2_ == 1, 2.0, 1.0) / u2_
                                    p1c_ = mu * (vr_ * cA2_ * kpf_).max(axis=1) / kkf_
                                    p2c_ = ((vr_ * cB2_ * LP2_).max(axis=1) / kkf_) if SH_YCOL else ((vr_ * cB2_ * G2_).max(axis=1) * l2 ** 2)
                                    s1_ = p1c_ / (p1c_ + p2c_); XY_ = np.broadcast_to(d['X1u'] * d['Y1u'], (nf_,)); im_ = int(np.argmax(XY_))
                                    r9_ = dict(p1_share=(qq_(s1_[tk_]) if np.any(tk_) else None), p1_share_at_XYmax=float(s1_[im_]), new_at_XYmax=bool(np.broadcast_to(tk_, (nf_,))[im_]),
                                               u_at_XYmax=float(bU_[im_]), form_at_XYmax=int(bF_[im_]), new_share=float(np.mean(tk_)))
                                    if SH_SMR:
                                        xa_ = np.broadcast_to(r2p_, (nf_,)); xb_ = np.broadcast_to(np.sqrt(w1t) * rmu_, (nf_,))
                                        r9_.update(x1_rem_share=qq_(xb_ / (xa_ + xb_)), x1_rem_share_at_XYmax=float(xb_[im_] / (xa_[im_] + xb_[im_])))
                                    if SH_YCOL:
                                        la_ = rsh_(np.sqrt(SD_LEAD * SD_KDIR)) / np.sqrt(LP2_); jm_ = np.argmax(vr_ * LP2_, axis=1)
                                        lf_ = la_[np.arange(nf_), jm_]; r9_.update(lead_share=qq_(lf_), lead_share_at_XYmax=float(lf_[im_]))
                                    uM9_ = (vr_ * 2 * G2_).max(axis=1) * (7 * sig_x / Y1po_) ** 2              # P10: u_M per face, from the old part with rho
                                    Ylo_ = np.sqrt(mu * uM9_ * vr_.max(axis=1))                             # a lower bound of the text's old Y^l (its u-part at u_M alone)
                                    c10_ = np.log10(Ylo_ / Y1n_); r9_.update(yhalf_cert_min=(float(c10_[tk_].min()) if np.any(tk_) else None),
                                                                            yhalf_cert_q=(qq_(c10_[tk_]) if np.any(tk_) else None), uM9=qq_(uM9_))
                                    SK_STAT.setdefault('p9', {})['%g' % mu] = r9_
                                except Exception as e__:
                                    SK_STAT['p9_err'] = repr(e__)
""")
# P11: SK_NOCL, diagnostic only: drop the closing (leps = leps_s), the ceiling of any lever on S_F and S_M at the rule's grid
rep("import sys, os, json, time, math, numpy as np\n",
    "import sys, os, json, time, math, numpy as np\nSK_NOCL = os.environ.get('SK_NOCL', '0') == '1'   # SCOPE-K P11: drop the closing (diagnostic)\n")
rep("                          leps = min(lclose, leps_s)\n",
    "                          leps = leps_s if SK_NOCL else min(lclose, leps_s)   # SCOPE-K P11\n")
# P12: SK_NOSM, diagnostic only: drop the S_M family (S_M from S_tot, and r_M, r_M^0, eps_M), keeping S_F: the ceiling of any lever on S_M
rep("SK_NOCL = os.environ.get('SK_NOCL', '0') == '1'   # SCOPE-K P11: drop the closing (diagnostic)\n",
    "SK_NOCL = os.environ.get('SK_NOCL', '0') == '1'   # SCOPE-K P11: drop the closing (diagnostic)\nSK_NOSM = os.environ.get('SK_NOSM', '0') == '1'   # SCOPE-K P12: drop the S_M family (diagnostic)\n")
rep("                      for r in RBUD:\n",
    "                      if SK_NOSM:                                                        # SCOPE-K P12\n                          lStot = lSF; rMr = 0.0; rM0 = 0.0; eMc = 0.0\n                      for r in RBUD:\n")
open('levelK.new', 'w').write(src)
print('levelK.py', hashlib.md5(src.encode()).hexdigest())
