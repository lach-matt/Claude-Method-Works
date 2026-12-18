# RR51 check 2: lem:margins-gamma-form (eq:margins-gamma-form), Gamma/E^2 from the definitions of thm:charge-identity
# with kappa0, Y0 of lem:racz-split-formulas (b), vacuum, psi = psi(tau0 + R). sympy, exact.
import sympy as sp
R, mu = sp.symbols('R mu', positive=True)
psi = sp.Function('psi')(R)
F = sp.Function('F')(R)
q = sp.exp(psi); f = 1 - mu/R**2; fp = sp.diff(f, R)
W = q*f
G = q*(2 - W)
Nk = (q*fp/2)*(W - 3) - sp.diff(psi, R)
Nl = (2/q - f)**sp.Rational(-1, 2)
kap0 = -Nk/(q*(2 - W)*sp.sqrt(2/q - f))
Y0 = (W - 1)/(q*R*sp.sqrt(2/q - f))
bK = sp.simplify(-kap0/(3*Y0))
print('beta_K form   :', sp.simplify(bK - R*Nk/(3*(2 - W)*(W - 1))))
a = -3*(1 - bK)/R
E = sp.exp(F)
nu = R**3
def fixE(e):
    return e.subs(sp.Derivative(F, (R, 2)), sp.diff(a, R)).subs(sp.Derivative(F, R), a)
P = fixE(8*nu*E**2*R/G - sp.diff(2*nu*E*R/sp.sqrt(G), R)*R*E/sp.sqrt(G))
Gam = fixE(4*nu*E**2 - sp.diff(P, R))
ratio = sp.simplify(Gam/E**2)
m = mu/R**2; u = 1 - q
n0 = m**3 - 2*m*(2*m**2 - m + 1)*u + (2*m + 1)*(3*m**2 - 5*m + 4)*u**2 - 4*m*(m - 1)**2*u**3 + (m - 1)**3*u**4
A0 = 4*R**3*n0/(q*(2 - W)*(1 - W)**2)
A1 = 2*R**4*(m*(5 - m) - (1 - m)*(7 + m)*u)/((2 - W)*(1 - W)**2)
A2 = 2*R**5*(1 - m)*(1 + 2*W)/((2 - W)*(1 - W)**2)
A3 = 2*R**5*(1 - m)/((2 - W)*(1 - W))
p1 = sp.diff(psi, R); p2 = sp.diff(psi, R, 2)
closed = A0 + A1*p1 + A2*p1**2 + A3*p2
# compare with psi, psi', psi'' as independent symbols
s0, s1, s2 = sp.symbols('s0 s1 s2')
def tosym(e):
    return e.subs(sp.Derivative(psi, (R, 2)), s2).subs(sp.Derivative(psi, R), s1).subs(psi, s0)
diff = sp.simplify(sp.together(tosym(ratio) - tosym(closed)))
print('gamma-form residual:', diff)
# numerical spot check at random point
import random
for _ in range(3):
    vals = {s0: sp.Rational(random.randint(-50, 50), 100), s1: sp.Rational(random.randint(-50, 50), 100),
            s2: sp.Rational(random.randint(-50, 50), 100), R: sp.Rational(random.randint(70, 190), 100),
            mu: sp.Rational(random.randint(70, 110), 100)}
    print(' spot:', sp.N(tosym(ratio).subs(vals), 20), sp.N(tosym(closed).subs(vals), 20))
