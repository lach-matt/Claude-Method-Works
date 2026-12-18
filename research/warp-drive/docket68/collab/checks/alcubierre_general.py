import sympy as sp
t, x, y, z = sp.symbols("t x y z", real=True)
F, V = sp.Function("F"), sp.Function("V")
X = [t, x, y, z]
f, v = F(t, x, y, z), V(t)
g = sp.Matrix([[-1 + v**2*f**2, -v*f, 0, 0], [-v*f, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
gi = sp.simplify(g.inv()); n = 4
Gam = [[[sum(gi[a, d]*(sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
             for d in range(n))/2 for c in range(n)] for b in range(n)] for a in range(n)]
R = sp.Matrix(4, 4, lambda b, c: sp.simplify(sum(sp.diff(Gam[a][b][c], X[a]) - sp.diff(Gam[a][b][a], X[c])
        + sum(Gam[a][a][d]*Gam[d][b][c] - Gam[a][c][d]*Gam[d][b][a] for d in range(n)) for a in range(n))))
Rs = sp.simplify(sum(gi[a, b]*R[a, b] for a in range(n) for b in range(n)))
T = (R - Rs*g/2)/(8*sp.pi)
E = [sp.Matrix([1, v*f, 0, 0]), sp.Matrix([0, 1, 0, 0]), sp.Matrix([0, 0, 1, 0]), sp.Matrix([0, 0, 0, 1])]
Tf = sp.Matrix(4, 4, lambda a, b: sp.expand(sp.simplify((E[a].T*T*E[b])[0])))
fy, fz, fyy, fzz = sp.diff(f, y), sp.diff(f, z), sp.diff(f, y, 2), sp.diff(f, z, 2)
S = fy**2 + fz**2
print("T00 res", sp.simplify(Tf[0, 0] + v**2*S/(32*sp.pi)))
print("T01 res", sp.simplify(Tf[0, 1] - v*(fyy + fzz)/(16*sp.pi)))
print("T11 res", sp.simplify(Tf[1, 1] + 3*v**2*S/(32*sp.pi)))
sec = sp.simplify((Tf[0, 0] + Tf[1, 1] + Tf[2, 2] + Tf[3, 3])/2)      # (T - g T/2)(n, n) in 4D
print("Eulerian SEC combination:", sec)
print("depends on d_t f:", sec.has(sp.Derivative(f, t)), " on dV/dt:", sec.has(sp.Derivative(v, t)))
