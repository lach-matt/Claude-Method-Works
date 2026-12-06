"""R-SLAB-G: the evaluator's weight-1 S-norm (levelM_dz 447-451) from the dump, as recorded, and with the strip
[u_last, u*] appended as one more row equal to the last (the stub's clamp), to see how much of B - E on conv_s the
strip carries.  usage: snorm_strip.py DUMP2.npz"""
import sys, math
G = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rslabg/code'
sys.path.insert(0, G)
import numpy as np
import validate as V, validate_r2 as VR
D = V.load(sys.argv[1]); st = VR.setup_r(D)
sh = st['sh']; uu, vv = np.asarray(st['uu'], float), np.asarray(st['vv'], float)
O2, c, R = (np.asarray(D[k], float).reshape(sh) for k in ('g_O2', 'g_c', 'g_R'))
us = float(D['g_ust'])
def snorm(uu, sf, O2, c, R):
    so = 2 * O2 * sf; si = 2 * np.sqrt(c) * O2 * sf
    Ro = (2 * np.pi ** 2 * R ** 3).max(axis=2)
    No = np.sqrt(np.trapezoid(so.max(axis=2) ** 2 * Ro, vv, axis=1)); Ni = np.sqrt(np.trapezoid(si.max(axis=2) ** 2 * Ro, uu, axis=0))
    return float(np.trapezoid(No, uu)), float(np.trapezoid(Ni, vv))
for nm, sf in (('conv_s', st['sN']), ('conv_r', st['sr'])):
    sf = np.asarray(sf, float).reshape(sh)
    o, i = snorm(uu, sf, O2, c, R)
    ap = lambda a: np.concatenate([a, a[-1:]], axis=0)
    uu2 = np.concatenate([uu, [us]]) if uu[-1] < us else uu
    o2, i2 = snorm(uu2, ap(sf), ap(O2), ap(c), ap(R)) if uu[-1] < us else (o, i)
    print('%s: u_last %.6f u* %.4f | as recorded o %.6g i %.6g sum %.6g | strip appended o %.6g i %.6g sum %.6g | log10 ratio %+.4f (o %+.4f, i %+.4f)'
          % (nm, uu[-1], us, o, i, o + i, o2, i2, o2 + i2, math.log10((o2 + i2) / (o + i)), math.log10(o2 / o), math.log10(i2 / i)))
