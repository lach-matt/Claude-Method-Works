import sympy as sp, pickle, flint
from math import gcd, isqrt
i, k, h = sp.symbols('iota kappa h')
coeffs = pickle.load(open('coeffs.pkl','rb'))
H = sp.Rational(1, 10**6)
cs = [sp.expand(c.subs(h, H)) for c in coeffs]
P = sum(c*i**(6-j) for j,c in enumerate(cs))
Dk = sp.Poly(sp.discriminant(sp.Poly(P, i)).as_expr(), k)
co = Dk.all_coeffs()
den = sp.ilcm(*[sp.Rational(c).q for c in co])
ints = [int(sp.Rational(c)*den) for c in co]
g = 0
for a in ints: g = gcd(g, a)
ints = [a//g for a in ints]
q = sp.Rational(g, den)   # disc = q * frakD
print('q =', q, float(q))
print('signs', [ (a>0)-(a<0) for a in ints])
fp = flint.fmpz_poly(list(reversed(ints)))
for r,m in fp.complex_roots():
    rr = r.real
    n = int(rr.mid().floor().unique_fmpz())
    v0, v1 = fp(n), fp(n+1)
    print(rr.str(20), n, (v0>0)-(v0<0), (v1>0)-(v1<0), str(v0)[:12], len(str(abs(v0))), str(v1)[:12])
pickle.dump((ints, q), open('frakD.pkl','wb'))
# C discriminant at h = 1e-6
e = sp.Rational(1,102400)
C = -H**2*i**3 + H*(2*H + e - 3)*i**2 + (3*H**2 + e*H + 6*H)*i + 3*H
# note: C from eq:s14-c0 at v=1/2: check
v = sp.Rational(1,2)
Cfull = -H**2*i**3 + H*(2*H + 2*e*v - 6*v)*i**2 + (3*H**2 + 2*e*H*v + 12*H*v + 4*e*(1+v**2) - 8*v**2)*i + 6*H*v + 4*e*(1+v**2) + 16*v**2
dC = sp.discriminant(sp.Poly(Cfull, i))
print('disc C sign', sp.sign(dC), sp.N(dC, 10))
