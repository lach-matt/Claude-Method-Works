"""RR04 check 4n: negative controls for c04 (each perturbed identity must FAIL the same normalisation).
Run: python3 c04n_negative_controls.py
"""
import sympy as sp
t = sp.symbols('t', real=True)
DPSI = sp.Function('dpsi')
_R, _Xi, _E = sp.symbols('R_ Xi_ E_', positive=True)
def normal(expr):
    expr = expr.replace(lambda e: isinstance(e, sp.Subs), lambda e: DPSI(e.point[0]))
    expr = expr.subs({sp.Function('rho')(t): _R, sp.Function('xi')(t): _Xi, sp.Function('eta2')(t): _E})
    return sp.simplify(sp.powsimp(sp.expand(sp.powsimp(sp.expand(expr), force=True)), force=True))
kap, eps, cR, cS, r1, phat = sp.symbols('kappa epsilon c_R c_Sigma r1 phat', real=True)
rho, xi, e2 = sp.Function('rho')(t), sp.Function('xi')(t), sp.Function('eta2')(t)
psi = sp.Function('psi')
phi2 = (1 + eps/rho)**(-2*kap); theta = (eps/rho)/(1 + eps/rho)
s = sp.Symbol('s', positive=True)
s0v = s
dR = {sp.Derivative(rho, t): -2*(s0v + xi)*rho, sp.Derivative(xi, t): 2*e2, sp.Derivative(e2, t): -4*(s0v + xi)*e2}
g = 2*s0v*xi + xi**2 + e2; q = (xi + 2*s0v)**2 + e2
a2 = rho**(-2*r1 - 1)*phi2*psi(cS*g**2)**2*psi(cR*q)**2
lhs = rho**(2*r1)*(rho*sp.diff(a2, t).subs(dR) + 2*rho*a2*phat)
Q = (2*(r1 - kap*theta) + 1)*(-2*(s0v + xi)) - 2*phat
for coef, expect in ((8, True), (4, False), (16, False)):
    rhs = -phi2*psi(cS*g**2)**2*(psi(cR*q)**2*Q - coef*s*cR*e2*psi(cR*q)*DPSI(cR*q))
    ok = normal(lhs - rhs) == 0
    assert ok == expect, coef
    print('R_in cut-off coefficient', coef, '->', 'identity holds' if ok else 'fails (as expected)')
# regulariser sign: s'_eps := s' + kappa theta must fail
Q2 = (2*(r1 + kap*theta) + 1)*(-2*(s0v + xi)) - 2*phat
rhs = -phi2*psi(cS*g**2)**2*(psi(cR*q)**2*Q2 - 8*s*cR*e2*psi(cR*q)*DPSI(cR*q))
assert normal(lhs - rhs) != 0
print("r'_eps = r' + kappa theta fails (as expected)")
# H q with 2 s0 instead of 4 s0 must fail
assert normal(sp.diff(q, t).subs(dR) - 2*s0v*e2) != 0
print('H q = 2 s0 |eta|^2 fails (as expected)')
