import sympy as sp, pickle
from math import gcd
k, i = sp.symbols('kappa iota')
pi = {6: -64, 5: -255998991, 4: 192*k - 319994650002515, 3: 511997982*k - 127994763015010999375,
      2: -192*k**2 + 319992327003268*k + 895982956005094002579,
      1: -255998991*k**2 - 3218988513000625*k - 2047993994985531001634,
      0: 64*k**3 + 2322999247*k**2 + 5157998188999183*k + 1536019389993366000000}
Ppi = sum(pi[j]*i**j for j in pi)
d = sp.Poly(sp.discriminant(sp.Poly(Ppi, i)).as_expr(), k)
co = [int(c) for c in d.all_coeffs()]
g = 0
for c in co: g = gcd(g, c)
ints, q = pickle.load(open('frakD.pkl','rb'))
prim = [c//g for c in co]
print('content', g, sp.factorint(g))
print('same as frakD:', prim == ints, [a == b for a,b in zip(prim, ints)][:3])
# check P coefficient table equals 64e18 * our P at h=1e-6
coeffs = pickle.load(open('coeffs.pkl','rb'))
hh = sp.symbols('h')
for j, c in enumerate(coeffs):
    deg = 6-j
    print(deg, sp.expand(64*10**18*c.subs(hh, sp.Rational(1,10**6)) - pi[deg]))
