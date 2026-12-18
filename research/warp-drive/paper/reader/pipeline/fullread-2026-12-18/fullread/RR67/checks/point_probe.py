"""Probe one point of G: the eight intervals and the intermediate quantities, for one kind.
Usage: python3 point_probe.py work/tables.pkl KIND p q r"""
import sys, os, pickle
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import flint
from flint import arb
from centre import Grid, J_intervals, arb2iv
from cheb import gfact
from jets import Ctx, Jet
import rules
from rules import residual, xi_bounds
flint.ctx.prec = 200
T = pickle.load(open(sys.argv[1], 'rb'))
kind, p, q, r = map(int, sys.argv[2:6])
ts = [arb(2 * p - 23) / 24]; ss = [arb(2 * q - 23) / 24]
c = 1 - (arb.pi() / 32).cos()
d = [c * (arb(3) / 2) ** k for k in range(10)] + [arb(1) / 4]
xsall = [-1 + (d[k] + d[k + 1]) / 2 for k in range(10)] + [arb(-3) / 4 + (2 * j + 1) * arb(3) / 32 for j in range(8)] \
        + [1 - (d[k] + d[k + 1]) / 2 for k in range(9, -1, -1)]
xs = [xsall[r]]
grid = Grid(ts, ss, xs)
DELTAS = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (2, 0, 0), (1, 1, 0), (1, 0, 1), (0, 2, 0), (0, 1, 1), (0, 0, 2)]
ctx = Ctx(0)
fj = {}
for F in 'RmnWs':
    J = J_intervals(grid, T['coef'][(kind, F)], DELTAS)
    for dl in DELTAS:
        lo, hi = J[dl]; g = gfact(dl)
        fj[(F, dl)] = Jet.const(ctx, lo.reshape(-1) * g, hi.reshape(-1) * g, 1)
xl, xh = arb2iv(xs); ql, qh = xi_bounds(ts[0], ts[0])
f, aux = residual(fj, Jet.const(ctx, xl, xh, 1), Jet.const(ctx, np.array([ql]), np.array([qh]), 1))
for ab in f:
    print(ab, '[%.10e, %.10e]' % (f[ab].lo[0, 0], f[ab].hi[0, 0]))
print('x =', xs[0])
