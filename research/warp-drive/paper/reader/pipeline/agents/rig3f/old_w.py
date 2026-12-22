"""RIG-FAST helper for t_fast.py: the OLD code's (rig3c, RIG-COND's) |R^| enclosures of the new workload on cell lists
(cells3.cell_jets_tmk_shared + rnew.rnorm_bounds, one list per seed, as bnbfull.py's refinement step).  Imports only
from ../rig3c (and ../g0 through it), writes only OUT.npz (PYTHONDONTWRITEBYTECODE=1: nothing lands in rig3c/).
usage: old_w.py IN.npz OUT.npz K      IN.npz: seeds (n,), I (n, 3, 2) cell intervals in (t, sigma, x)"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
OLD = os.path.abspath(os.path.join(HERE, '..', 'rig3c'))
sys.path = [p for p in sys.path if os.path.abspath(p or '.') not in (HERE, os.getcwd())]
sys.path.insert(0, OLD)
import numpy as np
import cells as CL, cells3 as C3, rnew as RN, tmk as TK
for m in (CL, C3, RN, TK):
    assert os.path.dirname(os.path.abspath(m.__file__)) == OLD, m.__file__
Z = np.load(sys.argv[1]); K = int(sys.argv[3]); TK.set_order(K)
seeds = Z['seeds']; I = Z['I']
up = np.zeros(len(seeds)); lo = np.zeros(len(seeds))
for sd in sorted(set(int(s) for s in seeds)):
    ii = np.flatnonzero(seeds == sd)
    bg = CL.Background(sd)
    F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, I[ii], 2)
    up[ii], lo[ii] = RN.rnorm_bounds(F, Xt, Ut)
np.savez(sys.argv[2], up=up, lo=lo)
