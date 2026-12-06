"""Angular stiffness of the axis-regular evolution system on the seed (computed): linearise E_m = (f11 - fxx)/(1+x) and
E_n = (f22 - fxx)/(1-x) in (m, n) about the seed at (u, v), write the x-part as an operator K on Chebyshev-Lobatto
values (M nodes), and report the largest |eigenvalue| lambda of m_uv = K m: the Picard/cell condition is
lambda * du * dv = O(1) per cell."""
import sympy as sp, numpy as np, sys
from chform import x, ES, OM2, J
from regform import regular_components
f = regular_components(x, J, ES, OM2, one=sp.Integer(1))
Em = sp.cancel(sp.expand(f['11'] - f['xx']) / (1 + x)); En = sp.cancel(sp.expand(f['22'] - f['xx']) / (1 - x))
zero = {J[k][d]: 0 for k in ('m', 'n', 's') for d in J[k]}
lin = {}
for nm, E in (('m', Em), ('n', En)):
    for k in ('m', 'n'):
        for d in ('', 'x', 'xx', 'uv'):
            lin[(nm, k, d)] = sp.lambdify([x, ES, OM2] + [J[q][dd] for q in ('R', 'W') for dd in J[q]], sp.diff(E, J[k][d]).subs(zero), 'numpy')
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0')
import sources as S0
M = int(sys.argv[1]) if len(sys.argv) > 1 else 84
xn = np.cos(np.pi * np.arange(M) / (M - 1))
from numpy.polynomial import chebyshev as Ch
T = Ch.chebvander(xn, M - 1); Ti = np.linalg.inv(T)
D1 = Ch.chebvander(xn, M - 1) @ np.array([Ch.chebder(np.eye(M)[k], 1).tolist() + [0] for k in range(M)]).T @ Ti
D2 = D1 @ D1
for (u0, v0) in ((-10, 0.5), (-10, 3.5), (-5, 2.0), (-3, 2.0), (-2, 0.5), (-2, 3.5), (-1.1, 0.5), (-1.1, 3.5)):
    sj = S0.seed(np.array([u0]), np.array([v0]), np.array([0.0]), 2)
    vals = []
    for q in ('R', 'W'):
        for dd, a in (('', (0, 0, 0)), ('u', (1, 0, 0)), ('v', (0, 1, 0)), ('x', (0, 0, 1)), ('uu', (2, 0, 0)), ('uv', (1, 1, 0)), ('vv', (0, 2, 0)), ('ux', (1, 0, 1)), ('vx', (0, 1, 1)), ('xx', (0, 0, 2))):
            vals.append(float(sj[q].deriv_value(a)[0]))
    Rv, Wv = vals[0], vals[10]
    om2 = np.exp(2 * Wv)
    K = np.zeros((2 * M, 2 * M))
    for r, nm in enumerate(('m', 'n')):
        cuv = lin[(nm, nm, 'uv')](xn, 1.0, om2, *vals)
        for c, k in enumerate(('m', 'n')):
            blk = (np.diag(np.broadcast_to(lin[(nm, k, '')](xn, 1.0, om2, *vals), (M,))) + np.diag(np.broadcast_to(lin[(nm, k, 'x')](xn, 1.0, om2, *vals), (M,))) @ D1
                   + np.diag(np.broadcast_to(lin[(nm, k, 'xx')](xn, 1.0, om2, *vals), (M,))) @ D2)
            K[r * M:(r + 1) * M, c * M:(c + 1) * M] = -blk / np.broadcast_to(cuv, (M,))[:, None]
    ev = np.linalg.eigvals(K)
    print('seed at (u, v) = (%5.1f, %.1f): R = %.3f, Omega^2 = %.3f, M = %d: max |lambda| = %.3e, max Re lambda = %.3e, '
          'compare 4 M^2 Omega^2/R^2 = %.3e' % (u0, v0, Rv, om2, M, np.abs(ev).max(), ev.real.max(), 4 * (M - 1) ** 2 * om2 / Rv ** 2))
