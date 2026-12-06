"""RIG-FAST: the largest use of the pointwise bound in t_fast's section B (jets and Rf) on its 100 random K = 3 cells,
to full precision (t_fast prints 3 digits).  Imports t_fast (unmutated) and wraps its pw()."""
import sys, os
sys.argv = [sys.argv[0]]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import t_fast as T
uses = {'jets': [], 'Rf': []}
orig = T.pw
def pw2(cc, rc, pc, rp, dl, K):
    v, u = orig(cc, rc, pc, rp, dl, K)
    (uses['Rf'] if cc.shape[1] == 625 else uses['jets']).append((u, v))
    return v, u
T.pw = pw2
rng = np.random.default_rng(7)
T.sec_BC(3, T.rand_cells(100, rng), rng, old=False)
for k, L in uses.items():
    u = np.array([a for a, b in L]); v = sum(b for a, b in L)
    print('%s: %d checks, violations %d, max use %.12f, uses > 0.999: %d, > 0.99: %d, median %.4f'
          % (k, len(u), v, u.max(), int((u > 0.999).sum()), int((u > 0.99).sum()), np.median(u)))
