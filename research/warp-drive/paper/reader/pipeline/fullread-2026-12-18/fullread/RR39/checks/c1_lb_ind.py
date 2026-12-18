# Check lem:ec-lb-ind: P_2(2 + h xi) expansion, the coefficient polynomials p_j, the bounds |p_j|,
# the rest rho, and the end-point values. Exact rationals (sympy).
import sympy as sp

h, xi, e, iota, kap, v, w = sp.symbols('h xi e iota kappa v w')

# hN_l(iota) of eq:s14-nl
M = sp.Matrix([
    [h*(kap - iota**2 + 2*iota) - 2*v*(iota - 2), 2*(iota - 2), 2*kap],
    [2*e*(iota + 1), h*(kap + 3 - iota**2 + 2*iota) + 2*e*v*(iota + 1) - 4*v*(iota - 2), -2*kap*(h + v)],
    [-2*e, -2*(e*v + h), h*(kap - 1 - iota**2 + 2*iota) - 2*v*(iota - 3)],
])
P = sp.expand(M.det())
# check f_j of eq:s14-f-two at v = 1/2
Pw = sp.expand(P.subs({v: sp.Rational(1, 2), iota: 2 + w}))
f = [sp.expand(Pw.coeff(w, j)) for j in range(7)]
fs = [
    h*kap*(kap - 3)*(3*e - (1 - e)*h + (kap + 1)*h**2),
    -3*e*(kap + 5) - h*(kap + 3 + 21*e*kap - 9*e) - h**2*((4 - e)*kap**2 - (1 - 9*e)*kap + 3 - 6*e) - 6*h**3*(kap**2 - 1),
    2 + 10*e + h*(5*kap + 7 - 9*e*kap + 36*e) + h**2*(16*kap + 7 - 8*e*kap + 17*e) - h**3*(3*kap**2 - 12*kap - 11),
    -2 + 5*e - h*(7 - 29*e) + h**2*(8*kap - 9 - 2*e*kap + 17*e) + 12*h**3*kap,
    -h*(5 - 6*e) - h**2*(15 - 7*e) + h**3*(3*kap - 10),
    -h**2*(4 - e) - 6*h**3,
    -h**3,
]
print('f_j of eq:s14-f-two agree:', all(sp.expand(f[j] - fs[j]) == 0 for j in range(7)))

P2 = sp.expand(P.subs({v: sp.Rational(1, 2), kap: 8}))
Q = sp.expand(P2.subs(iota, 2 + h*xi))
pj = {j: sp.expand(Q.coeff(h, j)) for j in range(0, 12)}
pt = {
    1: -3*e*(13*xi - 40),
    2: (2 + 10*e)*xi**2 - (11 + 159*e)*xi - 40*(1 - e),
    3: (5*e - 2)*xi**3 + (47 - 36*e)*xi**2 - (251 + 2*e)*xi + 360,
    4: xi*((29*e - 7)*xi**2 + (135 - 47*e)*xi - 378),
    5: xi**2*((6*e - 5)*xi**2 + (e + 55)*xi - 85),
    6: xi**3*((7*e - 15)*xi + 96),
    7: xi**4*((e - 4)*xi + 14),
    8: -6*xi**5,
    9: -xi**6,
}
ok = True
for j in range(0, 12):
    diff = sp.expand(pj[j] - pt.get(j, 0))
    if diff != 0:
        ok = False
        print('p_%d differs:' % j, diff)
print('p_j agree with the text:', ok)

# bounds |p_j| by sum of moduli, coefficient at max modulus on e in [0,1e-5], xi = 40/13
X = sp.Rational(40, 13)
E = sp.Rational(1, 10**5)
def summod(expr):
    expr = sp.expand(expr)
    tot = 0
    for k in range(0, 8):
        c = expr.coeff(xi, k)
        if c == 0:
            continue
        cmax = max(abs(c.subs(e, 0)), abs(c.subs(e, E)))  # linear in e
        tot += cmax * X**k
    return tot
claimed = {3: 1636, 4: 2646, 5: 2856, 6: 4142, 7: 2359, 8: 1655, 9: 849}
for j in range(3, 10):
    b = summod(pt[j])
    print('p_%d: bound %s ~ %.4f, claimed < %d, ok=%s' % (j, b, float(b), claimed[j], b < claimed[j]))
H = sp.Rational(1, 10**6)
rho = sum(sp.Integer(claimed[j]) * H**(j - 2) for j in range(3, 10))
print('rho bound with claimed constants: %.6g < 0.0017: %s' % (float(rho), rho < sp.Rational(17, 10000)))
# end points
ev = sp.Rational(1, 102400)
p2_up = pt[2].subs({xi: X, e: ev})
print('p2(40/13) =', p2_up, float(p2_up), ' closed form -(9280+59920e)/169 =', float(-(9280 + 59920*ev)/169))
p2_lo = pt[2].subs({xi: sp.Rational(38, 13), e: ev})
print('p2(38/13) =', float(p2_lo), ' closed form', float(-(9306 + 57346*ev)/169), '> -55.07:', p2_lo > sp.Rational(-5507, 100))
print('1875/32 - 55.07 - 0.0017 =', float(sp.Rational(1875, 32) - sp.Rational(5507, 100) - sp.Rational(17, 10000)))
print('6e6*e =', 6*10**6*ev, float(6*10**6*ev))
# p2' on [38/13, 40/13] with e in [0,1e-5]
print("p2'(38/13) at e=1e-5:", float((4 + 20*E)*sp.Rational(38, 13) - 11 - 159*E))
# sanity: exact root of P2 at h=1e-6 near 2+ (40/13)h
import mpmath as mp
mp.mp.dps = 50
P2h = sp.lambdify(iota, P2.subs({e: ev, h: H}), 'mpmath')
r = mp.findroot(P2h, mp.mpf(2) + mp.mpf(3)*mp.mpf(10)**-6)
print('root at h=1e-6: (iota-2)/h =', (r - 2) / mp.mpf(10)**-6, ' interval (38/13, 40/13) =', 38/13, 40/13)
for hh in [mp.mpf(10)**-8, mp.mpf(10)**-10]:
    P2hh = sp.lambdify(iota, P2.subs({e: ev, h: sp.Rational(1) * sp.nsimplify(hh)}), 'mpmath')
    rr = mp.findroot(P2hh, mp.mpf(2) + mp.mpf(3)*hh)
    print('h=%s: (iota-2)/h = %s' % (mp.nstr(hh, 3), mp.nstr((rr - 2) / hh, 15)))
print('(40/13)*6.309e-9 =', 40/13*6.309e-9, '< delta50 1.941370568e-8')
