"""RR31 check 1: coordinate identities of the exterior chapter (sympy, exact).

Checks, with x0 = t + r, x1 = t - r, r = |x|, rho0 = 1/(2 - x1), rhoI = (2 - x1)/r:
  (a) d0 = -1/2 rho0 rhoI X_I and d1 = rho0 (X0 - X_I + 1/2 rhoI X_I)   (the frame relations used throughout)
  (b) 4 d0 d1 = -2 rho0^2 rhoI X_I (X0 - X_I) - rho0^2 rhoI^2 (X_I + 1) X_I   (lem:iv-2-2)
  (c) r^(3/2) box r^(-3/2) = 4 d0 d1 + 3/4 r^-2 on radial functions, box = d_t^2 - d_r^2 - (3/r) d_r  (lem:iv-2-2)
  (d) d rhoI = r^-1 (-1/2 rhoI dx0 - (1 - 1/2 rhoI) dx1) and eta^-1(d rhoI, d rhoI) = -2 r^-2 rhoI (1 - rhoI/2)  (eq:iv-3-1)
  (e) density: |dt d r| = rho0^-1 r |(drho0/rho0)(drhoI/rhoI)| and r^3 * that = rho0^-5 rhoI^-4 |...|  (lem:iv-2-1)
  (f) rhoI rho^(-7/2) rho0^5 rhoI^4 = rho^(3/2), rho = rho0 rhoI                                       (lem:iv-2-1)
  (g) V = X0 - (1+k) X_I equals rho0^-1 (d_t + 2 k rhoI^-1 d0)                                           (prop:iv-3-1)
  (h) eta(V,V) leading form: -2 k rho0^-2 xI^-2 for eta = -dx0 dx1 (symmetric product)                    (prop:iv-3-1)
  (i) zeta computations of lem:iii-c1-1-1.
"""
import sympy as sp

t, r, k, ell = sp.symbols('t r kappa ell', positive=True)
x0, x1 = t + r, t - r
rho0 = 1/(2 - x1)
rhoI = (2 - x1)/r

# coordinates (p0, pI) = (rho0, rhoI); inverse: x1 = 2 - 1/p0, r = (2 - x1)/pI = 1/(p0 pI)
p0, pI = sp.symbols('p0 pI', positive=True)
F = sp.Function('F')
u = F(p0, pI)
X0u = p0*sp.diff(u, p0)
XIu = pI*sp.diff(u, pI)

def to_tr(expr):
    return expr.subs({p0: rho0, pI: rhoI})

# derivative d0 = d/dx0 at fixed x1, d1 = d/dx1 at fixed x0, applied to u(rho0(x), rhoI(x))
X0s, X1s = sp.symbols('X0s X1s')
r_of = (X0s - X1s)/2
t_of = (X0s + X1s)/2
rho0_n = 1/(2 - X1s)
rhoI_n = (2 - X1s)/r_of
G = sp.Function('G')
U = G(rho0_n, rhoI_n)
d0U = sp.diff(U, X0s)
d1U = sp.diff(U, X1s)

def frame(expr_p):
    """evaluate an expression in p0, pI, derivatives of F, at the point given by X0s, X1s"""
    e = expr_p.subs(F, G)
    return e.subs({p0: rho0_n, pI: rhoI_n})

# (a)
lhs_a0 = d0U
rhs_a0 = frame(-sp.Rational(1, 2)*p0*pI*XIu)
lhs_a1 = d1U
rhs_a1 = frame(p0*(X0u - XIu + sp.Rational(1, 2)*pI*XIu))
print('(a) d0:', sp.simplify(sp.expand(lhs_a0 - rhs_a0.doit())) == 0)
print('(a) d1:', sp.simplify(sp.expand(lhs_a1 - rhs_a1.doit())) == 0)

# (b) 4 d0 d1 u versus the stated eb form (explicit test functions; generic F gives Subs artefacts)
a_, b_, c_ = sp.symbols('a_ b_ c_')
okb = True
for uu in [p0**a_*pI**b_, sp.exp(c_*p0)*pI**b_, sp.sin(p0*pI) + p0**3*sp.log(pI)]:
    Xo = lambda e: p0*sp.diff(e, p0)
    Xi = lambda e: pI*sp.diff(e, pI)
    rhs_b = -2*p0**2*pI*Xi(Xo(uu) - Xi(uu)) - p0**2*pI**2*(Xi(Xi(uu)) + Xi(uu))
    sub = {p0: rho0_n, pI: rhoI_n}
    lhs_b = 4*sp.diff(uu.subs(sub), X0s, X1s)
    okb = okb and sp.simplify(lhs_b - rhs_b.subs(sub)) == 0
print('(b) 4 d0 d1:', okb)

# (c) conjugation constant on radial functions
v = sp.Function('v')(t, r)
w = r**sp.Rational(-3, 2)*v
box = sp.diff(w, t, 2) - sp.diff(w, r, 2) - 3/r*sp.diff(w, r)
conj = sp.simplify(r**sp.Rational(3, 2)*box)
# 4 d0 d1 v = v_tt - v_rr
target = sp.diff(v, t, 2) - sp.diff(v, r, 2) + sp.Rational(3, 4)/r**2*v
print('(c) r^(3/2) box r^(-3/2) = 4 d0 d1 + 3/4 r^-2:', sp.simplify(conj - target) == 0)

# (d) d rhoI in (x0, x1) and eta^-1 value (eta^{01} = -2, eta^{00} = eta^{11} = 0)
rhoI_x = (2 - X1s)/((X0s - X1s)/2)
a0 = sp.diff(rhoI_x, X0s)
a1 = sp.diff(rhoI_x, X1s)
rr = (X0s - X1s)/2
print('(d) d rhoI coefficients:', sp.simplify(a0 - (-sp.Rational(1, 2)*rhoI_x/rr)) == 0,
      sp.simplify(a1 - (-(1 - rhoI_x/2)/rr)) == 0)
print('(d) eta^-1(d rhoI, d rhoI):', sp.simplify(-4*a0*a1 - (-2*rhoI_x*(1 - rhoI_x/2)/rr**2)) == 0)

# (e) Jacobian of (t, r) -> (log rho0, log rhoI)
J = sp.Matrix([[sp.diff(sp.log(rho0), t), sp.diff(sp.log(rho0), r)],
               [sp.diff(sp.log(rhoI), t), sp.diff(sp.log(rhoI), r)]]).det()
# |dt dr| = |J|^-1 |dlog rho0 dlog rhoI|; claim |J|^-1 = rho0^-1 r
print('(e) |dt dr| = rho0^-1 r |dlog rho0 dlog rhoI|:', sp.simplify(sp.Abs(1/J) - r/rho0) == 0 or
      sp.simplify(1/J + r/rho0) == 0 or sp.simplify(1/J - r/rho0) == 0)
print('    r^3 * rho0^-1 r = rho0^-5 rhoI^-4:', sp.simplify(r**4/rho0 - rho0**-5*rhoI**-4) == 0)

# (f)
q0, qI = sp.symbols('q0 qI', positive=True)
rho = q0*qI
print('(f) rhoI rho^(-7/2) rho0^5 rhoI^4 = rho^(3/2):',
      sp.simplify(qI*rho**sp.Rational(-7, 2)*q0**5*qI**4 - rho**sp.Rational(3, 2)) == 0)

# (g) V = X0 - (1+k) X_I in terms of d_t, d0: d_t = d0 + d1.
# From (a): X_I = -2 (rho0 rhoI)^-1 d0, X0 = rho0^-1 d1 + X_I - 1/2 rhoI X_I
# so V = rho0^-1 d1 + (1 - rhoI/2 - 1 - k) X_I = rho0^-1 d1 + (rhoI/2 + k)*2 (rho0 rhoI)^-1 d0
D0, D1 = sp.symbols('D0 D1')
XI_expr = -2/(q0*qI)*D0
X0_expr = D1/q0 + XI_expr - sp.Rational(1, 2)*qI*XI_expr
V = sp.expand(X0_expr - (1 + k)*XI_expr)
V_claim = sp.expand((D0 + D1)/q0 + 2*k/(q0*qI)*D0)
print('(g) V = rho0^-1(d_t + 2 k rhoI^-1 d0):', sp.simplify(V - V_claim) == 0)

# (h) eta(V,V) with eta(d0,d1) = -1/2, eta(d0,d0) = eta(d1,d1) = 0 (eta = -dx0 dx1 symmetric product)
cD0 = V.coeff(D0)
cD1 = V.coeff(D1)
etaVV = sp.simplify(2*cD0*cD1*(-sp.Rational(1, 2)))
print('(h) eta(V,V) =', sp.factor(etaVV))
# claim: -2k rho0^-2 xI^-2 modulo rho0^-2 xI^-1 C^inf; xI^2 = qI. The difference must be rho0^-2 times O(xI^1).
rem = sp.simplify((etaVV - (-2*k/(q0**2*qI)))*q0**2)
print('    remainder * rho0^2 =', rem, '(smooth, O(1) = xI^-1 * O(xI): in the stated error class)')

# (i) zeta = du + 13/12 dr in (u, r), eta^-1 = -2 d_u d_r + d_r^2 (symmetric): eta^-1(zeta,zeta) = -2*zu*zr + zr^2
zu, zr = 1, sp.Rational(13, 12)
print('(i) eta^-1(zeta,zeta) = -143/144:', -2*zu*zr + zr**2 == sp.Rational(-143, 144))
c = sp.symbols('c')
print('    general slope:', sp.factor(-2*(1 + c) + (1 + c)**2))
# Sigma_fut: zeta = d(t - r - 2 r^(1-ell)) in null coords
zeta0 = (ell - 1)*r**(-ell)
zeta1 = 1 - (ell - 1)*r**(-ell)
# check: dt = (dx0 + dx1)/2, dr = (dx0 - dx1)/2; d(t - r - 2r^(1-ell)) = dt - dr + 2(ell-1) r^(-ell) dr
c0 = sp.Rational(1, 2) - sp.Rational(1, 2) + 2*(ell - 1)*r**(-ell)*sp.Rational(1, 2)
c1 = sp.Rational(1, 2) + sp.Rational(1, 2) - 2*(ell - 1)*r**(-ell)*sp.Rational(1, 2)
print('    Sigma_fut zeta components:', sp.simplify(c0 - zeta0) == 0, sp.simplify(c1 - zeta1) == 0)
print('    eta^-1(zeta,zeta) = -4 (ell-1) r^-ell (1 - (ell-1) r^-ell):',
      sp.simplify(-4*c0*c1 + 4*(ell - 1)*r**(-ell)*(1 - (ell - 1)*r**(-ell))) == 0)
