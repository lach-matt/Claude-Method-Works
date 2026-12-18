#!/usr/bin/env python3
"""RR20 check 2: majorants of R1,R2,R3 and the counting lemma lem:s14-sextic-count (exact rationals)."""
from sympy import symbols, Rational as Q, Poly, expand, sqrt, diff
import pickle, os
d = pickle.load(open(os.path.join(os.path.dirname(__file__), 'sextic.pkl'), 'rb'))
io, x, h, eps0, S, T = symbols('iota x h epsilon0 S T')
E0 = Q(625, 64); hv = Q(1, 10**6)
R1 = expand(d['R1'].subs(eps0, E0)); R2 = expand(d['R2'].subs(eps0, E0)); R3 = expand(d['R3'].subs(eps0, E0))

def maj(p, vars_, newvars):
    P = Poly(p, *vars_)
    out = 0
    for m, cf in zip(P.monoms(), P.coeffs()):
        t = abs(cf)
        for vv, k in zip(newvars, m):
            t *= vv**k
        out += t
    return expand(out)

R1b = maj(R1, (io, x), (S, T)); R2b = maj(R2, (io, x), (S, T)); R3b = maj(R3, (io,), (S,))
R2pb = maj(diff(R2, io), (io, x), (S, T)); R3pb = maj(diff(R3, io), (io,), (S,))
tabR1 = (5*S**4 + 8*S**3*T + 3*S**2*T**2 + Q(5237, 64)*S**3 + Q(7673, 64)*S**2*T + Q(1009, 64)*S*T**2 + Q(4261, 16)*S**2
         + Q(11487, 64)*S*T + Q(753, 64)*T**2 + Q(6005, 64)*S + Q(1811, 64)*T + Q(9695, 32))
tabR2 = (4*S**5 + 3*S**4*T + Q(2675, 32)*S**4 + Q(1009, 32)*S**3*T + Q(15011, 64)*S**3 + Q(817, 16)*S**2*T
         + Q(2547, 32)*S**2 + Q(625, 64)*S*T + Q(14469, 64)*S + Q(817, 64)*T + Q(3317, 32))
tabR3 = S**6 + Q(1009, 64)*S**5 + Q(2515, 64)*S**4 + Q(625, 64)*S**3 + Q(2579, 64)*S**2 + Q(817, 32)*S
tabR2p = (20*S**4 + 12*S**3*T + Q(2675, 8)*S**3 + Q(3027, 32)*S**2*T + Q(45033, 64)*S**2 + Q(817, 8)*S*T
          + Q(2547, 16)*S + Q(625, 64)*T + Q(14469, 64))
tabR3p = 6*S**5 + Q(5045, 64)*S**4 + Q(2515, 16)*S**3 + Q(1875, 64)*S**2 + Q(2579, 32)*S + Q(817, 32)
for nm, a, b in [('R1b', R1b, tabR1), ('R2b', R2b, tabR2), ('R3b', R3b, tabR3), ('R2pb', R2pb, tabR2p), ('R3pb', R3pb, tabR3p)]:
    print(nm, 'equals table:', expand(a - b) == 0)
    if expand(a - b) != 0:
        print('   diff =', expand(a - b))

# count (a)
v1 = R1b.subs({S: 1000, T: 70}); v2 = R2b.subs({S: 1000, T: 70}); v3 = R3b.subs(S, 1000)
print('R1b(1000,70)=%.4e  h*R2b=%.4e  h^2*R3b=%.4e' % (v1, hv*v2, hv**2*v3))
tot = hv*(v1 + hv*v2 + hv**2*v3)
print('|hW| <=', float(tot), '< 5.7e6 :', tot < Q(57, 10)*10**6)
print('|U| lower 928*2*939^2 =', 928*2*939**2)
zeta2_70 = (8*70**2 + Q(2195, 8)*70 + 96)/16
print('|zeta|^2 at 70 =', float(zeta2_70), '<= 3657', zeta2_70 <= 3657, ' sqrt(3657)=', float(sqrt(3657)))
# count (b): h*(R1b + h R2b + h^2 R3b)(51, x) as polynomial in x
Bx = expand(hv*(R1b.subs(S, 51) + hv*R2b.subs(S, 51) + hv**2*R3b.subs(S, 51)).subs(T, x))
Px = Poly(Bx, x)
print('h*Rbar(51,x) =', [float(cf) for cf in Px.all_coeffs()], ' vs 0.00862 x^2 + 1.3823 x + 45.381')
cf = Px.all_coeffs()
print('   coefficient-wise <= :', cf[0] <= Q(862, 100000), cf[1] <= Q(13823, 10000), cf[2] <= Q(45381, 1000))
y = symbols('y')
b1 = expand((Q(862, 100000)*x**2 + Q(13823, 10000)*x + Q(45381, 1000)).subs(x, (4*y + 194)/3))
print('in y:', Poly(b1, y).all_coeffs(), ' vs 0.0156 y^2 + 3.36 y + 172')
b2 = expand((Q(862, 100000)*x**2 + Q(13823, 10000)*x + Q(45381, 1000)).subs(x, 2*y + 97))
print("in y':", Poly(b2, y).all_coeffs(), ' vs 0.0345 y^2 + 6.2 y + 261')
print('42*16 vs', float(Q(156, 10000)*16 + Q(336, 100)*4 + 172), ' 330*58^2 vs', float(Q(345, 10000)*58**2 + Q(62, 10)*58 + 261), 330*58**2)
