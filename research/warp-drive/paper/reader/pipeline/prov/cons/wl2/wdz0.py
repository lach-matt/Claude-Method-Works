"""W-DEC: nodal study of the zeroth-order choices (FLOAT, point models at the 12,150 inside nodes): the zeroth-order part
of W, i1q max(g1 C_S^h, C_S^f), for rule C at other Z0 (u0 = u0C 6.7/Z0, any Z0 > 0 is admissible: a closed form), the
pointwise optimum, and t (y0^h = t mu^-2)."""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, wdnm
M = wdnm.NM()
L10 = math.log(10)
s = M.sel
orig = M.u0_of
def u0_of(spec, ingr, t, L0=0.3):
    if isinstance(spec, str) and spec.startswith('Z'):
        return M.Gpb['u0C'] * 6.7 / float(spec[1:])
    return orig(spec, ingr, t, L0)
M.u0_of = u0_of
def Wz(CSf, CSh):
    e = M.i1q * np.maximum(M.g1 * CSh[s], CSf[s])
    lw = np.log(e) - 2 * math.log(M.mu) + M.N['phi'] / 2
    i = int(np.argmax(lw)); return lw[i] / L10, i, float(np.mean(M.g1 * CSh[s] >= CSf[s]))
res = {}
for t in (0.01, 1e-3, 1e-4, 1e-6):
    for u in ('C', 'Z4', 'Z5', 'Z6', 'Z8', 'Z10', 'opt'):
        CSf, CSh = M.zeroth(u, t, 'sel', 'pb', 'model')
        w, i, hf = Wz(CSf, CSh)
        res['t%g_%s' % (t, u)] = dict(W=w, node=int(s[i]), hlead=hf)
        print(t, u, round(w, 4), hf, flush=True)
json.dump(res, open(os.path.join(HERE, 'out', 'wdz0.json'), 'w'), indent=1)
