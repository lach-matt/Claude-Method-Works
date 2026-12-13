"""DZ-FIX: levelJ_ref.py (= pgrd25/levelJ.py, md5 f8fc0999) -> levelJ_dz.py.  Only the inputs that are not bounds are
patched, each by a switch (env DZ_PATCH, comma list; empty: the evaluation exactly as before):
  dz1     DZ1 (levelJ:18; used at 99, 102, 291, 337, 739, 749, 757, 1118, 1297, 1467, 1619, 1640, 1802) -> the PROVED upper
          bound of sup_(D^kappa) max_Z |D Z| for the case (rig5w/sup_s<seed>_<dom>_o1.json 'U');
  zt      ZT (levelJ:718) -> the PROVED upper bound of sup_(D^kappa) |D T| (same files);
  dz2     DZ2 = HS max(nX, Kmax) (levelJ:90 and 736) -> at each grid point the PROVED upper bound of max_Z |D^2 Z| on a
          thin box around the point (encl.py; order2's Gram form of the mixed rotations);
  dz2max  DZ2 -> max(that bound, the old estimate) (correction only, no tightening);
  zfr     frak z (levelJ:337) -> at each grid point the PROVED Gram upper bound (tier2g, the T, K12, K34 terms and
          lambda_max(G0 + 4 H0)/4 for the mixed rotations) on the thin box;
  zfrmax  frak z -> max(that bound, the old form (with DZ1 as it stands in the run)).
The mapping of the evaluation's grid points to S-RIG's chart is checked in the run (containment of the evaluation's own
|T|, |D T| and Kmax^2 in the thin-box enclosures), and recorded with the values used in row['dzfix']."""
import hashlib, sys
src = open('levelJ_ref.py').read()
assert hashlib.md5(src.encode()).hexdigest() == 'f8fc09998b0015d19cd9497d6324542d'

def rep(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old)
    src = src.replace(old, new)

rep("DZ1 = {1: 2.19, 2: 1.78}[SEED]  # max_Z |D Z| (G0b gradZ.py, record)\n",
    "DZ1 = {1: 2.19, 2: 1.78}[SEED]  # max_Z |D Z| (G0b gradZ.py, record)\n"
    "# ---- DZ-FIX (S/dzfix/mkdz.py): the inputs that are not bounds made valid, by switch (DZ_PATCH; empty = as before) ----\n"
    "DZ_PATCH = set(a_ for a_ in os.environ.get('DZ_PATCH', '').split(',') if a_)\n"
    "assert DZ_PATCH <= {'dz1', 'zt', 'dz2', 'dz2max', 'zfr', 'zfrmax'}, DZ_PATCH\n"
    "assert not ({'dz2', 'dz2max'} <= DZ_PATCH or {'zfr', 'zfrmax'} <= DZ_PATCH), DZ_PATCH\n"
    "DZ1_REC = DZ1\n"
    "DZ1_PRV = {(1, 'A'): 2.13993383686261, (2, 'A'): 1.9582448999488973, (1, 'S'): 2.516179038081249, (2, 'S'): 2.1794841225226826}  # PROVED U\n"
    "ZT_PRV = {(1, 'A'): 0.3252310331511883, (2, 'A'): 0.19211815934722232, (1, 'S'): 1.3278979831576658, (2, 'S'): 0.9245150431171034}  # PROVED U\n"
    "DZ_PT = bool(DZ_PATCH & {'dz2', 'dz2max', 'zfr', 'zfrmax'})\n"
    "DZ_ENCL = os.environ.get('DZ_ENCL', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'encl_s%d.npz' % SEED))\n")

rep("ex_all = PX.extra(F, U, V, X)\n",
    "ex_all = PX.extra(F, U, V, X)\n"
    "DZ_MAP = {}\n"
    "if DZ_PT:                                                     # DZ-FIX: thin-box enclosures at the grid points (encl.py)\n"
    "    _E = np.load(DZ_ENCL)\n"
    "    assert U.shape == (NT, NS, NX) and int(_E['done']) == U.size == len(_E['P']), (U.shape, int(_E['done']))\n"
    "    _P = np.array([[t_, s_, x_] for t_ in tg for s_ in sg for x_ in xg])\n"
    "    assert np.all(_E['boxes'][:, :, 0] <= _P) and np.all(_P <= _E['boxes'][:, :, 1]), 'grid point outside its box'\n"
    "    _Km2 = (ex_all['R'] * np.maximum.reduce([np.exp(-(ex_all['P'] + ex_all['Q'])), np.exp(ex_all['P']), np.exp(ex_all['Q'])])) ** 2\n"
    "    for nm_, v_, k_ in (('nT', geo_all['nX'], 'nT'), ('DT', ex_all['DT'], 'DT'), ('K2max', _Km2, 'K2max')):\n"
    "        v_ = np.ravel(v_); up_, lo_ = _E[k_ + '_up'], _E[k_ + '_lo']\n"
    "        DZ_MAP[nm_] = dict(n=int(v_.size), in_up=float(np.mean(v_ <= up_ * (1 + 1e-9))), in_lo=float(np.mean(v_ >= lo_ * (1 - 1e-9))),\n"
    "                           rel_dev_up_max=float(np.max(v_ / up_ - 1)))\n"
    "    print('[DZ] mapping check %s' % DZ_MAP, flush=True)\n"
    "    # K2max is diagnostic only: the program's Kmax^2 is S-RIG's lambda-bar_M (max over the whole rotation orbit), tier2g's\n"
    "    # K2max the max over the six rotations K12, K34 only; the mapping is carried by |T| and |D T| (both directions)\n"
    "    assert all(DZ_MAP[k_]['in_up'] == 1.0 and DZ_MAP[k_]['in_lo'] == 1.0 for k_ in ('nT', 'DT')), DZ_MAP\n"
    "    assert np.all(np.isfinite(_E['DDZmax_up'])) and np.all(np.isfinite(_E['zfr_up']))\n"
    "    ex_all['DZ2P'] = np.array(_E['DDZmax_up'], float).reshape(U.shape); ex_all['ZFRP'] = np.array(_E['zfr_up'], float).reshape(U.shape)\n"
    "    ex_all['DZ2L'] = np.array(_E['DDZmax_lo'], float).reshape(U.shape); ex_all['DZMP'] = np.array(_E['DZmax_up'], float).reshape(U.shape)\n"
    "    ex_all['DTP'] = np.array(_E['DT_up'], float).reshape(U.shape)\n"
    "    for k_ in ('mayA', 'sureA', 'mayS', 'sureS'): ex_all['F_' + k_] = np.array(_E[k_], float).reshape(U.shape)\n"
    "    if os.environ.get('DZ_EXIT') == '1': sys.exit(0)                    # mapping check only\n")

rep("    DZ2 = ex['HS'] * np.maximum(nX, Kmax)                     # estimate: D^2 Z = Riem(Z, .) for a Killing field\n",
    "    DZ2 = ex['HS'] * np.maximum(nX, Kmax)                     # estimate: D^2 Z = Riem(Z, .) for a Killing field\n"
    "    if 'dz2' in DZ_PATCH: DZ2 = ex['DZ2P']                    # DZ-FIX: PROVED upper bound at the point\n"
    "    elif 'dz2max' in DZ_PATCH: DZ2 = np.maximum(ex['DZ2P'], DZ2)\n")

rep("for ust in USTARS:\n",
    "for ust in USTARS:\n"
    "    DZ_DOM = 'A' if ust < -1.5 else 'S'\n"
    "    DZ1 = DZ1_PRV[(SEED, DZ_DOM)] if 'dz1' in DZ_PATCH else DZ1_REC                      # DZ-FIX\n")

rep("    row = {}\n",
    "    row = {}\n"
    "    row['dzfix'] = dict(patch=sorted(DZ_PATCH), dom=DZ_DOM, DZ1=DZ1, DZ1_rec=DZ1_REC, ZT=(ZT_PRV[(SEED, DZ_DOM)] if 'zt' in DZ_PATCH else {1: 1.41, 2: 0.93}[SEED]),\n"
    "                        encl=(DZ_ENCL if DZ_PT else None), mapping=DZ_MAP)\n")

rep("    zfr = np.maximum(np.sqrt(nX ** 2 + 4 * ex['DT'] ** 2), np.sqrt(Kmax ** 2 + 4 * DZ1 ** 2))      # frak z\n",
    "    zfr = np.maximum(np.sqrt(nX ** 2 + 4 * ex['DT'] ** 2), np.sqrt(Kmax ** 2 + 4 * DZ1 ** 2))      # frak z\n"
    "    if DZ_PT:\n"
    "        row['dzfix']['zfr_old_over_gram'] = [float(a_) for a_ in np.quantile(zfr / ex['ZFRP'], [0, 0.01, 0.5, 0.99, 1])]\n"
    "        row['dzfix']['dz2_old_over_prv'] = [float(a_) for a_ in np.quantile(ex['HS'] * np.maximum(nX, Kmax) / ex['DZ2P'], [0, 0.01, 0.5, 0.99, 1])]\n"
    "        row['dzfix']['dz2_prv_max'] = float(np.max(ex['DZ2P'])); row['dzfix']['zfr_gram_max'] = float(np.max(ex['ZFRP']))\n"
    "        _dz2o = ex['HS'] * np.maximum(nX, Kmax); _may = ex['F_may' + DZ_DOM] > 0; _sure = ex['F_sure' + DZ_DOM] > 0\n"
    "        row['dzfix']['grid'] = dict(n=int(_may.size), may=int(_may.sum()), sure=int(_sure.sum()),\n"
    "            dzmax_pt_max=float(ex['DZMP'].max()), dzmax_pt_max_may=float(ex['DZMP'][_may].max()), dt_pt_max=float(ex['DTP'].max()),\n"
    "            dt_pt_max_may=float(ex['DTP'][_may].max()), dz1_prv=DZ1_PRV[(SEED, DZ_DOM)], zt_prv=ZT_PRV[(SEED, DZ_DOM)],\n"
    "            n_dzmax_above_dz1rec=int(np.sum(ex['DZMP'] > DZ1_REC)), n_dzmax_above_dz1prv=int(np.sum(ex['DZMP'] > DZ1_PRV[(SEED, DZ_DOM)])),\n"
    "            n_dt_above_ztprv=int(np.sum(ex['DTP'] > ZT_PRV[(SEED, DZ_DOM)])),\n"
    "            n_dz2old_below_prvlo=int(np.sum(_dz2o < ex['DZ2L'])), n_dz2old_below_prvup=int(np.sum(_dz2o < ex['DZ2P'])),\n"
    "            n_zfrold_below_gram=int(np.sum(zfr < ex['ZFRP'])))\n"
    "        print('[DZ] grid %s' % row['dzfix']['grid'], flush=True)\n"
    "    if 'zfr' in DZ_PATCH: zfr = ex['ZFRP']                                                   # DZ-FIX: PROVED Gram bound\n"
    "    elif 'zfrmax' in DZ_PATCH: zfr = np.maximum(ex['ZFRP'], zfr)\n"
    "    print('[DZ] u* %.2f patch %s DZ1 %.6g zfr max %.6g' % (ust, sorted(DZ_PATCH), DZ1, float(np.max(zfr))), flush=True)\n")

rep("    ZT = {1: 1.41, 2: 0.93}[SEED]                                  # sup |nabla T| (G0b gradZ.py); the six rotations at DZ1\n",
    "    ZT = {1: 1.41, 2: 0.93}[SEED]                                  # sup |nabla T| (G0b gradZ.py); the six rotations at DZ1\n"
    "    if 'zt' in DZ_PATCH: ZT = ZT_PRV[(SEED, DZ_DOM)]                                         # DZ-FIX: PROVED\n")

rep("        DZ2 = ex['HS'] * np.maximum(nX, Kmax)\n        r0 = (8 / 3) * ex['Rc'] + SQ(2) * ex['C1']\n",
    "        DZ2 = ex['HS'] * np.maximum(nX, Kmax)\n"
    "        if 'dz2' in DZ_PATCH: DZ2 = ex['DZ2P']                                               # DZ-FIX\n"
    "        elif 'dz2max' in DZ_PATCH: DZ2 = np.maximum(ex['DZ2P'], DZ2)\n"
    "        r0 = (8 / 3) * ex['Rc'] + SQ(2) * ex['C1']\n")

open('levelJ_dz.py', 'w').write(src)
print('levelJ_dz.py', hashlib.md5(src.encode()).hexdigest())
