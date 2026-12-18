"""RIG-COND: cProfile of the shared-contraction jets on a B&B-shaped list (as prof.py), top functions by total time."""
import sys, cProfile, pstats, numpy as np
sys.argv = ['prof.py', '1', '3', '128', '7']
sys.path.insert(0, '../g0')
import cells as CL, cells3 as C3, tmk as TK
TK.set_order(3)
bg = CL.Background(1)
SEED, Kk, NP, E = 1, 3, 128, 7
exec(open('prof.py').read().split("out = {")[0].split("bg = CL.Background(SEED)")[1])
pr = cProfile.Profile(); pr.enable()
F2, (U2, V2, X2) = C3.cell_jets_tmk_shared(bg, cells, 2)
pr.disable()
st = pstats.Stats(pr); st.sort_stats('tottime').print_stats(18)
