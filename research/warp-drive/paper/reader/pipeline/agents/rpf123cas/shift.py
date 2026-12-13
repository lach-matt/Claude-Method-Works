
# Check eq:tl5-cip-shift: Ric(d_v, d_x) for the class metric in the gauge.
import sympy as sp
u, v, x, p1, p2 = X = sp.symbols('u v x phi1 phi2')
R, P, Q, W, be = [sp.Function(n)(u, v, x) for n in ('R', 'P', 'Q', 'W', 'beta')]
Gx = R**2 * sp.exp(-2 * (P + Q)) / (4 * (1 - x**2))
g = sp.zeros(5, 5)
g[0, 1] = g[1, 0] = -2 * sp.exp(2 * W)
# G_x (dx - beta du)^2
g[2, 2] = Gx
g[0, 2] = g[2, 0] = -Gx * be
g[0, 0] = Gx * be**2
g[3, 3] = R**2 * (1 + x) / 2 * sp.exp(2 * P)
g[4, 4] = R**2 * (1 - x) / 2 * sp.exp(2 * Q)
gi = sp.simplify(g.inv())
n = 5
Gam = [[[sp.simplify(sum(gi[a, d] * (sp.diff(g[d, c], X[b]) + sp.diff(g[d, b], X[c]) - sp.diff(g[b, c], X[d])) for d in range(n)) / 2)
         for c in range(n)] for b in range(n)] for a in range(n)]
def Ric(b, c):
    return (sum(sp.diff(Gam[a][b][c], X[a]) for a in range(n)) - sum(sp.diff(Gam[a][b][a], X[c]) for a in range(n))
            + sum(Gam[a][a][d] * Gam[d][b][c] for a in range(n) for d in range(n))
            - sum(Gam[a][c][d] * Gam[d][b][a] for a in range(n) for d in range(n)))
Rvx = Ric(1, 2)
D = sp.diff
f = (D(W, x, v) - 3 * D(R, v) / R * D(W, x) + 2 * D(sp.log(R), x, v) + D(P + Q, x, v)
     + (D(R, x) / R + D(P, x) + 1 / (2 * (1 + x))) * D(2 * P + Q, v)
     + (D(R, x) / R + D(Q, x) - 1 / (2 * (1 - x))) * D(P + 2 * Q, v))
claim = D(R**3 * sp.exp(-2 * W) * Gx * D(be, v), v) / (4 * R**3) - f
print('Ric_vx - claim =', sp.simplify(sp.expand(Rvx - claim)))
# also the vanishing of Ric(v, phi_i) and the Raychaudhuri Ric_vv
print('Ric_v,phi1 =', sp.simplify(Ric(1, 3)), ' Ric_v,phi2 =', sp.simplify(Ric(1, 4)))
rv = -(3 / R) * (D(R, v, 2) - 2 * D(W, v) * D(R, v)) - (D(P, v)**2 + D(Q, v)**2 + (D(P, v) + D(Q, v))**2)
print('Ric_vv - claim =', sp.simplify(sp.expand(Ric(1, 1) - rv)))
# beta = -2 e^{2W} g^{-1}(dv, dx)
print('beta check:', sp.simplify(-2 * sp.exp(2 * W) * gi[1, 2] - be))
