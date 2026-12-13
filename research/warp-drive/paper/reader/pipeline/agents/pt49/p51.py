import sympy as sp, flint
from math import gcd, isqrt
k = sp.symbols('kappa')
pi = {6: -64, 5: -255998991, 4: 192*k - 319994650002515, 3: 511997982*k - 127994763015010999375,
      2: -192*k**2 + 319992327003268*k + 895982956005094002579,
      1: -255998991*k**2 - 3218988513000625*k - 2047993994985531001634,
      0: 64*k**3 + 2322999247*k**2 + 5157998188999183*k + 1536019389993366000000}
for n in [51, 6]:
    Q = sp.Poly(sp.expand(sum(pi[j]*n**j for j in pi)), k)
    co = Q.all_coeffs()
    print(n, co)
    fp = flint.fmpz_poly([int(c) for c in reversed(co)])
    for r,m in fp.complex_roots():
        print('  root', r.str(20))
    # bracket positive real
    for r,m in fp.complex_roots():
        if r.imag.contains(0) and r.real > 0:
            nn = int(r.real.mid().floor().unique_fmpz())
            print('  bracket', nn, fp(nn) > 0, fp(nn+1) > 0)
# C at h=1e-6 sign checks
i = sp.symbols('iota')
H = sp.Rational(1,10**6); e = sp.Rational(1,102400)
C = -H**2*i**3 + H*(2*H + e - 3)*i**2 + (3*H**2 + e*H + 6*H)*i + 3*H + (5*e-2)*i + 5*e + 4
for x in [-3*10**6, -15*10**5, -10**6, -100]:
    v = C.subs(i, x)
    print('C(%d) ='%x, sp.N(v, 8))
