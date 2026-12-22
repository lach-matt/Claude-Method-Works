"""W-DEC: levelM_wpf.py (9f89f87f, WP-F's dump copy, read only) -> levelM_wdec.py.  Adds, when WDEC_DUMP is set, a third
file wdecdump_*.npz at the record optimum with the evaluator's per-node and per-face CHOICES and the integrands they act on:
  zeroth order (G0r/G0v/G0w, the mu of the record): the twelve candidate forms per face (3 at each L0 of L0ORD), their w0
  terms lW, the chosen candidate ks per face for every t of TGH, the integrands log R^-3 g_f, g_h per node at every
  (t, L0), u0 per node (RFB 'un' and 'u') per t, rho per t, the t chosen and the resulting C_S^f, C_S^h;
  first order (G0v one family): the candidate forms TSL, LGRID, the chosen form index cs and L per face, LMsel, LWsel,
  the objective's integrand gs0 and its cost coefficient gsX, CSH3, C1S, U_KAP1;
  and the node fields the forms and integrands are built from (DU2 ... M22, SEED1, SEED2, uu, vv, ...).
No value the evaluator computes is changed: the stash only reads."""
import hashlib, sys
src = open(sys.argv[1]).read()
assert hashlib.md5(src.encode()).hexdigest().startswith('9f89f87f')
def rep(a, b, n=1):
    global src
    assert src.count(a) == n, (a[:70], src.count(a))
    src = src.replace(a, b)

rep("WPFX = {}\n", "WPFX = {}\nWDX = {}\n")

A = "                    if ONE0:                                                     # G0v: C_(0,0) on S_a at each candidate form of the zeroth-order family\n"
rep(A, "                    if os.environ.get('WDEC_DUMP'):\n"
       "                        try:\n"
       "                            WDX[('z', mu_)] = dict(TS=[TSa0_, TSn0_, TSr0_] + [T__ for L__ in L0X for T__ in (FOL[L__][2], FOL[L__][5], FOLR[L__][2])],\n"
       "                                                   LW=[lWa_, lWn_, lWr_] + [W__ for L__ in L0X for W__ in (FOL[L__][0], FOL[L__][3], FOLR[L__][0])],\n"
       "                                                   L0ORD=list(L0ORD), tl=list(tl_), rho={t__: RFB[(mu_, t__)]['rho'] for t__ in tl_},\n"
       "                                                   un={t__: RFB[(mu_, t__)]['un'] for t__ in tl_ if 'un' in RFB[(mu_, t__)]},\n"
       "                                                   u={t__: RFB[(mu_, t__)]['u'] for t__ in tl_},\n"
       "                                                   gfh={'%r|%s|%r' % (t__, k__, L__): (RFLN[RFIN[(mu_, t__, k__)]] if abs(L__ - L0V) < 1e-12 else RFLNL[L__][RFIN[(mu_, t__, k__)]]) for t__ in tl_ for k__ in 'fh' for L__ in L0ORD},\n"
       "                                                   ks={}, G1X=G1X, CE2=CE[2], FR2=FR[2], L0V=L0V, P21LG=P21LG, U_EXACT0=float(bool(U_EXACT0)))\n"
       "                        except Exception as e__:\n"
       "                            print('WDEC z stash error', repr(e__)[:300], flush=True)\n" + A)

B = "                            ks_ = np.argmin(np.maximum(G1X * rhoq_ * Mh_, Mf_).max(axis=3), axis=0)\n"
rep(B, B + "                            if os.environ.get('WDEC_DUMP') and ('z', mu_) in WDX: WDX[('z', mu_)]['ks']['%r' % t_] = ks_\n")

C = "                    _, t_, CSf_, CSh_, rho_, wf_, wh_ = best_\n"
rep(C, C + "                    if os.environ.get('WDEC_DUMP') and ('z', mu_) in WDX: WDX[('z', mu_)].update(tbest=t_, CSf=CSf_, CSh=CSh_)\n")

D = "                LWr_ = LWsel_.ravel()\n"
rep(D, D + "                if os.environ.get('WDEC_DUMP'):\n"
           "                    try:\n"
           "                        WDX[('o', mu_)] = dict(TSL=list(TSL_), LGRID=list(LGRID), cs=cs_, ls=ls_, Lsel=Lsel_, LWsel=LWsel_, LMsel=LMsel_, gs0=gs0_, gsX=gsX_,\n"
           "                                               CSH3=CSH3, C1S=C1S, U_KAP1=U_KAP1, XD=XD, SELW=SELW)\n"
           "                    except Exception as e__:\n"
           "                        print('WDEC o stash error', repr(e__)[:300], flush=True)\n")

E = "        _np.savez_compressed(fn2, **W_); print('WPF dump', fn2, len(W_), flush=True)\n"
rep(E, E + '''        if os.environ.get('WDEC_DUMP'):
            D_ = {}
            def put3(k, v):
                try:
                    D_[k] = _np.asarray(v, float)
                except Exception as e:
                    print('WDEC skip', k, repr(e)[:100], flush=True)
            for (kind_, m_), v_ in WDX.items():
                if abs(m_ - mu_) > 1e-6 * mu_: continue
                for k2_, a_ in v_.items():
                    if isinstance(a_, dict):
                        for k3_, b_ in a_.items(): put3('%s|%s|%s' % (kind_, k2_, k3_), b_)
                    elif isinstance(a_, list):
                        for i_, b_ in enumerate(a_): put3('%s|%s|%d' % (kind_, k2_, i_), b_)
                    else:
                        put3('%s|%s' % (kind_, k2_), a_)
            for k in ('DU2', 'RXX', 'BR2', 'DV2', 'M11', 'M22', 'SEED1', 'SEED2', 'uu', 'vv', 'sh', 'R', 'Ddg', 'kk1', 'zfr', 'Kmax', 'DZ1', 'DZ1C',
                      'k0u_', 'k2p_', 'kmu_', 'kmuW_', 'c', 'O2', 'KAP', 'XS_', 'XSo_', 'XST_', 'P21LG', 'L0V', 'TGH', 'kk2', 'zl', 'zlb', 'm6b', 'D2z',
                      'SD_KPAR', 'SD_KG', 'DT2', 'G1X', 'CSH', 'CSH3', 'qm_', 'U0W', 'gSo', 'gSl', 'nX', 'dgam', 'q'):
                if k in L:
                    if k == 'q':
                        for kq_ in ('lamM', 'DT', 'Kmax2'):
                            if kq_ in L['q']: put3('n|q_' + kq_, L['q'][kq_])
                    elif k == 'CSH':
                        for r_, v_ in L['CSH'].items(): put3('n|CSH%d' % r_, v_)
                    else:
                        put3('n|' + k, L[k])
            if 'ex' in L:
                for kx_ in ('DT', 'divT', 'DZMP', 'ZFRP', 'Ddv', 'Ddu'):
                    if kx_ in L['ex']: put3('n|ex_' + kx_, L['ex'][kx_])
            fn3 = 'wdecdump' + fn[len('sgdump2'):]
            _np.savez_compressed(fn3, **D_); print('WDEC dump', fn3, len(D_), flush=True)
''')
open(sys.argv[2], 'w').write(src)
print('ok', hashlib.md5(src.encode()).hexdigest()[:8])
