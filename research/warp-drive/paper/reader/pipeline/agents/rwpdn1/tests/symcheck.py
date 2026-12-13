#!/usr/bin/env python3
"""R-WP-DN1: are dev_n1's R'' form and regular shift form symbolically equivalent to Ric_vv = 0 and Ric_vx = 0
of ricci_sym.py's class?  Substitute g1, g2, g3, b in terms of R, P, Q, s (as dev_n1 does), W = W(v), into E1, E3."""
import pickle, os, sys
import sympy as sp
pk = sys.argv[1]
d = pickle.load(open(pk, 'rb'))
E = {k: sp.sympify(eval('sp.' + 'S(0)') ) for k in []}
from sympy import *
E1 = eval(d['E1']); E3 = eval(d['E3'])
v, x = sp.symbols('v x')
R = sp.Function('R')(v, x); m = sp.Function('m')(v, x); n = sp.Function('n')(v, x); s = sp.Function('s')(v, x)
W = sp.Function('W')(v)
P = (2*(1+x)*m - (1-x)*n)/3; Q = (2*(1-x)*n - (1+x)*m)/3
ex = {'g1': 2*sp.log(R) - 2*(P+Q) - sp.log(4*(1-x**2)), 'g2': 2*sp.log(R) + sp.log((1+x)/2) + 2*P,
      'g3': 2*sp.log(R) + sp.log((1-x)/2) + 2*Q, 'b': (1-x**2)*s, 'W': W}
def sub(e):
    rep = {}
    for sym in e.free_symbols:
        nm = str(sym)
        base, _, ders = nm.partition('_')
        if base not in ex: raise SystemExit('unknown ' + nm)
        if 'u' in ders: raise SystemExit('u-derivative in ' + nm)
        f = ex[base]
        for c in ders:
            f = sp.diff(f, {'v': v, 'x': x}[c])
        rep[sym] = f
    return e.xreplace(rep)
e1 = sp.simplify(sub(E1))
Rv = sp.diff(R, v); Pv = sp.diff(P, v); Qv = sp.diff(Q, v)
ray = sp.diff(R, v, 2) - (2*sp.diff(W, v)*Rv - (R/3)*(Pv**2 + Qv**2 + (Pv+Qv)**2))
c1 = sp.simplify(e1.coeff(sp.diff(R, v, 2)) / ray.coeff(sp.diff(R, v, 2)))
print('E1 / (R\'\' - rhs) factor:', c1)
print('E1 - factor*(R\'\'-rhs) =', sp.simplify(sp.expand(e1 - c1*ray)))
e3 = sub(E3)
mv, nv = sp.diff(m, v), sp.diff(n, v)
Rx = sp.diff(R, x)
ff = 2*sp.diff(Rv/R, x) + sp.diff(Pv+Qv, x) + (mv-nv)/2 + (Rx/R + sp.diff(P, x))*(1+x)*mv + (Rx/R + sp.diff(Q, x))*(1-x)*nv
reg = sp.diff(R**5*sp.exp(-2*W-2*(P+Q))*sp.diff(s, v), v) - 16*R**3*ff
svv = sp.diff(s, v, 2)
c3 = sp.simplify(sp.expand(e3).coeff(svv) / sp.expand(reg).coeff(svv))
print('E3 / (regular form) factor:', c3)
res = sp.simplify(sp.expand(e3 - c3*reg))
print('E3 - factor*(regular form), general R(v,x), m(v,x), n(v,x), W(v):', res)
# with the data's own x-dependence: m = h(x) mu(v), n = h(x) nu(v), h = (2/(1+x^2))^(1/2)
mu = sp.Function('mu')(v); nu = sp.Function('nu')(v); hx = sp.sqrt(2/(1+x**2))
res2 = sp.simplify(res.subs({m: hx*mu, n: hx*nu}).doit())
print('same with m = h(x)mu(v), n = h(x)nu(v):', res2)
