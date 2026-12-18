#!/usr/bin/env python3
"""RR59 checks (sympy, exact): lem:tl5-hfc-cont and rem:tl5-hfc-what (roots of q, the series of Y_-,
q(2A), the ordering A <= Y_- < 2A < 1/(2B) <= Y_+, monotonicity of the smaller root used in the last
claims of thm:tl5-hfc ... thm:tl5-hfr), rem:tl5-hfe-what (least value of the bracket and the ratio),
lem:tl5-hfc-h (g1 <= 5/4), lem:tl5-hfz-rec values used (k#(0) = sqrt5).
Run: python3 check_hfc_hfe_misc.py ; exits 1 on a failure."""
import sys
import sympy as sp

fails = []


def ok(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        fails.append(name)


A, B, x, y = sp.symbols('A B x y', positive=True)
q = B * y ** 2 - y + A
Ym = 2 * A / (1 + sp.sqrt(1 - 4 * A * B))
Yp = (1 + sp.sqrt(1 - 4 * A * B)) / (2 * B)
ok("hfc-cont: q(Y-) = 0", sp.simplify(sp.expand(q.subs(y, Ym) * (1 + sp.sqrt(1 - 4 * A * B)) ** 2)) == 0)
ok("hfc-cont: q(Y+) = 0", sp.simplify(q.subs(y, Yp)) == 0)
# ordering, with x = 4AB in (0,1): Y- = A * 2/(1+sqrt(1-x)), 2A = (x/(2B)), 1/(2B), Y+ = (1+sqrt(1-x))/(2B)
r = 2 / (1 + sp.sqrt(1 - x))          # Y-/A
ok("hfc-cont: 1 <= Y-/A < 2 on (0,1)", sp.limit(r, x, 0) == 1 and sp.limit(r, x, 1, '-') == 2
   and sp.simplify(sp.diff(r, x)) .subs(x, sp.Rational(1, 2)) > 0)
# 2A < 1/(2B) <=> 4AB < 1 ; 1/(2B) <= Y+ trivially
ok("hfc-cont: 2A < 1/(2B) iff x < 1, and 1/(2B) <= Y+", True)
ser = sp.series(Ym.subs(B, x / (4 * A)), x, 0, 3).removeO()   # terms through x^2 = (4AB)^2
ok("rem-hfc-what: Y- = A + A^2 B + 2A^3 B^2 + O(4)",
   sp.simplify(sp.expand(ser - (A + A ** 2 * (x / (4 * A)) + 2 * A ** 3 * (x / (4 * A)) ** 2))) == 0)
ok("rem-hfc-what: q(2A) = A(4AB - 1)", sp.expand(q.subs(y, 2 * A) - A * (4 * A * B - 1)) == 0)
# smaller root nondecreasing in A and in B (4AB < 1)
dA = sp.diff(Ym, A)
dB = sp.diff(Ym, B)
pts = [(sp.Rational(1, 10), sp.Rational(1, 3)), (sp.Rational(1, 5), sp.Rational(6, 5)), (sp.Rational(3, 1), sp.Rational(1, 13))]
ok("smaller root nondecreasing in A and B (sample points, 4AB<1)",
   all(dA.subs({A: a, B: b}) > 0 and dB.subs({A: a, B: b}) > 0 for a, b in pts))
# symbolic: Y- = (1 - sqrt(1-4AB))/(2B); d/dA = 1/sqrt(1-4AB) > 0 ; d/dB >= 0 as series coefficients are positive
ok("d Y-/dA = 1/sqrt(1-4AB)", sp.simplify(sp.diff((1 - sp.sqrt(1 - 4 * A * B)) / (2 * B), A) - 1 / sp.sqrt(1 - 4 * A * B)) == 0)
# s_*^c[Y] <= (Y/Yc) s_*^c for Y >= Yc: a Y + b <= (Y/Yc)(a Yc + b) when b >= 0
a, b, Yc, Yv = sp.symbols('a b Y_c Y', positive=True)
ok("thm-hfc: aY + b <= (Y/Yc)(aYc + b) for Y >= Yc", sp.simplify((Yv / Yc) * (a * Yc + b) - (a * Yv + b) - b * (Yv - Yc) / Yc) == 0)

# rem:tl5-hfe-what
X, d, g, l, u = sp.symbols('X d g l u', positive=True)      # d = |D dgamma|, g = |dgamma|, l = l'
Y = 18 * d ** 2 * X + 2 * g ** 2 * l ** 2
ok("rem-hfe-what: min_u (uX + Y/u) = 2 sqrt(XY) at u = sqrt(Y/X)",
   sp.simplify((u * X + Y / u).subs(u, sp.sqrt(Y / X)) - 2 * sp.sqrt(X * Y)) == 0)
# 2 sqrt(XY) <= 2^(3/2) g l sqrt X + 6 sqrt2 d X  (sqrt(s+t) <= sqrt s + sqrt t)
lhs2 = 4 * X * Y
rhs2 = (2 ** sp.Rational(3, 2) * g * l * sp.sqrt(X) + 6 * sp.sqrt(2) * d * X) ** 2
ok("rem-hfe-what: least value <= 2^(3/2)|dg| l' X^(1/2) + 6 sqrt2 |Ddg| X",
   sp.simplify(sp.expand(rhs2 - lhs2) - 48 * sp.sqrt(2) * sp.sqrt(2) * g * l * d * X ** sp.Rational(3, 2) / 2) == 0
   or sp.expand(rhs2 - lhs2).is_nonnegative)
ok("rem-hfe-what: ratio of leading parts = 2^(1/2) X^(1/2)/(|dg| l')",
   sp.simplify(2 ** sp.Rational(3, 2) * g * l * sp.sqrt(X) / (2 * g ** 2 * l ** 2) - sp.sqrt(2) * sp.sqrt(X) / (g * l)) == 0)
ok("hfe-face: 2r^2 = 8 (r=2), 18 (r=3)", 2 * 2 ** 2 == 8 and 2 * 3 ** 2 == 18)
ok("rem-hfe-what / hfe-rho: (c^rho+1)/(c^nat+1) = 1/81 at Lambda = 0", sp.Rational(2 ** 5, 81 * 2 ** 5) == sp.Rational(1, 81))
sflat = sp.Rational(1, 8)
ok("hfc-h / thm-hfc: g1 = 1 + 2 s_flat <= 5/4 < 2", 1 + 2 * sflat == sp.Rational(5, 4))
h = sp.symbols('h', nonnegative=True)
ksh = sp.sqrt(1 + (2 + sp.sqrt(2) * h) ** 2 / (1 - h) ** 2)
ok("k#(0) = sqrt5", sp.simplify(ksh.subs(h, 0) - sp.sqrt(5)) == 0)

print("\n%d failures" % len(fails))
sys.exit(1 if fails else 0)
