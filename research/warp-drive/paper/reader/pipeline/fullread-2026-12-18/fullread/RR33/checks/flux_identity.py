"""Check of the linear part of the flux identity (Lemma: the flux identity) in R^4:
for N affine and Y affine with antisymmetric linear part (Killing initial data of flat space),
  N (d_i d_j h_ij - Lap tr h) - 2 Y^i (d_j K_ij - d_i tr K)
    = div of the vector  B_i := N(d_j h_ij - d_i tr h) - (d_j N h_ij - d_i N tr h) - 2(Y^j K_ij - Y_i tr K)
for arbitrary symmetric h, K (generic functions).  Also checks the scaling law of the constraint map:
rho(c^-1 K, c^-2 g) = c^2 rho(K, g) on a sample metric, and J(c^-1 K, c^-2 g) = c J(K, g).
"""
import sympy as sp

x = sp.symbols('x1:5')
n = 4
h = [[sp.Function(f'h{min(i,j)}{max(i,j)}')(*x) for j in range(n)] for i in range(n)]
K = [[sp.Function(f'K{min(i,j)}{max(i,j)}')(*x) for j in range(n)] for i in range(n)]
a0 = sp.Symbol('a0')
a = sp.symbols('a1:5')
b = sp.symbols('b1:5')
Wm = sp.Matrix(4, 4, lambda i, j: 0)
ws = {}
for i in range(4):
    for j in range(i + 1, 4):
        ws[(i, j)] = sp.Symbol(f'W{i}{j}')
        Wm[i, j] = ws[(i, j)]
        Wm[j, i] = -ws[(i, j)]
N = a0 + sum(a[i] * x[i] for i in range(4))
Y = [b[i] + sum(Wm[i, j] * x[j] for j in range(4)) for i in range(4)]

trh = sum(h[i][i] for i in range(n))
trK = sum(K[i][i] for i in range(n))
lhs = N * (sum(sp.diff(h[i][j], x[i], x[j]) for i in range(n) for j in range(n)) - sum(sp.diff(trh, x[i], 2) for i in range(n)))
lhs += -2 * sum(Y[i] * (sum(sp.diff(K[i][j], x[j]) for j in range(n)) - sp.diff(trK, x[i])) for i in range(n))
B = []
for i in range(n):
    Bi = N * (sum(sp.diff(h[i][j], x[j]) for j in range(n)) - sp.diff(trh, x[i]))
    Bi -= sum(sp.diff(N, x[j]) * h[i][j] for j in range(n)) - sp.diff(N, x[i]) * trh
    Bi -= 2 * (sum(Y[j] * K[i][j] for j in range(n)) - Y[i] * trK)
    B.append(Bi)
div = sum(sp.diff(B[i], x[i]) for i in range(n))
print('flux identity (linear part) holds:', sp.simplify(sp.expand(lhs - div)) == 0)

# scaling of the constraint map on an explicit metric and K
c = sp.Symbol('c', positive=True)
X2 = sp.symbols('y1:4')  # 3D suffices for the algebra
g = sp.Matrix([[1 + X2[0]**2, X2[1] * X2[2], 0], [X2[1] * X2[2], 2 + X2[2], X2[0]], [0, X2[0], 3]])
Kt = sp.Matrix([[X2[0], 1, X2[2]], [1, X2[1]**2, 0], [X2[2], 0, X2[0] * X2[1]]])


def christoffel(g):
    gi = g.inv()
    return [[[sum(gi[k, l] * (sp.diff(g[l, i], X2[j]) + sp.diff(g[l, j], X2[i]) - sp.diff(g[i, j], X2[l])) for l in range(3)) / 2
              for j in range(3)] for i in range(3)] for k in range(3)]


def scal(g):
    G = christoffel(g)
    gi = g.inv()
    Ric = sp.zeros(3, 3)
    for i in range(3):
        for j in range(3):
            Ric[i, j] = sum(sp.diff(G[k][i][j], X2[k]) - sp.diff(G[k][i][k], X2[j]) for k in range(3)) + \
                sum(G[k][k][l] * G[l][i][j] - G[k][j][l] * G[l][i][k] for k in range(3) for l in range(3))
    return sum(gi[i, j] * Ric[i, j] for i in range(3) for j in range(3))


def rho(K, g):
    gi = g.inv()
    trK = sum(gi[i, j] * K[i, j] for i in range(3) for j in range(3))
    KK = sum(gi[i, k] * gi[j, l] * K[i, j] * K[k, l] for i in range(3) for j in range(3) for k in range(3) for l in range(3))
    return scal(g) - KK + trK**2


def Jmap(K, g):
    gi = g.inv()
    G = christoffel(g)
    trK = sum(gi[i, j] * K[i, j] for i in range(3) for j in range(3))
    nab = lambda k, i, j: sp.diff(K[i, j], X2[k]) - sum(G[l][k][i] * K[l, j] + G[l][k][j] * K[i, l] for l in range(3))
    return [2 * (-sum(gi[j, k] * nab(k, i, j) for j in range(3) for k in range(3)) + sp.diff(trK, X2[i])) for i in range(3)]


pt = {X2[0]: sp.Rational(1, 3), X2[1]: sp.Rational(-1, 2), X2[2]: sp.Rational(2, 7)}
r1 = rho(Kt, g).subs(pt)
r2 = rho(Kt / c, g / c**2).subs(pt)
print('rho(c^-1K, c^-2 g) = c^2 rho(K,g):', sp.simplify(r2 - c**2 * r1) == 0)
J1 = [e.subs(pt) for e in Jmap(Kt, g)]
J2 = [e.subs(pt) for e in Jmap(Kt / c, g / c**2)]
print('J(c^-1K, c^-2 g) = c J(K,g):', all(sp.simplify(J2[i] - c * J1[i]) == 0 for i in range(3)))
