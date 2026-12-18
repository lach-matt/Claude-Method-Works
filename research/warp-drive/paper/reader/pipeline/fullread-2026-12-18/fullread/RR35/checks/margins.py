"""RR35: lem:own-wedge and lem:own-margins (Ch 44), exact where possible (sympy), else mpmath at 50 digits."""
import sympy as sp
from mpmath import mp, mpf, sqrt
mp.dps = 50

fp, m = sp.symbols('fp m', real=True)
# (t, r) block of g_b0^{-1}; covectors as (dtau, dr) components
Ginv = sp.Matrix([[-1 - m, m], [m, 1 - m]])
G = sp.Matrix([[-1 + m, m], [m, 1 + m]])
assert sp.simplify(G * Ginv - sp.eye(2)) == sp.zeros(2)
def q(c):
    c = sp.Matrix(c)
    return sp.expand((c.T * Ginv * c)[0])
beta = [2, 1 - 2*fp]
alpha = [-2, 1 + 2*fp]
dtt = [1, -fp]
assert sp.simplify(q(beta) - ((2*fp - 3)*(2*fp + 1) - m*(1 + 2*fp)**2)) == 0
assert sp.simplify(q(alpha) - ((2*fp - 1)*(2*fp + 3) - m*(3 + 2*fp)**2)) == 0
assert sp.simplify(q(dtt) - (-1 + fp**2 - m*(1 + fp)**2)) == 0
# maxima over |f'| <= 1/4, 0 <= m <= 1/16 (quadratics in fp, linear in m)
for expr, name in [(q(beta), 'beta'), (q(alpha), 'alpha'), (q(dtt), 'dt~')]:
    vals = []
    for mv in [0, sp.Rational(1, 16)]:
        e = expr.subs(m, mv)
        cands = [sp.Rational(-1, 4), sp.Rational(1, 4)] + [x for x in sp.solve(sp.diff(e, fp), fp)
                                                           if abs(x) <= sp.Rational(1, 4)]
        vals += [e.subs(fp, x) for x in cands]
    print(name, 'max over |f\'|<=1/4, m in [0,1/16]:', max(vals))
# eigenvalues
lam = sp.symbols('lam')
print('eig g_b0 block:', sp.solve((G - lam*sp.eye(2)).det(), lam))
print('eig g_b0^-1 block:', sp.solve((Ginv - lam*sp.eye(2)).det(), lam))
s0 = mpf(1)/16 + sqrt(1 + mpf(1)/256)
print('s0 =', s0, ' <=1.0645:', s0 <= mpf('1.0645'), ' s0^2 =', s0**2, '<=1.1332:', s0**2 <= mpf('1.1332'))
def neu(eta):
    return s0**2*eta/(1 - s0*eta)
print('(a) eta=1/50 :', neu(mpf(1)/50), '<= 0.0232', neu(mpf(1)/50) <= mpf('0.0232'))
print('(a) eta=1/25 :', neu(mpf(1)/25), '<= 0.0474', neu(mpf(1)/25) <= mpf('0.0474'))
c84 = s0**2/4/(1 - s0/(4*64))
print('(a) eta=r^-2/4, r>=8 : coefficient', c84, '<= 0.2845', c84 <= mpf('0.2845'))
c = mpf(7)/25
print('(b) -7/4+(25/4)c at c=7/25:', -mpf(7)/4 + mpf(25)/4*c)
print('(b) |g-g_b0| at c=7/25:', neu(c), '<= 0.4520', neu(c) <= mpf('0.4520'))
print('(b) g(dt,dt) <= -15/16 + that =', -mpf(15)/16 + neu(c), '< -0.485:', -mpf(15)/16 + neu(c) < mpf('-0.485'))
print('(b) -15/16+(17/16)c at 7/25 =', -mpf(15)/16 + mpf(17)/16*c)
# (c)
r = sp.symbols('r', positive=True)
dPhi = [1, 1 - r**-2]   # dv - r^-2 dr = dtau + (1 - r^-2) dr
print('(c) g_b0^-1(dPhi,dPhi) =', sp.factor(q(dPhi)), ' |dPhi|_E^2 =', sp.expand(1 + (1 - r**-2)**2))
# (e)  du = dt - dr
print('(e) g_b0^-1(du,du) =', sp.simplify(q([1, -1])))
ce = s0**2/2/(1 - s0/32)
print('(e) |g^-1-g_b0^-1| <= ', ce, '* m  (<=0.59:', ce <= mpf('0.59'), '); -4m+2*0.59m =', -4 + 2*mpf('0.59'), 'm')
# (d) eigenvalues of [[cosh/2, sinh/2],[sinh/2, cosh/2]]
s = sp.symbols('s', real=True)
M = sp.Matrix([[sp.cosh(s)/2, sp.sinh(s)/2], [sp.sinh(s)/2, sp.cosh(s)/2]])
print('(d) eigenvalues:', [sp.simplify(x.rewrite(sp.exp)) for x in M.eigenvals()])
