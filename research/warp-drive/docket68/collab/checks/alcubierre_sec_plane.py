import sympy as sp
t, x, y, z, v = sp.symbols("t x y z v", real=True)
h = sp.Function("h")
X = [t, x, y, z]
r = sp.sqrt((x - v*t)**2 + y**2 + z**2)
f = h(r)
g = sp.Matrix([[-1 + v**2*f**2, -v*f, 0, 0], [-v*f, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
gi = sp.simplify(g.inv()); n = 4
Gam = [[[sum(gi[a, d]*(sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
             for d in range(n))/2 for c in range(n)] for b in range(n)] for a in range(n)]
R = sp.Matrix(4, 4, lambda b, c: sum(sp.diff(Gam[a][b][c], X[a]) - sp.diff(Gam[a][b][a], X[c])
        + sum(Gam[a][a][d]*Gam[d][b][c] - Gam[a][c][d]*Gam[d][b][a] for d in range(n)) for a in range(n)))
Rs = sum(gi[a, b]*R[a, b] for a in range(n) for b in range(n))
T = (R - Rs*g/2)/(8*sp.pi)
E = [sp.Matrix([1, v*f, 0, 0]), sp.Matrix([0, 1, 0, 0]), sp.Matrix([0, 0, 1, 0]), sp.Matrix([0, 0, 0, 1])]
sec = sum((E[a].T*T*E[a])[0] for a in range(4))/2
rho0 = sp.symbols("rho0", positive=True)
on_plane = sp.simplify(sec.subs(x, v*t).subs(z, 0).subs(y, rho0).doit())
H, Hp = sp.symbols("H Hp")
expect = -v**2*(sp.Subs(sp.Derivative(h(sp.Symbol('s')), sp.Symbol('s')), sp.Symbol('s'), rho0).doit()**2
                + 2*(h(rho0) - 1)*sp.Subs(sp.Derivative(h(sp.Symbol('s')), sp.Symbol('s')), sp.Symbol('s'), rho0).doit()/rho0)/(16*sp.pi)
print("on x = x_s:", on_plane)
print("residual vs -v^2[h'^2 + 2(h-1)h'/r]/(16 pi):", sp.simplify(on_plane - expect))
