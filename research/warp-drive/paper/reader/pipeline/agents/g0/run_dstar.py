#!/usr/bin/env python3
"""G0 / L6a (computed, floating point): a provisional run of the record's double-null solver (dnsolve5.py, imported
read-only from the record) on the target D* only: u in [-10, u1], v in [0, v1], seed 1 (lam = 1, A = 1), M angular
nodes, long double at the ld nodes next to each axis.  The domain of dependence of D* = [-10,-1.1] x [1/2,7/2] lies in
u <= -1.1, so stopping the grid at u1 = -1.05 loses nothing for D*.
usage: run_dstar.py M Nu Nv u1 v1 out.npz [lam]"""
import sys, time, importlib.util, numpy as np
TOP = '/home/user/Claude-Method-Works/research/warp-drive/docket68/n1star'
spec = importlib.util.spec_from_file_location('dnsolve5', TOP + '/dnsolve5.py')
d5 = importlib.util.module_from_spec(spec); spec.loader.exec_module(d5)
M, Nu, Nv = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
u1, v1, out = float(sys.argv[4]), float(sys.argv[5]), sys.argv[6]
lam = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
t0 = time.time()
E = d5.Eqs()
print('equations set up in %.0f s' % (time.time() - t0), flush=True)
G = d5.Grid(M, -10.0, u1, Nu, 0.0, v1, Nv, a=0.002, ld=3)
t0 = time.time()
A, mask = d5.run(E, G, d5.Data(lam, 1.0), 0.3, log=lambda d, n, mm: print('  diag', d, n, '%.3e' % mm, '%.0f s' % (time.time() - t0), flush=True))
print('run done in %.0f s; masked cells %d of %d' % (time.time() - t0, int(mask.sum()), mask.size), flush=True)
np.savez_compressed(out, mask=mask, u=G.u, v=G.v, x=G.x, **{f: A[f] for f in d5.ALL})
print('written', out)
