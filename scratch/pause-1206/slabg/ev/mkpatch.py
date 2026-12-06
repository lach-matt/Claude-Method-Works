"""SLAB-G: copy levelM_dz.py (38c26247, read only in comb27/) to levelM_sg.py with a dump at the record's leaves.
The copy differs only by (1) a helper _sgk that keeps the point function behind [l(V_2)]_t, (2) the per-x arrays of the
S_M factors kept in d['SG'], (3) a dump of the face-integral inputs and leaves at each (mu, t1, t2, sb, th, xl, s_)
the s_-loop reaches, all under SLABG_DUMP=1.  No value the evaluator computes is changed."""
import hashlib, sys
src = open(sys.argv[1]).read()
assert hashlib.md5(src.encode()).hexdigest().startswith('38c26247')
def rep(a, b, n=1):
    global src
    assert src.count(a) == n, (a[:60], src.count(a))
    src = src.replace(a, b)
rep("SLSB = {}\n", "SLSB = {}\nSGK = {}\ndef _sgk(n_, a_):\n    SGK[n_] = a_; return a_\n"
    "def _sgdump(L, key):\n"
    "    import numpy as _np\n"
    "    fn = 'sgdump_s%d_%s_mu%g_t%g_%g_sb%g_th%g_x%g_s%g.npz' % (SEED, sys.argv[3], key['mu'], key['t1'], key['t2'], key['sb'], key['th'], key['xl'], key['s_'])\n"
    "    if os.path.exists(fn): return\n"
    "    sel = [float(a) for a in os.environ.get('SLABG_SEL', '').split(',') if a]\n"
    "    if sel and not all(abs(a - b) <= 1e-9 * max(abs(a), 1e-300) for a, b in zip(sel, (key['t2'], key['sb'], key['th'], key['xl'], key['s_']))): return\n"
    "    out = {('k_' + k): _np.asarray(v, float) for k, v in key.items()}\n"
    "    for k in ('uu', 'vv', 'sh', 'a_o', 'a_i', 'phi', 'q2u', 'q3u', 'q4u', 'qm_', 'tb_', 't0b_', 'ts_', 't0s_', 'Tq', 'rmn', 'nu_', 'U_SFS', 'cMq1', 'cMq2',\n"
    "              'Om_t', 'kk2t', 'mt', 'Y2', 'SH_Y2O', 'Y2pp', 'Y1pp', 'O2', 'c', 'KAP', 'kk2', 'Ddg', 'dgam', 'k2p_', 'k0u_', 'kmu_', 'SD_KG', 'SD_G1',\n"
    "              'R', 'facearea', 'k2', 'SH_UGS', 'CE', 'FR', 'conv_s', 'ust', 'lSF0', 'lSM', 'rMr', 'rM0', 'eMc', 'lsupW', 'Rrho', 'R0', 'mu', 'xl', 'one2', 'ric', 'sigN', 'zlb', 'zl', 'SD_KDIR', 'SD_LEAD', 'kk2', 'gx', 'gaux', 'THETA', 'nX', 'C0'):\n"
    "        if k in L:\n"
    "            try: out['g_' + k] = _np.asarray(L[k], float)\n"
    "            except Exception: pass\n"
    "    for k, v in L['F4'].items(): out['F4_' + k] = _np.asarray(v, float)\n"
    "    for k, v in L['FQ'].items(): out['FQ_' + k] = _np.asarray(v, float)\n"
    "    eU = L['eU']\n"
    "    for k in ('ao', 'ai', 'Rrho', 'R0', 'EMu', 'aoL', 'aiL', 'aoP', 'aiP'):\n"
    "        if k in eU: out['e_' + k] = _np.asarray(eU[k], float)\n"
    "    for k in ('SMu', 'RMRu', 'RM0u', 'SMu_o'):\n"
    "        if k in eU:\n"
    "            for i_, a_ in enumerate(eU[k]): out['e_%s%d' % (k, i_)] = _np.asarray(a_, float)\n"
    "    d = L['XC'][key['xl']]\n"
    "    for k in ('X1u', 'Y1u', 'X2u', 'Y1pu', 'X2pu', 'X1', 'Y1', 'X2', 'X2p', 'Y1p', 'CP', 'CPr', 'CP0', 'kA'):\n"
    "        if k in d:\n"
    "            try: out['d_' + k] = _np.asarray(d[k], float)\n"
    "            except Exception: pass\n"
    "    for k, v in d.get('SG', {}).items():\n"
    "        try: out['sg_' + k] = _np.asarray(v, float)\n"
    "        except Exception: pass\n"
    "    _np.savez_compressed(fn, **out); print('SLABG dump', fn, flush=True)\n")
rep(")))   # [l(V_2)]_t", "))))   # [l(V_2)]_t  (SLAB-G: _sgk keeps the point function)")
rep("l2 = face(KSK + sq * (KSK * DZP + RS)", "l2 = face(_sgk('l2pt', KSK + sq * (KSK * DZP + RS)")
rep("                XC[x] = d\n",
    "                if os.environ.get('SLABG_DUMP'):\n"
    "                    _L = locals(); d['SG'] = {k__: _L[k__] for k__ in ('w1', 'w2_', 'lG', 'lJG', 'LP2_', 'sig_x', 'bU_', 'bF_', 'tk_', 'X1o_', 'Y1o_', 'X2o_',\n"
    "                                                                  'lamt', 'lamt2', 'w1t', 'w2t', 'l2', 'lGam', 'kpf_', 'k1mu', 'g1v_', 'kk2', 'zlb', 'k2', 'lDg2_', 'lJg2_') if k__ in _L}\n"
    "                    d['SG']['l2pt'] = SGK.get('l2pt')\n"
    "                XC[x] = d\n")
rep("                            eMc = q4u * Tq * rmn ** 2 * math.exp(logtrap(ephi_t + np.log(eU['EMu']), uu))\n",
    "                            eMc = q4u * Tq * rmn ** 2 * math.exp(logtrap(ephi_t + np.log(eU['EMu']), uu))\n"
    "                            if os.environ.get('SLABG_DUMP'):\n"
    "                                _sgdump(locals(), dict(mu=mu, t1=t1, t2=t2, sb=P['sb'], th=P['th'], xl=xl, s_=s_, s1=s1, xa=xa, nu=P['nu']))\n")
open(sys.argv[2], 'w').write(src)
print('ok', hashlib.md5(src.encode()).hexdigest()[:8])
