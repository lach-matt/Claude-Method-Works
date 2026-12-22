"""RIG-FAST helper for t_fast.py: the OLD code's (rig2) |R^| enclosures on a list of cells, at order K, one cell per
call of rig2's cell_jets_tmk_tp (so rig2 is exercised exactly as bnb_demo.py's refinement step uses it).  Imports only
from ../rig2 and ../g0, writes only OUT.npz (run with PYTHONDONTWRITEBYTECODE=1 so nothing lands in rig2/).
usage: old_cells.py IN.npz OUT.npz K      IN.npz: seeds (n,), I (n, 3, 2) cell intervals in (t, sigma, x)"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
OLD = os.path.abspath(os.path.join(HERE, '..', 'rig2'))
sys.path = [p for p in sys.path if os.path.abspath(p or '.') != HERE]
sys.path.insert(0, os.path.join(HERE, '..', 'g0')); sys.path.insert(0, OLD)
import numpy as np
import cells as CL, rhat as RH, tmk as TK
for m in (CL, RH, TK):
    assert os.path.dirname(os.path.abspath(m.__file__)) == OLD, m.__file__
Z = np.load(sys.argv[1]); K = int(sys.argv[3]); TK.set_order(K)
seeds = Z['seeds']; I = Z['I']
bgs = {}
up = np.zeros(len(seeds)); lo = np.zeros(len(seeds))
for i, (sd, c) in enumerate(zip(seeds, I)):
    sd = int(sd)
    if sd not in bgs:
        bgs[sd] = CL.Background(sd)
    F, (Ut, Vt, Xt) = CL.cell_jets_tmk_tp(bgs[sd], [tuple(c[0])], [tuple(c[1])], [tuple(c[2])], 2)
    u, l = RH.rnorm(F, Xt, Ut, chunk=128)
    up[i] = u.ravel()[0]; lo[i] = l.ravel()[0]
np.savez(sys.argv[2], up=up, lo=lo)
