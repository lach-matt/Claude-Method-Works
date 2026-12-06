import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import prodbg as PB
from prodbg import TK, BJ, BJet, qball
orig = PB.phi_jet
def wrap(sT, sj, N):
    rho, lo, hi = sT._hull3(); print('phi_jet hull', lo, hi, 'jet c1..', [np.asarray(sj.c[q].to_ball().mid) for q in range(1, 3)])
    return orig(sT, sj, N)
PB.phi_jet = wrap
exec(open(PB.HERE + '/t_smoke.py').read().replace('import prodbg as PB', ''))
