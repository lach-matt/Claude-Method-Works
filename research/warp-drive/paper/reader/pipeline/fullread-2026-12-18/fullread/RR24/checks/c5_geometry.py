"""RR24 check 5: support geometry (eq:iii-h-1-2, lem:iii-h-2-2, lem:iii-h1-6-2) and the kernel range of lem:iii-h1-6-1.

(1) chi_K: for |x| >= 1, chi_K = chi_c(|x|/t) for all t > 0; supp f in {1<=t<=2, |x|<=t/2} u {t>=2, t/4<=|x|<=t/2};
    on supp f with r <= 2, t <= max(2, 4r) <= 8; on supp f with r >= 1, 2r <= t <= 4r. Exact rational grid.
(2) lem:iii-h1-6-2, general s: with nu0 <= min(1/16, r0/8): (r0/2 - nu0)/(1 + nu0) > r0/3 for every r0 > 0 (two cases,
    proved symbolically), and t_* >= -(3/4)(1+nu0)<x> - nu0 <x> >= -(3/4 + 2 nu0)(1 + r), t >= (1/4 - 2 nu0)(1 + r) > r/8.
(3) lem:iii-h1-6-1: kernel range of a composition of n operators each of range nu1<x> (at its own output point) is at
    most ((1 + nu1)^n - 1)<x>; the largest composition among A, Q0, R1, Q, R, Q' has n = 4d' - 1 factors.
    Compare with the printed 4d'(1 + nu1) nu1: true for nu1 small (depending on d'), not for every nu1.
"""
import sympy as sp
from fractions import Fraction as Fr
import itertools

# (1) exact rational grid
def chi_c_zone(y):          # 'one' for y <= 1/4, 'zero' for y >= 1/2, 'mid' otherwise
    return 'one' if y <= Fr(1, 4) else ('zero' if y >= Fr(1, 2) else 'mid')

def chi_p_zone(t):
    return 'zero' if t <= 1 else ('one' if t >= 2 else 'mid')

grid_t = [Fr(i, 16) for i in range(1, 16 * 40)]
grid_r = [Fr(i, 16) for i in range(1, 16 * 12)]
for t in grid_t:
    for r in grid_r:
        # chi_K = chi_+(t) chi_c(r/t); derivative possibly nonzero where either factor is 'mid' (and the other not zero)
        zp, zc = chi_p_zone(t), chi_c_zone(r / t)
        nonconst = (zp == 'mid' and zc != 'zero') or (zc == 'mid' and zp != 'zero')
        if r >= 1:
            # chi_K = chi_c(r/t): both vanish for t <= 2r
            if t <= 2 * r:
                assert zc == 'zero'
            else:
                assert zp == 'one' or zc == 'zero'
        if nonconst:   # a point where f may be nonzero
            in_set = (1 <= t <= 2 and r <= t / 2) or (t >= 2 and t / 4 <= r <= t / 2)
            assert in_set, (t, r)
            if r <= 2:
                assert t <= max(2, 4 * r) <= 8
            if r >= 1:
                assert 2 * r <= t <= 4 * r
print("(1) support claims of eq:iii-h-1-2 and lem:iii-h-2-2 on an exact rational grid   [OK]")

# (2) symbolic two-case proof
r0, nu = sp.symbols('r0 nu', positive=True)
f = (r0 / 2 - nu) / (1 + nu)
assert sp.simplify(sp.diff(f, nu)) .subs({r0: 1, nu: sp.Rational(1, 20)}) < 0   # decreasing in nu
# case r0 <= 1/2: nu = r0/8 is the minimum, f = 3 r0/(8 + r0) > r0/3 iff r0 < 1
case1 = sp.simplify(f.subs(nu, r0 / 8) - r0 / 3)
sol1 = sp.solve_univariate_inequality(case1 > 0, r0, relational=False)
assert sp.Interval.Lopen(0, sp.Rational(1, 2)).is_subset(sol1)
# case r0 > 1/2: nu = 1/16, f = (8 r0 - 1)/17 > r0/3 iff r0 > 3/7
case2 = sp.simplify(f.subs(nu, sp.Rational(1, 16)) - r0 / 3)
sol2 = sp.solve_univariate_inequality(case2 > 0, r0, relational=False)
assert sp.Interval.open(sp.Rational(1, 2), sp.oo).is_subset(sol2)
print("(2) r >= (r0/2 - nu0)/(1 + nu0) > r0/3 for nu0 <= min(1/16, r0/8), all r0 > 0   [OK]")
n0 = sp.symbols('n0', nonnegative=True)
assert sp.simplify(sp.Rational(3, 4) * (1 + n0) + n0 - (sp.Rational(3, 4) + sp.Rational(7, 4) * n0)) == 0
# t >= (1 + r) - (3/4 + 2 nu0)(1 + r) = (1/4 - 2 nu0)(1 + r) >= (1 + r)/8 > r/8 for nu0 <= 1/16
assert sp.Rational(1, 4) - 2 * sp.Rational(1, 16) == sp.Rational(1, 8)
print("    t_* >= -(3/4 + 7 nu0/4)<x> >= -(3/4 + 2 nu0)(1 + r); t >= (1 + r)/8 > r/8   [OK]")

# (3) kernel range
def count_factors():
    # Op-factors: A, Q0 each 1; R1 = I - Q0 A: 2 (identity has range 0); Q = sum_{j<d'} R1^j Q0;
    # R = R1^d'; Q' = Q + R Q. Max chain length (number of Op factors composed).
    res = {}
    for dp in range(1, 6):
        lenQ = 2 * (dp - 1) + 1
        lenR = 2 * dp
        lenQp = lenR + lenQ
        res[dp] = (lenQ, lenR, lenQp)
        assert lenQp == 4 * dp - 1
    return res

print("    max chain lengths (Q, R, Q') by d':", count_factors())
for dp, nu1 in [(1, Fr(1, 10)), (2, Fr(1, 10)), (2, Fr(1, 100)), (3, Fr(1, 20))]:
    n = 4 * dp - 1
    true_bound = (1 + nu1)**n - 1
    printed = 4 * dp * (1 + nu1) * nu1
    print(f"(3) d' = {dp}, nu1 = {nu1}: ((1+nu1)^n - 1) = {float(true_bound):.6f}, printed 4d'(1+nu1)nu1 ="
          f" {float(printed):.6f} -> printed bound {'covers' if printed >= true_bound else 'does NOT cover'} it")
# for nu1 small the printed bound holds: (1+nu)^n - 1 = n nu + O(nu^2) with n = 4d'-1 < 4d'
nu1s = sp.symbols('nu1', positive=True)
for dp in range(1, 6):
    n = 4 * dp - 1
    expr = sp.expand(4 * dp * (1 + nu1s) * nu1s - ((1 + nu1s)**n - 1))
    assert sp.limit(expr / nu1s, nu1s, 0) == 1
print("    for nu1 -> 0 the printed bound holds (leading terms 4d' nu1 against (4d'-1) nu1)   [OK]")
print("ALL OK")
