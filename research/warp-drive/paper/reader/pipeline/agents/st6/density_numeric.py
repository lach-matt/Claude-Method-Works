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

E = [jetify(e) for e in (Ruv, R11, R22, Rxx)]
NF = {n: sp.Symbol('N_' + n) for n in 'RPQW'}
keep = [sp.Symbol('J_%s_%s' % (n, t)) for n in 'RPQW' for t in ('v', 'vx')]
rep = {sp.Symbol('J_%s_uv' % n): NF[n] - sp.Symbol('J_b')*sp.Symbol('J_%s_vx' % n) for n in 'RPQW'}
E = [e.xreplace(rep) for e in E]
allsyms = set().union(*[e.free_symbols for e in E]) - set(NF.values()) - set(keep) - {x}
for trial in range(3):
    sub = {s_: sp.Rational(random.randint(-9, 9), random.randint(1, 5)) for s_ in allsyms}
    sub[x] = sp.Rational(random.randint(-9, 9), 13)
    En = [sp.nsimplify(sp.expand(e.subs(sub))) if False else sp.expand(e.subs(sub)) for e in En] if False else [sp.expand(e.subs(sub)) for e in E]
    sol = sp.solve(En, list(NF.values()), dict=True)[0]
    Rv = sp.Symbol('J_R_v')
    D = sub[sp.Symbol('J_R')]**2*sol[NF['R']] + 2*sub[sp.Symbol('J_R')]*(sub[sp.Symbol('J_R_u')] + sub[sp.Symbol('J_b')]*sub[sp.Symbol('J_R_x')])*Rv + sub[sp.Symbol('J_b_x')]*sub[sp.Symbol('J_R')]**2*Rv
    D = sp.expand(D)
    print('trial', trial, ': D depends on', sorted(str(s_) for s_ in D.free_symbols), ' (coefficients:',
          [sp.N(sp.diff(D, k), 20) for k in keep if k in D.free_symbols], ')', flush=True)
