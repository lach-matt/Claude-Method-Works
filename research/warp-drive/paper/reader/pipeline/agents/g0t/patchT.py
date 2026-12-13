"""G0t: P-GRD18 (sec:tl5-hfr, Section 57.33, merged at 863593e7; reader's fixed copy md5 3954982c) on top of G0s (P-GRD17 + round 16).
Builds g0t/levelT_mid.py from g0p/levelL_mid.py and g0t/levelT_tail.py from g0s/levelS_tail.py.
Switches (both default on):
- G0T_FACE (switch 1, lem:tl5-hfr-face): K_rec^r(q), the closed form of lem:tl5-hfr-rec (a) with h = HMAX >= s_1^v, takes the place of
  k_sharp K_rec(q) in k_1^D and in the k_sharp K_rec part of k_1^p inside l_D, l_J of every first-order constant C_1(W) (one word, Gamma,
  Gamma B, W_b, and the omega-scaled C_1^(Gamma,l)). Not in the products (K1M elsewhere), not in l(V_Gamma), l(V_2), not in the weights
  u_1 and the face-weight searches (those keep the old integrands: the weights are unchanged).
- G0T_SPLIT (switch 2, lem:tl5-hfr-rec (b), lem:tl5-hfr-fam, lem:tl5-hfr-low, eq:tl5-hfr-krec): at each point p a split parameter
  upsilon(p) from a grid ((0, inf) at N = 4, [1/7, 7] at N >= 6): kind 1 takes K_sharp^u, kinds 2 and 3 take k_Gamma^u (the code's
  omega grid with omega^u = k_Gamma^u/(7^(1/2) K_sharp^u), rounded up), z_1^u, z_2^u. One upsilon(p) for all three kinds and both m.
  N = 4: upsilon(p) minimises k_rec^r at p ('min'), or the same over the upsilon with k_Gamma^u <= k_sharp k_Gamma only ('cap');
  k_rec^(rho,r) and k_rec^(0,r) are formed with that upsilon. N >= 6: upsilon(p) minimises max_B k_rec^r(B) at p (the parts with rho
  and eta_0 are kept, as the theorem keeps them).
- G0T_UFIX: upsilon fixed (1 with G0T_FACE=0 is the check against G0s). G0T_UMODE: 'min' or 'cap' (N = 4). G0T_UDV: grid step log7/UDV.
Diagnostics: per (mu, x) PATT[mu]['n18'][x]; with G0S_DG='t1,t2,x' the full set at that pair and x (PATT[mu]['dg18'])."""
B = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/'
# ---------------- the mid part: faceopt records the chosen (t1, t2) of every face ----------------
mid = open(B + 'g0p/levelL_mid.py').read()
def repm(old, new, count=1):
    global mid
    assert mid.count(old) == count, (mid.count(old), old[:100])
    mid = mid.replace(old, new)
repm("""    def faceopt(k, LG, ftype, extra=()):""", """    FACE_LAST = [None]                                                       # G0t: the (t1, t2) chosen per face by the last faceopt
    def faceopt(k, LG, ftype, extra=()):""")
repm("""lkf = np.zeros((nu, nv)); edge = 0""", """lkf = np.zeros((nu, nv)); edge = 0; TSEL = np.zeros((nu, nv, 2))""")
repm("""                j = int(np.argmin(lwb + lfb))""", """                j = int(np.argmin(lwb + lfb)); TSEL[a, b, 0] = t1[j]; TSEL[a, b, 1] = t2[j]""")
repm("""        return lW.ravel(), lF, lFx, lkf, edge""", """        FACE_LAST[0] = TSEL
        return lW.ravel(), lF, lFx, lkf, edge""")
open(B + 'g0t/levelT_mid.py', 'w').write(mid)

src = open(B + 'g0s/levelS_tail.py').read()
def rep(old, new, count=1):
    global src
    assert src.count(old) == count, (src.count(old), old[:100])
    src = src.replace(old, new)

# ---- switches ----
rep("""    S_DG = tuple(float(v_) for v_ in _dg.split(',')) if _dg else None   # (t1, t2, x): the full round-17 diagnostic at that pair and level""",
    """    S_DG = tuple(float(v_) for v_ in _dg.split(',')) if _dg else None   # (t1, t2, x): the full round-17 diagnostic at that pair and level
    T_FACE = LON and os.environ.get('G0T_FACE', '1') == '1'          # G0t switch 1: K_rec^r at the face points (lem:tl5-hfr-face)
    T_SPLIT = LON and os.environ.get('G0T_SPLIT', '1') == '1'        # G0t switch 2: the split at p (lem:tl5-hfr-fam, -low, eq:tl5-hfr-krec)
    T_UFIX = float(os.environ['G0T_UFIX']) if os.environ.get('G0T_UFIX') else None
    T_UMODE = os.environ.get('G0T_UMODE', 'min')
    T_UDV = int(os.environ.get('G0T_UDV', '24'))
    assert not (T_SPLIT and S_K1W)""")

# ---- K_rec^r at every point (lem:tl5-hfr-rec (a)), h = HMAX ----
rep("""        KSK = KS * Krec; DZf = SQ(7) * (3 * DZ1 + 2 * DZ2)""",
    """        KSK = KS * Krec; DZf = SQ(7) * (3 * DZ1 + 2 * DZ2)
        KT2R = (1 + HMAX / SQ(2)) / (1 - HMAX) ** 2                                     # k_tr^2
        aT8 = (KS ** 2 - 3 * KT2R) / nX ** 2; bR8 = (KS ** 2 - KT2R) / q['lamM']
        KRR = np.sqrt((aT8 + bR8) / 2 + np.sqrt((aT8 - bR8) ** 2 / 4 + 3 * KT2R ** 2 / (nX ** 2 * q['lamM'])))    # K_rec^r (closed form)
        if T_FACE or T_SPLIT:
            assert ZON and np.all(KRR <= KSK * (1 + 1e-12)), 'K_rec^r > k_sharp K_rec'
        row.setdefault('krr', {})['%d' % N] = dict(med=float(np.median(KRR / KSK)), min=float((KRR / KSK).min()), max=float((KRR / KSK).max()),
                                                   T_frac=float((1 / nX >= 1 / np.sqrt(q['lamM'])).mean()), HMAX=HMAX, KS=KS, KT2=KT2R)""")

# ---- l_D, l_J with K_rec^r at the face points (switch 1) ----
rep("""        def lDJ(mu, x, n, s2=1.0, s3=1.0):
            kp = K1M[mu][N - 1]
            lD = KSK * (1 + s2 * SQ(43 * n) * x / (1 - x))
            lJ = math.sqrt(mu) * (KSK * DZP + RS) + s3 * FA * SQ(43 * n / 2) * ALM[mu] + s2 * SQ(43 * n) * x * (kp - KSK + 2) / (1 - x)
            return lD, lJ""",
    """        def lDJ(mu, x, n, s2=1.0, s3=1.0, rf=False):
            kp = K1M[mu][N - 1]
            K_ = KSK
            if rf:                                                            # G0t: k_1^(D,r) = K_rec^r, k_1^r = K_rec^r (1 + mu^1/2 z') + the rest
                K_ = KRR; kp = kp - KSK * (1 + math.sqrt(mu) * DZP) + KRR * (1 + math.sqrt(mu) * DZP)
            lD = K_ * (1 + s2 * SQ(43 * n) * x / (1 - x))
            lJ = math.sqrt(mu) * (K_ * DZP + RS) + s3 * FA * SQ(43 * n / 2) * ALM[mu] + s2 * SQ(43 * n) * x * (kp - K_ + 2) / (1 - x)
            return lD, lJ""")
rep("""        def gUDJ(mu, x, n, s2=1.0, s3=1.0):
            wp = wpr(mu); lD, lJ = lDJ(mu, x, n, s2, s3); m1 = 1.0 if MU1 else math.sqrt(mu)""",
    """        def gUDJ(mu, x, n, s2=1.0, s3=1.0, rf=False):
            wp = wpr(mu); lD, lJ = lDJ(mu, x, n, s2, s3, rf); m1 = 1.0 if MU1 else math.sqrt(mu)""")
rep("""                        for kind, g_ in zip('UDJ', gUDJ(mu, x, n)):""",
    """                        for kind, g_ in zip('UDJ', gUDJ(mu, x, n, rf=T_FACE)):""")
rep("""                tags_ = [(XD, (k_, s_)) for k_ in ('s2', 's3') for s_ in (0.99, 0.5)] + ([(x, ('w', w_)) for x in XL for w_ in OMG] if (K16 if N == 4 else N17) else [])
                for x, tg_ in tags_:
                    s2_ = tg_[1] if tg_[0] in ('s2', 'w') else 1.0; s3_ = tg_[1] if tg_[0] in ('s3', 'w') else 1.0
                    for kind, g_ in zip('UDJ', gUDJ(mu, x, 7, s2_, s3_)):""",
    """                tags_ = [(XD, (k_, s_)) for k_ in ('s2', 's3') for s_ in (0.99, 0.5)] + ([(x, ('w', w_)) for x in XL for w_ in OMG] if (K16 if N == 4 else N17) else [])
                if S_DG is not None and T_SPLIT:                               # G0t: the kinds at the dg level x, at every grid omega (and 1)
                    tags_ += [(XGD, (k_, w_)) for k_ in ('e2', 'e3') for w_ in OMG + [1.0]]
                for x, tg_ in tags_:
                    s2_ = tg_[1] if tg_[0] in ('s2', 'w') else 1.0; s3_ = tg_[1] if tg_[0] in ('s3', 'w') else 1.0
                    if tg_[0] == 'e2': s2_, s3_ = 0.99 * tg_[1], tg_[1]
                    if tg_[0] == 'e3': s2_, s3_ = tg_[1], 0.99 * tg_[1]
                    for kind, g_ in zip('UDJ', gUDJ(mu, x, 7, s2_, s3_, rf=T_FACE)):""")
rep("""        K16 = os.environ.get('G0R_K16', '0') == '1'""",
    """        K16 = os.environ.get('G0R_K16', '0') == '1'
        XGD = min(XL, key=lambda x_: abs(x_ - S_DG[2])) if S_DG is not None else None""")

# ---- u_1 re-formed from the brackets with index r (a variant; the text keeps the weights; default off) ----
rep("""                wp = wpr(mu); lD, lJ = lDJ(mu, x, UFAM); X_ = (math.sqrt(mu) + np.sqrt(wp)) ** 2""",
    """                wp = wpr(mu); lD, lJ = lDJ(mu, x, UFAM, rf=(T_FACE and T_U1R)); X_ = (math.sqrt(mu) + np.sqrt(wp)) ** 2""")
rep("""    T_UDV = int(os.environ.get('G0T_UDV', '24'))""", """    T_UDV = int(os.environ.get('G0T_UDV', '24'))
    T_U1R = os.environ.get('G0T_U1R', '0') == '1'                    # variant: u_1 := (Y/X)^(1/2) of the bracket with index r""")
# ---- the chosen (t1, t2) of the three weight sets (for the face diagnostics) ----
rep("""        lW_C1, lF_C1, lFx_C1, lkf_C1, ed3 = faceopt(6, RSr(np.log(g1f(L2, k1))), 'past', ex1)""",
    """        lW_C1, lF_C1, lFx_C1, lkf_C1, ed3 = faceopt(6, RSr(np.log(g1f(L2, k1))), 'past', ex1)
        TSW = {0: FACE_LAST[0]}; TS2 = {}""")
rep("""            ALT = (lWb, lFxb)""", """            ALT = (lWb, lFxb); TSW[1] = FACE_LAST[0]""")
rep("""                ALTM[mu_] = (lWm, {i_: lFxm[j_] for j_, i_ in enumerate(idx_)})""",
    """                ALTM[mu_] = (lWm, {i_: lFxm[j_] for j_, i_ in enumerate(idx_)}); TS2[mu_] = FACE_LAST[0]""")

# ---- the per-face weight choice and the per-point kind (U or D + J) at the dg level ----
SELCODE = """
                if S_DG is not None and XGD is not None and abs(x_ - XGD) < 1e-12:      # G0t: which weight set and kind give C_1 here
                    try:
                        pmz_ = (lambda i_: np.sqrt(CSH3 * np.exp(ALTM[mu_][0] + rep(ALTM[mu_][1][i_]))).reshape(sh)) if mu_ in ALTM else None
                        cU_ = [parr(iU, None), parr(iU, ALT) if ALT is not None else None, pmz_(iU) if pmz_ else None]
                        cDJ_ = [parr(iD, None) + parr(iJ, None), (parr(iD, ALT) + parr(iJ, ALT)) if ALT is not None else None, (pmz_(iD) + pmz_(iJ)) if pmz_ else None]
                        def selseq_(c_):
                            cur_ = c_[0]; sel_ = np.zeros(sh[:2], int)
                            for k_ in (1, 2):
                                if c_[k_] is None: continue
                                m_ = cur_.max(axis=2) <= c_[k_].max(axis=2); cur_ = np.where(m_[:, :, None], cur_, c_[k_]); sel_ = np.where(m_, sel_, k_)
                            return sel_, cur_
                        sU_, UU_ = selseq_(cU_); sDJ_, DD_ = selseq_(cDJ_)
                        SEL8[(mu_, x_, KEY8)] = (sU_, sDJ_, ((DD_ < UU_) if SPLITC else np.zeros(sh, bool)).ravel(), (iU, iD, iJ))
                    except Exception as e_:
                        SEL8['err'] = repr(e_)"""
rep("""                W_ = np.minimum(U_, DJ_) if SPLITC else U_
                C1W[(mu_, x_, n_)] = C1S * W_.ravel()""",
    """                W_ = np.minimum(U_, DJ_) if SPLITC else U_
                C1W[(mu_, x_, n_)] = C1S * W_.ravel()""" + SELCODE.replace('KEY8', 'n_'))
rep("""                C1W2[(mu_, x_, tg_)] = C1S * (np.minimum(U_, DJ_) if SPLITC else U_).ravel()""",
    """                C1W2[(mu_, x_, tg_)] = C1S * (np.minimum(U_, DJ_) if SPLITC else U_).ravel()""" + SELCODE.replace('KEY8', 'tg_'))
rep("""        C1W, SPF, SPU = {}, {}, {}""", """        C1W, SPF, SPU = {}, {}, {}; SEL8 = {}""")

# ---- the split at p: the upsilon grid and the helpers (after the family constants are formed) ----
rep("""        ZATT = {}
        for mu in MUS:
            wp = wpr(mu); ell = ell_z(mu, XD, 43)""",
    """        NPT = int(np.prod(sh)); AR8 = np.arange(NPT); OMGA = sorted(OMG)
        bc8 = lambda a_: np.broadcast_to(a_, (NPT,))
        nXb, lMb, DZ2b, KSKb, KRRb = bc8(nX), bc8(q['lamM']), bc8(DZ2), bc8(KSK), bc8(KRR)
        kG1b = np.sqrt(1 / nXb ** 2 + 6 / lMb); OM1 = kG1b / (SQ(7) * bc8(Krec))
        if T_UFIX is not None:
            UGR = [T_UFIX]
        elif N == 4:
            UGR = [math.exp(k_ * math.log(7) / T_UDV) for k_ in range(-3 * T_UDV, 3 * T_UDV + 1)]       # 7^-3 ... 7^3, 1 included
        else:
            UGR = [math.exp(k_ * math.log(7) / T_UDV) for k_ in (range(-T_UDV, T_UDV + 1) if not T_UWIDE else range(-3 * T_UDV, 3 * T_UDV + 1))]   # [1/7, 7] (hypothetical: [7^-3, 7^3])
        UPRE = []
        if T_SPLIT and PON and FAM:
            for ups_ in UGR:
                kT2_ = KS ** 2 - 3 * (1 - ups_) * KT2R; kR2_ = KS ** 2 + (1 / ups_ - 1) * KT2R
                Ku_ = np.maximum(math.sqrt(kT2_) / nXb, np.sqrt(kR2_ / lMb)); kGu_ = np.sqrt(kT2_ / nXb ** 2 + 6 * kR2_ / lMb)
                omu_ = kGu_ / (SQ(7) * Ku_)
                UPRE.append(dict(u=ups_, K=Ku_, kG=kGu_, om=omu_, iw=np.searchsorted(OMGA, omu_ / (1 + 1e-12), side='left'),
                                 z1=3 * np.sqrt(kT2_ * ZT ** 2 / nXb ** 2 + 6 * kR2_ * DZ1 ** 2 / lMb), z2=2 * DZ2b * kGu_,
                                 cap=kGu_ <= KS * kG1b * (1 + 1e-12)))
            assert max(float(U_['om'].max()) for U_ in UPRE) <= 1 + 1e-9
        def usplit(mu, x, C1v, CSh_, CSf_, keep=False):
            # G0t: per point the best upsilon of the grid; N = 4: least k_rec^r ('min') or the same among the upsilon with
            # k_Gamma^u <= k_sharp k_Gamma ('cap'); N >= 6: least max(k_rec^r(empty), k_rec^r(B)), |B| >= 1
            ST_ = np.stack([bc8(C1W2[(mu, x, ('w', w_))]) for w_ in OMGA] + [bc8(C1W[(mu, x, 7)])])
            sq_ = math.sqrt(mu); C1b_, CShb_, CSfb_ = bc8(C1v), bc8(CSh_), bc8(CSf_)
            best_ = np.full(NPT, np.inf); ib_ = np.zeros(NPT, int); EH_ = np.zeros(NPT); EF_ = np.zeros(NPT); GG_ = np.zeros(NPT); ALL_ = []
            for k_, U_ in enumerate(UPRE):
                G_ = ST_[U_['iw'], AR8]
                eh_ = S_KS * (S_C1K * U_['K'] * G_ + U_['z1'] * sq_ * C1b_ + U_['z2'] * mu * CShb_) + mu * RS * CShb_
                if N == 4:
                    ef_ = eh_; obj_ = eh_ if T_UMODE == 'min' else np.where(U_['cap'], eh_, np.inf)
                else:
                    ef_ = S_KS * (S_C1K * U_['K'] * G_ + U_['z1'] * sq_ * C1b_ + U_['z2'] * mu * CSfb_) + mu * RS * CSfb_
                    obj_ = np.maximum(eh_, ef_)
                if keep: ALL_.append(np.where(np.isfinite(obj_), obj_, np.nan))
                m_ = obj_ < best_
                best_ = np.where(m_, obj_, best_); ib_ = np.where(m_, k_, ib_); EH_ = np.where(m_, eh_, EH_); EF_ = np.where(m_, ef_, EF_); GG_ = np.where(m_, G_, GG_)
            assert np.all(np.isfinite(best_))
            pk_ = lambda f_: np.stack([U_[f_] for U_ in UPRE])[ib_, AR8]
            out_ = dict(obj=best_, eh=EH_, ef=EF_, ib=ib_, G=GG_, K=pk_('K'), kG=pk_('kG'), om=pk_('om'), z1=pk_('z1'), z2=pk_('z2'),
                        ups=np.array(UGR)[ib_], C1v=C1b_, CSh=CShb_, CSf=CSfb_)
            if keep: out_['ALL'] = np.stack(ALL_)
            return out_
        def u18rec(mu, x, r18, entk, d):
            try:
                ek_ = bc8(entk); ob_ = r18['obj']; ip_ = int(np.argmax(ob_)); ipk_ = int(np.argmax(ek_)); ib_ = r18['ib']
                rec_ = dict(ent_over_k_sup=float(np.log10(ob_.max() / ek_.max())), ent_over_k_med=float(np.median(np.log10(ob_ / ek_))),
                            ent_over_k_max=float((ob_ / ek_).max()), ups_med=float(np.median(r18['ups'])), ups_at_sup=float(r18['ups'][ip_]),
                            ups_lo_frac=float((ib_ == 0).mean()), ups_hi_frac=float((ib_ == len(UGR) - 1).mean()), ups_one_frac=float((np.abs(r18['ups'] - 1) < 1e-12).mean()),
                            K_over_KS_at_sup=float(r18['K'][ip_] / KSKb[ip_]), kG_over_KSkG_at_sup=float(r18['kG'][ip_] / (KS * kG1b[ip_])),
                            om_at_sup=float(r18['om'][ip_]), om1_at_sup=float(OM1[ip_]), KRR_over_KS_at_sup=float(KRRb[ip_] / KSKb[ip_]),
                            T_leads_at_sup=bool(1 / nXb[ip_] >= 1 / math.sqrt(lMb[ip_])), Tinv_at_sup=float(1 / nXb[ip_]), lmh_at_sup=float(1 / math.sqrt(lMb[ip_])),
                            ent_over_k_at_ksup=float(ob_[ipk_] / ek_[ipk_]), cap_frac=float(np.mean(r18['kG'] <= KS * kG1b * (1 + 1e-12))))
                PATT.setdefault(mu, {}).setdefault('n18', {})['%g' % x] = rec_
                if S_DG is not None and XGD is not None and abs(x - XGD) < 1e-12:
                    d['n18'] = dict(r18, entk=ek_)
            except Exception as e_:
                PATT.setdefault(mu, {})['n18_err'] = repr(e_)
        def fdiag(mu_, x_, key_, ip_):
            # G0t: the face point where C_1(key) at the point ip_ is attained (its weight set and kind), K_rec^r/(k_sharp K_rec) there,
            # the share of the bracket carried by k_1 (k_1^D and the k_sharp K_rec part of k_1^p), the bracket term's share, the integrand's fall
            sel_ = SEL8.get((mu_, x_, key_))
            if sel_ is None: return None
            sU_, sDJ_, djm_, (iU_, iD_, iJ_) = sel_
            a_, b_, i_ = np.unravel_index(ip_, sh)
            n_, s2_, s3_ = (key_, 1.0, 1.0) if not isinstance(key_, tuple) else (7, key_[1], key_[1])
            kinds_ = [('D', iD_, int(sDJ_[a_, b_])), ('J', iJ_, int(sDJ_[a_, b_]))] if bool(djm_[ip_]) else [('U', iU_, int(sU_[a_, b_]))]
            wp_ = bc8(wpr(mu_)); uu_ = bc8(u1w(mu_, x_) if U1ON else 1.0); m1_ = 1.0 if MU1 else math.sqrt(mu_)
            lDo, lJo = [bc8(z_) for z_ in lDJ(mu_, x_, n_, s2_, s3_, False)]; lDn, lJn = [bc8(z_) for z_ in lDJ(mu_, x_, n_, s2_, s3_, True)]
            fac_ = 1 + s2_ * SQ(43 * n_) * x_ / (1 - x_); DZPb = bc8(DZP); A1 = bc8(uu_ + 18 * Ddg ** 2 / uu_); A2 = bc8(2 * dgam ** 2 / uu_)
            out_ = dict(kind=''.join(k_[0] for k_ in kinds_), p=[int(a_), int(b_), int(i_)])
            for kn_, ie_, st_ in kinds_:
                TS_ = TSW.get(st_) if st_ < 2 else TS2.get(mu_)
                lfx_ = {0: lambda j_: lFx_C1[j_][a_, b_], 1: lambda j_: ALT[1][j_][a_, b_], 2: lambda j_: ALTM[mu_][1][j_][a_, b_]}[st_]
                t1_, t2_ = TS_[a_, b_]
                lmx_, _ = mvals(np.array([t1_]), np.array([t2_]), a_)
                val_ = 3 * lmx_[0, :b_ + 1, :] + ex1[ie_].reshape(sh)[a_][:b_ + 1]
                bq_, iq_ = np.unravel_index(int(np.argmax(val_)), val_.shape); qf_ = int(np.ravel_multi_index((a_, bq_, iq_), sh))
                kc_o = KSKb[qf_] * (1 + 0 * fac_) ; kz_ = math.sqrt(mu_) * DZPb[qf_] * fac_
                if kn_ == 'U':
                    Bo = lDo[qf_] + lJo[qf_] + math.sqrt(2 * wp_[qf_]); Bn = lDn[qf_] + lJn[qf_] + math.sqrt(2 * wp_[qf_])
                    kco = lDo[qf_] + KSKb[qf_] * kz_; Tw = A1[qf_] * (m1_ + math.sqrt(wp_[qf_])) ** 2
                elif kn_ == 'D':
                    Bo = lDo[qf_]; Bn = lDn[qf_]; kco = lDo[qf_]; Tw = mu_ * A1[qf_]
                else:
                    Bo = lJo[qf_] + math.sqrt(2 * wp_[qf_]); Bn = lJn[qf_] + math.sqrt(2 * wp_[qf_]); kco = KSKb[qf_] * kz_; Tw = A1[qf_] * wp_[qf_]
                Tko = A2[qf_] * Bo ** 2; Tkn = A2[qf_] * Bn ** 2
                out_[kn_] = dict(set=st_, q=[int(a_), int(bq_), int(iq_)], same_point=bool(qf_ == ip_), val_check=float(val_.max() - lfx_(ie_)),
                                 KRR_over_KS=float(KRRb[qf_] / KSKb[qf_]), k1_share_of_bracket=float(kco / Bo), bracket_share_of_integrand=float(Tko / (Tw + Tko)),
                                 fall_root=float(0.5 * math.log10((Tw + Tkn) / (Tw + Tko))), T_leads=bool(1 / nXb[qf_] >= 1 / math.sqrt(lMb[qf_])),
                                 Tinv_over_lmh=float(math.log10(math.sqrt(lMb[qf_]) / nXb[qf_])))
            return out_
        ZATT = {}
        for mu in MUS:
            wp = wpr(mu); ell = ell_z(mu, XD, 43)""")

# ---- level 4: eq:tl5-hfr-krec ----
rep("""                        krec0 = KS * ((kG + z1k * math.sqrt(mu)) * C10m + z2k * mu * C00hm) + mu * RS * C00hm""",
    """                        krec0 = KS * ((kG + z1k * math.sqrt(mu)) * C10m + z2k * mu * C00hm) + mu * RS * C00hm
                        if T_SPLIT:                                                    # G0t: P-GRD18 at p, level 4 (eq:tl5-hfr-krec)
                            krec_k = krec; krecr_k = krecr; krec0_k = krec0            # round 16's (with the face constants in use)
                            r18 = usplit(mu, x, C1, CShm, CShm, keep=(S_DG is not None and XGD is not None and abs(x - XGD) < 1e-12))
                            krec = r18['obj']; kGs8, z1s8, z2s8 = r18['kG'], r18['z1'], r18['z2']
                            krecr = (kGs8 + z1s8 * math.sqrt(mu)) * C1rx_
                            krec0 = (kGs8 + z1s8 * math.sqrt(mu)) * C10m + z2s8 * mu * C00hm + mu * RS * C00hm
                            r18.update(krecr=bc8(krecr), krecr_k=bc8(krecr_k), krec0=bc8(krec0), krec0_k=bc8(krec0_k))
                            u18rec(mu, x, r18, krec_k, d)
                            try:
                                PATT[mu]['n18']['%g' % x].update(rho_over_k_sup=float(np.log10(bc8(krecr).max() / bc8(krecr_k).max())),
                                                                 zero_over_k_sup=float(np.log10(bc8(krec0).max() / bc8(krec0_k).max())),
                                                                 rho_over_k_max=float((bc8(krecr) / bc8(krecr_k)).max()))
                            except Exception as e_:
                                PATT[mu]['n18_err2'] = repr(e_)""")

# ---- levels N >= 6: eq:tl5-hfr-low ----
rep("""                                krn_h, krn_f = krn(CShm), krn(CSfm)                                 # B = empty (C_S^h), |B| >= 1 (C_S^f)""",
    """                                krn_h, krn_f = krn(CShm), krn(CSfm)                                 # B = empty (C_S^h), |B| >= 1 (C_S^f)
                                if T_SPLIT:                                                         # G0t: P-GRD18 at p, N >= 6 (eq:tl5-hfr-low)
                                    krnk_ = np.maximum(krn_h, krn_f)
                                    r18 = usplit(mu, x, C1e, CShm, CSfm, keep=(S_DG is not None and XGD is not None and abs(x - XGD) < 1e-12))
                                    krn_h, krn_f = r18['eh'], r18['ef']
                                    u18rec(mu, x, r18, krnk_, d)
                                    if 'n18' in d:
                                        d['n18'].update(cpl1=bc8(cpl(mP)), cpl2=bc8(cpl(N - 4)), Mn2k=bc8(krnk_ + cpl(N - 4)))""")

# ---- the full diagnostic at the dg pair and level ----
rep("""                if S_DG is not None and abs(t1 - S_DG[0]) < 1e-12 and abs(t2 - S_DG[1]) < 1e-12:
                    xg_ = min(XL, key=lambda x_: abs(x_ - S_DG[2]))""",
    """                if S_DG is not None and T_SPLIT and abs(t1 - S_DG[0]) < 1e-12 and abs(t2 - S_DG[1]) < 1e-12 and 'n18' in XC.get(XGD, {}):
                    try:                                                                 # G0t: the P-GRD18 diagnostic at (pair, x)
                        G8 = XC[XGD]['n18']; en8 = [bc8(a_) for a_ in XC[XGD]['ent']]
                        L8 = lambda a_: np.log(bc8(a_)).reshape(sh) + lef
                        U8 = lambda a_: int(np.ravel_multi_index(np.unravel_index(int(np.nanargmax(a_)), sh), sh))
                        ipop = U8(L8(np.maximum.reduce(en8))); ipent = U8(L8(en8[2])); ipk = U8(L8(np.maximum.reduce(en8[:2] + [G8['entk']]))) if N == 4 else None
                        out8 = dict(x=XGD, pair=[t1, t2], mu=mu, UGR=UGR, pts={})
                        def at8(ip_):
                            g_ = lambda k_: float(G8[k_][ip_])
                            iw1_ = int(np.searchsorted(OMGA, OM1[ip_] / (1 + 1e-12), side='left')); w1_ = OMGA[iw1_] if iw1_ < len(OMGA) else 1.0
                            iws_ = int(np.searchsorted(OMGA, g_('om') / (1 + 1e-12), side='left')); ws_ = OMGA[iws_] if iws_ < len(OMGA) else 1.0
                            Cw_ = lambda w_: float(bc8(C1W2[(mu, XGD, ('w', w_))] if w_ < 1 else C1W[(mu, XGD, 7)])[ip_])
                            kinds_ = {}
                            for nm_, w_ in (('old', w1_), ('new', ws_)):
                                try:
                                    e2_ = math.log(float(bc8(C1W2[(mu, XGD, ('e2', w_))])[ip_]) / Cw_(w_)) / math.log(0.99)
                                    e3_ = math.log(float(bc8(C1W2[(mu, XGD, ('e3', w_))])[ip_]) / Cw_(w_)) / math.log(0.99)
                                    kinds_[nm_] = dict(w=w_, share1=1 - e2_ - e3_, share2=e2_, share3=e3_)
                                except Exception as e_:
                                    kinds_[nm_] = repr(e_)
                            sq_ = math.sqrt(mu); hl_ = bool(G8['eh'][ip_] >= G8['ef'][ip_]); CSb_ = g_('CSh') if hl_ else g_('CSf')
                            parts_ = dict(C1u=S_KS * S_C1K * g_('K') * g_('G'), z1=S_KS * g_('z1') * sq_ * g_('C1v'), z2=S_KS * g_('z2') * mu * CSb_, RS=mu * float(bc8(RS)[ip_]) * CSb_)
                            if N >= 6: parts_['cpl'] = g_('cpl2')
                            tot_ = sum(parts_.values()); prof_ = None
                            if 'ALL' in G8:
                                col_ = G8['ALL'][:, ip_]; i1_ = UGR.index(1.0) if 1.0 in UGR else None
                                prof_ = {'%.4g' % u_: (float(math.log10(col_[k_] / col_[i1_])) if (i1_ is not None and np.isfinite(col_[k_])) else None) for k_, u_ in enumerate(UGR)}
                            r_ = dict(Tinv=float(1 / nXb[ip_]), lmh=float(1 / math.sqrt(lMb[ip_])), t=float(nXb[ip_] / math.sqrt(lMb[ip_])), T_leads=bool(1 / nXb[ip_] >= 1 / math.sqrt(lMb[ip_])),
                                      KRR_over_KS=float(KRRb[ip_] / KSKb[ip_]), ups=g_('ups'), K_over_KS=float(g_('K') / KSKb[ip_]), kG_over_KSkG=float(g_('kG') / (KS * kG1b[ip_])),
                                      om=g_('om'), om1=float(OM1[ip_]), wgrid=ws_, w1grid=w1_, C1u_over_kC1k=float(g_('K') * g_('G') / (KSKb[ip_] * Cw_(w1_))),
                                      G_over_Gold=float(g_('G') / Cw_(w1_)), obj_over_k=float(g_('obj') / G8['entk'][ip_]), h_leads=hl_, kinds=kinds_,
                                      parts_share={k_: v_ / tot_ for k_, v_ in parts_.items()}, profile=prof_,
                                      entries=[float(a_[ip_]) for a_ in en8], entk=float(G8['entk'][ip_]))
                            if N >= 6: r_['Mn2_over_Mn2k'] = float(math.log10(en8[2][ip_] / G8['Mn2k'][ip_]))
                            if N == 4: r_.update(krecr_over_k=float(G8['krecr'][ip_] / G8['krecr_k'][ip_]), krec0_over_k=float(G8['krec0'][ip_] / G8['krec0_k'][ip_]))
                            try:
                                r_['face_C1u'] = fdiag(mu, XGD, ('w', ws_) if ws_ < 1 else 7, ip_)
                                r_['face_C1'] = fdiag(mu, XGD, 1, ip_)
                            except Exception as e_:
                                r_['face_err'] = repr(e_)
                            return r_
                        out8['pts']['op'] = at8(ipop); out8['pts']['entsup'] = at8(ipent)
                        if ipk is not None: out8['pts']['op_k'] = at8(ipk)
                        out8['wsup'] = dict(new=[float(L8(a_).max() / math.log(10)) for a_ in en8], entk=float(L8(G8['entk']).max() / math.log(10)),
                                            lead=int(np.argmax([float(L8(a_).max()) for a_ in en8])))
                        fam8 = {}
                        for n_ in NW:                                                    # at the point holding the (unweighted) sup of each C_1(W)
                            try:
                                ipn_ = int(np.argmax(bc8(C1W[(mu, XGD, n_)])))
                                fam8['%d' % n_] = dict(C1_sup=float(np.log10(bc8(C1W[(mu, XGD, n_)]).max())), face=fdiag(mu, XGD, n_, ipn_),
                                                       at_op=fdiag(mu, XGD, n_, ipop))
                            except Exception as e_:
                                fam8['%d' % n_] = repr(e_)
                        out8['fam'] = fam8
                        PATT[mu]['dg18'] = out8
                    except Exception as e_:
                        import traceback
                        PATT[mu]['dg18_err'] = traceback.format_exc()
                if S_DG is not None and abs(t1 - S_DG[0]) < 1e-12 and abs(t2 - S_DG[1]) < 1e-12:
                    xg_ = min(XL, key=lambda x_: abs(x_ - S_DG[2]))""")
# per (mu, x): the sups of the one-word and family constants (to compare runs: the fall of C_1)
rep("""        NPT = int(np.prod(sh)); AR8 = np.arange(NPT); OMGA = sorted(OMG)""",
    """        NPT = int(np.prod(sh)); AR8 = np.arange(NPT); OMGA = sorted(OMG)
        row.setdefault('c1sup', {})['%d' % N] = {'%g|%g|%s' % (k_[0], k_[1], k_[2]): float(np.log10(np.max(v_))) for k_, v_ in C1W.items() if k_[1] in (XD, 0.1, 0.14, 0.17, 0.03, 0.06)}""")
rep("""os.environ.get('G0H_TAG', '')), 'w'), default=float)""",
    """os.environ.get('G0H_TAG', '')), 'w'), default=lambda o_: float(o_) if np.ndim(o_) == 0 else (np.asarray(o_).tolist() if np.size(o_) <= 64 else 'ARRAY%s' % (np.shape(o_),)))""")
rep("""            CP0v = np.maximum(G1X * CShm, CSfm); CP00v""",
    """            CP0v = T_CP0S * np.maximum(G1X * CShm, CSfm); CP00v""")
rep("""    T_UDV = int(os.environ.get('G0T_UDV', '24'))""", """    T_UDV = int(os.environ.get('G0T_UDV', '24'))
    T_CP0S = float(os.environ.get('G0T_CP0S', '1'))                  # hypothetical: C_P^0 scaled wherever it enters (its price)
    T_UWIDE = os.environ.get('G0T_UWIDE', '0') == '1'                # hypothetical: upsilon in [7^-3, 7^3] at N >= 6 (the price of the range [1/7, 7])""")
rep("""                if N == 4:
                    krec = KSK * SQ(7) * (KRC1 * C1k + z1 * math.sqrt(mu) * C1 + z2 * mu * CShm) + mu * RS * CShm""",
    """                if N == 4:
                    C1 = S_C1E * C1                                                  # G0t: the one-word C_1 scaled at level 4 as well (a price)
                    krec = KSK * SQ(7) * (KRC1 * C1k + z1 * math.sqrt(mu) * C1 + z2 * mu * CShm) + mu * RS * CShm""")
open(B + 'g0t/levelT_tail.py', 'w').write(src)
print('patched')
