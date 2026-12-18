"""RR38-m1 with RR05-r2-1: the choice nu := max(nu_1, 2 nu') and the cover of the case split of the proof of
thm (3).  Exact (sympy) where a statement is an identity or an inequality in nu'; random rational samples of sigma
otherwise.  Controls: nu' = 19/20 (outside the restriction) must break the cover; nu := 2 nu' without the max must
be inadmissible in (b) when 2 nu' < nu_1."""
import random
from fractions import Fraction as F
import sympy as sp

ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok &= bool(cond)

v = sp.symbols("v", positive=True)
# 1. sup of Im z in the first case is v/sqrt(1-v^2); it is <= 2v exactly when v <= sqrt(3)/2.
ineq = sp.solve_univariate_inequality(v / sp.sqrt(1 - v**2) <= 2 * v, v, relational=False)
ineq = ineq.intersect(sp.Interval.open(0, 1))     # nu' in (0, 1), the range before the restriction
check("v/sqrt(1-v^2) <= 2v, v in (0,1)  <=>  v in (0, sqrt3/2]  (got %s)" % ineq,
      ineq == sp.Interval.Lopen(0, sp.sqrt(3) / 2))
# 2. the family |z| <= 2 at z = z0 + i nu (z0 = +-1) holds exactly for nu <= sqrt 3
n = sp.symbols("n", nonnegative=True)
fam = sp.solve_univariate_inequality(1 + n**2 <= 4, n, relational=False).intersect(sp.Interval(0, sp.oo))
check("|z0 + i nu| <= 2  <=>  nu in [0, sqrt3]  (got %s)" % fam, fam == sp.Interval(0, sp.sqrt(3)))
# 3. with v <= sqrt3/2 and nu_1 <= sqrt3: max(nu_1, 2v) lies in [nu_1, sqrt3]  (the range of patched (b))
random.seed(38)
s3 = sp.sqrt(3)
good = True
for _ in range(2000):
    vv = F(random.randint(1, 866), 1000)            # <= 0.866 < sqrt3/2
    n1 = F(random.randint(1, 1732), 1000)           # <= 1.732 < sqrt3
    nu = max(n1, 2 * vv)
    good &= (n1 <= nu) and (sp.Rational(nu.numerator, nu.denominator) <= s3)
check("max(nu_1, 2v) in [nu_1, sqrt3] on 2000 samples", good)
# 4. random sigma in the upper half plane with |sigma| >= C_0: the case split lands in (a)u(b) at nu or in (c)
good = True; n1case = n2case = 0
for _ in range(20000):
    vv = F(random.randint(1, 866), 1000)
    h1 = F(random.randint(1, 1000), 1000)           # any h_1 in (0, 1]
    C0sq = 1 / (h1 * h1 * (1 - vv * vv))            # C_0^2 = h_1^-2 (1-v^2)^-1
    re = F(random.randint(-10**6, 10**6), 1000); im = F(random.randint(0, 10**6), 1000)
    mod2 = re * re + im * im
    if mod2 < C0sq or mod2 == 0:
        continue
    n1 = F(random.randint(1, 1732), 1000); nu = max(n1, 2 * vv)
    if im * im < vv * vv * mod2:                    # Im sigma < v |sigma|  (Im sigma >= 0)
        n1case += 1
        imz = im / abs(re)                          # Im z = Im sigma / |Re sigma|, Re z = sgn Re sigma
        h2 = 1 / (re * re)                          # h^2
        good &= (0 <= imz <= nu) and (h2 < h1 * h1)  # z covered by (a) or (b) at nu, and h < h_1
    else:
        n2case += 1
        h2 = 1 / mod2
        good &= (im * im >= vv * vv * mod2) and (h2 < h1 * h1)   # |z| = 1, Im z >= v, h < h_1
check("case split covered with h < h_1 (%d first-case, %d second-case samples)" % (n1case, n2case),
      good and n1case > 1000 and n2case > 1000)
# Control A: v = 19/20, sigma = 1 + 3i is in the first case and has Im z = 3 > 2v (the cover fails)
vv = F(19, 20); re, im = F(1), F(3)
check("control: v = 19/20, sigma = 1+3i is first case", im * im < vv * vv * (re * re + im * im))
check("control: ... and Im z = 3 > 2v = 1.9 (cover fails, as it must)", im / abs(re) > 2 * vv)
check("control: ... and 2v = 1.9 > sqrt3, outside the family", sp.Rational(19, 10) > s3)
# Control B: without the max, nu = 2v < nu_1 is outside the range [nu_1, sqrt3] of (b)
vv, n1 = F(1, 100), F(1, 10)
check("control: nu = 2v = 1/50 < nu_1 = 1/10 is not admissible in (b)", not (n1 <= 2 * vv))
check("control: max(nu_1, 2v) = nu_1 is admissible", n1 <= max(n1, 2 * vv) <= 1)
# Control C: the same sampler with v in [0.90, 0.99] (outside the restriction) must find a first-case z not covered
bad = 0
for _ in range(20000):
    vv = F(random.randint(900, 990), 1000)
    re = F(random.randint(-10**6, 10**6), 1000); im = F(random.randint(0, 10**6), 1000)
    if re == 0:
        continue
    if im * im < vv * vv * (re * re + im * im) and im / abs(re) > 2 * vv:
        bad += 1
check("control: with v in [0.90, 0.99] the sampler finds %d uncovered first-case z (must be > 0)" % bad, bad > 0)
print("ALL PASS" if ok else "SOME FAIL")
