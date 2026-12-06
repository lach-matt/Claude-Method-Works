"""WPF dump: SLAB-G's levelM_sg2.py (b736011e = levelM_dz.py 38c26247 through SLAB-G's mkpatch.py and mkpatch2.py, both
copied here) -> levelM_wpf.py.  Adds, when WPF_DUMP is set: (1) WPFX[(mu, x)], the N = 4 entries of C_P^v per level x
(C1, C1k, krec and its P-GRD18 split r18, CP0v, CShm, CSfm, fx, ...), stashed in the x loop; (2) in SLAB-G's dump at the
record optimum, a second file wpfdump_*.npz with every letter, coupling and letter-free field the first-order constants
are formed from (Lk, LR, al, a, K1M, ALM, SLT/SLL, aAf, wpr, lDJ, sdY, gNEW, u1n, C1W, C1W2, UPRE, LSUP, lef, ...),
the callables evaluated at the record's (mu, x).  No value the evaluator computes is changed: the stash only reads."""
import hashlib, sys
src = open(sys.argv[1]).read()
assert hashlib.md5(src.encode()).hexdigest().startswith('b736011e')
def rep(a, b, n=1):
    global src
    assert src.count(a) == n, (a[:70], src.count(a))
    src = src.replace(a, b)
rep("SGK = {}\n", "SGK = {}\nWPFX = {}\n")
STASH = ("                    d['CP0'] = fx * np.maximum.reduce([CP00v, C10m, krec0]); d['CsW'] = d['CP']\n"
         "                    if os.environ.get('WPF_DUMP'):\n"
         "                        _l = locals(); WPFX[(mu, x)] = {k__: _l[k__] for k__ in ('C1', 'C1k', 'krec', 'CP0v', 'CShm', 'CSfm', 'fx', 'C1rx_', 'krecr', 'krec0', 'CP00v', 'C10m', 'C00hm', 'k2', 'C1kk', 'kG', 'omg', 'wpick', 'krec_k', 'z1k', 'z2k') if k__ in _l}\n"
         "                        if 'r18' in _l and isinstance(_l['r18'], dict): WPFX[(mu, x)]['r18'] = {k__: v__ for k__, v__ in _l['r18'].items() if k__ != 'ALL'}\n")
rep("                    d['CP0'] = fx * np.maximum.reduce([CP00v, C10m, krec0]); d['CsW'] = d['CP']\n", STASH)
DUMP = '''    if os.environ.get('WPF_DUMP'):
        W_ = {}
        def put(k, v):
            try:
                W_[k] = _np.asarray(v, float)
            except Exception as e:
                print('WPF skip', k, repr(e)[:100], flush=True)
        mu_, xl_ = key['mu'], key['xl']
        try:
            for k in ('KSK', 'KRR', 'Krec', 'nX', 'DZP', 'DZf', 'DZ1', 'DZ2', 'z1p', 'z2p', 'RS', 'FA', 'FH', 'F2', 'HMAX', 'KS', 'KT2R', 'ZT', 'k2p_', 'kmu_',
                      'k0u_', 'Ddg', 'dgam', 'R', 'SD_KDIR', 'SD_G1', 'SD_LZ', 'SD_LEAD', 'kk2', 'c', 'O2', 'CSH3', 'G1X', 'qm_', 'P21NL', 'AAF', 'T_CP0S',
                      'S_KS', 'S_C1K', 'S_C1E', 'SL_KRS', 'SL_AAC', 'KAP', 'CRC', 'C1rx', 'q1', 'k1', 'XD', 'UFAM', 'U1S', 'N', 'T_UDV'):
                if k in L: put('w_' + k, L[k])
            for k in ('SH_EX1', 'U_A1', 'U_B1', 'SD_DIR', 'MU1', 'T_FACE', 'T_SPLIT', 'K16', 'SL_K1L2', 'SL_SCH', 'U1ON', 'U_EXACT', 'PON', 'FAM', 'ZON', 'ZPR',
                      'DZ_PTZ', 'SD_U1', 'U_U1RF', 'T_U1R', 'NL2', 'W301', 'LON', 'REOPT', 'SHARP'):
                if k in L: put('f_' + k, float(bool(L[k])) if not isinstance(L[k], (int, float)) else L[k])
            if 'T_UMODE' in L: put('f_T_UMODE_min', float(L['T_UMODE'] == 'min'))
            put('w_R22', L['R22'][mu_]); put('w_R22F', L['R22F'](mu_)); put('w_CE', L['CE'])
            put('w_lamM', L['q']['lamM']); put('w_Rc', L['ex']['Rc']); put('w_exC1', L['ex']['C1']); put('w_HS', L['ex']['HS'])
            for i, a in enumerate(L['Lk']): put('w_Lk%d' % i, a)
            for i, a in enumerate(L['LR']): put('w_LR%d' % i, a)
            for jp, row_ in enumerate(L['al']):
                for jj, a in enumerate(row_): put('w_al%d_%d' % (jp, jj), a)
            for i, a in enumerate(L['a']): put('w_a%d' % i, a)
            for i, a in enumerate(L['b']): put('w_b%d' % i, a)
            for i, a in enumerate(L['alph']): put('w_alph%d' % i, a)
            for i, a in enumerate(L['k1j']): put('w_k1j%d' % i, a)
            for nn_, tg_ in ((mu_, 'mu'), (key['nu'], 'nu')):
                if nn_ in L['K1M']:
                    for i, a in enumerate(L['K1M'][nn_]): put('w_K1M%s%d' % (tg_, i), a)
                if nn_ in L['ALM']: put('w_ALM' + tg_, L['ALM'][nn_]); put('w_ALM2' + tg_, L['ALM2'][nn_])
                if nn_ in L['SLT']:
                    for i, a in enumerate(L['SLT'][nn_]): put('w_SLT%s%d' % (tg_, i), a)
                    put('w_SLL' + tg_, L['SLL'][nn_])
                    for i, a in enumerate(L['SLT2'][nn_]): put('w_SLT2%s%d' % (tg_, i), a)
                    put('w_SLL2' + tg_, L['SLL2'][nn_])
            put('w_aAf1', L['aAf'](mu_, 1)); put('w_aAf7', L['aAf'](mu_, 7)); put('w_aAf49', L['aAf'](mu_, 49, True))
            put('w_wpr', L['wpr'](mu_))
            TF_ = L['T_FACE']
            for n_ in (1, 7):
                lD_, lJ_ = L['lDJ'](mu_, xl_, n_, rf=TF_); put('w_lD%d' % n_, lD_); put('w_lJ%d' % n_, lJ_)
                g_ = L['gNEW'](mu_, xl_, n_, rf=TF_); put('w_gNEW%d' % n_, g_[0])
                if g_[1] is not None: put('w_gNEWD%d' % n_, g_[1]); put('w_gNEWJ%d' % n_, g_[2])
                try:
                    YN_, pr_ = L['sdY'](mu_, xl_, n_, 1.0, 1.0, TF_, L['wpr'](mu_), L['kmu_'])
                    put('w_sdY%d' % n_, YN_); put('w_sdYa%d' % n_, pr_[0]); put('w_sdYb%d' % n_, pr_[1]); put('w_sdYc%d' % n_, pr_[2])
                except Exception as e:
                    print('WPF sdY', repr(e)[:100], flush=True)
            put('w_u1n', L['u1n'](mu_, xl_))
            put('w_C1W1', L['C1W'][(mu_, xl_, 1)]); put('w_C1W7', L['C1W'][(mu_, xl_, 7)])
            for (m__, x__, tg__), v__ in L['C1W2'].items():
                if m__ == mu_ and x__ == xl_ and tg__[0] == 'w': put('w_C1W2_%r' % tg__[1], v__)
            for k_, U_ in enumerate(L.get('UPRE', [])):
                for f_ in ('K', 'z1', 'z2', 'kG', 'om', 'iw', 'cap'):
                    if f_ in U_: put('u%d_%s' % (k_, f_), U_[f_])
            if 'UGR' in L: put('w_UGR', L['UGR'])
            if 'OMGA' in L: put('w_OMGA', L['OMGA'])
            put('w_lef', L['lef']); put('w_LSUP', L['LSUP'][xl_]); put('w_phi', L['phi'])
            for k_, v_ in WPFX.get((mu_, xl_), {}).items():
                if k_ == 'r18':
                    for k2_, v2_ in v_.items(): put('r18_' + k2_, v2_)
                else:
                    put('x_' + k_, v_)
            ent_ = L['XC'][xl_].get('ent')
            if ent_ is not None:
                for i_, a_ in enumerate(ent_): put('x_ent%d' % i_, a_)
            put('x_CP', L['XC'][xl_]['CP'])
        except Exception as e:
            print('WPF dump error', repr(e)[:300], flush=True)
        for k, v in key.items(): put('k_' + k, v)
        fn2 = 'wpfdump' + fn[len('sgdump2'):]
        _np.savez_compressed(fn2, **W_); print('WPF dump', fn2, len(W_), flush=True)
    _np.savez_compressed(fn, **out); print('SLABG dump', fn, flush=True)
'''
rep("    _np.savez_compressed(fn, **out); print('SLABG dump', fn, flush=True)\n", DUMP)
open(sys.argv[2], 'w').write(src)
print('ok', hashlib.md5(src.encode()).hexdigest()[:8])
