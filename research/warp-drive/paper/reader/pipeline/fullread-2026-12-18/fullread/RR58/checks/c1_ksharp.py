#!/usr/bin/env python3.13
"""RR58 check 1: the function k_sharp(h) of lem:tl5-hfz-rec and the comparisons that use it
(lem:tl5-hfz-rec, lem:tl5-hfz-abs, rem:tl5-hfz-what). Exact arithmetic with sympy, and
ball arithmetic with python-flint (arb) for the numerical bounds."""
import sympy as sp
from flint import arb, ctx

ctx.prec = 200
h, s = sp.symbols('h s', real=True)
ks2 = 1 + (2 + sp.sqrt(2)*h)**2/(1 - h)**2          # k_sharp(h)^2

# value at 0
assert sp.simplify(sp.sqrt(ks2.subs(h, 0)) - sp.sqrt(5)) == 0
# increasing on [0,1): (2+sqrt2 h)/(1-h) has positive derivative
d = sp.simplify(sp.diff((2 + sp.sqrt(2)*h)/(1 - h), h))
assert sp.simplify(d - (2 + sp.sqrt(2))/(1 - h)**2) == 0

def ks(x):
    x = arb(x)
    return (1 + (2 + arb(2).sqrt()*x)**2/(1 - x)**2).sqrt()

k14, k116 = ks(arb(1)/4), ks(arb(1)/16)
print('k#(1/4)  =', k14.str(10)); assert k14 < 3.3
print('k#(1/16) =', k116.str(10)); assert k116 < arb('2.45')
c_old = arb(6)/5*(arb(3).sqrt() + arb(8)/3)
print('(6/5)(sqrt3+8/3) =', c_old.str(10)); assert arb('2.45') < c_old and c_old > arb('5.27')
assert arb(5).sqrt() < arb('2.24')
assert k14 < arb(3).sqrt() + arb(8)/3

# g(s) of the proof: convex, endpoints, and g(1) >= g(0)
g = 2 - s**2 + (2*s + sp.sqrt(2)*h)**2/(1 - h)**2
assert sp.simplify(sp.diff(g, s, 2) - (-2 + 8/(1 - h)**2)) == 0     # >0 iff 4/(1-h)^2 > 1
assert sp.simplify(g.subs(s, 1) - ks2) == 0
assert sp.simplify(g.subs(s, 0) - (2 + 2*h**2/(1 - h)**2)) == 0
num = sp.expand((2 + sp.sqrt(2)*h)**2 - 2*h**2 - (1 - h)**2)
assert sp.simplify(num - (3 + (4*sp.sqrt(2) + 2)*h - h**2)) == 0
assert sp.simplify((g.subs(s, 1) - g.subs(s, 0))*(1 - h)**2 - num) == 0
# 3 + (4 sqrt2 + 2) h - h^2 > 0 on [0,1): minimum at an endpoint of the concave quadratic
assert num.subs(h, 0) > 0 and sp.N(num.subs(h, 1)) > 0

# the last claim of lem:tl5-hfz-rec for h <= 1/4 (linear inequalities: check at h = 0 and h = 1/4)
for hv in (sp.Integer(0), sp.Rational(1, 4)):
    assert sp.Rational(4, 3)*(1 - hv) >= 1 - sp.Rational(4, 3)*hv
    assert sp.Rational(8, 3)*(1 - hv) >= 2*(1 - sp.Rational(4, 3)*hv)
    assert sp.sqrt(2)*(1 - hv) - (1 - sp.Rational(4, 3)*hv) >= 0
# k#(h)(1 - 4h/3) <= sqrt3 + 8/3 on [0,1/4]: k#(h) <= k#(1/4) and 1 - 4h/3 <= 1
# the identity C + h C/(1-h) = C/(1-h)
assert sp.simplify(1 + h/(1 - h) - 1/(1 - h)) == 0

# lem:tl5-hfz-abs: 16/15 < 8/5, 2*16/15 <= (6/5)(8/3), 16/15 <= (6/5) sqrt2, (5/8)(16/15) = 2/3
r = sp.Rational(16, 15)
assert r < sp.Rational(8, 5) and 2*r <= sp.Rational(6, 5)*sp.Rational(8, 3)
assert sp.Rational(6, 5)*sp.sqrt(2) - r > 0 and sp.Rational(5, 8)*r == sp.Rational(2, 3)
# x^z <= (2/3) x <= 1/6 for x <= 1/4
assert sp.Rational(2, 3)*sp.Rational(1, 4) == sp.Rational(1, 6)
# 2 + (k + 2x)/(1 - x) = (k + 2)/(1 - x)
k, x = sp.symbols('k x')
assert sp.simplify(2*(1 - x) + k + 2*x - (k + 2)) == 0
print('c1_ksharp: all assertions passed')
