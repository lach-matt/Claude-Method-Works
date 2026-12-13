"""S_F slab slack against the slab placement: for each mix (MIX >= 1 uniform) and K, log10 B(K) - Ttau on each face.
Ttau is read from the case's validation json (the same quadrature)."""
import sys, os, json, math, time, glob, numpy as np
from fractions import Fraction as Fr
import validate as V, integrals as IG
from slabg import Domain, Slabs, HALF
dump = sys.argv[1]; vj = sys.argv[2]
mixes = [float(a) for a in os.environ.get('MIXES', '0 0.2 0.5 1').split()]
Ks = [int(a) for a in os.environ.get('KSM', '50 200 800').split()]
D = V.load(dump); st = V.setup(D)
us = float(D['g_ust']); us_fr = Fr(-2) if abs(us + 2) < 1e-12 else Fr(-11, 10)
T = json.load(open(vj))['T']['tau']
lmu = -1.5 * math.log10(st['mu'])
out = []
for K in Ks:
    for mix in mixes:
        A = IG.Assembly(st['P'], Domain(us_fr), st['uu'], st['vv'], mode='tau')     # fresh cells for each run
        V.MIX = mix
        if mix >= 1:
            S1 = Slabs.uniform(-10, us_fr, K); S2 = Slabs.uniform(HALF, Fr(7, 2), K)
        else:
            S1 = Slabs.by_density(-10, us_fr, K, V.logdens(st['ro'], -10.0, us)); S2 = Slabs.by_density(HALF, Fr(7, 2), K, V.logdens(st['ri'], 0.5, 3.5))
        t0 = time.time()
        rf = IG.S_F(A, S1, S2)
        o = math.log10(rf['o']) + lmu - T['SF_o']; i = math.log10(rf['i']) + lmu - T['SF_i']
        out.append(dict(K=K, mix=mix, o=o, i=i, t=time.time() - t0, nref=rf['nref']))
        print('K %4d mix %.2f: Sigma1 %+.4f  Sigma2 %+.4f  (%.1f s, refinements %s)' % (K, mix, o, i, time.time() - t0, rf['nref']), flush=True)
json.dump(out, open(os.path.basename(vj).replace('.json', '_mix.json'), 'w'), indent=1)
