import sympy as sp
t, x, y, z, v = sp.symbols("t x y z v", real=True)
F = sp.Function("F")
X = [t, x, y, z]
f = F(x - v*t, y, z)                      # general bubble profile moving at constant v
g = sp.Matrix([[-1 + v**2*f**2, -v*f, 0, 0], [-v*f, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
gi = sp.simplify(g.inv())
n = 4
Gam = [[[sum(gi[a, d]*(sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
             for d in range(n))/2 for c in range(n)] for b in range(n)] for a in range(n)]
def Ric(b, c):
    return sp.simplify(sum(sp.diff(Gam[a][b][c], X[a]) - sp.diff(Gam[a][b][a], X[c])
                           + sum(Gam[a][a][d]*Gam[d][b][c] - Gam[a][c][d]*Gam[d][b][a] for d in range(n))
                           for a in range(n)))
R = sp.Matrix(4, 4, lambda b, c: Ric(b, c))
Rs = sp.simplify(sum(gi[a, b]*R[a, b] for a in range(n) for b in range(n)))
Gt = R - Rs*g/2
nu = sp.Matrix([1, v*f, 0, 0])            # Eulerian normal n^a = (1, -beta^i), beta^x = -v f
rho = sp.simplify((nu.T*Gt*nu)[0]/(8*sp.pi))
u = x - v*t
fy, fz = sp.diff(f, y), sp.diff(f, z)
target = -v**2*(fy**2 + fz**2)/(32*sp.pi)
print("rho - target =", sp.simplify(rho - target))
print("n.n =", sp.simplify((nu.T*g*nu)[0]))
