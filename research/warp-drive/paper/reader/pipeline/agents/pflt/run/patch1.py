import sys
f = 'levelM_dz.py'; s = open(f).read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:80])
    s = s.replace(old, new)
# (b) PF_GRES loader, copied from pres2/levelS.py _res2_load (lines 99-114), module level after the growth model
rep("print('[%s] geometry, extras, growth %.0f s' % (TAG, time.time() - t0), flush=True)\nu = U[:, 0, 0]; v = V[0, :, 0]\n",
"""def _res2_load(_spec):                                     # PREFLIGHT (b): copied from pres2/levelS.py _res2_load
    _gp, _gg = _spec.split('|'); _G = np.load(_gg); _gt, _gs = _G['tg'], _G['sg']
    _Gq = None; _Gm = None; _Uu = np.full((len(_gt), len(_gs)), np.nan)
    for _fn in sorted(glob.glob(_gp)):
        _Z = np.load(_fn); _it, _js = int(_Z['it']), _Z['js']; _mus = list(_Z['mus'])
        if _Gq is None: _Gq = np.full((len(_mus), _Z['Gq'].shape[1], len(_gt), len(_gs)), np.nan); _Gm = np.full((len(_mus), _Z['Gmax'].shape[1], len(_gt), len(_gs)), np.nan)
        _Gq[:, :, _it, _js] = _Z['Gq'] / (_Z['ric'][None, None, :] / 2 * 7 ** (np.arange(_Z['Gq'].shape[1])[None, :, None] / 2)); _Gm[:, :, _it, _js] = _Z['Gmax']; _Uu[_it, _js] = _Z['U']
    assert not np.isnan(_Gq).any(), 'gres lattice incomplete'
    from scipy.interpolate import RegularGridInterpolator as _RGI
    _P2 = np.stack(np.meshgrid(np.clip(tg, _gt.min(), _gt.max()), np.clip(sg, _gs.min(), _gs.max()), indexing='ij'), -1).reshape(-1, 2)
    RIG_GRESD = dict(mus=_mus, Gq={}, Gm1=_Gm[_mus.index(1.0), :4].max(axis=0), Uu=_Uu)
    for _im, _mu in enumerate(_mus):
        RIG_GRESD['Gq'][_mu] = [np.repeat(np.exp(_RGI((_gt, _gs), np.log(_Gq[_im, _j]))(_P2)).reshape(len(tg), len(sg))[:, :, None], len(xg), axis=2).ravel() for _j in range(_Gq.shape[1])]
    return RIG_GRESD
PF_GRESD = _res2_load(os.environ['PF_GRES']) if os.environ.get('PF_GRES') else None
if PF_GRESD is not None:
    print('[pflt] residual conversion from %s: G_j at mu %s' % (os.environ['PF_GRES'], PF_GRESD['mus']), flush=True)
PF_K3T = json.load(open(os.environ['PF_K3T']))['table'] if os.environ.get('PF_K3T') else None   # PREFLIGHT (a): L(theta, s_b)
PF_K3FAC = float(os.environ.get('PF_K3FAC', '1'))
PF_HCAP = os.environ.get('PF_HCAP', '0') == '1'                                                  # PREFLIGHT (c): s1 <= HMAX
PF_REC = {}
print('[%s] geometry, extras, growth %.0f s' % (TAG, time.time() - t0), flush=True)
u = U[:, 0, 0]; v = V[0, :, 0]
""")
# rr_ in the u* loop
rep("    q, ex = sub(cdb_all), sub(ex_all)\n    if 'dz1pt' in DZ_PATCH",
    "    q, ex = sub(cdb_all), sub(ex_all)\n    rr_ = lambda a_: np.asarray(a_).reshape(U.shape)[np.ix_(iu, jv)].ravel()   # PREFLIGHT (b)\n    if 'dz1pt' in DZ_PATCH")
# (c) HMAX override
rep("        HMAX = min(float(cstar * KAP / 2), max(min(t1_ * c1coef, t2_ * c2coef) for (t1_, t2_) in PAIRS))   # >= s1^v in every row\n",
    "        HMAX = min(float(cstar * KAP / 2), max(min(t1_ * c1coef, t2_ * c2coef) for (t1_, t2_) in PAIRS))   # >= s1^v in every row\n"
    "        PF_REC['HMAX_list'] = HMAX\n"
    "        if os.environ.get('PF_HMAX'): HMAX = float(os.environ['PF_HMAX'])                     # PREFLIGHT (c)\n"
    "        PF_REC['HMAX'] = HMAX\n")
# (c) R22 / R22Q overrides
rep("        R22T3 = (R22Q if N == 4 else R22)\n",
    "        PF_REC['R22_list'] = {'%g' % m_: v_ for m_, v_ in R22.items()}; PF_REC['R22Q_list'] = {'%g' % m_: v_ for m_, v_ in R22Q.items()}\n"
    "        if os.environ.get('PF_R22'):                                                           # PREFLIGHT (c)\n"
    "            for m__ in list(R22): R22[m__] = float(os.environ['PF_R22'])\n"
    "        if os.environ.get('PF_R22Q'):\n"
    "            for m__ in list(R22Q): R22Q[m__] = float(os.environ['PF_R22Q'])\n"
    "        R22T3 = (R22Q if N == 4 else R22)\n")
# (b) conversion
rep("            sigN = np.sqrt(sum(mu ** j * sum(qq[j][jj] * (7 / mu) ** (jj / 2) for jj in range(j + 1)) ** 2 for j in range(N + 1)))\n            conv_s = Snorm(sigN * ric, one2)\n",
"""            sigN = np.sqrt(sum(mu ** j * sum(qq[j][jj] * (7 / mu) ** (jj / 2) for jj in range(j + 1)) ** 2 for j in range(N + 1)))
            conv_s = Snorm(sigN * ric, one2)
            PF_REC.setdefault('conv_prog', {})['%g' % mu] = math.log10(conv_s)
            if PF_GRESD is not None:                                            # PREFLIGHT (b): copied from pres2/levelS.py 1542-1549
                _mk = [m_ for m_ in PF_GRESD['mus'] if abs(m_ / mu - 1) < 1e-9][0]
                Gj_ = [rr_(a_) * ric / 2 * 7 ** (j_ / 2) for j_, a_ in enumerate(PF_GRESD['Gq'][_mk])]
                Gqq_ = np.sqrt(sum(mu ** j * sum(qq[j][jj] * mu ** (-jj / 2) * 2 * Gj_[jj] for jj in range(j + 1)) ** 2 for j in range(N + 1)))
                conv_s = Snorm(Gqq_, one2)
                _inD = PF_GRESD['Uu'] <= ust + 1e-9; Gm1_ = float(PF_GRESD['Gm1'][_inD].max())
                PF_REC.setdefault('conv_gres', {})['%g' % mu] = math.log10(conv_s); PF_REC.setdefault('rho_t_factor', {})['%g' % mu] = math.log10(2 * Gm1_)
                print('[pflt] residual conversion: log10 C_f %.4f (program %.4f); rho_t factor 10^%.3f' % (math.log10(conv_s), PF_REC['conv_prog']['%g' % mu], math.log10(2 * Gm1_)), flush=True)
            if os.environ.get('PF_STOPCONV'):
                json.dump(PF_REC, open(os.environ['PF_STOPCONV'], 'w')); sys.exit(0)
""")
# (a) K3 floor per (theta, s_b)
rep("                        k3m_ = max(float(k3n.max()), float(os.environ.get('SCOPE_K3F', '0')))  # SCOPE-R: K3 floored at a proved lower bound\n",
"""                        k3m_ = max(float(k3n.max()), float(os.environ.get('SCOPE_K3F', '0')))  # SCOPE-R: K3 floored at a proved lower bound
                        if PF_K3T is not None:                                                         # PREFLIGHT (a): L(theta, s_b) x factor
                            _Lk = PF_K3T['%g|%g' % (th, sb)]
                            PF_REC.setdefault('k3floor', {})['%g|%g' % (th, sb)] = dict(k3n=float(k3n.max()), L=_Lk, floor=PF_K3FAC * _Lk)
                            k3m_ = max(k3m_, PF_K3FAC * _Lk)
""")
# (c) HCAP: s1 <= HMAX
rep("                        smax_ = min(P_['sb'] if P23SB else P_['sb'] / 2, cstar * KAP / 2, capv)\n",
    "                        smax_ = min(P_['sb'] if P23SB else P_['sb'] / 2, cstar * KAP / 2, capv)\n"
    "                        if PF_HCAP: smax_ = min(smax_, HMAX)                                             # PREFLIGHT (c)\n")
open(f, 'w').write(s)
print('patched')
