"""SLAB-G second dump: levelM_sg.py (20c96f05) -> levelM_sg2.py with the inputs of r_w, r_M, eps (conv_r) kept as well.
Adds (1) SGR[(sb, gk, x)]: the point functions of r_w (Ao, Ai, the C_(P,rho)^p pieces, b0o, b0i); (2) SGC[(sb, gk, th)]:
the point function under conv_r's S-norm; (3) these and P['conv_r'] in the dump, written as sgdump2_*.  No value the
evaluator computes is changed."""
import hashlib, sys
src = open(sys.argv[1]).read()
assert hashlib.md5(src.encode()).hexdigest().startswith('20c96f05')
def rep(a, b, n=1):
    global src
    assert src.count(a) == n, (a[:70], src.count(a))
    src = src.replace(a, b)
rep("SGK = {}\n", "SGK = {}\nSGR = {}\nSGC = {}\ndef _sgc(k_, a_):\n    SGC[k_] = a_; return a_\n")
rep("    fn = 'sgdump_s%d", "    fn = 'sgdump2_s%d")
rep("    _np.savez_compressed(fn, **out); print('SLABG dump', fn, flush=True)\n",
    "    P_ = L['P']\n"
    "    for k, v in SGR.get((key['sb'], P_['gk'], key['xl']), {}).items():\n"
    "        try: out['r_' + k] = _np.asarray(v, float)\n"
    "        except Exception: pass\n"
    "    if (key['sb'], P_['gk'], key['th']) in SGC: out['r_convr_f'] = _np.asarray(SGC[(key['sb'], P_['gk'], key['th'])], float)\n"
    "    out['g_conv_r'] = _np.asarray(P_['conv_r'], float); out['g_TLEV'] = _np.asarray(L['TLEV'], float)\n"
    "    for k in ('eta0', 'r'):\n"
    "        if k in L: out['g_' + k] = _np.asarray(L[k], float)\n"
    "    _np.savez_compressed(fn, **out); print('SLABG dump', fn, flush=True)\n")
rep("                            Ao = f0 + f2o * (KDr if DWS else gx * kB); Ai = f1 + f2i * (KDr if DWS else gx * kB)\n",
    "                            Ao = f0 + f2o * (KDr if DWS else gx * kB); Ai = f1 + f2i * (KDr if DWS else gx * kB)\n"
    "                            if os.environ.get('SLABG_DUMP'):\n"
    "                                _K0 = (KD0 if DWS else gx * KK0)\n"
    "                                SGR[(sb, gk, x)] = dict(Ao=Ao, Ai=Ai, fx=fx_, ra=a_, rb=b_, b0o=f0 * dd['CP0'] + f2o * _K0, b0i=f1 * dd['CP0'] + f2i * _K0,\n"
    "                                                        f0=f0, f1=f1, f2o=f2o, f2i=f2i)\n")
rep("conv_r = Snorm(0.25 * np.minimum(gaux, mu ** -0.5 * gx) * k2, one2)", "conv_r = Snorm(_sgc((sb, gk, th), 0.25 * np.minimum(gaux, mu ** -0.5 * gx) * k2), one2)")
rep("conv_r = Snorm(0.25 * np.minimum(THPl[th], mu ** -0.5 * gxr) * k2, one2)", "conv_r = Snorm(_sgc((sb, gk, th), 0.25 * np.minimum(THPl[th], mu ** -0.5 * gxr) * k2), one2)")
open(sys.argv[2], 'w').write(src)
print('ok', hashlib.md5(src.encode()).hexdigest()[:8])
