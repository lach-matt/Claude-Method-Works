"""Sanity check of the meaning of the box numbers: on a 6x6x6 tensor grid of points of a box (corners included),
the order-0 rule intervals containing f_ab must have max|.| <= kappa(box) <= v 1e-6.
Usage: python3 box_vs_points.py work/tables.pkl"""
import sys, os, pickle
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import flint
from flint import arb
from centre import Grid, J_intervals, arb2iv
from cheb import gfact
from jets import Ctx, Jet
from rules import residual, xi_bounds
flint.ctx.prec = 200
T = pickle.load(open(sys.argv[1], 'rb'))
A = lambda p, q: arb(p) / q
c0 = 1 - (arb.pi() / 32).cos(); d = [c0 * (arb(3) / 2) ** k for k in range(10)] + [arb(1) / 4]
def box(region, i, j, k):
    if region == 'star':
        return 1, (A(-1, 2) + A(2 * i + 1, 128), A(-1, 2) + A(2 * j + 1, 128), A(2 * k + 1, 256)), (A(1, 128), A(1, 128), A(1, 256)), T['bstar'][i, j, k]
    if region == 1:
        return 2, (A(-31, 32) + A(2 * i + 1, 512), A(15, 16) + A(2 * j + 1, 512), A(-21, 32) + A(2 * k + 1, 1024)), (A(1, 512), A(1, 512), A(1, 1024)), T['bsec'][1][i, j, k]
    if region in (2, 3):
        kk = 9 if region == 2 else 8; L = d[kk + 1] - d[kk]
        return 2, (A(-31, 32) + A(2 * i + 1, 256), A(15, 16) + A(2 * j + 1, 256), -1 + d[kk] + 7 * L / 16 + (2 * k + 1) * L / 128), (A(1, 256), A(1, 256), L / 128), T['bsec'][region][i, j, k]
    if region == 4:
        return 2, (A(-1, 2) + A(2 * i + 1, 256), A(3, 8) + A(2 * j + 1, 256), A(5, 8) + A(2 * k + 1, 512)), (A(1, 256), A(1, 256), A(1, 512)), T['bsec'][4][i, j, k]
DELTAS = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (2, 0, 0), (1, 1, 0), (1, 0, 1), (0, 2, 0), (0, 1, 1), (0, 0, 2)]
ctx = Ctx(0)
offs = [arb(-1), arb(-3) / 5, arb(-1) / 5, arb(1) / 5, arb(3) / 5, arb(1)]
rng = np.random.default_rng(1)
cases = [('star', 0, 31, 0), (1, 0, 4, 0), (2, 0, 3, 0), (3, 0, 3, 0), (4, 0, 15, 15)]
cases += [('star',) + tuple(int(z) for z in rng.integers(0, 32, 3)) for _ in range(3)] + [(4,) + tuple(int(z) for z in rng.integers(0, 16, 3)) for _ in range(2)]
for case in cases:
    kind, c, h, v = box(*case)
    ts = [c[0] + o * h[0] for o in offs]; ss = [c[1] + o * h[1] for o in offs]; xs = [c[2] + o * h[2] for o in offs]
    g = Grid(ts, ss, xs); n = 216
    fj = {}
    for F in 'RmnWs':
        J = J_intervals(g, T['coef'][(kind, F)], DELTAS)
        for dl in DELTAS:
            lo, hi = J[dl]; gg = gfact(dl)
            fj[(F, dl)] = Jet.const(ctx, lo.reshape(-1) * gg, hi.reshape(-1) * gg, n)
    xl, xh = arb2iv(xs)
    XL = np.tile(xl, 36); XH = np.tile(xh, 36)
    qb = [xi_bounds(t, t) for t in ts]
    QL = np.repeat([q[0] for q in qb], 36); QH = np.repeat([q[1] for q in qb], 36)
    f, _ = residual(fj, Jet.const(ctx, XL, XH, n), Jet.const(ctx, QL, QH, n))
    m = max(np.maximum(np.abs(f[ab].lo[0]), np.abs(f[ab].hi[0])).max() for ab in f)
    print('box', case, 'kind', kind, ': max over 216 points of max|I_ab| = %.6e ; printed v 1e-6 = %.6e ; ratio %.3f'
          % (m, v * 1e-6, m / (v * 1e-6)))
