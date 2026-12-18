"""Check of lem:ii-e-3-1 (the time function F = t_* - kappa x^(2l)) on U_F.

Eb coordinates near scri+: rho_+ = 1/t, x = x'_I, fibre (sigma, xi, eta); rho := 1/sigma,
xihat = rho*xi, etahat = rho*eta.  As the lemma's proof states:
  H_l rho_+ = rho_+ d_sigma l   (so  Hsf t = -t rho d_sigma l),
  H_l x     = x d_xi l          (H_x = -x d_xi),
  Hsf := rho H_l.
We take l = Gbar + d with Gbar = 1/2 xi(xi - 2 sigma) + |eta|^2 + 1/4 x^2 xi^2 and a perturbation
d = -eps x^(2L) eta1^2, which lies in x^(2L) P^[2] (the class the proof allows for eps_P <= 1),
and compute h_F := Hsf F + t rho^2 l and htilde_F := (h_F - t(xihat^2/2 + |etahat|^2 + x^2 xihat^2/4)) / x^(2L).
The lemma claims htilde_F >= kappa*L/2 on U_F = {|xihat| <= 1/2, x <= x_0, 1/2 <= t <= tbar}; U_F puts
no bound on etahat.
"""
import sympy as sp

t, x, sig, xi, e1, e2, e3, eps, kap, L = sp.symbols('t x sigma xi eta1 eta2 eta3 epsilon kappa L',
                                                    positive=True)
xih, eh1 = sp.symbols('xihat etahat1', real=True)
eta2 = e1**2 + e2**2 + e3**2
Gbar = sp.Rational(1, 2)*xi*(xi - 2*sig) + eta2 + sp.Rational(1, 4)*x**2*xi**2
d = -eps*x**(2*L)*e1**2
ell = Gbar + d
rho = 1/sig

H_t = -t*rho*sp.diff(ell, sig)                 # Hsf t_*
H_x = rho*x*sp.diff(ell, xi)                   # Hsf x'_I
F_H = H_t - kap*sp.diff(x**(2*L), x)*H_x       # Hsf F, F = t - kappa x^(2L)

# evaluate at sigma = 1 (degree-0 quantities): xi -> xihat, eta -> etahat
sub = {sig: 1, xi: xih, e1: eh1, e2: 0, e3: 0}
hF = sp.simplify((F_H + t*rho**2*ell).subs(sub))
main = t*(xih**2/2 + eh1**2 + x**2*xih**2/4)
htil = sp.simplify(sp.expand((hF - main)/x**(2*L)))
print("htilde_F =", htil)
expected = 2*kap*L*(1 - xih) - kap*L*x**2*xih - eps*t*eh1**2
print("htilde_F - [2 kappa L (1 - xihat) - kappa L x^2 xihat - eps t etahat1^2] =",
      sp.simplify(htil - expected))

# Concrete point of U_F where the claimed bound fails, for ANY kappa > 0 (exact rationals):
for kv in [sp.Integer(1), sp.Integer(10), sp.Integer(1000)]:
    vals = {L: sp.Rational(1, 2), eps: sp.Rational(1, 10), t: 1, xih: 0, x: sp.Rational(1, 100)}
    # choose etahat1^2 = 30 kappa / eps-units so that eps*t*eta^2 = 3 kappa L * 2
    e_sq = 30*kv
    val = htil.subs(vals).subs({kap: kv, eh1: sp.sqrt(e_sq)})
    bound = kv*vals[L]/2
    print(f"kappa={kv}: htilde_F = {sp.nsimplify(val)}  vs claimed lower bound kappa*L/2 = {bound}:",
          "FAILS" if val < bound else "holds")

# With |etahat| <= 1/2 added to U_F the bound holds for kappa large and x_0 small:
# htilde_F >= 2 kappa L (1/2) - kappa L x0^2 /2 - eps tbar /4 >= kappa L /2 once kappa L/2 >= eps tbar/4 + ...
print("on |xihat|<=1/2, |etahat|<=1/2: htilde_F >= kappa L - kappa L x^2/2 - eps t/4  (min over the box)")

# h_F itself stays a sum of squares for x small: the bad term is absorbed by t*etahat^2:
hF_expr = main + x**(2*L)*htil
coef_eta = sp.expand(hF_expr).coeff(eh1, 2)
print("coefficient of etahat1^2 in h_F:", sp.factor(coef_eta), "(positive for eps x^(2L) < 1)")
