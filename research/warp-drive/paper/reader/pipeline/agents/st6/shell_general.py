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

fv = {k: sp.Derivative(F[k], v) for k in ['R', 'P', 'Q', 'W']}
fvx = {k: sp.Derivative(F[k], v, x) for k in ['R', 'P', 'Q', 'W']}
def bjet(t):
    return any(isinstance(a, sp.Derivative) and a.expr == b and v in a.variables for a in t.atoms(sp.Derivative))
def jet_terms(e):
    return [t for t in sp.Add.make_args(e) if any(t.has(fv[k]) or t.has(fvx[k]) for k in fv) and not bjet(t)]
Ruu = sp.expand(ricci(0, 0)); Ruv = sp.expand(ricci(0, 1)); Rux = sp.expand(ricci(0, 2)); Rxx = sp.expand(ricci(2, 2))
R11 = sp.expand(ricci(3, 3)); R22 = sp.expand(ricci(4, 4)); Rvx = sp.expand(ricci(1, 2))
# (1) current: Ric(n, d_x) with n = d_u + b d_x the ingoing generator direction
C = sp.expand(Rux + b*Rxx)
print('(1) Ric_ux + b Ric_xx: terms with first v-jets of R,P,Q,W and no v-jet of b:', len(jet_terms(C)), flush=True)
for t in jet_terms(C)[:12]:
    print('     ', t)
# (2) density: solve evolution equations for n(d_v F) := d_u d_v F + b d_x d_v F
U = {k: sp.Symbol('N_' + k) for k in fv}
rep = {sp.Derivative(F[k], u, v): U[k] - b*fvx[k] for k in fv}
ev = [sp.expand(e.xreplace(rep)) for e in (Ruv, R11, R22, Rxx)]
sol = sp.solve(ev, list(U.values()), dict=True)[0]
D = sp.expand(R**2*sol[U['R']] + 2*R*(sp.Derivative(R, u) + b*sp.Derivative(R, x))*fv['R'] + sp.Derivative(b, x)*R**2*fv['R'])
D = sp.expand(sp.simplify(D))
jt = jet_terms(D)
print('(2) n(R^2 R_v) + (d_x b) R^2 R_v: terms with first v-jets of R,P,Q,W and no v-jet of b:', len(jt), flush=True)
for t in jt[:12]:
    print('     ', t)
