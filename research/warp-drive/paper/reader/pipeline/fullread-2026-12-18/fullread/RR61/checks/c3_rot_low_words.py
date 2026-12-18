"""RR61 check 3: lem:tl5-hfomega-rot (c), lem:tl5-hfomega-transport, lem:tl5-hfpi-words (algebra),
lem:tl5-hflambda-low.

Exact (sympy): eigenvalue formula eq:tl5-hfomega-kgp and its determinant; the middle term and the P_C sum of
hfpi-words (and of hfomega-fam (b)); the identity of hflambda-low (a); the quadratic 3u + 6/u <= 54 and its roots.
High precision (mpmath, 50 digits): 9 - sqrt(79) in (0.1118, 1/7).
Exact rationals (fractions) on a grid, and mpmath for the irrational end point: the two inequalities that
lem:tl5-hfr-low needs, kT^2 + 6 kR^2 <= 16 ks^2 and max(kT, kR)^2 <= 8 ks^2, on [upsilon_Lambda, 7] for h in [0, 1),
directly from the definitions of ks, ktr, kT, kR (not through (a)); and their failure just below upsilon_Lambda at h = 0.
Numerical (numpy, orientation): random instances of hfomega-rot (c) and of the two pairs of hfomega-transport.
"""
import sympy as sp
import numpy as np
import mpmath as mp
from fractions import Fraction as Fr

# ---- hfomega-rot (c)
b, l, kg, kgt, kp = sp.symbols('beta lambda k_g k_gt k_par', positive=True)
U = sp.Matrix([[sp.sqrt(b), 0], [sp.sqrt(b)*sp.sqrt(kgt - 1), 0], [sp.sqrt(b)*sp.sqrt(kg - kgt), sp.sqrt(l*kp)]])
# v = (1, (k'/c)^(1/2), (kg - kgt)^(1/2)) with |v|^2 = kg, kgt = 1 + k'/c
UtU = sp.simplify(U.T*U)
assert sp.simplify(UtU[0, 0] - b*kg) == 0 and sp.simplify(UtU[1, 1] - l*kp) == 0
assert sp.simplify(UtU[0, 1]**2 - b*l*kp*(kg - kgt)) == 0
assert sp.simplify(UtU.det() - b*l*kp*kgt) == 0
lam_big = (b*kg + l*kp + sp.sqrt((b*kg - l*kp)**2 + 4*b*l*(kg - kgt)*kp))/2
tr, det = UtU.trace(), UtU.det()
assert sp.simplify(sp.expand(lam_big**2 - tr*lam_big + det)) == 0
print('hfomega-rot (c) eigenvalue and determinant: OK')
rng = np.random.default_rng(7)
worst = -1e9
for _ in range(20000):
    c = 10**rng.uniform(-2, 2); k = 10**rng.uniform(-2, 2); Om = 10**rng.uniform(-1, 1)
    bh = rng.normal()*10**rng.uniform(-2, 1); ze = rng.uniform(-2, 2)
    B = 10**rng.uniform(-3, 3); L = 10**rng.uniform(-3, 3)
    kpar = 1/((c + k)*Om**2); kgam = 1 + k/c + k**2*bh**2*np.exp(2*ze)/((c + k)*Om**2); kgtl = 1 + k/c
    kgp = (B*kgam + L*kpar + np.sqrt((B*kgam - L*kpar)**2 + 4*B*L*(kgam - kgtl)*kpar))/2
    wp, wm, gr = np.abs(rng.normal(size=3))*10**rng.uniform(-2, 2, size=3)
    P1 = c*Om**2*wp**2 + k*Om**2*wm**2 + (c + k)*Om**2*gr**2
    Dg = np.sqrt(c)*Om*wp + k*Om/np.sqrt(c)*wm + k*abs(bh)*np.exp(ze)*gr   # bound of |D_{d_gamma} Psi|
    lhs = B*Dg**2 + L*gr**2
    worst = max(worst, lhs/(kgp*P1) - 1)
    assert max(B*kgam, L*kpar) <= kgp*(1 + 1e-12) and kgp <= (B*kgam + L*kpar)*(1 + 1e-12)
assert worst < 1e-12
print('hfomega-rot (c) numerical, worst ratio - 1 =', '%.2e' % worst)

# ---- hfomega-transport: the two pairs, |L| <= d + r D a
worst1 = worst2 = -1e9
for _ in range(20000):
    a, d, D = np.abs(rng.normal(size=3))*10**rng.uniform(-2, 2, size=3); r = int(rng.integers(1, 5))
    u = 10**rng.uniform(-3, 3); Lv = d + r*D*a           # worst case of |L_{d_gamma} A|
    lhs1 = u*a**2 + Lv**2/u                              # 2<A, L A>_0 <= u|A|^2 + u^-1 |LA|^2 (forms dropped)
    rhs1 = (u + 2*r**2*D**2/u)*a**2 + (2/u)*d**2
    lhs2 = 2*a*Lv; rhs2 = (u + 2*r*D)*a**2 + d**2/u
    worst1 = max(worst1, lhs1/rhs1 - 1); worst2 = max(worst2, lhs2/rhs2 - 1)
assert worst1 < 1e-12 and worst2 < 1e-12
print('hfomega-transport pairs: OK')

# ---- hfpi-words / hfomega-fam (b): middle term and P_C
xs, s1, kD, kr, D_, J_, xz = sp.symbols('x_psi s1 kD kr D J x_z', positive=True)
X = (kD*D_ + (kr - kD + 2*xs)*J_)/(1 - xs)
xPi = xs + s1*(1 - xs)
mid = (1 - s1)*xs*(2*J_ + X) + s1*X
claim = (xPi*kD*D_ + (xPi*(kr - kD) + 2*xs)*J_)/(1 - xs)
assert sp.simplify(mid - claim) == 0
assert sp.simplify(2*J_ + X - (kD*D_ + (kr - kD + 2)*J_)/(1 - xs)) == 0
assert sp.simplify((1 - s1)*(1 - xz) + (1 - s1)*xz + s1 - 1) == 0
assert sp.simplify(xPi - xs - s1*(1 - xs)) == 0
print('hfpi-words / hfomega-fam middle term and P_C sum: OK')

# ---- hflambda-low
h = sp.symbols('h', nonnegative=True)
ks2 = 1 + (2 + sp.sqrt(2)*h)**2/(1 - h)**2
ktr2 = (1 + h/sp.sqrt(2))/(1 - h)**2
assert sp.simplify(ks2 - 5*ktr2 - h*(3*h + 3/sp.sqrt(2) - 2)/(1 - h)**2) == 0
assert sp.N(3/sp.sqrt(2) - 2) > 0
u = sp.symbols('u', positive=True)
assert set(sp.solve(sp.Eq(u**2 - 18*u + 2, 0), u)) == {9 - sp.sqrt(79), 9 + sp.sqrt(79)}
assert sp.simplify(sp.expand((3*u + 6/u - 54)*u/3 - (u**2 - 18*u + 2))) == 0
mp.mp.dps = 50
uL = 9 - mp.sqrt(79)
assert mp.mpf('0.1118') < uL < mp.mpf(1)/7
print('upsilon_Lambda = 9 - sqrt(79) =', mp.nstr(uL, 20))
assert Fr(1, 36) <= Fr(1118, 10000) and Fr(38, 3) >= 7
# grid check from the definitions, exactly in Q(sqrt 2) via sympy for a few points, and floats densely
def ineqs(hv, uv):
    ks2v = ks2.subs(h, hv); ktr2v = ktr2.subs(h, hv)
    kT2 = ks2v - 3*(1 - uv)*ktr2v; kR2 = ks2v + (1/uv - 1)*ktr2v
    return sp.nsimplify(16*ks2v - kT2 - 6*kR2), sp.nsimplify(8*ks2v - max(kT2, kR2, key=lambda z: float(z)))
for hv in [sp.Integer(0), sp.Rational(1, 100), sp.Rational(1, 8), sp.Rational(1, 2), sp.Rational(9, 10)]:
    for uv in [9 - sp.sqrt(79), sp.Rational(1, 7), sp.Integer(1), sp.Integer(7)]:
        g1, g2 = ineqs(hv, uv)
        assert sp.N(g1, 30) >= -1e-25 and sp.N(g2, 30) >= -1e-25, (hv, uv, sp.N(g1), sp.N(g2))
# at h = 0 the first inequality is an equality at upsilon_Lambda and fails just below
g1, _ = ineqs(sp.Integer(0), 9 - sp.sqrt(79))
assert sp.simplify(g1) == 0
g1b, _ = ineqs(sp.Integer(0), sp.Rational(1118, 10000))
assert sp.N(g1b) < 0
hs = np.concatenate([np.linspace(0, 0.999, 400), 1 - 10.0**-np.arange(3, 9)])
us = np.concatenate([np.linspace(float(uL), 7, 400), [float(uL)]])
H, Uu = np.meshgrid(hs, us)
KS2 = 1 + (2 + np.sqrt(2)*H)**2/(1 - H)**2; KTR2 = (1 + H/np.sqrt(2))/(1 - H)**2
KT2 = KS2 - 3*(1 - Uu)*KTR2; KR2 = KS2 + (1/Uu - 1)*KTR2
assert ((KT2 + 6*KR2)/(16*KS2)).max() <= 1 + 1e-12
assert (np.maximum(KT2, KR2)/(8*KS2)).max() <= 1 + 1e-12
print('hflambda-low (a), (b) inequalities on [upsilon_Lambda, 7]: OK (equality at h = 0, upsilon_Lambda)')
print('all checks of c3 passed')
