"""RR35: the wave-operator formulas of Ch 44, by sympy in Cartesian coordinates (t, x1..x4).
eq:own-box-p (Kerr-Schild g^{ab} d_a d_b), eq:cutoff-ode / the bracket of lem:own-self-similar (flat),
the flat recursion eq:own-flat-recursion and eq:cutoff-weight-recursion against the 2F1 series."""
import sympy as sp
t, mu, p, v1 = sp.symbols('t mu p v1', real=True)
X = sp.symbols('x1:5', real=True)
r = sp.sqrt(sum(x**2 for x in X))
xh = [x/r for x in X]
def box_cart(phi, mu_):
    """g^{ab} d_a d_b phi for g = eta + mu r^-2 dv dv, g^{-1} = eta^{-1} - mu r^-2 l l, l = (-1, xhat)."""
    flat = -sp.diff(phi, t, 2) + sum(sp.diff(phi, x, 2) for x in X)
    ll = sp.diff(phi, t, 2) - 2*sum(xh[i]*sp.diff(phi, t, X[i]) for i in range(4)) \
        + sum(xh[i]*xh[j]*sp.diff(phi, X[i], X[j]) for i in range(4) for j in range(4))
    return flat - mu_*r**-2*ll
# harmonic polynomials: degree l, Delta_S3 Y = -l(l+2) Y for Y = P_l(x)/r^l
harm = {0: sp.Integer(1), 1: X[0], 2: X[0]*X[1], 3: X[0]*X[1]*X[2], 4: X[0]*X[1]*X[2]*X[3]}
pt = {X[0]: sp.Rational(3, 7), X[1]: sp.Rational(-5, 4), X[2]: sp.Rational(2, 3), X[3]: sp.Rational(9, 5), t: sp.Rational(1, 3)}
print('eq:own-box-p, psi = phi(v) Y_l, v = t + r:')
for l, P in harm.items():
    for pv in [sp.Rational(3, 2), 2, sp.Rational(5, 2), sp.Rational(7, 3)]:
        v = t + r
        phi = sp.exp(sp.Rational(1, 5)*v) * sp.sin(v)       # generic smooth function of v
        Y = P/r**l
        lhs = box_cart(r**(-pv)*phi*Y, mu)
        dphi = sp.diff(sp.exp(sp.Rational(1, 5)*t)*sp.sin(t), t).subs(t, v)
        rhs = (3 - 2*pv)*r**(-pv - 1)*dphi*Y + r**(-pv - 2)*(-l*(l + 2) + pv**2 - 2*pv)*phi*Y \
            - mu*pv*(pv + 1)*r**(-pv - 4)*phi*Y
        d = sp.N((lhs - rhs).subs(pt).subs(mu, sp.Rational(7, 3)), 30)
        assert abs(d) < 1e-25, (l, pv, d)
print('  holds for l = 0..4 and p in {3/2, 2, 5/2, 7/3} at a sample point (residual < 1e-25)')
print('  p = 3/2: 3 - 2p =', 3 - 2*sp.Rational(3, 2), ', p^2 - 2p =', sp.Rational(9, 4) - 3, ', p(p+1) =', sp.Rational(15, 4))
print('eq:cutoff-ode / the bracket of lem:own-self-similar, F = f(s) Y_l, s = (v - v1)/r, flat:')
for l, P in harm.items():
    for pv in [2, sp.Rational(5, 2), sp.Rational(10, 3)]:
        v = t + r
        s = (v - v1)/r
        S = sp.Symbol('S')
        fexpr = sp.exp(S)*sp.cos(2*S) + S**3          # generic f
        f = fexpr.subs(S, s)
        f1 = sp.diff(fexpr, S).subs(S, s)
        f2 = sp.diff(fexpr, S, 2).subs(S, s)
        Y = P/r**l
        lhs = box_cart(r**(-pv)*f*Y, 0)
        rhs = -2*r**(-pv - 2)*Y*((s - s**2/2)*f2 + (pv - sp.Rational(1, 2))*(1 - s)*f1
                                 - sp.Rational(1, 2)*(pv**2 - 2*pv - l*(l + 2))*f)
        d = sp.N((lhs - rhs).subs(pt).subs(v1, sp.Rational(-2, 3)), 30)
        assert abs(d) < 1e-25, (l, pv, d)
print('  holds for l = 0..4, p in {2, 5/2, 10/3}')
# 2F1 series coefficient ratio = weight recursion
n, l_, pp = sp.symbols('n l p')
a, b, c = pp + l_, pp - l_ - 2, pp - sp.Rational(1, 2)
ratio_2f1 = (a + n)*(b + n)/((c + n)*(n + 1))/2          # in powers of s (y = s/2)
ratio_wr = ((pp + n)*(pp + n - 2) - l_*(l_ + 2))/((n + 1)*(2*pp + 2*n - 1))
print('2F1(p+l, p-l-2; p-1/2; s/2) coefficient ratio equals eq:cutoff-weight-recursion:',
      sp.simplify(ratio_2f1 - ratio_wr) == 0)
print('a+b+1 = 2c:', sp.simplify(a + b + 1 - 2*c) == 0, '; ab = p^2-2p-l(l+2):', sp.expand(a*b - (pp**2 - 2*pp - l_*(l_ + 2))) == 0)
# flat recursion from eq:own-box-p at mu = 0: coefficient of r^{-q-1} in box(r^{-q} M_{2q} + r^{-(q-1)} M_{2q-2})
q = sp.symbols('q')
print('flat recursion: (3-2q) d_v M_2q + (Lap + (q-1)^2 - 2(q-1)) M_2q-2 = 0, and (q-1)^2-2(q-1) =',
      sp.factor(sp.expand((q - 1)**2 - 2*(q - 1))))
# eq:cutoff-recursion with q -> p+n+2 gives the weight recursion
print('cutoff-recursion at q = p+n+2: 2q-5 =', sp.expand(2*(pp + n + 2) - 5), '; (q-2)(q-4) =', sp.factor(sp.expand((pp + n)*(pp + n - 2))))
# hypergeometric ODE check numerically via mpmath
from mpmath import mp, hyp2f1, diff, mpf
mp.dps = 40
worst = 0
def H(A, B, C, z, N=4000):
    """direct series of 2F1, |z| <= 3/4 (terminates when B is a nonpositive integer)"""
    term, tot = mpf(1), mpf(1)
    for k in range(N):
        term *= (A + k)*(B + k)/((C + k)*(k + 1))*z
        tot += term
        if term == 0:
            break
    return tot
for pv in [mpf(2), mpf(5)/2, mpf(3), mpf(7)/2, mpf(4)]:
    for l in range(0, 9):
        A, B, C = pv + l, pv - l - 2, pv - mpf(1)/2
        for s in [mpf('0.1'), mpf('0.7'), mpf('1.3'), mpf('1.5')]:
            F0 = H(A, B, C, s/2)
            F1 = A*B/C/2*H(A + 1, B + 1, C + 1, s/2)                      # DLMF 15.5.1
            F2 = A*B*(A + 1)*(B + 1)/(C*(C + 1))/4*H(A + 2, B + 2, C + 2, s/2)
            res = (s - s**2/2)*F2 + (pv - mpf(1)/2)*(1 - s)*F1 - (pv**2 - 2*pv - l*(l + 2))*F0/2
            worst = max(worst, abs(res)/(1 + abs(F0) + abs(F1) + abs(F2)))
print('2F1 solves the bracket ODE on [0, 3/2], p in Pi, l <= 8: max residual', mp.nstr(worst, 5))
