"""WPP: copy levelM_dz.py (38c26247, read only in comb27/) to levelM_wpp.py with a dump of the products of level four.
The copy differs only by (1) WPPQ, a global that keeps the per-level coupling norms Q11 (H_m of eq:tl5-hfxi-recursion as the
evaluator forms them) built inside couplings(), (2) d['WPP0'] = (CP00v, C10m, krec0) kept per x, and (3) a dump, under
WPP_DUMP=1, at the (mu, sb, x) of WPP_SEL, of every input and output of the P1-P4 assembly.  No computed value changes."""
import hashlib, sys
src = open(sys.argv[1]).read()
assert hashlib.md5(src.encode()).hexdigest().startswith('38c26247')
def rep(a, b, n=1):
    global src
    assert src.count(a) == n, (a[:60], src.count(a))
    src = src.replace(a, b)
rep("COUPL_AL = [None]\n", "COUPL_AL = [None]\nWPPQ = {}\n"
    "def _wppdump(L):\n"
    "    import numpy as _np\n"
    "    sel = [float(a) for a in os.environ.get('WPP_SEL', '').split(',') if a]\n"
    "    mu, sb, x = L['mu'], L['sb'], L['x']\n"
    "    if not sel or not all(abs(a - b) <= 1e-9 * max(abs(a), 1e-300) for a, b in zip(sel, (mu, sb, x))): return\n"
    "    fn = 'wppdump_s%d_%s_mu%g_sb%g_x%g.npz' % (SEED, sys.argv[3], mu, sb, x)\n"
    "    if os.path.exists(fn): return\n"
    "    out = {}\n"
    "    def put(k, v):\n"
    "        try: out[k] = _np.asarray(v, float)\n"
    "        except Exception as e_: out['ERR_' + k] = _np.asarray(repr(e_))\n"
    "    dd = L['dd']\n"
    "    for k in ('mu', 'sb', 'x', 'g1', 'kB', 'zfr', 'CP0v', 'CP00v', 'KK', 'KKr', 'KK0', 'KD', 'KD0', 'KDr', 'KDn_', 'CPp_', 'KKp_', 'cMq1', 'cMq2',\n"
    "              'k2', 'k1mu', 'G1X', 'CShm', 'CSfm', 'C00hm', 'C00xm', 'C10m', 'gx', 'gxr', 'f0', 'f1', 'f2o', 'f2i', 'zlb', 'nX', 'c'):\n"
    "        if k in L: put(k, L[k])\n"
    "    put('R22', L['R22'][mu]); put('R22Q', L['R22Q'][mu]); put('N', L['N']); put('thl', list(L['thl']))\n"
    "    for k in ('CP', 'CPr', 'CP0', 'CPp', 'kA'): put('d_' + k, dd[k])\n"
    "    put('ent_CP0v', dd['ent'][0]); put('ent_C1', dd['ent'][1]); put('ent_krec', dd['ent'][2])\n"
    "    put('ab_fx', dd['CPr_ab'][0]); put('ab_C1rx', dd['CPr_ab'][1]); put('ab_krecr', dd['CPr_ab'][2])\n"
    "    put('w0_CP00v', dd['WPP0'][0]); put('w0_C10m', dd['WPP0'][1]); put('w0_krec0', dd['WPP0'][2])\n"
    "    for a, v in enumerate(L['Lk']): put('Lk%d' % a, v)\n"
    "    for a, v in enumerate(L['LR']): put('LR%d' % a, v)\n"
    "    N = L['N']\n"
    "    for j in range(N + 1):\n"
    "        for jj in range(j + 1): put('qq%d%d' % (j, jj), L['qq'][j][jj])\n"
    "    for s_, v in enumerate(WPPQ.get('Q11', [])): put('Q11_%d' % s_, v)\n"
    "    for k in ('csm', 'cD', 'cD7', 'aD', 'cB27', 'cR27', 'cV27', 'cO27', 'cZ27', 'crm'):\n"
    "        if k in L and L[k] is not None:\n"
    "            for n_, v in enumerate(L[k]): put('%s_%d' % (k, n_), v)\n"
    "    for n_, v in enumerate(L['bDw']['']): put('bD_%d' % n_, v)\n"
    "    for kk, vv in L['bK27'].items():\n"
    "        for n_, v in enumerate(vv): put('bK27%s_%d' % (kk, n_), v)\n"
    "    for th_, (k3_, ga_) in L['THP'].items():\n"
    "        put('k3n_%g' % th_, k3_); put('gRq_%g' % th_, ga_)\n"
    "    for th_, v in L.get('THPl', {}).items(): put('THPl_%g' % th_, v)\n"
    "    e = L['e']\n"
    "    for k in ('ao', 'ai', 'aoL', 'aiL', 'aoP', 'aiP', 'KKlead', 'Rrho', 'R0'):\n"
    "        if k in e: put('e_' + k, e[k])\n"
    "    _np.savez_compressed(fn, **out); print('WPP dump', fn, len(out), flush=True)\n")
rep("    npts = len(O2); z4 = np.zeros((npts, 4))\n",
    "    npts = len(O2); z4 = np.zeros((npts, 4))\n    WPPQ['Q11'] = [p_['Q11'] for p_ in per]\n")
rep("d['CP0'] = fx * np.maximum.reduce([CP00v, C10m, krec0]); d['CsW'] = d['CP']\n",
    "d['CP0'] = fx * np.maximum.reduce([CP00v, C10m, krec0]); d['CsW'] = d['CP']; d['WPP0'] = (CP00v, C10m, krec0)\n")
rep("R0=mu ** -1.5 * integ(f0 * dd['CP0'] + f2o * KD0, f1 * dd['CP0'] + f2i * KD0))\n",
    "R0=mu ** -1.5 * integ(f0 * dd['CP0'] + f2o * KD0, f1 * dd['CP0'] + f2i * KD0))\n"
    "                            if os.environ.get('WPP_DUMP') and gk == '' and P27_ON and N == 4: _wppdump(locals())\n")
open(sys.argv[2], 'w').write(src)
print('ok', hashlib.md5(src.encode()).hexdigest()[:8])
