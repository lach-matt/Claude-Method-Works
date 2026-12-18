"""G0s: P-GRD17 (sec:tl5-hfn; proofs/P-GRD17.md md5 10d83c5c at 076b34f2) on top of the G0r tail (P-GRD15 + round 16).
Builds g0s/levelS_tail.py from g0r/levelR_tail.py.
- N >= 6 (G0S_N17=1): the entry k_1^(m,mu,p) M_p^(m) of C_(inf,mu)^(m), m = m_P = 1 (C_P^v) and m = N - 4 = 2 (s_*'s term with A),
  is replaced by M_n^(m) = max_(|B|<=m) k_rec^n(B) + (1 - s_1^v)^-1 alpha_A^(m,mu) M_p^(m),
  k_rec^n(B) = k_sharp (C_1^k(Gamma B) + z_1^k mu^(1/2) C_1^l({B}) + z_2^k mu C_S^f) + (1 - s_1^v)^-1 mu r_sharp C_S^f (C_S^h at B = empty).
  C_1^k(Gamma B) = K_rec(p) C_1^l(Gamma B) formed with omega(p) = k_Gamma/(7^(1/2) K_rec) times the old factor on kinds 2 and 3
  (round 16's construction, at the count 7; the code's family constants depend on the family only through its count, so
  C_1^k(Gamma B) is one number for every B, and C_1^l({B}) is the one-word C_1). omega(p) rounded up to the G0R_OMG grid.
  The parts with rho and eta_0 (CPr, CP0, CsW0, Cs0u, ...) are kept, as the theorem keeps them.
- Hypothetical scalings (prices): G0S_C1K (C_1^k(Gamma B) in k_rec^n), G0S_KS (k_sharp in k_rec^n), G0S_C1E (the one-word C_1, as
  the entry of C_(inf,mu) and in the z_1 term), G0S_K3S (k_3 in the threshold s_0 = min(s_flat, 1/(2 k_3)); x follows s_1),
  G0S_S1M (s_1^v times a factor after its caps; x follows), G0S_K1W (level 4: kind 1 of C_1^(Gamma,l) taking omega too).
- Diagnostics: at every (pair, x) the theta-weighted supremum of s_*'s entries (lead, margin); with G0S_DG='t1,t2,x' the full
  set at that pair and x (M_n against k_1 M_p, s = k_1/(k_sharp K_rec), C_1^k against K_rec C_1^l, the coupling share, ...)."""
B = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/'
src = open(B + 'g0r/levelR_tail.py').read()
def rep(old, new, count=1):
    global src
    assert src.count(old) == count, (src.count(old), old[:100])
    src = src.replace(old, new)

# ---- switches ----
rep("""    RF_MPC1 = float(os.environ.get('G0R_MPC1', '1')); RF_MPCS = float(os.environ.get('G0R_MPCS', '1'))   # hypothetical: M_p's parts scaled""",
    """    RF_MPC1 = float(os.environ.get('G0R_MPC1', '1')); RF_MPCS = float(os.environ.get('G0R_MPCS', '1'))   # hypothetical: M_p's parts scaled
    N17 = LON and os.environ.get('G0S_N17', '1') == '1'             # G0s: P-GRD17 (sec:tl5-hfn) at N >= 6
    S_C1K = float(os.environ.get('G0S_C1K', '1')); S_KS = float(os.environ.get('G0S_KS', '1')); S_C1E = float(os.environ.get('G0S_C1E', '1'))
    S_K3S = float(os.environ.get('G0S_K3S', '1')); S_S1M = float(os.environ.get('G0S_S1M', '1')); S_K1W = os.environ.get('G0S_K1W', '0') == '1'
    _dg = os.environ.get('G0S_DG', '')
    S_DG = tuple(float(v_) for v_ in _dg.split(',')) if _dg else None   # (t1, t2, x): the full round-17 diagnostic at that pair and level""")

# ---- the omega-weighted family constants also at N >= 6 ----
rep("""        if PON and FAM and N == 4:
            for mu in MUS:
                tags_ = [(XD, (k_, s_)) for k_ in ('s2', 's3') for s_ in (0.99, 0.5)] + ([(x, ('w', w_)) for x in XL for w_ in OMG] if K16 else [])""",
    """        if PON and FAM and (N == 4 or (N >= 6 and N17)):
            for mu in MUS:
                tags_ = [(XD, (k_, s_)) for k_ in ('s2', 's3') for s_ in (0.99, 0.5)] + ([(x, ('w', w_)) for x in XL for w_ in OMG] if (K16 if N == 4 else N17) else [])""")

# ---- level 4: kind 1 taking omega (hypothetical), the entries kept for the diagnostics ----
rep("""                            m_ = omg <= w_ * (1 + 1e-12); C1kk = np.where(m_, C1W2[(mu, x, ('w', w_))], C1kk); wpick = np.where(m_, w_, wpick)""",
    """                            m_ = omg <= w_ * (1 + 1e-12); C1kk = np.where(m_, C1W2[(mu, x, ('w', w_))], C1kk); wpick = np.where(m_, w_, wpick)
                        if S_K1W:                                                      # G0s hypothetical: kind 1 takes omega as well (all three kinds)
                            C1kk = wpick * C1W[(mu, x, 7)]""")
rep("""                    d['CP'] = fx * np.maximum.reduce([CP0v, C1, krec]); d['CPr'] = fx * np.maximum(C1rx_, krecr + k2); d['CPr_ab'] = (fx, C1rx_, krecr)""",
    """                    d['CP'] = fx * np.maximum.reduce([CP0v, C1, krec]); d['CPr'] = fx * np.maximum(C1rx_, krecr + k2); d['CPr_ab'] = (fx, C1rx_, krecr)
                    d['ent'] = (CP0v, C1, krec)                                      # G0s: the entries of C_P^v (= s_*'s at N = 4)""")

# ---- level 6: M_n^(m) in place of k_1 M_p^(m) ----
rep("""                            d['CP'] = fx * np.maximum.reduce([CP0v, C1, k1m[mP] * Mp(mP)])
                            d['CsW'] = fx * np.maximum.reduce([CP0v, C1, k1m[N - 4] * Mp(N - 4)])""",
    """                            C1e = S_C1E * C1
                            k1core = KSK * (1 + math.sqrt(mu) * DZP) + math.sqrt(mu) * RS          # k_1 without its coupling part
                            cpl = lambda m_: (k1m[m_] - k1core) * Mp(m_)                            # (1 - s_1^v)^-1 alpha_A^(m,mu) M_p^(m)
                            if N17:                                                                 # G0s: def:tl5-hfn-constants (P-GRD17)
                                kG6 = np.sqrt(1 / nX ** 2 + 6 / q['lamM']); omg6 = kG6 / (SQ(7) * Krec)
                                C1kl6 = C1W[(mu, x, 7)].copy(); wpk6 = np.ones_like(omg6)
                                for w_ in OMG:                                                      # the smallest grid omega >= omega(p)
                                    m_ = omg6 <= w_ * (1 + 1e-12); C1kl6 = np.where(m_, C1W2[(mu, x, ('w', w_))], C1kl6); wpk6 = np.where(m_, w_, wpk6)
                                C1kB = Krec * C1kl6                                                 # C_1^k(Gamma B), lem:tl5-hfn-fam
                                z1k6 = 3 * np.sqrt(ZT ** 2 / nX ** 2 + 6 * DZ1 ** 2 / q['lamM']); z2k6 = 2 * DZ2 * kG6
                                krn = lambda CSb_: S_KS * KS * (S_C1K * C1kB + z1k6 * math.sqrt(mu) * C1e + z2k6 * mu * CSb_) + mu * RS * CSb_
                                krn_h, krn_f = krn(CShm), krn(CSfm)                                 # B = empty (C_S^h), |B| >= 1 (C_S^f)
                                Mn = lambda m_: (np.maximum(krn_h, krn_f) if m_ >= 1 else krn_h) + cpl(m_)
                                ent1, ent2 = Mn(mP), Mn(N - 4)
                            else:
                                ent1, ent2 = k1m[mP] * Mp(mP), k1m[N - 4] * Mp(N - 4)
                            d['CP'] = fx * np.maximum.reduce([CP0v, C1e, ent1])
                            d['CsW'] = fx * np.maximum.reduce([CP0v, C1e, ent2])
                            d['ent'] = (CP0v, C1e, ent2)                                            # the entries of s_*'s term (m = N - 4)
                            d['ent1'] = (CP0v, C1e, ent1)                                           # the entries of C_P^v (m = m_P)
                            if N17:
                                try:                                                                # G0s: the round-17 diagnostics at this x
                                    bs_ = np.broadcast(CP0v, C1e, ent1, ent2, Krec, C1kl6).shape
                                    B_ = lambda a_: np.broadcast_to(a_, bs_).ravel()
                                    for m_, nm_ in ((mP, 'm1'), (N - 4, 'm2')):
                                        new_ = B_(Mn(m_)); old_ = B_(k1m[m_] * Mp(m_))
                                        PATT.setdefault(mu, {}).setdefault('n17', {}).setdefault('%g' % x, {})[nm_] = dict(
                                            Mn_over_kMp_sup=float(np.log10(new_.max() / old_.max())), Mn_over_kMp_med=float(np.median(np.log10(new_ / old_))),
                                            Mn_over_kMp_max=float(np.max(new_ / old_)), krn_over_k1core_Mp_max=float(np.max((new_ - B_(cpl(m_))) / B_(k1core * Mp(m_)))),
                                            coup_share_at_sup=float(B_(cpl(m_))[int(np.argmax(new_))] / new_.max()))
                                    PATT[mu]['n17']['%g' % x]['C1k_over_KC1l_sup'] = float(np.log10(B_(C1kB).max() / B_(Krec * C1W[(mu, x, 7)]).max()))
                                    PATT[mu]['n17']['%g' % x]['C1k_over_KC1l_med'] = float(np.median(np.log10(B_(C1kl6) / B_(C1W[(mu, x, 7)]))))
                                    PATT[mu]['n17']['%g' % x]['h_lead_frac'] = float((B_(krn_h) >= B_(krn_f)).mean())
                                except Exception as e_:
                                    PATT.setdefault(mu, {})['n17_err'] = repr(e_)
                                if S_DG is not None and abs(x - S_DG[2]) < 1e-12:
                                    d['n17'] = dict(CP0=CP0v, C1=C1e, kMp1=k1m[mP] * Mp(mP), kMp2=k1m[N - 4] * Mp(N - 4), Mn1=ent1, Mn2=ent2,
                                                    krn_h=krn_h, krn_f=krn_f, cpl1=cpl(mP), cpl2=cpl(N - 4), k1_1=k1m[mP], k1_2=k1m[N - 4], k1core=k1core,
                                                    KSKr=KS * Krec, Krec=Krec, kG=kG6, omg=omg6, wpk=wpk6, C1kB=C1kB, KC1l=Krec * C1W[(mu, x, 7)], C1l=C1W[(mu, x, 7)],
                                                    tC1k=S_KS * KS * S_C1K * C1kB, tz1=S_KS * KS * z1k6 * math.sqrt(mu) * C1e,
                                                    tz2h=S_KS * KS * z2k6 * mu * CShm, tz2f=S_KS * KS * z2k6 * mu * CSfm, tRSh=mu * RS * CShm, tRSf=mu * RS * CSfm,
                                                    Mp1=Mp(mP), Mp2=Mp(N - 4), MpC2=MpC(N - 4), MpS2=MpS(N - 4), CSh=CShm, CSf=CSfm, z1k=z1k6, z2k=z2k6)""")
rep("""                            _ld6 = np.argmax(np.stack(np.broadcast_arrays(CP0v, C1, (k1m[mP] * Mp(mP)) if FAM else fct * np.maximum(CSx, C1))), axis=0)""",
    """                            _ld6 = np.argmax(np.stack(np.broadcast_arrays(CP0v, C1, d['ent1'][2] if FAM else fct * np.maximum(CSx, C1))), axis=0)""")
# PATT[mu] at x == XD is created with dict(...): keep what the round-17 diagnostics put there for the smaller x
rep("""                            PATT[mu] = dict(CP=float(np.log10(d['CP'].max())), CsW=float(np.log10(d['CsW'].max())), FR=FR, q=[(s_, QY[(mu, s_)]) for s_ in YS],""",
    """                            PATT[mu] = dict(PATT.get(mu, {}), CP=float(np.log10(d['CP'].max())), CsW=float(np.log10(d['CsW'].max())), FR=FR, q=[(s_, QY[(mu, s_)]) for s_ in YS],""")
rep("""                        PATT[mu] = dict(u1_med=(float(np.median(u1w(mu, XD))) if U1ON else None), u1_min=(float(u1w(mu, XD).min()) if U1ON else None),""",
    """                        PATT[mu] = dict(PATT.get(mu, {}), u1_med=(float(np.median(u1w(mu, XD))) if U1ON else None), u1_min=(float(u1w(mu, XD).min()) if U1ON else None),""")

# ---- the threshold and s_1^v (hypothetical) ----
rep("""                        s0 = min(sb, 1 / (2 * k3n.max()))""",
    """                        s0 = min(sb, 1 / (2 * S_K3S * k3n.max()))""")
rep("""                    s1 = min(P['s0'] / 2, cstar * KAP / 2, capv)""",
    """                    s1 = S_S1M * min(P['s0'] / 2, cstar * KAP / 2, capv)
                    capd = dict(s0h=P['s0'] / 2, sbh=P['sb'] / 2, k3h=1 / (4 * S_K3S * P['k3']), cK=cstar * KAP / 2, capv=capv, k3=P['k3'])""")
rep("""                                  rfd = dict(route='s')""",
    """                                  rfd = dict(route='s', **capd)""")
rep("""tl_ + (dict(route='r', Rf=math.log10(Rf_),""",
    """tl_ + (dict(route='r', **capd, Rf=math.log10(Rf_),""")

# ---- the theta-weighted supremum of s_*'s entries, per (pair, x) ----
rep("""                LSUP = {x: (np.log(XC[x]['CsW']).reshape(sh) - N / 2 * math.log(mu) + lef).max() for x in XL}""",
    """                LSUP = {x: (np.log(XC[x]['CsW']).reshape(sh) - N / 2 * math.log(mu) + lef).max() for x in XL}
                if mu in PATT:
                    try:                                                             # G0s: which entry leads s_*'s supremum, by how much
                        sl_ = {}
                        for x_ in XL:
                            en_ = XC[x_].get('ent')
                            if en_ is None: continue
                            fxl_ = math.log(1 / (1 - x_)) - N / 2 * math.log(mu)
                            if '_lent' not in XC[x_]:
                                XC[x_]['_lent'] = [np.log(np.broadcast_to(a_, np.broadcast(*en_).shape)).reshape(sh) for a_ in en_]
                            ls_ = [float(((la_ + lef).max() + fxl_) / math.log(10)) for la_ in XC[x_]['_lent']]
                            o_ = sorted(range(len(ls_)), key=lambda i_: -ls_[i_])
                            sl_['%g' % x_] = [o_[0], ls_[o_[0]] - ls_[o_[1]]] + ls_
                        PATT[mu].setdefault('ssup', {})['%g|%g' % (t1, t2)] = sl_
                    except Exception as e_:
                        PATT[mu]['ssup_err'] = repr(e_)
                if S_DG is not None and abs(t1 - S_DG[0]) < 1e-12 and abs(t2 - S_DG[1]) < 1e-12:
                    xg_ = min(XL, key=lambda x_: abs(x_ - S_DG[2]))
                    G_ = XC[xg_].get('n17')
                    if G_ is not None:
                        try:                                                         # G0s: the full round-17 diagnostic at (pair, x)
                            bs_ = np.broadcast(G_['CP0'], G_['Mn2'], G_['C1kB'], G_['Krec'], G_['kMp2']).shape
                            A_ = {k_: np.broadcast_to(v_, bs_).reshape(sh) for k_, v_ in G_.items()}
                            L_ = lambda a_: np.log(a_) + lef
                            out_ = dict(x=xg_, pair=[t1, t2], mu=mu)
                            for m_, Mn_, kM_, cp_, k1_, Mp_ in (('m2', 'Mn2', 'kMp2', 'cpl2', 'k1_2', 'Mp2'), ('m1', 'Mn1', 'kMp1', 'cpl1', 'k1_1', 'Mp1')):
                                Wn_ = L_(A_[Mn_]); Wo_ = L_(A_[kM_]); ipn = np.unravel_index(np.argmax(Wn_), sh); ipo = np.unravel_index(np.argmax(Wo_), sh)
                                Tn_ = L_(np.maximum.reduce([A_['CP0'], A_['C1'], A_[Mn_]])); ipt = np.unravel_index(np.argmax(Tn_), sh)
                                at_ = lambda k_, ip_: float(A_[k_][ip_])
                                hlead_ = bool(A_['krn_h'][ipn] >= A_['krn_f'][ipn])
                                kr_ = 'h' if hlead_ else 'f'
                                parts_ = dict(C1k=at_('tC1k', ipn), z1=at_('tz1', ipn), z2=at_('tz2' + kr_, ipn), RS=at_('tRS' + kr_, ipn), cpl=at_(cp_, ipn))
                                tot_ = sum(parts_.values())
                                out_[m_] = dict(
                                    Mn_over_kMp_wsup=float((Wn_.max() - Wo_.max()) / math.log(10)),           # the theta-weighted suprema
                                    Mn_over_kMp_at_new=float(math.log10(A_[Mn_][ipn] / A_[kM_][ipn])), Mn_over_kMp_at_old=float(math.log10(A_[Mn_][ipo] / A_[kM_][ipo])),
                                    Mn_over_kMp_usup=float(math.log10(A_[Mn_].max() / A_[kM_].max())),
                                    s_at_new=float(A_[k1_][ipn] / A_['KSKr'][ipn]), s_at_old=float(A_[k1_][ipo] / A_['KSKr'][ipo]),
                                    k1core_over_KSKr_at_new=float(A_['k1core'][ipn] / A_['KSKr'][ipn]),
                                    coup_share_at_new=float(A_[cp_][ipn] / A_[Mn_][ipn]), coup_share_wsup_old=float(A_[cp_][ipo] / A_[kM_][ipo]),
                                    parts_share={k_: v_ / tot_ for k_, v_ in parts_.items()}, parts_sum_check=float(tot_ / A_[Mn_][ipn]), h_leads_at_sup=hlead_,
                                    C1k_over_KC1l_at=float(A_['C1kB'][ipn] / A_['KC1l'][ipn]), omega_at=float(A_['omg'][ipn]), wgrid_at=float(A_['wpk'][ipn]),
                                    Krec_at=float(A_['Krec'][ipn]), kG_at=float(A_['kG'][ipn]), C1l_over_Mp=float(math.log10(A_['C1l'][ipn] / A_[Mp_][ipn])),
                                    C1k_over_KC1l_wsup=float((L_(A_['C1kB']).max() - L_(A_['KC1l']).max()) / math.log(10)),
                                    lead_total=int(np.argmax([A_['CP0'][ipt], A_['C1'][ipt], A_[Mn_][ipt]])),
                                    w_entries=[float(L_(A_[k_]).max() / math.log(10)) for k_ in ('CP0', 'C1', Mn_, kM_)],
                                    z1k_at=float(A_['z1k'][ipn]), z2k_at=float(A_['z2k'][ipn]),
                                    MpC2_share_at=float(A_['MpC2'][ipn] ** 2 / A_['Mp2'][ipn] ** 2))
                            pts_ = {}                                                    # G0s (coordinator): the ratios at the named points
                            U_ = lambda a_: np.unravel_index(np.argmax(a_), sh)
                            oCP = np.maximum.reduce([A_['CP0'], A_['C1'], A_['kMp1']]); oCs = np.maximum.reduce([A_['CP0'], A_['C1'], A_['kMp2']])
                            nCP = np.maximum.reduce([A_['CP0'], A_['C1'], A_['Mn1']]); nCs = np.maximum.reduce([A_['CP0'], A_['C1'], A_['Mn2']])
                            for pn_, arr_ in (('supCP_old', oCP), ('supkMp1', A_['kMp1']), ('supCsW_old', oCs), ('supkMp2', A_['kMp2']), ('supCP_new', nCP),
                                              ('supCsW_new', nCs), ('wsupCP_old', L_(oCP)), ('wsupCsW_old', L_(oCs)), ('wsupCsW_new', L_(nCs))):
                                ip_ = U_(arr_); g_ = lambda k_: float(A_[k_][ip_])
                                pts_[pn_] = dict(r1=math.log10(g_('Mn1') / g_('kMp1')), r2=math.log10(g_('Mn2') / g_('kMp2')), s1=g_('k1_1') / g_('KSKr'), s2=g_('k1_2') / g_('KSKr'),
                                                 cpl1=g_('cpl1') / g_('Mn1'), cpl2=g_('cpl2') / g_('Mn2'), C1l_over_Mp2=math.log10(g_('C1l') / g_('Mp2')),
                                                 C1l_over_Mp1=math.log10(g_('C1l') / g_('Mp1')), Mp1_over_Mp2=math.log10(g_('Mp1') / g_('Mp2')),
                                                 C1k_over_KC1l=g_('C1kB') / g_('KC1l'), lead_old1=int(np.argmax([g_('CP0'), g_('C1'), g_('kMp1')])),
                                                 lead_old2=int(np.argmax([g_('CP0'), g_('C1'), g_('kMp2')])), lead_new1=int(np.argmax([g_('CP0'), g_('C1'), g_('Mn1')])),
                                                 lead_new2=int(np.argmax([g_('CP0'), g_('C1'), g_('Mn2')])), h=bool(g_('krn_h') >= g_('krn_f')),
                                                 C1_over_Mn2=math.log10(g_('C1') / g_('Mn2')), CP0_over_Mn2=math.log10(g_('CP0') / g_('Mn2')))
                            out_['points'] = pts_
                            PATT[mu]['dg17'] = out_
                        except Exception as e_:
                            PATT[mu]['dg17_err'] = repr(e_)""")
open(B + 'g0s/levelS_tail.py', 'w').write(src)
print('patched')
