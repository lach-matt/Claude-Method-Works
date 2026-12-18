"""G0n: patch the G0m tail (thm:tl5-hfp) into thm:tl5-hfu (P-GRD11, b9d0f611): S_M, r_M, eps_M with the weights, the leaf
constant and the families of words at level four. G0N_U=0 keeps the G0m code path. Each replacement must match once."""
B = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/'
src = open(B + 'g0m/levelP_tail.py').read()
R = []
def rep(old, new):
    assert src.count(old) == 1, (src.count(old), old[:90])
    R.append((old, new))

# flags; q_4
rep("""    SMQ = os.environ.get('G0M_SMQ', '0') == '1'                   # hypothetical: S_M with the weighted constants as well (its E_g part x q)""",
    """    SMQ = os.environ.get('G0M_SMQ', '0') == '1'                   # hypothetical: S_M with the weighted constants as well (its E_g part x q)
    UON = PON and os.environ.get('G0N_U', '1') == '1'             # thm:tl5-hfu (P-GRD11): S_M^u, r_M^u, eps_M^u
    CAPF = float(os.environ.get('G0N_CAPF', '1'))                 # hypothetical: the cap s_(theta,v) times CAPF""")
rep("""            QY[(mu_, s_)] = (math.sqrt(ceq.C2(2, y0_, y1_, 80000) / CSH[2]), math.sqrt(ceq.C2(3, y0_, y1_, 80000) / CSH[3]))""",
    """            QY[(mu_, s_)] = (math.sqrt(ceq.C2(2, y0_, y1_, 80000) / CSH[2]), math.sqrt(ceq.C2(3, y0_, y1_, 80000) / CSH[3]),
                             math.sqrt(ceq.C2(4, y0_, y1_, 80000) / CSH[4]))""")
rep("""        q2_, q3_ = QY[(mu_, s_)]; y0_, y1_ = mu_ ** (-2 * s_), mu_ ** (-s_)""",
    """        q2_, q3_ = QY[(mu_, s_)][:2]; y0_, y1_ = mu_ ** (-2 * s_), mu_ ** (-s_)""")
rep("""            ALM[nu] = alphm[N - 1]""",
    """            ALM[nu] = alphm[N - 1]; ALM2[nu] = alphm[min(2, N - 1)]""")
rep("""        ALM = {}
""", """        ALM = {}; ALM2 = {}
""")
# the constants of def:tl5-hfu-constants, per (mu, x), at y = 1 (the factors q_3, q_4, T and mu/nu are applied per row)
rep("""                    d['X1'] = np.sqrt(FQ['px3'] * (1 + w1t)); d['X2'] = np.sqrt(FQ['px4h']) * (SQ(602) * lamt + np.sqrt(2 * w2t)); d['X2p'] = np.sqrt(FQ['px4h']) * SQ(602) * sig_x
                    d['Y1'] = np.sqrt(FQ['t3']) * (1 + 7 * lamt2); d['Y1p'] = 7 * np.sqrt(FQ['t3']) * sig_x""",
    """                    d['X1'] = np.sqrt(FQ['px3'] * (1 + w1t)); d['X2'] = np.sqrt(FQ['px4h']) * (SQ(602) * lamt + np.sqrt(2 * w2t)); d['X2p'] = np.sqrt(FQ['px4h']) * SQ(602) * sig_x
                    d['Y1'] = np.sqrt(FQ['t3']) * (1 + 7 * lamt2); d['Y1p'] = 7 * np.sqrt(FQ['t3']) * sig_x
                    if UON:
                        lG, lJG = lDJ(mu, x, 7); lGam = face(lG + lJG)                    # [l(V_Gamma)]_t = the k-term of C_1^Gamma
                        l2 = face(KSK + sq * (KSK * DZP + RS) + FA * SQ(49 / 2) * ALM2[mu] + 7 * x * (k1m[2] + 2) / (1 - x))   # [l(V_2)]_t
                        d['X1u'] = np.sqrt(FQ['px3'] / 2) * (1 + np.sqrt(w1t))                # / q_3
                        d['X2u'] = np.sqrt(FQ['px4h']) * (lGam + sq * np.sqrt(w2t))            # / q_4
                        d['X2pu'] = SQ(301) * np.sqrt(FQ['px4h']) * sig_x                       # / (q_4 T (mu/nu)^2)
                        d['Y1u'] = np.sqrt(mu * FQ['t30'] + FQ['t31'] * l2 ** 2)
                        d['Y1pu'] = 7 * np.sqrt(FQ['t31']) * sig_x                              # / (mu/nu)^(3/2)
                        if x == XD:
                            PATT[mu].update(X1u_over_X1=float(np.log10((d['X1u'] / d['X1']).max())), X2u_over_X2=float(np.log10((d['X2u'] / d['X2']).max())),
                                            Y1u_over_Y1=float(np.log10((d['Y1u'] / d['Y1']).max())), lGam=float(lGam.max()), l2=float(l2.max()),
                                            lamt_602=float((SQ(602) * lamt).max()), lamt2_7=float((1 + 7 * lamt2).max()), t31_over_t3=float(np.log10((FQ['t31'] / FQ['t3']).max())))""")
rep("""            FQ = dict(px3=12 * CE[3] * FR[3] ** 2 * F4['x3'], px4h=6 * CE[4] * FR[4] ** 2 * F4['x4'], t3=F4['t3'], t2=F4['t2'], v6=F4['v6'], v4=F4['v4'])""",
    """            FQ = dict(px3=12 * CE[3] * FR[3] ** 2 * F4['x3'], px4h=6 * CE[4] * FR[4] ** 2 * F4['x4'], t3=F4['t3'], t2=F4['t2'], v6=F4['v6'], v4=F4['v4'],
                      t30=F4['t30'], t31=F4['t31'])""")
# the XA entries
rep("""                            e['EMi'] = wE * cMq2 * dd['X2p'] * Y2pp""",
    """                            e['EMi'] = wE * cMq2 * dd['X2p'] * Y2pp
                            if UON:
                                e['SMu'] = (wS * cMq1 * dd['X1u'] * dd['Y1u'], wS * cMq2 * dd['X2u'] * Y2)            # x q_3, x q_4
                                e['RMRu'] = (wR * cMq1 * dd['X1u'] * dd['Y1pu'], wR * cMq2 * dd['X2pu'] * Y2)        # x q_3 (mu/nu)^1.5, x q_4 T (mu/nu)^2
                                e['RM0u'] = (wR * cMq1 * dd['X1u'] * Y1pp, wR * cMq2 * dd['X2u'] * Y2pp)            # x mu^1.5 q_3, x mu^1.5 q_4
                                e['EMu'] = wE * cMq2 * dd['X2pu'] * Y2pp                                             # x q_4 T (mu/nu)^2 mu^1.5""")
rep("""                        cache[keyS] = (lSF, lSM, rMr, rM0, eMc, lStot, e['Rrho'], e['R0'])""",
    """                        cache[keyS] = (lSF, lSM, rMr, rM0, eMc, lStot, e['Rrho'], e['R0'])
                        if UON:
                            cacheU[keyS] = e""")
rep("""                cache = {}""", """                cache = {}; cacheU = {}""")
rep("""                        lSF = lSF0 + math.log(qm_); lSMq = (lSM0 + math.log(qm_) if SMQ else lSM0) if lSM0 is not None else None
                        lSM = lSMq; lStot = logadd(lSF, lSM) if lSM is not None else lSF""",
    """                        lSF = lSF0 + math.log(qm_); lSMq = (lSM0 + math.log(qm_) if SMQ else lSM0) if lSM0 is not None else None
                        lSM = lSMq
                        if UON and N == 4:                                              # S_M^u, r_M^u, eps_M^u (eq:tl5-hfu-constants)
                            eU = cacheU[keyS]; q2u, q3u, q4u = QY[(mu, s_)]; nu_ = P['nu']; rmn = mu / nu_
                            Tq = math.sqrt((nu_ ** 2 * mu ** (-2 * s_) + 6 * nu_ * mu ** (-s_) + 36) / 43)
                            lSM = -1.5 * math.log(mu) + logtrap(ephi_t + np.log(q3u * eU['SMu'][0] + q4u * eU['SMu'][1]), uu)
                            rMr = mu ** -1.5 * math.exp(logtrap(ephi_t + np.log(q3u * rmn ** 1.5 * eU['RMRu'][0] + q4u * Tq * rmn ** 2 * eU['RMRu'][1]), uu))
                            rM0 = math.exp(logtrap(ephi_t + np.log(q3u * eU['RM0u'][0] + q4u * eU['RM0u'][1]), uu))
                            eMc = q4u * Tq * rmn ** 2 * math.exp(logtrap(ephi_t + np.log(eU['EMu']), uu))
                        lStot = logadd(lSF, lSM) if lSM is not None else lSF""")
rep("""                capv = min(t1 * c1coef, t2 * c2coef)""",
    """                capv = CAPF * min(t1 * c1coef, t2 * c2coef)""")
# c^nat diagnostics
rep("""                csm = [C2.c2(n, Bm) + sb * C2.c3(n, Bm) for n in range(N + 1)]""",
    """                csm = [C2.c2(n, Bm) + sb * C2.c3(n, Bm) for n in range(N + 1)]
                row.setdefault('csm', {}).setdefault('%d' % N, {})['%g|%g' % (mu, sb)] = [[float(np.min(c_)), float(np.median(c_)), float(np.max(c_))] for c_ in csm]""")
for o, n in R:
    src = src.replace(o, n)
open(B + 'g0n/levelU_tail.py', 'w').write(src)
# the mid: t_(3,0), t_(3,1) of lem:tl5-hfu-face from the integrand of t_3, with face4opt's weights
mid = open(B + 'g0l/levelZ_mid.py').read()
o = """        out = {k_: np.zeros(nu) for k_ in ('x3', 'x4', 'mt', 't3', 't2', 'v6', 'v4', 'kf')}"""
assert mid.count(o) == 1
mid = mid.replace(o, """        out = {k_: np.zeros(nu) for k_ in ('x3', 'x4', 'mt', 't3', 't2', 'v6', 'v4', 'kf', 't30', 't31')}
        A30 = RS_(1 + 18 * Ddg ** 2); A31 = RS_(2 * dgam ** 2)""")
o = """            out['v6'][a] = np.exp(3 * lmx.max()); out['v4'][a] = np.exp(2 * lmx.max()); out['kf'][a] = np.exp(0.5 * (lmx.max() - lmn.min()))"""
assert mid.count(o) == 1
mid = mid.replace(o, o + """
            out['t30'][a] = np.exp((3 * lmx + np.log(R3[a] * A30[a])).max()); out['t31'][a] = np.exp((3 * lmx + np.log(R3[a] * A31[a])).max())""")
open(B + 'g0n/levelU_mid.py', 'w').write(mid)
print('patched', len(R))
