"""RR45 check: prop:class-flat-model (a), (b) and rem:class-leaf-numerics flat values.
Exact integrals with sympy; ring quotient with mpmath. Run: python3 flat_model.py"""
import sympy as sp
import mpmath as mp

rho, eps, t, s, r0 = sp.symbols('rho epsilon t s rho0', positive=True)
ok = True
def check(name, expr):
    global ok
    v = sp.simplify(expr)
    good = (v == 0)
    ok &= bool(good)
    print(f"{'OK ' if good else 'BAD'} {name}: residual {v}")

# (a) Gaussian
u = sp.exp(-rho**2/eps**2)
ur = sp.diff(u, rho)
kap = ur/rho
check("int e^{-2rho^2/eps^2} rho = eps^2/4", sp.integrate(sp.exp(-2*rho**2/eps**2)*rho, (rho, 0, sp.oo)) - eps**2/4)
check("int rho^3 e^{-2rho^2/eps^2} = eps^4/8", sp.integrate(rho**3*sp.exp(-2*rho**2/eps**2), (rho, 0, sp.oo)) - eps**4/8)
K2 = 2*sp.pi*sp.integrate(kap**2*rho, (rho, 0, sp.oo))
G2 = 2*sp.pi*sp.integrate(ur**2*rho, (rho, 0, sp.oo))
check("||kappa||^2 = 2pi/eps^2", K2 - 2*sp.pi/eps**2)
check("||grad u||^2 = pi", G2 - sp.pi)
check("quotient = sqrt2/eps", sp.sqrt(K2/G2) - sp.sqrt(2)/eps)

# (a) rings: I_eps lower bound and R_eps closed form
I0 = sp.integrate(t**2*sp.exp(-2*t**2/eps**2), (t, 0, sp.oo))
check("int_0^inf t^2 e^{-2t^2/eps^2} = sqrt(2pi) eps^3/16", I0 - sp.sqrt(2*sp.pi)*eps**3/16)
Reps = sp.integrate(t**3*sp.exp(-2*t**2/eps**2), (t, r0**2, sp.oo))
check("R_eps closed form", Reps - (eps**2/8)*(2*r0**4 + eps**2)*sp.exp(-2*r0**4/eps**2))
# the two integrals for the rings, numerically, against (8/eps^4) I and (8/eps^4)(rho0^2 I + R)
mp.mp.dps = 30
for R0, E in [(1, mp.mpf('0.3')), (mp.mpf('0.7'), mp.mpf('0.05')), (2, mp.mpf('1.5'))]:
    U = lambda x: mp.exp(-(x**2 - R0**2)**2/E**2)
    Ur = lambda x: -(4*x*(x**2 - R0**2)/E**2)*U(x)
    A = mp.quad(lambda x: Ur(x)**2/x, [0, R0, R0*2, mp.inf])
    B = mp.quad(lambda x: Ur(x)**2*x, [0, R0, R0*2, mp.inf])
    I = mp.quad(lambda x: x**2*mp.exp(-2*x**2/E**2), [-R0**2, 0, mp.inf])
    Rr = (E**2/8)*(2*R0**4 + E**2)*mp.exp(-2*R0**4/E**2)
    q = mp.sqrt(A/B)
    good = abs(A - 8/E**4*I) < 1e-20*abs(A) and abs(B - 8/E**4*(R0**2*I + Rr)) < 1e-20*abs(B) and q <= 1/mp.mpf(R0)
    ok &= bool(good)
    print(f"{'OK ' if good else 'BAD'} rings rho0={R0}, eps={E}: L2 quotient {mp.nstr(q, 12)} <= 1/rho0 = {mp.nstr(1/mp.mpf(R0), 12)}")
# tends to 1/rho0
R0 = 1
for E in [mp.mpf('0.1'), mp.mpf('0.01'), mp.mpf('0.001')]:
    I = mp.quad(lambda x: x**2*mp.exp(-2*x**2/E**2), [-R0**2, 0, mp.inf])
    Rr = (E**2/8)*(2*R0**4 + E**2)*mp.exp(-2*R0**4/E**2)
    print(f"    eps={E}: quotient^2 * rho0^2 = {mp.nstr(I/(R0**2*I + Rr)*R0**2, 15)}")

# (b) Gaussian: ell, A ell = kappa, ||sigma_pl|| = ||ell||, ||ell||^2 = 4pi/eps^2
ell = sp.simplify(sp.diff(u, rho, 2) + ur/rho)
check("ell = (4/eps^2)(rho^2/eps^2 - 1) u", ell - (4/eps**2)*(rho**2/eps**2 - 1)*u)
Aell = sp.integrate((t*ell.subs(rho, t)), (t, 0, rho))/rho**2
check("A ell = kappa", Aell - kap)
check("int (t-1)^2 e^{-2t} = 1/4", sp.integrate((t-1)**2*sp.exp(-2*t), (t, 0, sp.oo)) - sp.Rational(1, 4))
L2 = 2*sp.pi*sp.integrate(ell**2*rho, (rho, 0, sp.oo))
check("||ell||^2 = 4pi/eps^2", L2 - 4*sp.pi/eps**2)
sig = sp.diff(u, rho, 2) - ur/rho
S2 = 2*sp.pi*sp.integrate(sig**2*rho, (rho, 0, sp.oo))
check("||sigma_pl||^2 = ||ell||^2", S2 - L2)
check("||A ell||^2 = ||ell||^2/2", K2 - L2/2)
check("sigma_pl = ell - 2 A ell", sig - (ell - 2*kap))

# H^1 seminorm ratio of A ell to ell for the Gaussian is below 1/2 (bound 1/(j+1))
dA = sp.diff(kap, rho); dl = sp.diff(ell, rho)
r1 = sp.simplify(sp.integrate(dA**2*rho, (rho, 0, sp.oo))/sp.integrate(dl**2*rho, (rho, 0, sp.oo)))
print(f"{'OK ' if r1 <= sp.Rational(1,4) else 'BAD'} |A ell|_H1^2/|ell|_H1^2 = {r1} <= 1/4")
ok &= bool(r1 <= sp.Rational(1, 4))

# rem:class-leaf-numerics flat values for h = eps^2 exp(-r^2/eps^2):
h = eps**2*sp.exp(-rho**2/eps**2)
hp = sp.diff(h, rho); hpp = sp.diff(h, rho, 2)
dH = -(hpp + hp/rho)                 # flat linearised mean curvature
dsig = sp.Rational(1, 2)*(-hpp + hp/rho)  # sigma_L = (k_r - k_phi)/2, k_r = -h'', k_phi = -h'/r
q0 = sp.sqrt(sp.integrate(dsig**2*rho, (rho, 0, sp.oo))/sp.integrate(dH**2*rho, (rho, 0, sp.oo)))
q1 = sp.sqrt(sp.integrate(sp.diff(dsig, rho)**2*rho, (rho, 0, sp.oo))/sp.integrate(sp.diff(dH, rho)**2*rho, (rho, 0, sp.oo)))
check("flat |dsigma|/|dH| = 1/2", sp.simplify(q0) - sp.Rational(1, 2))
check("flat |d_r dsigma|/|d_r dH| = 1/(2 sqrt3)", sp.simplify(q1) - 1/(2*sp.sqrt(3)))
print("    1/(2 sqrt3) =", sp.N(1/(2*sp.sqrt(3)), 8))
qk = sp.sqrt(sp.integrate((hp/rho)**2*rho, (rho, 0, sp.oo))/sp.integrate(hp**2*rho, (rho, 0, sp.oo)))
check("flat |k_phi|/|h'| = sqrt2/eps", sp.simplify(qk) - sp.sqrt(2)/eps)
print("    sqrt2/eps at eps = 0.2, 0.1, 0.05, 0.025:", [round(float(sp.sqrt(2)/e), 2) for e in (0.2, 0.1, 0.05, 0.025)])
print("ALL OK" if ok else "SOME CHECK FAILED")
