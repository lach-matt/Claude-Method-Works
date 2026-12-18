import sympy as sp, pickle, flint
k = sp.symbols('kappa')
D = pickle.load(open('D_point.pkl','rb'))
cs = D.all_coeffs()
den = sp.ilcm(*[sp.fraction(sp.Rational(c))[1] for c in cs])
ints = [int(sp.Rational(c)*den) for c in cs]
g = 0
from math import gcd
for a in ints: g = gcd(g, a)
ints = [a//g for a in ints]
fp = flint.fmpz_poly(list(reversed(ints)))
print('deg', fp.degree())
print('factor', [(f.degree(), m) for f,m in fp.factor()[1]])
flint.ctx.prec = 300
for r, m in fp.complex_roots():
    print(r.real.str(20), r.imag.str(5), m)
pickle.dump(ints, open('D_point_ints.pkl','wb'))
