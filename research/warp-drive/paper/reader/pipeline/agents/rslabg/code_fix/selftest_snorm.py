"""R-SLAB-G: the S-norm selftests (t_Snorm at u* = -2 and -11/10: 14 checks) on the integrals.py of the directory given
(default this one), plus a regression check of the Lines fix: the closed-form S-norm of the density 1 with the grid's
first u-node one ulp above -10, as the evaluator's grid has it (grid_cells then inserts an unsplittable one-ulp column),
must stay an upper bound and must not grow with the line depth.  usage: selftest_snorm.py [CODEDIR] [regression]"""
import sys, time, os
from fractions import Fraction as Fr
D = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 and os.path.isdir(sys.argv[1]) else os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import numpy as np
import integrals as IG, selftest, slabg
from slabg import Domain, Slabs, HALF
assert IG.__file__.startswith(D), IG.__file__
print('integrals.py from', IG.__file__, flush=True)
t0 = time.time()
only_reg = 'regression' in sys.argv[1:]
if not only_reg:
    for us in (Fr(-2), Fr(-11, 10)):
        selftest.t_Snorm(us)
    print('t_Snorm: %s in %.1f s' % ('FAILED ' + ', '.join(selftest.FAIL) if selftest.FAIL else 'passed', time.time() - t0), flush=True)
one = lambda u, v: np.ones_like(u)
for us_fr in (Fr(-2), Fr(-11, 10)):
    us = float(us_fr)
    ex1, ex2 = selftest.exact_Snorm_const(0.9, 0.7, us, weight=False)
    P, uu, vv = selftest.make(0.9, 0.7, us, funcs=dict(d=one, ao=one, ai=one), mono=dict(d=(1, 1), ao=(1, 1), ai=(1, 1)))
    uu = uu.copy(); uu[0] = np.nextafter(-10.0, 0.0)
    A = IG.Assembly(P, Domain(us_fr), uu, vv)
    S1 = Slabs.uniform(-10, us_fr, 64); S2 = Slabs.uniform(HALF, Fr(7, 2), 64)
    sl = []
    for dep in (0, 1, 2):
        r = IG.S_norm(A, S1, S2, lambda g, o: g('d'), lambda g, o: g('d'), weight=False, depth=dep)
        sl.append((float(r['o']) / ex1 - 1, float(r['i']) / ex2 - 1))
        selftest.check('S-norm one-ulp first column u*=%s weight 1 n=64 depth %d: upper bound' % (us_fr, dep), sl[-1][0] >= -1e-9 and sl[-1][1] >= -1e-9,
                       'slack o %.3e i %.3e' % sl[-1])
    selftest.check('S-norm one-ulp first column u*=%s: slack does not grow with the line depth' % us_fr,
                   sl[1][0] <= sl[0][0] and sl[2][0] <= sl[1][0] and sl[1][1] <= sl[0][1] and sl[2][1] <= sl[1][1],
                   'o %s, i %s' % (['%.3e' % x[0] for x in sl], ['%.3e' % x[1] for x in sl]))
print('selftest_snorm %s in %.1f s' % ('FAILED ' + ', '.join(selftest.FAIL) if selftest.FAIL else 'passed', time.time() - t0), flush=True)
sys.exit(1 if selftest.FAIL else 0)
