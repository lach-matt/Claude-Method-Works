#!/usr/bin/env python3
"""RR05 check c03: elementary inequalities used in ch. 21.

(1) Composition (sec. i-b-2): |y| + |eta| <= 2<y><eta> - 1, and log<x+y> <= log<x> + log(1+|y|).
(2) eq. i-b-8-absorb (line 1833): for M >= max(1, -s, -min r, 1 - min b), w_(-M1)/w_o <= h on h <= 1, with
    w_o = <zeta>^s <x>^r h^(-b).
(3) Remark i-b-comparison (b): -2 p1 + 4 beta_G gamma0 > 0 on Gamma <=> gamma0 > sup p1/(2 beta_G).
Exact/symbolic with sympy, plus an mpmath grid as a sanity check.
Run: python3 c03_inequalities.py
"""
import sys
import sympy as sp
import mpmath as mp

fails = 0
def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails += 1

u, v = sp.symbols('u v', nonnegative=True)
# (1a) proof: sqrt(1+u^2) >= (1+u)/sqrt2, so 2<y><eta> >= (1+u)(1+v) = 1 + u + v + uv >= 1 + u + v.
check("2(1+u^2) - (1+u)^2 = (u-1)^2 >= 0", sp.factor(2 * (1 + u**2) - (1 + u)**2) == (u - 1)**2)
check("(1+u)(1+v) - 1 - u - v = uv >= 0", sp.expand((1 + u) * (1 + v) - 1 - u - v) == u * v)
mp.mp.dps = 30
worst = min(2 * mp.sqrt(1 + U**2) * mp.sqrt(1 + V**2) - 1 - U - V
            for U in mp.linspace(0, 20, 201) for V in mp.linspace(0, 20, 201))
check(f"grid: min of 2<y><eta> - 1 - |y| - |eta| = {mp.nstr(worst, 6)} >= 0", worst >= 0)
# (1b) <x+y>^2 <= <x>^2 (1+|y|)^2 using |x+y| <= |x| + |y|:
X, Y = sp.symbols('X Y', nonnegative=True)
diff = sp.expand((1 + X**2) * (1 + Y)**2 - 1 - (X + Y)**2)
check("<x>^2(1+|y|)^2 - 1 - (|x|+|y|)^2 = 2|y|(|x|^2 - |x| + 1) + |x|^2|y|^2",
      sp.expand(diff - (2 * Y * (X**2 - X + 1) + X**2 * Y**2)) == 0)
check("|x|^2 - |x| + 1 > 0 (discriminant -3)", sp.discriminant(X**2 - X + 1, X) == -3)

# (2) ratio of weights: w_(-M1)/w_o = <zeta>^(-M-s) <x>^(-M-r) h^(M+b)
s, r, b, M, h = sp.symbols('s r b M h', real=True)
ok = True
for sv in (-3, 0, 2.5):
    for rv in (-4, -1, 1):
        for bv in (-2, 0, 1):
            Mv = max(1, -sv, -rv, 1 - bv)
            for zeta in (1, 3.0, 50.0):
                for xx in (1, 7.0, 1e3):
                    for hv in (1e-6, 0.01, 0.5, 1.0):
                        ratio = zeta**(-Mv - sv) * xx**(-Mv - rv) * hv**(Mv + bv)
                        ok &= ratio <= hv * (1 + 1e-12)
check("w_(-M1)/w_o <= h for M >= max(1, -s, -min r, 1 - min b) (grid over constant orders)", ok)
# the three exponents are non-positive / >= 1 exactly when M >= -s, M >= -r, M >= 1 - b:
ok2 = all((-max(1, -sv, -rv, 1 - bv) - sv <= 0) and (-max(1, -sv, -rv, 1 - bv) - rv <= 0)
          and (max(1, -sv, -rv, 1 - bv) + bv >= 1)
          for sv in (-3, 0, 2.5) for rv in (-4, -1, 1) for bv in (-2, 0, 1))
check("exponents: -M-s <= 0, -M-r <= 0, M+b >= 1 under the stated M", ok2)

# (3) Remark (b): positivity on Gamma of -2 p1 + 4 beta gamma0 with beta > 0
p1, beta, gam = sp.symbols('p1 beta gamma0', real=True)
expr = -2 * p1 + 4 * beta * gam
check("-2 p1 + 4 beta gamma0 = 4 beta (gamma0 - p1/(2 beta))", sp.simplify(expr - 4 * beta * (gam - p1 / (2 * beta))) == 0)

print("DONE, failures:", fails)
sys.exit(1 if fails else 0)
