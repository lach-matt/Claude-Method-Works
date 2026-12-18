# RR43 check c4: at N = 1 the approximant g0 + lambda[g1] keeps a nonzero mixed harmonic in R^(0).
# By the chapter's own identity (two-dust-trace-mixed, with g2 dropped), the angular trace of the mixed part of
# R^(0) is -2 g0^{uv} F1F2 ( -1/4 * 2 <W_TT^in, W_TT^out>_{gamma0} ) = g0^{uv} F1F2 <W_TT^in, W_TT^out>.
# We compute <W_TT^in, W_TT^out> for the Hopf form of both waves and show its (theta1, theta2)-mixed part, and
# F1F2 applied to it, are not identically zero.
import sympy as sp
th1, th2, vt, R, a1, a2 = sp.symbols('theta1 theta2 vartheta R a1 a2', positive=True)
c, s = sp.cos(vt), sp.sin(vt)
def ps(a, th):
    F, G = a*sp.sin(th), a*sp.cos(th)
    p1 = (2*c**2*G - s**2*F)/3
    p2 = (2*s**2*F - c**2*G)/3
    return p1, p2
p1, p2 = ps(a1, th1); q1, q2 = ps(a2, th2)
k = 2*sp.sqrt(R)   # common factor 2 R^(1/2) (lambda^-1 absorbed in a1, a2)
# W = k (c^2 p1 dxi1^2 + s^2 p2 dxi2^2 - (p1+p2) dvt^2); gamma0 = R^2 (dvt^2 + c^2 dxi1^2 + s^2 dxi2^2)
Win  = {'x1': k*c**2*p1, 'x2': k*s**2*p2, 'vt': -k*(p1+p2)}
Wout = {'x1': k*c**2*q1, 'x2': k*s**2*q2, 'vt': -k*(q1+q2)}
ginv = {'x1': 1/(R**2*c**2), 'x2': 1/(R**2*s**2), 'vt': 1/R**2}
ip = sp.simplify(sum(ginv[A]**2*Win[A]*Wout[A] for A in Win))
print('<W_in, W_out> =', sp.factor(sp.trigsimp(ip)))
# every term is a product of a first harmonic in theta1 and one in theta2: purely mixed
F1F2 = sp.diff(ip, th1, th2)
print('F1F2 <W_in,W_out> =', sp.factor(sp.trigsimp(F1F2)))
val = F1F2.subs({R: 1, a1: 1, a2: 1, vt: sp.pi/5, th1: sp.Rational(3, 10), th2: sp.Rational(7, 10)})
print('numerical value at a sample point:', sp.N(val, 15))
assert abs(sp.N(val)) > 1e-3
# mean over theta1 and over theta2 separately is zero (no pure harmonics): purely mixed
m1 = sp.integrate(ip, (th1, 0, 2*sp.pi)); m2 = sp.integrate(ip, (th2, 0, 2*sp.pi))
print('theta1-mean, theta2-mean:', sp.simplify(m1), sp.simplify(m2))
print('PASS: the mixed harmonic of the angular trace of R^(0) at N = 1 is nonzero wherever env*env2 != 0')
