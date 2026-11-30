# G0v: builds levelX.py = the writer's levelW.py (p20n/mk.py's patches, applied here to fresh copies of the same three parts)
# plus G0v's patches: one family of forms per face for each order of step (G0V_ONE), L per face from a grid (G0V_LG),
# retargeted search candidates (G0V_LS), the zeroth-order forms (G0V_L0, the weight lambda^-4 and the cost in u_0^a),
# n per point (G0V_NW), the weights of G0u kept with the new constants (G0V_WOLD, the containment check), prices
# (G0V_CSHS, G0V_KBS, G0V_CVRS) and records (the S_F split, the one-family diagnostics, npz dumps G0V_NPZ).
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/'
head = open(S + 'g0l/levelZ_head.py').read()
mid = open(S + 'g0t/levelT_mid.py').read()
tail = open(S + 'g0u/levelU_tail.py').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:120], s.count(a)); return s.replace(a, b)
# ------------------------------------------------------------------ the writer's patches (p20n/mk.py, verbatim) ----------
pre = ("    P20TIP = os.environ.get('P20TIP', '0') == '1'      # P-GRD20 check: every past face replaced by its last leaf\n"
       "    _lo = (lambda b_: b_) if P20TIP else (lambda b_: 0)\n")
mid = pre + mid
mid = rep(mid, "lf = np.maximum.accumulate(((k / 2) * lmx + LG[a][None]).max(axis=2), axis=1)",
          "lf = (((k / 2) * lmx + LG[a][None]).max(axis=2) if P20TIP else np.maximum.accumulate(((k / 2) * lmx + LG[a][None]).max(axis=2), axis=1))")
mid = rep(mid, "lmx2[:, :b + 1, :] + LG[a][None, :b + 1]", "lmx2[:, _lo(b):b + 1, :] + LG[a][None, _lo(b):b + 1]")
mid = rep(mid, "lmx2[j, :b + 1, :] + LGx[a][:b + 1]", "lmx2[j, _lo(b):b + 1, :] + LGx[a][_lo(b):b + 1]")
blk = '''    P20TH = os.environ.get('P20CONV')                     # P-GRD20 check: the conversion through the parts of the densities
    if P20TH is not None:
        th_ = float(P20TH)
        Ao_ = np.maximum(1 / c, th_ / zlb); Ai_ = np.maximum(1.0, (1 - th_) / zl); s_ = np.sqrt(1 / Ao_ + c / Ai_)
        fo_n = SQ(2) * O * Ao_ * s_; fi_n = SQ(2) * O * Ai_ * s_
        dom_ = (fo_n <= f2o) & (fi_n <= f2i)
        print('[p20] conv theta %g: dominated %.4f; log10 fo/f2o med %.3f min %.3f max %.3f; fi/f2i med %.3f min %.3f max %.3f' % (th_, dom_.mean(),
              np.median(np.log10(fo_n / f2o)), np.log10(fo_n / f2o).min(), np.log10(fo_n / f2o).max(), np.median(np.log10(fi_n / f2i)), np.log10(fi_n / f2i).min(), np.log10(fi_n / f2i).max()), flush=True)
        f2o = np.where(dom_, fo_n, f2o); f2i = np.where(dom_, fi_n, f2i)
'''
anchor = "    f2o = np.where(f2mask, SQ(2) * O * np.sqrt(Aco * (1 + c * Aco)), f2old); f2i = np.where(f2mask, SQ(2) * O * np.sqrt(1 / Aco + c), f2old)\n"
tail = rep(tail, anchor, anchor + blk)
K0a = "        k0u_ = 1 / (2 * O2 * zlb); kmu_ = np.maximum(k0u_, k2p_)"
K0b = "        k0u_ = 1 / (2 * O2 * (zlb + (KAP * zl if os.environ.get('P20K0', '0') == '1' else 0))); kmu_ = np.maximum(k0u_, k2p_)"
tail = rep(tail, K0a, K0b)
X0a = "                XS_ = 1 / (2 * O2 * zlb); YS_ = 8 * Ddg ** 2 * XS_ + 2 * kk1; U0W = np.sqrt(YS_ / XS_)"
X0b = "                XS_ = 1 / (2 * O2 * (zlb + (KAP * zl if os.environ.get('P20K0', '0') == '1' else 0))); YS_ = 8 * Ddg ** 2 * XS_ + 2 * kk1; U0W = np.sqrt(YS_ / XS_)"
tail = rep(tail, X0a, X0b)
mid = rep(mid, "    _lo = (lambda b_: b_) if P20TIP else (lambda b_: 0)\n",
          "    _lo = (lambda b_: b_) if P20TIP else (lambda b_: 0)\n    P20L = float(os.environ.get('P20L', '0'))\n    _wl = lambda k_, b_, sl_: (-(P20L * (vv[b_] - vv[sl_])) if (P20L > 0 and k_ == 6) else 0.0)\n")
mid = rep(mid, "lf = (((k / 2) * lmx + LG[a][None]).max(axis=2) if P20TIP else np.maximum.accumulate(((k / 2) * lmx + LG[a][None]).max(axis=2), axis=1))",
          "lf = (((k / 2) * lmx + LG[a][None]).max(axis=2) if P20TIP else (np.maximum.accumulate(((k / 2) * lmx + LG[a][None]).max(axis=2) + (P20L * vv[None, :] if (P20L > 0 and k == 6) else 0.0), axis=1) - (P20L * vv[None, :] if (P20L > 0 and k == 6) else 0.0)))")
mid = rep(mid, "lmx2[:, _lo(b):b + 1, :] + LG[a][None, _lo(b):b + 1]", "lmx2[:, _lo(b):b + 1, :] + LG[a][None, _lo(b):b + 1] + np.reshape(_wl(k, b, slice(_lo(b), b + 1)), (1, -1, 1))")
mid = rep(mid, "lmx2[j, _lo(b):b + 1, :] + LGx[a][_lo(b):b + 1]", "lmx2[j, _lo(b):b + 1, :] + LGx[a][_lo(b):b + 1] + np.reshape(_wl(k, b, slice(_lo(b), b + 1)), (-1, 1))")
tail = rep(tail, "            cX = (u + 6 * Ddg) if U_A1 else (u + 18 * Ddg ** 2 / u); cY = (1 / u) if U_A1 else (2 / u)",
           "            cX = ((u + 6 * Ddg) if U_A1 else (u + 18 * Ddg ** 2 / u)) + float(os.environ.get('P20L', '0')); cY = (1 / u) if U_A1 else (2 / u)")
WRITER = head + mid + tail
open(S + 'g0v/levelW_rebuilt.py', 'w').write(WRITER)          # must equal p20n/levelW.py byte for byte

# ------------------------------------------------------------------ G0v's patches --------------------------------------
# (1) faceopt takes the weight of its order: wL (default: the writer's P20L at k = 6, none at k = 4); the weight is
#     exp(-wL (v_b - v)) on v0^k under the face supremum ('past' faces). wL = 0 gives the old numbers exactly.
mid = rep(mid, "    def faceopt(k, LG, ftype, extra=()):", "    def faceopt(k, LG, ftype, extra=(), wL=None):")
mid = rep(mid, "        lW = np.zeros(sh); lF = np.zeros((nu, nv)); lFx = [np.zeros((nu, nv)) for _ in extra];",
          "        LW_ = (P20L if k == 6 else 0.0) if wL is None else float(wL)\n        lW = np.zeros(sh); lF = np.zeros((nu, nv)); lFx = [np.zeros((nu, nv)) for _ in extra];")
mid = rep(mid, "(P20L * vv[None, :] if (P20L > 0 and k == 6) else 0.0)", "(LW_ * vv[None, :])", 2)
mid = rep(mid, "np.reshape(_wl(k, b, slice(_lo(b), b + 1)), (1, -1, 1))", "np.reshape(-(LW_ * (vv[b] - vv[_lo(b):b + 1])), (1, -1, 1))")
mid = rep(mid, "np.reshape(_wl(k, b, slice(_lo(b), b + 1)), (-1, 1))", "np.reshape(-(LW_ * (vv[b] - vv[_lo(b):b + 1])), (-1, 1))")
# (2) n per point (lem:tl5-hfj-conv): per point the share n of a grid (with zb/c) minimising (1 - w) log(f^o/f_2^o) + w log(f^i/f_2^i)
#     among the shares whose pair is at most the old one in both entries; elsewhere the old pair.
nblk = '''    G0V_NW = os.environ.get('G0V_NW')                    # G0v: n per point (lem:tl5-hfj-conv), the rule of weight w
    if G0V_NW is not None:
        w_ = float(G0V_NW)
        NG_ = [0.0, 0.005, 0.01, 0.02, 0.03, 0.05, 0.07, 0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
        cand_ = [np.full_like(zl, t_) for t_ in NG_] + [np.clip(zlb / c, 0.0, 1.0)]
        bestJ_ = np.full_like(zl, np.inf); fo_b = f2o.copy(); fi_b = f2i.copy(); nsel_ = np.full_like(zl, -1.0)
        for n_ in cand_:
            Ao_ = np.maximum(1 / c, n_ / zlb); Ai_ = np.maximum(1.0, (1 - n_) / zl); s_ = np.sqrt(1 / Ao_ + c / Ai_)
            fo_n = SQ(2) * O * Ao_ * s_; fi_n = SQ(2) * O * Ai_ * s_
            dom_ = (fo_n <= f2o) & (fi_n <= f2i)
            J_ = (1 - w_) * np.log(fo_n / f2o) + w_ * np.log(fi_n / f2i)
            m_ = dom_ & (J_ < bestJ_)
            bestJ_ = np.where(m_, J_, bestJ_); fo_b = np.where(m_, fo_n, fo_b); fi_b = np.where(m_, fi_n, fi_b); nsel_ = np.where(m_, n_, nsel_)
        qq9_ = lambda a_: [float(np.quantile(a_, p_)) for p_ in (0.0, 0.05, 0.25, 0.5, 0.75, 0.95, 1.0)]
        NREC = dict(w=w_, dom_frac=float((nsel_ >= 0).mean()), n_q=qq9_(np.where(nsel_ >= 0, nsel_, np.nan)[nsel_ >= 0]) if (nsel_ >= 0).any() else None,
                    fo_fall_q=qq9_(np.log10(fo_b / f2o)), fi_fall_q=qq9_(np.log10(fi_b / f2i)))
        print('[G0v] n rule w %g: dominated %.4f; n quantiles %s; log10 fo/f2o %s; fi/f2i %s' % (w_, NREC['dom_frac'], NREC['n_q'],
              ' '.join('%.3f' % z_ for z_ in NREC['fo_fall_q']), ' '.join('%.3f' % z_ for z_ in NREC['fi_fall_q'])), flush=True)
        f2o = fo_b; f2i = fi_b
'''
tail = rep(tail, anchor + blk, anchor + blk + nblk)
tail = rep(tail, "    row['caps'] = dict(c1coef=c1coef,", "    if G0V_NW is not None: row['nrule'] = NREC\n    row['caps'] = dict(c1coef=c1coef,")
kbs = ("    if os.environ.get('G0V_KBSPLIT', '0') == '1':        # G0v price (hypothetical upper figure): every monomial of K^D through D_g alone:\n"
       "        # 2 O^2 D_g^2 <= (1/c) e_o + e_i, so the Cauchy-Schwarz pairs with k_o = 1/c and any k_i' in [1, 1/z]; per point the best by the\n"
       "        # rule's objective (with the n rule's pair among the candidates), taken where both entries are at most the old pair\n"
       "        wS_ = float(G0V_NW) if G0V_NW is not None else 0.0; f2o0_ = SQ(2) * O * np.sqrt(Aco * (1 + c * Aco)) * 0 + np.where(f2mask, SQ(2) * O * np.sqrt(Aco * (1 + c * Aco)), f2old); f2i0_ = np.where(f2mask, SQ(2) * O * np.sqrt(1 / Aco + c), f2old)\n"
       "        JS_ = (1 - wS_) * np.log(f2o / f2o0_) + wS_ * np.log(f2i / f2i0_); nS_ = 0\n"
       "        for q_ in np.linspace(0.0, 1.0, 21):\n"
       "            ki_ = np.maximum(1.0, 1 / zl) ** q_; s_ = np.sqrt(c + c / ki_); fo_s = SQ(2) * O * (1 / c) * s_; fi_s = SQ(2) * O * ki_ * s_\n"
       "            dom_s = (fo_s <= f2o0_) & (fi_s <= f2i0_); J_ = (1 - wS_) * np.log(fo_s / f2o0_) + wS_ * np.log(fi_s / f2i0_); m_ = dom_s & (J_ < JS_)\n"
       "            JS_ = np.where(m_, J_, JS_); f2o = np.where(m_, fo_s, f2o); f2i = np.where(m_, fi_s, f2i); nS_ = nS_ + int(m_.sum())\n"
       "        print('[G0v] k_B split price (w %g): updates %d; log10 fi/f2i_old median %.3f, fo/f2o_old median %.3f' % (wS_, nS_, np.median(np.log10(f2i / f2i0_)), np.median(np.log10(f2o / f2o0_))), flush=True)\n")
tail = rep(tail, "    if G0V_NW is not None: row['nrule'] = NREC\n", kbs + "    if G0V_NW is not None: row['nrule'] = NREC\n")
# (3) the weights of G0u with the new constants (G0V_WOLD = 1): u_1 from the bracket with k_2^a (frak k_0 = 1/(2 O^2 zb)), u_0 and the
#     search targets of the zeroth-order forms with the old k_0; the integrands with k_0^j (the containment check at the same weights).
tail = rep(tail, K0b, K0b + "\n        WOLD = os.environ.get('G0V_WOLD', '0') == '1'; kmuW_ = np.maximum(1 / (2 * O2 * zlb), k2p_) if WOLD else kmu_")
tail = rep(tail, "X_ = (m1 * np.sqrt(k2p_) + np.sqrt(wp * kmu_)) ** 2; Y_ = dgam ** 2 * (lD * np.sqrt(k2p_) + (lJ + np.sqrt(2 * wp)) * np.sqrt(kmu_)) ** 2",
           "X_ = (m1 * np.sqrt(k2p_) + np.sqrt(wp * kmuW_)) ** 2; Y_ = dgam ** 2 * (lD * np.sqrt(k2p_) + (lJ + np.sqrt(2 * wp)) * np.sqrt(kmuW_)) ** 2")
tail = rep(tail, X0b, "                XS_ = 1 / (2 * O2 * (zlb + (KAP * zl if os.environ.get('P20K0', '0') == '1' else 0))); XSo_ = 1 / (2 * O2 * zlb); XST_ = XSo_ if WOLD else XS_\n"
           "                L0V = float(os.environ.get('G0V_L0', '0'))                    # G0v: the zeroth-order forms, weight exp(-L0 (v_b - v)) on v0^4, cost L0 in u_0^a\n"
           "                YS_ = 8 * Ddg ** 2 * XST_ + 2 * kk1; U0W = np.sqrt(YS_ / XST_)")
tail = rep(tail, "                gSl = R ** -3 * 2 * np.sqrt(XS_ * YS_);", "                gSl = R ** -3 * 2 * np.sqrt(XST_ * YS_);")
tail = rep(tail, "rf_u(XS_, D2z, kk1,", "rf_u(XST_, D2z, kk1,", 3)
RFN_OLD = tail[tail.index("                    def rfn_u(uold_, mu_, t_, cc_):"):tail.index("                    rh0 = {mu_: ceq.C2(RK(2), mu_ ** -2, mu_ ** -1, 80000) for mu_ in MUS}")]
RFN_NEW = '''                    def rfn_u(uold_, mu_, t_, cc_):
                        # G0u: the brackets of C_S^(f,a) and C_S^(h,a) (without R^-3) at one u_0 per point: 'reb' minimises max(g_f, cc g_h)
                        # G0v: u_0^a + L0 (the cost of the zeroth-order forms), and with WOLD the weight from the old k_0, the integrands with k_0^j
                        mz_ = mu_ * zfr ** 2; d_ = Ddg
                        def mk_(XSv, kmv, Lv):
                            al_ = (lambda u_: u_ + 4 * d_ + Lv) if U_A0 else (lambda u_: u_ + 8 * D2z / u_ + Lv)
                            be_ = (lambda u_: 1 / u_) if U_A0 else (lambda u_: 2 / u_)
                            if U_B0:
                                FW_ = lambda u_: np.maximum(al_(u_) * XSv, be_(u_) * kk1)
                                W2f_ = lambda u_: np.maximum(be_(u_) * kk1 + 6 * mz_ * k2p_ * al_(u_), 7 * mz_ * kmv * al_(u_))
                                W2h_ = lambda u_: np.maximum(be_(u_) * kk1 + 6 * mz_ * k2p_ * al_(u_), 6 * mz_ * kmv * al_(u_) + t_ * FW_(u_))
                            else:
                                FW_ = lambda u_: al_(u_) * XSv + be_(u_) * kk1
                                W2f_ = lambda u_: np.maximum(be_(u_) * kk1 + 6 * mz_ * kk2 * al_(u_), 7 * mz_ * kk2 * al_(u_))
                                W2h_ = lambda u_: np.maximum(be_(u_) * kk1 + 6 * mz_ * kk2 * al_(u_), 6 * mz_ * kk2 * al_(u_) + t_ * FW_(u_))
                            return FW_, (lambda u_: np.minimum(FW_(u_), W2f_(u_))), (lambda u_: np.minimum(FW_(u_), W2h_(u_)))
                        FW_, gf_, gh_ = mk_(XS_, kmu_, L0V)                                   # the integrands
                        FWw_, gfw_, ghw_ = mk_(XSo_, kmuW_, 0.0) if WOLD else (FW_, gf_, gh_)   # the weight's objective
                        if U_W0F is not None:
                            u_ = U_W0F * uold_
                            return u_, gf_(u_), gh_(u_), FW_(u_)
                        obj_ = lambda u_: np.maximum(gfw_(u_), cc_ * ghw_(u_))
                        XSc_ = XSo_ if WOLD else XS_; Lc_ = 0.0 if WOLD else L0V
                        c1_ = (-(2 * d_ + Lc_ / 2) + np.sqrt((2 * d_ + Lc_ / 2) ** 2 + kk1 / XSc_)) if (U_A0 and U_B0) else np.sqrt((kk1 if U_A0 else 2 * kk1 + 8 * D2z * XSc_) / XSc_)
                        c2_ = np.sqrt(kk1 / (6 * mz_ * (k2p_ if U_B0 else kk2)) * (1.0 if U_A0 else 2.0))
                        cands_ = [uold_, 0.5 * uold_, c1_, c2_]
                        best = obj_(cands_[0]); bl = np.log(cands_[0])
                        for c_ in cands_[1:]:
                            o_ = obj_(c_); k_ = o_ < best; best = np.where(k_, o_, best); bl = np.where(k_, np.log(c_), bl)
                        lo = np.log(np.minimum.reduce(cands_)) - 2.5; hi = np.log(np.maximum.reduce(cands_)) + 2.5; n_ = 161
                        for i_ in range(n_):
                            lu = lo + (hi - lo) * i_ / (n_ - 1); o_ = obj_(np.exp(lu)); k_ = o_ < best; best = np.where(k_, o_, best); bl = np.where(k_, lu, bl)
                        st = (hi - lo) / (n_ - 1); bl0 = bl.copy()
                        for i_ in range(41):
                            lu = bl0 + st * (i_ - 20) / 20; o_ = obj_(np.exp(lu)); k_ = o_ < best; best = np.where(k_, o_, best); bl = np.where(k_, lu, bl)
                        u_ = np.exp(bl)
                        return u_, gf_(u_), gh_(u_), FW_(u_)
'''
tail = rep(tail, RFN_OLD, RFN_NEW)
# (4) the zeroth-order searches take the weight L0 (their face suprema), and their forms are kept for the one family
tail = rep(tail, "                lWa_, _, lFa_, _, _ = faceopt(4, RSr(np.log(gSo)), 'past', [RSr(np.log(gSl))] + ((RFL + ([] if U_EXACT0 else RFLN)) if RFB is not None else []))\n",
           "                lWa_, _, lFa_, _, _ = faceopt(4, RSr(np.log(gSo)), 'past', [RSr(np.log(gSl))] + ((RFL + ([] if U_EXACT0 else RFLN)) if RFB is not None else []), wL=L0V); TSa0_ = FACE_LAST[0]\n")
tail = rep(tail, "                lWn_, lFn_, lFnx_, _, _ = faceopt(4, RSr(np.log(gSl)), 'past', ((RFL + ([] if U_EXACT0 else RFLN)) if RFB is not None else []))\n",
           "                lWn_, lFn_, lFnx_, _, _ = faceopt(4, RSr(np.log(gSl)), 'past', ((RFL + ([] if U_EXACT0 else RFLN)) if RFB is not None else []), wL=L0V); TSn0_ = FACE_LAST[0]\n")
tail = rep(tail, "                    lWr_, _, lFxr_, _, _ = faceopt(4, RFL[RFI[(mu_, tr_, 'f')]], 'past', [RFL[RFI[k_]] for k_ in keys_] + ([] if U_EXACT0 else [RFLN[RFIN[k_]] for k_ in keys_]))\n",
           "                    lWr_, _, lFxr_, _, _ = faceopt(4, RFL[RFI[(mu_, tr_, 'f')]], 'past', [RFL[RFI[k_]] for k_ in keys_] + ([] if U_EXACT0 else [RFLN[RFIN[k_]] for k_ in keys_]), wL=L0V); TSr0_ = FACE_LAST[0]\n"
           "                    if ONE0:                                                     # G0v: C_(0,0) on S_a at each candidate form of the zeroth-order family\n"
           "                        C00c_ = [fam00(T_) for T_ in (TSa0_, TSn0_, TSr0_)]\n")
# the joint choice of the zeroth-order family per face: one candidate for C_S^f, C_S^h and C_(0,0) (by the face maximum of max(g1 rho C_S^h, C_S^f))
tail = rep(tail, "                        for k_ in 'fh':\n                            i_ = RFIN[(mu_, t_, k_)] + RFOFF; j_ = keys_.index((mu_, t_, k_)) + RO3\n"
           "                            out_[k_] = bestface([cnd(lWa_, lFa_[1 + i_]), cnd(lWn_, lFnx_[i_]), cnd(lWr_, lFxr_[j_])])\n",
           "                        cands0_ = {}\n"
           "                        for k_ in 'fh':\n                            i_ = RFIN[(mu_, t_, k_)] + RFOFF; j_ = keys_.index((mu_, t_, k_)) + RO3\n"
           "                            cands0_[k_] = [cnd(lWa_, lFa_[1 + i_]), cnd(lWn_, lFnx_[i_]), cnd(lWr_, lFxr_[j_])]\n"
           "                            out_[k_] = bestface(cands0_[k_])\n")
tail = rep(tail, "                        rho_ = RFB[(mu_, t_)]['rho']\n                        CSf_ = out_['f'][0] if RF_ZERO else CSx.copy()\n",
           "                        if ONE0:                                                 # G0v: one family per face for the zeroth-order steps\n"
           "                            rhoq_ = RFB[(mu_, t_)]['rho']\n"
           "                            Mf_ = np.stack([np.asarray(c_).reshape(sh) for c_ in cands0_['f']]); Mh_ = np.stack([np.asarray(c_).reshape(sh) for c_ in cands0_['h']])\n"
           "                            ks_ = np.argmin(np.maximum(G1X * rhoq_ * Mh_, Mf_).max(axis=3), axis=0)\n"
           "                            pc_ = {'f': out_['f'][0], 'h': out_['h'][0]}\n"
           "                            out_['f'] = (np.take_along_axis(Mf_, ks_[None, :, :, None], axis=0)[0].ravel(), np.bincount(ks_.ravel(), minlength=3) / ks_.size)\n"
           "                            out_['h'] = (np.take_along_axis(Mh_, ks_[None, :, :, None], axis=0)[0].ravel(), out_['f'][1])\n"
           "                            M0_ = np.stack([np.asarray(c_).reshape(sh) for c_ in C00c_]); C00o_ = np.take_along_axis(M0_, ks_[None, :, :, None], axis=0)[0].ravel()\n"
           "                            ONE0REC[(mu_, t_)] = dict(C00=C00o_, f_sup=float(np.log10(out_['f'][0].max() / pc_['f'].max())), h_sup=float(np.log10(out_['h'][0].max() / pc_['h'].max())),\n"
           "                                                      cp0_sup=float(np.log10(np.maximum(G1X * rhoq_ * out_['h'][0], out_['f'][0]).max() / np.maximum(G1X * rhoq_ * pc_['h'], pc_['f']).max())),\n"
           "                                                      C00_sup=float(np.log10(C00o_.max() / C00x.max())), csel=[float(z_) for z_ in out_['f'][1]])\n"
           "                        rho_ = RFB[(mu_, t_)]['rho']\n                        CSf_ = out_['f'][0] if RF_ZERO else CSx.copy()\n")
tail = rep(tail, "                    _, t_, CSf_, CSh_, rho_, wf_, wh_ = best_\n",
           "                    _, t_, CSf_, CSh_, rho_, wf_, wh_ = best_\n"
           "                    C00xm_ = ONE0REC[(mu_, t_)]['C00'] if ONE0 else C00x\n")
tail = rep(tail, "                    RFS[mu_] = dict(CSf=CSf_, CSh=CSh_, C00h=rho_ * C00x, info=dict(",
           "                    RFS[mu_] = dict(CSf=CSf_, CSh=CSh_, C00h=rho_ * C00xm_, C00x=C00xm_, info=dict(")
tail = rep(tail, "                        t=t_, rho=rho_, CSf_over_CSl=", "                        one0=({k__: v__ for k__, v__ in ONE0REC[(mu_, t_)].items() if k__ != 'C00'} if ONE0 else None),\n                        t=t_, rho=rho_, CSf_over_CSl=")
# the C_(0,0) of a candidate form: w0(p)^4 sup_(S_a) v0^4, with the weight lambda(1/2)^-4 = exp(-L0 (v_b - v_(1/2)))
tail = rep(tail, "                RFB = None; RFLN = []; RFIN = {}\n",
           "                RFB = None; RFLN = []; RFIN = {}\n"
           "                ONE0 = os.environ.get('G0V_ONE', '0') == '1'; ONE0REC = {}\n"
           "                def fam00(TS_):\n"
           "                    LM_, LWp_ = famLM(TS_, 4)\n"
           "                    lF_ = LM_[:, :, 0, :].max(axis=2) - L0V * (vv[None, :] - vv[0])\n"
           "                    return np.sqrt(86 * np.pi ** 2 * 6 * CE[2] * np.exp(LWp_ + lF_[:, :, None])).ravel() * FR[2]\n")
# (5) prices: C_S^(h,a) scaled (within C_P^0 and wherever it enters), k_B scaled, the coefficient of rho in eps (conv_r) scaled
tail = rep(tail, "                    v_['CSf'] = v_['CSf'] * CSS_ * U_KAP0; v_['CSh'] = v_['CSh'] * CSS_ * U_KAP0",
           "                    v_['CSf'] = v_['CSf'] * CSS_ * U_KAP0; v_['CSh'] = v_['CSh'] * CSS_ * U_KAP0 * float(os.environ.get('G0V_CSHS', '1'))")
tail = rep(tail, "                kB = np.maximum(zfr, g1)", "                kB = np.maximum(zfr, g1) * float(os.environ.get('G0V_KBS', '1'))")
tail = rep(tail, "                                  cvr = P['conv_r'] * 4 * s1 / (1 - xl)", "                                  cvr = P['conv_r'] * 4 * s1 / (1 - xl) * CVRS")
tail = rep(tail, "                capv = CAPF * min(t1 * c1coef, t2 * c2coef)\n", "                capv = CAPF * min(t1 * c1coef, t2 * c2coef)\n                CVRS = float(os.environ.get('G0V_CVRS', '1'))\n")
# (6) the S_F split (log10 of its e_o and e_i parts, without the factor q and 8 sqrt 2) in the rule record's dict
tail = rep(tail, "                        cache[keyS] = (lSF, lSM, rMr, rM0, eMc, lStot, e['Rrho'], e['R0'])\n",
           "                        cache[keyS] = (lSF, lSM, rMr, rM0, eMc, lStot, e['Rrho'], e['R0'])\n"
           "                        cacheO[keyS] = ((-1.5 * math.log(mu) + logtrap((np.log(e['ao']).reshape(sh) + lef).max(axis=(1, 2)), uu)) / math.log(10),\n"
           "                                        (-1.5 * math.log(mu) + logtrap((np.log(e['ai']).reshape(sh) + lef).max(axis=(0, 2)), vv)) / math.log(10))\n")
tail = rep(tail, "                cache = {}; cacheU = {}; cacheQ = {}\n", "                cache = {}; cacheU = {}; cacheQ = {}; cacheO = {}\n")
tail = rep(tail, "                                  rfd = dict(route='s', **capd)\n", "                                  rfd = dict(route='s', SFoi=cacheO.get(keyS), **capd)\n")
tail = rep(tail, "(math.log(0.5) + lclose - math.log(conv_s)) / LN) + tl_ + (dict(route='r', **capd,",
           "(math.log(0.5) + lclose - math.log(conv_s)) / LN) + tl_ + (dict(route='r', SFoi=cacheO.get(keyS), **capd,")
# (7) one family of first-order forms per face (G0V_ONE): per mu, per face one (form, L) for every first-order constant,
#     C_(1,rho) and the terms on S_a included, chosen by Gamma's integrand at x_D (G0V_SELW < 1: the scaled family Gamma B at that omega)
FAMLM = '''    def famLM(TS_, k_):
        """G0v: per face (a, b) its form TS_[a, b]: LM[a, b, q, x] = (k/2) log lmax at the leaf q, LWp[a, b, x] = -(k/2) log lmin at the leaf b"""
        nu_, nv_, nx_ = sh; LM_ = np.empty((nu_, nv_, nv_, nx_)); LWp_ = np.empty((nu_, nv_, nx_)); ib_ = np.arange(nv_)
        for a_ in range(nu_):
            lmx_, lmn_ = mvals(TS_[a_, :, 0], TS_[a_, :, 1], a_)
            LM_[a_] = (k_ / 2) * lmx_; LWp_[a_] = -(k_ / 2) * lmn_[ib_, ib_, :]
        return LM_, LWp_
'''
mid = rep(mid, "    t0f = time.time()\n", FAMLM + "    t0f = time.time()\n")
ONEB = '''        ONEF = PON and FAM and os.environ.get('G0V_ONE', '0') == '1'
        C1RXM, C10NM, C10GM = {}, {}, {}
        if ONEF:
            t0v = time.time()
            LGRID = [float(s_) for s_ in os.environ.get('G0V_LG', '0').split(',')]
            LSRCH = [float(s_) for s_ in os.environ.get('G0V_LS', '').split(',') if s_]
            SELW = float(os.environ.get('G0V_SELW', '1'))
            assert float(os.environ.get('P20L', '0')) == 0.0, 'G0V_ONE takes its L from G0V_LG'
            nu_, nv_, nx_ = sh
            QM_ = (np.arange(nv_)[None, :] <= np.arange(nv_)[:, None])[None, :, :, None]       # [b, q]: q <= b
            DV_ = (vv[:, None] - vv[None, :])[None, :, :, None]                               # v_b - v_q
            def famF(LM_, g0_, gX_, Lf_, kind_='past'):
                g0r_ = np.asarray(g0_).reshape(sh)
                if kind_ == 'past':
                    if gX_ is None:
                        T_ = LM_ + np.log(g0r_)[:, None, :, :]
                    else:
                        T_ = LM_ + np.log(g0r_[:, None, :, :] + Lf_[:, :, None, None] * np.asarray(gX_).reshape(sh)[:, None, :, :])
                    T_ = np.where(QM_, T_ - Lf_[:, :, None, None] * DV_, -np.inf)
                    return T_.max(axis=(2, 3))
                G_ = np.log(g0r_[:, 0, :])[:, None, :] if gX_ is None else np.log(g0r_[:, 0, :][:, None, :] + Lf_[:, :, None] * np.asarray(gX_).reshape(sh)[:, 0, :][:, None, :])
                return (LM_[:, :, 0, :] + G_).max(axis=2) - Lf_ * (vv[None, :] - vv[0])
            def gXof(mu_, kind_):                                       # the coefficient of the cost L: R^-3 times the part with |B|^2
                wp_ = wpr(mu_); m1_ = 1.0 if MU1 else math.sqrt(mu_)
                if U_B1 and not U_EXACT:
                    return R ** -3 * (m1_ * np.sqrt(k2p_) + np.sqrt(wp_ * kmu_)) ** 2
                return {'U': R ** -3 * kk2 * (m1_ + np.sqrt(wp_)) ** 2, 'D': R ** -3 * k2p_ * mu_, 'J': R ** -3 * kk2 * wp_}[kind_]
            KI_ = {'U': 0, 'D': 1, 'J': 2}
            def s23(tg_):
                s2_ = tg_[1] if tg_[0] in ('s2', 'w') else 1.0; s3_ = tg_[1] if tg_[0] in ('s3', 'w') else 1.0
                if tg_[0] == 'e2': s2_, s3_ = 0.99 * tg_[1], tg_[1]
                if tg_[0] == 'e3': s2_, s3_ = tg_[1], 0.99 * tg_[1]
                return s2_, s3_
            ONER = {}
            for mu_ in MUS:
                gs_ = gNEW(mu_, XD, 7, SELW, SELW, rf=T_FACE) if SELW < 1 else gNEW(mu_, XD, 7, rf=T_FACE)
                gs0_ = gs_[0]; gsX_ = gXof(mu_, 'U')
                TSL_ = [TSW[0]] + ([TSW[1]] if 1 in TSW else []) + ([TS2[mu_]] if mu_ in TS2 else [])
                for Ls_ in LSRCH:
                    faceopt(6, RSr(np.log(gs0_ + Ls_ * gsX_)), 'past', (), wL=Ls_); TSL_.append(FACE_LAST[0])
                LMs_ = [famLM(T_, 6) for T_ in TSL_]
                PHI_ = np.stack([np.stack([LWp_.max(axis=2) + famF(LM_, gs0_, gsX_, np.full((nu_, nv_), L_)) for L_ in LGRID]) for LM_, LWp_ in LMs_])
                PF_ = PHI_.reshape(-1, nu_, nv_); kk_ = np.argmin(PF_, axis=0); cs_, ls_ = np.unravel_index(kk_, PHI_.shape[:2])
                Lsel_ = np.array(LGRID)[ls_]
                LMsel_ = np.empty_like(LMs_[0][0]); LWsel_ = np.empty_like(LMs_[0][1])
                for c_ in range(len(TSL_)):
                    m_ = cs_ == c_
                    LMsel_[m_] = LMs_[c_][0][m_]; LWsel_[m_] = LMs_[c_][1][m_]
                LWr_ = LWsel_.ravel()
                val_ = lambda F_: np.sqrt(CSH3 * np.exp(LWr_ + rep(F_))).reshape(sh)
                rec_ = dict(L_frac={'%g' % L_: float((ls_ == i_).mean()) for i_, L_ in enumerate(LGRID)}, c_frac=[float((cs_ == i_).mean()) for i_ in range(len(TSL_))],
                            L_med=float(np.median(Lsel_)), ncand=len(TSL_))
                old1_ = {}
                for (m__, x_, n_, kind) in list(PIDX):
                    if m__ != mu_ or kind != 'U': continue
                    gg_ = gNEW(mu_, x_, n_, rf=T_FACE)
                    if gg_[1] is None:
                        W_ = val_(famF(LMsel_, gg_[0], gXof(mu_, 'U'), Lsel_))
                    else:
                        U_ = val_(famF(LMsel_, gg_[0], gXof(mu_, 'U'), Lsel_))
                        DJ_ = val_(famF(LMsel_, gg_[1], gXof(mu_, 'D'), Lsel_)) + val_(famF(LMsel_, gg_[2], gXof(mu_, 'J'), Lsel_))
                        W_ = np.minimum(U_, DJ_) if SPLITC else U_
                    old1_[(x_, n_)] = C1W[(mu_, x_, n_)]
                    C1W[(mu_, x_, n_)] = C1S * U_KAP1 * W_.ravel()
                old2_ = {}
                for (m__, x_, tg_, kind) in list(PIDX2):
                    if m__ != mu_ or kind != 'U': continue
                    s2_, s3_ = s23(tg_)
                    gg_ = gNEW(mu_, x_, 7, s2_, s3_, rf=T_FACE)
                    if gg_[1] is None:
                        W_ = val_(famF(LMsel_, gg_[0], gXof(mu_, 'U'), Lsel_))
                    else:
                        U_ = val_(famF(LMsel_, gg_[0], gXof(mu_, 'U'), Lsel_))
                        DJ_ = val_(famF(LMsel_, gg_[1], gXof(mu_, 'D'), Lsel_)) + val_(famF(LMsel_, gg_[2], gXof(mu_, 'J'), Lsel_))
                        W_ = np.minimum(U_, DJ_) if SPLITC else U_
                    old2_[(x_, tg_)] = C1W2[(mu_, x_, tg_)]
                    C1W2[(mu_, x_, tg_)] = C1S * U_KAP1 * W_.ravel()
                Fr_ = famF(LMsel_, R ** -3 * 32 * dgam ** 2 * k2 ** 2, None, Lsel_)
                C1RXM[mu_] = (np.sqrt(258 * CE[3] * np.exp(LWr_ + rep(Fr_ + np.log(np.maximum(facearea, 1e-300))))) * float(os.environ.get('G0K_C1RS', '1')) * U_KAP1
                              * (FR[3] if PON else 1.0))
                C10NM[mu_] = {nu: np.sqrt(516 * np.pi ** 2 * CE[3] * np.exp(LWr_ + rep(famF(LMsel_, (1 + 6 * L2M[nu]) ** 2, None, Lsel_, 'Sa')))) * (FR[3] if PON else 1.0) for nu in NUS}
                C10GM[mu_] = np.sqrt(516 * np.pi ** 2 * CE[3] * np.exp(LWr_ + rep(famF(LMsel_, (1 + 6 * L2) ** 2, None, Lsel_, 'Sa')))) * (FR[3] if PON else 1.0)
                lr_ = lambda a_, b_: float(np.log10(np.max(a_) / np.max(b_)))
                rec_.update(one_over_pc={('%g|%d' % (XD, n_)): lr_(C1W[(mu_, XD, n_)], old1_[(XD, n_)]) for n_ in NW if (XD, n_) in old1_})
                rec_['one_over_pc'].update({('%g|w%g' % (XD, w_)): lr_(C1W2[(mu_, XD, ('w', w_))], old2_[(XD, ('w', w_))]) for w_ in OMG if (XD, ('w', w_)) in old2_ and w_ in (0.95, 0.8, 0.66, 0.5)})
                rec_.update(C1r_over_pc=lr_(C1RXM[mu_], C1rx), C10_over_pc=lr_(C10NM[mu_][mu_], C10n_E[mu_]), C10g_over_pc=lr_(C10GM[mu_], C10g_E))
                ONER['%g' % mu_] = rec_
                if os.environ.get('G0V_NPZ') == '1':
                    np.savez_compressed('fam_%s_%d_%s%s_%g.npz' % (TAG, N, sys.argv[3], os.environ.get('G0H_TAG', ''), mu_), Lsel=Lsel_, csel=cs_,
                                        C1_7=C1W[(mu_, XD, 7)], C1_7pc=old1_[(XD, 7)], C1_1=C1W[(mu_, XD, 1)], C1_1pc=old1_[(XD, 1)], C1r=C1RXM[mu_], C1rpc=C1rx)
            row.setdefault('onef', {})['%d' % N] = ONER
            print('[%s] u* %.2f N %d: G0v one family %.0f s: %s' % (TAG, ust, N, time.time() - t0v, ' | '.join('mu %s L %s c %s G %+.3f w.66 %+.3f r %+.3f' % (
                m_, ' '.join('%s:%.2f' % kv_ for kv_ in r_['L_frac'].items()), ' '.join('%.2f' % z_ for z_ in r_['c_frac']), r_['one_over_pc'].get('%g|7' % XD, float('nan')),
                r_['one_over_pc'].get('%g|w0.66' % XD, float('nan')), r_['C1r_over_pc']) for m_, r_ in ONER.items())), flush=True)
'''
tail = rep(tail, "        out = {}; PATT = {}\n", ONEB + "        out = {}; PATT = {}\n")
tail = rep(tail, "            k1m = K1M[mu]; k1mu = k1m[N - 1]; C10m = C10n_E[mu]\n",
           "            if ONEF:                                                            # G0v: the one family's C_(1,rho) and terms on S_a at this mu\n"
           "                C1rx = C1RXM[mu]; C10n_E = C10NM[mu]; C10g_E = C10GM[mu]\n"
           "            k1m = K1M[mu]; k1mu = k1m[N - 1]; C10m = C10n_E[mu]\n")
tail = rep(tail, "            CP0v = T_CP0S * np.maximum(G1X * CShm, CSfm); CP00v = np.maximum(G1X * C00hm, C00x); C00mx = np.maximum(C00hm, C00x)\n",
           "            C00xm = RFS[mu]['C00x'] if (RFS is not None and mu in RFS and 'C00x' in RFS[mu]) else C00x\n"
           "            CP0v = T_CP0S * np.maximum(G1X * CShm, CSfm); CP00v = np.maximum(G1X * C00hm, C00xm); C00mx = np.maximum(C00hm, C00xm)\n")
# (8) zeroth-order npz (containment): C_S^f, C_S^h at each mu
tail = rep(tail, "                row.setdefault('rf', {})['%d' % N] = {'%g' % m_: v_['info'] for m_, v_ in RFS.items()}\n",
           "                row.setdefault('rf', {})['%d' % N] = {'%g' % m_: v_['info'] for m_, v_ in RFS.items()}\n"
           "                if os.environ.get('G0V_NPZ') == '1':\n"
           "                    np.savez_compressed('zero_%s_%d_%s%s.npz' % (TAG, N, sys.argv[3], os.environ.get('G0H_TAG', '')), **{('%s_%g' % (k__, m_)): v_[k__] for m_, v_ in RFS.items() for k__ in ('CSf', 'CSh')})\n")
tail = rep(tail, "        print('[%s] u* %.2f N %d: E constants %.0f s' % (TAG, ust, N, time.time() - t0n), flush=True)\n",
           "        print('[%s] u* %.2f N %d: E constants %.0f s' % (TAG, ust, N, time.time() - t0n), flush=True)\n"
           "        if os.environ.get('G0V_NPZ') == '1':\n"
           "            np.savez_compressed('first_%s_%d_%s%s.npz' % (TAG, N, sys.argv[3], os.environ.get('G0H_TAG', '')), **{('C1W_%g_%g_%d' % k__): v__ for k__, v__ in C1W.items() if k__[1] == XD},\n"
           "                                **{('C1W2_%g_%g_%g' % (k__[0], k__[1], k__[2][1])): v__ for k__, v__ in C1W2.items() if k__[1] == XD and k__[2][0] == 'w' and k__[2][1] in (0.95, 0.8, 0.66, 0.5)}, C1r=C1r_E)\n")
open(S + 'g0v/levelX.tmp', 'w').write(head + mid + tail)
import ast, os; ast.parse(open(S + 'g0v/levelX.tmp').read()); os.replace(S + 'g0v/levelX.tmp', S + 'g0v/levelX.py'); print('ok', len(open(S + 'g0v/levelX.py').read().split('\n')))
