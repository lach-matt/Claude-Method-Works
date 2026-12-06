"""RIG-FAST: jets of order N (cells3.cell_jets_tmk_shared, K = 3) on a fixed B&B-shaped list, old (rig3c's modules, with
oldN/cells3.py = rig3c's cells3 taking N) against new (rig3f); CPU ms per cell, cold (remat cache empty) and warm, and the
same for a product of two order-N jets (BJet *) on the result.  usage: jetN.py old|new N NPARENT"""
import sys, os, time, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
WHO, N, NP = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
sys.path = [p for p in sys.path if os.path.abspath(p or '.') not in (HERE, os.getcwd())]
if WHO == 'old':
    sys.path[:0] = [os.path.join(HERE, 'oldN'), os.path.abspath(os.path.join(HERE, '..', 'rig3c'))]
else:
    sys.path.insert(0, HERE)
import cells as CL, cells3 as C3, tmk as TK, bjet as BJ
print(WHO, [os.path.relpath(m.__file__, os.path.join(HERE, '..')) for m in (CL, C3, TK, BJ)])
TK.set_order(3)
bg = CL.Background(1)
rng = np.random.default_rng(5); h = 2.0 ** -7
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
cells = np.concatenate(kids); nc = len(cells)
for k in CL.FIELDS:                                   # background derivative tables (one-time, not timed)
    for a in BJ.basis(N)[0]: bg.dcoef(k, a)
out = []
for rep in ('cold', 'warm'):
    c0 = time.process_time(); F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, cells, N); c1 = time.process_time()
    out.append(1e3 * (c1 - c0) / nc)
c0 = time.process_time(); P = F['R'] * F['W']; c1 = time.process_time()
w = float(np.median(F['W'].c.rad))
print('RESULT %s N=%d cells=%d jets cold %.3f warm %.3f ms/cell; jet product %.3f ms/cell; median rad of W-jet coefficients %.3e'
      % (WHO, N, nc, out[0], out[1], 1e3 * (c1 - c0) / nc, w), flush=True)
