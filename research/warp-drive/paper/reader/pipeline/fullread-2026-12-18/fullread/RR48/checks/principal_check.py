#!/usr/bin/env python3
"""Check eq:loc-axis-principal: the second-derivative terms of the linearisation of
E(d_a,d_b), E(Lb,d_v), E(Lb,d_a), Lb = d_u + b^c d_c, for metrics of the form eq:loc-double-null
written in coordinates (u, v, th^1, th^2, th^3):
  g_vv = g_va = 0, g_uv = -2 Om^2, g_ab = gam_ab, g_ua = -gam_ab b^b, g_uu = gam_ab b^a b^b.
Background coefficients are frozen (constants): only second derivatives of the perturbation are kept,
which is exact for the second-derivative part.
"""
import sympy as sp
import itertools

u, v, t1, t2, t3 = sp.symbols('u v t1 t2 t3')
X = [u, v, t1, t2, t3]
Om = sp.Symbol('Omega', positive=True)
gs = sp.symbols('g11 g12 g13 g22 g23 g33')
gam = sp.Matrix([[gs[0], gs[1], gs[2]], [gs[1], gs[3], gs[4]], [gs[2], gs[4], gs[5]]])
bv = sp.Matrix(sp.symbols('b1 b2 b3'))

# background metric (frozen)
g = sp.zeros(5, 5)
g[0, 1] = g[1, 0] = -2*Om**2
for a in range(3):
    for c in range(3):
        g[2+a, 2+c] = gam[a, c]
gb = gam*bv
for a in range(3):
    g[0, 2+a] = g[2+a, 0] = -gb[a]
g[0, 0] = (bv.T*gam*bv)[0, 0]
gi = sp.zeros(5, 5)
gi[0, 1] = gi[1, 0] = -1/(2*Om**2)
gami = gam.inv()
for a in range(3):
    gi[1, 2+a] = gi[2+a, 1] = bv[a]*gi[0, 1]
    for c in range(3):
        gi[2+a, 2+c] = gami[a, c]
print('inverse check:', sp.simplify(g*gi - sp.eye(5)) == sp.zeros(5, 5))

# perturbations
dL = sp.Function('dL')(*X)                       # delta ln Omega
dG = {}
for a in range(3):
    for c in range(a, 3):
        dG[(a, c)] = dG[(c, a)] = sp.Function('dG%d%d' % (a+1, c+1))(*X)
dGm = sp.Matrix(3, 3, lambda a, c: dG[(a, c)])
db = sp.Matrix([sp.Function('db%d' % (a+1))(*X) for a in range(3)])

dg = sp.zeros(5, 5)
dg[0, 1] = dg[1, 0] = -4*Om**2*dL
for a in range(3):
    for c in range(3):
        dg[2+a, 2+c] = dGm[a, c]
dgua = -(dGm*bv + gam*db)
for a in range(3):
    dg[0, 2+a] = dg[2+a, 0] = dgua[a]
dg[0, 0] = (bv.T*dGm*bv)[0, 0] + 2*(bv.T*gam*db)[0, 0]

def dRic(m, n):
    s = 0
    for r in range(5):
        for q in range(5):
            if gi[r, q] == 0:
                continue
            s += -sp.Rational(1, 2)*gi[r, q]*(sp.diff(dg[m, n], X[r], X[q]) + sp.diff(dg[r, q], X[m], X[n])
                                              - sp.diff(dg[q, n], X[r], X[m]) - sp.diff(dg[q, m], X[r], X[n]))
    return sp.expand(s)

dR = [[dRic(m, n) for n in range(5)] for m in range(5)]

def E_ab(a, c):
    return dR[2+a][2+c]
def E_Lv():
    return sp.expand(dR[0][1] + sum(bv[c]*dR[2+c][1] for c in range(3)))
def E_La(a):
    return sp.expand(dR[0][2+a] + sum(bv[c]*dR[2+c][2+a] for c in range(3)))

def split(expr):
    """Split a linear combination of second derivatives into parts by which of u, v they contain."""
    parts = {'with_u': 0, 'with_v_once': 0, 'vv': 0, 'angular': 0}
    for term in sp.Add.make_args(sp.expand(expr)):
        ders = [d for d in term.atoms(sp.Derivative)]
        assert len(ders) == 1, term
        vs = ders[0].variables
        nu = vs.count(u)
        nv = vs.count(v)
        if nu >= 1:
            parts['with_u'] += term
        if nv == 1:
            parts['with_v_once'] += term
        if nv == 2:
            parts['vv'] += term
        if nu == 0 and nv == 0:
            parts['angular'] += term
    return parts

Lb = lambda F: sp.diff(F, u) + sum(bv[c]*sp.diff(F, X[2+c]) for c in range(3))
ang = [t1, t2, t3]
ok = True
# first list (derivative in u)
for a in range(3):
    for c in range(3):
        P = split(E_ab(a, c))
        claim_u = sp.diff(dG[(a, c)], u, v)/(2*Om**2)
        r = sp.simplify(P['with_u'] - claim_u)
        claim_v = (Lb(sp.diff(dG[(a, c)], v)) + sp.Rational(1, 2)*sum(gam[a, e]*sp.diff(db[e], X[2+c], v)
                   + gam[c, e]*sp.diff(db[e], X[2+a], v) for e in range(3)))/(2*Om**2)
        r2 = sp.simplify(P['with_v_once'] - claim_v)
        r3 = sp.simplify(P['vv'])
        print('E(d_%d,d_%d): u-list' % (a+1, c+1), r == 0, ' v-list', r2 == 0, ' vv', r3 == 0)
        ok &= (r == 0 and r2 == 0 and r3 == 0)
P = split(E_Lv())
trdG = lambda F: sum(gami[a, c]*F[(a, c)] for a in range(3) for c in range(3))
claim_u = -2*sp.diff(dL, u, v) - sp.Rational(1, 2)*sum(gami[a, c]*sp.diff(dG[(a, c)], u, v) for a in range(3) for c in range(3))
claim_v = (-2*Lb(sp.diff(dL, v)) - sp.Rational(1, 2)*sum(gami[a, c]*Lb(sp.diff(dG[(a, c)], v)) for a in range(3) for c in range(3))
           - sp.Rational(1, 2)*sum(sp.diff(db[a], X[2+a], v) for a in range(3)))
r = sp.simplify(P['with_u'] - claim_u); r2 = sp.simplify(P['with_v_once'] - claim_v); r3 = sp.simplify(P['vv'])
print('E(Lb,d_v): u-list', r == 0, ' v-list', r2 == 0, ' vv', r3 == 0)
ok &= (r == 0 and r2 == 0 and r3 == 0)
if r2 != 0:
    print('   residual v-list E(Lb,dv):', r2)
for a in range(3):
    P = split(E_La(a))
    claim_u = (-sum(gam[a, e]*sp.diff(db[e], u, v) for e in range(3))/(4*Om**2)
               + sp.Rational(1, 2)*sum(gami[e, c]*sp.diff(dG[(c, a)], u, X[2+e]) for e in range(3) for c in range(3))
               - sp.Rational(1, 2)*sum(gami[e, c]*sp.diff(dG[(e, c)], u, X[2+a]) for e in range(3) for c in range(3))
               - sp.diff(dL, u, X[2+a]))
    claim_v = -sum(gam[a, e]*Lb(sp.diff(db[e], v)) for e in range(3))/(4*Om**2)
    r = sp.simplify(P['with_u'] - claim_u); r2 = sp.simplify(P['with_v_once'] - claim_v); r3 = sp.simplify(P['vv'])
    print('E(Lb,d_%d): u-list' % (a+1), r == 0, ' v-list', r2 == 0, ' vv', r3 == 0)
    if r2 != 0:
        print('   residual v-list:', sp.factor(r2))
    if r != 0:
        print('   residual u-list:', sp.factor(r))
    ok &= (r == 0 and r2 == 0 and r3 == 0)
print('ALL OK' if ok else 'SOME CHECK FAILED')
