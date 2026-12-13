"""Jets on an ingoing hypersurface N0 = {v = c} with shift beta = 0 on N0 (chapter 87's N0).
Each metric function is a Taylor polynomial in s = v - c with coefficients functions of (u, x):
F = F0 + s F1 + s^2 F2/2 (F in R,P,Q,W),  beta = s B1 + s^2 B2/2.
Evaluate Ric components at s = 0 and report their dependence on the first jets F1, B1.
(a) Ric_ux: is it free of R1,P1,Q1,W1 (homogeneous linear in B1 for fixed J0)?  -> no shell current generated.
(b) Ric_uv, Ric_11, Ric_22, Ric_xx: transport equations for the first jets along u.
(c) delta parts: which components contain F2, B2 (second transverse jets) at s = 0.
"""
import sympy as sp, sys
u, s, x, p1, p2 = sp.symbols('u s x phi1 phi2', real=True)
X = [u, s, x, p1, p2]
def T(name):
    f0, f1, f2 = [sp.Function(name + str(k))(u, x) for k in range(3)]
    return f0 + s*f1 + s**2*f2/2, (f0, f1, f2)
R, (R0, R1, R2) = T('R'); P, (P0, P1, P2) = T('P'); Q, (Q0, Q1, Q2) = T('Q'); W, (W0, W1, W2) = T('W')
B1 = sp.Function('B1')(u, x); B2 = sp.Function('B2')(u, x)
b = s*B1 + s**2*B2/2
Gx = R**2*sp.exp(-2*(P+Q))/(4*(1-x**2))
g = sp.zeros(5, 5)
g[0, 1] = g[1, 0] = -2*sp.exp(2*W)
g[2, 2] = Gx; g[0, 2] = g[2, 0] = -Gx*b; g[0, 0] = Gx*b**2
g[3, 3] = R**2*(1+x)/2*sp.exp(2*P); g[4, 4] = R**2*(1-x)/2*sp.exp(2*Q)
ginv = g.inv()
d = lambda e, i: sp.diff(e, X[i])
Gam = [[[0]*5 for _ in range(5)] for _ in range(5)]
for a in range(5):
    for m in range(5):
        for n in range(m, 5):
            ss = sum(ginv[a, k]*(d(g[k, m], n) + d(g[k, n], m) - d(g[m, n], k)) for k in range(5) if ginv[a, k] != 0)
            Gam[a][m][n] = Gam[a][n][m] = ss/2
def ricci(m, n):
    t = 0
    for a in range(5):
        t += d(Gam[a][m][n], a) - d(Gam[a][m][a], n)
        for k in range(5):
            t += Gam[a][a][k]*Gam[k][m][n] - Gam[a][n][k]*Gam[k][m][a]
    return t
J1 = [R1, P1, Q1, W1, B1]
J2 = [R2, P2, Q2, W2, B2]
def deps(e, fs):
    out = []
    for a in e.atoms(sp.Function, sp.Derivative):
        for f in fs:
            if a == f or (isinstance(a, sp.Derivative) and a.expr == f):
                out.append(str(a))
    return sorted(set(out))
res = {}
for lab, (m, n) in {'ux': (0, 2), 'vx': (1, 2), 'uv': (0, 1), 'vv': (1, 1), '11': (3, 3), '22': (4, 4), 'xx': (2, 2), 'uu': (0, 0)}.items():
    e = sp.simplify(sp.expand(ricci(m, n)).subs(s, 0))
    res[lab] = e
    print('Ric_%s : J1-dependence %s ; J2-dependence %s' % (lab, deps(e, J1), deps(e, J2)), flush=True)
e = sp.expand(res['ux'])
print('\n(a) Ric_ux at s=0, terms with R1,P1,Q1,W1 or their derivatives:')
bad = [t for t in e.as_ordered_terms() if any(str(f) in str(t) for f in ['R1', 'P1', 'Q1', 'W1'])]
print('   ', bad if bad else 'none')
print('    full Ric_ux at s=0 =', sp.simplify(e))
with open('jets_on_N0.txt', 'w') as fh:
    for lab, ex in res.items():
        fh.write('Ric_%s = %s\n\n' % (lab, ex))
