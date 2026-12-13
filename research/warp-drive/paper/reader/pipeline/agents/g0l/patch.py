"""G0l: patch the G0k tail (thm:tl5-hfy) into thm:tl5-hfz (P-GRD9, d8914603). Each replacement must match exactly once."""
import sys
src = open('levelZ_tail.py').read()
R = []
def rep(old, new):
    n = src.count(old)
    assert n == 1, (n, old[:80])
    R.append((old, new))

# 0. grids from the environment (finer x levels; t1 floor)
rep("""        t1m = max(1e-3, min(0.95, t2 * c2coef / c1coef))""",
    """        t1m = max(float(os.environ.get('G0L_T1F', '1e-3')), min(0.95, t2 * c2coef / c1coef))""")

# 1. the constants with index z (def:tl5-hfz-constants), parametrised so that G0L_Z=0 is thm:tl5-hfy exactly
rep("""        Kz = K0 * SQ(7) * (3 * DZ1 + 2 * DZ2)
        alph = [SQ(2) * np.max(np.array(a[:j + 1]), axis=0) for j in range(N)]
        k1j = [1.2 * (K0 + Kz + r0 + (4 / 3) * alph[j]) for j in range(N)]
        k1 = k1j[N - 1]
        q1 = np.max(np.array(b[:N]), axis=0); k2 = 1.6 * q1""",
    """        Kz = K0 * SQ(7) * (3 * DZ1 + 2 * DZ2)
        alph = [SQ(2) * np.max(np.array(a[:j + 1]), axis=0) for j in range(N)]
        k1j_old = [1.2 * (K0 + Kz + r0 + (4 / 3) * alph[j]) for j in range(N)]
        # ---- G0l: P-GRD9 (sec:tl5-hfz) ----
        HMAX = min(float(cstar * KAP / 2), max(min(t1_ * c1coef, t2_ * c2coef) for (t1_, t2_) in PAIRS))   # >= s1^v in every row
        if ZON:
            KS = math.sqrt(1 + (2 + SQ(2) * HMAX) ** 2 / (1 - HMAX) ** 2); FH = 1 / (1 - HMAX)          # k_sharp(h), (1 - h)^-1
            RS = FH * (2 * ex['Rc'] + ex['C1']); FA = FH; F2 = FH; CRC = 2.0                         # r_sharp/(1 - h); 2 (k2^z)^2
        else:
            KS = 1.2 * (SQ(3) + 8 / 3); RS = 1.2 * r0; FA = 1.6; F2 = 1.6; CRC = 8.0
        KSK = KS * Krec; DZf = SQ(7) * (3 * DZ1 + 2 * DZ2)
        k1j = [KSK * (1 + DZf) + RS + FA * alph[j] for j in range(N)]
        k1 = k1j[N - 1]
        q1 = np.max(np.array(b[:N]), axis=0); k2 = F2 * q1""")

rep("""            return [1.2 * (K0 + sq * Kz + sq * r0 + (4 / 3) * alphm[j]) for j in range(N)]
        K1M = {nu: k1weighted(nu) for nu in NUS}""",
    """            ALM[nu] = alphm[N - 1]
            return [KSK * (1 + sq * DZf) + sq * RS + FA * alphm[j] for j in range(N)]
        def k1weighted_old(nu):
            sq = math.sqrt(nu)
            return 1.2 * (K0 + sq * Kz + sq * r0 + (4 / 3) * ALM[nu])
        ALM = {}
        K1M = {nu: k1weighted(nu) for nu in NUS}
        K1O = {nu: k1weighted_old(nu) for nu in NUS}""")

# 2. C_1^z (eq:tl5-hfz-c1): l = l0 + sqrt(43) x^z (k1^z + 2)/(1 - x^z), 2|dg|^2 in place of 4|dg|^2
rep("""        XL = sorted(set([0.0, 1e-3, 3e-3, 0.01, 0.03, 0.1, 0.25] + ([XFIX] if XFIX is not None else [])))""",
    """        XL = sorted(set([float(s_) for s_ in os.environ.get('G0L_XL', '0,0.005,0.01,0.02,0.03,0.04,0.05,0.06,0.07,0.08,0.09,0.1,0.12,0.14,0.17,0.25').split(',')] + ([XFIX] if XFIX is not None else [])))""")

rep("""        ex1 = [RSr(np.log(g1f(L2M[mu], K1M[mu][N - 1]))) for mu in MUS] + [RSr(np.log(g1x(mu, K1M[mu][N - 1]))) for mu in MUS]
        YIDX = {}
        for mu in MUS:
            for x in XL:
                YIDX[(mu, x)] = len(ex1); ex1.append(RSr(np.log(g1y(mu, K1M[mu][N - 1], x))))
        lW_C1, lF_C1, lFx_C1, lkf_C1, ed3 = faceopt(6, RSr(np.log(g1f(L2, k1))), 'past', ex1)
        C1S = float(os.environ.get('G0I_C1S', '1'))
        C1Y = {k_: C1S * np.sqrt(6 * CE[3] * np.exp(lW_C1 + rep(lFx_C1[i_]))) for k_, i_ in YIDX.items()}""",
    """        def ell_z(mu, x, nw):
            l0 = K1M[mu][N - 1] + (AAF - 1) * FA * ALM[mu]                      # l0: a_A <= AAF alpha_A^(N-1,mu) (lem:tl5-hfz-words (a))
            if NL2:
                return (l0 + 2 * SQ(nw) * x) / (1 - x)                           # hypothetical: the nonlinear part absorbed over the words
            return l0 + SQ(nw) * x * (K1M[mu][N - 1] + 2) / (1 - x)
        def g1z(mu, x, nw=43):
            wp = wpr(mu); ell = ell_z(mu, x, nw)
            return R ** -3 * kk2 * ((1 + 18 * Ddg ** 2) * (1 + np.sqrt(wp)) ** 2 + 2 * dgam ** 2 * (ell + np.sqrt(2 * wp)) ** 2)
        def g1yold(mu, x):
            wp = wpr(mu); term = SQ(43) * (K1O[mu] + 2 * x) / (1 - x)
            return R ** -3 * kk2 * ((1 + 18 * Ddg ** 2) * (1 + np.sqrt(wp)) ** 2 + 4 * dgam ** 2 * (term + np.sqrt(2 * wp)) ** 2)
        gC1 = (lambda mu, x, nw=43: g1z(mu, x, nw)) if ZON else (lambda mu, x, nw=43: g1y(mu, K1M[mu][N - 1], x))
        ex1 = [RSr(np.log(g1f(L2M[mu], K1M[mu][N - 1]))) for mu in MUS] + [RSr(np.log(g1x(mu, K1M[mu][N - 1]))) for mu in MUS]
        YIDX, YIDX3, YIDXo = {}, {}, {}
        XD = min(XL, key=lambda x_: abs(x_ - 0.05))                               # diagnostic level
        for mu in MUS:
            for x in XL:
                YIDX[(mu, x)] = len(ex1); ex1.append(RSr(np.log(gC1(mu, x))))
                if W301:
                    YIDX3[(mu, x)] = len(ex1); ex1.append(RSr(np.log(gC1(mu, x, 301))))
            xo = min(0.25, 1.6 * (1 - HMAX) * XD)
            YIDXo[mu] = len(ex1); ex1.append(RSr(np.log(g1yold(mu, xo))))
        lW_C1, lF_C1, lFx_C1, lkf_C1, ed3 = faceopt(6, RSr(np.log(g1f(L2, k1))), 'past', ex1)
        C1S = float(os.environ.get('G0I_C1S', '1'))
        def c1pick(i_, alt):
            A_ = np.sqrt(6 * CE[3] * np.exp(lW_C1 + rep(lFx_C1[i_])))
            if alt is None:
                return A_
            lWb, lFxb = alt
            B_ = np.sqrt(6 * CE[3] * np.exp(lWb + rep(lFxb[i_])))
            m_ = A_.reshape(sh).max(axis=2) <= B_.reshape(sh).max(axis=2)           # per face, the better of the two weight choices
            return np.where(m_[:, :, None], A_.reshape(sh), B_.reshape(sh)).ravel()
        ALT = None
        if ZON and REOPT:
            mref = sorted(MUS)[len(MUS) // 2]
            lWb, _, lFxb, _, _ = faceopt(6, RSr(np.log(gC1(mref, XD))), 'past', ex1)   # weights optimised for C_1^z itself
            ALT = (lWb, lFxb)
        C1Y = {k_: C1S * c1pick(i_, ALT) for k_, i_ in YIDX.items()}
        C1Y3 = {k_: C1S * c1pick(i_, ALT) for k_, i_ in YIDX3.items()}
        C1Yo = {mu: c1pick(i_, None) for mu, i_ in YIDXo.items()}
        ZATT = {}
        for mu in MUS:
            wp = wpr(mu); ell = ell_z(mu, XD, 43)
            Tw = (1 + 18 * Ddg ** 2) * (1 + np.sqrt(wp)) ** 2; Tk = 2 * dgam ** 2 * (ell + np.sqrt(2 * wp)) ** 2; Tk0 = 2 * dgam ** 2 * ell ** 2
            itg = R ** -3 * kk2 * (Tw + Tk) * v2 ** 3
            ip = int(np.argmax(itg))
            ZATT[mu] = dict(C1z_over_C1x_max=float(np.log10(C1Y[(mu, XD)].max() / C1Yo[mu].max())), C1z_over_C1x_med=float(np.median(np.log10(C1Y[(mu, XD)] / C1Yo[mu]))),
                            C1z_over_CS=float(np.log10(C1Y[(mu, XD)].max() / CS_E.max())), share_k=float(Tk[ip] / (Tw[ip] + Tk[ip])), share_k0=float(Tk0[ip] / (Tw[ip] + Tk[ip])),
                            ell=float(ell[ip]), ell_max=float(ell.max()), k1z=float(K1M[mu][N - 1][ip]), k1old=float(K1O[mu][ip]), alpha=float(ALM[mu][ip]), alpha_max=float(ALM[mu].max()),
                            wp=float(wp[ip]), x=XD, KS=KS, FH=FA, HMAX=HMAX,
                            C1_301_over_43=(float(np.log10(C1Y3[(mu, XD)].max() / C1Y[(mu, XD)].max())) if W301 else None),
                            reopt_gain=(float(np.log10(C1Y[(mu, XD)].max() / np.sqrt(6 * CE[3] * np.exp(lW_C1 + rep(lFx_C1[YIDX[(mu, XD)]]))).max())) if ALT is not None else None))
        row.setdefault('zatt', {})['%d' % N] = {'%g' % m: v for m, v in ZATT.items()}
        print('[%s] u* %.2f N %d: C1^z/C1^x at x %.3g: %s; share_k %s; ell %s; k1z %s' % (TAG, ust, N, XD, ' '.join('%.2f' % ZATT[m]['C1z_over_C1x_max'] for m in MUS),
              ' '.join('%.2f' % ZATT[m]['share_k'] for m in MUS), ' '.join('%.2f' % ZATT[m]['ell'] for m in MUS), ' '.join('%.3f' % ZATT[m]['k1z'] for m in MUS)), flush=True)""")

# 3. the body: k_sharp K_rec and r_sharp/(1 - h) in krec; C_(1,rho)^z; the w301 hypothetical in krec only
rep("""                fx = 1 / (1 - x); C1 = C1Y[(mu, x)]; C1rx_ = C1rx / (2 * (1 - x))          # 2k2 -> k2/(1 - x) in C_(1,rho)""",
    """                fx = 1 / (1 - x); C1 = C1Y[(mu, x)]; C1rx_ = C1rx * SQ(CRC / 32) / (1 - x)    # C_(1,rho)^z: 2 (k2^z)^2/(1 - x^z)^2 (k2 = F2 q1 already)
                C1k = C1Y3[(mu, x)] / SQ(7) if W301 else C1                                 # hypothetical: the seven fields over the words (sqrt 301)""")
rep("""                    krec = 1.2 * (K0 * SQ(7) * (C1 + z1 * math.sqrt(mu) * C1 + z2 * mu * CSx) + mu * r0 * CSx)
                    krecr = 1.2 * K0 * SQ(7) * (1 + z1 * math.sqrt(mu)) * C1rx_
                    krec0 = 1.2 * (K0 * SQ(7) * ((1 + z1 * math.sqrt(mu)) * C10m + z2 * mu * C00x) + mu * r0 * C00x)""",
    """                    krec = KSK * SQ(7) * (C1k + z1 * math.sqrt(mu) * C1 + z2 * mu * CSx) + mu * RS * CSx
                    krecr = KSK * SQ(7) * (1 + z1 * math.sqrt(mu)) * C1rx_
                    krec0 = KSK * SQ(7) * ((1 + z1 * math.sqrt(mu)) * C10m + z2 * mu * C00x) + mu * RS * C00x
                    if x == XD:
                        lead = np.argmax(np.array([2 * CSx, C1, krec]), axis=0)
                        C1o = C1Yo[mu]; xo = min(0.25, 1.6 * (1 - HMAX) * XD)
                        krec_o = 1.2 * (K0 * SQ(7) * (C1o + z1 * math.sqrt(mu) * C1o + z2 * mu * CSx) + mu * r0 * CSx)
                        CPo = np.maximum.reduce([2 * CSx, C1o, krec_o]) / (1 - xo)
                        CPn = fx * np.maximum.reduce([2 * CSx, C1, krec])
                        ZATT[mu].update(CP_ratio_max=float(np.log10(CPn.max() / CPo.max())), CP_ratio_med=float(np.median(np.log10(CPn / CPo))),
                                        lead_frac=[float((lead == i_).mean()) for i_ in range(3)], krec_over_C1=float(np.log10(krec.max() / C1.max())),
                                        C1_over_2CS=float(np.log10(C1.max() / (2 * CSx).max())), CP_over_2CS=float(np.log10(CPn.max() / (2 * CSx).max())))""")

# 4. the row: x^z = s1 (5/8)(1 - s1)^-1 sup k3
rep("""                    xa = min(s1 * P['k3'], 0.25)""",
    """                    xa = min(s1 * P['k3'] * (0.625 / (1 - s1) if ZON else 1.0), 0.25)
                    assert xa <= max(XL) + 1e-12""")

# 5. flags, at the top of the section
rep("""    XFIX = float(os.environ['G0K_XFIX']) if os.environ.get('G0K_XFIX') else None""",
    """    XFIX = float(os.environ['G0K_XFIX']) if os.environ.get('G0K_XFIX') else None
    ZON = os.environ.get('G0L_Z', '1') == '1'                     # thm:tl5-hfz (else thm:tl5-hfy, G0k)
    REOPT = os.environ.get('G0L_REOPT', '1') == '1'               # also the face weights optimised for C_1^z (per face the better)
    W301 = os.environ.get('G0L_W301', '0') == '1'                 # hypothetical: sqrt 301 x^z, sqrt 7 only on rho and eta0 parts of krec
    NL2 = os.environ.get('G0L_NL2', '0') == '1'                   # hypothetical: the nonlinear part absorbed in l2 over the words
    AAF = float(os.environ.get('G0L_AA', repr(SQ(43 / 2))))       # a_A <= AAF alpha (sqrt(43/2) proved; 1 the hypothetical floor)""")

for o, n in R:
    src = src.replace(o, n)
open('levelZ_tail.py', 'w').write(src)
print('patched', len(R))
