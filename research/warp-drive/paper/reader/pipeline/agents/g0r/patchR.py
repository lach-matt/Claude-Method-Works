"""G0r: P-GRD15 (sec:tl5-hff, becf0eb0; proofs/P-GRD15.md md5 21ef7990) on top of the G0q tail (thm:tl5-hfc).
Builds g0r/levelR_tail.py from g0p/levelQ_tail.py.
- lem:tl5-hff-zero: C_S^f (|B| >= 1 and families) with the coefficient 1/(2 Om^2 z) replaced at each point, where smaller, by
  6 mu z^2 k2 (and the B' of a family carrying 7 mu z^2 k2); C_S^h for h with its own leaf weight y0^h = t mu^-2 (t from a grid,
  per mu the best), at the cost C_(E,0)(y^h)/C_(E,0)(y), y at s = 1; C_(0,0)^h = that cost times C_(0,0) (an upper bound: the
  factor T(y^h)/T(y) <= 1 is dropped). One u_0 for both (the text fixes one u_0): at each point the u_0 minimising
  max(C_S^f bracket, (g1 rho_h)^2 C_S^h bracket), on a refined log grid; u_0 = the old (Y/X)^(1/2) when either part is off.
  Face weights: per face the best of the two old searches and one new search per mu (for C_S^f), for each constant.
- def:tl5-hff-constants: C_P^0 = max(g1 C_S^h, C_S^f), C_(P,0)^0 = max(g1 C_(0,0)^h, C_(0,0)) in place of g1 C_S, g1 C_(0,0);
  C_S^h, C_(0,0)^h in k_rec^p, k_rec^(0,p); M_p with C_S^h at b = 0, C_S^f at b >= 1; max(C_(0,0)^h, C_(0,0)) in the eta_0
  parts of lem:tl5-hfp-low's step.
- lem:tl5-hff-rho, route (r), N >= 6, option (b): r_rho^f = rho S_0[mu^-1 (1-x)^-1 g_(rho,t) k2^z C_P^0] into the rho part of the
  r budget, eps's rho coefficient s_1^v -> mu^-1 C_(P,0)^0 eta_0 pointwise; both routes evaluated at every grid point, the
  better taken; route-specific records kept ('|-s', '|-r').
Switches: G0R_ZERO (C_S^f), G0R_H (y0^h), G0R_ROUTE (route (r)); hypothetical G0R_MPC1, G0R_MPCS (M_p's C_1 / C_S parts scaled)."""
B = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/'
src = open(B + 'g0p/levelQ_tail.py').read()
def rep(old, new, count=1):
    global src
    assert src.count(old) == count, (src.count(old), old[:100])
    src = src.replace(old, new)

# ---- switches ----
rep("""    KRC1 = float(os.environ.get('G0Q_KRC1', '1'))                  # hypothetical: the term k_sharp K_rec C_1^Gamma of k_rec^p scaled""",
    """    KRC1 = float(os.environ.get('G0Q_KRC1', '1'))                  # hypothetical: the term k_sharp K_rec C_1^Gamma of k_rec^p scaled
    RF_ZERO = LON and os.environ.get('G0R_ZERO', '1') == '1'       # lem:tl5-hff-zero: C_S^f through the shorter words
    RF_H = LON and os.environ.get('G0R_H', '1') == '1'             # lem:tl5-hff-zero: C_S^h with its own leaf weight y0^h (else y0^h = y0)
    RF_ROUTE = LON and os.environ.get('G0R_ROUTE', '1') == '1'     # lem:tl5-hff-rho: route (r) at N >= 6, option (b)
    RF_MPC1 = float(os.environ.get('G0R_MPC1', '1')); RF_MPCS = float(os.environ.get('G0R_MPCS', '1'))   # hypothetical: M_p's parts scaled
    TGH = [float(x_) for x_ in os.environ.get('G0R_TGH', '1,0.5,0.3,0.2,0.1,0.05,0.03,0.02,0.01,3e-3,1e-3,1e-4,1e-6,1e-8').split(',')]
    def rf_u(XS_, D2_, kk1_, m_, t_, cc_, mode):
        # G0r: the brackets of C_S^f and C_S^h (without R^-3) at one u_0 per point. mode 'mm': u_0 minimising
        # max(g_f, cc g_h) on a log grid, refined, with the old u_0 and the C_S^f optimum among the candidates;
        # 'u1': the old u_0 = (Y/X)^(1/2); 'f' / 'h': each bracket at its own optimum (diagnostic only)
        a1 = XS_; b1 = 8 * D2_ * XS_ + 2 * kk1_
        W1 = lambda u_: a1 * u_ + b1 / u_
        W2f = lambda u_: np.maximum(6 * m_ * u_ + (48 * m_ * D2_ + 2 * kk1_) / u_, 7 * m_ * u_ + 56 * m_ * D2_ / u_)
        W2h = lambda u_: np.maximum(6 * m_ * u_ + (48 * m_ * D2_ + 2 * kk1_) / u_, (6 * m_ + t_ * a1) * u_ + (48 * m_ * D2_ + t_ * b1) / u_)
        gf = (lambda u_: np.minimum(W1(u_), W2f(u_))) if RF_ZERO else W1
        gh = (lambda u_: np.minimum(W1(u_), W2h(u_))) if RF_H else W1
        u1 = np.sqrt(b1 / a1)
        if mode == 'u1':
            return u1, gf(u1), gh(u1)
        obj = {'mm': lambda u_: np.maximum(gf(u_), cc_ * gh(u_)), 'f': gf, 'h': gh}[mode]
        u2 = np.sqrt((48 * m_ * D2_ + 2 * kk1_) / (6 * m_))
        best = obj(u1); bl = np.log(u1)
        o_ = obj(u2); k_ = o_ < best; best = np.where(k_, o_, best); bl = np.where(k_, np.log(u2), bl)
        lo = np.log(np.minimum(u1, u2)) - 2.0; hi = np.log(np.maximum(u1, u2)) + 2.0; n_ = 121
        for i_ in range(n_):
            lu = lo + (hi - lo) * i_ / (n_ - 1); o_ = obj(np.exp(lu)); k_ = o_ < best; best = np.where(k_, o_, best); bl = np.where(k_, lu, bl)
        st = (hi - lo) / (n_ - 1); bl0 = bl.copy()
        for i_ in range(41):
            lu = bl0 + st * (i_ - 20) / 20; o_ = obj(np.exp(lu)); k_ = o_ < best; best = np.where(k_, o_, best); bl = np.where(k_, lu, bl)
        u_ = np.exp(bl)
        return u_, gf(u_), gh(u_)
    def bestface(cands):
        M_ = np.stack([np.asarray(c_).reshape(sh) for c_ in cands])
        k_ = np.argmin(M_.max(axis=3), axis=0)
        return np.take_along_axis(M_, k_[None, :, :, None], axis=0)[0].ravel(), np.bincount(k_.ravel(), minlength=len(cands)) / k_.size""")

# ---- C_S^f, C_S^h: brackets per (mu, t) before the old face searches, which also evaluate them ----
rep("""        CSx, C00x, C1rx = CS_E, C00_E, C1r_E * float(os.environ.get('G0K_C1RS', '1'))     # hypothetical scaling of C_(1,rho) (the delta split)""",
    """        CSx, C00x, C1rx = CS_E, C00_E, C1r_E * float(os.environ.get('G0K_C1RS', '1'))     # hypothetical scaling of C_(1,rho) (the delta split)
        RFS = None""")
rep("""                lWa_, _, lFa_, _, _ = faceopt(4, RSr(np.log(gSo)), 'past', [RSr(np.log(gSl))])
                lWn_, lFn_, _, _, _ = faceopt(4, RSr(np.log(gSl)), 'past')""",
    """                RFB = None
                if RF_ZERO or RF_H:                                           # G0r: lem:tl5-hff-zero
                    t0z = time.time(); RFB = {}; RFL = []; RFI = {}
                    m6b = zfr ** 2 * kk2; D2z = Ddg ** 2
                    rh0 = {mu_: ceq.C2(RK(2), mu_ ** -2, mu_ ** -1, 80000) for mu_ in MUS}
                    for mu_ in MUS:
                        _, gfs_, _ = rf_u(XS_, D2z, kk1, mu_ * m6b, 1.0, 1.0, 'f') if RF_ZERO else (None, None, None)
                        for t_ in (TGH if RF_H else [1.0]):
                            rho_ = math.sqrt(ceq.C2(RK(2), t_ * mu_ ** -2, mu_ ** -1, 80000) / rh0[mu_]) if RF_H else 1.0
                            mode_ = 'mm' if (RF_ZERO and RF_H) else 'u1'
                            u_, gf_, gh_ = rf_u(XS_, D2z, kk1, mu_ * m6b, t_, (G1X * rho_) ** 2, mode_)
                            dg_ = {}
                            if mode_ == 'mm':
                                _, _, ghs_ = rf_u(XS_, D2z, kk1, mu_ * m6b, t_, 1.0, 'h')
                                dg_ = dict(uf_cost_max=float(0.5 * np.log10((gf_ / gfs_).max())), uf_cost_med=float(0.5 * np.median(np.log10(gf_ / gfs_))),
                                           uh_cost_max=float(0.5 * np.log10((gh_ / ghs_).max())), uh_cost_med=float(0.5 * np.median(np.log10(gh_ / ghs_))))
                            RFB[(mu_, t_)] = dict(rho=rho_, u=u_, dg=dg_, w2_frac_f=float((gf_ < W1old(u_, XS_, D2z, kk1) * (1 - 1e-12)).mean()),
                                                  w2_frac_h=float((gh_ < W1old(u_, XS_, D2z, kk1) * (1 - 1e-12)).mean()))
                            RFI[(mu_, t_, 'f')] = len(RFL); RFL.append(RSr(np.log(R ** -3 * gf_)))
                            RFI[(mu_, t_, 'h')] = len(RFL); RFL.append(RSr(np.log(R ** -3 * gh_)))
                    print('[%s] u* %.2f N %d: G0r brackets %.0f s' % (TAG, ust, N, time.time() - t0z), flush=True)
                lWa_, _, lFa_, _, _ = faceopt(4, RSr(np.log(gSo)), 'past', [RSr(np.log(gSl))] + (RFL if RFB is not None else []))
                lWn_, lFn_, lFnx_, _, _ = faceopt(4, RSr(np.log(gSl)), 'past', (RFL if RFB is not None else []))""")
rep("""    def bestface(cands):""",
    """    def W1old(u_, XS_, D2_, kk1_):
        return XS_ * u_ + (8 * D2_ * XS_ + 2 * kk1_) / u_
    def bestface(cands):""")
rep("""            CSx = CSx * float(os.environ.get('G0P_CSS', '1'))                # hypothetical: C_S scaled (its lever, priced)""",
    """            if U0ON and RFB is not None:                                     # G0r: C_S^f, C_S^h per mu, the leaf weight of h per mu the best
                t0z = time.time(); RFS = {}
                cnd = lambda lW_, lF2d: np.sqrt(6 * CE[2] * np.exp(lW_ + rep(lF2d))) * FR[2]
                for mu_ in MUS:
                    tl_ = TGH if RF_H else [1.0]
                    tr_ = min(tl_, key=lambda t_: abs(math.log(t_) - math.log(1e-4)))
                    keys_ = [(mu_, t_, k_) for t_ in tl_ for k_ in 'fh']
                    lWr_, _, lFxr_, _, _ = faceopt(4, RFL[RFI[(mu_, tr_, 'f')]], 'past', [RFL[RFI[k_]] for k_ in keys_])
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
                    _, t_, CSf_, CSh_, rho_, wf_, wh_ = best_
                    RFS[mu_] = dict(CSf=CSf_, CSh=CSh_, C00h=rho_ * C00x, info=dict(
                        t=t_, rho=rho_, CSf_over_CSl=float(np.log10(CSf_.max() / CSx.max())), CSh_over_CSl=float(np.log10(CSh_.max() / CSx.max())),
                        CSf_over_CSl_med=float(np.median(np.log10(CSf_ / CSx))), CSh_over_CSl_med=float(np.median(np.log10(CSh_ / CSx))),
                        CP0_over_gCSl=float(np.log10(np.maximum(G1X * CSh_, CSf_).max() / (G1X * CSx).max())),
                        hlead_frac=float((G1X * CSh_ >= CSf_).mean()), wsel_f=[float(w_) for w_ in wf_], wsel_h=[float(w_) for w_ in wh_],
                        rho_all={'%g' % t2_: RFB[(mu_, t2_)]['rho'] for t2_ in tl_}, w2_frac_f=RFB[(mu_, t_)]['w2_frac_f'], w2_frac_h=RFB[(mu_, t_)]['w2_frac_h'],
                        u0_med=float(np.median(RFB[(mu_, t_)]['u'])), u0_old_med=float(np.median(U0W)), **RFB[(mu_, t_)]['dg']))
                    try:                                                             # pointwise: the fall of the integrand of C_S (half the bracket's), and log10 X/X'
                        qq_ = lambda a_: [float(np.quantile(a_, p_)) for p_ in (0.0, 0.1, 0.5, 0.9, 1.0)]
                        pf_ = 0.5 * (np.log(gSl) - RFL[RFI[(mu_, t_, 'f')]].ravel()) / math.log(10)
                        ph_ = 0.5 * (np.log(gSl) - RFL[RFI[(mu_, t_, 'h')]].ravel()) / math.log(10) - math.log10(rho_)
                        RFS[mu_]['info'].update(pt_fall_f=qq_(pf_), pt_fall_h=qq_(ph_), XoXp=qq_(np.log10(XS_ / (6 * mu_ * m6b))),
                                                YoYp=qq_(np.log10(YS_ / (48 * mu_ * m6b * D2z + 2 * kk1))))
                    except Exception as e_:
                        RFS[mu_]['info']['pt_err'] = repr(e_)
                row.setdefault('rf', {})['%d' % N] = {'%g' % m_: v_['info'] for m_, v_ in RFS.items()}
                print('[%s] u* %.2f N %d: G0r C_S^f, C_S^h %.0f s: %s' % (TAG, ust, N, time.time() - t0z, ' '.join(
                    'mu %g t %g rho %.3f f %+.2f h %+.2f;' % (m_, v_['info']['t'], v_['info']['rho'], v_['info']['CSf_over_CSl'], v_['info']['CSh_over_CSl']) for m_, v_ in RFS.items())), flush=True)
            CSS_ = float(os.environ.get('G0P_CSS', '1'))
            if RFS is not None:
                for v_ in RFS.values():
                    v_['CSf'] = v_['CSf'] * CSS_; v_['CSh'] = v_['CSh'] * CSS_
            CSx = CSx * float(os.environ.get('G0P_CSS', '1'))                # hypothetical: C_S scaled (its lever, priced)""")

# ---- per mu: C_P^0, C_(P,0)^0 ----
rep("""            k1m = K1M[mu]; k1mu = k1m[N - 1]; C10m = C10n_E[mu]""",
    """            k1m = K1M[mu]; k1mu = k1m[N - 1]; C10m = C10n_E[mu]
            if RFS is not None and mu in RFS:                                   # G0r: def:tl5-hff-constants
                CSfm, CShm, C00hm = RFS[mu]['CSf'], RFS[mu]['CSh'], RFS[mu]['C00h']
            else:
                CSfm, CShm, C00hm = CSx, CSx, C00x
            CP0v = np.maximum(G1X * CShm, CSfm); CP00v = np.maximum(G1X * C00hm, C00x); C00mx = np.maximum(C00hm, C00x)""")

# ---- level 4 ----
rep("""                    krec = KSK * SQ(7) * (KRC1 * C1k + z1 * math.sqrt(mu) * C1 + z2 * mu * CSx) + mu * RS * CSx""",
    """                    krec = KSK * SQ(7) * (KRC1 * C1k + z1 * math.sqrt(mu) * C1 + z2 * mu * CShm) + mu * RS * CShm""")
rep("""                    krec0 = KSK * SQ(7) * ((1 + z1 * math.sqrt(mu)) * C10m + z2 * mu * C00x) + mu * RS * C00x""",
    """                    krec0 = KSK * SQ(7) * ((1 + z1 * math.sqrt(mu)) * C10m + z2 * mu * C00hm) + mu * RS * C00hm""")
rep("""                        CPz = fx * np.maximum.reduce([2 * CS_E, C1z_, krec_z]); CPn = fx * np.maximum.reduce([G1X * CSx, C1, krec])
                        lead = np.argmax(np.array([G1X * CSx, C1, krec]), axis=0)""",
    """                        CPz = fx * np.maximum.reduce([2 * CS_E, C1z_, krec_z]); CPn = fx * np.maximum.reduce([CP0v, C1, krec])
                        lead = np.argmax(np.array(np.broadcast_arrays(CP0v, C1, krec)), axis=0)""")
rep("""                                        C1_over_2CS=float(np.log10(C1.max() / (G1X * CSx).max())), CP_over_2CS=float(np.log10(CPn.max() / (G1X * CSx).max())),
                                        split_frac_1=SPF.get((mu, XD, 1)), split_frac_7=SPF.get((mu, XD, 7)),""",
    """                                        C1_over_2CS=float(np.log10(C1.max() / CP0v.max())), CP_over_2CS=float(np.log10(CPn.max() / CP0v.max())),
                                        CP_over_gCSl=float(np.log10(CPn.max() / (G1X * CSx).max())), krec_over_gCSl=float(np.log10(krec.max() / (G1X * CSx).max())),
                                        split_frac_1=SPF.get((mu, XD, 1)), split_frac_7=SPF.get((mu, XD, 7)),""")
rep("""                                                      tC1=pick_(KSK * SQ(7) * KRC1 * C1k), tz1=pick_(KSK * SQ(7) * z1 * math.sqrt(mu) * C1), tz2=pick_(KSK * SQ(7) * z2 * mu * CSx),
                                                      tRS=pick_(mu * RS * CSx), C1k=pick_(C1k), C1=pick_(C1), gCS=pick_(G1X * CSx), krec=float(bsh_(krec)[ip_]),
                                                      gCS_sup=float((G1X * CSx).max()), C1_sup=float(C1.max())),""",
    """                                                      tC1=pick_(KSK * SQ(7) * KRC1 * C1k), tz1=pick_(KSK * SQ(7) * z1 * math.sqrt(mu) * C1), tz2=pick_(KSK * SQ(7) * z2 * mu * CShm),
                                                      tRS=pick_(mu * RS * CShm), C1k=pick_(C1k), C1=pick_(C1), gCS=pick_(CP0v), krec=float(bsh_(krec)[ip_]),
                                                      gCS_sup=float(CP0v.max()), C1_sup=float(C1.max())),""")
rep("""                    d['CP'] = fx * np.maximum.reduce([G1X * CSx, C1, krec]); d['CPr'] = fx * np.maximum(C1rx_, krecr + k2); d['CPr_ab'] = (fx, C1rx_, krecr)
                    d['CP0'] = fx * np.maximum.reduce([G1X * C00x, C10m, krec0]); d['CsW'] = d['CP']""",
    """                    d['CP'] = fx * np.maximum.reduce([CP0v, C1, krec]); d['CPr'] = fx * np.maximum(C1rx_, krecr + k2); d['CPr_ab'] = (fx, C1rx_, krecr)
                    d['CP0'] = fx * np.maximum.reduce([CP00v, C10m, krec0]); d['CsW'] = d['CP']""")
rep("""                        d['CSN'][th] = (fx * np.maximum(C1rx_, fn * C1rx_ + k2), fx * np.maximum.reduce([G1X * C00x, C10v, fn * np.maximum(C00x, C10v)]))""",
    """                        d['CSN'][th] = (fx * np.maximum(C1rx_, fn * C1rx_ + k2), fx * np.maximum.reduce([CP00v, C10v, fn * np.maximum(C00mx, C10v)]))""")

# ---- level 6 ----
rep("""                    d['CP'] = fx * np.maximum.reduce([G1X * CSx, C1, fct * np.maximum(CSx, C1)])""",
    """                    d['CP'] = fx * np.maximum.reduce([CP0v, C1, fct * np.maximum(CSx, C1)])""")
rep("""                    d['CP0'] = fx * np.maximum.reduce([G1X * C00x, C10m, fct * np.maximum(C00x, C10m)])
                    d['CsW'] = fx * np.maximum.reduce([G1X * CSx, C1, fN * np.maximum(CSx, C1)])""",
    """                    d['CP0'] = fx * np.maximum.reduce([CP00v, C10m, fct * np.maximum(C00mx, C10m)])
                    d['CsW'] = fx * np.maximum.reduce([CP0v, C1, fN * np.maximum(CSx, C1)])""")
rep("""                            Mp = lambda m_: np.sqrt(sum(CSx ** 2 + C1W[(mu, x, 7 ** b_)] ** 2 for b_ in range(m_ + 2)))
                            d['CP'] = fx * np.maximum.reduce([G1X * CSx, C1, k1m[mP] * Mp(mP)])
                            d['CsW'] = fx * np.maximum.reduce([G1X * CSx, C1, k1m[N - 4] * Mp(N - 4)])""",
    """                            MpS = lambda m_: np.sqrt(sum((RF_MPCS * (CShm if b_ == 0 else CSfm)) ** 2 for b_ in range(m_ + 2)))     # C_S part (h at b = 0)
                            MpC = lambda m_: np.sqrt(sum((RF_MPC1 * C1W[(mu, x, 7 ** b_)]) ** 2 for b_ in range(m_ + 2)))              # C_1 part
                            Mp = lambda m_: np.sqrt(MpS(m_) ** 2 + MpC(m_) ** 2)
                            d['CP'] = fx * np.maximum.reduce([CP0v, C1, k1m[mP] * Mp(mP)])
                            d['CsW'] = fx * np.maximum.reduce([CP0v, C1, k1m[N - 4] * Mp(N - 4)])""")
rep("""                            _ld6 = np.argmax(np.stack(np.broadcast_arrays(G1X * CSx, C1, (k1m[mP] * Mp(mP)) if FAM else fct * np.maximum(CSx, C1))), axis=0)""",
    """                            _ld6 = np.argmax(np.stack(np.broadcast_arrays(CP0v, C1, (k1m[mP] * Mp(mP)) if FAM else fct * np.maximum(CSx, C1))), axis=0)""")
rep("""                                            lead_frac=[float((_ld6 == i_).mean()) for i_ in range(3)], CP_over_2CS=float(np.log10(d['CP'].max() / (G1X * CSx).max())),
                                            C1_over_2CS=float(np.log10(C1.max() / (G1X * CSx).max())),""",
    """                                            lead_frac=[float((_ld6 == i_).mean()) for i_ in range(3)], CP_over_2CS=float(np.log10(d['CP'].max() / CP0v.max())),
                                            C1_over_2CS=float(np.log10(C1.max() / CP0v.max())), CP_over_gCSl=float(np.log10(d['CP'].max() / (G1X * CSx).max())),""")
rep("""                                            split_frac_1=SPF.get((mu, XD, 1)), k1p=float(K1M[mu][N - 1].max()))""",
    """                                            split_frac_1=SPF.get((mu, XD, 1)), k1p=float(K1M[mu][N - 1].max()))
                            if FAM:
                                try:                                                     # G0r: M_p split into its C_1 and C_S parts
                                    for m_, nm_ in ((N - 4, 'Mp2'), (mP, 'Mp1')):
                                        Mt_ = np.broadcast_to(k1m[m_] * Mp(m_), CP0v.shape); ip_ = int(np.argmax(Mt_))
                                        MC_ = np.broadcast_to(MpC(m_), CP0v.shape); MS_ = np.broadcast_to(MpS(m_), CP0v.shape); MM_ = np.broadcast_to(Mp(m_), CP0v.shape)
                                        PATT[mu][nm_ + '_split'] = dict(C1share_at_sup=float(MC_[ip_] ** 2 / MM_[ip_] ** 2), CSshare_at_sup=float(MS_[ip_] ** 2 / MM_[ip_] ** 2),
                                                                        C1_over_M_sup=float(np.log10(MC_.max() / MM_.max())), CS_over_M_sup=float(np.log10(MS_.max() / MM_.max())),
                                                                        C1share_med=float(np.median(MC_ ** 2 / MM_ ** 2)), C1lead_frac=float((MC_ >= MS_).mean()),
                                                                        kM_over_CP0=float(np.log10(Mt_.max() / CP0v.max())), kM_over_C1=float(np.log10(Mt_.max() / np.max(C1))))
                                except Exception as e_:
                                    PATT[mu]['Mp_split_err'] = repr(e_)""")
rep("""                    d['CsW0'] = fx * np.maximum.reduce([G1X * C00x, C10m, fN * np.maximum(C00x, C10m)])""",
    """                    d['CsW0'] = fx * np.maximum.reduce([CP00v, C10m, fN * np.maximum(C00mx, C10m)])""")
rep("""                    d['Cs0u'] = fx * np.maximum.reduce([G1X * C00x, C10g_E, fNu * np.maximum(C00x, C10g_E)])""",
    """                    d['Cs0u'] = fx * np.maximum.reduce([CP00v, C10g_E, fNu * np.maximum(C00mx, C10g_E)])""")
rep("""                d['kA'] = (k1mu + 2 * x) / (1 - x)
                XC[x] = d""",
    """                d['kA'] = (k1mu + 2 * x) / (1 - x)
                XC[x] = d
            if mu in PATT and RFS is not None and mu in RFS:
                PATT[mu]['rf'] = RFS[mu]['info']
            if mu in PATT and mu in A2D:
                PATT[mu]['a2'] = A2D[mu]""")

# ---- K, K_0 ----
rep("""                        KK = np.maximum(G1X * CSx * dd['kA'], dd['CP'] * kB); KKr = dd['CPr'] * kB; KK0 = np.maximum(G1X * C00x * dd['kA'], dd['CP0'] * kB)""",
    """                        KK = np.maximum(CP0v * dd['kA'], dd['CP'] * kB); KKr = dd['CPr'] * kB; KK0 = np.maximum(CP00v * dd['kA'], dd['CP0'] * kB)""")
rep("""                                     KKlead=float((G1X * CSx * dd['kA'] >= dd['CP'] * kB).mean()),""",
    """                                     KKlead=float((CP0v * dd['kA'] >= dd['CP'] * kB).mean()),""")

# ---- route (r): its two numbers per (mu, sb) ----
rep("""            for sb in SBLIST:
                g1 = 1 + 2 * sb""",
    """            for sb in SBLIST:
                g1 = 1 + 2 * sb
                RFP = {}""")
rep("""                    THPl = {}
                    row.setdefault('crho', {}).setdefault('%d' % N, {})['%g|%g' % (mu, sb)] = [float(np.median(c_)) for c_ in crm]""",
    """                    THPl = {}
                    row.setdefault('crho', {}).setdefault('%d' % N, {})['%g|%g' % (mu, sb)] = [float(np.median(c_)) for c_ in crm]
                    if RF_ROUTE and N >= 6:                                      # G0r: route (r): S_0[mu^-1.5 g k2 C_P^0], S_0[mu^-1.5 g k2 C_(P,0)^0]
                        RFP = dict(RFR=Snorm(mu ** -1.5 * gxr * k2 * CP0v, one2), RFE=Snorm(mu ** -1.5 * gxr * k2 * CP00v, one2), CP00sup=float(CP00v.max()),
                                   CP0sup=float(CP0v.max()))""")
rep("""                        PRE.append(dict(sb=sb, gk=gk, th=th, XA=XA, conv_r=conv_r, s0=s0, lrs=lrs, les=les, k3=float(k3n.max()), nu=mu ** th))""",
    """                        PRE.append(dict(sb=sb, gk=gk, th=th, XA=XA, conv_r=conv_r, s0=s0, lrs=lrs, les=les, k3=float(k3n.max()), nu=mu ** th, **RFP))""")

# ---- the rule: both routes ----
rep("""                          rt2 = math.log((r / 2) / (Rrho + rMr)); rt3 = math.log(s1) - lrs_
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
                                         xa, xl, (lSF + math.log(8 * SQ(2))) / LN, (lSM / LN if lSM is not None else None), s_, math.log10(qm_), math.log10(tb_),
                                         ((cacheQ[keyS][0] + math.log(qm_)) / LN, (cacheQ[keyS][1] + math.log(qm_)) / LN, cacheQ[keyS][2]) if keyS in cacheQ else None)
                                  if kk not in RBEST or mm > RBEST[kk][0]:
                                      RBEST[kk] = rec""",
    """                          rt2 = math.log((r / 2) / (Rrho + rMr)); rt3 = math.log(s1) - lrs_
                          RTR = 'RFR' in P
                          if RTR:                                                # G0r: route (r) of eq:tl5-hff-routes
                              Rf_ = P['RFR'] * qm_ / (1 - xl); rt2r = math.log((r / 2) / (Rrho + rMr + Rf_))
                              cvrr = P['RFE'] * t0b_ / (1 - xl) * eta0
                              c00r = math.log10(P['CP00sup'] * t0b_ * eta0 / (mu * 0.1 * s1))
                          for cr in CRS:
                              for sp in SPLITS:
                                  lf_ = math.log(sp) + leps - math.log(conv_s)
                                  cvr = P['conv_r'] * 4 * s1 / (1 - xl)          # thm:tl5-hfw with 2k2 -> k2/(1 - x): 2 s1 g k2 -> s1 g k2/(1 - x)
                                  rt1 = math.log(1 - sp) + leps - math.log(cr * cvr + eMc * eta0)
                                  lr_ = min(rt1, rt2, rt3); by = int(np.argmin([rt1, rt2, rt3]))
                                  mm = min(lf_, lr_) / LN
                                  kk = (cr, P['gk'] or '-')
                                  com = (math.log10(eta0), P['th'], t1, t2, r, P['sb'], mu, sp, (lclose - leps_s) / LN, s1, eta_)
                                  tl_ = (xa, xl, (lSF + math.log(8 * SQ(2))) / LN, (lSM / LN if lSM is not None else None), s_, math.log10(qm_), math.log10(tb_),
                                         ((cacheQ[keyS][0] + math.log(qm_)) / LN, (cacheQ[keyS][1] + math.log(qm_)) / LN, cacheQ[keyS][2]) if keyS in cacheQ else None)
                                  rfd = dict(route='s')
                                  if RTR:
                                      rfd.update(Rf=math.log10(Rf_), rrf=math.log10(Rf_) + lr_ / LN, c00=c00r, cvr_r=math.log10(max(cr * cvrr, 1e-300)), Rrho=math.log10(Rrho + rMr))
                                  rec = (mm, lf_ / LN, lr_ / LN, by) + com + (rt1 / LN, rt2 / LN, rt3 / LN, math.log10(cr * cvr), math.log10(max(eMc * eta0, 1e-300)),
                                         (math.log(0.5) + lclose - math.log(conv_s)) / LN) + tl_ + (rfd,)
                                  if (cr, '-s') not in RBEST or mm > RBEST[(cr, '-s')][0]:
                                      RBEST[(cr, '-s')] = rec
                                  if RTR:
                                      rt1r = math.log(1 - sp) + leps - math.log(cr * cvrr + eMc * eta0)
                                      lrr = min(rt1r, rt2r, rt3); byr = int(np.argmin([rt1r, rt2r, rt3]))
                                      mmr = min(lf_, lrr) / LN
                                      recr = (mmr, lf_ / LN, lrr / LN, byr) + com + (rt1r / LN, rt2r / LN, rt3 / LN, math.log10(max(cr * cvrr, 1e-300)), math.log10(max(eMc * eta0, 1e-300)),
                                              (math.log(0.5) + lclose - math.log(conv_s)) / LN) + tl_ + (dict(route='r', Rf=math.log10(Rf_), rrf=math.log10(Rf_) + lrr / LN, c00=c00r,
                                                                                                     cvr_s=math.log10(cr * cvr), Rrho=math.log10(Rrho + rMr)),)
                                      if (cr, '-r') not in RBEST or mmr > RBEST[(cr, '-r')][0]:
                                          RBEST[(cr, '-r')] = recr
                                      if mmr > mm:
                                          mm, rec = mmr, recr
                                  if kk not in RBEST or mm > RBEST[kk][0]:
                                      RBEST[kk] = rec""")
# ================= coordinator's additions (rounds 16 and 17) =================
# (1) L4: the three kinds of C_1^(Gamma,l) at the sup point of k_rec^p (elasticities: kind 2 = the nonlinear parts
#     (43n)^(1/2) x/(1-x) of l_D and l_J, kind 3 = a_A, kind 1 = the rest), their halves; and, with G0R_K16=1, round 16's
#     constants (P-GRD16 at 8776cb9a, def:tl5-hfk-constants): C_1^k = K_rec(p) C_1^(Gamma,l) with 43^(1/2) k_Gamma/K_rec in place
#     of 301^(1/2) and a_A^k/K_rec in place of a_A(Gamma), a_A^k <= (43/2)^(1/2) alpha k_Gamma (the code's bound of a_A with the
#     rows weighted), omega(p) = k_Gamma/(7^(1/2) K_rec) rounded up to a grid; z_1^k, z_2^k; k_Gamma in k_rec^(rho,k), k_rec^(0,k).
# (2) L6: alpha_A's share of k_1 in k_1 M_p and C_1^l({ZB}) (n = 7) against M_p^(2), at the sup points of C_P^v and of the
#     s_* sup term, at x = x_D and at G0R_XDG.
rep("""        def lDJ(mu, x, n):
            kp = K1M[mu][N - 1]
            lD = KSK * (1 + SQ(43 * n) * x / (1 - x))
            lJ = math.sqrt(mu) * (KSK * DZP + RS) + FA * SQ(43 * n / 2) * ALM[mu] + SQ(43 * n) * x * (kp - KSK + 2) / (1 - x)""",
    """        def lDJ(mu, x, n, s2=1.0, s3=1.0):
            kp = K1M[mu][N - 1]
            lD = KSK * (1 + s2 * SQ(43 * n) * x / (1 - x))
            lJ = math.sqrt(mu) * (KSK * DZP + RS) + s3 * FA * SQ(43 * n / 2) * ALM[mu] + s2 * SQ(43 * n) * x * (kp - KSK + 2) / (1 - x)""")
rep("""        def gUDJ(mu, x, n):
            wp = wpr(mu); lD, lJ = lDJ(mu, x, n); m1 = 1.0 if MU1 else math.sqrt(mu)""",
    """        def gUDJ(mu, x, n, s2=1.0, s3=1.0):
            wp = wpr(mu); lD, lJ = lDJ(mu, x, n, s2, s3); m1 = 1.0 if MU1 else math.sqrt(mu)""")
rep("""                            PIDX[(mu, x, n, kind)] = len(ex1); ex1.append(RSr(np.log(g_)))""",
    """                            PIDX[(mu, x, n, kind)] = len(ex1); ex1.append(RSr(np.log(g_)))
        PIDX2 = {}; C1W2 = {}
        K16 = os.environ.get('G0R_K16', '0') == '1'
        OMG = sorted([float(w_) for w_ in os.environ.get('G0R_OMG', '0.8,0.7,0.6,0.55,0.52,0.5,0.48,0.46,0.44,0.42,0.4,0.39,0.378').split(',')], reverse=True)
        if PON and FAM and N == 4:
            for mu in MUS:
                tags_ = [(XD, (k_, s_)) for k_ in ('s2', 's3') for s_ in (0.99, 0.5)] + ([(x, ('w', w_)) for x in XL for w_ in OMG] if K16 else [])
                for x, tg_ in tags_:
                    s2_ = tg_[1] if tg_[0] in ('s2', 'w') else 1.0; s3_ = tg_[1] if tg_[0] in ('s3', 'w') else 1.0
                    for kind, g_ in zip('UDJ', gUDJ(mu, x, 7, s2_, s3_)):
                        PIDX2[(mu, x, tg_, kind)] = len(ex1); ex1.append(RSr(np.log(g_)))""")
rep("""                keys_ = [k_ for k_ in PIDX if k_[0] == mu_]
                lWm, _, lFxm, _, _ = faceopt(6, RSr(np.log(gUDJ(mu_, XD, UFAM)[0])), 'past', [ex1[PIDX[k_]] for k_ in keys_])
                ALTM[mu_] = (lWm, {PIDX[k_]: lFxm[i_] for i_, k_ in enumerate(keys_)})""",
    """                idx_ = [PIDX[k_] for k_ in PIDX if k_[0] == mu_] + [PIDX2[k_] for k_ in PIDX2 if k_[0] == mu_]
                lWm, _, lFxm, _, _ = faceopt(6, RSr(np.log(gUDJ(mu_, XD, UFAM)[0])), 'past', [ex1[i_] for i_ in idx_])
                ALTM[mu_] = (lWm, {i_: lFxm[j_] for j_, i_ in enumerate(idx_)})""")
rep("""                SPU[(mu_, x_, n_)] = (float(np.log10(DJ_.max() / U_.max())), float(np.median(np.log10(DJ_ / U_))), float(np.median(np.log10(np.sqrt(k2p_ / kk2)))))""",
    """                SPU[(mu_, x_, n_)] = (float(np.log10(DJ_.max() / U_.max())), float(np.median(np.log10(DJ_ / U_))), float(np.median(np.log10(np.sqrt(k2p_ / kk2)))))
            for (mu_, x_, tg_, kind) in PIDX2:                                    # G0r additions: the scaled C_1^(Gamma,l), as C1W
                if kind != 'U': continue
                iU, iD, iJ = PIDX2[(mu_, x_, tg_, 'U')], PIDX2[(mu_, x_, tg_, 'D')], PIDX2[(mu_, x_, tg_, 'J')]
                U_ = parr(iU, None); DJ_ = parr(iD, None) + parr(iJ, None)
                if ALT is not None:
                    U_ = perface(U_, parr(iU, ALT)); DJ_ = perface(DJ_, parr(iD, ALT) + parr(iJ, ALT))
                if mu_ in ALTM:
                    lWm, lFm = ALTM[mu_]
                    pm_ = lambda i_: np.sqrt(CSH3 * np.exp(lWm + rep(lFm[i_]))).reshape(sh)
                    U_ = perface(U_, pm_(iU)); DJ_ = perface(DJ_, pm_(iD) + pm_(iJ))
                C1W2[(mu_, x_, tg_)] = C1S * (np.minimum(U_, DJ_) if SPLITC else U_).ravel()""")
# L4: round 16's recovery constants (G0R_K16), and the three kinds at the sup point of k_rec^p
rep("""                    krec = KSK * SQ(7) * (KRC1 * C1k + z1 * math.sqrt(mu) * C1 + z2 * mu * CShm) + mu * RS * CShm
                    krecr = KSK * SQ(7) * (1 + z1 * math.sqrt(mu)) * C1rx_
                    krec0 = KSK * SQ(7) * ((1 + z1 * math.sqrt(mu)) * C10m + z2 * mu * C00hm) + mu * RS * C00hm""",
    """                    krec = KSK * SQ(7) * (KRC1 * C1k + z1 * math.sqrt(mu) * C1 + z2 * mu * CShm) + mu * RS * CShm
                    krecr = KSK * SQ(7) * (1 + z1 * math.sqrt(mu)) * C1rx_
                    krec0 = KSK * SQ(7) * ((1 + z1 * math.sqrt(mu)) * C10m + z2 * mu * C00hm) + mu * RS * C00hm
                    if K16 and PON and FAM:                                          # def:tl5-hfk-constants (P-GRD16)
                        kG = np.sqrt(1 / nX ** 2 + 6 / q['lamM']); omg = kG / (SQ(7) * Krec)
                        C1kk = C1W[(mu, x, 7)].copy(); wpick = np.ones_like(omg)
                        for w_ in OMG:                                                 # the smallest grid omega >= omega(p)
                            m_ = omg <= w_ * (1 + 1e-12); C1kk = np.where(m_, C1W2[(mu, x, ('w', w_))], C1kk); wpick = np.where(m_, w_, wpick)
                        z1k = 3 * np.sqrt(ZT ** 2 / nX ** 2 + 6 * DZ1 ** 2 / q['lamM']); z2k = 2 * DZ2 * kG
                        krec_old16 = krec
                        krec = KS * (KRC1 * Krec * C1kk + z1k * math.sqrt(mu) * C1 + z2k * mu * CShm) + mu * RS * CShm
                        krecr = KS * (kG + z1k * math.sqrt(mu)) * C1rx_
                        krec0 = KS * ((kG + z1k * math.sqrt(mu)) * C10m + z2k * mu * C00hm) + mu * RS * C00hm""")
rep("""                                        Krec_med=float(np.median(KRb_)), Krec_max=float(KRb_.max()))""",
    """                                        Krec_med=float(np.median(KRb_)), Krec_max=float(KRb_.max()))
                            C7_ = bsh_(C1W[(mu, x, 7)]); c7 = float(C7_[ip_]); kd_ = {}
                            for k_ in ('s2', 's3'):
                                for s_ in (0.99, 0.5):
                                    if (mu, x, (k_, s_)) in C1W2:
                                        kd_['%s_%g' % (k_, s_)] = float(bsh_(C1W2[(mu, x, (k_, s_))])[ip_]) / c7
                            if 's2_0.99' in kd_ and 's3_0.99' in kd_:
                                e2_ = math.log(kd_['s2_0.99']) / math.log(0.99); e3_ = math.log(kd_['s3_0.99']) / math.log(0.99)
                                kd_.update(share2=e2_, share3=e3_, share1=1 - e2_ - e3_, half2=math.log10(kd_['s2_0.5']), half3=math.log10(kd_['s3_0.5']))
                            kGp_ = math.sqrt(tinv_[ip_] ** 2 + 6 * lmh_[ip_] ** 2)
                            kd_.update(C1G=c7, kGamma=kGp_, omega=kGp_ / (SQ(7) * float(KRb_[ip_])))
                            PATT[mu]['krec_sup']['kinds'] = kd_
                            if K16:
                                ipo_ = int(np.argmax(krec_old16))
                                PATT[mu]['k16'] = dict(krec_over_old=float(np.log10(krec.max() / krec_old16.max())), omega_at_sup=float(bsh_(omg)[ip_]),
                                                       omega_grid_at_sup=float(bsh_(wpick)[ip_]), omega_at_old_sup=float(bsh_(omg)[ipo_]),
                                                       C1k_over_KC1G_at_old_sup=float(bsh_(C1kk)[ipo_] / bsh_(C1W[(mu, x, 7)])[ipo_]),
                                                       omega_med=float(np.median(omg)), omega_min=float(omg.min()), omega_max=float(omg.max()))""")
# L6: alpha_A's share of k_1, and C_1^l({ZB}) against M_p^(2), at the sup points
rep("""                    d['CsW0'] = fx * np.maximum.reduce([CP00v, C10m, fN * np.maximum(C00mx, C10m)])""",
    """                        if FAM and x in XDG6:
                            try:                                                         # G0r additions (2): alpha_A in k_1, C_1({ZB}) against M_p^(2)
                                a2_ = {}
                                for m_, nm_, arr_ in ((mP, 'CP', d['CP']), (N - 4, 'CsW', d['CsW'])):
                                    ip_ = int(np.argmax(np.broadcast_to(arr_, CP0v.shape)))
                                    k1_ = np.broadcast_to(k1m[m_], CP0v.shape); al_ = k1_ - np.broadcast_to(KSK * (1 + math.sqrt(mu) * DZP) + math.sqrt(mu) * RS, CP0v.shape)
                                    M2_ = np.broadcast_to(Mp(N - 4), CP0v.shape); C7_ = np.broadcast_to(C1W[(mu, x, 7)], CP0v.shape)
                                    lead_ = int(np.argmax([float(np.broadcast_to(CP0v, CP0v.shape)[ip_]), float(np.broadcast_to(C1, CP0v.shape)[ip_]), float((k1_ * np.broadcast_to(Mp(m_), CP0v.shape))[ip_])]))
                                    a2_[nm_] = dict(m=m_, alpha_share=float(al_[ip_] / k1_[ip_]), k1=float(k1_[ip_]), alpha_share_med=float(np.median(al_ / k1_)),
                                                    C1ZB_over_Mp2=float(np.log10(C7_[ip_] / M2_[ip_])), C1ZB_over_Mp2_sup=float(np.log10(C7_.max() / M2_.max())),
                                                    C1ZB_over_C1=float(np.log10(C7_[ip_] / np.broadcast_to(C1, CP0v.shape)[ip_])), lead=lead_,
                                                    Mp_m_over_Mp2=float(np.log10(np.broadcast_to(Mp(m_), CP0v.shape)[ip_] / M2_[ip_])))
                                A2D.setdefault(mu, {})['%g' % x] = a2_
                            except Exception as e_:
                                A2D.setdefault(mu, {})['err'] = repr(e_)
                    d['CsW0'] = fx * np.maximum.reduce([CP00v, C10m, fN * np.maximum(C00mx, C10m)])""")
rep("""        PIDX2 = {}; C1W2 = {}""",
    """        PIDX2 = {}; C1W2 = {}
        A2D = {}; XDG6 = {XD, min(XL, key=lambda x_: abs(x_ - float(os.environ.get('G0R_XDG', repr(XD)))))}""")
open(B + 'g0r/levelR_tail.py', 'w').write(src)
import re
print('patched; remaining G1X * C sites:', [l_.strip()[:80] for l_ in src.split('\n') if 'G1X * C' in l_])
print('remaining CSx sites (lines):', sum(1 for l_ in src.split('\n') if 'CSx' in l_))
