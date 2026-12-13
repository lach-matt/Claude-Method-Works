"""G0u: P-GRD19 (sec:tl5-hfa, Section 57.34 of chapter 87, merged at 08e8d425; reader's fixed copy md5 2026865d) on top of G0t (P-GRD18).
Builds g0u/levelU_tail.py from g0t/levelT_tail.py; levelU.py = g0l/levelZ_head.py + g0t/levelT_mid.py + g0u/levelU_tail.py.
Every G0t switch is kept. New switches:
- G0U_A (route A, lem:tl5-hfa-face (a), (b): the transport through the product; default 1). First order: (u_1 + 18 u_1^-1 |D dg|^2) ->
  (u_1 + 6 |D dg|) and 2 u_1^-1 |dg|^2 -> u_1^-1 |dg|^2 in every C_1 integrand; zeroth order: u_0^sharp = u_0 + 8 u_0^-1 d^2 -> u_0 + 4d and
  2 u_0^-1 -> u_0^-1 in C_S^f, C_S^h (and C_S^l). G0U_A1 / G0U_A0 split it into its first- and zeroth-order parts (default G0U_A).
- G0U_B (route B, lem:tl5-hfa-face (c), lem:tl5-hfa-c1, lem:tl5-hfa-zero: the two parts of the densities; default 1). First order: one
  integrand per point, D_g with k_2', J_g with k_2^a = max(k_0, k_2'), in place of min(C_1^U, C_1^D + C_1^J); zeroth order: each word the
  larger of its two coefficients in both ways. G0U_B1 / G0U_B0 its parts.
- G0U_W1, G0U_W0: the weights u_1 and u_0. 'reb' (default): the code's own rule on the new brackets (u_1 := (Y'/X')^(1/2) of the bracket
  of the family UFAM, >= 1/2 with route A (C_(1,rho)^a's shortcut needs u_1 >= 1/2), >= 1 without; u_0 per point minimising
  max(g_f, cc g_h) on a log grid with G0t's u_0 and its half among the candidates). A number: that factor times G0t's weights (0.5: the
  containment weights). G0U_U1RF (default 1): the u_1 bracket formed with the face constants r (as the new integrand is).
- G0U_GEN=1: the general code path even when nothing changes (a check of the formulas).
- Hypothetical prices: G0U_SFS (S_F scaled in the closing), G0U_KAP1 / G0U_KAP0 (every first-order face constant -- the C_1 families and
  C_(1,rho) -- and C_S^f, C_S^h scaled: the per-leaf condition factor of the writer's open route (a)).
Diagnostics: row['u1n'], row['rf'][N][mu]['a_*'] (the falls of the zeroth-order constants against G0t's at the same run), and with
G0S_DG the arrays at the dg pair and x in dgU_s<seed>_<N>_<u*><tag>_<mu>.npz."""
B = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/'
src = open(B + 'g0t/levelT_tail.py').read()
def rep(old, new, count=1):
    global src
    assert src.count(old) == count, (src.count(old), old[:120])
    src = src.replace(old, new)

# ---- switches ----
rep("""    T_U1R = os.environ.get('G0T_U1R', '0') == '1'                    # variant: u_1 := (Y/X)^(1/2) of the bracket with index r""",
    """    T_U1R = os.environ.get('G0T_U1R', '0') == '1'                    # variant: u_1 := (Y/X)^(1/2) of the bracket with index r
    _ua = os.environ.get('G0U_A', '1'); _ub = os.environ.get('G0U_B', '1')
    U_A1 = LON and os.environ.get('G0U_A1', _ua) == '1'; U_A0 = LON and os.environ.get('G0U_A0', _ua) == '1'    # G0u route A: transport through the product
    U_B1 = LON and os.environ.get('G0U_B1', _ub) == '1'; U_B0 = LON and os.environ.get('G0U_B0', _ub) == '1'    # G0u route B: the two parts of the densities
    U_W1 = os.environ.get('G0U_W1', 'reb'); U_W0 = os.environ.get('G0U_W0', 'reb')
    U_W1F = None if U_W1 == 'reb' else float(U_W1); U_W0F = None if U_W0 == 'reb' else float(U_W0)
    U_U1RF = os.environ.get('G0U_U1RF', '1') == '1'
    U_GEN = os.environ.get('G0U_GEN', '0') == '1'
    U_SFS = float(os.environ.get('G0U_SFS', '1'))                    # hypothetical: S_F scaled in the closing (its price)
    U_KAP1 = float(os.environ.get('G0U_KAP1', '1')); U_KAP0 = float(os.environ.get('G0U_KAP0', '1'))   # hypothetical: the per-leaf condition factor
    U_EXACT = (not U_A1) and (not U_B1) and U_W1F == 1.0 and not U_GEN          # first order exactly G0t's code path
    U_EXACT0 = (not U_A0) and (not U_B0) and U_W0F == 1.0 and not U_GEN         # zeroth order exactly G0t's code path
    print('[G0u] A1 %s A0 %s B1 %s B0 %s W1 %s W0 %s U1RF %s GEN %s SFS %g KAP %g/%g exact %s/%s' % (U_A1, U_A0, U_B1, U_B0, U_W1, U_W0, U_U1RF, U_GEN, U_SFS,
          U_KAP1, U_KAP0, U_EXACT, U_EXACT0), flush=True)""")

# ---- the new first-order integrand and the weight u_1 ----
rep("""        NW = ([1, 7] if N == 4 else [1, 7, 49, 343]) if FAM else [1]""",
    """        k0u_ = 1 / (2 * O2 * zlb); kmu_ = np.maximum(k0u_, k2p_)                       # G0u: frak k_0, frak k_2^a = max(k_0, k_2') (lem:tl5-hfa-face (c))
        U1N = {}
        def u1n(mu, x):                                                  # G0u: the weight u_1 of the new constants
            if (mu, x) not in U1N:
                if U_W1F is not None:
                    U1N[(mu, x)] = U_W1F * (u1w(mu, x) if U1ON else 1.0)
                else:
                    wp = wpr(mu); lD, lJ = lDJ(mu, x, UFAM, rf=(T_FACE if U_U1RF else (T_FACE and T_U1R))); m1 = 1.0 if MU1 else math.sqrt(mu)
                    if U_B1:
                        X_ = (m1 * np.sqrt(k2p_) + np.sqrt(wp * kmu_)) ** 2; Y_ = dgam ** 2 * (lD * np.sqrt(k2p_) + (lJ + np.sqrt(2 * wp)) * np.sqrt(kmu_)) ** 2
                    else:
                        X_ = (m1 + np.sqrt(wp)) ** 2; Y_ = dgam ** 2 * (lD + lJ + np.sqrt(2 * wp)) ** 2
                    v_ = np.sqrt(Y_ / X_) if U_A1 else np.sqrt((18 * Ddg ** 2 * X_ + 2 * Y_) / X_)
                    U1N[(mu, x)] = np.maximum(0.5 if U_A1 else 1.0, U1S * v_)
            return U1N[(mu, x)]
        def gNEW(mu, x, n, s2=1.0, s3=1.0, rf=False):
            # G0u: the first-order integrand with index a (lem:tl5-hfa-c1, eq:tl5-hfa-c1): route B gives one integrand (returned alone),
            # otherwise (U, D, J) as before; route A changes the transport coefficients
            if U_EXACT:
                return gUDJ(mu, x, n, s2, s3, rf)
            wp = wpr(mu); lD, lJ = lDJ(mu, x, n, s2, s3, rf); m1 = 1.0 if MU1 else math.sqrt(mu)
            u = u1n(mu, x)
            cX = (u + 6 * Ddg) if U_A1 else (u + 18 * Ddg ** 2 / u); cY = (1 / u) if U_A1 else (2 / u)
            if U_B1:
                gQ = R ** -3 * (cX * (m1 * np.sqrt(k2p_) + np.sqrt(wp * kmu_)) ** 2 + cY * dgam ** 2 * (lD * np.sqrt(k2p_) + (lJ + np.sqrt(2 * wp)) * np.sqrt(kmu_)) ** 2)
                return gQ, None, None
            gU = R ** -3 * kk2 * (cX * (m1 + np.sqrt(wp)) ** 2 + cY * dgam ** 2 * (lD + lJ + np.sqrt(2 * wp)) ** 2)
            gD = R ** -3 * k2p_ * (mu * cX + cY * dgam ** 2 * lD ** 2)
            gJ = R ** -3 * kk2 * (cX * wp + cY * dgam ** 2 * (lJ + np.sqrt(2 * wp)) ** 2)
            return gU, gD, gJ
        NW = ([1, 7] if N == 4 else [1, 7, 49, 343]) if FAM else [1]""")
rep("""                        for kind, g_ in zip('UDJ', gUDJ(mu, x, n, rf=T_FACE)):
                            PIDX[(mu, x, n, kind)] = len(ex1); ex1.append(RSr(np.log(g_)))""",
    """                        for kind, g_ in zip('UDJ', gNEW(mu, x, n, rf=T_FACE)):
                            if g_ is None:                                            # G0u: one integrand; D + J = 2 U, so min(U, D + J) = U
                                PIDX[(mu, x, n, kind)] = PIDX[(mu, x, n, 'U')]; continue
                            PIDX[(mu, x, n, kind)] = len(ex1); ex1.append(RSr(np.log(g_)))
            if not U_EXACT:
                row.setdefault('u1n', {})['%d' % N] = {'%g' % mu_: dict(med=float(np.median(u1n(mu_, XD))), min=float(np.min(u1n(mu_, XD))), max=float(np.max(u1n(mu_, XD))),
                                                                        ratio_med=float(np.median(u1n(mu_, XD) / u1w(mu_, XD))), floor_frac=float(np.mean(u1n(mu_, XD) <= 0.5 + 1e-12)))
                                                      for mu_ in MUS}""")
rep("""                    for kind, g_ in zip('UDJ', gUDJ(mu, x, 7, s2_, s3_, rf=T_FACE)):
                        PIDX2[(mu, x, tg_, kind)] = len(ex1); ex1.append(RSr(np.log(g_)))""",
    """                    for kind, g_ in zip('UDJ', gNEW(mu, x, 7, s2_, s3_, rf=T_FACE)):
                        if g_ is None:
                            PIDX2[(mu, x, tg_, kind)] = PIDX2[(mu, x, tg_, 'U')]; continue
                        PIDX2[(mu, x, tg_, kind)] = len(ex1); ex1.append(RSr(np.log(g_)))""")
rep("""                idx_ = [PIDX[k_] for k_ in PIDX if k_[0] == mu_] + [PIDX2[k_] for k_ in PIDX2 if k_[0] == mu_]""",
    """                idx_ = sorted(set([PIDX[k_] for k_ in PIDX if k_[0] == mu_] + [PIDX2[k_] for k_ in PIDX2 if k_[0] == mu_]))""")
rep("""                C1W[(mu_, x_, n_)] = C1S * W_.ravel()""", """                C1W[(mu_, x_, n_)] = C1S * U_KAP1 * W_.ravel()""")
rep("""                C1W2[(mu_, x_, tg_)] = C1S * (np.minimum(U_, DJ_) if SPLITC else U_).ravel()""",
    """                C1W2[(mu_, x_, tg_)] = C1S * U_KAP1 * (np.minimum(U_, DJ_) if SPLITC else U_).ravel()""")
rep("""        CSx, C00x, C1rx = CS_E, C00_E, C1r_E * float(os.environ.get('G0K_C1RS', '1'))""",
    """        CSx, C00x, C1rx = CS_E, C00_E, C1r_E * float(os.environ.get('G0K_C1RS', '1')) * U_KAP1""")
# the face diagnostic uses the old integrand's formulas: off when the first order changes
rep("""        def fdiag(mu_, x_, key_, ip_):""", """        def fdiag(mu_, x_, key_, ip_):
            if not U_EXACT: return None""")

# ---- the zeroth order: the brackets with index a (lem:tl5-hfa-zero, eq:tl5-hfa-cs) ----
rep("""                RFB = None""", """                RFB = None; RFLN = []; RFIN = {}""")
rep("""                    m6b = zfr ** 2 * kk2; D2z = Ddg ** 2""",
    """                    m6b = zfr ** 2 * kk2; D2z = Ddg ** 2
                    assert U_EXACT0 or (RF_ZERO and RF_H)
                    def rfn_u(uold_, mu_, t_, cc_):
                        # G0u: the brackets of C_S^(f,a) and C_S^(h,a) (without R^-3) at one u_0 per point: 'reb' minimises max(g_f, cc g_h)
                        mz_ = mu_ * zfr ** 2; d_ = Ddg
                        al_ = (lambda u_: u_ + 4 * d_) if U_A0 else (lambda u_: u_ + 8 * D2z / u_)
                        be_ = (lambda u_: 1 / u_) if U_A0 else (lambda u_: 2 / u_)
                        if U_B0:
                            FW_ = lambda u_: np.maximum(al_(u_) * XS_, be_(u_) * kk1)
                            W2f_ = lambda u_: np.maximum(be_(u_) * kk1 + 6 * mz_ * k2p_ * al_(u_), 7 * mz_ * kmu_ * al_(u_))
                            W2h_ = lambda u_: np.maximum(be_(u_) * kk1 + 6 * mz_ * k2p_ * al_(u_), 6 * mz_ * kmu_ * al_(u_) + t_ * FW_(u_))
                        else:
                            FW_ = lambda u_: al_(u_) * XS_ + be_(u_) * kk1
                            W2f_ = lambda u_: np.maximum(be_(u_) * kk1 + 6 * mz_ * kk2 * al_(u_), 7 * mz_ * kk2 * al_(u_))
                            W2h_ = lambda u_: np.maximum(be_(u_) * kk1 + 6 * mz_ * kk2 * al_(u_), 6 * mz_ * kk2 * al_(u_) + t_ * FW_(u_))
                        gf_ = lambda u_: np.minimum(FW_(u_), W2f_(u_)); gh_ = lambda u_: np.minimum(FW_(u_), W2h_(u_))
                        if U_W0F is not None:
                            u_ = U_W0F * uold_
                            return u_, gf_(u_), gh_(u_), FW_(u_)
                        obj_ = lambda u_: np.maximum(gf_(u_), cc_ * gh_(u_))
                        c1_ = (-2 * d_ + np.sqrt(4 * D2z + kk1 / XS_)) if (U_A0 and U_B0) else np.sqrt((kk1 if U_A0 else 2 * kk1 + 8 * D2z * XS_) / XS_)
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
                        return u_, gf_(u_), gh_(u_), FW_(u_)""")
rep("""                            RFI[(mu_, t_, 'h')] = len(RFL); RFL.append(RSr(np.log(R ** -3 * gh_)))""",
    """                            RFI[(mu_, t_, 'h')] = len(RFL); RFL.append(RSr(np.log(R ** -3 * gh_)))
                            if not U_EXACT0:                                          # G0u: the brackets with index a, at their own u_0
                                un_, gfn_, ghn_, fwn_ = rfn_u(u_, mu_, t_, (G1X * rho_) ** 2)
                                RFIN[(mu_, t_, 'f')] = len(RFLN); RFLN.append(RSr(np.log(R ** -3 * gfn_)))
                                RFIN[(mu_, t_, 'h')] = len(RFLN); RFLN.append(RSr(np.log(R ** -3 * ghn_)))
                                RFB[(mu_, t_)].update(un=un_, uratio_med=float(np.median(un_ / u_)),
                                                      fw_fall=[float(np.quantile(0.5 * np.log10(fwn_ / W1old(u_, XS_, D2z, kk1)), p_)) for p_ in (0.0, 0.1, 0.5, 0.9, 1.0)])""")
rep("""                lWa_, _, lFa_, _, _ = faceopt(4, RSr(np.log(gSo)), 'past', [RSr(np.log(gSl))] + (RFL if RFB is not None else []))
                lWn_, lFn_, lFnx_, _, _ = faceopt(4, RSr(np.log(gSl)), 'past', (RFL if RFB is not None else []))""",
    """                if U_EXACT0 or RFB is None:
                    RFLN, RFIN, RFOFF = RFL if RFB is not None else [], RFI if RFB is not None else {}, 0
                else:
                    RFOFF = len(RFL)
                lWa_, _, lFa_, _, _ = faceopt(4, RSr(np.log(gSo)), 'past', [RSr(np.log(gSl))] + ((RFL + ([] if U_EXACT0 else RFLN)) if RFB is not None else []))
                lWn_, lFn_, lFnx_, _, _ = faceopt(4, RSr(np.log(gSl)), 'past', ((RFL + ([] if U_EXACT0 else RFLN)) if RFB is not None else []))""")
rep("""                    lWr_, _, lFxr_, _, _ = faceopt(4, RFL[RFI[(mu_, tr_, 'f')]], 'past', [RFL[RFI[k_]] for k_ in keys_])
                    best_ = None
                    for t_ in tl_:
                        out_ = {}
                        for k_ in 'fh':
                            i_ = RFI[(mu_, t_, k_)]; j_ = keys_.index((mu_, t_, k_))
                            out_[k_] = bestface([cnd(lWa_, lFa_[1 + i_]), cnd(lWn_, lFnx_[i_]), cnd(lWr_, lFxr_[j_])])
                        rho_ = RFB[(mu_, t_)]['rho']
                        CSf_ = out_['f'][0] if RF_ZERO else CSx.copy()
                        CSh_ = rho_ * out_['h'][0] if RF_H else CSx.copy()
                        sup_ = float(np.maximum(G1X * CSh_, CSf_).max())
                        key_ = (round(math.log10(sup_), 4), math.log10(CSh_.max()))
                        if best_ is None or key_ < best_[0]:
                            best_ = (key_, t_, CSf_, CSh_, rho_, out_['f'][1], out_['h'][1])
                    _, t_, CSf_, CSh_, rho_, wf_, wh_ = best_""",
    """                    lWr_, _, lFxr_, _, _ = faceopt(4, RFL[RFI[(mu_, tr_, 'f')]], 'past', [RFL[RFI[k_]] for k_ in keys_] + ([] if U_EXACT0 else [RFLN[RFIN[k_]] for k_ in keys_]))
                    best_ = None; bestO_ = None; RO3 = 0 if U_EXACT0 else len(keys_)
                    for t_ in tl_:
                        out_ = {}; outO_ = {}
                        for k_ in 'fh':
                            i_ = RFIN[(mu_, t_, k_)] + RFOFF; j_ = keys_.index((mu_, t_, k_)) + RO3
                            out_[k_] = bestface([cnd(lWa_, lFa_[1 + i_]), cnd(lWn_, lFnx_[i_]), cnd(lWr_, lFxr_[j_])])
                            if not U_EXACT0:                                          # G0u: G0t's constants in the same run (for the falls)
                                i0_ = RFI[(mu_, t_, k_)]; j0_ = keys_.index((mu_, t_, k_))
                                outO_[k_] = bestface([cnd(lWa_, lFa_[1 + i0_]), cnd(lWn_, lFnx_[i0_]), cnd(lWr_, lFxr_[j0_])])
                        rho_ = RFB[(mu_, t_)]['rho']
                        CSf_ = out_['f'][0] if RF_ZERO else CSx.copy()
                        CSh_ = rho_ * out_['h'][0] if RF_H else CSx.copy()
                        sup_ = float(np.maximum(G1X * CSh_, CSf_).max())
                        key_ = (round(math.log10(sup_), 4), math.log10(CSh_.max()))
                        if best_ is None or key_ < best_[0]:
                            best_ = (key_, t_, CSf_, CSh_, rho_, out_['f'][1], out_['h'][1])
                        if outO_:
                            CSfO_ = outO_['f'][0]; CShO_ = rho_ * outO_['h'][0]
                            keyO_ = (round(math.log10(float(np.maximum(G1X * CShO_, CSfO_).max())), 4), math.log10(CShO_.max()))
                            if bestO_ is None or keyO_ < bestO_[0]:
                                bestO_ = (keyO_, t_, CSfO_, CShO_)
                    _, t_, CSf_, CSh_, rho_, wf_, wh_ = best_""")
rep("""                        RFS[mu_]['info']['pt_err'] = repr(e_)""",
    """                        RFS[mu_]['info']['pt_err'] = repr(e_)
                    if bestO_ is not None:                                            # G0u: C_S^(f,a), C_S^(h,a), C_P^(0,a) against G0t's
                        try:
                            _, tO_, CSfO_, CShO_ = bestO_; cpn_ = np.maximum(G1X * CSh_, CSf_); cpo_ = np.maximum(G1X * CShO_, CSfO_)
                            qq2_ = lambda a_: [float(np.quantile(a_, p_)) for p_ in (0.0, 0.1, 0.5, 0.9, 1.0)]
                            RFS[mu_]['info'].update(a_tO=tO_, a_CSf_sup=float(np.log10(CSf_.max() / CSfO_.max())), a_CSh_sup=float(np.log10(CSh_.max() / CShO_.max())),
                                                    a_CP0_sup=float(np.log10(cpn_.max() / cpo_.max())), a_CSf_pt=qq2_(np.log10(CSf_ / CSfO_)), a_CSh_pt=qq2_(np.log10(CSh_ / CShO_)),
                                                    a_CP0_pt=qq2_(np.log10(cpn_ / cpo_)), a_hlead_frac=float((G1X * CSh_ >= CSf_).mean()), a_hlead_frac_old=float((G1X * CShO_ >= CSfO_).mean()),
                                                    a_u0n_med=float(np.median(RFB[(mu_, t_)]['un'])), a_uratio_med=RFB[(mu_, t_)]['uratio_med'], a_fw_fall=RFB[(mu_, t_)]['fw_fall'],
                                                    a_CP0_at_oldsup=float(np.log10(cpn_[int(np.argmax(cpo_))] / cpo_.max())))
                        except Exception as e_:
                            RFS[mu_]['info']['a_err'] = repr(e_)""")
rep("""                    v_['CSf'] = v_['CSf'] * CSS_; v_['CSh'] = v_['CSh'] * CSS_""",
    """                    v_['CSf'] = v_['CSf'] * CSS_ * U_KAP0; v_['CSh'] = v_['CSh'] * CSS_ * U_KAP0""")

# ---- the dg diagnostic: the values at the point, and the arrays ----
rep("""                            return r_
                        out8['pts']['op'] = at8(ipop); out8['pts']['entsup'] = at8(ipent)""",
    """                            r_.update(ip=int(ip_), c1n={'%d' % n_: float(bc8(C1W[(mu, XGD, n_)])[ip_]) for n_ in NW}, cp0=float(bc8(CP0v)[ip_]),
                                      CSh_at=g_('CSh'), CSf_at=g_('CSf'), G_at=g_('G'), K_at=g_('K'), C1u_at=g_('K') * g_('G'))
                            return r_
                        out8['pts']['op'] = at8(ipop); out8['pts']['entsup'] = at8(ipent)""")
rep("""                        PATT[mu]['dg18'] = out8""",
    """                        PATT[mu]['dg18'] = out8
                        try:                                                             # G0u: the arrays at the dg pair and x
                            arr_ = dict(lef=np.broadcast_to(lef, sh).ravel(), fxl=np.array([math.log(1 / (1 - XGD)) - N / 2 * math.log(mu)]), x=np.array([XGD]), mu=np.array([mu]),
                                        pair=np.array([t1, t2]), CP0=bc8(CP0v), entk=bc8(G8['entk']), ip=np.array([ipop, ipent]))
                            for k_, a_ in enumerate(en8): arr_['ent%d' % k_] = a_
                            for n_ in NW: arr_['C1_%d' % n_] = bc8(C1W[(mu, XGD, n_)])
                            for k_ in ('G', 'K', 'ups', 'obj', 'eh', 'ef', 'CSh', 'CSf', 'C1v', 'z1', 'z2', 'om', 'kG'): arr_[k_] = bc8(G8[k_])
                            np.savez_compressed('dgU_s%d_%d_%.2f%s_%g.npz' % (SEED, N, ust, os.environ.get('G0H_TAG', ''), mu), **arr_)
                        except Exception as e_:
                            PATT[mu]['dgU_err'] = repr(e_)""")

# ---- S_F scaled in the closing (a price) ----
rep("""                        lSF = lSF0 + math.log(qm_); lSMq = (lSM0 + math.log(qm_) if SMQ else lSM0) if lSM0 is not None else None""",
    """                        lSF = lSF0 + math.log(qm_) + math.log(U_SFS); lSMq = (lSM0 + math.log(qm_) if SMQ else lSM0) if lSM0 is not None else None""")
open(B + 'g0u/levelU_tail.py', 'w').write(src)
print('patched')
