"""RR06 check 1 (sympy, exact): radial/indicial algebra of Ch 13.
- 4D Euclidean Laplacian in rho = 1/r: Delta_e = rho^2(-(rho d_rho)^2 + 2 rho d_rho + Delta_S); roots l+2, -l.
- |dx| = rho^-4 mu_b in dimension 4.
- conjugation e^{-i s r}(Delta_e - s^2)e^{i s r} = Delta_e - 2 i s (d_r + 3/(2r))  (prop:i-c-5-3)
  and that this equals N_tf(s) = 2 i s rho(rho d_rho - 3/2) + rho^2 N(P0) with S_0 = 0, rho = 1/r.
- Bessel substitution of lem:i-c-5-4 (a).
- adjoint indicial symbol eq:i-c-3-5: I(2 - conj(iota))^dagger expansion.
"""
import sympy as sp

r, s, rho, lam = sp.symbols('r s rho lam')
l = sp.symbols('l', integer=True, nonnegative=True)
f = sp.Function('f')

# Delta_e on f(r) Y_l, positive Laplacian, Delta_S Y_l = l(l+2) Y_l
def Delta_e(expr, var=r):
    return -sp.diff(expr, var, 2) - 3/var*sp.diff(expr, var) + l*(l+2)/var**2*expr

# 1. rho form: f(r) = g(1/r)
g = sp.Function('g')
expr_r = Delta_e(g(1/r))
rd = lambda e: rho*sp.diff(e, rho)
expr_rho = rho**2*(-rd(rd(g(rho))) + 2*rd(g(rho)) + l*(l+2)*g(rho))
chk1 = sp.simplify(expr_r.subs(r, 1/rho) - expr_rho)
print('Delta_e = rho^2(-(rho d)^2 + 2 rho d + Delta_S):', chk1 == 0)
roots = sp.solve(sp.Eq(-lam**2 + 2*lam + l*(l+2), 0), lam)
print('indicial roots of Delta_e:', roots, set(roots) == {l+2, -l})

# 2. density: r^3 dr with r = 1/rho, dr = -drho/rho^2 -> rho^-4 drho/rho
print('r^3 |dr| = rho^-4 |drho/rho|:', sp.simplify((1/rho)**3*(1/rho**2) - rho**-4/rho) == 0)

# 3. conjugation
F = f(r)
lhs = sp.exp(-sp.I*s*r)*(Delta_e(sp.exp(sp.I*s*r)*F) - s**2*sp.exp(sp.I*s*r)*F)
rhs = Delta_e(F) - 2*sp.I*s*(sp.diff(F, r) + sp.Rational(3, 2)/r*F)
print('conjugation formula:', sp.simplify(sp.expand(lhs - rhs)) == 0)
# N_tf(s) with S_0 = 0 in rho_hat = 1/r: 2 i s rho (rho d_rho - 3/2) + rho^2 N(P0), rho^2 N(P0) = Delta_e
G = g(rho)
Ntf = 2*sp.I*s*rho*(rd(G) - sp.Rational(3, 2)*G) + expr_rho
rhs_rho = (Delta_e(g(1/r)) - 2*sp.I*s*(sp.diff(g(1/r), r) + sp.Rational(3, 2)/r*g(1/r))).subs(r, 1/rho)
print('N_tf(s) = Delta_e - 2is(d_r + 3/(2r)):', sp.simplify(Ntf - rhs_rho) == 0)

# 4. Bessel substitution u(r) = r^-1 Z(s r)
Z = sp.Function('Z'); z = sp.symbols('z')
u = Z(s*r)/r
lhsB = -sp.diff(u, r, 2) - 3/r*sp.diff(u, r) + l*(l+2)/r**2*u - s**2*u
Zp = sp.Derivative(Z(z), z)
rhsB = -r**-3*((s*r)**2*sp.diff(Z(z), z, 2) + (s*r)*sp.diff(Z(z), z) + ((s*r)**2 - (l+1)**2)*Z(z)).subs(z, s*r)
print('Bessel substitution, order l+1:', sp.simplify(sp.expand((lhsB - rhsB).doit())) == 0)
print('1 + l(l+2) = (l+1)^2:', sp.expand(1 + l*(l+2) - (l+1)**2) == 0)

# 5. adjoint indicial symbol: I(iota) = -iota^2 + a iota + D + V + b with matrices; D self-adjoint.
# Take adjoint of I(2 - conj(iota)): scalars conjugate, matrices dagger. Represent with commuting symbols
x, y = sp.symbols('x y', real=True)
iota = x + sp.I*y
aD, VD, bD, D = sp.symbols('aD VD bD D')  # aD = a^dagger etc.
# I(2-conj(iota)) = -(2-conj iota)^2 + a(2-conj iota) + D + V + b ; dagger: conj scalars, a->aD ...
adj = -sp.conjugate(2 - sp.conjugate(iota))**2 + aD*sp.conjugate(2 - sp.conjugate(iota)) + D + VD + bD
claim = -iota**2 + (4 - aD)*iota + D + VD + bD + 2*aD - 4
print('I(2 - conj iota)^dagger expansion (eq:i-c-3-5):', sp.simplify(sp.expand(adj - claim)) == 0)
# roots: if mu is a root of I then 2 - conj(mu) is a root of I^sharp (as I^sharp(2-conj mu) = H0^-1 I(mu)^dag H0)
mu = sp.symbols('mu')
print('iota = 2 - conj(mu)  =>  2 - conj(iota) = mu:', sp.simplify(2 - sp.conjugate(2 - sp.conjugate(mu)) - mu) == 0)
