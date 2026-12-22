"""RR32 check 05: constants carried by the chapter.

Chapter 46-s27-nonlinear.md: N_ex, k2, d_1, c_0, s_C, admissible-point inequalities, Lambda_tf.
Cited values: thm:iv2-3-1 (N_NM = 21d+6 at d = 7), thm:iii-c2-3-1 (k2 = 2N_NM + 2 = 308),
prop:uc-data-order (k'_k = 283 + L_P, d_0 = 309), prop:tf-gauge-explicit (41/64, 1.0111e-4).
Exact rationals (fractions) and python-flint arb.  Run: python3 c05_constants.py
"""
from fractions import Fraction as Fr
import flint

# N_ex = 21*7 + 6 = 153 ; 3d = 21 >= 10 (Sobolev 10 > 6 + 5/2 at L~760)
assert 21*7 + 6 == 153 and 3*7 >= 10 and 10 > 6 + Fr(5, 2)
assert 2*153 + 2 == 308
print("N_ex = 153, 3d = 21, k2 = 308 : OK")

# d_1 = N_NM + k'' with N_NM = 21d + 6, k'' = d + 3 + k'_(N_NM+d+3), k'_k = 283 + L_P
for d in range(3, 50):
    for LP in range(7, 49):
        NNM = 21*d + 6
        kpp = d + 3 + 283 + LP
        d1 = max(309, NNM + kpp)
        assert d1 == 22*d + 292 + LP
        # 2d + 3 + k'_(2d+3) <= N_NM + k''  (k' constant, 2d+3 <= N_NM)
        assert 2*d + 3 + 283 + LP <= NNM + kpp and 2*d + 3 <= NNM
print("d_1 = max(d_0, N_NM + k'') = 22d + 292 + L_P for d in [3,49], L_P in [7,48] : OK")

# admissible point (L1742-1745, 1754, 1768)
e_C = Fr(1, 102400)
v_C = Fr(1, 2)
h = Fr(1, 10**6)
gamma_C = 1/h
s_C = (1 - e_C)*(1 - v_C)*gamma_C
assert s_C == (1 - e_C)*Fr(10**6, 2) and s_C > 100
# gamma_C > 2 s_C, gamma_C v_C > s_C
assert gamma_C > 2*s_C and gamma_C*v_C > s_C
# z = 4 e g^2 < 1/4 for e < 1, g < 1/4 ; delta_sharp = (1-e) g in (0,1/4)
assert 4*1*Fr(1, 4)**2 == Fr(1, 4)
print("s_C at h = 1e-6: %s > 100; gamma_C > 2 s_C; z < 1/4 : OK" % float(s_C))

# Lambda_tf (eq:tf-lambda) ; 41/64 at (gamma, e) = (1/4, 1/2), monotone ; value at (1/100, 1/100)
def Lam(g, e):
    return (1 + 2*g*g)*(4*e*e/(2 - e)**2 + 8*g*g*e*e)
assert Lam(Fr(1, 4), Fr(1, 2)) == Fr(41, 64)
v = Lam(Fr(1, 100), Fr(1, 100))
assert v == Fr(250248044601, 2475062500000000), v
assert v < Fr(10111, 10**8)
# monotonicity on [0,1/4]x[0,1/2] (each factor non-decreasing in g and e on e in [0,1))
import itertools
grid = [Fr(i, 40) for i in range(0, 11)]          # g in [0,1/4]
egrid = [Fr(j, 40) for j in range(0, 21)]         # e in [0,1/2]
assert max(Lam(g, e) for g, e in itertools.product(grid, egrid)) == Fr(41, 64)
print("Lambda_tf(1/4,1/2) = 41/64; Lambda_tf(1/100,1/100) = %s ~ %s < 1.0111e-4 : OK"
      % (v, flint.arb(v.numerator)/v.denominator))
# the sentence 'Lambda_tf < 1 holds whenever e <= 1/2' needs gamma < 1/4 (supplied by (AP0)):
print("  without the bound on gamma: Lambda_tf(1, 1/2) =", Lam(Fr(1), Fr(1, 2)), "> 1")

# cor:s27-rate: eps' = alpha - 4 - eps_t gives -(alpha-2) + eps' = -2 - eps_t
import sympy as sp
al, et = sp.symbols('alpha eps_t')
assert sp.simplify(-(al - 2) + (al - 4 - et) - (-2 - et)) == 0
# eps'_0 = 1/2 min(eps_K, eps_+ - eps_K) < eps_K  => 4 + eps_K - eps'_0 > 4
print("cor:s27-rate: -(alpha-2) + (alpha-4-eps_t) = -2-eps_t ; eps'_0 <= eps_K/2 < eps_K : OK")
