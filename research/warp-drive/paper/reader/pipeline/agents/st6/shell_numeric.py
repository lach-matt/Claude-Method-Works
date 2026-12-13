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

import random
random.seed(7)
def jetify(e):
    rep = {}
    for a in e.atoms(sp.Derivative):
        rep[a] = sp.Symbol('J_' + str(a.expr.func) + '_' + ''.join(str(t) for t in a.variables))
    e = e.xreplace(rep)
    rep2 = {F[n]: sp.Symbol('J_' + n) for n in names}
    return e.xreplace(rep2)
Ruv = ricci(0, 1); Rux = ricci(0, 2); Rxx = ricci(2, 2); R11 = ricci(3, 3); R22 = ricci(4, 4)
C = jetify(Rux + b*Rxx)
syms = sorted(C.free_symbols, key=str)
first_v = [sp.Symbol('J_%s_%s' % (n, t)) for n in 'RPQW' for t in ('v', 'vx')]
bv = [s_ for s_ in syms if str(s_).startswith('J_b_') and 'v' in str(s_)[4:]]
def numeric_coeff(expr, var, trials=4):
    co = sp.diff(expr, var)
    vals = []
    for _ in range(trials):
        sub = {s_: sp.Rational(random.randint(-9, 9), random.randint(1, 5)) for s_ in expr.free_symbols if s_ not in (x,)}
        for s_ in bv:
            sub[s_] = 0
        sub[x] = sp.Rational(random.randint(-9, 9), 13)
        vals.append(sp.N(co.subs(sub)))
    return vals
print('(1) current law, Ric_ux + b Ric_xx: coefficients of first v-jets of R,P,Q,W at random points (b-v-jets set to 0)')
for var in first_v:
    if var in C.free_symbols:
        print('   ', var, numeric_coeff(C, var))
    else:
        print('   ', var, 'absent')
