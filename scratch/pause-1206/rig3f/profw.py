"""RIG-FAST: cProfile of the new workload (cells3 shared jets + rnew/rfrm formula) on a B&B-shaped kid list.
usage: profw.py CODEDIR NPARENT [E] [N]  (NPARENT parents of half-width 2^-E... split in 8, as rig3c/prof.py builds them)"""
import sys, os, time, cProfile, pstats, numpy as np
CODEDIR = os.path.abspath(sys.argv[1])
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path = [p for p in sys.path if os.path.abspath(p or '.') not in (HERE, os.getcwd())]
sys.path.insert(0, CODEDIR)
import cells as CL, cells3 as C3, rnew as RN, tmk as TK
NP = int(sys.argv[2]); E = int(sys.argv[3]) if len(sys.argv) > 3 else 7; N = int(sys.argv[4]) if len(sys.argv) > 4 else 2
TK.set_order(3)
bg = CL.Background(1)
def kidlist(NP, E, seed=5):
    rng = np.random.default_rng(seed); h = 2.0 ** -E
    par = np.zeros((NP, 3, 2)); lim = [(-1.0, -0.0234), (-1.0, 1.0), (-1.0, 1.0)]
    for i in range(3):
        n = int((lim[i][1] - lim[i][0]) / (4 * h)); k = rng.integers(0, n, NP)
        par[:, i, 0] = lim[i][0] + 4 * h * k; par[:, i, 1] = par[:, i, 0] + 4 * h
    kids = []
    for bits in range(8):
        ch = par.copy(); m = 0.5 * (par[:, :, 0] + par[:, :, 1])
        for ax in range(3):
            if (bits >> ax) & 1: ch[:, ax, 0] = m[:, ax]
            else: ch[:, ax, 1] = m[:, ax]
        kids.append(ch)
    return np.concatenate(kids)
cells = kidlist(NP, E)
# warm the remat cache on a different list so that cache effects are not profiled twice
F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, cells, N)
up, lo = RN.rnorm_bounds(F, Xt, Ut)
c0 = time.process_time(); F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, cells, N); c1 = time.process_time()
up, lo = RN.rnorm_bounds(F, Xt, Ut); c2 = time.process_time()
print('cells %d: jets %.2f ms/cell (warm remat cache), formula %.2f ms/cell' % (len(cells), 1e3 * (c1 - c0) / len(cells), 1e3 * (c2 - c1) / len(cells)))
pr = cProfile.Profile(); pr.enable()
F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, cells, N)
pr.disable(); st = pstats.Stats(pr); st.sort_stats('tottime').print_stats(14)
pr = cProfile.Profile(); pr.enable()
up, lo = RN.rnorm_bounds(F, Xt, Ut)
pr.disable(); st = pstats.Stats(pr); st.sort_stats('tottime').print_stats(14)
