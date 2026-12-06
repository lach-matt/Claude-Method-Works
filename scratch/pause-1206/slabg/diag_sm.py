"""S_M alone at given K for one dump: slack against the json's T(tau) (diagnostic)"""
import sys, json, math, time
from fractions import Fraction as Fr
import validate as V, integrals as IG
from slabg import Domain, Slabs
dump, valjson = sys.argv[1], sys.argv[2]; Ks = [int(a) for a in sys.argv[3:]]
o = json.load(open(valjson)); T = o['T']['tau']
D = V.load(dump); st = V.setup(D)
us_f = float(D['g_ust']); us_fr = Fr(-2) if abs(us_f + 2) < 1e-12 else Fr(-11, 10)
lmu = -1.5 * math.log10(st['mu'])
for K in Ks:
    t0 = time.time()
    A = IG.Assembly(st['P'], Domain(us_fr), st['uu'], st['vv'], mode='tau')
    S1 = Slabs.uniform(-10, us_fr, K)
    rm = IG.S_M(A, S1)
    print(K, 'SM_A-T %+.4f SM_B-T %+.4f' % (math.log10(rm['A']) + lmu - T['SM_A'], math.log10(rm['B']) + lmu - T['SM_B']),
          'nref', rm['nref'], 'circ', rm['n_circ'], 'Y2 options', int((rm['choice2'] >= 0).sum()), 'time %.1f' % (time.time() - t0), flush=True)
