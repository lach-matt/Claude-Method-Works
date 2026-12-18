#!/usr/bin/env python3
"""RR34 check 4 (sympy exact / Fraction, mpmath for logs at 40 digits): 62-interior.md.

(a) sec:interior-development: inverse of g = eta + H (dt + dr)^2 in Cartesian R^{1+4}, H = mu r^-2:
    g^-1(dt,dt) = -1-H, g^-1(dt,dr) = H, g^-1(dr,dr) = 1-H; g^-1(dt-dr,dt-dr) = -4H; g^-1(dt, dt-dr) = -1-2H.
(b) lem:interior-damping: with g^tt = -(2-f), g^tr = 1-f, g^rr = f and c = alpha(dt + b dr), the three contractions,
    their values at b = 1/4 and the signs for f < 1 (f = 1 - r^-2).
(c) rem:interior-condition: q_end >= R1/2 <=> mu <= 16 sqrt72 l5^2; numerical point mu_end = 227/192, l5 = 1/10.
(d) lem:interior-far-part: g0^-1 = eta^-1 - m L0 L0 contractions; dt~, zeta_+-, zeta = dv + 2 eps dtau; the bounds
    on |F'| <= 1/4, 0 <= m <= 1/400, 0 < eps <= 1/8; F'(4R) <= 2/399; log(21/19) < 1/9; int_1^oo t^-3/2 = 2;
    the placement arithmetic m_Omega >= q_end + 3 and v + h_P <= V'_P - 7/2.
"""
import sympy as sp
from fractions import Fraction as Fr
import mpmath as mp

# (a) Cartesian computation in R^{1+4}
t = sp.symbols('t', real=True)
x = sp.symbols('x1:5', real=True)
mu = sp.symbols('mu', positive=True)
X = (t,) + x
R = sp.sqrt(sum(xi**2 for xi in x))
H = mu / R**2
k = sp.Matrix([1] + [xi / R for xi in x])          # dt + dr
eta = sp.diag(-1, 1, 1, 1, 1)
g = eta + H * k * k.T
ginv_claim = eta - H * (eta * k) * (eta * k).T     # eta^-1 - H k# k#, k null
assert sp.simplify(g * ginv_claim - sp.eye(5)) == sp.zeros(5, 5)
dt = sp.Matrix([1, 0, 0, 0, 0])
dr = sp.Matrix([0] + [xi / R for xi in x])
G = lambda u, w: sp.simplify((u.T * ginv_claim * w)[0])
assert sp.simplify(G(dt, dt) + 1 + H) == 0
assert sp.simplify(G(dt, dr) - H) == 0
assert sp.simplify(G(dr, dr) - (1 - H)) == 0
assert sp.simplify(G(dt - dr, dt - dr) + 4 * H) == 0
assert sp.simplify(G(dt, dt - dr) + 1 + 2 * H) == 0
print("(a) Kerr-Schild Tangherlini inverse and contractions: OK")

# (b)
f, b, al, r = sp.symbols('f b alpha r', real=True)
gtt, gtr, grr = -(2 - f), 1 - f, f
cc = gtt + 2 * b * gtr + b**2 * grr
ct = gtt + b * gtr
cr = gtr + b * grr
assert sp.expand(cc - (-2 + 2 * b + f * (1 - b)**2)) == 0
assert sp.expand(ct - (-(2 - b) + f * (1 - b))) == 0
assert sp.expand(cr - (1 - f + f * b)) == 0
q = sp.Rational(1, 4)
assert sp.expand(cc.subs(b, q) - (-sp.Rational(3, 2) + sp.Rational(9, 16) * f)) == 0
assert sp.expand(ct.subs(b, q) - (-sp.Rational(7, 4) + sp.Rational(3, 4) * f)) == 0
assert sp.simplify(cr.subs(b, q).subs(f, 1 - 1 / r**2) - (sp.Rational(1, 4) + sp.Rational(3, 4) / r**2)) == 0
assert -Fr(3, 2) + Fr(9, 16) < 0 and -Fr(7, 4) + Fr(3, 4) == -1
# prop:np-10-14 constants: e = 1/102400, e^(1/2) = 1/320, r0 e^(1/2)/v = 0.625 at r0 = 100, v = 1/2 -> 99.375
e = Fr(1, 102400)
assert Fr(1, 320)**2 == e and 100 * Fr(1, 320) / Fr(1, 2) == Fr(5, 8) and 100 - Fr(5, 8) == Fr(795, 8)
print("(b) damping 1-form contractions at b = 1/4, signs, 99.375: OK")

# (c)
l5 = Fr(1, 10)
mu_end = 1 + Fr(2, 9) * Fr(105, 128)
assert mu_end == Fr(227, 192)
assert mu_end**2 == Fr(51529, 36864) and mu_end**2 < Fr(14, 10) and 256 * 72 * l5**4 == Fr(18432, 10000)
mp.mp.dps = 40
bound = 16 * mp.sqrt(72)
print("   16 sqrt72 =", mp.nstr(bound, 10), " mu_end/l5^2 =", mp.nstr(mp.mpf(227) / 192 * 100, 10),
      " margin =", mp.nstr(bound - mp.mpf(227) / 192 * 100, 6))
# equivalence: q^4 = sqrt72 mu l5^2 >= (mu/4)^2 <=> mu <= 16 sqrt72 l5^2
M, L = sp.symbols('M L', positive=True)
assert sp.simplify(sp.solve(sp.Eq(sp.sqrt(72) * M * L**2, M**2 / 16), M)[0] - 16 * sp.sqrt(72) * L**2) == 0
print("(c) interior condition at the numerical point: OK")

# (d) far part
F1, m, eps = sp.symbols('Fp m eps', real=True)
# basis (dtau, dr) on a radial plane suffices for these covectors; g0^-1: tautau=-1-m, taur=m, rr=1-m
Ginv = sp.Matrix([[-1 - m, m], [m, 1 - m]])
q2 = lambda u: sp.expand((sp.Matrix(u).T * Ginv * sp.Matrix(u))[0])
dv = [1, 1]
assert q2(dv) == 0 and sp.expand((sp.Matrix(dv).T * Ginv * sp.Matrix([1, 0]))[0]) == -1
dtt = [1, -F1]
assert sp.expand(q2(dtt) - (-1 + F1**2 - m * (1 + F1)**2)) == 0
zp = [2, 1 - 2 * F1]
zm = [-2, 1 + 2 * F1]
assert sp.expand(q2(zp) - (-3 - 4 * F1 + 4 * F1**2 - m * (1 + 2 * F1)**2)) == 0
assert sp.expand(q2(zm) - (-3 + 4 * F1 + 4 * F1**2 - m * (3 + 2 * F1)**2)) == 0
z = [1 + 2 * eps, 1]
assert sp.expand(q2(z) - (-4 * eps - 4 * eps**2 * (1 + m))) == 0
EucZ = sum(c**2 for c in z)
assert sp.expand(q2(z) + eps * EucZ - (-2 * eps - 4 * m * eps**2 + 4 * eps**3)) == 0
# maxima over the box |F'| <= 1/4, 0 <= m <= 1/400 (functions are polynomial; check vertices and critical F')
def maxbox(expr):
    cands = []
    for mv in (0, sp.Rational(1, 400)):
        e1 = expr.subs(m, mv)
        pts = [-sp.Rational(1, 4), sp.Rational(1, 4)] + [p for p in sp.solve(sp.diff(e1, F1), F1)
                                                         if abs(p) <= sp.Rational(1, 4)]
        cands += [e1.subs(F1, p) for p in pts]
    # expressions are affine in m, so the maximum over m is at an endpoint
    return max(cands)
assert maxbox(q2(dtt)) == -sp.Rational(15, 16)
assert maxbox(q2(zp)) == -sp.Rational(7, 4) and maxbox(q2(zm)) == -sp.Rational(7, 4)
for e_ in (sp.Rational(1, 8), sp.Rational(1, 1000)):
    for mv in (0, sp.Rational(1, 400)):
        assert (-2 * e_ - 4 * mv * e_**2 + 4 * e_**3) < 0
assert max((4 + (1 - 2 * s * fp)**2) for s in (1, -1) for fp in (-Fr(1, 4), Fr(1, 4))) == Fr(25, 4)
assert -Fr(7, 4) + Fr(25, 4) * Fr(7, 25) == 0 and 1 + Fr(1, 16) == Fr(17, 16)
# F'(4R) with 4R >= 20 R1: 2 mu/(r^2 - mu) <= 2/(400 - 1)
assert Fr(2, 399) <= Fr(1, 4)
assert mp.log(mp.mpf(21) / 19) < mp.mpf(1) / 9
print("   log(21/19) =", mp.nstr(mp.log(mp.mpf(21) / 19), 10))
T_ = sp.symbols('T', positive=True)
assert sp.integrate(T_**sp.Rational(-3, 2), (T_, 1, sp.oo)) == 2
# placement arithmetic, with symbols: V' >= tau_top + 2R + q + 1, tau'_end >= V' - q, tau_S <= tau_top
Vp, tauend, tauS, tautop, RR, qe, tau0 = sp.symbols('Vp tauend tauS tautop R q tau0', real=True)
mOm = Vp + 1 + tauend - 2 * tauS - 4 * RR
lower = mOm.subs(tauend, Vp - qe).subs(tauS, tautop)          # worst case of the two inequalities
assert sp.expand(lower.subs(Vp, tautop + 2 * RR + qe + 1) - (qe + 3)) == 0
v1 = 4 * RR + tauS
assert sp.expand(Vp + 1 - (v1 + tauS - tauend) - mOm) == 0
VPp = Vp + 1 + (tauend - tau0) + sp.Rational(1, 2)
assert sp.expand(VPp - sp.Rational(1, 2) - (tauS - tau0) - mOm - v1) == 0
print("(d) far-part contractions, bounds and placement arithmetic: OK")
print("ALL OK")
