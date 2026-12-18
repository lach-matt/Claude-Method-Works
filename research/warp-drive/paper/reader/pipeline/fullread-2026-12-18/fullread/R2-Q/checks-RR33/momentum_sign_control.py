"""Sign of the ADM momentum in terms of the charge Q_(e_l) of the gluing chapter.

(a) Linearised Codazzi equation on Minkowski space R^(1+4), signature (-,+,+,+,+):
    for g = eta + eps*h (generic h) and K_ij := (1/(2N))(d_t g_ij - D_i b_j - D_j b_i) (the chapter's convention),
    to first order  G_(0i) = d_j K_ij - d_i tr K.
    With G = 8 pi T, n = d_t, and the momentum density j^i = T^(0i) = -T_(0i), this gives
    J_i = 2(-d_j K_ij + d_i tr K) = -2 G_(0i) = 16 pi j_i.  So integrating, Q_(e_l) = 16 pi P_l (not -16 pi P_l).
(b) The hole of P_p^* g^KS with p = (m, 0, w e_1, 0): x = Lambda_w y, the hole sits at x^1 = 0, so in y it moves
    along y^1 = -tanh(w) y^0, velocity -tanh w.  With a11 = -6 pi^2 m (checked in charges.py) the momentum is
    Q_(e_1)/16pi = -(3 pi m/8) w = E * (velocity) to first order: consistent with (a), and opposite to -Q/16pi.
"""
import sympy as sp

t = sp.Symbol('t')
x = sp.symbols('x1:5')
co = (t,) + x
n = 5
eps = sp.Symbol('eps')
h = [[sp.Function(f'h{min(a, b)}{max(a, b)}')(*co) for b in range(n)] for a in range(n)]
eta = sp.diag(-1, 1, 1, 1, 1)
g = eta + eps * sp.Matrix(h)

# linearised Ricci tensor and Einstein tensor: R_ab = 1/2(d^c d_a h_bc + d^c d_b h_ac - box h_ab - d_a d_b h)
etainv = eta  # diagonal +-1
def d(f, a):
    return sp.diff(f, co[a])
htr = sum(etainv[c, c] * h[c][c] for c in range(n))
def ric(a, b):
    s = 0
    for c in range(n):
        s += etainv[c, c] * (d(d(h[b][c], c), a) + d(d(h[a][c], c), b) - d(d(h[a][b], c), c))
    s -= d(d(htr, a), b)
    return s / 2
Rs = sum(etainv[a, a] * ric(a, a) for a in range(n))
def G(a, b):
    return ric(a, b) - eta[a, b] * Rs / 2

# K to first order: N = 1 + O(eps), beta_i = eps h_0i, D -> d
def K(i, j):
    return -(d(h[i][j], 0) - d(h[0][j], i) - d(h[0][i], j)) / 2
trK = sum(K(i, i) for i in range(1, n))
ok = True
for i in range(1, n):
    lhs = G(0, i)
    rhs = sum(d(K(i, j), j) for j in range(1, n)) - d(trK, i)
    ok = ok and sp.simplify(sp.expand(lhs - rhs)) == 0
print('linearised Codazzi  G_0i = d_j K_ij - d_i trK :', ok)

# (b) worldline of the hole under x = Lambda_w y (boost along 1)
w, y0, y1 = sp.symbols('w y0 y1', real=True)
L = sp.Matrix([[sp.cosh(w), sp.sinh(w)], [sp.sinh(w), sp.cosh(w)]])  # exp(w B), B = [[0,1],[1,0]] on (t, x1)
xv = L * sp.Matrix([y0, y1])
sol = sp.solve(sp.Eq(xv[1], 0), y1)[0]
print('hole worldline in y: y1 =', sp.simplify(sol), ' -> velocity', sp.simplify(sp.diff(sol, y0)))
m = sp.Symbol('m', positive=True)
a11 = -6 * sp.pi**2 * m
E = 6 * sp.pi**2 * m / (16 * sp.pi)
v = -w  # first order
print('Q_(e_1)/16pi =', sp.simplify(a11 * w / (16 * sp.pi)), ';  E*v =', sp.simplify(E * v),
      ';  equal:', sp.simplify(a11 * w / (16 * sp.pi) - E * v) == 0)
