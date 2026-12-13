"""Check lem:waves, prop:limit (eq:wave-energy, eq:mu-rate) of Chapter 2 and eq:flux-mean of Chapter 3."""
import sympy as sp

r, th, p1_, p2_ = sp.symbols('r vartheta phi1 phi2', positive=True)
F, G = sp.symbols('F G', real=True)
c, s = sp.cos(th), sp.sin(th)
P1 = (2*c**2*G - s**2*F)/3
P2 = (2*s**2*F - c**2*G)/3
ok = True
# (a) Cartesian form pulled back to (r, th, phi1, phi2)
q = [r, th, p1_, p2_]
x = [r*c*sp.cos(p1_), r*c*sp.sin(p1_), r*s*sp.cos(p2_), r*s*sp.sin(p2_)]
J = sp.Matrix(4, 4, lambda i, j: sp.diff(x[i], q[j]))   # dx^i = J_ij dq^j
xv = sp.Matrix(x)
# forms as row covectors in dq
dx = [J[i, :] for i in range(4)]
w1 = (x[0]*dx[1] - x[1]*dx[0])
w2 = (x[2]*dx[3] - x[3]*dx[2])
xhatdx = sum((x[i]/r*dx[i] for i in range(4)), sp.zeros(1, 4))
dx2 = sum((dx[i].T*dx[i] for i in range(4)), sp.zeros(4, 4))
cart = 2*r**sp.Rational(-3, 2)*(G*(w1.T*w1)/r**2 + F*(w2.T*w2)/r**2 - (c**2*G + s**2*F)/3*(dx2 - xhatdx.T*xhatdx))
sph = sp.zeros(4, 4)
sph[2, 2] = 2*r**sp.Rational(1, 2)*c**2*P1
sph[3, 3] = 2*r**sp.Rational(1, 2)*s**2*P2
sph[1, 1] = -2*r**sp.Rational(1, 2)*(P1 + P2)
diff = (cart - sph).applyfunc(lambda e: sp.simplify(sp.trigsimp(sp.expand(e))))
print('Cartesian vs spherical form, max residual zero:', diff == sp.zeros(4, 4))
ok &= diff == sp.zeros(4, 4)
# (c) norm: in the ON frame of r^2 gamma, |lambda W|^2 = 4 r^{-3}(P1^2+P2^2+(P1+P2)^2)
gs = sp.diag(1, r**2, r**2*c**2, r**2*s**2)
gsi = gs.inv()
nrm = sp.simplify((gsi*sph*gsi*sph).trace())
print('norm^2 of lambda W =', sp.factor(nrm))
ok &= sp.simplify(nrm - 8*r**-3*(P1**2 + P1*P2 + P2**2)) == 0
print('trace:', sp.simplify((gsi*sph).trace()))
ok &= sp.simplify((gsi*sph).trace()) == 0
# prop:limit: means over theta
T, A, env, h, lam = sp.symbols('theta A env h lambda', positive=True)
Fh = A*env*h*sp.sin(T); Gh = A*env*h*sp.cos(T)
q1 = -(2*c**2*Fh + s**2*Gh)/3
q2 = (c**2*Fh + 2*s**2*Gh)/3
# check q1 = d_theta p1 / lambda with F = lambda Fh
p1l = P1.subs({F: lam*Fh, G: lam*Gh}); p2l = P2.subs({F: lam*Fh, G: lam*Gh})
ok &= sp.simplify(sp.diff(p1l, T)/lam - q1) == 0 and sp.simplify(sp.diff(p2l, T)/lam - q2) == 0
mean = lambda e: sp.simplify(sp.integrate(sp.expand(e), (T, 0, 2*sp.pi))/(2*sp.pi))
Q = mean(q1**2 + q1*q2 + q2**2)
print('<q1^2+q1q2+q2^2> =', sp.factor(Q))
ok &= sp.simplify(Q - (c**4 + s**4)*(A*env*h)**2/6) == 0
z = sp.symbols('zeta')
hz = sp.sqrt(2/(1 + z**2))
ok &= sp.simplify(hz**2*(((1 + z)/2)**2 + ((1 - z)/2)**2) - 1) == 0
# mean leading: 3 mu'/(2 r^3) - (1/4)(4/3) A^2 env^2 r^-3 = 0  <=> mu' = (2/9) A^2 env^2
mup = sp.symbols('mup')
sol = sp.solve(sp.Rational(3, 2)*mup - sp.Rational(1, 4)*sp.Rational(4, 3)*A**2*env**2, mup)
print('mu\' =', sol)
ok &= sp.simplify(sol[0] - sp.Rational(2, 9)*A**2*env**2) == 0
# eq:flux-mean: mean over S^3 (uniform in zeta on [-1,1]) of (4/3)(p1'^2 + p1'p2' + p2'^2), p_i of F, G at phase v/lam
# The sphere mean is uniform in zeta on [-1, 1] (volume element cos sin dtheta = -dzeta/4).
# Written with a := lam env', b := env, phase angle T, and H := h(zeta); the density is quadratic in H, so H^2 is
# replaced by 2/(1 + zeta^2) before integrating a rational function of zeta. (sympy's direct integral of the
# composite expression, and of its partial fractions, dropped the arctangent part here; term-by-term integration
# and an mpmath quadrature agree.)
a, b, H = sp.symbols('a b H', real=True)
dF = A*H*(a*sp.sin(T) + b*sp.cos(T))     # d/dv of lam A env h sin(v/lam)
dG = A*H*(a*sp.cos(T) - b*sp.sin(T))     # d/dv of lam A env h cos(v/lam)
c2 = (1 + z)/2; s2 = (1 - z)/2
dp1 = (2*c2*dG - s2*dF)/3; dp2 = (2*s2*dF - c2*dG)/3
dens = sp.expand(sp.Rational(4, 3)*(dp1**2 + dp1*dp2 + dp2**2))
dens = sp.expand(dens.subs(H**2, 2/(1 + z**2)))
muB = sum(sp.integrate(t, (z, -1, 1)) for t in sp.Add.make_args(dens))/2   # term by term
claim = sp.Rational(2, 9)*A**2*(b**2 + a**2 + (1 - sp.pi/2)*(
    -sp.Rational(1, 2)*(b**2 - a**2)*sp.sin(2*T) + a*b*sp.cos(2*T)))
d = sp.simplify(sp.expand_trig(sp.expand(muB - claim)))
print('flux-mean difference (exact):', d)
ok &= d == 0
import mpmath as mp
mp.mp.dps = 30
A0, lam0, v0 = mp.mpf(1), mp.mpf('0.37'), mp.mpf('0.81')
envf = lambda u: mp.e**(-u**2)*(1 + u/3)


def densn(zz):
    hh = mp.sqrt(2/(1 + zz**2)); cc, ss = (1 + zz)/2, (1 - zz)/2
    Ff = lambda u: lam0*A0*envf(u)*hh*mp.sin(u/lam0)
    Gf = lambda u: lam0*A0*envf(u)*hh*mp.cos(u/lam0)
    df, dg = mp.diff(Ff, v0), mp.diff(Gf, v0)
    q1, q2 = (2*cc*dg - ss*df)/3, (2*ss*df - cc*dg)/3
    return mp.mpf(4)/3*(q1**2 + q1*q2 + q2**2)


num = mp.quad(densn, [-1, 1])/2
E0, E1 = envf(v0), mp.diff(envf, v0)
pap = mp.mpf(2)/9*A0**2*(E0**2 + lam0**2*E1**2 + (1 - mp.pi/2)*(-(E0**2 - lam0**2*E1**2)/2*mp.sin(2*v0/lam0)
                                                               + lam0*E0*E1*mp.cos(2*v0/lam0)))
print('flux-mean, quadrature vs formula at a sample point:', num, pap)
ok &= abs(num - pap) < mp.mpf(10)**-25
print('ALL OK' if ok else 'FAILURE')
