import sympy as sp, pickle
from math import gcd
k, i, c, w, s = sp.symbols('kappa iota c w s')
pi = {6: -64, 5: -255998991, 4: 192*k - 319994650002515, 3: 511997982*k - 127994763015010999375,
      2: -192*k**2 + 319992327003268*k + 895982956005094002579,
      1: -255998991*k**2 - 3218988513000625*k - 2047993994985531001634,
      0: 64*k**3 + 2322999247*k**2 + 5157998188999183*k + 1536019389993366000000}
Ppi = sum(pi[j]*i**j for j in pi)
Q = sp.Poly(sp.expand(Ppi.subs(i, c + w)), w)
f = [Q.coeff_monomial(w**j) for j in range(7)]
A = f[0] - f[2]*s + f[4]*s**2 - f[6]*s**3
B = f[1] - f[3]*s + f[5]*s**2
R = sp.resultant(sp.Poly(A, s), sp.Poly(B, s))
R = sp.Poly(sp.expand(R.as_expr() if hasattr(R,'as_expr') else R), c, k)
co = {m: int(v) for m, v in R.terms()}
g = 0
for v in co.values(): g = gcd(g, v)
prim = {m: v//g for m, v in co.items()}
iv, fac, const = pickle.load(open('frakS.pkl','rb'))
print('content', g, sp.factorint(g))
print('same', prim == iv, len(prim), len(iv))
if prim != iv:
    # maybe sign
    print('neg same', {m: -v for m,v in prim.items()} == iv)
pickle.dump(prim, open('frakS_pi.pkl','wb'))
