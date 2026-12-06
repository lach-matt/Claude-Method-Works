"""RIG-FAST: the new workload (cells3 shared jets + rnew formula) on a B&B-shaped kid list with the modules of CODEDIR:
CPU ms per cell (cold remat cache, then warm) and the |R^| bounds, saved to bench/cmpw_<code>_n<NP>_e<E>.npz.
usage: cmpw.py CODEDIR NPARENT E [SEED]"""
import sys, os, time, numpy as np
CODEDIR = os.path.abspath(sys.argv[1])
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path = [p for p in sys.path if os.path.abspath(p or '.') not in (HERE, os.getcwd())]
sys.path.insert(0, CODEDIR)
import cells as CL, cells3 as C3, rnew as RN, tmk as TK
for m in (CL, C3, RN, TK):
    assert os.path.dirname(os.path.abspath(m.__file__)) == CODEDIR
NP, E = int(sys.argv[2]), int(sys.argv[3]); SEED = int(sys.argv[4]) if len(sys.argv) > 4 else 1
TK.set_order(3)
bg = CL.Background(SEED)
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
out = {}
for rep in ('cold', 'warm'):
    c0 = time.process_time(); F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, cells, 2); c1 = time.process_time()
    up, lo = RN.rnorm_bounds(F, Xt, Ut); c2 = time.process_time()
    out['jets_' + rep] = 1e3 * (c1 - c0) / len(cells); out['form_' + rep] = 1e3 * (c2 - c1) / len(cells)
    print('%s: %d cells, jets %.3f ms/cell, formula %.3f ms/cell' % (rep, len(cells), out['jets_' + rep], out['form_' + rep]), flush=True)
np.savez(os.path.join(HERE, 'bench', 'cmpw_%s_n%d_e%d_s%d.npz' % (os.path.basename(CODEDIR), NP, E, SEED)), up=up, lo=lo, cells=cells,
         **{k: np.array(v) for k, v in out.items()})
