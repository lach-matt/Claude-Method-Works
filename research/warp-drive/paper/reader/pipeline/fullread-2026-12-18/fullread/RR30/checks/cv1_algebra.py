#!/usr/bin/env python3
"""sympy: sigma*c_v1 and -i*sigma*c_v1 for c_v1 = -i sgn(sigma)|sigma|^(a0-2)/(2-a0) (lem:iii-i11-2-3),
checked separately on sigma > 0 and sigma < 0.  sigma*c_v1 is -i|sigma|^(a0-1)/(2-a0): the scalar of the
level-1 piece is sigma*c_v1, a multiple of |sigma|^(a0-1), while c_v1 itself is sgn(sigma)|sigma|^(a0-2)."""
import sympy as sp
s = sp.symbols('s', positive=True)   # |sigma|
a0 = sp.symbols('alpha0', positive=True)
ok = True
for sign in (1, -1):
    sigma = sign * s
    c_v1 = -sp.I * sign * s**(a0 - 2) / (2 - a0)
    lhs1 = sp.simplify(sigma * c_v1 - (-sp.I * s**(a0 - 1) / (2 - a0)))
    lhs2 = sp.simplify(-sp.I * sigma * c_v1 - (-s**(a0 - 1) / (2 - a0)))
    print(f"sign {sign:+d}: sigma*c_v1 + i|s|^(a0-1)/(2-a0) = {lhs1};  -i*sigma*c_v1 + |s|^(a0-1)/(2-a0) = {lhs2}")
    ok &= lhs1 == 0 and lhs2 == 0
print("OK" if ok else "FAIL")
raise SystemExit(0 if ok else 1)
