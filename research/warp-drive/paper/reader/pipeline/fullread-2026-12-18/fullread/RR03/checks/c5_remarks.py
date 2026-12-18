# RR03 check c5: exact checks of rem:bondi-after-shell and rem:bondi-solver (10-bondi.md lines 811-834).
# sympy only. Run: python3 c5_remarks.py   (exit 0 iff every check passes)
import sys
import sympy as sp

v, lam, th = sp.symbols('v lambda theta', real=True)
env = sp.Function('env')(v)
c, s = sp.cos(th), sp.sin(th)
ok = True

def chk(name, expr):
    global ok
    z = sp.simplify(sp.expand(sp.expand_trig(expr)))
    good = (z == 0)
    ok &= good
    print(('OK  ' if good else 'FAIL'), name, '' if good else z)

# sec:flux definitions
a_s = lam * env * sp.sin(v / lam)
a_c = lam * env * sp.cos(v / lam)
D_s = sp.diff(a_s, v)
D_c = sp.diff(a_c, v)
e1 = sp.diff(env, v)
e2 = sp.diff(env, v, 2)

O1 = sp.Rational(1, 2) * (env**2 - lam**2 * e1**2) * sp.cos(2 * v / lam) + lam * env * e1 * sp.sin(2 * v / lam)

# decomposition of cos^4 D_c^2 + sin^4 D_s^2
lhs = c**4 * D_c**2 + s**4 * D_s**2
rhs = sp.Rational(1, 2) * (c**4 + s**4) * (env**2 + lam**2 * e1**2) + (s**4 - c**4) * O1
chk('rem:bondi-after-shell decomposition of c^4 D_c^2 + s^4 D_s^2', lhs - rhs)

# O_1 as a v-derivative plus lambda^2 remainder
F = (lam / 4) * env**2 * sp.sin(2 * v / lam) - (lam**2 / 4) * env * e1 * sp.cos(2 * v / lam)
O1_claim = sp.diff(F, v) + (lam**2 / 4) * (env * e2 - e1**2) * sp.cos(2 * v / lam)
chk('rem:bondi-after-shell O_1 = d/dv[...] + (lam^2/4)(env env\'\' - env\'^2) cos(2v/lam)', O1 - O1_claim)

# D_c D_s identity used for the cross term (lem:flux-density (b), quoted in the remark)
DcDs = sp.Rational(1, 2) * (lam**2 * e1**2 - env**2) * sp.sin(2 * v / lam) + lam * env * e1 * sp.cos(2 * v / lam)
chk('D_c D_s identity', D_c * D_s - DcDs)

# rem:bondi-solver: profile p(v) = sin^4(pi (v - 1/2)/3) on [1/2, 7/2]
x = sp.symbols('x', real=True)
p = sp.sin(sp.pi * (x - sp.Rational(1, 2)) / 3)**4
for k in range(4):
    for x0 in (sp.Rational(1, 2), sp.Rational(7, 2)):
        val = sp.simplify(sp.diff(p, x, k).subs(x, x0))
        good = (val == 0)
        ok &= good
        print(('OK  ' if good else 'FAIL'), f'p^({k})({x0}) = 0', '' if good else val)
for x0 in (sp.Rational(1, 2), sp.Rational(7, 2)):
    j4 = sp.simplify(sp.diff(p, x, 4).subs(x, x0))
    good = sp.simplify(sp.Abs(j4) - 8 * sp.pi**4 / 27) == 0
    ok &= good
    print(('OK  ' if good else 'FAIL'), f'|jump of p^(4)| at {x0} = 8 pi^4/27', j4)

I = sp.integrate(sp.diff(p, x)**2, (x, sp.Rational(1, 2), sp.Rational(7, 2)))
chk('int p\'^2 = 5 pi^2/24', I - 5 * sp.pi**2 / 24)
xi = sp.symbols('xi', real=True)
I6 = sp.integrate(sp.sin(xi)**6 * sp.cos(xi)**2, (xi, 0, sp.pi))
chk('int_0^pi sin^6 cos^2 = 5pi/16 - 35pi/128', I6 - (5 * sp.pi / 16 - 35 * sp.pi / 128))
chk('(16 pi/3)(5pi/16 - 35pi/128) = 5pi^2/24', (16 * sp.pi / 3) * (5 * sp.pi / 16 - 35 * sp.pi / 128) - 5 * sp.pi**2 / 24)
coef = sp.Rational(2, 9) * I
chk('(2/9) int p\'^2 = 5 pi^2/108', coef - 5 * sp.pi**2 / 108)
cn = sp.N(5 * sp.pi**2 / 108, 20)
print('     5 pi^2/108 =', cn)
good = (round(float(cn), 5) == 0.45693)
ok &= good
print(('OK  ' if good else 'FAIL'), '5 pi^2/108 rounds to 0.45693 at five places')
# The text prints "0.45693…" (lines 826 and 831); an ellipsis reads as truncated digits.
trunc = str(cn)[:7]
print('NOTE' if trunc != '0.45693' else 'OK  ', 'digits of 5 pi^2/108 begin', trunc,
      '- the printed "0.45693…" is rounded, not truncated (finding RR03-n2)' if trunc != '0.45693' else '')
for obs in (0.4589, 0.4577, 0.4568, 0.4578, 0.4569):
    print('     observed', obs, 'relative offset %.4f %%' % (100 * abs(obs - float(cn)) / float(cn)))
good = 100 * abs(0.4568 - float(cn)) / float(cn) < 0.05
ok &= good
print(('OK  ' if good else 'FAIL'), 'within 0.05 % at lambda = 0.0125 (0.4568)')

print('EXIT', 0 if ok else 1)
sys.exit(0 if ok else 1)
