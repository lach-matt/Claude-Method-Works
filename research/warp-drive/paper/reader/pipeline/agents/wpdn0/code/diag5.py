"""diag5.py -- WP-DN0 diagnostic: the gen_k.py LK2 coefficients on one u-interval (finite or not). Diagnostic only."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from flint import arb
import seed, b5
seed.set_prec(256)
GK = b5.gen_k()
S = seed.seed(arb(-10).union(arb(-9)))
for (qa, qb, key, exs) in GK.LK2:
    v = seed.compile_expr(exs)(S.R, S.u, b5.XBALL)
    print(qa, qb, key, v.str(5), '|', exs[:150])
print('NDT2', seed.compile_expr(GK.NDT2)(S.R, S.u, arb(0)).str(5))
for nm in ('dv_norm', 'T_norm', 'T0', 'a', 'lam', 'dRu', 'cp', 'c', 'Om2'):
    print(nm, getattr(S, nm).str(5))
