# RR51 check 8: prop:bg-region-three-end (b): Gamma/E^2 >= 10.40 on the box, from the printed Phi~ values, the
# stated derivative bounds and epsilons; arb ball arithmetic (python-flint). Also eq:bg-psi3's Psi_2 formula (sympy).
import sympy as sp
from flint import arb, ctx
ctx.prec = 100
# symbolic: psi_III'' = a D(psi_III') with D the total rho-derivative
rho, mu3 = sp.symbols('rho mu3', positive=True)
P0, P1, P2, P3, P4 = sp.symbols('P0 P1 P2 P3 P4')
f1 = 1 - sp.Rational(3, 2)/rho**2; a = f1/2; ap = sp.diff(a, rho); app = sp.diff(a, rho, 2)
h3 = lambda X: 1/(X**3 - mu3*X)
h3p = -(3*P0**2 - mu3)*h3(P0)**2
Psi0 = sp.log(P1) + sp.log(f1) - sp.log(1 - mu3/P0**2)
def D(e):
    return sp.diff(e, rho) + sp.diff(e, P0)*P1 + sp.diff(e, P1)*P2 + sp.diff(e, P2)*P3 + sp.diff(e, P3)*P4
Psi1 = a*D(Psi0)
print('Psi_1 written form :', sp.simplify(Psi1 - (a*P2/P1 + ap - 2*mu3*a*P1*h3(P0))))
Psi2 = a*D(Psi1)
Psi2w = a*(ap*P2/P1 + a*(P3/P1 - (P2/P1)**2) + app - 2*mu3*(ap*P1*h3(P0) + a*P2*h3(P0) + a*P1**2*h3p))
print('Psi_2 written form :', sp.simplify(Psi2 - Psi2w))
print("a', a'' :", sp.simplify(ap - sp.Rational(3, 2)/rho**3), sp.simplify(app + sp.Rational(9, 2)/rho**4))
# numeric box
def iv(lo, hi): lo = arb(lo); hi = arb(hi); return arb((lo + hi)/2, (hi - lo)/2)
h = arb('1.5e-4')
mid = [arb('1.8613729013'), arb('0.8111250646'), arb('0.2026504300'), arb('-0.2475621243')]
sup = [arb('0.9442'), arb('0.344'), arb('0.376'), arb('0.3182')]
eps = [arb('8.69e-7'), arb('1.68e-6'), arb('6.10e-6'), arb('3.65e-5')]
Ph = [mid[j] + arb(0, 1)*(arb('1e-10') + h*sup[j] + eps[j]) for j in range(4)]
r = iv('2.7734', '2.7737'); m3 = iv('0.82211214', '0.82211297'); R = iv('1.861', '1.861441')
f1 = 1 - arb(3)/(2*r**2); a = f1/2; ap = arb(3)/(2*r**3); app = -arb(9)/(2*r**4)
f3 = 1 - m3/Ph[0]**2
H3 = 1/(Ph[0]**3 - m3*Ph[0]); H3p = -(3*Ph[0]**2 - m3)*H3**2
ps0 = Ph[1].log() + f1.log() - f3.log()
ps1 = a*Ph[2]/Ph[1] + ap - 2*m3*a*Ph[1]*H3
ps2 = a*(ap*Ph[2]/Ph[1] + a*(Ph[3]/Ph[1] - (Ph[2]/Ph[1])**2) + app - 2*m3*(ap*Ph[1]*H3 + a*Ph[2]*H3 + a*Ph[1]**2*H3p))
q = ps0.exp(); u = 1 - q; m = m3/R**2; W = q*(1 - m)
n0 = m**3 - 2*m*(2*m**2 - m + 1)*u + (2*m + 1)*(3*m**2 - 5*m + 4)*u**2 - 4*m*(m - 1)**2*u**3 + (m - 1)**3*u**4
A0 = 4*R**3*n0/(q*(2 - W)*(1 - W)**2)
A1 = 2*R**4*(m*(5 - m) - (1 - m)*(7 + m)*u)/((2 - W)*(1 - W)**2)
A2 = 2*R**5*(1 - m)*(1 + 2*W)/((2 - W)*(1 - W)**2)
A3 = 2*R**5*(1 - m)/((2 - W)*(1 - W))
G = A0 + A1*ps1 + A2*ps1**2 + A3*ps2
print('psi_III box:', ps0, ps1, ps2)
print('W box:', W, '  Gamma/E^2 box:', G, '  lower =', G.lower())
