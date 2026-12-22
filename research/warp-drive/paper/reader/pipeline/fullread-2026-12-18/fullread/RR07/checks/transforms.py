"""RR07 checks: Fourier and Mellin conventions, dilations, scaling of Sobolev norms, the constants of
the 'room inside the carriers' rules, and the exponent of the Sobolev embedding (lines 740-1413).
Exact (sympy) wherever possible.
"""
import sympy as sp

ok_all = True


def check(name, expr):
    global ok_all
    e = sp.simplify(expr)
    good = (e == 0) if not isinstance(e, sp.logic.boolalg.BooleanAtom) else bool(e)
    ok_all &= bool(good)
    print(("OK  " if good else "FAIL"), name, "" if good else e)


t, s = sp.symbols('t sigma', real=True)
a = sp.symbols('a', positive=True)
u = sp.exp(-a * t**2) * (1 + t)          # test function


def F(f):
    """hat f(sigma) = int e^{i sigma t} f dt  (line 742)"""
    return sp.integrate(sp.exp(sp.I * s * t) * f, (t, -sp.oo, sp.oo), conds='none')


uh = F(u)
check("F(d_t u) = -i sigma uhat", F(sp.diff(u, t)) - (-sp.I * s * uh))
check("F(t u) = -i d_sigma uhat", F(t * u) - (-sp.I * sp.diff(uh, s)))
check("F(t d_t u) = -(1 + sigma d_sigma) uhat", F(t * sp.diff(u, t)) - (-(uh + s * sp.diff(uh, s))))

# spectral family convention (line 768): e^{i sigma t} (r d_t) e^{-i sigma t} v = -i sigma r v
r = sp.symbols('r', positive=True)
v = sp.Function('v')(r)
check("e^{i s t} (r d_t) e^{-i s t} = -i sigma r",
      sp.exp(sp.I * s * t) * r * sp.diff(sp.exp(-sp.I * s * t) * v, t) - (-sp.I * s * r * v))

# Mellin (lines 850, 862-865, 908-910).  Substituting tau = e^{-y} turns the Mellin integral
# int_0^oo tau^{iz} f(tau) dtau/tau into int_R e^{-i z y} f(e^{-y}) dy, a Gaussian integral for the
# test function below, which sympy evaluates in closed form.
y = sp.symbols('y', real=True)
wy = sp.exp(-y**2)                          # w(tau) = exp(-(log tau)^2), as a function of y = -log tau


def M(fy, z):
    """(M f)(z) = int_0^oo tau^{iz} f dtau/tau, with f given as a function of y = -log tau"""
    return sp.integrate(sp.exp(-sp.I * z * y) * fy, (y, -sp.oo, sp.oo), conds='none')


zz = sp.symbols('zeta', real=True)
# tau d_tau = -d_y
check("M(tau d_tau w) = -i zeta M w", M(-sp.diff(wy, y), zz) - (-sp.I * zz * M(wy, zz)))
beta = sp.Rational(7, 3)
uu = sp.exp(-beta * y) * wy                 # u = tau^beta w
check("(M u)(zeta + i beta) = (M w)(zeta) for u = tau^beta w",
      sp.simplify(M(uu, zz + sp.I * beta) - M(wy, zz)))
# tau^{i sigma} = e^{-i (sigma log 2) t} with t = -log_2 tau
tt = sp.symbols('tt', real=True)
check("tau^{i sigma} with tau = 2^{-t}",
      (sp.powsimp((2**(-tt))**(sp.I * s), force=True).rewrite(sp.exp)
       - sp.exp(-sp.I * s * sp.log(2) * tt)))
# dtau/tau = -(log 2) dt  (orientation reverses, so int_0^oo dtau/tau = log 2 int_R dt)
check("dtau/tau = -(log 2) dt", sp.diff(2**(-tt), tt) / 2**(-tt) + sp.log(2))
# line 850: int varrho^{i sigma} u dvarrho/varrho = int e^{lambda t} v dt, lambda = -i sigma, t = -log varrho
check("varrho^{i sigma} = e^{-i sigma t} = e^{lambda t}, lambda=-i sigma",
      sp.expand_log((sp.exp(-tt))**(sp.I * s), force=True) - sp.exp((-sp.I * s) * tt))
# Re(lambda) = Im(sigma)
sr, si = sp.symbols('s_r s_i', real=True)
check("Re(-i sigma) = Im sigma", sp.re(-sp.I * (sr + sp.I * si)) - si)

# dilation S_c w (xhat) = w(xhat/c) on R^4: ||S_c w|| = c^2 ||w||  (line 835)
c = sp.symbols('c', positive=True)
R = sp.symbols('R', positive=True)
# radial test function, volume element 2 pi^2 R^3 dR on R^4
wf = sp.exp(-R**2)
n2 = sp.integrate(wf**2 * 2 * sp.pi**2 * R**3, (R, 0, sp.oo))
n2S = sp.integrate((wf.subs(R, R / c))**2 * 2 * sp.pi**2 * R**3, (R, 0, sp.oo))
check("||S_c w||^2 = c^4 ||w||^2 on R^4", n2S - c**4 * n2)

# lemma ii-a-3-1 (f): ||f o D^-1||_{H^s(R)} = |det D|^{1/2} || <D^-1 eta>^s fhat ||  (1-D check)
x, eta = sp.symbols('x eta', real=True)
d = sp.symbols('d', positive=True)
fx = sp.exp(-x**2)
fh = sp.sqrt(sp.pi) * sp.exp(-eta**2 / 4)            # int e^{-i x eta} e^{-x^2} dx
gx = fx.subs(x, x / d)                                # f o D^{-1}
gh = sp.integrate(sp.exp(-sp.I * x * eta) * gx, (x, -sp.oo, sp.oo), conds='none')
check("fourier of f o D^-1 = |D| fhat(D eta)", sp.simplify(gh - d * fh.subs(eta, d * eta)))
sexp = 2   # integer s for an exact check
lhs = sp.integrate((1 + eta**2)**sexp * sp.Abs(gh)**2, (eta, -sp.oo, sp.oo))
rhs = d * sp.integrate((1 + (eta / d)**2)**sexp * fh**2, (eta, -sp.oo, sp.oo))
check("||f o D^-1||^2_{H^s} = |det D| ||<D^-1 eta>^s fhat||^2 (s=2)", sp.simplify(lhs - rhs))

# room constants (lines 1148-1167); Lam = Lambda_theta
cc, Lam = sp.symbols('c Lambda', positive=True)
eps = cc / (64 * Lam)
check("c/2 - Lam*eps = 31c/64", cc / 2 - Lam * eps - sp.Rational(31, 64) * cc)
check("31/64 > 1/4", sp.Rational(31, 64) > sp.Rational(1, 4))
check("8 eps = c/(8 Lam)", 8 * eps - cc / (8 * Lam))
check("c/8 - Lam*eps = c/8 - c/64", cc / 8 - Lam * eps - (cc / 8 - cc / 64))
check("c/8 - c/64 = 7c/64 > c/16", sp.Rational(7, 64) > sp.Rational(1, 16))
check("c/8 - Lam * (c/(8 Lam)) = 0 (initial part keeps theta > 0)", cc / 8 - Lam * (cc / (8 * Lam)))

# Sobolev embedding exponent (line 1395-1397): int_{R^5} <z>^{-6} dz finite; dimension 5, radial
z = sp.symbols('z', positive=True)
I5 = sp.integrate((1 + z**2)**(-3) * z**4, (z, 0, sp.oo))
check("int_0^oo (1+z^2)^-3 z^4 dz finite (= 3 pi/16)", I5 - 3 * sp.pi / 16)
# eq ii-a-8-4 on R^4 with d+3: exponent 2|beta|-2d-6 <= -6 < -4
I4 = sp.integrate((1 + z**2)**(-3) * z**3, (z, 0, sp.oo))
check("int_0^oo (1+z^2)^-3 z^3 dz finite (= 1/4)", I4 - sp.Rational(1, 4))
# |dx| = r^4 mu_b on R^4 (mu_b = dr/r dw): r^3 dr = r^4 dr/r
check("|dx| = r^4 |dr/r dw|", r**3 - r**4 / r)

print("ALL OK" if ok_all else "SOME FAILED")
