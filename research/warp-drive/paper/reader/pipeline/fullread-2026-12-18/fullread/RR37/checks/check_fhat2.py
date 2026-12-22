#!/usr/bin/env python3
"""Ch 47 (RR37): the remainders f_2 of thm:gd-r6-4, thm:gd-r7-1 and thm:gd-r8-10, in noncommuting symbols (sympy).

P(sigma) = P0 - i sigma L1 - sigma^2 L2; X is multiplication by chi_zf; F0 = f(0), f1 the first Taylor coefficient,
fs(sigma) the column, fs0 = fs(0).  The relations used are those the text states:
  thm:gd-r6-4:  P0 u0 + c0 fs0 = F0;
  thm:gd-r7-1:  P0 u0 = F0,  P0 u1 + b1 fs0 = g1 := f1 + i L1 u0;
  thm:gd-r8-10: P0 u0 = F0.
Each check asserts that P~(sigma)(X(...), ...) minus (f - f_2) vanishes once the relations are imposed.
python3 check_fhat2.py
"""
import sympy as sp

s, c0, b1 = sp.symbols('sigma c0 b1', commutative=True)
P0, L1, L2, X, u0, u1, F0, f1, fs, fs0, fh = sp.symbols('P0 L1 L2 X u0 u1 F0 f1 fs fs0 fh', commutative=False)
I = sp.I
Ps = P0 - I * s * L1 - s**2 * L2
comm = lambda A, B: A * B - B * A
ok = True


def report(name, expr):
    global ok
    e = sp.expand(expr)
    res = e == 0
    ok &= res
    print(('PASS ' if res else 'FAIL ') + name + ('' if res else '  residual: ' + str(e)))


# thm:gd-r6-4: P~(sigma)(X u0, c0) = (f - f2, 0)
f2 = (fh - X * F0) - comm(P0, X) * u0 - (Ps - P0) * (X * u0) - c0 * (fs - X * fs0)
lhs = Ps * X * u0 + c0 * fs
# impose P0 u0 = F0 - c0 fs0 : substitute F0
report('thm:gd-r6-4', (lhs - (fh - f2)).subs(F0, P0 * u0 + c0 * fs0))

# thm:gd-r7-1: P~(sigma)(X(u0 + sigma u1), sigma b1) = (f - f2, 0)
f2 = ((fh - X * (F0 + s * f1)) - comm(P0, X) * (u0 + s * u1) + I * s * comm(L1, X) * u0 + s**2 * L2 * X * u0
      + I * s**2 * L1 * X * u1 + s**3 * L2 * X * u1 - s * b1 * (fs - X * fs0))
lhs = Ps * X * (u0 + s * u1) + s * b1 * fs
res = (lhs - (fh - f2)).subs(F0, P0 * u0).subs(f1, P0 * u1 + b1 * fs0 - I * L1 * u0)
report('thm:gd-r7-1', res)

# thm:gd-r8-10: P(sigma)(X u0) = f - f2
f2 = (fh - X * F0) - comm(P0, X) * u0 - (Ps - P0) * (X * u0)
report('thm:gd-r8-10', (Ps * X * u0 - (fh - f2)).subs(F0, P0 * u0))

print('ALL PASS' if ok else 'SOME CHECK FAILED')
