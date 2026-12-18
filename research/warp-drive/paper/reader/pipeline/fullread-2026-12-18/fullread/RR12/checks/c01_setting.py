"""RR12 check 01: coordinates, density, weights, Mellin, the two forms of N0(sigma),
the Minkowski remark, the dual metric eq:ii-f-1-8 and the symbol eq:ii-f-1-13.
Chapter 27-s08-iota-normal.md (md5 b3c0e02799f923bc7b0e28991131d57c). sympy, exact."""
import sympy as sp

ok = True
def check(name, expr):
    global ok
    e = sp.simplify(expr)
    good = (e == 0)
    ok &= bool(good)
    print(("PASS " if good else "FAIL ") + name + ("" if good else f"  residual={e}"))

t, r, tau, R, x = sp.symbols('t r tau R x', positive=True)
F = sp.Function('F')
# eq:ii-f-1-1: t d_t|_r = -tau d_tau - R d_R ; r d_r|_t = R d_R = -1/2 x d_x
u = F(1/t, r/t)
lhs = t*sp.diff(u, t)
T_, Rr = sp.symbols('T_ Rr', positive=True)
G = F(T_, Rr)
rhs = (-T_*sp.diff(G, T_) - Rr*sp.diff(G, Rr)).subs({T_: 1/t, Rr: r/t})
check("eq1-1 t*d_t", lhs - rhs)
check("eq1-1 r*d_r", r*sp.diff(u, r) - (Rr*sp.diff(G, Rr)).subs({T_: 1/t, Rr: r/t}))
f = sp.Function('f')
check("eq1-1 R d_R = -1/2 x d_x", (R*sp.diff(f(R**sp.Rational(-1, 2)), R)
      - (-sp.Rational(1, 2)*x*sp.diff(f(x), x)).subs(x, R**sp.Rational(-1, 2))))

# density: (t_*, r) = (1/tau, R/tau); |dt_* dr| = |J| |dtau dR|
J = sp.Matrix([[sp.diff(1/tau, tau), sp.diff(1/tau, R)], [sp.diff(R/tau, tau), sp.diff(R/tau, R)]]).det()
check("dt_* ^ dr = -tau^-3 dtau ^ dR", J + tau**-3)
check("r^3 |J| = R^3 tau^-6", (R/tau)**3*tau**-3 - R**3*tau**-6)
check("R^3 tau^-6 dtau dR = R^4 tau^-5 (dtau/tau)(dR/R)", R**3*tau**-6 - R**4*tau**-5/(tau*R))
# weights eq:ii-f-1-2 : near K+, R ~ rho_K, tau ~ rho_+ rho_K ; R^-2 tau^(5/2) ~ rho_+^(5/2) rho_K^(1/2)
rp, rk, aI, ap, aK = sp.symbols('rho_p rho_K alpha_I alpha_+ alpha_K', positive=True)
check("R^-2 tau^5/2 near K+", (rk**-2*(rp*rk)**sp.Rational(5, 2)) - rp**sp.Rational(5, 2)*rk**sp.Rational(1, 2))
# rho_+^(a_+ + 5/2) rho_K^(a_K + 1/2) = tau^(a_+ + 5/2) rho_K^(a_K - a_+ - 2) with tau = rho_+ rho_K
check("weight at cf", sp.powsimp(rp**(ap+sp.Rational(5, 2))*rk**(aK+sp.Rational(1, 2))
      - (rp*rk)**(ap+sp.Rational(5, 2))*rk**(aK-ap-2), force=True))
# Mellin: M(tau d_tau u) = i sigma M u, tested on u = tau^a exp(-tau) (Re a large)
s, a = sp.symbols('sigma a')
uu = tau**4*sp.exp(-tau)
M = lambda w: sp.integrate(tau**(-sp.I*s)*w/tau, (tau, 0, sp.oo), conds='none')
check("Mellin of tau d_tau", sp.gammasimp(M(tau*sp.diff(uu, tau)) - sp.I*s*M(uu)))
# Plancherel line: tau^(-i(sigma - i gamma)) tau^gamma = tau^(-i sigma)
g = sp.symbols('gamma', real=True)
check("Plancherel shift", sp.powsimp(tau**(-sp.I*(s - sp.I*g))*tau**g - tau**(-sp.I*s), force=True))

# eq:ii-f-1-6, the R-part (S_0 replaced by a commuting symbol s0, P0 part identical by -R d_R = 1/2 x d_x)
c, s0 = sp.symbols('c s0')
h = f(R)
RdR = lambda w: R*sp.diff(w, R)
inner = RdR(h) + (c+s0)*h
lhsN = -2/R*(sp.I*s*inner + RdR(inner))
hx = f(x**-2)
xdx = lambda w: x*sp.diff(w, x)
rhsN = x**2*(-sp.Rational(1, 2))*(xdx(xdx(hx) - 2*(c+s0)*hx) - 2*sp.I*s*(xdx(hx) - 2*(c+s0)*hx))
check("eq1-6 two forms", sp.simplify(lhsN.subs(R, x**-2) - rhsN))

# Remark: -Box for gbar = -dt^2 - 2 dt dr + r^2 gS on R^{1+4}, on u(t,r) Y, Delta_S3 Y = lam Y (lam>=0)
lam = sp.symbols('lam', nonnegative=True)
U = sp.Function('U')(t, r)
ginv = sp.Matrix([[0, -1], [-1, 1]])          # g^{tt}, g^{tr}, g^{rr}
gm = sp.Matrix([[-1, -1], [-1, 0]])
check("inverse metric", (gm*ginv - sp.eye(2)).norm())
coords = [t, r]
sq = r**3                                       # |det gbar|^(1/2) / |det gS|^(1/2)
box = sum(sp.diff(sq*ginv[i, j]*sp.diff(U, coords[j]), coords[i]) for i in range(2) for j in range(2))/sq - lam*U/r**2
negbox_text = 2*sp.diff(U, t, r) + 3/r*sp.diff(U, t) - sp.diff(U, r, 2) - 3/r*sp.diff(U, r) + lam*U/r**2
check("-Box first line", sp.expand(-box - negbox_text))
rdr = lambda w: r*sp.diff(w, r)
negbox_2 = 2/r*sp.diff(rdr(U) + sp.Rational(3, 2)*U, t) + r**-2*(-rdr(rdr(U)) - 2*rdr(U) + lam*U)
check("-Box second line (c = 3/2)", sp.expand(negbox_text - negbox_2))
# general n: r^{n-1}, c = (n-1)/2
n = sp.symbols('n', positive=True)
sqn = r**(n-1)
boxn = sum(sp.diff(sqn*ginv[i, j]*sp.diff(U, coords[j]), coords[i]) for i in range(2) for j in range(2))/sqn - lam*U/r**2
negbox_n = 2/r*sp.diff(rdr(U) + (n-1)/2*U, t) + r**-2*(-rdr(rdr(U)) - (n-2)*rdr(U) + lam*U)
check("-Box in dimension n+1, c=(n-1)/2, term (n-2)", sp.simplify(-boxn - negbox_n))

# eq:ii-f-1-8: 2R^-1 (tau d_tau + R d_R) (x)_s R d_R + R^-2((R d_R)^2 + gS^-1) = tau^-2 gbar^-1
# as quadratic forms on covectors (z_t, z_r) (angular part separately): tau d_tau + R d_R = -t d_t, R d_R = r d_r
zt, zr = sp.symbols('zeta_t zeta_r')
A = -t*zt; B = r*zr
lhsQ = 2*(r/t)**-1*A*B + (r/t)**-2*B**2
rhsQ = t**2*(-2*zt*zr + zr**2)
check("eq1-8 (t,r) part", sp.expand(lhsQ - rhsQ))
check("eq1-8 angular part", (r/t)**-2 - t**2*r**-2)

# eq:ii-f-1-13 and the consistency xi_ch = -1/2 x_I^2 xi, eta_ch = x_I eta
xi, eta, z, xc, ec = sp.symbols('xi eta z xi_c eta_c', real=True)
G0 = x**2*(sp.Rational(1, 2)*(xi - 2*z)*xi + eta**2 + sp.Rational(1, 4)*x**2*xi**2)
# eq1-11 -> eq1-13 with h x d_x -> i xi, h x d_w -> i eta: x^2[-1/2(i xi - 2 i z)(i xi) + x^2(-(1/4)(i xi)^2) + eta^2]
# (h^2 x^2 P0(0,w,1/2 x d_x,d_w), P0 ~ -(rho d_rho)^2 + Delta, rho d_rho = 1/2 x d_x; h^2 x^2 (x d_x)^2 -> x^2 (i xi)^2)
Gfirst = x**2*(-sp.Rational(1, 2)*(sp.I*xi - 2*sp.I*z)*(sp.I*xi) - sp.Rational(1, 4)*x**2*(sp.I*xi)**2 + eta**2)
check("eq1-13 0-form from eq1-11", sp.expand(Gfirst - G0))
Gc = 2*(z + R*xc)*xc + xc**2 + ec**2
check("eq1-13 cone form from eq1-12", sp.expand(-2/R*(sp.I*z + sp.I*R*xc)*(sp.I*R*xc) - 2*(z + R*xc)*xc))
check("eq1-13 two forms agree", sp.simplify(Gc.subs({R: x**-2, xc: -x**2*xi/2, ec: x*eta}) - G0))
print("ALL PASS" if ok else "SOME FAIL")
