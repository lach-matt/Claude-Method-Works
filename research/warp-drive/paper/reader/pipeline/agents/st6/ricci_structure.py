"""Structure of the vacuum equations of the class in chapter 87's double-null gauge.

g = -4 e^{2W} du dv + G_x (dx - beta du)^2 + R^2 (1+x)/2 e^{2P} dphi1^2 + R^2 (1-x)/2 e^{2Q} dphi2^2,
G_x = R^2 e^{-2(P+Q)} / (4 (1-x^2)),  R,P,Q,W,beta functions of (u,v,x).

For each Ricci component, report which second derivatives d_v^2 F and d_u d_v F (F in R,P,Q,W,beta) occur,
with their coefficients.  Used for (i) the jet-matching lemma on an ingoing hypersurface {v = c} and
(ii) the delta part of Ric for a metric continuous across {v = c} with jumping first v-derivatives.
"""
import sympy as sp
import itertools, json, sys

u, v, x, p1, p2 = sp.symbols('u v x phi1 phi2', real=True)
X = [u, v, x, p1, p2]
names = ['R', 'P', 'Q', 'W', 'b']
F = {n: sp.Function(n)(u, v, x) for n in names}
R, P, Q, W, b = [F[n] for n in names]

Gx = R**2*sp.exp(-2*(P+Q))/(4*(1-x**2))
g = sp.zeros(5, 5)
g[0, 1] = g[1, 0] = -2*sp.exp(2*W)
g[2, 2] = Gx
g[0, 2] = g[2, 0] = -Gx*b
g[0, 0] = Gx*b**2
g[3, 3] = R**2*(1+x)/2*sp.exp(2*P)
g[4, 4] = R**2*(1-x)/2*sp.exp(2*Q)

ginv = sp.simplify(g.inv())

def d(e, i):
    return sp.diff(e, X[i])

Gam = [[[0]*5 for _ in range(5)] for _ in range(5)]
for a in range(5):
    for m in range(5):
        for n in range(m, 5):
            s = 0
            for c in range(5):
                if ginv[a, c] != 0:
                    s += ginv[a, c]*(d(g[c, m], n) + d(g[c, n], m) - d(g[m, n], c))
            s = sp.together(sp.expand(s/2))
            Gam[a][m][n] = Gam[a][n][m] = s

def ricci(m, n):
    s = 0
    for a in range(5):
        s += d(Gam[a][m][n], a) - d(Gam[a][m][a], n)
        for c in range(5):
            s += Gam[a][a][c]*Gam[c][m][n] - Gam[a][n][c]*Gam[c][m][a]
    return s

# second-derivative placeholders
second = {}
for n in names:
    second[('vv', n)] = sp.Derivative(F[n], v, 2)
    second[('uv', n)] = sp.Derivative(F[n], u, v)
    second[('uu', n)] = sp.Derivative(F[n], u, 2)

pairs = {'uu': (0, 0), 'uv': (0, 1), 'vv': (1, 1), 'ux': (0, 2), 'vx': (1, 2), 'xx': (2, 2), '11': (3, 3), '22': (4, 4)}
out = {}
for lab, (m, n) in pairs.items():
    Ric = sp.expand(ricci(m, n))
    entry = {}
    for (kind, fn), D in second.items():
        c = sp.simplify(Ric.coeff(D))
        if c != 0:
            entry[f'd{kind} {fn}'] = str(c)
    out[lab] = entry
    print(lab, file=sys.stderr, flush=True)

with open(sys.argv[1] if len(sys.argv) > 1 else 'ricci_structure.json', 'w') as fh:
    json.dump(out, fh, indent=1)
for lab, e in out.items():
    print('Ric_' + lab)
    for k, c in e.items():
        print('   ', k, ':', c)
