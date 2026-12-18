"""SCOPE-L: write levelL.py = levelK.py (md5 c0793d46) + SL_* switches; every switch off reproduces levelK.py.
P13 SL_DG=mu,t1,t2,sb,x : S_F term by term at that point of the rule (diagnostic only, row['sl_dg']).
P14 SL_AAS=f            : every coupling norm (a, al of couplings()) times f (f -> 0: the ceiling of any lemma about A).
P15 SL_AAC=f, SL_SCH=k  : the family norms a_A(W), a_A(B), a_A(V) only: times f (SL_AAC); SL_SCH=1 Schur by levels with the
                          column count of the same-level part (entries <= its row sum); SL_SCH=2 the same with the l^2 over
                          the fields Z of the recovery and Cauchy-Schwarz over the deleted letter (per-letter bound).
    SL_K1L2=1           : the same-level part of alpha in k_1 in l^2 over the fields Z (a single row): divided by sqrt 7.
P16 SL_KRS=f            : the recovery entry times f (L4: k_rec in C_P and s_*'s term; L6: ent1, ent2 = M^(m) entries).
P17 SL_NWF=1            : the n rule without the domination requirement of lem:tl5-hfj-conv (any n per point).
"""
import hashlib
OUT_ = 'levelL_new.py'
src = open('levelK_c0793d46.py').read()
assert hashlib.md5(src.encode()).hexdigest().startswith('c0793d46')
def rep(old, new, count=1):
    global src
    assert src.count(old) == count, (old[:80], src.count(old))
    src = src.replace(old, new)

# globals
rep("""MULT1 = len(sys.argv) > 6 and sys.argv[6] == 'm1'     # G0b's same-level count (one term per word) for the attribution
""", """MULT1 = len(sys.argv) > 6 and sys.argv[6] == 'm1'     # G0b's same-level count (one term per word) for the attribution
_sl = os.environ.get('SL_DG', ''); SL_DG = tuple(float(v_) for v_ in _sl.split(',')) if _sl else None   # SCOPE-L P13
SL_AAS = float(os.environ.get('SL_AAS', '1')); SL_AAC = float(os.environ.get('SL_AAC', '1')); SL_SCH = int(os.environ.get('SL_SCH', '0'))
SL_K1L2 = os.environ.get('SL_K1L2', '0') == '1'; SL_KRS = float(os.environ.get('SL_KRS', '1')); SL_NWF = os.environ.get('SL_NWF', '0') == '1'
SLSB = {}
""")
# P14: the couplings scaled
rep("""    COUPL_AL[0] = al
""", """    if SL_AAS != 1.0:                                                     # SCOPE-L P14
        a = [SL_AAS * a_ for a_ in a]; al = [[SL_AAS * x_ for x_ in r_] for r_ in al]
    COUPL_AL[0] = al
""")
# P15: the same-level part and the rest of alpha; k_1 with l^2 over Z; the family norms
rep("""        ALM = {}; ALM2 = {}
""", """        ALM = {}; ALM2 = {}; SLT = {}; SLL = {}; SLT2 = {}; SLL2 = {}
""")
rep("""            sq = math.sqrt(nu); alphm = []
            for j in range(N):
                cand = [sum(nu ** ((jp + 1 - jj) / 2) * al[jp][jj] for jj in range(jp + 1)) for jp in range(j + 1)]
                alphm.append(SQ(2) * np.max(np.array(cand), axis=0))
            ALM[nu] = alphm[N - 1]; ALM2[nu] = alphm[min(2, N - 1)]
""", """            sq = math.sqrt(nu); alphm = []; alphk = []
            for j in range(N):
                cand = [sum(nu ** ((jp + 1 - jj) / 2) * al[jp][jj] for jj in range(jp + 1)) for jp in range(j + 1)]
                alphm.append(SQ(2) * np.max(np.array(cand), axis=0))
                if SL_K1L2:                                                   # SCOPE-L: the same-level part of one row in l^2 over Z
                    candk = [c_ - (1 - 1 / SQ(7)) * nu ** 0.5 * al[jp][jp] for jp, c_ in enumerate(cand)]
                    alphk.append(SQ(2) * np.max(np.array(candk), axis=0))
            ALM[nu] = alphm[N - 1]; ALM2[nu] = alphm[min(2, N - 1)]
            for jm_, DT_, DL_ in ((N - 1, SLT, SLL), (min(2, N - 1), SLT2, SLL2)):   # SCOPE-L: same-level part per row length; the rest
                DT_[nu] = [nu ** 0.5 * al[jp][jp] for jp in range(jm_ + 1)]
                DL_[nu] = np.max(np.array([sum((nu ** ((jp + 1 - jj) / 2) * al[jp][jj] for jj in range(jp)), 0 * al[0][0]) for jp in range(jm_ + 1)]), axis=0)
            if SL_K1L2:
                alphm = alphk
""")
rep("""        K1M = {nu: k1weighted(nu) for nu in NUS}
""", """        K1M = {nu: k1weighted(nu) for nu in NUS}
        SLA = {}
        def aAf(mu_, n_, fam2=False):                                     # SCOPE-L P15: a_A of a family (n words; fam2: V_2)
            if fam2:
                old_ = SQ(49 / 2) * ALM2[mu_]; DT_, DL_, nn_, mt_ = SLT2[mu_], SLL2[mu_], 49, 14
            else:
                old_ = SQ(43 * n_ / 2) * ALM[mu_]; DT_, DL_, nn_ = SLT[mu_], SLL[mu_], 43 * n_
                b_ = int(round(math.log(n_) / math.log(7))) if n_ > 1 else 1
                mt_ = 12 + (N - 3) if n_ == 1 else 12 + 7 * b_          # one word: k in B at most |B| <= N - 3 times (repeated letters)
            if SL_SCH == 0:
                return SL_AAC * old_
            if SL_SCH == 1:
                top_ = SQ(mt_) * np.max(np.array(DT_), axis=0)
            else:
                top_ = np.max(np.array([DT_[jp] * SQ(mt_ / (7 * jp)) for jp in range(1, len(DT_))]), axis=0)
            new_ = np.minimum(old_, top_ + SQ(nn_) * DL_)
            k_ = (mu_, n_, fam2)
            if k_ not in SLA:
                SLA[k_] = dict(new_over_old_max=float(np.max(new_ / old_)), new_over_old_med=float(np.median(new_ / old_)), top_share_med=float(np.median(SQ(nn_) * np.max(np.array(DT_), axis=0) / old_)))
            return SL_AAC * new_
""")
rep("SQ(43 * n / 2) * ALM[mu]", "aAf(mu, n)", 3)
rep("SQ(49 / 2) * ALM2[mu]", "aAf(mu, 49, True)", 3)
# P16: the recovery entry scaled
rep("""                    d['CP'] = fx * np.maximum.reduce([CP0v, C1, krec]); d['CPr']""",
"""                    krec = SL_KRS * krec                                                 # SCOPE-L P16
                    d['CP'] = fx * np.maximum.reduce([CP0v, C1, krec]); d['CPr']""")
rep("""                                ent1, ent2 = Mn(mP), Mn(N - 4)
""", """                                ent1, ent2 = Mn(mP), Mn(N - 4)
                                ent1, ent2 = SL_KRS * ent1, SL_KRS * ent2                   # SCOPE-L P16
""")
# P17: the n rule without domination
rep("bestJ_ = np.full_like(zl, np.inf);", "bestJ_ = (np.zeros_like(zl) if SL_NWF else np.full_like(zl, np.inf));")
rep("            m_ = dom_ & (J_ < bestJ_)\n", "            m_ = (J_ < bestJ_) if SL_NWF else (dom_ & (J_ < bestJ_))\n")
# P13: per sb, keep what S_F is made of
rep("""                THP = {}
""", """                THP = {}
                if SL_DG is not None:                                            # SCOPE-L P13
                    SLSB[sb] = dict(kB=kB, g1=g1, aD=(aD if DWS else None), bD=(bDw[''] if DWS else None), Bm=Bm, sbv=sb,
                                    bDt=([mu ** ((N - jj) / 2) * qq[N][jj] * 7 ** (jj / 2) * (csm[jj] - cD[jj] + 1) for jj in range(N + 1)] if DWS else None))   # P13b
""")
rep("""                LSUP = {x: (np.log(XC[x]['CsW']).reshape(sh) - N / 2 * math.log(mu) + lef).max() for x in XL}
""", """                LSUP = {x: (np.log(XC[x]['CsW']).reshape(sh) - N / 2 * math.log(mu) + lef).max() for x in XL}
                if SL_DG is not None and abs(mu - SL_DG[0]) <= 1e-6 * mu and abs(t1 - SL_DG[1]) <= 2e-3 * SL_DG[1] and abs(t2 - SL_DG[2]) <= 2e-3 * SL_DG[2]:
                    try:                                                             # SCOPE-L P13: S_F term by term
                        LN_ = math.log(10); sbt_ = min(SLSB, key=lambda s__: abs(math.log(s__) - math.log(SL_DG[3]))); xt_ = min(XL, key=lambda x__: abs(x__ - SL_DG[4]))
                        dd_ = XC[xt_]; SB_ = SLSB[sbt_]; e_ = [p_ for p_ in PRE if p_['sb'] == sbt_][0]['XA'][xt_]
                        assert SB_['aD'] is not None, 'P13 needs the K^D form'
                        shp_ = e_['ao'].shape; B_ = lambda a_: np.broadcast_to(np.asarray(a_, dtype=float), shp_)
                        en_ = [B_(a_) for a_ in dd_.get('ent1', dd_['ent'])]; CP_ = B_(dd_['CP']); fx_ = CP_ / np.maximum.reduce(en_)
                        kA_ = B_(dd_['kA']); C0_ = B_(CP0v); aD_ = [B_(a_) for a_ in SB_['aD']]; bD_ = [B_(a_) for a_ in SB_['bD']]; kB_ = B_(SB_['kB'])
                        def sfp_(ao_, ai_):
                            lo_ = -1.5 * math.log(mu) + logtrap((np.log(ao_).reshape(sh) + lef).max(axis=(1, 2)), uu)
                            li_ = -1.5 * math.log(mu) + logtrap((np.log(ai_).reshape(sh) + lef).max(axis=(0, 2)), vv)
                            return [lo_ / LN_, li_ / LN_, logadd(lo_, li_) / LN_]
                        def var_(CPv, kBv=None, aon=1.0, bon=1.0, fo2=None, fi2=None, lin=1.0, nl=1.0):
                            kBv = kB_ if kBv is None else kBv
                            KKv = np.maximum(C0_ * kA_, CPv * kBv)
                            KDv = np.sqrt(sum((aon * aD_[j_] * CPv + bon * bD_[j_] * KKv) ** 2 for j_ in range(N + 1)))
                            fo2 = f2o if fo2 is None else fo2; fi2 = f2i if fi2 is None else fi2
                            return sfp_(lin * f0 * CPv + nl * fo2 * KDv, lin * f1 * CPv + nl * fi2 * KDv), KDv
                        base_, KD_ = var_(CP_)
                        V_ = dict(rec=sfp_(e_['ao'], e_['ai']), base=base_, no_krec=var_(fx_ * np.maximum(en_[0], en_[1]))[0])
                        for i_, nm_ in enumerate(('CP0', 'C1', 'krec')):
                            V_['only_' + nm_] = var_(fx_ * en_[i_])[0]
                        V_.update(fx1=var_(CP_ / fx_)[0], aD0=var_(CP_, aon=0.0)[0], bD0=var_(CP_, bon=0.0)[0], kB_g1=var_(CP_, kBv=B_(SB_['g1']))[0],
                                  f2_chapter=var_(CP_, fo2=f2old, fi2=f2old)[0], lin0=var_(CP_, lin=0.0)[0], nl0=var_(CP_, nl=0.0)[0],
                                  KK_lead=float(np.mean(C0_ * kA_ >= CP_ * kB_)))
                        ao_, ai_ = e_['ao'], e_['ai']; lefb_ = np.broadcast_to(lef, sh).ravel()
                        Ao_ = np.log(ao_).reshape(sh) + lef; Ai_ = np.log(ai_).reshape(sh) + lef
                        go_ = Ao_.max(axis=(1, 2)); gi_ = Ai_.max(axis=(0, 2))
                        ivo_, ixo_ = np.unravel_index(Ao_.reshape(sh[0], -1).argmax(axis=1), (sh[1], sh[2]))
                        iui_, ixi_ = np.unravel_index(np.transpose(Ai_, (1, 0, 2)).reshape(sh[1], -1).argmax(axis=1), (sh[0], sh[2]))
                        def prof_(g_, x_):
                            w_ = np.exp(g_ - g_.max()); cw_ = np.concatenate([[0.0], np.cumsum(0.5 * (w_[1:] + w_[:-1]) * np.diff(x_))]); cw_ = cw_ / cw_[-1]
                            return dict(peak=float(x_[int(np.argmax(g_))]), q10=float(np.interp(0.1, cw_, x_)), q50=float(np.interp(0.5, cw_, x_)),
                                        q90=float(np.interp(0.9, cw_, x_)), lo=float(x_[0]), hi=float(x_[-1]), n=int(len(x_)), dyn=float((g_.max() - g_.min()) / LN_))
                        PAT_ = dict(o=dict(prof=prof_(go_, uu), v_last=float((ivo_ == sh[1] - 1).mean()), v_first=float((ivo_ == 0).mean()),
                                           v_at_peak=float(vv[ivo_[int(np.argmax(go_))]]), x_hist=np.bincount(ixo_, minlength=sh[2]).tolist()),
                                    i=dict(prof=prof_(gi_, vv), u_last=float((iui_ == sh[0] - 1).mean()), u_first=float((iui_ == 0).mean()),
                                           u_at_peak=float(uu[iui_[int(np.argmax(gi_))]]), x_hist=np.bincount(ixi_, minlength=sh[2]).tolist()),
                                    sh=list(sh))
                        al_ = COUPL_AL[0]
                        def pt_(f_):
                            g_ = lambda a_: float(np.log10(np.broadcast_to(np.asarray(a_, dtype=float), shp_).ravel()[f_]))
                            iu_, iv_, ix_ = np.unravel_index(f_, sh)
                            ev_ = [g_(a_) for a_ in en_]; o_ = sorted(range(3), key=lambda k_: -ev_[k_])
                            KKf_ = float(np.maximum(C0_ * kA_, CP_ * kB_).ravel()[f_]); CPf_ = float(CP_.ravel()[f_])
                            tj_ = [float(aD_[j_].ravel()[f_] * CPf_ + bD_[j_].ravel()[f_] * KKf_) / CPf_ for j_ in range(N + 1)]
                            out_ = dict(u=float(uu[iu_]), v=float(vv[iv_]), ix=int(ix_), lef=float(lefb_[f_] / LN_), CP=g_(CP_), ent=ev_, lead=o_[0], margin=ev_[o_[0]] - ev_[o_[1]],
                                        fx=g_(fx_), f0=g_(f0 * np.ones(shp_)), f1=g_(f1 * np.ones(shp_)), f2o=g_(f2o * np.ones(shp_)), f2i=g_(f2i * np.ones(shp_)),
                                        f2ch=g_(f2old * np.ones(shp_)), gD=g_(KD_ / CP_), tj=[math.log10(max(t_, 1e-300)) for t_ in tj_],
                                        aDp=math.log10(max(1e-300, math.sqrt(sum((float(aD_[j_].ravel()[f_])) ** 2 for j_ in range(N + 1))))),
                                        bDp=math.log10(max(1e-300, math.sqrt(sum((float(bD_[j_].ravel()[f_]) * KKf_ / CPf_) ** 2 for j_ in range(N + 1))))),
                                        kB=g_(kB_), KK_over_CP=math.log10(KKf_ / CPf_))
                            try:                                                         # P13b: the parts of c^nat_N at the point (eq:tl5-hfs-cn)
                                Bm_ = SB_['Bm']; n_ = N; fb2_ = lambda a_: float(np.broadcast_to(np.asarray(a_, dtype=float), shp_).ravel()[f_])
                                pA_ = C2.S(n_, 4, [Bm_.lm, None, Bm_.lm, Bm_.b2]) - 1
                                pB_ = 5 * C2.S(n_, 5, [Bm_.lm, None, Bm_.lm, Bm_.R, None])
                                pC_ = 16 * C2.S(n_, 4, [Bm_.lh, Bm_.lh, Bm_.b1, Bm_.b1])
                                pD_ = 16 * sum(m_ * Bm_.lh(c_[0]) * Bm_.lh(c_[1]) for c_, m_ in CG.comps(n_, 4))
                                pE_ = SB_['sbv'] * C2.c3(n_, Bm_)
                                out_['cparts'] = dict(A_b2=fb2_(pA_), B_R=fb2_(pB_), C_b1b1=fb2_(pC_), D_typeD=fb2_(pD_), E_cubic=fb2_(pE_),
                                                      lam=[fb2_(Bm_.lm(k_)) for k_ in range(n_ + 1)], LRk=[fb2_(Bm_.R(k_)) for k_ in range(n_ + 1)],
                                                      b1=[fb2_(Bm_.b1(k_)) for k_ in range(n_ + 1)], b2=[fb2_(Bm_.b2(k_)) for k_ in range(n_ + 1)],
                                                      bDt=[fb2_(t_) for t_ in SB_['bDt']])
                            except Exception as e__:
                                out_['cparts_err'] = repr(e__)
                            try:
                                jm_ = N - 1; fb_ = lambda a_: float(np.broadcast_to(np.asarray(a_, dtype=float), shp_).ravel()[f_])
                                rows_ = [[fb_(mu ** ((jp + 1 - jj) / 2) * al_[jp][jj]) for jj in range(jp + 1)] for jp in range(jm_ + 1)]
                                out_['al_rows'] = rows_; out_['ALM'] = fb_(ALM[mu]); out_['row_argmax'] = int(np.argmax([sum(r_) for r_ in rows_]))
                                out_['top_share'] = rows_[out_['row_argmax']][-1] / max(sum(rows_[out_['row_argmax']]), 1e-300)
                            except Exception as e__:
                                out_['al_err'] = repr(e__)
                            return out_
                        fo_ = int(np.ravel_multi_index((int(np.argmax(go_)), int(ivo_[int(np.argmax(go_))])), (sh[0], sh[1]))) * sh[2] + int(ixo_[int(np.argmax(go_))])
                        fi_ = int(np.ravel_multi_index((int(iui_[int(np.argmax(gi_))]), int(np.argmax(gi_))), (sh[0], sh[1]))) * sh[2] + int(ixi_[int(np.argmax(gi_))])
                        CsW_ = B_(dd_['CsW']); fs_ = int(np.argmax(np.log(CsW_).ravel() + lefb_)); fk_ = int(np.argmax(np.log(en_[2]).ravel() + lefb_))
                        fc_ = int(np.argmax(np.log(en_[1]).ravel() + lefb_))
                        row.setdefault('sl_dg', {})['%d|%g|%g|%g|%g|%g' % (N, mu, t1, t2, sbt_, xt_)] = dict(
                            V=V_, pat=PAT_, pts=dict(o_peak=pt_(fo_), i_peak=pt_(fi_), s_sup=pt_(fs_), krec_sup=pt_(fk_), C1_sup=pt_(fc_)),
                            lsupW=float(LSUP[xt_] / LN_), lent_sup=[float(((np.log(a_).ravel() + lefb_).max() - N / 2 * math.log(mu)) / LN_) for a_ in en_],
                            SLA={'%g|%s|%s' % k_: v_ for k_, v_ in SLA.items()})
                        print('[SL] P13 at mu %g t1 %g t2 %g sb %g x %g: S_F o/i/tot %s; rec %s' % (mu, t1, t2, sbt_, xt_, ['%.3f' % z_ for z_ in V_['base']], ['%.3f' % z_ for z_ in V_['rec']]), flush=True)
                    except Exception as e_:
                        import traceback
                        row.setdefault('sl_dg_err', []).append(traceback.format_exc()[-1500:])
                        print('[SL] P13 error %r' % (e_,), flush=True)
""")
# record the switches and the family-norm ratios
rep("""        row.setdefault('patt', {})['%d' % N] = {'%g' % m: v for m, v in PATT.items()}
""", """        row.setdefault('patt', {})['%d' % N] = {'%g' % m: v for m, v in PATT.items()}
        row.setdefault('sla', {})['%d' % N] = {'%g|%s|%s' % k_: v_ for k_, v_ in SLA.items()}      # SCOPE-L P15
""")
rep("""    res['%.2f' % ust] = row
""", """    row['sl'] = dict(env={k_: os.environ.get(k_) for k_ in ('SL_DG', 'SL_AAS', 'SL_AAC', 'SL_SCH', 'SL_K1L2', 'SL_KRS', 'SL_NWF')})
    res['%.2f' % ust] = row
""")
open(OUT_, 'w').write(src)
print('levelL.py', hashlib.md5(src.encode()).hexdigest())
