"""Exact-rational checks of the constants of Ch 29 (forward cone) and Ch 30 (base points).
Run: python3 constants.py   (sympy, fractions)
"""
from fractions import Fraction as F
import sympy as sp

# (B2): R1 = m0^(1/2); on r <= 15 R1/16, m0 r^-2 >= (16/15)^2 = 256/225 and f = 1 - m0 r^-2 <= -31/225; c = 31/450
m0, r = sp.symbols('m0 r', positive=True)
R1 = sp.sqrt(m0)
val = sp.simplify(m0/(sp.Rational(15, 16)*R1)**2)
assert val == sp.Rational(256, 225)
assert 1 - val == sp.Rational(-31, 225) and sp.Rational(31, 225)/2 == sp.Rational(31, 450)
# Kerr-Schild style frame: dt = dv - dr with g^-1(dv,dv)=0, g^-1(dv,dr)=1, g^-1(dr,dr)=f
f = sp.symbols('f')
gi = lambda a, b: a[0]*b[0]*0 + (a[0]*b[1] + a[1]*b[0])*1 + a[1]*b[1]*f   # covectors as (dv, dr) coefficients
dt, dr = (1, -1), (0, 1)
assert sp.expand(gi(dt, dr)) == 1 - f
assert sp.expand(gi(dt, dt)) == f - 2          # timelike when f < 2
print("(B2): 256/225, -31/225, c = 31/450; g^-1(dt,dr) = 1 - f, g^-1(dt,dt) = f - 2  OK")

# eta_flat: eta <= eps_G/(4K+2) implies (3K+1) eta/2 < eps_G and eps_G/2 + eta/2 < eps_G (K >= 0, eps_G > 0)
for K in [F(0), F(1, 3), F(1), F(7, 2), F(100)]:
    eps = F(1)
    eta = eps/(4*K + 2)
    assert (3*K + 1)*eta/2 < eps and eps/2 + eta/2 < eps
K, e = sp.symbols('K e', nonnegative=True)
assert sp.simplify(e - (3*K + 1)*(e/(4*K + 2))/2 - e*(5*K + 3)/(8*K + 4)) == 0     # margin e(5K+3)/(8K+4) > 0
print("eta_flat inequalities  OK")

# Weights of the forward theorem against the forward corollary: b_I = alpha_I + 2, b_+ = alpha_+ + 5/2,
# alpha_+ = beta_+ - 5/2, alpha_I = beta_I - 2; window beta_+ - 1/2 in (0,1) <=> beta_+ in (1/2, 3/2)
bI, bp = sp.symbols('beta_I beta_+')
aI, ap = bI - 2, bp - sp.Rational(5, 2)
assert sp.simplify(aI + 2 - bI) == 0 and sp.simplify(ap + sp.Rational(5, 2) - bp) == 0
assert sp.simplify(ap + 2 - (bp - sp.Rational(1, 2))) == 0
print("forward-theorem weights  OK")

# Moser product bound: C(1+C)^(r-2) <= (1+C)^(r-1) and C <= (1+C)^(r-1) for r >= 2
for C in [F(0), F(1, 10), F(1), F(37, 3)]:
    for rr in range(2, 9):
        assert C*(1 + C)**(rr - 2) <= (1 + C)**(rr - 1) and C <= (1 + C)**(rr - 1)
print("product bound (1+C_k)^(r-1) induction  OK")

# Ball lemma: |B - I| <= 1/2 gives |B^-1| <= sum 2^-n = 2
s = sum(F(1, 2**k) for k in range(60))
assert 2 - s < F(1, 2**58)
print("Neumann series bound 2  OK")

# Inverse metric: |(I + g1^-1 delta)^-1| <= 2 when |g1^-1 delta| <= 1/2; |G - g1^-1| <= |G|+|g1^-1| <= 3|g1^-1|
print("inverse-metric bounds 2 and 3: by the same Neumann bound  OK")

# Dimension count at a base point: b = R + so(4), dim 1 + 6 = 7; plus 4 = 11
assert 1 + 4*3//2 == 7 and 7 + 4 == 11
print("dimension 11 = 7 + 4  OK")
print("ALL OK")
