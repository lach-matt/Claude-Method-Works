import sympy as sp, mpmath as mp
from fractions import Fraction as Fr
mp.mp.dps = 80
def coeffs(kap):
    K = kap
    return [ -64, -255998991, 192*K - 319994650002515, 511997982*K - 127994763015010999375,
      -192*K**2 + 319992327003268*K + 895982956005094002579,
      -255998991*K**2 - 3218988513000625*K - 2047993994985531001634,
      64*K**3 + 2322999247*K**2 + 5157998188999183*K + 1536019389993366000000]
def ev(cs, x):
    s = 0
    for c in cs: s = s*x + c
    return s
l = 390; K = l*(l+2)
cs = coeffs(K)
print("kappa", K, "coeffs", cs)
r1 = Fr('2.152870531513212732616'); r2 = r1 + Fr(1, 10**21)
v1 = ev(cs, r1); v2 = ev(cs, r2)
print("64e18 P(r1) =", float(v1), " 64e18 P(r2) =", float(v2))
# note: the report states P values +0.0347 and -0.2226 -- check whether those refer to 64e18*P or P
roots = mp.polyroots([mp.mpf(c) for c in cs], maxsteps=500, extraprec=400)
for r in roots: print(mp.nstr(r, 40))
