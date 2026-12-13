"""build levelS.py from levelG.py (G0w's program, md5 ee03a96b): the RIG-S1 switches, every one off by default.
  RIG_GRID=dir     another node set (dir/grid.npz with tg, sg, xg; dir/cdb_sN.npz, dir/exactm_sN.npz)
  RIG_LAM=pat|grid the exact graded quantities (lamexc chunk files matching pat on the lattice grid.npz) in place of the
                   growth model and the rotation proxy: Lam_k, Lam^R_k, and the couplings' growth ratios (s <= 3)
  RIG_Z=file       |D Z|, |D^2 Z|, frak z from jets (zfields.py on this node set): DZ1, ZT the sups over the case's nodes,
                   DZ2 and frak z pointwise
  RIG_DELTA=d      every rate times (1 + d) after the LP (the admissibility margin)
  RIG_TILT=1       D^kappa = {tau1 <= u*, tau2 <= v*}, phi = Phi_o(tau1) + Phi_i(tau2) (rates piecewise linear, exact
                   integral), the faces of the closing on tau1 = t and tau2 = t (interpolated along the faces)
  RIG_SAVE=file    save the rates, the n rule's choice and the upsilon choices (fixed in advance for other node sets)
  RIG_LOAD=file    use them: rates piecewise linear from the saved nodes (times 1 + d), n and upsilon as continuous
                   (multilinear in (u, v, x), clamped) interpolants
  RIG_ADM=1        the admissibility factor max lambda(D^-1/2 B D^-1/2) of the rates in use at the nodes (and tilted)
The coupling recursion is coupling_rec.py (isolated)."""
import re
src = open('levelG.py').read()
out = src


def rep(old, new, count=1):
    global out
    n = out.count(old)
    assert n == count, (n, old[:80])
    out = out.replace(old, new)


rep("import pointx as PX, growthmodel as GM, gconst, glob, cg as CG, cg2 as C2\n",
    "import pointx as PX, growthmodel as GM, gconst, glob, cg as CG, cg2 as C2\n"
    "import coupling_rec as CR, rigio as RIO\n"
    "RIG_GRID = os.environ.get('RIG_GRID'); RIG_LAM = os.environ.get('RIG_LAM'); RIG_ZF = os.environ.get('RIG_Z')\n"
    "RIG_DELTA = float(os.environ.get('RIG_DELTA', '0')); RIG_TILT = os.environ.get('RIG_TILT', '0') == '1'\n"
    "RIG_SAVE = os.environ.get('RIG_SAVE'); RIG_LOADF = os.environ.get('RIG_LOAD'); RIG_ADM = os.environ.get('RIG_ADM', '0') == '1'\n"
    "RIG_DZ2 = [None]; RIG_SV = {}\n")
# the coupling recursion, isolated
i0 = out.index("def couplings(N, q, ex, geo, GQr, GXr):")
i1 = out.index("    return C, qq, a, b, bl\n", i0) + len("    return C, qq, a, b, bl\n")
out = out[:i0] + '''def couplings(N, q, ex, geo, GQr, GXr):
    """RIG-S1: the program's recursion, isolated in coupling_rec.py (per_order_inputs + recursion)"""
    per = CR.per_order_inputs(N, q, ex, geo, GQr, GXr, DZ1, RIG_DZ2[0])
    C, qq, a, b, bl, al = CR.recursion(N, per, len(geo['O2']), MULT1)
    COUPL_AL[0] = al
    return C, qq, a, b, bl
''' + out[i1:]
# the node set
rep("tg, sg, xg = EA.nodes(NT), EA.nodes(NS), EA.gauss(NX)\n",
    "tg, sg, xg = EA.nodes(NT), EA.nodes(NS), EA.gauss(NX)\n"
    "if RIG_GRID:\n"
    "    _g = np.load(RIG_GRID + '/grid.npz'); tg, sg, xg = _g['tg'], _g['sg'], _g['xg']; NT, NS, NX = len(tg), len(sg), len(xg)\n"
    "    print('[rig] node set %s: %d x %d x %d' % (RIG_GRID, NT, NS, NX), flush=True)\n")
rep("cdb_all = dict(np.load('../g0/cdb_%s.npz' % TAG))\n",
    "cdb_all = dict(np.load(('../g0/cdb_%s.npz' % TAG) if not RIG_GRID else ('%s/cdb_%s.npz' % (RIG_GRID, TAG))))\n")
rep("for k_, v_ in np.load('../g0c/exactm_%s.npz' % TAG).items():\n",
    "for k_, v_ in np.load(('../g0c/exactm_%s.npz' % TAG) if not RIG_GRID else ('%s/exactm_%s.npz' % (RIG_GRID, TAG))).items():\n")
rep("GQ, GX, _ = GM.to_fine('../g0c/growth_%s.npz' % TAG, tg, sg, xg, SMAX, SCALE)\n",
    "GQ, GX, _ = GM.to_fine('../g0c/growth_%s.npz' % TAG, tg, sg, xg, SMAX, SCALE)\n"
    "RIG_LAMD = None\n"
    "if RIG_LAM:\n"
    "    _pat, _gr = RIG_LAM.split('|')\n"
    "    _lat, _L, _filled = RIO.lattice(_pat, _gr)\n"
    "    assert _filled.all(), 'lattice not complete: %d of %d' % (_filled.sum(), _filled.size)\n"
    "    _E = RIO.exact_graded(_L)\n"
    "    RIG_LAMD = {k_: [RIO.interp_to(_lat, a_, tg, sg, xg) for a_ in v_] for k_, v_ in _E.items() if k_ in ('Lam', 'LR', 'gq', 'gx')}\n"
    "    RIG_LAMD['Lam'][0] = 0 * RIG_LAMD['Lam'][1]\n"
    "    print('[rig] exact graded quantities from %s (%d lattice nodes)' % (_pat, _filled.size * len(_lat[2])), flush=True)\n"
    "RIG_ZD = dict(np.load(RIG_ZF)) if RIG_ZF else None\n"
    "RIG_LD = np.load(RIG_LOADF, allow_pickle=True)['d'].item() if RIG_LOADF else None\n")
rep("    GXr = GX.reshape((GX.shape[0],) + U.shape)[:, iu][:, :, jv].reshape(GX.shape[0], -1)\n",
    "    GXr = GX.reshape((GX.shape[0],) + U.shape)[:, iu][:, :, jv].reshape(GX.shape[0], -1)\n"
    "    rr_ = lambda a_: np.asarray(a_).reshape(U.shape)[np.ix_(iu, jv)].ravel()\n"
    "    if RIG_LAMD is not None:\n"
    "        GQr = GQr.copy(); GXr = GXr.copy()\n"
    "        for s_ in range(min(4, len(RIG_LAMD['gq']))):\n"
    "            GQr[s_] = rr_(RIG_LAMD['gq'][s_]); GXr[s_] = rr_(RIG_LAMD['gx'][s_])\n"
    "        RIG_LK = [rr_(a_) for a_ in RIG_LAMD['Lam']]; RIG_LR = [rr_(a_) for a_ in RIG_LAMD['LR']]\n")
rep("    row['levels'] = {}\n",
    "    row['levels'] = {}\n"
    "    if RIG_ZD is not None:\n"
    "        DZ1 = float(max(rr_(RIG_ZD['dZ'][k_]).max() for k_ in range(1, 7))); ZT_RIG = float(rr_(RIG_ZD['dZ'][0]).max())\n"
    "        RIG_DZ2[0] = rr_(RIG_ZD['ddZ'].max(axis=0)); ZFR_RIG = rr_(RIG_ZD['zfr'])\n"
    "        _Km = ex['R'] * np.maximum.reduce([np.exp(-(ex['P'] + ex['Q'])), np.exp(ex['P']), np.exp(ex['Q'])])\n"
    "        row['rig_z'] = dict(DZ1=DZ1, ZT=ZT_RIG, DZ2_max=float(RIG_DZ2[0].max()), DZ2est_max=float((ex['HS'] * np.maximum(geo['nX'], _Km)).max()),\n"
    "                            DZ2_over_est_max=float((RIG_DZ2[0] / (ex['HS'] * np.maximum(geo['nX'], _Km))).max()), zfr_max=float(ZFR_RIG.max()))\n"
    "        print('[rig] z from jets: %s' % row['rig_z'], flush=True)\n")
rep("    zfr = np.maximum(np.sqrt(nX ** 2 + 4 * ex['DT'] ** 2), np.sqrt(Kmax ** 2 + 4 * DZ1 ** 2))      # frak z\n",
    "    zfr = np.maximum(np.sqrt(nX ** 2 + 4 * ex['DT'] ** 2), np.sqrt(Kmax ** 2 + 4 * DZ1 ** 2))      # frak z\n"
    "    if RIG_ZD is not None:\n"
    "        row['rig_z']['zfr_over_prog_max'] = float((ZFR_RIG / zfr).max()); zfr = ZFR_RIG\n")
rep("    ZT = {1: 1.41, 2: 0.93}[SEED]  ", "    ZT = ZT_RIG if RIG_ZD is not None else {1: 1.41, 2: 0.93}[SEED]  ")
rep("        DZ2 = ex['HS'] * np.maximum(nX, Kmax)\n",
    "        DZ2 = RIG_DZ2[0] if RIG_ZD is not None else ex['HS'] * np.maximum(nX, Kmax)\n")
rep("        LR = [ex['HS']] + [3 * rD ** 2 * X_(k + 1) + 2 * ex['HS'] * X_(k - 1) for k in range(1, N + 1)]\n",
    "        LR = [ex['HS']] + [3 * rD ** 2 * X_(k + 1) + 2 * ex['HS'] * X_(k - 1) for k in range(1, N + 1)]\n"
    "        if RIG_LAMD is not None and N == 4:\n"
    "            row.setdefault('rig_lam', {})['%d' % N] = dict(Lk_model_max=[float(np.max(a_)) for a_ in Lk], Lk_exact_max=[float(np.max(a_)) for a_ in RIG_LK],\n"
    "                LR_model_max=[float(np.max(a_)) for a_ in LR], LR_exact_max=[float(np.max(a_)) for a_ in RIG_LR],\n"
    "                ratio_max=[float(np.max(RIG_LK[k_] / np.maximum(Lk[k_], 1e-300))) for k_ in range(1, N + 1)],\n"
    "                ratio_med=[float(np.median(RIG_LK[k_] / np.maximum(Lk[k_], 1e-300))) for k_ in range(1, N + 1)])\n"
    "            print('[rig] exact Lam: %s' % row['rig_lam']['%d' % N], flush=True)\n"
    "            Lk = RIG_LK; LR = RIG_LR\n")
# the n rule: save, or a continuous interpolant loaded
rep("        f2o = fo_b; f2i = fi_b\n",
    "        f2o = fo_b; f2i = fi_b\n"
    "        if RIG_SAVE: RIG_SV.setdefault('%.2f' % ust, {})['n'] = nsel_.copy()\n"
    "        if RIG_LD is not None:\n"
    "            n_ = np.clip(RIO_interp_nodes(RIG_LD['%.2f' % ust]['n'], False), 0.0, 1.0)\n"
    "            Ao_ = np.maximum(1 / c, n_ / zlb); Ai_ = np.maximum(1.0, (1 - n_) / zl); s_ = np.sqrt(1 / Ao_ + c / Ai_)\n"
    "            fo_n = SQ(2) * O * Ao_ * s_; fi_n = SQ(2) * O * Ai_ * s_\n"
    "            row['rig_n'] = dict(dom_frac=float(((fo_n <= f2o0_) & (fi_n <= f2i0_)).mean()))\n"
    "            f2o = fo_n; f2i = fi_n\n")
rep("        bestJ_ = np.full_like(zl, np.inf); fo_b = f2o.copy(); fi_b = f2i.copy(); nsel_ = np.full_like(zl, -1.0)\n",
    "        bestJ_ = np.full_like(zl, np.inf); fo_b = f2o.copy(); fi_b = f2i.copy(); nsel_ = np.full_like(zl, -1.0); f2o0_ = f2o.copy(); f2i0_ = f2i.copy()\n")
# the interpolation of saved node choices onto this node set (defined once per u*)
rep("    O2, c, nX = geo['O2'], geo['c'], geo['nX']; O = np.sqrt(O2); zl, zlb = zL.ravel(), zLb.ravel()\n",
    "    O2, c, nX = geo['O2'], geo['c'], geo['nX']; O = np.sqrt(O2); zl, zlb = zL.ravel(), zLb.ravel()\n"
    "    def RIO_interp_nodes(a_, log_):\n"
    "        from scipy.interpolate import RegularGridInterpolator as RGI_\n"
    "        S_ = RIG_LD['%.2f' % ust]; uu0, vv0, xx0 = S_['uu'], S_['vv'], S_['xx']\n"
    "        A_ = np.asarray(a_, float).reshape(len(uu0), len(vv0), len(xx0))\n"
    "        f_ = RGI_((uu0, vv0, xx0), np.log(A_) if log_ else A_)\n"
    "        P_ = np.stack(np.meshgrid(np.clip(u[iu], uu0.min(), uu0.max()), np.clip(v, vv0.min(), vv0.max()), np.clip(xg, xx0.min(), xx0.max()), indexing='ij'), -1).reshape(-1, 3)\n"
    "        r_ = f_(P_)\n"
    "        return np.exp(r_) if log_ else r_\n"
    "    if RIG_SAVE: RIG_SV.setdefault('%.2f' % ust, {}).update(uu=u[iu].copy(), vv=v.copy(), xx=np.asarray(xg).copy())\n")
# upsilon: save, or a continuous interpolant loaded
rep("            best_ = np.full(NPT, np.inf); ib_ = np.zeros(NPT, int); EH_ = np.zeros(NPT); EF_ = np.zeros(NPT); GG_ = np.zeros(NPT); ALL_ = []\n"
    "            for k_, U_ in enumerate(UPRE):\n",
    "            best_ = np.full(NPT, np.inf); ib_ = np.zeros(NPT, int); EH_ = np.zeros(NPT); EF_ = np.zeros(NPT); GG_ = np.zeros(NPT); ALL_ = []\n"
    "            UPRE_ = UPRE\n"
    "            if RIG_LD is not None and ('%g|%g' % (mu, x)) in RIG_LD['%.2f' % ust]['ups']:\n"
    "                ups_ = RIO_interp_nodes(RIG_LD['%.2f' % ust]['ups']['%g|%g' % (mu, x)], True)\n"
    "                kT2_ = KS ** 2 - 3 * (1 - ups_) * KT2R; kR2_ = KS ** 2 + (1 / ups_ - 1) * KT2R\n"
    "                Ku_ = np.maximum(np.sqrt(kT2_) / nXb, np.sqrt(kR2_ / lMb)); kGu_ = np.sqrt(kT2_ / nXb ** 2 + 6 * kR2_ / lMb); omu_ = kGu_ / (SQ(7) * Ku_)\n"
    "                UPRE_ = [dict(u=ups_, K=Ku_, kG=kGu_, om=omu_, iw=np.searchsorted(OMGA, omu_ / (1 + 1e-12), side='left'),\n"
    "                              z1=3 * np.sqrt(kT2_ * ZT ** 2 / nXb ** 2 + 6 * kR2_ * DZ1 ** 2 / lMb), z2=2 * DZ2b * kGu_, cap=kGu_ <= KS * kG1b * (1 + 1e-12))]\n"
    "            for k_, U_ in enumerate(UPRE_):\n")
rep("            pk_ = lambda f_: np.stack([U_[f_] for U_ in UPRE])[ib_, AR8]\n",
    "            pk_ = lambda f_: np.stack([np.broadcast_to(U_[f_], (NPT,)) for U_ in UPRE_])[ib_, AR8]\n")
rep("                        ups=np.array(UGR)[ib_], C1v=C1b_, CSh=CShb_, CSf=CSfb_)\n",
    "                        ups=(np.array(UGR)[ib_] if UPRE_ is UPRE else UPRE_[0]['u']), C1v=C1b_, CSh=CShb_, CSf=CSfb_)\n"
    "            if RIG_SAVE and N == 4: RIG_SV.setdefault('%.2f' % ust, {}).setdefault('ups', {})['%g|%g' % (mu, x)] = out_['ups'].copy()\n")
# the rates: margin, loaded (piecewise linear), admissibility
rep("            print('[%s] u* %.2f N %d mu %g: rays + LPs %.0f s' % (TAG, ust, N, mu, time.time() - t0r), flush=True)\n",
    "            if RIG_LD is not None:                                            # RIG-S1: the rates fixed in advance, piecewise linear\n"
    "                S_ = RIG_LD['%.2f' % ust]\n"
    "                for (t1, t2) in PAIRS:\n"
    "                    ao_, ai_ = S_['rates']['%g|%g|%g' % (mu, t1, t2)]\n"
    "                    RATES[(t1, t2)] = (np.interp(uu, S_['uu'], ao_), np.interp(vv, S_['vv'], ai_))\n"
    "            if RIG_SAVE and N == 4:\n"
    "                for (t1, t2) in PAIRS:\n"
    "                    RIG_SV.setdefault('%.2f' % ust, {}).setdefault('rates', {})['%g|%g|%g' % (mu, t1, t2)] = (RATES[(t1, t2)][0].copy(), RATES[(t1, t2)][1].copy())\n"
    "            if RIG_DELTA != 0.0:\n"
    "                RATES = {k_: (v_[0] * (1 + RIG_DELTA), v_[1] * (1 + RIG_DELTA)) for k_, v_ in RATES.items()}\n"
    "            if RIG_ADM:\n"
    "                Braw_ = (1 - THETA) * Bn; adm_ = {}\n"
    "                for (t1, t2) in PAIRS:\n"
    "                    ao_, ai_ = RATES[(t1, t2)]\n"
    "                    Ao_ = np.broadcast_to(((1 - t1) * ao_)[:, None, None], sh).ravel(); Ai_ = np.broadcast_to(((1 - t2) * ai_)[None, :, None], sh).ravel()\n"
    "                    lam_ = RIO.admissible_factor(Braw_, EoN, EiN, Ao_, Ai_)\n"
    "                    rec_ = dict(nodes=float(lam_.max()), nodes_q99=float(np.quantile(lam_, 0.99)))\n"
    "                    if RIG_TILT:\n"
    "                        _l, _fo, _fi, ins_, (t1g, t2g), (Fo_, Fi_) = RIO.tilt(uu, vv, ao_, ai_, ust, vv[-1], KAP, KAP, sh)\n"
    "                        ro_ = np.interp(t1g, uu, ao_); ri_ = np.interp(t2g, vv, ai_)\n"
    "                        Ao2 = np.broadcast_to(((1 - t1) * ro_)[:, :, None], sh).ravel(); Ai2 = np.broadcast_to(((1 - t2) * ri_)[:, :, None], sh).ravel()\n"
    "                        lam2_ = RIO.admissible_factor(Braw_, EoN, EiN, Ao2, Ai2)\n"
    "                        rec_.update(tilt=float(lam2_[np.broadcast_to(ins_[:, :, None], sh).ravel()].max()))\n"
    "                    adm_['%g|%g' % (t1, t2)] = rec_\n"
    "                row.setdefault('rig_adm', {})['%g' % mu] = adm_\n"
    "                print('[rig] admissibility factor (max over the nodes; <= 1 admissible): %s' % {k_: round(v_['nodes'], 5) for k_, v_ in adm_.items()}, flush=True)\n"
    "            print('[%s] u* %.2f N %d mu %g: rays + LPs %.0f s' % (TAG, ust, N, mu, time.time() - t0r), flush=True)\n")
# the tilted domain
rep("""                Phio = np.concatenate([[0], np.cumsum(0.5 * (a_o[1:] + a_o[:-1]) * np.diff(uu))])
                Phii = np.concatenate([[0], np.cumsum(0.5 * (a_i[1:] + a_i[:-1]) * np.diff(vv))])
                phi = Phio[:, None] + Phii[None, :]
                lef = (phi / 2)[:, :, None]; ephi_t = phi[:, -1] / 2
""", """                Phio = np.concatenate([[0], np.cumsum(0.5 * (a_o[1:] + a_o[:-1]) * np.diff(uu))])
                Phii = np.concatenate([[0], np.cumsum(0.5 * (a_i[1:] + a_i[:-1]) * np.diff(vv))])
                phi = Phio[:, None] + Phii[None, :]
                lef = (phi / 2)[:, :, None]; ephi_t = phi[:, -1] / 2
                FO_ = lambda L3_: (L3_ + lef).max(axis=(1, 2)); FI_ = lambda L3_: (L3_ + lef).max(axis=(0, 2))
                if RIG_TILT:                                                    # RIG-S1: D^kappa, phi(tau1, tau2), tilted faces
                    lef, FO_, FI_, _ins, _tt, _FF = RIO.tilt(uu, vv, a_o, a_i, ust, vv[-1], KAP, KAP, sh)
""")
n_ = len(re.findall(r"logtrap\(\(np\.log\(e\['(\w+)'\]\)\.reshape\(sh\) \+ lef\)\.max\(axis=\(1, 2\)\), uu\)", out))
out = re.sub(r"logtrap\(\(np\.log\(e\['(\w+)'\]\)\.reshape\(sh\) \+ lef\)\.max\(axis=\(1, 2\)\), uu\)", r"logtrap(FO_(np.log(e['\1']).reshape(sh)), uu)", out)
m_ = len(re.findall(r"logtrap\(\(np\.log\(e\['(\w+)'\]\)\.reshape\(sh\) \+ lef\)\.max\(axis=\(0, 2\)\), vv\)", out))
out = re.sub(r"logtrap\(\(np\.log\(e\['(\w+)'\]\)\.reshape\(sh\) \+ lef\)\.max\(axis=\(0, 2\)\), vv\)", r"logtrap(FI_(np.log(e['\1']).reshape(sh)), vv)", out)
assert n_ == 4 and m_ == 4, (n_, m_)
rep("    res['%.2f' % ust] = row\n",
    "    res['%.2f' % ust] = row\n"
    "    if RIG_SAVE: np.savez_compressed(RIG_SAVE, d=np.array(RIG_SV, dtype=object))\n")
rep("                                  rfd = dict(route='s', SFoi=cacheO.get(keyS), **capd)\n",
    "                                  rfd = dict(route='s', SFoi=cacheO.get(keyS), **capd)\n"
    "                                  rfd.update(agg=dict(lsupW=lsupW / LN, lStot=lStot / LN, lSF=lSF / LN, lSM=(lSM / LN if lSM is not None else None), conv=math.log10(conv_s),\n"
    "                                                      lclose=lclose / LN, leps_s=leps_s / LN, cvr=math.log10(cr * cvr), Rrho=math.log10(Rrho + rMr), eta0=math.log10(eta0)))\n")
# thresholds from bounds (lem:tl5-hfxi-thresholds (b)): s_theta^Xi and c_* from the closed form c(u) = (1 - u^-2)/2 on [-10, u*]
rep("    cstar = c.min()\n",
    "    cstar = c.min()\n"
    "    RIG_THR = os.environ.get('RIG_THR', '0') == '1'\n"
    "    if RIG_THR:\n"
    "        cfun_ = lambda u_: 0.5 * (1 - 1 / u_ ** 2); cstar_g = cstar; cstar = cfun_(ust); cmax_ = cfun_(-10.0)\n"
    "        row['rig_thr'] = dict(cstar_grid=float(cstar_g), cstar=float(cstar), cmax_grid=float(c.max()), cmax=float(cmax_))\n")
rep("    c1coef = float((np.minimum(c, KAP) / (c + KAP)).min()) / SQ2h          # cap on Sigma_1 per unit vartheta_1\n"
    "    c2coef = float((KAP * c / (1 + KAP * c)).min()) / SQ2h                # cap on Sigma_2 per unit vartheta_2\n",
    "    c1coef = float((np.minimum(c, KAP) / (c + KAP)).min()) / SQ2h          # cap on Sigma_1 per unit vartheta_1\n"
    "    c2coef = float((KAP * c / (1 + KAP * c)).min()) / SQ2h                # cap on Sigma_2 per unit vartheta_2\n"
    "    if RIG_THR:                                                           # the infima in closed form (lower bounds of s_(theta,v))\n"
    "        c1coef_g, c2coef_g = c1coef, c2coef\n"
    "        c1coef = min(min(cmax_, KAP) / (cmax_ + KAP), min(cstar, KAP) / (cstar + KAP)) / SQ2h; c2coef = (KAP * cstar / (1 + KAP * cstar)) / SQ2h\n"
    "        row['rig_thr'].update(c1coef_grid=c1coef_g, c1coef=c1coef, c2coef_grid=c2coef_g, c2coef=c2coef)\n")
# delta_w as a budget of its own (lem:tl5-hfxi-data): delta^Xi = beta eps, A = (beta eta^-1/2 + eta^-1) eps
rep("                          Kc_ = 4 * eta_ ** -1.5 * (1 + eta_ ** -0.5); Ka_ = eta_ ** -0.5 + 1 / eta_\n",
    "                          Kc_ = 4 * eta_ ** -1.5 * (1 + eta_ ** -0.5); Ka_ = eta_ ** -0.5 + 1 / eta_\n"
    "                          if RIG_DW != 1.0:\n"
    "                              Ka_ = RIG_DW * eta_ ** -0.5 + 1 / eta_; Kc_ = 4 * Ka_ / eta_\n")
rep("RIG_DZ2 = [None]; RIG_SV = {}\n", "RIG_DZ2 = [None]; RIG_SV = {}; RIG_DW = float(os.environ.get('RIG_DW', '1'))\n")
# the residual conversion of lem:tl5-hfxi-residual: C_f = 2 S_0[G^q] (gres.py), and the factor 2 max G_J of rho_t
rep("RIG_LD = np.load(RIG_LOADF, allow_pickle=True)['d'].item() if RIG_LOADF else None\n",
    "RIG_LD = np.load(RIG_LOADF, allow_pickle=True)['d'].item() if RIG_LOADF else None\n"
    "RIG_GRESD = None\n"
    "if os.environ.get('RIG_GRES'):\n"
    "    _gp, _gg = os.environ['RIG_GRES'].split('|'); _G = np.load(_gg); _gt, _gs = _G['tg'], _G['sg']\n"
    "    _Gq = None; _Gm = None; _Uu = np.full((len(_gt), len(_gs)), np.nan)\n"
    "    for _fn in sorted(glob.glob(_gp)):\n"
    "        _Z = np.load(_fn); _it, _js = int(_Z['it']), _Z['js']; _mus = list(_Z['mus'])\n"
    "        if _Gq is None: _Gq = np.full((len(_mus), _Z['Gq'].shape[1], len(_gt), len(_gs)), np.nan); _Gm = np.full((len(_mus), _Z['Gmax'].shape[1], len(_gt), len(_gs)), np.nan)\n"
    "        _Gq[:, :, _it, _js] = _Z['Gq'] / (_Z['ric'][None, None, :] / 2 * 7 ** (np.arange(_Z['Gq'].shape[1])[None, :, None] / 2)); _Gm[:, :, _it, _js] = _Z['Gmax']; _Uu[_it, _js] = _Z['U']   # G_j over the program's G_j: interpolated as a ratio\n"
    "    assert not np.isnan(_Gq).any(), 'gres lattice incomplete'\n"
    "    from scipy.interpolate import RegularGridInterpolator as _RGI\n"
    "    _P2 = np.stack(np.meshgrid(np.clip(tg, _gt.min(), _gt.max()), np.clip(sg, _gs.min(), _gs.max()), indexing='ij'), -1).reshape(-1, 2)\n"
    "    RIG_GRESD = dict(mus=_mus, Gq={}, Gm1=_Gm[_mus.index(1.0), :4].max(axis=0), Uu=_Uu)\n"
    "    for _im, _mu in enumerate(_mus):\n"
    "        RIG_GRESD['Gq'][_mu] = [np.repeat(np.exp(_RGI((_gt, _gs), np.log(_Gq[_im, _j]))(_P2)).reshape(len(tg), len(sg))[:, :, None], len(xg), axis=2).ravel() for _j in range(_Gq.shape[1])]\n"
    "    print('[rig] residual conversion from %s: G_j at mu %s' % (_gp, _mus), flush=True)\n")
rep("            conv_s = Snorm(sigN * ric, one2)\n",
    "            conv_s = Snorm(sigN * ric, one2)\n"
    "            if RIG_GRESD is not None:\n"
    "                _mk = [m_ for m_ in RIG_GRESD['mus'] if abs(m_ / mu - 1) < 1e-9][0]\n"
    "                Gj_ = [rr_(a_) * ric / 2 * 7 ** (j_ / 2) for j_, a_ in enumerate(RIG_GRESD['Gq'][_mk])]       # ratio x the program's G_j at the node\n"
    "                Gqq_ = np.sqrt(sum(mu ** j * sum(qq[j][jj] * mu ** (-jj / 2) * 2 * Gj_[jj] for jj in range(j + 1)) ** 2 for j in range(N + 1)))\n"
    "                conv_old_ = conv_s; conv_s = Snorm(Gqq_, one2)\n"
    "                _inD = RIG_GRESD['Uu'] <= ust + 1e-9; Gm1_ = float(RIG_GRESD['Gm1'][_inD].max())\n"
    "                row.setdefault('rig_gres', {})['%g' % mu] = dict(conv_prog=math.log10(conv_old_), conv=math.log10(conv_s), Gmax1=Gm1_, rho_t_factor=math.log10(2 * Gm1_),\n"
    "                    G_over_prog_med=[float(np.median(np.log10(2 * Gj_[j_] / (7 ** (j_ / 2) * ric)))) for j_ in range(N + 1)],\n"
    "                    G_over_prog_max=[float(np.max(np.log10(2 * Gj_[j_] / (7 ** (j_ / 2) * ric)))) for j_ in range(N + 1)])\n"
    "                print('[rig] residual conversion: log10 C_f %.3f (program %.3f); rho_t needs the factor 2 max G_J = 10^%.3f' % (math.log10(conv_s), math.log10(conv_old_), math.log10(2 * Gm1_)), flush=True)\n")
# the exact leading-coefficient terms of def:tl5-hfxi-terms (mexact.py), in the recursion's inputs
rep("    per = CR.per_order_inputs(N, q, ex, geo, GQr, GXr, DZ1, RIG_DZ2[0])\n",
    "    per = CR.per_order_inputs(N, q, ex, geo, GQr, GXr, DZ1, RIG_DZ2[0], RIG_MEXR[0])\n")
rep("RIG_DZ2 = [None]; RIG_SV = {}", "RIG_DZ2 = [None]; RIG_MEXR = [None]; RIG_SV = {}")
rep("RIG_GRESD = None\n",
    "RIG_GRESD = None\n"
    "RIG_MEXD = None\n"
    "if os.environ.get('RIG_MEX'):\n"
    "    _mp, _mg = os.environ['RIG_MEX'].split('|'); _M = np.load(_mg); _mt, _ms, _mx = _M['tg'], _M['sg'], _M['xg']\n"
    "    _A = {}\n"
    "    for _fn in sorted(glob.glob(_mp)):\n"
    "        _Z = np.load(_fn); _it, _js = int(_Z['it']), _Z['js']\n"
    "        for _k in ('Mp', 'Mm', 'Mpar', 'H', 'Hpr', 'Mpr', 'Mf'):\n"
    "            if _k not in _A: _A[_k] = np.full((_Z[_k].shape[0], len(_mt), len(_ms), len(_mx)), np.nan)\n"
    "            _A[_k][:, _it, _js] = _Z[_k].reshape(_Z[_k].shape[0], len(_js), len(_mx))\n"
    "    assert not any(np.isnan(v_).any() for v_ in _A.values()), 'mexact lattice incomplete'\n"
    "    RIG_MEXD = {_k: [RIO.interp_to((_mt, _ms, _mx), np.maximum(_v[_m], 1e-300), tg, sg, xg) for _m in range(_v.shape[0])] for _k, _v in _A.items()}\n"
    "    print('[rig] exact leading-coefficient terms from %s' % _mp, flush=True)\n")
rep("    rr_ = lambda a_: np.asarray(a_).reshape(U.shape)[np.ix_(iu, jv)].ravel()\n",
    "    rr_ = lambda a_: np.asarray(a_).reshape(U.shape)[np.ix_(iu, jv)].ravel()\n"
    "    if RIG_MEXD is not None:\n"
    "        RIG_MEXR[0] = {_k: [rr_(a_) for a_ in _v] for _k, _v in RIG_MEXD.items()}\n"
    "        _rm = lambda a_, b_: float(np.median(np.log10(np.maximum(a_, 1e-300) / np.maximum(b_, 1e-300))))\n"
    "        _rig_mex_rec = dict(m0_vs_exactm=dict(Mp=_rm(RIG_MEXR[0]['Mp'][0], q['ex_mp']), Mpar=_rm(RIG_MEXR[0]['Mpar'][0], q['ex_mpar']), H=_rm(RIG_MEXR[0]['H'][0], q['ex_pi11'])),\n"
    "                              max=[{_k: float(np.max(_v[_m])) for _k, _v in RIG_MEXR[0].items()} for _m in range(4)])\n"
    "        print('[rig] exact terms: %s' % _rig_mex_rec, flush=True)\n")
rep("    uu, vv = u[iu], v\n    row = {}\n", "    uu, vv = u[iu], v\n    row = {}\n    if RIG_MEXD is not None: row['rig_mex'] = _rig_mex_rec\n")
# the tilted domain: the rates' LP re-solved with the rates as functions of (tau1, tau2) (RIG_TILT=1; RIG_TILT=2 keeps the LP's node rates)
rep("RIG_DELTA = float(os.environ.get('RIG_DELTA', '0')); RIG_TILT = os.environ.get('RIG_TILT', '0') == '1'\n",
    "RIG_DELTA = float(os.environ.get('RIG_DELTA', '0')); RIG_TILTM = os.environ.get('RIG_TILT', '0'); RIG_TILT = RIG_TILTM in ('1', '2')\n")
rep("            if RIG_LD is not None:                                            # RIG-S1: the rates fixed in advance, piecewise linear\n",
    "            if RIG_TILTM == '1' and RIG_LD is None:                            # RIG-S1: the LP with the rates as functions of (tau1, tau2)\n"
    "                for (t1, t2) in PAIRS:\n"
    "                    if abs(t1 - t2) < 1e-12:\n"
    "                        ao_, ai_ = RIO.lp_rates_tilt(ar0, RTS, uu, vv, ust, vv[-1], KAP, KAP)\n"
    "                    else:\n"
    "                        ao_, ai_ = RIO.lp_rates_tilt(ar0, RTS, uu, vv, ust, vv[-1], KAP, KAP, wu / (1 - t1), wv / (1 - t2))\n"
    "                    RATES[(t1, t2)] = (ao_ / (1 - t1), ai_ / (1 - t2))\n"
    "            if RIG_LD is not None:                                            # RIG-S1: the rates fixed in advance, piecewise linear\n")
# z from jets pointwise (RIG_ZPT=1): DZ1 and ZT as functions of the point (the recovery lemma's z_Z are pointwise)
rep("        z1p = 3 * math.sqrt(ZT ** 2 + 6 * DZ1 ** 2) if ZPR else SQ(7) * 3 * DZ1         # frak z_1'\n",
    "        z1p = 3 * np.sqrt(ZT ** 2 + 6 * DZ1 ** 2) if ZPR else SQ(7) * 3 * DZ1         # frak z_1'\n")
rep("        print('[rig] z from jets: %s' % row['rig_z'], flush=True)\n",
    "        print('[rig] z from jets: %s' % row['rig_z'], flush=True)\n"
    "        if os.environ.get('RIG_ZPT', '0') == '1':\n"
    "            DZ1 = np.max(np.stack([rr_(RIG_ZD['dZ'][k_]) for k_ in range(1, 7)]), axis=0); ZT_RIG = rr_(RIG_ZD['dZ'][0])\n"
    "            row['rig_z']['pointwise'] = True\n")
rep("        C, qq, a, b, bl = couplings(N, q, ex, geo, GQr, GXr)\n",
    "        C, qq, a, b, bl = couplings(N, q, ex, geo, GQr, GXr)\n"
    "        if RIG_MEXD is not None:\n"
    "            row['rig_mex']['ratio_vs_program'] = {'%d' % k_: v_ for k_, v_ in CR.LAST.items()}\n"
    "            print('[rig] exact terms against the program (log10 median, max, sup ratio): %s' % row['rig_mex']['ratio_vs_program'], flush=True)\n")
open('levelS.py', 'w').write(out)
print('levelS.py written: %d lines (levelG %d)' % (out.count('\n'), src.count('\n')))
