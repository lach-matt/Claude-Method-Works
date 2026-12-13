"""B&B limits on the Y2 option brackets in the top slabs: (dmax, iters) = (6, 400) against deeper, for the chosen option
and the best single option"""
import sys, math, time, numpy as np
from fractions import Fraction as Fr
import validate as V, integrals as IG
from slabg import Domain, Slabs, incidence
dump = sys.argv[1]; K = int(sys.argv[2]); MIX = float(sys.argv[3])
D = V.load(dump); st = V.setup(D)
us = float(D['g_ust']); us_fr = Fr(-2) if abs(us + 2) < 1e-12 else Fr(-11, 10)
def _ld(x, mix=MIX, L=us + 10):
    e = 0.5 * V.phi_float(st['ro'], x); e = e - e.max(); w = np.exp(e); w = w / np.trapezoid(w, x)
    return np.log(mix / L + (1 - mix) * w)
S1 = Slabs.by_density(-10, us_fr, K, _ld)
opts = IG._opts(st['P'])
ks = list(range(K - 6, K))
def near(u0, f0):
    return min(range(len(opts)), key=lambda n: abs(opts[n][0] - u0) + 10 * abs(opts[n][1] - f0))
for (u0, f0) in [(0.0634, 2), (0.07499, 2)]:
    n = near(u0, f0); u, f = opts[n]
    for dm, it in [(6, 400), (8, 3000), (10, 20000)]:
        A = IG.Assembly(st['P'], Domain(us_fr), st['uu'], st['vv'], mode='tau', dmax=dm, iters=it)
        t0 = time.time()
        b = A.bracket(IG.Y2opt(u, f), S1, which=1, refine=True, slabs=ks)
        print('opt (%.5f,%d) dmax %d iters %d: sqrt M_k' % (u, f, dm, it), ' '.join('%.5f' % math.sqrt(b.M[k]) for k in ks),
              'nref %d  %.1fs' % (b.nref, time.time() - t0), flush=True)
