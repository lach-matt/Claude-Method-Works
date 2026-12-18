"""Jets on N0 = {v = c} where beta = 0 (so also its u- and x-derivatives vanish on N0).
General Ricci of the class metric, then: replace beta and its tangential derivatives by 0, keep transverse ones.
(a) Ric_ux on N0: list the monomials containing a first v-derivative of R,P,Q,W (they would source a shell current).
(b) delta structure: which components contain a second v-derivative on N0.
"""
import sympy as sp, sys
u, v, x, p1, p2 = sp.symbols('u v x phi1 phi2', real=True)
X = [u, v, x, p1, p2]
names = ['R', 'P', 'Q', 'W', 'b']
F = {n: sp.Function(n)(u, v, x) for n in names}
R, P, Q, W, b = [F[n] for n in names]
Gx = R**2*sp.exp(-2*(P+Q))/(4*(1-x**2))
g = sp.zeros(5, 5)
g[0, 1] = g[1, 0] = -2*sp.exp(2*W)
g[2, 2] = Gx; g[0, 2] = g[2, 0] = -Gx*b; g[0, 0] = Gx*b**2
g[3, 3] = R**2*(1+x)/2*sp.exp(2*P); g[4, 4] = R**2*(1-x)/2*sp.exp(2*Q)
ginv = sp.simplify(g.inv())
d = lambda e, i: sp.diff(e, X[i])
Gam = [[[0]*5 for _ in range(5)] for _ in range(5)]
for a in range(5):
    for m in range(5):
        for n in range(m, 5):
            ss = sum(ginv[a, k]*(d(g[k, m], n) + d(g[k, n], m) - d(g[m, n], k)) for k in range(5) if ginv[a, k] != 0)
            Gam[a][m][n] = Gam[a][n][m] = sp.together(sp.expand(ss/2))
def ricci(m, n):
    t = 0
    for a in range(5):
        t += d(Gam[a][m][n], a) - d(Gam[a][m][a], n)
        for k in range(5):
            t += Gam[a][a][k]*Gam[k][m][n] - Gam[a][n][k]*Gam[k][m][a]
    return t
# substitution: beta and purely tangential derivatives -> 0 on N0
zero = {}
for i in range(0, 3):
    for j in range(0, 3 - i):
        if i == 0 and j == 0:
            continue
        zero[sp.Derivative(b, *([u]*i + [x]*j))] = 0
def onN0(e):
    rep = {}
    for a in e.atoms(sp.Derivative):
        if a.expr == b:
            if v in a.variables:
                rep[a] = sp.Symbol('b_' + ''.join(str(t) for t in a.variables))
            else:
                rep[a] = 0
    e = e.xreplace(rep)
    e = e.xreplace({b: 0})
    return sp.expand(e)

labs = {'uv': (0, 1), '11': (3, 3), '22': (4, 4), 'xx': (2, 2)}
eqs = {lab: onN0(sp.expand(ricci(m, n))) for lab, (m, n) in labs.items()}
U = {k: sp.Symbol('UV_' + k) for k in ['R', 'P', 'Q', 'W']}
rep = {sp.Derivative(F[k], u, v): U[k] for k in U}
lin = [eqs[l].xreplace(rep) for l in labs]
sol = sp.solve(lin, list(U.values()), dict=True)[0]
expr = sp.expand(R**2*sol[U['R']] + 2*R*sp.Derivative(R, u)*sp.Derivative(R, v))
expr = sp.simplify(expr)
terms = sp.Add.make_args(sp.expand(expr))
fv = {k: sp.Derivative(F[k], v) for k in ['R', 'P', 'Q', 'W']}
bad = [t for t in terms if any(t.has(fv[k]) for k in fv)]
print('d_u(R^2 d_vR) on N0 (vacuum, beta=0): terms with a first v-jet of R,P,Q,W:', len(bad))
for t in bad[:20]:
    print('   ', t)
print('shift jets present:', sorted({str(a) for a in expr.free_symbols if str(a).startswith('b_')}))
print('d_u(R^2 d_vR) =', sp.factor(expr))
