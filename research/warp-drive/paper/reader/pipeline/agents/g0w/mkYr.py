"""Build levelY.py from g0v/levelX.py (G0v's program, unchanged there) with the P-GRD21 switches:
P21S=1  : per-point seed forms (alpha^2 = 2 O^2/c, beta^2 = 2 c O^2, rho^2 = R^2 at each point) in every face family
          except the level-4 products (face4opt) and the kappa records; the leaf factor C_(E,r)^chi/C_(E,0)
          (lem:tl5-hfchi-leaf) applied as a scalar, conservative (its largest value over the faces, at the largest mu).
P21PT=1 : the upper figure: every first-order family constant of the one-family path and C_S^(f), C_S^(h) replaced by
          their point values (the function under the supremum at p, the form of p fitted per point, L = 0).
P21DIAG=1: print the diagnostics of the seed forms and exit after the kappa record."""
import ast
S = open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0v/levelX.py', encoding='utf-8').read()
def rep(old, new, cnt=1):
    global S
    assert S.count(old) == cnt, (S.count(old), old[:80])
    S = S.replace(old, new)

# 1. after SEED1/SEED2: the per-point seed arrays, derivatives, leaf factor
old = "    SEED1 = RS_(np.log(2 * O2 / (c * R ** 2))); SEED2 = RS_(np.log(2 * c * O2 / R ** 2))\n"
new = old + '''    P21S = os.environ.get('P21S', '0') == '1'; P21PT = os.environ.get('P21PT', '0') == '1'
    def _ptv(t1a, t2a):
        aa_ = DU2 / np.exp(t1a); dd_ = RXX; off2_ = BR2 / np.exp(t1a); vq_ = DV2 / np.exp(t2a)
        hm_ = 0.5 * (aa_ + dd_); disc_ = np.sqrt((0.5 * (aa_ - dd_)) ** 2 + off2_); lo_ = np.maximum(hm_ - disc_, 1e-300)
        return (np.log(np.maximum(np.maximum(hm_ + disc_, vq_), np.maximum(M11, M22))),
                np.log(np.minimum(np.minimum(lo_, vq_), np.minimum(M11, M22))))
    LR2_ = RS_(np.log(R ** 2))
    LMXS_, LMNS_ = _ptv(SEED1, SEED2); LMXS_ = LMXS_ - LR2_; LMNS_ = LMNS_ - LR2_
    XG_ = RS_(x)[0, 0, :]
    P21XM = os.environ.get('P21X', '0'); P21X = P21XM in ('1', '2')
    D1_ = SEED1 - SEED1.mean(axis=2, keepdims=True); D2_ = SEED2 - SEED2.mean(axis=2, keepdims=True); D3_ = (LR2_ - LR2_.mean(axis=2, keepdims=True)) if P21XM == '1' else 0.0 * LR2_
    if P21X:
        LA_ = 0.5 * D1_; LB_ = 0.5 * D2_; LRo_ = 0.5 * D3_
    else:
        LA_ = RS_(0.5 * np.log(2 * O2 / c)); LB_ = RS_(0.5 * np.log(2 * c * O2)); LRo_ = RS_(np.log(R))
    _dx = lambda F_: np.gradient(F_, XG_, axis=2)
    S1x_ = 4 * (1 - XG_ ** 2); S2x_ = -16 * XG_ * (1 - XG_ ** 2); S3x_ = 16 * (1 + XG_ ** 2)
    lw2_ = 0.0; lww2_ = 0.0
    for F_ in (LA_, LB_, LRo_):
        f1_ = _dx(F_); f2_ = _dx(f1_)
        lw2_ = lw2_ + S1x_ * f1_ ** 2
        lww2_ = lww2_ + f2_ ** 2 * S1x_ ** 2 + 2 * f2_ * f1_ * S2x_ + f1_ ** 2 * S3x_
    LWo_ = np.sqrt(lw2_); LWWo_ = np.sqrt(np.maximum(lww2_, 0.0))
    def p21fac(r_, mu_, y0f=1.0):
        y0_ = y0f * mu_ ** -2; y1_ = 1.0 / mu_
        e_ = np.sqrt(r_ ** 2 * LWo_ ** 2 * (y1_ / y0_ + 4 / y1_) + (r_ * LWWo_ + r_ ** 2 * LWo_ ** 2) ** 2 / y0_)
        return 1 + e_.max(axis=2)
    _dg = lambda F_: np.gradient(F_, vv, axis=1) - KAP * np.gradient(F_, uu, axis=0)
    LGAM_ = np.maximum(0.0, np.maximum.reduce([-_dg(LA_), -_dg(LB_), -_dg(LRo_)]))
    _q = lambda a_: [float(np.quantile(a_, p_)) for p_ in (0.0, 0.5, 0.9, 1.0)]
    row['p21'] = dict(lw=_q(LWo_), lww=_q(LWWo_), lgam=_q(LGAM_), lgam_pos=float((LGAM_ > 1e-12).mean()),
                      kap_pt=_q(np.exp(0.5 * (LMXS_ - LMNS_))), lmx=_q(LMXS_), lmn=_q(LMNS_),
                      fac3={'%g' % m_: float(p21fac(3, m_).max()) for m_ in MUS}, fac2={'%g' % m_: float(p21fac(2, m_).max()) for m_ in MUS},
                      fac2h={'%g|%g' % (m_, t_): float(p21fac(2, m_, t_).max()) for m_ in MUS for t_ in (0.03, 0.01, 0.003, 1e-3)},
                      dLA_dx=_q(np.abs(_dx(LA_))), dLR_dx=_q(np.abs(_dx(LRo_))), xg=[float(z_) for z_ in XG_])
    print('[%s] u* %.2f P21 diag: %s' % (TAG, ust, row['p21']), flush=True)
'''
rep(old, new)
# 2. mvals: per-point seed forms
old = "    def mvals(t1, t2, a, vsl=slice(None)):\n        A2 = np.exp(t1)[:, None, None]; B2 = np.exp(t2)[:, None, None]\n"
new = '''    def mvals(t1, t2, a, vsl=slice(None), pt=True):
        if P21S and pt:
            n_ = np.size(t1); X_ = LMXS_[a][vsl]; N_ = LMNS_[a][vsl]
            return np.broadcast_to(X_[None], (n_,) + X_.shape), np.broadcast_to(N_[None], (n_,) + N_.shape)
        if P21X and pt:
            A2 = np.exp(t1)[:, None, None] * np.exp(D1_[a][vsl])[None]; B2 = np.exp(t2)[:, None, None] * np.exp(D2_[a][vsl])[None]; E3 = np.exp(D3_[a][vsl])[None]
            aa = DU2[a][vsl][None] / A2; dd = RXX[a][vsl][None] / E3; off2 = BR2[a][vsl][None] / (A2 * E3)
            vq = DV2[a][vsl][None] / B2; mm1 = M11[a][vsl][None] / E3; mm2 = M22[a][vsl][None] / E3
            hm = 0.5 * (aa + dd); disc = np.sqrt((0.5 * (aa - dd)) ** 2 + off2)
            lo = np.maximum(hm - disc, 1e-300)
            lmax = np.maximum(np.maximum(hm + disc, vq), np.maximum(mm1, mm2))
            lmin = np.minimum(np.minimum(lo, vq), np.minimum(mm1, mm2))
            return np.log(lmax), np.log(lmin)
        A2 = np.exp(t1)[:, None, None]; B2 = np.exp(t2)[:, None, None]
'''
rep(old, new)
# face4opt keeps its own forms
rep("                lmx, lmn = mvals(t1, t2, a)\n                o = ((-3 * lmn", "                lmx, lmn = mvals(t1, t2, a, pt=False)\n                o = ((-3 * lmn")
# kappa records keep the old meaning
rep("            lmx_, lmn_ = mvals(SEED1[a, b], SEED2[a, b], a)\n", "            lmx_, lmn_ = mvals(SEED1[a, b], SEED2[a, b], a, pt=False)\n")
rep("            lmx_, lmn_ = mvals(np.array([np.median(SEED1[a, b])]), np.array([np.median(SEED2[a, b])]), a)\n",
    "            lmx_, lmn_ = mvals(np.array([np.median(SEED1[a, b])]), np.array([np.median(SEED2[a, b])]), a, pt=False)\n")
old = "    row['kappa'] = KAPPA\n"
new = old + "    if os.environ.get('P21DIAG') == '1':\n        print('P21DIAG exit', flush=True); sys.exit(0)\n"
rep(old, new)
# 3. the leaf factor, scalar and conservative: scale the leaf constants after QY
old = "    row['qy'] = {'%g|%g' % k_: v_ for k_, v_ in QY.items()}; row['fr'] = FR\n"
new = '''    if P21S or P21X:
        P21F3 = float(p21fac(3, max(MUS)).max()); P21F2 = float(p21fac(2, max(MUS)).max())
        CSH = {2: CSH[2] * P21F2 ** 2, 3: CSH[3] * P21F3 ** 2, 4: CSH[4] * P21F3 ** 2}
        FR = {r_: (math.sqrt(CSH[r_] / (6 * CE[r_])) if SHARP else 1.0) for r_ in (2, 3, 4)}
        P21HF = lambda t_: float(p21fac(2, max(MUS), t_).max()) / P21F2
        row['p21f'] = dict(F3=P21F3, F2=P21F2)
''' + old
rep(old, new)
# the word h with its own leaf weight t: the extra factor
old = "                        CSh_ = rho_ * out_['h'][0] if RF_H else CSx.copy()\n"
new = "                        CSh_ = (rho_ * out_['h'][0] if RF_H else CSx.copy()) * (P21HF(t_) if (P21S or P21X) else 1.0)\n"
rep(old, new)

# 4. the cost of the seed forms along the curves (l_gamma, scalar and conservative: its largest value)
old = "    row['p21'] = dict(lw=_q(LWo_)"
new = "    P21LG = float(LGAM_.max()) if P21S else 0.0\n    row['p21'] = dict(lw=_q(LWo_)"
rep(old, new)
rep("            cX = ((u + 6 * Ddg) if U_A1 else (u + 18 * Ddg ** 2 / u)) + float(os.environ.get('P20L', '0')); cY",
    "            cX = ((u + 6 * Ddg) if U_A1 else (u + 18 * Ddg ** 2 / u)) + float(os.environ.get('P20L', '0')) + 6 * P21LG; cY")
rep("                gSl = R ** -3 * 2 * np.sqrt(XST_ * YS_); gSo = R ** -3 * ((1 + 8 * Ddg ** 2) / (2 * O2 * zlb) + 2 * kk1)\n",
    "                gSl = R ** -3 * (2 * np.sqrt(XST_ * YS_) + 4 * P21LG * XST_); gSo = R ** -3 * ((1 + 8 * Ddg ** 2 + 4 * P21LG) / (2 * O2 * zlb) + 2 * kk1)\n")
rep("                        FW_, gf_, gh_ = mk_(XS_, kmu_, L0V)                                   # the integrands\n",
    "                        FW_, gf_, gh_ = mk_(XS_, kmu_, L0V + 4 * P21LG)                       # the integrands (P21: the cost 4 l_gamma)\n")
# 5. the upper figure: point values (the best form at each point, the function under the supremum at p)
old = "    P21LG = float(LGAM_.max()) if P21S else 0.0\n"
new = old + """    if P21PT:
        DK_ = None
        for d1_ in np.arange(-3, 3.001, 0.1):
            for d2_ in np.arange(-3, 3.001, 0.1):
                X_, N_ = _ptv(SEED1 + d1_, SEED2 + d2_); D_ = X_ - N_
                DK_ = D_ if DK_ is None else np.minimum(DK_, D_)
        DKOPT_ = DK_.ravel()
        row['p21pt'] = dict(kap_opt=_q(np.exp(0.5 * DK_)), kap_seed=_q(np.exp(0.5 * (LMXS_ - LMNS_))))
        print('[%s] u* %.2f P21 pt: %s' % (TAG, ust, row['p21pt']), flush=True)
"""
rep(old, new)
for ln in ("                        W_ = val_(famF(LMsel_, gg_[0], gXof(mu_, 'U'), Lsel_))\n",):
    rep(ln, ln.replace("W_ = val_(famF(LMsel_, gg_[0], gXof(mu_, 'U'), Lsel_))",
        "W_ = (np.sqrt(CSH3 * np.exp(3 * DKOPT_ + np.log(gg_[0].ravel()))).reshape(sh) if P21PT else val_(famF(LMsel_, gg_[0], gXof(mu_, 'U'), Lsel_)))"), 2)
rep("                CSl = np.where(m_[:, :, None], CA_, CB_).ravel() * FR[2]\n",
    "                CSl = np.where(m_[:, :, None], CA_, CB_).ravel() * FR[2]\n                if P21PT:\n                    CSl = np.sqrt(6 * CE[2] * np.exp(2 * DKOPT_) * np.minimum(gSo, gSl)) * FR[2]\n")
rep("                            cands0_[k_] = [cnd(lWa_, lFa_[1 + i_]), cnd(lWn_, lFnx_[i_]), cnd(lWr_, lFxr_[j_])]\n",
    "                            cands0_[k_] = [cnd(lWa_, lFa_[1 + i_]), cnd(lWn_, lFnx_[i_]), cnd(lWr_, lFxr_[j_])]\n"
    "                            if P21PT:\n"
    "                                _pv = np.sqrt(6 * CE[2] * np.exp(2 * DKOPT_ + RFLN[RFIN[(mu_, t_, k_)]].ravel())) * FR[2]; cands0_[k_] = [_pv, _pv, _pv]\n")

# 6. a price, not a theorem: the nonlinear parts of the l's (kind 2) scaled by P21NL
rep("            lD = K_ * (1 + s2 * SQ(43 * n) * x / (1 - x))\n",
    "            lD = K_ * (1 + P21NL * s2 * SQ(43 * n) * x / (1 - x))\n")
rep("s2 * SQ(43 * n) * x * (kp - K_ + 2) / (1 - x)\n", "P21NL * s2 * SQ(43 * n) * x * (kp - K_ + 2) / (1 - x)\n")
rep("    P21S = os.environ.get('P21S', '0') == '1'; P21PT", "    P21NL = float(os.environ.get('P21NL', '1')); P21S = os.environ.get('P21S', '0') == '1'; P21PT")

# 7. the cost l_gamma per point (default), for the forms of S and X
rep("    P21LG = float(LGAM_.max()) if P21S else 0.0\n",
    "    P21LG = (LGAM_.ravel() if os.environ.get('P21LGPT', '1') == '1' else float(LGAM_.max())) if (P21S or P21X) else 0.0\n")
ast.parse(S)
open('levelY_rebuilt.py', 'w', encoding='utf-8').write(S)
print('levelY.py written', len(S))
