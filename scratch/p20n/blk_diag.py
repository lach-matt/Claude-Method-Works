    # ===== P-GRD20 spot check (writer): tip-leaf vs face, and the conversion factors (computed) =====
    import json as _j
    OUT = {}
    L10 = 1 / np.log(10)
    def faceopt_tip(k, LG):
        nu, nv, nx = sh
        lW = np.zeros(sh); lF = np.zeros((nu, nv))
        for a in range(nu):
            c1 = np.median(SEED1[a]); c2 = np.median(SEED2[a])
            lmx, lmn = mvals(c1 + GT1, c2 + GT2, a)
            for b in range(nv):
                lwb = -(k / 2) * lmn[:, b, :].min(axis=1)
                lfb = ((k / 2) * lmx[:, b, :] + LG[a][b][None]).max(axis=1)
                i = int(np.argmin(lwb + lfb))
                t1 = c1 + GT1[i] + GF1; t2 = c2 + GT2[i] + GF2
                lmx2, lmn2 = mvals(t1, t2, a)
                lwb2 = -(k / 2) * lmn2[:, b, :].min(axis=1)
                lfb2 = ((k / 2) * lmx2[:, b, :] + LG[a][b][None]).max(axis=1)
                j = int(np.argmin(lwb2 + lfb2))
                lW[a, b] = -(k / 2) * lmn2[j, b, :]; lF[a, b] = lfb2[j]
        return lW, lF
    def cmp(name, k, LG):
        lWp, lFp, _, _, _ = faceopt(k, LG, 'past')
        lWt, lFt = faceopt_tip(k, LG)
        Cp = 0.5 * (lWp.reshape(sh) + lFp[:, :, None]); Ct = 0.5 * (lWt + lFt[:, :, None])
        d = (Cp - Ct) * L10                                  # log10 fall of the constant (not squared), >= 0 up to grid
        # the fall of the supremum over the points of the constant
        dsup = (Cp.max() - Ct.max()) * L10
        OUT[name] = dict(q=[float(np.quantile(d, q_)) for q_ in (0.0, 0.05, 0.25, 0.5, 0.75, 0.95, 1.0)], dsup=float(dsup))
        print('[p20] %s fall tip vs face (log10 of the constant): q0/5/25/50/75/95/100 %s; sup %.4f' % (name, ['%.4f' % x_ for x_ in OUT[name]['q']], dsup), flush=True)
    cmp('pure6', 6, np.zeros(sh)); cmp('pure4', 4, np.zeros(sh))
    cmp('CS', 4, gS)
    # the conversion into the bulk densities (lem:tl5-hfv-conv) and its parts
    A_ = 1 / zlb + 1 / c; f2 = 2 * O * np.sqrt(1 + A_)
    case = c / zlb ** 2 + 1 / zlb <= 2
    fo_old = np.where(case, np.sqrt(2) * O * np.sqrt(A_ * (1 + c * A_)), f2); fi_old = np.where(case, np.sqrt(2) * O * np.sqrt(1 / A_ + c), f2)
    def pair(th):
        Ao = np.maximum(1 / c, th / zlb); Ai = np.maximum(1.0, (1 - th) / zl); s_ = np.sqrt(1 / Ao + c / Ai)
        return np.sqrt(2) * O * Ao * s_, np.sqrt(2) * O * Ai * s_
    qs = (0.0, 0.05, 0.25, 0.5, 0.75, 0.95, 1.0)
    Q = lambda a_: [float(np.quantile(a_, q_)) for q_ in qs]
    OUT['z'] = Q(zl); OUT['zb'] = Q(zlb); OUT['c'] = Q(c); OUT['case_frac'] = float(case.mean())
    for th in (1.0, 0.5, 0.0):
        fo, fi = pair(th)
        OUT['th%.1f' % th] = dict(fo=Q(L10 * np.log(fo / fo_old)), fi=Q(L10 * np.log(fi / fi_old)))
    # best theta per point on a grid, for f^o with f^i <= fi_old, and the product
    ths = np.linspace(0, 1, 41); best_o = np.full(zl.shape, np.inf); best_oi = np.full(zl.shape, np.inf)
    for th in ths:
        fo, fi = pair(th)
        ok = fi <= fi_old * (1 + 1e-12)
        best_o = np.minimum(best_o, np.where(ok, fo / fo_old, np.inf))
        best_oi = np.minimum(best_oi, np.maximum(fo / fo_old, fi / fi_old))
    best_o = np.minimum(best_o, 1.0); best_oi = np.minimum(best_oi, 1.0)
    OUT['best_o_fi_le_old'] = Q(L10 * np.log(best_o)); OUT['best_max_both'] = Q(L10 * np.log(best_oi))
    print('[p20] conv', _j.dumps(OUT), flush=True)
    _j.dump(OUT, open('p20_s%d_%s.json' % (SEED, '%.2f' % ust), 'w'))
    break
