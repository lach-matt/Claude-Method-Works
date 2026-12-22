"""DZ-FIX / DZ-FIX2 patch module: the four inherited inputs that are not bounds (DZ1, ZT, DZ2, frak z) made valid.

Usage:  python3 dzpatch.py SRC OUT [ENCL_DIR]
SRC is levelJ (pgrd25, md5 f8fc0999), levelL (SCOPE-L, md5 4adf4f75), round 26's levelK (md5 df5cb01d) or a later
descendant: the patch is a set of exact text replacements, each anchored on a line that must occur exactly once, so it
applies to any descendant that keeps those lines and refuses (AssertionError) otherwise.  ENCL_DIR (default: this
directory) holds encl_s1.npz and encl_s2.npz (encl.py: thin-box enclosures at the 48 x 37 x 15 grid points; also
overridable at run time by env DZ_ENCL).

Run-time switches: env DZ_PATCH, a comma list; empty = the program exactly as before (every hunk is gated).
  DZ1 (max over the seven fields Z of |D Z|; used at the program's P2, the SH density, the old frak z, Kz, DZf,
       frak z_1', the upsilon split, k_rec at levels 4 and 6):
    dz1      -> the PROVED upper bound of sup_(D^kappa) max_Z |D Z| for the case (constant; valid on D^kappa)
    dz1pt    -> at each grid point the PROVED upper enclosure of max_Z |D Z| on the thin box (array; valid at every
                grid point of the evaluation)
    dz1grid  -> the maximum of those enclosures over the evaluation's set u <= u* (a SAMPLED supremum of proved point
                values, a constant; not a proved supremum over any set)
  ZT (|D T|; used in frak z_1', the upsilon split and frak z_1^k at levels 4 and 6):
    zt / ztpt / ztgrid  -> likewise, with |D T|
  DZ2 (max_Z |D^2 Z|):  dz2 -> the PROVED enclosure at the point;  dz2max -> max(that, the old estimate)
  frak z:               zfr -> the PROVED Gram bound at the point;  zfrmax -> max(that, the old form with DZ1 as set)
  At most one of each group.  The candidate list of the SH balance (a choice, not a bound) keeps the constant of dz1
  (DZ1_PRV) whenever any dz1 switch is on, so the patch never changes the set of choices, only the bounds.
The full patch of DZ-FIX is dz1,zt,dz2,zfrmax; the patch valid at every grid point in both domains is
dz1pt,ztpt,dz2,zfrmax (in D_A dz1,zt equal it in validity: no grid point exceeds the D^kappa suprema there)."""
import hashlib, os, sys

KNOWN = {'f8fc09998b0015d19cd9497d6324542d': 'levelJ (pgrd25)', '4adf4f75608e080877d67fd855edcc3f': 'levelL (SCOPE-L)',
         'df5cb01da5bd475e7a841caca51ee2ff': 'levelK (pgrd26)'}


def apply(src):
    def rep(old, new):
        nonlocal src
        assert src.count(old) == 1, ('anchor must occur exactly once', src.count(old), old)
        src = src.replace(old, new)

    rep("DZ1 = {1: 2.19, 2: 1.78}[SEED]  # max_Z |D Z| (G0b gradZ.py, record)\n",
        "DZ1 = {1: 2.19, 2: 1.78}[SEED]  # max_Z |D Z| (G0b gradZ.py, record)\n"
        "# ---- DZ-FIX (dzfix/dzpatch.py): the inputs that are not bounds made valid, by switch (DZ_PATCH; empty = as before) ----\n"
        "DZ_PATCH = set(a_ for a_ in os.environ.get('DZ_PATCH', '').split(',') if a_)\n"
        "assert DZ_PATCH <= {'dz1', 'dz1pt', 'dz1grid', 'zt', 'ztpt', 'ztgrid', 'dz2', 'dz2max', 'zfr', 'zfrmax'}, DZ_PATCH\n"
        "assert all(len(DZ_PATCH & g_) <= 1 for g_ in ({'dz1', 'dz1pt', 'dz1grid'}, {'zt', 'ztpt', 'ztgrid'}, {'dz2', 'dz2max'}, {'zfr', 'zfrmax'})), DZ_PATCH\n"
        "DZ1_REC = DZ1\n"
        "DZ1_PRV = {(1, 'A'): 2.13993383686261, (2, 'A'): 1.9582448999488973, (1, 'S'): 2.516179038081249, (2, 'S'): 2.1794841225226826}  # PROVED U\n"
        "ZT_PRV = {(1, 'A'): 0.3252310331511883, (2, 'A'): 0.19211815934722232, (1, 'S'): 1.3278979831576658, (2, 'S'): 0.9245150431171034}  # PROVED U\n"
        "DZ_D1 = bool(DZ_PATCH & {'dz1', 'dz1pt', 'dz1grid'}); DZ_PTZ = bool(DZ_PATCH & {'dz1pt', 'ztpt'})\n"
        "DZ_PT = bool(DZ_PATCH & {'dz2', 'dz2max', 'zfr', 'zfrmax', 'dz1pt', 'dz1grid', 'ztpt', 'ztgrid'})\n"
        "DZ_ENCL = os.environ.get('DZ_ENCL', os.path.join(%r, 'encl_s%%d.npz' %% SEED))\n" % ENCL_DIR)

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
        "    assert np.all(np.isfinite(_E['DZmax_up'])) and np.all(np.isfinite(_E['DT_up']))\n"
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
        "    DZ1 = DZ1_PRV[(SEED, DZ_DOM)] if 'dz1' in DZ_PATCH else DZ1_REC                      # DZ-FIX\n"
        "    DZ1C = DZ1_PRV[(SEED, DZ_DOM)] if DZ_D1 else DZ1_REC        # the constant of the SH candidate list (a choice)\n")

    rep("    q, ex = sub(cdb_all), sub(ex_all)\n",
        "    q, ex = sub(cdb_all), sub(ex_all)\n"
        "    if 'dz1pt' in DZ_PATCH: DZ1 = ex['DZMP']                    # DZ-FIX2: PROVED enclosure at each point of the set\n"
        "    elif 'dz1grid' in DZ_PATCH: DZ1 = float(np.max(ex['DZMP']))   # DZ-FIX2: max of those over the set (sampled sup)\n"
        "    DZ_ZT = (ZT_PRV[(SEED, DZ_DOM)] if 'zt' in DZ_PATCH else ex['DTP'] if 'ztpt' in DZ_PATCH\n"
        "             else float(np.max(ex['DTP'])) if 'ztgrid' in DZ_PATCH else None)\n")

    rep("    row = {}\n",
        "    row = {}\n"
        "    row['dzfix'] = dict(patch=sorted(DZ_PATCH), dom=DZ_DOM, DZ1=float(np.max(DZ1)), DZ1_rec=DZ1_REC,\n"
        "                        ZT=(float(np.max(DZ_ZT)) if DZ_ZT is not None else {1: 1.41, 2: 0.93}[SEED]),\n"
        "                        encl=(DZ_ENCL if DZ_PT else None), mapping=DZ_MAP)\n"
        "    if DZ_PATCH & {'dz1pt', 'dz1grid', 'ztpt', 'ztgrid'}:\n"
        "        row['dzfix']['pt'] = dict(DZ1_min=float(np.min(DZ1)), DZ1_max=float(np.max(DZ1)), ZT_min=float(np.min(DZ_ZT)) if DZ_ZT is not None else None,\n"
        "                                  ZT_max=float(np.max(DZ_ZT)) if DZ_ZT is not None else None, n=int(np.size(ex['DZMP'])), DZ1C=DZ1C)\n")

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
        "    print('[DZ] u* %.2f patch %s DZ1 %.6g zfr max %.6g' % (ust, sorted(DZ_PATCH), float(np.max(DZ1)), float(np.max(zfr))), flush=True)\n")

    rep("    ZT = {1: 1.41, 2: 0.93}[SEED]                                  # sup |nabla T| (G0b gradZ.py); the six rotations at DZ1\n",
        "    ZT = {1: 1.41, 2: 0.93}[SEED]                                  # sup |nabla T| (G0b gradZ.py); the six rotations at DZ1\n"
        "    if DZ_ZT is not None: ZT = DZ_ZT                                                          # DZ-FIX: PROVED (zt, ztpt) or sampled (ztgrid)\n")

    rep("        DZ2 = ex['HS'] * np.maximum(nX, Kmax)\n        r0 = (8 / 3) * ex['Rc'] + SQ(2) * ex['C1']\n",
        "        DZ2 = ex['HS'] * np.maximum(nX, Kmax)\n"
        "        if 'dz2' in DZ_PATCH: DZ2 = ex['DZ2P']                                               # DZ-FIX\n"
        "        elif 'dz2max' in DZ_PATCH: DZ2 = np.maximum(ex['DZ2P'], DZ2)\n"
        "        r0 = (8 / 3) * ex['Rc'] + SQ(2) * ex['C1']\n")

    rep("        z1p = 3 * math.sqrt(ZT ** 2 + 6 * DZ1 ** 2) if ZPR else SQ(7) * 3 * DZ1         # frak z_1'\n",
        "        z1p = 3 * (np.sqrt if DZ_PTZ else math.sqrt)(ZT ** 2 + 6 * DZ1 ** 2) if ZPR else SQ(7) * 3 * DZ1         # frak z_1'\n")

    rep("np.sqrt(kk1 / (mu_ * 24 * DZ1 ** 2 * XS_ / 0.3))]",
        "np.sqrt(kk1 / (mu_ * 24 * DZ1C ** 2 * XS_ / 0.3))]")
    return src


ENCL_DIR = os.path.dirname(os.path.abspath(__file__))
if __name__ == '__main__':
    a_ = sys.argv[1:]
    if len(a_) == 3:
        ENCL_DIR = os.path.abspath(a_[2])
    s_ = open(a_[0]).read(); h_ = hashlib.md5(s_.encode()).hexdigest()
    print('source %s md5 %s (%s)' % (a_[0], h_, KNOWN.get(h_, 'unknown descendant: anchors checked one by one')))
    o_ = apply(s_)
    open(a_[1], 'w').write(o_)
    print('wrote %s md5 %s' % (a_[1], hashlib.md5(o_.encode()).hexdigest()))
