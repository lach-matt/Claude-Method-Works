"""Alcubierre metric, full Eulerian-frame stress tensor, checked against ChatGPT's CW-009 list (issue #7,
comment 7847494077).  Profile F(x - v t, y, z) (the moving bubble, v constant); replace with F(x, y, z) for the
static profile, for which every listed component reproduces exactly.  python3 alcubierre_frame.py"""
import sympy as sp
t, x, y, z, v = sp.symbols("t x y z v", real=True)
F = sp.Function("F")
X = [t, x, y, z]
f = F(x - v*t, y, z)
g = sp.Matrix([[-1 + v**2*f**2, -v*f, 0, 0], [-v*f, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
gi = sp.simplify(g.inv())
n = 4
Gam = [[[sum(gi[a, d]*(sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
             for d in range(n))/2 for c in range(n)] for b in range(n)] for a in range(n)]
R = sp.Matrix(4, 4, lambda b, c: sp.simplify(sum(sp.diff(Gam[a][b][c], X[a]) - sp.diff(Gam[a][b][a], X[c])
        + sum(Gam[a][a][d]*Gam[d][b][c] - Gam[a][c][d]*Gam[d][b][a] for d in range(n)) for a in range(n))))
Rs = sp.simplify(sum(gi[a, b]*R[a, b] for a in range(n) for b in range(n)))
T = (R - Rs*g/2)/(8*sp.pi)
E = [sp.Matrix([1, v*f, 0, 0]), sp.Matrix([0, 1, 0, 0]), sp.Matrix([0, 0, 1, 0]), sp.Matrix([0, 0, 0, 1])]
ortho = [[sp.simplify((E[a].T*g*E[b])[0]) for b in range(4)] for a in range(4)]
print("frame metric:", ortho)
Tf = sp.Matrix(4, 4, lambda a, b: sp.simplify((E[a].T*T*E[b])[0]))
fx, fy, fz = sp.diff(f, x), sp.diff(f, y), sp.diff(f, z)
fxx, fyy, fzz, fxy, fxz = sp.diff(f, x, 2), sp.diff(f, y, 2), sp.diff(f, z, 2), sp.diff(f, x, y), sp.diff(f, x, z)
S = fy**2 + fz**2
pi = sp.pi
claim = {(0,0): -v**2*S/(32*pi), (0,1): v*(fyy+fzz)/(16*pi), (0,2): -v*fxy/(16*pi), (0,3): -v*fxz/(16*pi),
         (1,1): -3*v**2*S/(32*pi), (1,2): v**2*(2*fx*fy + f*fxy)/(16*pi), (1,3): v**2*(2*fx*fz + f*fxz)/(16*pi),
         (2,2): -v**2*(fz**2 - fy**2 + 4*(fx**2 + f*fxx))/(32*pi), (2,3): v**2*fy*fz/(16*pi),
         (3,3): v**2*(fz**2 - fy**2 - 4*(fx**2 + f*fxx))/(32*pi)}
for k, c in claim.items():
    print(k, "residual", sp.simplify(Tf[k] - c))
kp, km = sp.Matrix([1, 1, 0, 0]), sp.Matrix([1, -1, 0, 0])
eta = sp.diag(-1, 1, 1, 1)
for name, k in (("k+", kp), ("k-", km)):
    print(name, "null:", (k.T*eta*k)[0], " T(k,k) =", sp.simplify((k.T*Tf*k)[0]))
print("sum:", sp.simplify((kp.T*Tf*kp)[0] + (km.T*Tf*km)[0]))
