#!/usr/bin/env python3
"""RR20 check 6: sec:tab-a-expansions (G_k, L_k) from eq:s14-nl, the two tail bounds, and the numbers of
lem:s14-sextic-small (beta)-(delta). Exact (sympy)."""
from sympy import symbols, Matrix, Rational as Q, expand, Poly
import os, pickle
io, kap, h, e, xi, x, s, eps0 = symbols('iota kappa h e xi x s epsilon0')

def hN(io, kap, h, e, v):
    return Matrix([
        [h*(kap - io**2 + 2*io) - 2*v*(io - 2), 2*(io - 2), 2*kap],
        [2*e*(io + 1), h*(kap + 3 - io**2 + 2*io) + 2*e*v*(io + 1) - 4*v*(io - 2), -2*kap*(h + v)],
        [-2*e, -2*(e*v + h), h*(kap - 1 - io**2 + 2*io) - 2*v*(io - 3)]])
E0 = Q(625, 64)
P = expand(hN(io, kap, h, E0*h, Q(1, 2)).det())
G = [2*xi**2 - Q(1939, 64)*xi*kap + Q(1811, 64)*kap**2 - Q(9567, 64)*xi - Q(5433, 64)*kap,
     -2*xi**3 + 5*xi**2*kap - 4*xi*kap**2 + kap**3 + Q(3349, 32)*xi**2 - Q(13061, 64)*xi*kap + Q(497, 64)*kap**2
     + Q(5433, 64)*xi - Q(2067, 64)*kap,
     Q(2677, 64)*xi**3 - Q(4601, 64)*xi**2*kap + Q(241, 64)*xi*kap**2 + Q(5737, 16)*xi**2 - Q(5625, 64)*xi*kap
     + Q(2067, 32)*xi,
     -5*xi**4 + 8*xi**3*kap - 3*xi**2*kap**2 + Q(17549, 64)*xi**3 - Q(529, 8)*xi**2*kap + Q(11329, 64)*xi**2,
     Q(1395, 32)*xi**4 - Q(241, 32)*xi**3*kap + Q(10625, 64)*xi**3,
     -4*xi**5 + 3*xi**4*kap + Q(3735, 64)*xi**4,
     Q(241, 64)*xi**5,
     -xi**6]
L = [-2*xi - Q(1619, 64)*kap - 8,
     -4*xi**2 - Q(1299, 64)*xi*kap + Q(1555, 64)*kap**2 + Q(2645, 16)*xi - Q(22583, 64)*kap + Q(3029, 4),
     -2*xi**3 + 5*xi**2*kap - 4*xi*kap**2 + kap**3 + Q(12809, 64)*xi**2 - Q(20727, 64)*xi*kap + Q(273, 32)*kap**2
     + 1779*xi - Q(6107, 32)*kap + Q(1875, 4),
     Q(1397, 64)*xi**3 - Q(3065, 64)*xi**2*kap - Q(143, 64)*xi*kap**2 + Q(89775, 64)*xi**2 - Q(14767, 64)*xi*kap
     + Q(18607, 16)*xi,
     -5*xi**4 + 8*xi**3*kap - 3*xi**2*kap**2 + Q(26149, 64)*xi**3 - Q(2263, 32)*xi**2*kap + Q(8383, 8)*xi**2,
     Q(755, 32)*xi**4 + Q(143, 32)*xi**3*kap + Q(26695, 64)*xi**3,
     -4*xi**5 + 3*xi**4*kap + Q(995, 16)*xi**4,
     -Q(143, 64)*xi**5,
     -xi**6]
lhsG = expand(P.subs(io, 2 + h*xi))
rhsG = expand(h**2*sum(h**k*G[k] for k in range(8)))
print('P(2+h xi) = h^2 sum h^k G_k :', expand(lhsG - rhsG) == 0)
lhsL = expand(P.subs(io, 3 + h*xi))
rhsL = expand(h*sum(h**k*L[k] for k in range(9)))
print('P(3+h xi) = h sum h^k L_k :', expand(lhsL - rhsL) == 0)
calQ = lambda i, X: 2*i**2 - (3*X + 10)*i + X**2 + (5 + 3*E0)*X + 12
print('Q(2+h xi,h kappa) text:', expand(calQ(2 + h*xi, h*kap) - (h*(Q(1811, 64)*kap - 2*xi) + h**2*(kap - xi)*(kap - 2*xi))) == 0)
print('Q(3+h xi,h kappa) text:', expand(calQ(3 + h*xi, h*kap) - (h*(Q(1619, 64)*kap + 2*xi) + h**2*(kap - xi)*(kap - 2*xi))) == 0)
print('G0 text form:', expand(G[0] - ((kap - xi)*(Q(1811, 64)*kap - 2*xi) - Q(9567, 64)*xi - Q(5433, 64)*kap)) == 0)
hv = Q(1, 10**6)
def tail(polys, k0):
    tot = 0
    for k, p in enumerate(polys):
        if k < k0:
            continue
        pp = Poly(p, xi, kap)
        tot += sum(abs(c)*3**m[0]*kap**m[1] for m, c in zip(pp.monoms(), pp.coeffs()))*hv**k
    return expand(tot)
tG = Poly(expand(tail(G, 1)/hv), kap)
tL = Poly(expand(tail(L, 1)/hv), kap)
print('G tail / h coefficients (kappa^3..):', [float(c) for c in tG.all_coeffs()], ' vs 1, 20, 690, 1251')
print('L tail / h coefficients (kappa^3..):', [float(c) for c in tL.all_coeffs()], ' vs 1e-6, 24.3, 414, 1290')
# beta
d = pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sextic.pkl'), 'rb'))
R1 = expand(d['R1'].subs(eps0, E0)); R2 = expand(d['R2'].subs(eps0, E0)); R3 = expand(d['R3'].subs(eps0, E0))
Ra = expand(R1.subs(io, (3*x + 10)/4 + s))
def majv(p, vars_, vals):
    pp = Poly(p, *vars_)
    tot = 0
    for m, c in zip(pp.monoms(), pp.coeffs()):
        t = abs(c)
        for vv, k in zip(vals, m):
            t *= vv**k
        tot += t
    return tot
T = Q(18, 1000)
Ma0 = majv(Ra.subs(s, 0), (x,), (T,))
N = majv(R2, (io, x), (Q(252, 100), T)) + hv*majv(R3, (io,), (Q(252, 100),))
print('beta: Mbar_a(0,0.018) =', float(Ma0), ' (s-free part <= 47.6);  + h*N =', float(Ma0 + hv*N), '< 49')
DQ = lambda X: X*X - Q(1715, 8)*X + 4
print('beta: Delta(0.018) =', float(DQ(T)), ' 1.982*0.1415/32 =', 1.982*0.1415/32)
# gamma, delta
print('gamma: L0(-2.94,k) = -1619k/64 - 2.12 :', expand(L[0].subs(xi, Q(-294, 100)) + Q(1619, 64)*kap + Q(212, 100)) == 0)
Lb = lambda k: hv*(Q(1, 10**6)*k**3 + Q(243, 10)*k**2 + 414*k + 1290)
print('gamma: |E| at 18000 =', float(Lb(18000)), ' 0.439*18000+0.0013 =', 0.439*18000 + 0.0013)
Gb = lambda k: hv*(k**3 + 20*k**2 + 690*k + 1251)
print('delta: |E| at 8 =', float(Gb(8)), ' G0(2.93,8) =', float(G[0].subs({xi: Q(293, 100), kap: 8})),
      ' G0(2.94,8) =', float(G[0].subs({xi: Q(294, 100), kap: 8})))
print('delta: G0(2.94,k) =', expand(G[0].subs(xi, Q(294, 100))))
k = 15
print('delta: diff at 15 =', 28.29*k*k - 174*k - 422.2 - (0.0181*k*k + 0.0007*k + 0.0013))
