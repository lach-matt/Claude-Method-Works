"""G0p: patch the G0o tail (thm:tl5-hfd) into thm:tl5-hfe (P-GRD13, 3b2784e4): the transport weights u_0 (C_S), u_1 (the
first-order steps) and u_M (the Y_1 step of S_M), each the pointwise (or per-face) optimum of its bracket, with the face
weights alpha:beta:rho re-optimised for the new face functions; and the count c^rho in epsilon's coefficient of rho.
G0P_L=0 keeps the G0o path; G0P_U0, G0P_U1, G0P_UM, G0P_RHO switch the parts. Each replacement must match exactly once."""
B = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/'
src = open(B + 'g0o/levelO_tail.py').read()
R = []
def rep(old, new):
    assert src.count(old) == 1, (src.count(old), old[:90])
    R.append((old, new))

rep("""    RK = (lambda r_: 0) if DON else (lambda r_: r_)""",
    """    RK = (lambda r_: 0) if DON else (lambda r_: r_)
    LON = PON and os.environ.get('G0P_L', '1') == '1'             # thm:tl5-hfe (P-GRD13)
    U0ON = LON and os.environ.get('G0P_U0', '1') == '1'           # u_0 in C_S
    U1ON = LON and os.environ.get('G0P_U1', '1') == '1'           # u_1 in the first-order steps
    UMON = LON and os.environ.get('G0P_UM', '1') == '1'           # u_M in the Y_1 step of S_M
    RHON = LON and os.environ.get('G0P_RHO', '1') == '1'          # c^rho in epsilon's coefficient of rho
    UFAM = int(os.environ.get('G0P_U1N', '7'))                    # the family whose bracket sets u_1
    U1S = float(os.environ.get('G0P_U1S', '1'))                   # u_1 scaled (a check that the pointwise choice is the best)""")
# u_1 in the first-order face functions
rep("""        def gUDJ(mu, x, n):
            wp = wpr(mu); lD, lJ = lDJ(mu, x, n); m1 = 1.0 if MU1 else math.sqrt(mu)
            gU = R ** -3 * kk2 * ((1 + 18 * Ddg ** 2) * (m1 + np.sqrt(wp)) ** 2 + 2 * dgam ** 2 * (lD + lJ + np.sqrt(2 * wp)) ** 2)
            gD = R ** -3 * k2p_ * (mu * (1 + 18 * Ddg ** 2) + 2 * dgam ** 2 * lD ** 2)
            gJ = R ** -3 * kk2 * ((1 + 18 * Ddg ** 2) * wp + 2 * dgam ** 2 * (lJ + np.sqrt(2 * wp)) ** 2)""",
    """        U1C = {}
        def u1w(mu, x):                                                  # u_1 := (Y/X)^(1/2) of the bracket of C_1^(U,l)(family UFAM), >= 1
            if (mu, x) not in U1C:
                wp = wpr(mu); lD, lJ = lDJ(mu, x, UFAM); X_ = (math.sqrt(mu) + np.sqrt(wp)) ** 2
                Y_ = 18 * Ddg ** 2 * X_ + 2 * dgam ** 2 * (lD + lJ + np.sqrt(2 * wp)) ** 2
                U1C[(mu, x)] = np.maximum(1.0, U1S * np.sqrt(Y_ / X_))
            return U1C[(mu, x)]
        def gUDJ(mu, x, n):
            wp = wpr(mu); lD, lJ = lDJ(mu, x, n); m1 = 1.0 if MU1 else math.sqrt(mu)
            u = u1w(mu, x) if U1ON else 1.0
            gU = R ** -3 * kk2 * ((u + 18 * Ddg ** 2 / u) * (m1 + np.sqrt(wp)) ** 2 + 2 * dgam ** 2 / u * (lD + lJ + np.sqrt(2 * wp)) ** 2)
            gD = R ** -3 * k2p_ * (mu * (u + 18 * Ddg ** 2 / u) + 2 * dgam ** 2 / u * lD ** 2)
            gJ = R ** -3 * kk2 * ((u + 18 * Ddg ** 2 / u) * wp + 2 * dgam ** 2 / u * (lJ + np.sqrt(2 * wp)) ** 2)""")
# the face weights re-optimised per mu for the new C_1 face function
rep("""        C1W, SPF, SPU = {}, {}, {}""",
    """        C1W, SPF, SPU = {}, {}, {}
        ALTM = {}
        if LON and REOPT:
            for mu_ in MUS:
                keys_ = [k_ for k_ in PIDX if k_[0] == mu_]
                lWm, _, lFxm, _, _ = faceopt(6, RSr(np.log(gUDJ(mu_, XD, UFAM)[0])), 'past', [ex1[PIDX[k_]] for k_ in keys_])
                ALTM[mu_] = (lWm, {PIDX[k_]: lFxm[i_] for i_, k_ in enumerate(keys_)})""")
rep("""                if ALT is not None:
                    U_ = perface(U_, parr(iU, ALT)); DJ_ = perface(DJ_, parr(iD, ALT) + parr(iJ, ALT))   # D and J share one weight choice""",
    """                if ALT is not None:
                    U_ = perface(U_, parr(iU, ALT)); DJ_ = perface(DJ_, parr(iD, ALT) + parr(iJ, ALT))   # D and J share one weight choice
                if mu_ in ALTM:
                    lWm, lFm = ALTM[mu_]
                    pm_ = lambda i_: np.sqrt(CSH3 * np.exp(lWm + rep(lFm[i_]))).reshape(sh)
                    U_ = perface(U_, pm_(iU)); DJ_ = perface(DJ_, pm_(iD) + pm_(iJ))""")
# u_0 in C_S, with the face weights re-optimised
rep("""            CSx = CSx * FR[2]; C00x = C00x * FR[2]; C1rx = C1rx * FR[3]""",
    """            CSx = CSx * FR[2]; C00x = C00x * FR[2]; C1rx = C1rx * FR[3]
            if U0ON:                                                      # C_S^l: u_0 := (Y/X)^(1/2), bracket 2 (XY)^(1/2)
                XS_ = 1 / (2 * O2 * zlb); YS_ = 8 * Ddg ** 2 * XS_ + 2 * kk1; U0W = np.sqrt(YS_ / XS_)
                gSl = R ** -3 * 2 * np.sqrt(XS_ * YS_); gSo = R ** -3 * ((1 + 8 * Ddg ** 2) / (2 * O2 * zlb) + 2 * kk1)
                lWa_, _, lFa_, _, _ = faceopt(4, RSr(np.log(gSo)), 'past', [RSr(np.log(gSl))])
                lWn_, lFn_, _, _, _ = faceopt(4, RSr(np.log(gSl)), 'past')
                CA_ = np.sqrt(6 * CE[2] * np.exp(lWa_ + rep(lFa_[0]))).reshape(sh); CB_ = np.sqrt(6 * CE[2] * np.exp(lWn_ + rep(lFn_))).reshape(sh)
                m_ = CA_.max(axis=2) <= CB_.max(axis=2)
                CSl = np.where(m_[:, :, None], CA_, CB_).ravel() * FR[2]
                row.setdefault('u0', {})['%d' % N] = dict(CS_ratio_max=float(np.log10(CSl.max() / CSx.max())), CS_ratio_med=float(np.median(np.log10(CSl / CSx))),
                                                           u0_med=float(np.median(U0W)), u0_min=float(U0W.min()), u0_max=float(U0W.max()))
                CSx = CSl""")
# u_M in Y_1 (per face t, a grid of constants including 1)
rep("""                        d['Y1u'] = np.sqrt(mu * FQ['t30'] + FQ['t31'] * l2 ** 2)
                        d['Y1pu'] = 7 * np.sqrt(FQ['t31']) * sig_x                              # / (mu/nu)^(3/2)""",
    """                        d['Y1u'] = np.sqrt(mu * FQ['t30'] + FQ['t31'] * l2 ** 2)
                        d['Y1pu'] = 7 * np.sqrt(FQ['t31']) * sig_x                              # / (mu/nu)^(3/2)
                        if UMON:                                                                 # Y^l_1: u_M constant on each face, the best of a grid
                            UG = np.exp(np.linspace(math.log(0.1), math.log(1e5), 49))
                            vr_ = F4['v6R3'].reshape(sh[0], -1); D2_ = (Ddg ** 2).reshape(sh[0], -1); G2_ = (2 * dgam ** 2).reshape(sh[0], -1)
                            t30u = np.max(vr_[:, :, None] * (UG[None, None, :] + 18 * D2_[:, :, None] / UG[None, None, :]), axis=1)
                            t31u = np.max(vr_ * G2_, axis=1)[:, None] / UG[None, :]
                            obj_ = mu * t30u + t31u * l2[:, None] ** 2; iu_ = np.argmin(obj_, axis=1); ar_ = np.arange(sh[0])
                            d['Y1u'] = np.sqrt(obj_[ar_, iu_]); d['Y1pu'] = 7 * np.sqrt(t31u[ar_, iu_]) * sig_x
                            if x == XD:
                                PATT[mu].update(uM_med=float(np.median(UG[iu_])), uM_min=float(UG[iu_].min()), uM_max=float(UG[iu_].max()),
                                                Y1l_over_Y1u=float(np.log10((d['Y1u'] / np.sqrt(mu * FQ['t30'] + FQ['t31'] * l2 ** 2)).max())))""")
# c^rho (lem:tl5-hfe-rho) in epsilon's coefficient of rho
rep("""                csm = [C2.c2(n, Bm) + sb * C2.c3(n, Bm) for n in range(N + 1)]
""", """                csm = [C2.c2(n, Bm) + sb * C2.c3(n, Bm) for n in range(N + 1)]
                if RHON:
                    crho = lambda B_: [CG.S(n, 4, [B_.lm, None, B_.lm, None]) - 1 + sb * (CG.S(n, 6, [B_.bg, None, B_.lm, None, B_.lm, None]) - C2.G0C) for n in range(N + 1)]
                    crm = crho(Bm)
                    gxr = np.sqrt(sum(sum(mu ** ((j - jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * (crm[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                    THPl = {}
                    row.setdefault('crho', {}).setdefault('%d' % N, {})['%g|%g' % (mu, sb)] = [float(np.median(c_)) for c_ in crm]
""")
rep("""                        gRq_ = nu ** -0.5 * np.sqrt(sum(sum(mu ** ((j - th * jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * (csn[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                        THP[th] = (k3n_, gRq_)""",
    """                        gRq_ = nu ** -0.5 * np.sqrt(sum(sum(mu ** ((j - th * jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * (csn[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                        THP[th] = (k3n_, gRq_)
                        if RHON:
                            crn = crho(Bn_)
                            THPl[th] = nu ** -0.5 * np.sqrt(sum(sum(mu ** ((j - th * jj) / 2) * qq[j][jj] * 7 ** (jj / 2) * (crn[jj] + 1) for jj in range(j + 1)) ** 2 for j in range(N + 1)))""")
rep("""                            conv_r = Snorm(0.25 * np.minimum(gaux, mu ** -0.5 * gx) * k2, one2)""",
    """                            conv_r = Snorm(0.25 * np.minimum(gaux, mu ** -0.5 * gx) * k2, one2)
                            if RHON:
                                conv_r = Snorm(0.25 * np.minimum(THPl[th], mu ** -0.5 * gxr) * k2, one2)""")
rep("""                            conv_r = Snorm(0.25 * mu ** -0.5 * gx * k2, one2)""",
    """                            conv_r = Snorm(0.25 * mu ** -0.5 * (gxr if RHON else gx) * k2, one2)""")
# diagnostics of u_1 at the diagnostic level
rep("""                        PATT[mu] = dict(C1p_over_C1z=float(np.log10(C1.max() / C1z_.max())),""",
    """                        PATT[mu] = dict(u1_med=(float(np.median(u1w(mu, XD))) if U1ON else None), u1_min=(float(u1w(mu, XD).min()) if U1ON else None),
                                        C1p_over_C1z=float(np.log10(C1.max() / C1z_.max())),""")
for o, n in R:
    src = src.replace(o, n)
open(B + 'g0p/levelL_tail.py', 'w').write(src)
mid = open(B + 'g0n/levelU_mid.py').read()
o = """        out['m_nodes'] = np.zeros(sh)"""
assert mid.count(o) == 1
mid = mid.replace(o, o + """; out['v6R3'] = np.zeros(sh)""")
o = """            out['mt'][a] = np.exp((-3 * lmn + np.log(R15[a])).max()); out['m_nodes'][a] = np.exp(-3 * lmn + np.log(R15[a]))"""
assert mid.count(o) == 1
mid = mid.replace(o, o + """; out['v6R3'][a] = np.exp(3 * lmx + np.log(R3[a]))""")
open(B + 'g0p/levelL_mid.py', 'w').write(mid)
print('patched', len(R))
