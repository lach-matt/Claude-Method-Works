"""Recompute the table of sec:tab-d-points (every point of G, both kinds), the widths and the five f_ll intervals.
Usage: python3 points.py work/tables.pkl work/points_out.pkl"""
import sys, os, pickle, time, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import flint
from flint import arb
from fractions import Fraction as Fr
from centre import Grid, J_intervals
from cheb import gfact
from jets import Ctx, Jet
from rules import residual, xi_bounds

flint.ctx.prec = 200
T = pickle.load(open(sys.argv[1], 'rb'))

def G_coords():
    ts = [arb(2 * p - 23) / 24 for p in range(24)]
    c = 1 - (arb.pi() / 32).cos()
    d = [c * (arb(3) / 2) ** k for k in range(10)] + [arb(1) / 4]
    xs = [-1 + (d[k] + d[k + 1]) / 2 for k in range(10)]
    xs += [arb(-3) / 4 + (2 * r + 1) * arb(3) / 32 for r in range(8)]
    xs += [1 - (d[k] + d[k + 1]) / 2 for k in range(9, -1, -1)]
    return ts, list(ts), xs, d

ts, ss, xs, d = G_coords()
assert all((xs[i] < xs[i + 1]) for i in range(27))
grid = Grid(ts, ss, xs)
DELTAS = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (2, 0, 0), (1, 1, 0), (1, 0, 1), (0, 2, 0), (0, 1, 1), (0, 0, 2)]
ctx = Ctx(0)
NP = 24 * 24 * 28
# x and xi constant jets
xlo = np.empty(NP); xhi = np.empty(NP); xilo = np.empty(NP); xihi = np.empty(NP)
from centre import arb2iv
xl, xh = arb2iv(xs); tl = None
for p in range(24):
    lo, hi = xi_bounds(ts[p], ts[p])
    for q in range(24):
        sl = slice((p * 24 + q) * 28, (p * 24 + q + 1) * 28)
        xlo[sl] = xl; xhi[sl] = xh; xilo[sl] = lo; xihi[sl] = hi
xj = Jet.const(ctx, xlo, xhi, NP); xij = Jet.const(ctx, xilo, xihi, NP)

ABS = ['ll', 'ln', 'nn', 'lx', 'nx', 'xx', '11', '22']
out = {}
for kind in (1, 2):
    t0 = time.time()
    fj = {}
    Jc = {}
    for F in 'RmnWs':
        J = J_intervals(grid, T['coef'][(kind, F)], DELTAS)
        Jc[F] = J
        for dl in DELTAS:
            lo, hi = J[dl]
            g = gfact(dl)
            fj[(F, dl)] = Jet.const(ctx, lo.reshape(-1) * g, hi.reshape(-1) * g, NP)   # g in {1, 2}: exact
    f, aux = residual(fj, xj, xij)
    lo = np.array([f[ab].lo[0] for ab in ABS]).reshape(8, 24, 24, 28)
    hi = np.array([f[ab].hi[0] for ab in ABS]).reshape(8, 24, 24, 28)
    out[kind] = dict(lo=lo, hi=hi, Rlo=Jc['R'][(0, 0, 0)][0], Rhi=Jc['R'][(0, 0, 0)][1])
    print('kind', kind, 'evaluated in', round(time.time() - t0, 1), 's', flush=True)
pickle.dump(dict(out=out, xs=[(float(x.lower()), float(x.upper())) for x in xs]), open(sys.argv[2], 'wb'))
