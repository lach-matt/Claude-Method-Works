#!/usr/bin/env python3
"""RR05 check c06: the ranges of z and nu' in Theorem i-b-1-3 (1), (3), (5) and Prop i-b-8-1 (b) (ch. 21).

(1) The family P_(h,z) is defined for |z| in [1/2, 2] (line 57) and secs. i-b-4 to i-b-8 work on compact
    Z in {|z| in [1/2, 2], Im z >= 0} (line 624). For z in z0 + i[0, nu], z0 = +-1, |z| <= 2 iff nu <= sqrt3,
    while Theorem (1) (line 196) and Prop 8-1 (b) (line 1790) allow every nu.
(2) Proof of (3) (line 1872): if Im sigma < nu'|sigma| then |Re sigma| >= |sigma| sqrt(1-nu'^2) and
    "Im sigma < nu'|sigma| <= 2 nu'|Re sigma|". The second inequality needs sqrt(1-nu'^2) >= 1/2, i.e.
    nu' <= sqrt3/2; for nu' in (sqrt3/2, 1) it fails, and then z = h sigma can leave both z0 + i[0, 2 nu'] and
    the family |z| <= 2. Same for "1/2 |sigma| <= h^-1" in the proof of (5) (line 1926).
Exact with sympy; counterexample in exact arithmetic.
Run: python3 c06_z_range.py
"""
import sys
import sympy as sp

fails = 0
def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails += 1

nu = sp.symbols('nu', nonnegative=True)
mod2 = 1 + nu**2                       # |z0 + i nu|^2 with z0 = +-1
check("(1) |z0 + i nu| <= 2  <=>  nu <= sqrt3", sp.solve(sp.Le(mod2, 4), nu) == sp.And(sp.Le(0, nu), sp.Le(nu, sp.sqrt(3)))
      or set(sp.solveset(sp.Le(mod2, 4), nu, sp.Interval(0, sp.oo)).boundary) == {0, sp.sqrt(3)})
check("(1) at nu = 2 (allowed by Theorem (1)): |z| = sqrt5 > 2, outside the family of line 57",
      sp.sqrt(mod2.subs(nu, 2)) == sp.sqrt(5) and sp.sqrt(5) > 2)

# (2) the inequality in the proof of (3)
nup = sp.symbols('nup', positive=True)
check("(2) sqrt(1 - nu'^2) >= 1/2  <=>  nu' <= sqrt3/2",
      sp.solveset(sp.Ge(sp.sqrt(1 - nup**2), sp.Rational(1, 2)), nup, sp.Interval.open(0, 1)) == sp.Interval.Lopen(0, sp.sqrt(3) / 2))
# worst case: Im sigma -> nu'|sigma| and |Re sigma| = |sigma| sqrt(1-nu'^2): Im z = Im sigma/|Re sigma| -> nu'/sqrt(1-nu'^2)
nuv = sp.Rational(19, 20)                 # nu' = 0.95 in (sqrt3/2, 1)
imz_sup = nuv / sp.sqrt(1 - nuv**2)
absz_sup = 1 / sp.sqrt(1 - nuv**2)
print("INFO nu' = 19/20: sup Im z =", sp.nsimplify(imz_sup), "=", sp.N(imz_sup, 6), " vs 2 nu' =", 2 * nuv,
      "; sup |z| =", sp.N(absz_sup, 6))
check("(2) for nu' = 19/20 the claimed Im z <= 2 nu' fails (sup Im z = 19/sqrt39 ~ 3.04 > 1.9)", imz_sup > 2 * nuv)
check("(2) and |z| reaches 20/sqrt39 ~ 3.20 > 2, outside the family", absz_sup > 2)
# explicit sigma: |sigma| = 100, Im sigma = 0.94*100, Re sigma = sqrt(100^2 - 94^2)
S = 100
ims = sp.Rational(94, 1)
res = sp.sqrt(S**2 - ims**2)
z = (res + sp.I * ims) / res
check("(2) explicit sigma = sqrt(1164) + 94 i: Im sigma < 0.95|sigma| but Im(h sigma) = 94/sqrt1164 ~ 2.755 > 1.9",
      ims < nuv * S and sp.im(z) > 2 * nuv)
check("(2) for nu' <= sqrt3/2: Im z < nu'/sqrt(1-nu'^2) <= 2 nu' and |z| <= 1/sqrt(1-nu'^2) <= 2",
      all(sp.Rational(t, 100) / sp.sqrt(1 - sp.Rational(t, 100)**2) <= 2 * sp.Rational(t, 100)
          and 1 / sp.sqrt(1 - sp.Rational(t, 100)**2) <= 2 for t in range(1, 87)))
# proof of (5): 1/2 |sigma| <= h^-1 = |Re sigma| needs the same
check("(2') 1/2|sigma| <= |Re sigma| for all sigma with Im sigma < nu'|sigma| iff sqrt(1-nu'^2) >= 1/2 "
      "(fails at nu' = 19/20: |Re sigma|/|sigma| can be sqrt39/20 ~ 0.312)", sp.sqrt(1 - nuv**2) < sp.Rational(1, 2))

print("DONE, failures:", fails)
sys.exit(1 if fails else 0)
