"""SCOPE-D: build levelD.py from levelG_src.py (= g0w/levelG.py, md5 ee03a96b) with the switches of the direction-resolved
first-order step. With every SD_* switch off, levelD.py computes exactly what levelG.py computes (the 'sd' record is
written only when SD_DIR=1).

Switches (all off by default):
  SD_DIR=1   the direction-resolved first-order step: in the integrand of every first-order constant (route B, eq:tl5-hfa-c1
             in its forms with index j, psi) the part with u_1^-1 |dg|^2 (...)^2 is replaced, point by point, by the smaller of
             itself and (k_dir^(1/2) + l_D^g k_2'^(1/2) + l_J^g (k_2^j)^(1/2))^2 (see NOTES.md / SCOPE-D.md); u_1 is re-formed
             on the new bracket (SD_U1=0 keeps the old rule); C_(1,rho) is scaled by sup |dg^1|/|dg| (SD_RHO=0 keeps it).
  SD_K1=1    frak k_1 replaced by k_gamma = 1 + k'/c + k'^2 b^2 e^2z/((c + k') O2) wherever it enters (C_S and its forms).
  SD_KD=1    (check) k_dir formed with frak k_1 and 2 max(1, k'/c) in place of the sharp k_gamma and 1 + k'/c.
  SD_LEAD=s  (price) the leading directional term k_dir scaled by s (0: the upper figure of the leading term).
"""
import ast, hashlib, os, sys
SRC, DST = 'levelG_src.py', 'levelD.py'
s = open(SRC).read()
assert hashlib.md5(s.encode()).hexdigest() == 'ee03a96b7b73075dfaaf80806039a8e8', 'source is not g0w/levelG.py'

def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, (n, old[:90])
    s = s.replace(old, new)

# P1: geometry of the direction-resolved step, and the lever K
old = "    kk1 = 3 * np.maximum.reduce([np.ones_like(c), KAP / c, KAP ** 2 * bb ** 2 * e2z / ((c + KAP) * O2)])\n"
new = old + (
"    # ---- SCOPE-D: the direction-resolved first-order step (geometry; no effect unless an SD_* switch is set) ----\n"
"    SD_KG = 1 + KAP / c + KAP ** 2 * bb ** 2 * e2z / ((c + KAP) * O2)          # k_gamma: |D_dg Psi|^2 <= k_gamma P_1 (C-S, P_1's weights)\n"
"    assert np.all(SD_KG <= kk1 * (1 + 1e-12)), 'k_gamma > frak k_1'\n"
"    SD_KK1 = kk1.copy()\n"
"    SD_G1 = O * (c + KAP) / np.sqrt(c)                                            # |dg^1|, the E_1 component of dg = e4 - k' e3 + k' b dx\n"
"    SD_RHO = os.environ.get('SD_RHO', os.environ.get('SD_DIR', '0')) == '1'\n"
"    SD_RR = float(np.max(SD_G1 / dgam)); SD_RRF = SD_RR if SD_RHO else 1.0      # sup |dg^1|/|dg|: the scale of C_(1,rho)\n"
"    if os.environ.get('SD_K1', '0') == '1': kk1 = SD_KG                          # lever K: frak k_1 -> k_gamma wherever it enters\n"
"    SD_GT = O * np.sqrt(2 * (c ** 2 + KAP ** 2) / c)                              # |dg~|, dg~ := dg^1 E0 + dg^0 E1 = e4 + k' e3\n"
"    SD_GL2 = KAP ** 2 * bb ** 2 * e2z                                            # |dg^par|^2, the leaf part (the shift)\n"
"    SD_KE1 = (1 / c + 1 / KAP) / (4 * O2)                                         # |D_E1 Psi|^2 <= SD_KE1 P_1\n"
"    SD_KPAR = 1 / ((c + KAP) * O2)                                                # |nabla Psi|^2 <= SD_KPAR P_1\n"
"    SD_TRM = R ** -2 * (np.exp(2 * (Pp + Qq)) + np.exp(-2 * Pp) + np.exp(-2 * Qq))   # tr M^-1 (eigenvalues of M, eq:tl5-hf-lambda)\n"
"    SD_IT2 = 1 / nX ** 2; SD_IL = 1 / q['lamM']\n"
"    assert np.all(SD_TRM >= SD_IL * (1 - 1e-6)) and np.all(SD_TRM <= 3 * SD_IL * (1 + 1e-6)), 'tr M^-1 against lambda_M'\n"
"    if os.environ.get('SD_KD', '0') == '1':\n"
"        SD_KGd = SD_KK1; SD_KGTd = 2 * np.maximum(1.0, KAP / c)\n"
"    else:\n"
"        SD_KGd = SD_KG; SD_KGTd = 1 + KAP / c                                     # |D_dg~ Psi|^2 <= (1 + k'/c) P_1\n"
"    _A0 = SD_IT2 * SD_KGd; _a = SD_IT2 * SD_KGTd; _B0 = SD_IL * SD_KGd; _b = SD_IL * SD_GL2 * SD_KE1 + SD_TRM * SD_G1 ** 2 * SD_KPAR\n"
"    _lo = np.zeros_like(_A0); _hi = np.ones_like(_A0)\n"
"    for _i in range(80):                                                          # min over theta_T of max(kappa_T, kappa_R)\n"
"        _m = 0.5 * (_lo + _hi); _up = (_A0 + _a / _m) > (_B0 + _b / (1 - _m)); _lo = np.where(_up, _m, _lo); _hi = np.where(_up, _hi, _m)\n"
"    _m = 0.5 * (_lo + _hi); SD_KDIR = np.maximum(_A0 + _a / _m, _B0 + _b / (1 - _m)); SD_PT = _m\n"
"    _al = np.sqrt(SD_IT2) * SD_GT; _be = np.sqrt(SD_IL * SD_GL2 + SD_TRM * SD_G1 ** 2)\n"
"    _m11 = SD_IT2 * dgam ** 2 + _al ** 2; _m22 = SD_IL * dgam ** 2 + _be ** 2; _m12 = _al * _be\n"
"    SD_LZ = np.sqrt((_m11 + _m22) / 2 + np.sqrt((_m11 - _m22) ** 2 / 4 + _m12 ** 2))   # operator norm of L_gamma (the terms w)\n"
"    SD_GEO = dict(kg_over_k1=[float(np.quantile(SD_KG / SD_KK1, p_)) for p_ in (0, 0.5, 1)], RR=SD_RR,\n"
"                  kdir_T_share=float(np.mean(_A0 + _a / _m >= _B0 + _b / (1 - _m) - 1e-12)), pT=[float(np.quantile(SD_PT, p_)) for p_ in (0, 0.5, 1)],\n"
"                  kdir_over_dg2k2p_Krec2=[float(np.quantile(SD_KDIR / (dgam ** 2 * np.maximum(1 / nX, 1 / np.sqrt(q['lamM'])) ** 2 * np.maximum(1 / c, 1 / KAP) / (2 * O2)), p_)) for p_ in (0, 0.1, 0.5, 0.9, 1)])\n"
"    print('[SD] geometry %s' % SD_GEO, flush=True)\n")
rep(old, new)

# P2: the new bracket, before u1n
old = "        U1N = {}\n        def u1n(mu, x):"
new = (
"        SD_DIR = os.environ.get('SD_DIR', '0') == '1'; SD_U1 = os.environ.get('SD_U1', '1') == '1'\n"
"        SD_LEAD = float(os.environ.get('SD_LEAD', '1'))\n"
"        assert (not SD_DIR) or (U_B1 and not U_EXACT), 'SD_DIR acts on the route-B integrand'\n"
"        SDREC = {}; SDG = dict(max_new_over_old=0.0, ncalls=0)\n"
"        def sdY(mu, x, n, s2, s3, rf, wp, km_):\n"
"            # SCOPE-D: (k_dir^1/2 + l_D^g k_2'^1/2 + l_J^g (k_2^j)^1/2)^2, the transport term of the direction-resolved step\n"
"            kp = K1M[mu][N - 1]; K_ = KSK\n"
"            if rf:\n"
"                K_ = KRR; kp = kp - KSK * (1 + math.sqrt(mu) * DZP) + KRR * (1 + math.sqrt(mu) * DZP)\n"
"            nl_ = P21NL * s2 * SQ(43 * n) / (1 - x)\n"
"            lDg = SD_G1 * K_ * nl_ * (R22F(mu) * x + HMAX)\n"
"            lJg = (math.sqrt(mu) * (SD_LZ * DZP + dgam * RS) + SD_G1 * s3 * FA * SQ(43 * n / 2) * ALM[mu]\n"
"                   + SD_G1 * nl_ * (R22F(mu) * x * (kp - K_ + 2) + HMAX * (kp - K_ + 2 * x)) + dgam * np.sqrt(2 * wp))\n"
"            a_ = np.sqrt(SD_LEAD * SD_KDIR); b_ = lDg * np.sqrt(k2p_); c_ = lJg * np.sqrt(km_)\n"
"            return (a_ + b_ + c_) ** 2, (a_, b_, c_)\n"
"        U1N = {}\n"
"        def u1n(mu, x):")
rep(old, new)

old = ("                        X_ = (m1 * np.sqrt(k2p_) + np.sqrt(wp * kmuW_)) ** 2; Y_ = dgam ** 2 * (lD * np.sqrt(k2p_) + (lJ + np.sqrt(2 * wp)) * np.sqrt(kmuW_)) ** 2\n")
new = old + (
"                        if SD_DIR and SD_U1:\n"
"                            Y_ = np.minimum(Y_, sdY(mu, x, UFAM, 1.0, 1.0, (T_FACE if U_U1RF else (T_FACE and T_U1R)), wp, kmuW_)[0])\n")
rep(old, new)

old = ("            if U_B1:\n"
"                gQ = R ** -3 * (cX * (m1 * np.sqrt(k2p_) + np.sqrt(wp * kmu_)) ** 2 + cY * dgam ** 2 * (lD * np.sqrt(k2p_) + (lJ + np.sqrt(2 * wp)) * np.sqrt(kmu_)) ** 2)\n"
"                return gQ, None, None\n")
new = (
"            if U_B1:\n"
"                YI_ = dgam ** 2 * (lD * np.sqrt(k2p_) + (lJ + np.sqrt(2 * wp)) * np.sqrt(kmu_)) ** 2\n"
"                if SD_DIR:\n"
"                    YN_, pr_ = sdY(mu, x, n, s2, s3, rf, wp, kmu_)\n"
"                    if n == 7 and s2 == 1.0 and s3 == 1.0 and abs(x - XD) < 1e-12 and rf == T_FACE and mu not in SDREC:\n"
"                        q_ = lambda a__: [float(np.quantile(a__, p__)) for p__ in (0, 0.1, 0.5, 0.9, 1)]\n"
"                        SDREC[mu] = dict(x=x, l10_new_over_old=q_(0.5 * np.log10(YN_ / YI_)), frac_new=float(np.mean(YN_ < YI_)),\n"
"                                         lead=q_(pr_[0] / np.sqrt(YN_)), lD=q_(pr_[1] / np.sqrt(YN_)), lJ=q_(pr_[2] / np.sqrt(YN_)),\n"
"                                         old_lead=q_(dgam * KRR * np.sqrt(k2p_) / np.sqrt(YI_)))\n"
"                    SDG['max_new_over_old'] = max(SDG['max_new_over_old'], float(np.max(YN_ / YI_))); SDG['ncalls'] += 1\n"
"                    YI_ = np.minimum(YI_, YN_)\n"
"                gQ = R ** -3 * (cX * (m1 * np.sqrt(k2p_) + np.sqrt(wp * kmu_)) ** 2 + cY * YI_)\n"
"                return gQ, None, None\n")
rep(old, new)

# P3: C_(1,rho) with |dg^1| in place of |dg| (a uniform conservative scale, sup over the points)
rep("float(os.environ.get('G0K_C1RS', '1'))", "float(os.environ.get('G0K_C1RS', '1')) * SD_RRF", count=2)

# P4: the records
old = "        row[str(N)] = out\n"
new = ("        if SD_DIR or os.environ.get('SD_K1', '0') == '1':\n"
       "            row.setdefault('sd', {})['%d' % N] = dict(geo=SD_GEO, glob=SDG, rec={'%g' % m_: v_ for m_, v_ in SDREC.items()}, dir=SD_DIR, k1=os.environ.get('SD_K1', '0'),\n"
       "                                                      lead=SD_LEAD, u1=SD_U1, rho=SD_RHO, kd=os.environ.get('SD_KD', '0'))\n"
       "            print('[SD] N %d rec %s' % (N, row['sd']['%d' % N]['rec']), flush=True)\n") + old
rep(old, new)

ast.parse(s)
tmp = DST + '.tmp'
open(tmp, 'w').write(s)
os.replace(tmp, DST)
print('wrote', DST, hashlib.md5(s.encode()).hexdigest())
