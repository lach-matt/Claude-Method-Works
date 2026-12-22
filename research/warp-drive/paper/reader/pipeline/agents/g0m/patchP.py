"""G0m: patch the G0l tail (thm:tl5-hfz) into thm:tl5-hfp (P-GRD10, ee0925ad). G0M_P=0 keeps the G0l code path.
Each replacement must match exactly once."""
SRC = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0l/levelZ_tail.py'
DST = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0m/levelP_tail.py'
src = open(SRC).read()
R = []
def rep(old, new):
    assert src.count(old) == 1, (src.count(old), old[:90])
    R.append((old, new))

# 1. flags and the leaf constants (lem:tl5-hfp-leaf)
rep("""    AAF = float(os.environ.get('G0L_AA', repr(SQ(43 / 2))))       # a_A <= AAF alpha (sqrt(43/2) proved; 1 the hypothetical floor)""",
    """    AAF = float(os.environ.get('G0L_AA', repr(SQ(43 / 2))))       # a_A <= AAF alpha (sqrt(43/2) proved; 1 the hypothetical floor)
    # ---- G0m: P-GRD10 (sec:tl5-hfp) ----
    PON = os.environ.get('G0M_P', '1') == '1'
    SHARP = PON and os.environ.get('G0M_SHARP', '1') == '1'       # C^sharp^2 in place of 6 C_(E,r)^2
    FAM = PON and os.environ.get('G0M_FAM', '1') == '1'           # the seven fields (and the words of each length) as one family
    SPLITC = PON and os.environ.get('G0M_SPLITC', '1') == '1'     # C_1 = min(C_1^U, C_1^D + C_1^J)
    ZPR = PON and os.environ.get('G0M_ZP', '1') == '1'            # z' through l2 sums over the fields
    MU1 = (not PON) or os.environ.get('G0M_MU1', '0') == '1'      # (1 + w'^1/2)^2 in place of (mu^1/2 + w'^1/2)^2 (G0l)
    TT = PON and os.environ.get('G0M_TT', '1') == '1'             # the factor T(y) on the parts with rho and eta0
    TLIN = os.environ.get('G0M_TLIN', '0') == '1'                 # reading: the bootstrap's rho/eta0 parts at level 4 under lem:tl5-hfs-linfty
    YS = [float(s_) for s_ in os.environ.get('G0M_YS', '0,0.25,0.5,0.625,0.75,0.875,1').split(',')] if PON else [0.0]
    import ceq
    CSH = {r_: ceq.C2(r_, 1.0, 1.0, 80000) for r_ in (2, 3, 4)}
    FR = {r_: (math.sqrt(CSH[r_] / (6 * CE[r_])) if SHARP else 1.0) for r_ in (2, 3, 4)}
    QY = {}
    for mu_ in MUS:
        for s_ in YS:
            y0_, y1_ = mu_ ** (-2 * s_), mu_ ** (-s_)
            QY[(mu_, s_)] = (math.sqrt(ceq.C2(2, y0_, y1_, 80000) / CSH[2]), math.sqrt(ceq.C2(3, y0_, y1_, 80000) / CSH[3]))
    row['qy'] = {'%g|%g' % k_: v_ for k_, v_ in QY.items()}; row['fr'] = FR
    ZT = {1: 1.41, 2: 0.93}[SEED]                                  # sup |nabla T| (G0b gradZ.py); the six rotations at DZ1
    TLEV = np.exp(np.linspace(math.log(1e-3), math.log(1e4), 57))
    def tidx(arr, t_):
        k_ = int(np.searchsorted(TLEV, t_ * (1 - 1e-12)))
        return arr[k_] if k_ < len(TLEV) else arr[-1] * t_ / TLEV[-1]
    def tidxl(arr, t_):
        k_ = int(np.searchsorted(TLEV, t_ * (1 - 1e-12)))
        return arr[k_] if k_ < len(TLEV) else arr[-1] + math.log(t_ / TLEV[-1])
    def YQ(mu_, nu_, s_):
        q2_, q3_ = QY[(mu_, s_)]; y0_, y1_ = mu_ ** (-2 * s_), mu_ ** (-s_)
        T_ = math.sqrt((nu_ ** 2 * y0_ + 6 * nu_ * y1_ + 36) / 43) if TT else 1.0
        Tl = math.sqrt((y0_ + 6 * y1_ + 36) / 43) if (TT and TLIN) else T_
        qm = max(q2_, q3_)
        return qm, q3_ * Tl, qm * Tl, q3_ * T_, qm * T_""")

# 2. the fields in k1 (z')
rep("""        KSK = KS * Krec; DZf = SQ(7) * (3 * DZ1 + 2 * DZ2)""",
    """        KSK = KS * Krec; DZf = SQ(7) * (3 * DZ1 + 2 * DZ2)
        z1p = 3 * math.sqrt(ZT ** 2 + 6 * DZ1 ** 2) if ZPR else SQ(7) * 3 * DZ1         # frak z_1'
        z2p = SQ(7) * 2 * DZ2                                                          # frak z_2' (no per-field D^2 Z: the sqrt 7 bound)
        DZP = np.sqrt(z1p ** 2 + z2p ** 2) if ZPR else DZf                              # frak z'""")
rep("""        k1j = [KSK * (1 + DZf) + RS + FA * alph[j] for j in range(N)]""",
    """        k1j = [KSK * (1 + DZP) + RS + FA * alph[j] for j in range(N)]""")
rep("""            return [KSK * (1 + sq * DZf) + sq * RS + FA * alphm[j] for j in range(N)]""",
    """            return [KSK * (1 + sq * DZP) + sq * RS + FA * alphm[j] for j in range(N)]""")
rep("""        thl = THETAS if N == 4 else [0.0, 1.0]           # N >= 6: options (a), (b) of def:tl5-hft-constants""",
    """        thl = THETAS if N == 4 else ([1.0] if PON else [0.0, 1.0])   # N >= 6: options (a), (b) of def:tl5-hft-constants (P: (b) only)""")

# 3. the first-order constants over families (eq:tl5-hfp-c1)
rep("""        for mu in MUS:
            for x in XL:
                YIDX[(mu, x)] = len(ex1); ex1.append(RSr(np.log(gC1(mu, x))))""",
    """        k2p_ = np.maximum(1 / c, 1 / KAP) / (2 * O2)                                 # frak k2' (lem:tl5-hfp-c1)
        def lDJ(mu, x, n):
            kp = K1M[mu][N - 1]
            lD = KSK * (1 + SQ(43 * n) * x / (1 - x))
            lJ = math.sqrt(mu) * (KSK * DZP + RS) + FA * SQ(43 * n / 2) * ALM[mu] + SQ(43 * n) * x * (kp - KSK + 2) / (1 - x)
            return lD, lJ
        def gUDJ(mu, x, n):
            wp = wpr(mu); lD, lJ = lDJ(mu, x, n); m1 = 1.0 if MU1 else math.sqrt(mu)
            gU = R ** -3 * kk2 * ((1 + 18 * Ddg ** 2) * (m1 + np.sqrt(wp)) ** 2 + 2 * dgam ** 2 * (lD + lJ + np.sqrt(2 * wp)) ** 2)
            gD = R ** -3 * k2p_ * (mu * (1 + 18 * Ddg ** 2) + 2 * dgam ** 2 * lD ** 2)
            gJ = R ** -3 * kk2 * ((1 + 18 * Ddg ** 2) * wp + 2 * dgam ** 2 * (lJ + np.sqrt(2 * wp)) ** 2)
            return gU, gD, gJ
        NW = ([1, 7] if N == 4 else [1, 7, 49, 343]) if FAM else [1]
        PIDX = {}
        if PON:
            for mu in MUS:
                for x in XL:
                    for n in NW:
                        for kind, g_ in zip('UDJ', gUDJ(mu, x, n)):
                            PIDX[(mu, x, n, kind)] = len(ex1); ex1.append(RSr(np.log(g_)))
        for mu in MUS:
            for x in (XL if not PON else [XD]):
                YIDX[(mu, x)] = len(ex1); ex1.append(RSr(np.log(gC1(mu, x))))""")
rep("""            lWb, _, lFxb, _, _ = faceopt(6, RSr(np.log(gC1(mref, XD))), 'past', ex1)   # weights optimised for C_1^z itself""",
    """            lWb, _, lFxb, _, _ = faceopt(6, RSr(np.log(gUDJ(mref, XD, 1)[0] if PON else gC1(mref, XD))), 'past', ex1)   # weights optimised for C_1 itself""")
rep("""        C1Yo = {mu: c1pick(i_, None) for mu, i_ in YIDXo.items()}""",
    """        C1Yo = {mu: c1pick(i_, None) for mu, i_ in YIDXo.items()}
        CSH3 = CSH[3] if SHARP else 6 * CE[3]
        def parr(i_, alt):
            if alt is None:
                return np.sqrt(CSH3 * np.exp(lW_C1 + rep(lFx_C1[i_]))).reshape(sh)
            return np.sqrt(CSH3 * np.exp(alt[0] + rep(alt[1][i_]))).reshape(sh)
        def perface(A_, B_):
            m_ = A_.max(axis=2) <= B_.max(axis=2)
            return np.where(m_[:, :, None], A_, B_)
        C1W, SPF = {}, {}
        if PON:
            for (mu_, x_, n_, kind) in PIDX:
                if kind != 'U': continue
                iU, iD, iJ = PIDX[(mu_, x_, n_, 'U')], PIDX[(mu_, x_, n_, 'D')], PIDX[(mu_, x_, n_, 'J')]
                U_ = parr(iU, None); DJ_ = parr(iD, None) + parr(iJ, None)
                if ALT is not None:
                    U_ = perface(U_, parr(iU, ALT)); DJ_ = perface(DJ_, parr(iD, ALT) + parr(iJ, ALT))   # D and J share one weight choice
                W_ = np.minimum(U_, DJ_) if SPLITC else U_
                C1W[(mu_, x_, n_)] = C1S * W_.ravel()
                SPF[(mu_, x_, n_)] = float((DJ_ < U_).mean()) if SPLITC else 0.0""")

# 4. the other face constants with C^sharp (and FQ of the products)
rep("""        CSx, C00x, C1rx = CS_E, C00_E, C1r_E * float(os.environ.get('G0K_C1RS', '1'))     # hypothetical scaling of C_(1,rho) (the delta split)""",
    """        CSx, C00x, C1rx = CS_E, C00_E, C1r_E * float(os.environ.get('G0K_C1RS', '1'))     # hypothetical scaling of C_(1,rho) (the delta split)
        if PON:
            CSx = CSx * FR[2]; C00x = C00x * FR[2]; C1rx = C1rx * FR[3]
            C10n_E = {nu: v_ * FR[3] for nu, v_ in C10n_E.items()}; C10g_E = C10g_E * FR[3]""")
rep("""            FQ = dict(px3=12 * CE[3] * F4['x3'], px4h=6 * CE[4] * F4['x4'], t3=F4['t3'], t2=F4['t2'], v6=F4['v6'], v4=F4['v4'])
            z1 = 3 * DZ1; z2 = 2 * DZ2""",
    """            FQ = dict(px3=12 * CE[3] * FR[3] ** 2 * F4['x3'], px4h=6 * CE[4] * FR[4] ** 2 * F4['x4'], t3=F4['t3'], t2=F4['t2'], v6=F4['v6'], v4=F4['v4'])
            z1 = 3 * DZ1; z2 = 2 * DZ2
            if PON:
                z1 = z1p / SQ(7); z2 = z2p / SQ(7)                                       # so that sqrt7 z1 = z1', sqrt7 z2 = z2'""")

# 5. the body: C_1^p, C_1^Gamma, the M_p at level 6, the pieces of the rho parts
rep("""                fx = 1 / (1 - x); C1 = C1Y[(mu, x)]; C1rx_ = C1rx * SQ(CRC / 32) / (1 - x)    # C_(1,rho)^z: 2 (k2^z)^2/(1 - x^z)^2 (k2 = F2 q1 already)
                C1k = C1Y3[(mu, x)] / SQ(7) if W301 else C1                                 # hypothetical: the seven fields over the words (sqrt 301)""",
    """                fx = 1 / (1 - x); C1 = C1W[(mu, x, 1)] if PON else C1Y[(mu, x)]; C1rx_ = C1rx * SQ(CRC / 32) / (1 - x)    # C_(1,rho)^z (k2 = F2 q1 already)
                if PON:
                    C1k = C1W[(mu, x, 7)] / SQ(7) if FAM else C1                             # C_1^Gamma/sqrt7 (lem:tl5-hfp-rec)
                else:
                    C1k = C1Y3[(mu, x)] / SQ(7) if W301 else C1                             # hypothetical: the seven fields over the words (sqrt 301)""")
rep("""                    if x == XD:
                        lead = np.argmax(np.array([2 * CSx, C1, krec]), axis=0)""",
    """                    if x == XD and PON:
                        C1z_ = C1Y[(mu, XD)]
                        krec_z = KS * Krec * SQ(7) * (C1z_ + 3 * DZ1 * math.sqrt(mu) * C1z_ + 2 * DZ2 * mu * CS_E) + mu * RS * CS_E
                        CPz = fx * np.maximum.reduce([2 * CS_E, C1z_, krec_z]); CPn = fx * np.maximum.reduce([2 * CSx, C1, krec])
                        lead = np.argmax(np.array([2 * CSx, C1, krec]), axis=0)
                        PATT[mu] = dict(C1p_over_C1z=float(np.log10(C1.max() / C1z_.max())), C1G_over_s7C1z=float(np.log10(C1k.max() / C1z_.max())),
                                        C1G_over_s7C1p=float(np.log10(C1k.max() / C1.max())), krec_ratio=float(np.log10(krec.max() / krec_z.max())),
                                        CP_ratio=float(np.log10(CPn.max() / CPz.max())), CP_ratio_med=float(np.median(np.log10(CPn / CPz))),
                                        lead_frac=[float((lead == i_).mean()) for i_ in range(3)], krec_over_C1=float(np.log10(krec.max() / C1.max())),
                                        C1_over_2CS=float(np.log10(C1.max() / (2 * CSx).max())), CP_over_2CS=float(np.log10(CPn.max() / (2 * CSx).max())),
                                        split_frac_1=SPF.get((mu, XD, 1)), split_frac_7=SPF.get((mu, XD, 7)), FR=FR,
                                        q=[(s_, QY[(mu, s_)]) for s_ in YS], k1p=float(K1M[mu][N - 1].max()), DZP=float(np.max(DZP)), DZf=float(np.max(DZf)))
                    if x == XD and not PON:
                        lead = np.argmax(np.array([2 * CSx, C1, krec]), axis=0)""")
rep("""                    d['CP'] = fx * np.maximum.reduce([2 * CSx, C1, krec]); d['CPr'] = fx * np.maximum(C1rx_, krecr + k2)""",
    """                    d['CP'] = fx * np.maximum.reduce([2 * CSx, C1, krec]); d['CPr'] = fx * np.maximum(C1rx_, krecr + k2); d['CPr_ab'] = (fx, C1rx_, krecr)""")
rep("""                        d['CSN'][th] = (fx * np.maximum(C1rx_, fn * C1rx_ + k2), fx * np.maximum.reduce([2 * C00x, C10v, fn * np.maximum(C00x, C10v)]))""",
    """                        d['CSN'][th] = (fx * np.maximum(C1rx_, fn * C1rx_ + k2), fx * np.maximum.reduce([2 * C00x, C10v, fn * np.maximum(C00x, C10v)]))
                        if PON:
                            d.setdefault('CSNt', {})[th] = np.array([math.log(4 * nu ** -2 * (fx * np.maximum(t_ * C1rx_, t_ * fn * C1rx_ + k2)).max()) for t_ in TLEV])""")
rep("""                    d['CP'] = fx * np.maximum.reduce([2 * CSx, C1, fct * np.maximum(CSx, C1)])
                    d['CPr'] = fx * np.maximum(C1rx_, fct * C1rx_ + k2)""",
    """                    d['CP'] = fx * np.maximum.reduce([2 * CSx, C1, fct * np.maximum(CSx, C1)])
                    d['CPr'] = fx * np.maximum(C1rx_, fct * C1rx_ + k2); d['CPr_ab'] = (fx, C1rx_, fct * C1rx_)""")
rep("""                    d['CsrW'] = fx * np.maximum(C1rx_, fN * C1rx_ + k2)""",
    """                    d['CsrW'] = fx * np.maximum(C1rx_, fN * C1rx_ + k2)
                    if PON:
                        if FAM:                                                       # lem:tl5-hfp-low: M_p^(m) in the parts with E_g
                            Mp = lambda m_: np.sqrt(sum(CSx ** 2 + C1W[(mu, x, 7 ** b_)] ** 2 for b_ in range(m_ + 2)))
                            d['CP'] = fx * np.maximum.reduce([2 * CSx, C1, k1m[mP] * Mp(mP)])
                            d['CsW'] = fx * np.maximum.reduce([2 * CSx, C1, k1m[N - 4] * Mp(N - 4)])
                        d['CSNt6'] = np.array([math.log(4 * mu ** (-N / 2) * (fx * np.maximum(t_ * C1rx_, t_ * fN * C1rx_ + k2)).max()) for t_ in TLEV])
                        if x == XD:
                            PATT[mu] = dict(CP=float(np.log10(d['CP'].max())), CsW=float(np.log10(d['CsW'].max())), FR=FR, q=[(s_, QY[(mu, s_)]) for s_ in YS],
                                            Mp1_over_C1=float(np.log10((Mp(mP) / C1).max())) if FAM else None, Mp2_over_C1=float(np.log10((Mp(N - 4) / C1).max())) if FAM else None,
                                            old1=float(np.log10(SQ(2 * Mm(mP)))), old2=float(np.log10(SQ(2 * Mm(N - 4)))),
                                            split_frac_1=SPF.get((mu, XD, 1)), k1p=float(K1M[mu][N - 1].max()))""")
rep("""            # per sb: the x-dependent arrays; per (sb, theta): the scalars
            PRE = []""",
    """            # per sb: the x-dependent arrays; per (sb, theta): the scalars
            PRE = []""")
rep("""            XC = {}
            for x in XL:""",
    """            XC = {}; PATT = {} if mu == MUS[0] else PATT
            for x in XL:""")
open(DST + '.stage1', 'w').write(src)
for o, n in R:
    src = src.replace(o, n)
open(DST, 'w').write(src)
print('patched stage 1:', len(R))

# ---- stage 2: the rho parts per level of t, PRE, the rows with the weights y ----
src = open(DST).read()
R = []
rep("""                        XA[x] = e
                    for th in thl:""",
    """                        if PON:
                            fx_, a_, b_ = dd['CPr_ab']
                            Ao = f0 + f2o * gx * kB; Ai = f1 + f2i * gx * kB
                            rt_ = []
                            for t_ in TLEV:
                                Cr_ = fx_ * np.maximum(t_ * a_, t_ * b_ + k2)
                                rt_.append(mu ** -1.5 * integ(Ao * Cr_, Ai * Cr_))
                            e['Rrho'] = np.array(rt_)                                   # C_(P,rho)^p per level of t = q_3 T(y)
                        XA[x] = e
                    for th in thl:""")
rep("""                        s0 = min(sb, 1 / (2 * k3n.max()))
                        PRE.append(dict(sb=sb, gk=gk, th=th, XA=XA, conv_r=conv_r, s0=s0, lrs=lrs, les=les, k3=float(k3n.max())))""",
    """                        if PON:
                            lrs = {x: (XC[x]['CSNt'][th] if N == 4 else XC[x]['CSNt6']) for x in XL}
                        s0 = min(sb, 1 / (2 * k3n.max()))
                        PRE.append(dict(sb=sb, gk=gk, th=th, XA=XA, conv_r=conv_r, s0=s0, lrs=lrs, les=les, k3=float(k3n.max()), nu=mu ** th))""")
rep("""                    lSF, lSM, rMr, rM0, eMc, lStot, Rrho, R0 = cache[keyS]
                    lsupW = LSUP[xl]
                    for r in RBUD:""",
    """                    lSF0, lSM, rMr, rM0, eMc, lStot0, Rrho0, R00 = cache[keyS]
                    for s_ in YS:
                      if PON:
                        qm_, tb_, t0b_, ts_, t0s_ = YQ(mu, P['nu'], s_)
                        lSF = lSF0 + math.log(qm_); lStot = logadd(lSF, lSM) if lSM is not None else lSF
                        lsupW = LSUP[xl] + math.log(qm_)
                        Rrho = tidx(Rrho0, tb_); R0 = t0b_ * R00
                        lrs_ = tidxl(P['lrs'][xl], ts_); les_ = P['les'][xl] + math.log(t0s_)
                      else:
                        qm_ = tb_ = 1.0
                        lSF, lStot, Rrho, R0 = lSF0, lStot0, Rrho0, R00
                        lsupW = LSUP[xl]; lrs_ = P['lrs'][xl]; les_ = P['les'][xl]
                      for r in RBUD:""")
# re-indent the body of the r loop by two spaces (it now sits inside the s loop)
a = src.index("""                      for r in RBUD:""") if False else None
open(DST, 'w').write(src)
for o, n in R:
    src = src.replace(o, n)
# indent the r-loop body: from the line after 'for r in RBUD:' (the new one) to the line before '            kb = RBEST.get'
lines = src.split('\n')
i0 = next(i for i, l in enumerate(lines) if l == '                      for r in RBUD:')
i1 = next(i for i, l in enumerate(lines) if l.startswith('            kb = RBEST.get((1.0'))
for i in range(i0 + 1, i1):
    if lines[i].strip():
        lines[i] = '  ' + lines[i]
src = '\n'.join(lines)
R = []
rep("""                          eta0 = min(0.5 * s1, (r / 2) / (R0 + rM0), s1 / math.exp(P['les'][xl]))""",
    """                          eta0 = min(0.5 * s1, (r / 2) / (R0 + rM0), s1 / math.exp(les_))""")
rep("""                          rt2 = math.log((r / 2) / (Rrho + rMr)); rt3 = math.log(s1) - P['lrs'][xl]""",
    """                          rt2 = math.log((r / 2) / (Rrho + rMr)); rt3 = math.log(s1) - lrs_""")
rep("""                                         xa, xl, (lSF + math.log(8 * SQ(2))) / LN, (lSM / LN if lSM is not None else None))""",
    """                                         xa, xl, (lSF + math.log(8 * SQ(2))) / LN, (lSM / LN if lSM is not None else None), s_, math.log10(qm_), math.log10(tb_))""")
rep("""                                  kk2 = (cr, P['gk'] or '-', P['th'], sp)""",
    """                                  kk2 = (cr, P['gk'] or '-', P['th'], s_)""")
rep("""        row[str(N)] = out""",
    """        row[str(N)] = out
        row.setdefault('patt', {})['%d' % N] = {'%g' % m: v for m, v in PATT.items()}""")
rep("""        out = {}
        for mu in MUS:""",
    """        out = {}; PATT = {}
        for mu in MUS:""")
rep("""            XC = {}; PATT = {} if mu == MUS[0] else PATT""",
    """            XC = {}""")
for o, n in R:
    src = src.replace(o, n)
open(DST, 'w').write(src)
print('patched stage 2:', len(R))
