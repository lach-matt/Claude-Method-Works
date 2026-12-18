"""G0q: P-GRD14 (sec:tl5-hfc, 203efd5e) on top of the G0p tail (thm:tl5-hfe): lever 1, s_* formed with Y_c in place of 2A
(lem:tl5-hfc-cont; with the closing at its margin 4AB <= 0.1 the factor 2/(1 + (1 - 4AB)^(1/2)) is at most 2/(1 + 0.9^(1/2)));
lever 2, g1 = 1 + 2 s_flat in place of the factor 2 of 2C_S and 2C_(0,0) at every site of lem:tl5-hfc-h / def:tl5-hfc-constants
(g1 taken at the largest s_flat of the grid, conservative). G0Q_Y=0 / G0Q_G1=0 switch the levers off."""
B = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/'
src = open(B + 'g0p/levelL_tail.py').read()
def rep(old, new, count=1):
    global src
    assert src.count(old) == count, (src.count(old), old[:90])
    src = src.replace(old, new)

rep("""    U1S = float(os.environ.get('G0P_U1S', '1'))                   # u_1 scaled (a check that the pointwise choice is the best)""",
    """    U1S = float(os.environ.get('G0P_U1S', '1'))                   # u_1 scaled (a check that the pointwise choice is the best)
    CON1 = LON and os.environ.get('G0Q_Y', '1') == '1'             # lem:tl5-hfc-cont: s_* with Y_c
    CON2 = LON and os.environ.get('G0Q_G1', '1') == '1'            # lem:tl5-hfc-h: g1 C_S, g1 C_(0,0)""")
rep("""        CSx, C00x, C1rx = CS_E, C00_E, C1r_E * float(os.environ.get('G0K_C1RS', '1'))     # hypothetical scaling of C_(1,rho) (the delta split)""",
    """        CSx, C00x, C1rx = CS_E, C00_E, C1r_E * float(os.environ.get('G0K_C1RS', '1'))     # hypothetical scaling of C_(1,rho) (the delta split)
        G1X = (1 + 2 * max(SBLIST)) if CON2 else 2.0""")
n1 = src.count('2 * CSx'); n2 = src.count('2 * C00x')
src = src.replace('2 * CSx', 'G1X * CSx').replace('2 * C00x', 'G1X * C00x')
rep("""                          leps_s = math.log(s1 / (4 * Ka_)) - lsupW""",
    """                          leps_s = math.log(s1 / (4 * Ka_)) - lsupW + (math.log(1 + math.sqrt(0.9)) if CON1 else 0.0)   # Y_c in place of 2A""")
# which part of S_F leads: the linear part (with C_P) against the products (with K^D)
rep("""                            e = dict(ao=f0 * dd['CP'] + f2o * KD, ai=f1 * dd['CP'] + f2i * KD,""",
    """                            e = dict(ao=f0 * dd['CP'] + f2o * KD, ai=f1 * dd['CP'] + f2i * KD, aoL=f0 * dd['CP'], aiL=f1 * dd['CP'], aoP=f2o * KD, aiP=f2i * KD,
                                     KKlead=float((G1X * CSx * dd['kA'] >= dd['CP'] * kB).mean()),""")
rep("""                        cache[keyS] = (lSF, lSM, rMr, rM0, eMc, lStot, e['Rrho'], e['R0'])""",
    """                        cache[keyS] = (lSF, lSM, rMr, rM0, eMc, lStot, e['Rrho'], e['R0'])
                        if 'aoL' in e:
                            lSFL = -1.5 * math.log(mu) + logadd(logtrap((np.log(e['aoL']).reshape(sh) + lef).max(axis=(1, 2)), uu), logtrap((np.log(e['aiL']).reshape(sh) + lef).max(axis=(0, 2)), vv))
                            lSFP = -1.5 * math.log(mu) + logadd(logtrap((np.log(e['aoP']).reshape(sh) + lef).max(axis=(1, 2)), uu), logtrap((np.log(e['aiP']).reshape(sh) + lef).max(axis=(0, 2)), vv))
                            cacheQ[keyS] = (lSFL, lSFP, e['KKlead'])""")
rep("""                cache = {}; cacheU = {}""", """                cache = {}; cacheU = {}; cacheQ = {}""")
rep("""                                         xa, xl, (lSF + math.log(8 * SQ(2))) / LN, (lSM / LN if lSM is not None else None), s_, math.log10(qm_), math.log10(tb_))""",
    """                                         xa, xl, (lSF + math.log(8 * SQ(2))) / LN, (lSM / LN if lSM is not None else None), s_, math.log10(qm_), math.log10(tb_),
                                         ((cacheQ[keyS][0] + math.log(qm_)) / LN, (cacheQ[keyS][1] + math.log(qm_)) / LN, cacheQ[keyS][2]) if keyS in cacheQ else None)""")
# level 6: which entry leads C_P (2C_S -> g1 C_S, C_1, the M_p term), as G0p's level-4 lead_frac
rep("""                            PATT[mu] = dict(CP=float(np.log10(d['CP'].max())), CsW=float(np.log10(d['CsW'].max())), FR=FR, q=[(s_, QY[(mu, s_)]) for s_ in YS],""",
    """                            _ld6 = np.argmax(np.stack(np.broadcast_arrays(G1X * CSx, C1, (k1m[mP] * Mp(mP)) if FAM else fct * np.maximum(CSx, C1))), axis=0)
                            PATT[mu] = dict(CP=float(np.log10(d['CP'].max())), CsW=float(np.log10(d['CsW'].max())), FR=FR, q=[(s_, QY[(mu, s_)]) for s_ in YS],
                                            lead_frac=[float((_ld6 == i_).mean()) for i_ in range(3)], CP_over_2CS=float(np.log10(d['CP'].max() / (G1X * CSx).max())),
                                            C1_over_2CS=float(np.log10(C1.max() / (G1X * CSx).max())),""")
# G0q additions (coordinator, round 15): the C_1 term of k_rec^p scaled alone (hypothetical), and at the point holding
# sup k_rec^p: |T|^-1, lam_M^(-1/2), K_rec = max of the two (the code's operator norm), and the four terms of k_rec^p there.
rep("""    CON2 = LON and os.environ.get('G0Q_G1', '1') == '1'            # lem:tl5-hfc-h: g1 C_S, g1 C_(0,0)""",
    """    CON2 = LON and os.environ.get('G0Q_G1', '1') == '1'            # lem:tl5-hfc-h: g1 C_S, g1 C_(0,0)
    KRC1 = float(os.environ.get('G0Q_KRC1', '1'))                  # hypothetical: the term k_sharp K_rec C_1^Gamma of k_rec^p scaled""")
rep("""                    krec = KSK * SQ(7) * (C1k + z1 * math.sqrt(mu) * C1 + z2 * mu * CSx) + mu * RS * CSx""",
    """                    krec = KSK * SQ(7) * (KRC1 * C1k + z1 * math.sqrt(mu) * C1 + z2 * mu * CSx) + mu * RS * CSx""")
rep("""                                        q=[(s_, QY[(mu, s_)]) for s_ in YS], k1p=float(K1M[mu][N - 1].max()), DZP=float(np.max(DZP)), DZf=float(np.max(DZf)))""",
    """                                        q=[(s_, QY[(mu, s_)]) for s_ in YS], k1p=float(K1M[mu][N - 1].max()), DZP=float(np.max(DZP)), DZf=float(np.max(DZf)))
                        try:
                            ip_ = int(np.argmax(krec)); bsh_ = lambda a_: np.broadcast_to(a_, krec.shape).ravel(); pick_ = lambda a_: float(bsh_(a_)[ip_])
                            tinv_ = 1 / bsh_(nX); lmh_ = 1 / np.sqrt(bsh_(q['lamM'])); KRb_ = bsh_(Krec)
                            PATT[mu].update(krec_sup=dict(Tinv=float(tinv_[ip_]), lamM_mh=float(lmh_[ip_]), Krec=float(KRb_[ip_]), KS=float(KS), KRC1=KRC1,
                                                      tC1=pick_(KSK * SQ(7) * KRC1 * C1k), tz1=pick_(KSK * SQ(7) * z1 * math.sqrt(mu) * C1), tz2=pick_(KSK * SQ(7) * z2 * mu * CSx),
                                                      tRS=pick_(mu * RS * CSx), C1k=pick_(C1k), C1=pick_(C1), gCS=pick_(G1X * CSx), krec=float(bsh_(krec)[ip_]),
                                                      gCS_sup=float((G1X * CSx).max()), C1_sup=float(C1.max())),
                                        Krec_T_share=float((tinv_ >= lmh_).mean()), Krec_T_over_rot_med=float(np.median(np.log10(tinv_ / lmh_))),
                                        Krec_T_over_rot_minmax=(float(np.log10(tinv_ / lmh_).min()), float(np.log10(tinv_ / lmh_).max())),
                                        Krec_med=float(np.median(KRb_)), Krec_max=float(KRb_.max()))
                        except Exception as e_:
                            PATT[mu]['krec_sup_err'] = repr(e_)""")
open(B + 'g0p/levelQ_tail.py', 'w').write(src)
print('patched; factor-2 sites replaced:', n1, n2)
