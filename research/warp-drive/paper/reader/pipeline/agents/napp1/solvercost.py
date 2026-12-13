"""Projected run time of a characteristic cell-marching solver at the tables' precision (deduced from measured inputs):
cells of size h_u x h_v with lambda h_u h_v <= c0 (Picard contraction per cell; lambda = 4 M^2 Omega^2/R^2, measured to
4 % by stiff.py), local degree p in (u, v), M Chebyshev-Lobatto nodes in x, K Picard sweeps per cell, and a cost per
node-sweep (the axis-regular right side plus the x-derivatives) measured in numpy double-double (dd.py, 24 us for the
right side) and estimated for compiled double-double / quad-double."""
import numpy as np, sys
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/napp1')
import rep
CASES = {'s1A': (-2.0, 80, 'dd'), 's2A': (-2.0, 80, 'dd'), 's2D': (-1.1, 92, 'dd'), 's1D': (-1.1, 140, 'qd')}
c0, p, K = 2.0, 16, 20
cost = {'numpy-dd': 50e-6, 'C-dd': 8e-6, 'C-qd': 40e-6}     # seconds per node-sweep (see the docstring)
for case, (us, M, prec) in CASES.items():
    # cells: integral of lambda/c0 over the (u, v) domain, extended by 5 % per side
    xi = np.linspace(rep.xi_of_u(-10) - 0.06, rep.xi_of_u(us) + 0.06, 1500)
    u = -1 + 0.002 * np.sinh(xi); v = np.linspace(0.42, 3.58, 400)
    U, V = np.meshgrid(u, v, indexing='ij')
    R, W = rep.seed_RW(U, V); O2 = np.exp(2 * W)
    lam = 4 * M ** 2 * O2 / R ** 2
    du = np.gradient(u)[:, None]; dv = np.gradient(v)[None, :]
    cells = (lam / c0 * np.abs(du) * dv).sum()
    nodes = (p + 1) ** 2 * M
    sweeps = cells * nodes * K
    pr = {k: sweeps * c / 3600 for k, c in cost.items()}
    key = 'C-qd' if prec == 'qd' else 'C-dd'
    print('%s (u* = %.1f, M = %d, %s): cells %.2e, node-sweeps %.2e; single-core hours: numpy-dd %.0f, compiled dd %.0f,'
          ' compiled qd %.0f; on 4 cores (%s): %.0f h' % (case, us, M, prec, cells, sweeps, pr['numpy-dd'], pr['C-dd'], pr['C-qd'], key, pr[key] / 4))
