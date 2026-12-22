"""Check of lem:tl5-hftheta-quasi (a),(b): the identity eq:tl5-hftheta-identity, the discriminants
of Q0 and Q1, the closed forms of m0, m1, the equality case, and (b). Exact (sympy)."""
import sympy as sp

lp, lm = sp.symbols('lp lm', positive=True)
y0, y1, y2, y3, y4 = sp.symbols('y0:5', real=True)
y = sp.Matrix([y0, y1, y2, y3, y4])
t = sp.Matrix([lp + lm, lm - lp, 0, 0, 0])
yt = y0 * t - (lp + lm) / 2 * y
# B(y)_MN = (yt_M y_N + y_M yt_N)/2
B = (yt * y.T + y * yt.T) / 2
B2 = sum(B[i, j] ** 2 for i in range(5) for j in range(5))
B2_formula = ((yt.dot(yt)) * (y.dot(y)) + (yt.dot(y)) ** 2) / 2
assert sp.simplify(B2 - B2_formula) == 0, "|B(y)|^2 formula"
P = lp * (y0 + y1) ** 2 + lm * (y0 - y1) ** 2 + (lp + lm) * (y2 ** 2 + y3 ** 2 + y4 ** 2)

# y_pm coordinates
yp, ym = sp.symbols('yp ym', real=True)
sub = {y0: (yp + ym) / sp.sqrt(2), y1: (yp - ym) / sp.sqrt(2)}
ypr2 = y2 ** 2 + y3 ** 2 + y4 ** 2
# check ytilde_pm
ytp = sp.expand(((yt[0] + yt[1]) / sp.sqrt(2)).subs(sub))
ytm = sp.expand(((yt[0] - yt[1]) / sp.sqrt(2)).subs(sub))
assert sp.simplify(ytp - ((lm - lp) / 2 * yp + lm * ym)) == 0, "yt+"
assert sp.simplify(ytm - (lp * yp - (lm - lp) / 2 * ym)) == 0, "yt-"
assert sp.simplify(sp.expand(P.subs(sub)) - (2 * lp * yp ** 2 + 2 * lm * ym ** 2 + (lp + lm) * ypr2)) == 0

lhs = sp.expand(((lp ** 2 + lm ** 2) ** 2 * P ** 2 - 8 * lp ** 2 * lm ** 2 * 2 * B2_formula).subs(sub))

def m0(x, z):
    return x ** 3 - x * z ** 2 + 2 * z ** 3

def m1(x, z):
    return x ** 5 + x ** 4 * z - 2 * x ** 3 * z ** 2 + 2 * x ** 2 * z ** 3 + x * z ** 4 + z ** 5

Q0 = lp * m0(lp, lm) * yp ** 2 + 2 * lp * lm * (lp ** 2 + lm ** 2) * yp * ym + lm * m0(lm, lp) * ym ** 2
Q1 = lp * m1(lp, lm) * yp ** 2 + 8 * lp ** 3 * lm ** 3 * yp * ym + lm * m1(lm, lp) * ym ** 2
rhs = (lp - lm) ** 2 * (lp + lm) ** 4 * ypr2 ** 2 + 4 * ypr2 * Q1 + 4 * (lp * yp - lm * ym) ** 2 * Q0
d = sp.expand(lhs - rhs)
print("identity residual:", d)
assert d == 0, "identity"

x, z = sp.symbols('x z', positive=True)
assert sp.expand(m0(x, z) - ((x + 2 * z) * (x - z) ** 2 + 2 * x * z ** 2)) == 0
assert sp.expand(m1(x, z) - (x ** 2 * z * (x - z) ** 2 + x ** 5 + x ** 2 * z ** 3 + x * z ** 4 + z ** 5)) == 0
disc0 = sp.expand(4 * lp * lm * m0(lp, lm) * m0(lm, lp) - 4 * lp ** 2 * lm ** 2 * (lp ** 2 + lm ** 2) ** 2)
assert sp.expand(disc0 - 8 * lp * lm * (lp - lm) ** 2 * (lp + lm) ** 2 * (lp ** 2 - lp * lm + lm ** 2)) == 0, "disc0"
disc1 = sp.expand(4 * lp * lm * m1(lp, lm) * m1(lm, lp) - 64 * lp ** 6 * lm ** 6)
assert sp.expand(disc1 - 4 * lp * lm * (lp - lm) ** 2 * (lp + lm) ** 4 * (lp ** 2 + lm ** 2) ** 2) == 0, "disc1"

# equality case: y'=0, lp yp = lm ym
yeq = {yp: lm, ym: lp, y2: 0, y3: 0, y4: 0}
B2e = sp.simplify(B2_formula.subs(sub).subs(yeq))
Pe = sp.simplify(P.subs(sub).subs(yeq))
th = (lp ** 2 + lm ** 2) / (2 * lp * lm)
assert sp.simplify(B2e - (th / 2) ** 2 * Pe ** 2) == 0, "equality"
assert sp.simplify(Pe) != 0
# (b): (2 sqrt2 + 1) th <= (sqrt2 + 1/2)(lp+lm)/min
for (a, b_) in [(1, 3), (2, 2), (sp.Rational(1, 7), 5), (3, sp.Rational(1, 3))]:
    thv = (a ** 2 + b_ ** 2) / (2 * a * b_)
    assert (2 * sp.sqrt(2) + 1) * thv <= (sp.sqrt(2) + sp.Rational(1, 2)) * (a + b_) / min(a, b_)
print("theta identity: all checks pass")
