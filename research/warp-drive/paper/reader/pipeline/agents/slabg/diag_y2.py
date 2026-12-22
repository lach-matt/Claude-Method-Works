"""Y2 in the top slabs: the slab bound, the chosen option's sampled values, every option's sampled slab maximum"""
import sys, os, math, time, numpy as np
from fractions import Fraction as Fr
import validate as V, integrals as IG
from slabg import Domain, Slabs
dump = sys.argv[1]; K = int(sys.argv[2]); MIX = float(sys.argv[3])
D = V.load(dump); st = V.setup(D)
us = float(D['g_ust']); us_fr = Fr(-2) if abs(us + 2) < 1e-12 else Fr(-11, 10)
A_, sc, mu = st['A'], st['sc'], st['mu']


def _ld(x, mix=MIX, L=us + 10):
    e = 0.5 * V.phi_float(st['ro'], x); e = e - e.max(); w = np.exp(e); w = w / np.trapezoid(w, x)
    return np.log(mix / L + (1 - mix) * w)


S1 = Slabs.by_density(-10, us_fr, K, _ld) if MIX < 1 else Slabs.uniform(-10, us_fr, K)
A = IG.Assembly(st['P'], Domain(us_fr), st['uu'], st['vv'], mode='tau')
rm = IG.S_M(A, S1)
opts = rm['opts']; ch2 = rm['choice2']
for k in range(K - 6, K):
    t = np.linspace(float(S1.e[k]), float(S1.e[k + 1]), 41)
    u, v = V.face_points(t, 1, us, 3.5, 400)
    G = {nm: V.interp(st, nm, u, v) for nm in ('v4R3', 'D', 'k0u', 'kg', 'dg2', 'kk2')}
    F = lambda a: a.max(axis=(1, 2))
    base = np.sqrt(F(G['v4R3'] * np.maximum(1 + 8 * G['D'] ** 2, G['dg2'])) * F(G['kk2']))
    vals = []
    for (u_, f) in opts:
        c0 = (u_ + 8 * G['D'] ** 2 / u_) if f == 1 else (u_ + 4 * G['D']); c1 = (2.0 if f == 1 else 1.0) / u_
        vals.append(np.sqrt(F(G['v4R3'] * np.maximum(c0 * G['k0u'], c1 * G['kg']))))
    vals = np.array(vals)                         # (nopt, nt)
    Tmin = np.minimum(base, vals.min(axis=0))     # the text's Y2 at each t
    best_slab = vals.max(axis=1).argmin()         # the option whose sampled slab max is least
    n = ch2[k]
    chosen = vals[n].max() if n >= 0 else base.max()
    print('slab %d [%.4f, %.4f]: B %.5g | max_t T %.5g | chosen %s sampled max %.5g | best single option %s sampled max %.5g | base max %.5g | log10 B/maxT %+.4f, chosen/maxT %+.4f, best/maxT %+.4f' % (
        k, t[0], t[-1], rm['Y2'][k], Tmin.max(), opts[n] if n >= 0 else 'base', chosen, opts[best_slab], vals[best_slab].max(), base.max(),
        math.log10(rm['Y2'][k] / Tmin.max()), math.log10(chosen / Tmin.max()), math.log10(vals[best_slab].max() / Tmin.max())), flush=True)
    print('   argmin option along t:', sorted(set(int(i) for i in vals.argmin(axis=0)))[:10], 'weights', sorted(set(opts[int(i)] for i in vals.argmin(axis=0)))[:6])
