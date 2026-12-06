"""S_M slab slack with the current code, uniform slabs against equal-mass slabs, at one K: log10 B - Ttau per part,
the time, and the refinements.  Ttau from the case's validation json."""
import sys, os, json, math, time, numpy as np
from fractions import Fraction as Fr
import validate as V, integrals as IG
from slabg import Domain, Slabs, HALF
dump = sys.argv[1]; vj = sys.argv[2]; K = int(sys.argv[3])
mixes = [float(a) for a in os.environ.get('MIXES', '1 0.2').split()]
NODEC = os.environ.get('NODEC', '0') == '1'      # also run the selection on base-cell bounds alone
D = V.load(dump); st = V.setup(D)
us = float(D['g_ust']); us_fr = Fr(-2) if abs(us + 2) < 1e-12 else Fr(-11, 10)
T = json.load(open(vj))['T']['tau']
lmu = -1.5 * math.log10(st['mu'])
out = []
runs = [(m, True) for m in mixes] + ([(0.2, False)] if NODEC else [])
for mix, use_dec in runs:
    V.MIX = mix
    S1 = Slabs.uniform(-10, us_fr, K) if mix >= 1 else Slabs.by_density(-10, us_fr, K, V.logdens(st['ro'], -10.0, us))
    A = IG.Assembly(st['P'], Domain(us_fr), st['uu'], st['vv'], mode='tau')
    t0 = time.time()
    rm = IG.S_M(A, S1, use_dec=use_dec)
    a = math.log10(rm['A']) + lmu - T['SM_A']; b = math.log10(rm['B']) + lmu - T['SM_B']
    out.append(dict(K=K, mix=mix, dec=use_dec, A=a, B=b, t=time.time() - t0, nref=rm['nref']))
    print('K %d mix %.2f dec %s: S_M part A %+.4f  part B %+.4f  (%.0f s, refinements %d)' % (K, mix, use_dec, a, b, time.time() - t0, rm['nref']), flush=True)
json.dump(out, open(os.path.basename(vj).replace('.json', '_smu%d.json' % K), 'w'), indent=1)
