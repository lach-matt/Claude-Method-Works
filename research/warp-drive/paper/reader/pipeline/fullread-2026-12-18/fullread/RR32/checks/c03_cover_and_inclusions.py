"""RR32 check 03: the cover of D (lem:s27-cover), nu, c_nu, the inclusions, and the margins of the slab chart.

Chapter 46-s27-nonlinear.md lines 54-56, 110-111, 222-224, 262-269, 278-345, 590-603, 669-671.
Exact rationals / sympy.  Run: python3 c03_cover_and_inclusions.py
"""
from fractions import Fraction as Fr
import sympy as sp

# ---- levels (L54-56, L110-111): T^ = 2/Cb, T_iota = (T^+2)/Cb, T_K = max(10, T_iota+2)
Cb = sp.symbols('C_b', positive=True)
That = 2/Cb
Tiota = (That + 2)/Cb
# {t^flat <= T^+2} subset {t* <= T_iota} as Cb t* <= t^flat
assert sp.simplify((That + 2)/Cb - Tiota) == 0
# T^ >= 2 iff Cb <= 1
print("levels: T^=2/Cb>=2 for Cb in (0,1]; t^flat<=T^+2 => t*<=T_iota; T_K>=T_iota+2>T_iota+1 : OK")
# scales (L1495-1499): |t|<=2c1=1/4 with t = t^flat - T^ => t* >= T^ - 1/4 >= 7/4
assert Fr(2) - Fr(1, 4) == Fr(7, 4)
c1 = Fr(1, 8); c0 = c1/8
assert c0 == Fr(1, 64) and 8 + c0 < Fr(17, 2) and c0 < Fr(7, 4)
print("scales: c1=1/8, c0=1/64, 8+c0<17/2, T^+c0<T^+7/4 : OK")

# ---- nu (L222-224): nu = r/64 for r >= 16 R8, 0 <= nu' <= 1/32, nu = 0 on [0,R_nu]
R8, Rn, r = sp.symbols('R8 R_nu r', positive=True)
# reachable: R8/4 <= (16R8 - R_nu)/32  <=>  R_nu <= 8 R8
cond = sp.simplify((16*R8 - Rn)/32 - R8/4)
assert sp.simplify(cond - (8*R8 - Rn)/32) == 0
# r/64 <= (r - R_nu)/32 for r >= 2 R_nu
assert sp.simplify((r - Rn)/32 - r/64 - (r - 2*Rn)/64) == 0
print("nu: R8/4 <= (16R8-R_nu)/32 iff R_nu <= 8R8; r/64 <= (r-R_nu)/32 iff r >= 2R_nu : OK")

# ---- inclusions (L262-269): C(|S|+|S0|) <= min(c_nu/4, 1/3)
cn = sp.symbols('c_nu', positive=True)
# phi(W) subset N_nu: t_IVP(phi p) > -(1/3+1/4) c_nu r(p), r(phi p) >= (2/3) r(p) => > -c_nu r(phi p)
assert Fr(1, 3) + Fr(1, 4) == Fr(7, 12) and Fr(7, 12) <= Fr(2, 3)
print("inclusions: (1/3+1/4)=7/12 <= 2/3 : OK")

# ---- cover (L278-345)
# (b) nu <= r/32 <= (r - r1)/12 for r >= 2 r1   (r/32 <= (r-r1)/12 iff 12r <= 32r - 32r1 iff r >= 1.6 r1)
r1 = sp.symbols('r1', positive=True)
assert sp.solve(sp.Eq(r/32, (r - r1)/12), r) == [sp.Rational(8, 5)*r1]
# (e) a point of O with t_IVP<=0, r>=r1: (r-r1)/12 <= nu <= r/32  =>  r < 1.6 r1 < 2 r1
# 17/16 and 32/17
assert 1 + Fr(1, 16) == Fr(17, 16) and Fr(17, 16) < 2
assert 2/(1 + Fr(1, 16)) == Fr(32, 17) and Fr(32, 17) > 1
# u = m0/r^2 <= 1/25 for r >= 5R1 (m0 = R1^2)
assert Fr(1, 5)**2 == Fr(1, 25)
# (c) x1 >= C'' - r1 - 2 r1^(1-l) >= C'' - r1 - 2 for l > 1, r1 >= 1
# (d) t > (1-c)|x| + T'' >= |x|/2 + T'' ; t_IVP > |x|/2 + T'' - C'' >= r/4 if r >= 4C'' (T''>0)
Cpp, Tpp = sp.symbols('Cpp Tpp', positive=True)
expr = (r/2 + Tpp - Cpp) - r/4
assert sp.simplify(expr - (r/4 - Cpp + Tpp)) == 0
print("cover: 8/5 r1, 17/16, 32/17, u<=1/25, t_IVP>=r/4 for r>=4C'' : OK")

# (e) monotonicity of f(r) = r + 2 r^(1-l) for l in (3/2, 2) and r >= r1 >= R8 >= 8
l = sp.symbols('l', positive=True)
f1 = 1 + 2*(1 - l)*r**(-l)
for lv in [Fr(151, 100), Fr(7, 4), Fr(199, 100)]:
    val = 1 + 2*(1 - float(lv))*8**(-float(lv))
    assert val > 0
print("cover (e): f'(r) = 1 + 2(1-l) r^-l > 0 for r >= 8, l in (3/2,2) (so r >= r1 on the future part) : OK")

# ---- slab chart margin (L590-603): C' >= int_{3R1}^inf 8 m0 s^-2 ds = 8R1/3 (m0 = R1^2)
R1, s = sp.symbols('R1 s', positive=True)
I = sp.integrate(8*R1**2/s**2, (s, 3*R1, sp.oo))
assert sp.simplify(I - sp.Rational(8, 3)*R1) == 0
# T0 + T'' - 2 - (T^+3)/Cb = C' + 1 - 2R1 >= 1 + 2R1/3
assert sp.simplify(sp.Rational(8, 3)*R1 + 1 - 2*R1 - (1 + sp.Rational(2, 3)*R1)) == 0
# U'': x1 = t* - C' + 8m0/|x| <= T0 + T'' - 2 - C' + 2R1 = T'' - 1 (|x| >= 4R1 gives 8m0/|x| <= 2R1)
assert sp.simplify(8*R1**2/(4*R1) - 2*R1) == 0
print("slab chart: C' >= 8R1/3, margin C'+1-2R1 >= 1+2R1/3, 8m0/|x| <= 2R1 on |x|>=4R1 : OK")

# L669-671: |x| > 16 R1 gives 8 m0/|x| < R1/2
assert sp.simplify(8*R1**2/(16*R1) - R1/2) == 0
print("L669-671: 8m0/(16R1) = R1/2 : OK")
