#!/usr/bin/env python3
"""R2-C own checks (sympy, exact). Each check prints ok/FAIL; ALL OK at the end, exit 1 on failure.

1. RR07-M1 (slit domain), sharpness and independence of the referee's trace bound: for the H^1(R) norm
   int |u|^2 + |u'|^2, the reproducing kernel at 0 is K(x) = e^{-|x|}/2 (checked: K - K'' = delta, i.e. K is even,
   K - K'' = 0 off 0 and the jump of K' at 0 is -1), so dist^2(u, {w : w(0) = 0}) = |u(0)|^2 / K(0) = 2|u(0)|^2,
   attained by u(0) K / K(0) = e^{-|x|}, whose H^1 norm squared is 2. So the distance of e^{-x^2} from
   C_c^inf(R minus {0}) in H^1 is exactly sqrt(2) > 0 (the referee's bound >= 2 for the square is sharp).
   A wrong constant (e.g. K(0) = 1) would make the last two checks fail.
2. RR06-m1 (test class), a one-dimensional model of the cokernel step: L = -d^2/dx^2 + 1 on X = [0, oo),
   v = H(x) e^{-x} (in H^{1/2-} subset H^{1-s} for s > 1/2, supported in X). Then <L phi, v> = phi'(0) + phi(0)
   for phi in C_c^inf(R): zero for phi supported in (0, oo), nonzero for phi = e^{-x^2} restricted to X.
   So annihilating L C_c^inf(interior) does not give L* v = 0 as a supported distribution; the test class
   C_c^inf(R)|_X does.
3. RR07-n2 with other admissible defining functions: rho_tf = sqrt(rho^2 + s^2), rho_zf = s/rho_tf; the product is s,
   and rho_zf/(rhat/(1+rhat)) is bounded above and below on rhat in (0, oo) (ratio of equivalent functions), while
   rho_zf/rho_tf divided by the ztf weight is unbounded as s -> 0: the repaired reason is choice-independent.
"""
import sys
import sympy as sp

fails = []


def ok(name, cond):
    print(('ok   ' if cond else 'FAIL ') + name)
    if not cond:
        fails.append(name)


x = sp.symbols('x', real=True)
xp = sp.symbols('xp', positive=True)
# 1.
K = sp.exp(-xp) / 2                       # K on x > 0, extended evenly
ok('K - K\'\' = 0 for x > 0', sp.simplify(K - sp.diff(K, xp, 2)) == 0)
ok('jump of K\' at 0 is -1 (2 K\'(0+) = -1)', sp.simplify(2 * sp.diff(K, xp).subs(xp, 0)) == -1)
K0 = K.subs(xp, 0)
ok('K(0) = 1/2', K0 == sp.Rational(1, 2))
w = sp.exp(-xp)                            # u(0) K / K(0) with u(0) = 1, even
H1w = 2 * sp.integrate(w**2 + sp.diff(w, xp)**2, (xp, 0, sp.oo))
ok('||e^{-|x|}||_H1^2 = 2 = |u(0)|^2/K(0)', sp.simplify(H1w - 2) == 0 and sp.simplify(1 / K0 - 2) == 0)
u = sp.exp(-x**2)
r = u - sp.exp(-sp.Abs(x))                 # the projection of u onto {w(0) = 0}: vanishes at 0
ok('u - e^{-|x|} vanishes at 0', sp.simplify(r.subs(x, 0)) == 0)
# 2.
phi = sp.Function('phi')
t = sp.symbols('t', real=True)
expr = sp.integrate((-sp.diff(sp.exp(-t**2), t, 2) + sp.exp(-t**2)) * sp.exp(-t), (t, 0, sp.oo))
val = sp.simplify(expr)
ok('<L phi, v> = phi\'(0) + phi(0) = 1 for phi = e^{-x^2}', sp.simplify(val - 1) == 0)
a, b = sp.symbols('a b', positive=True)
bump = sp.exp(-1 / ((t - 1) * (3 - t)))    # a bump supported in [1, 3] inside (0, oo)
# <L bump, v> = int_1^3 (-bump'' + bump) e^{-t} dt = boundary terms at 1, 3, which vanish: check by integration by parts
ibp = sp.simplify(-sp.diff(bump, t, 2) * sp.exp(-t) + bump * sp.exp(-t)
                  - sp.diff(-sp.diff(bump, t) * sp.exp(-t) - bump * sp.exp(-t), t))
ok('L* v = 0 in the interior: (-phi\'\' + phi) e^{-t} is an exact derivative', ibp == 0)
# 3.
rho, s, rh = sp.symbols('rho s rhat', positive=True)
rtf = sp.sqrt(rho**2 + s**2)
rzf = s / rtf
ok('rho_tf rho_zf = s (alternative choice)', sp.simplify(rtf * rzf - s) == 0)
q = sp.simplify((rzf / (rh / (1 + rh))).subs(rho, s / rh))
ok('rho_zf / (rhat/(1+rhat)) bounded above and below on (0, oo)',
   sp.limit(q, rh, 0, '+') == 1 and sp.limit(q, rh, sp.oo) == 1)
q2 = sp.simplify(((rzf / rtf) / (rh / (1 + rh))).subs(rho, s / rh))
ok('(rho_zf/rho_tf)/(ztf weight) unbounded as s -> 0 at rhat = 1', sp.limit(q2.subs(rh, 1), s, 0, '+') == sp.oo)
print('ALL OK' if not fails else 'FAILURES: ' + ', '.join(fails))
sys.exit(1 if fails else 0)
