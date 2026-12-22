#!/usr/bin/env python3
"""RR46 check 4 (finding RR46-m1): the term k(alpha)(theta - pi/4) of eq:vlasov-witness is not
differentiable on the axes of R^4, so no smooth invariant function can agree with eq:vlasov-witness
on {r >= 2} x [-0.65, 0.65] (82-vlasov.md 1706-1707), which contains axis points of Omega, nor is
u an eikonal on the neighbourhood ({r > 2} x (-0.65, 0.65)) cap (Omega x S^1) (1753-1754).

On R^4, rho1 = |(x1, x2)|, rho2 = |(x3, x4)|, r cos(theta) = rho1, r sin(theta) = rho2, so
theta = atan2(rho2, rho1).  At an axis-2 point (x1, 0, 0, 0), x1 >= 2, the one-sided derivatives of
theta along x3 are +1/x1 and -1/x1.  The other terms of u (t, the r-integral) are smooth for r > 1.
Also: Omega (tau0 = 0, tau_end = 3, a = 4/5, V = 5) has slices a <= r <= b(tau) = 9 - 2 tau >= 3, so
{r >= 2} meets both axes in every slice; and the tubes of S stay in |theta - pi/4| <= 0.5775, so the
restricted sets of the repair, |theta - pi/4| <= 0.6 (closed) and < 0.6 (open), contain them and lie
at theta >= pi/4 - 0.6 > 0.18 from the axes.
Tools: sympy (exact one-sided limits).  Run: python3 c4_witness_axis.py
"""
import sys
import sympy as sp

fails = []


def ok(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        fails.append(name)


x1, h = sp.symbols('x1 h', positive=True)
theta = lambda X1, X2, X3, X4: sp.atan2(sp.sqrt(X3**2 + X4**2), sp.sqrt(X1**2 + X2**2))
plus = sp.limit((theta(x1, 0, h, 0) - theta(x1, 0, 0, 0))/h, h, 0, '+')
minus = sp.limit((theta(x1, 0, -h, 0) - theta(x1, 0, 0, 0))/(-h), h, 0, '+')
print("   one-sided d theta/d x3 at (x1,0,0,0):", plus, minus)
ok("theta is not differentiable at axis-2 points (one-sided derivatives +1/x1, -1/x1)",
   sp.simplify(plus - 1/x1) == 0 and sp.simplify(minus + 1/x1) == 0)
k = 3*sp.sin(sp.Rational(1, 2))
ok("so k(alpha)(theta - pi/4) is not C^1 there whenever k(alpha) = 3 sin(alpha) != 0", k != 0)
tau = sp.symbols('tau')
b = 5 + 1 - tau + (3 - tau)
ok("slices of Omega reach r = b(tau) >= 3 > 2, so {r >= 2} contains axis points", sp.simplify(b.subs(tau, 3)) == 3)
ok("tubes: |theta - pi/4| <= 0.18 + 0.3975 = 0.5775 < 0.6", sp.Rational(5775, 10000) < sp.Rational(6, 10))
ok("restricted set stays off the axes: pi/4 - 0.6 > 0.18", sp.pi/4 - sp.Rational(6, 10) > sp.Rational(18, 100))

print("\nfailures:", fails if fails else "none")
sys.exit(1 if fails else 0)
