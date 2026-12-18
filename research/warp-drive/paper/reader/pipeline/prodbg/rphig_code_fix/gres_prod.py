"""PHI-G: gres5 (P-RES2's float program, fl/gres5.py md5 1b280829, unchanged) run on production's g-hat: the background
jets it reads through g0/sources.approx_from_cheb are replaced, in this process only, by prodfl.jets_float (FLOAT jets
of g-hat at the grid's points; the global chart of the grid is gres5's own).  Everything gres5 prints and saves is a
float.  usage: gres_prod.py CASE_DIR CFG LAYOUT SEED GRID.npz NCHUNK OUTDIR"""
import sys, os, runpy
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
case_dir, cfg, lay, seed, grid, nchunk, outdir = sys.argv[1:8]
import prodbg as PB
import prodfl as PF
import sources
case = PB.Case(os.path.join(case_dir, 'case.txt'), cfg, lay, digests=os.path.join(case_dir, 'digests.txt'))


def approx_from_prod(Cdict, chart, tg, sg, xg, N):
    T3, S3, X3 = np.meshgrid(tg, sg, xg, indexing='ij')
    U = chart.u_of_t(T3); V = chart.v_of_s(S3)
    return PF.jets_float(case, U, V, X3, N), U, V, X3


sources.approx_from_cheb = approx_from_prod
os.chdir(os.path.join(HERE, 'code', 'fl')); sys.path.insert(0, os.path.join(HERE, 'code', 'fl'))
sys.argv = ['gres5.py', seed, os.path.abspath(grid), '0', nchunk, os.path.abspath(outdir)]
runpy.run_path('gres5.py', run_name='__main__')
