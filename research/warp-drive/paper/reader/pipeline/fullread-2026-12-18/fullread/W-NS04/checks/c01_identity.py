"""W-NS04 c01: the commutant identity of prop:ii-a1-5-3 with the Hadamard split, exactly (sympy).

Model: D is the forward field H_f acting as a derivation, with D z = 1, D psi_y = 0, D rho = rho*R (R generic),
D k = F (the order's derivative). abar := rho^(-k) phi_eps exp(-Cz z) chi_s(z) chi_e(z) psi_y, phi_eps = (1+eps/rho)^(-kap).
A: D(abar^2) equals the printed bracket with Q_eps = 2Cz + 2 k_eps R + 2 F log rho, k_eps = k - kap*theta_eps.
B: with F = f + g*lhat, lhat = rho^m * ell, mu = rho^(1-m):
   mu*D(abar^2) - mu*[bracket with f in place of F] = abar^2 * ups * ell,  ups = 2 g rho log(1/rho).
Controls: B fails for ups' = 2 g rho^m log(1/rho) (the order 2k - m + delta of the referee's sketch) unless m = 1,
and fails if mu is dropped; A fails if the sign of the log term is flipped.
"""
import sympy as sp

z, eps, kap, Cz, m = sp.symbols('z epsilon kappa C_z m', real=True)
rho = sp.symbols('rho', positive=True)
# abstract values at a point, and their D-derivatives
k, F, R, f, g, ell = sp.symbols('k F R f g ell', real=True)
psiy = sp.symbols('psi_y', positive=True)
chis = sp.Function('chi_s')(z); chie = sp.Function('chi_e')(z)

# D acting on an expression built from z, rho, k, psiy, with D z = 1, D rho = rho*R, D k = F, D psiy = 0
def D(expr):
    return (sp.diff(expr, z) * 1 + sp.diff(expr, rho) * rho * R + sp.diff(expr, k) * F + sp.diff(expr, psiy) * 0)

phi = (1 + eps / rho) ** (-kap)
abar = rho ** (-k) * phi * sp.exp(-Cz * z) * chis * chie * psiy
theta = (eps / rho) / (1 + eps / rho)
keps = k - kap * theta
def bracket(Fv):
    Q = 2 * Cz + 2 * keps * R + 2 * Fv * sp.log(rho)
    return rho ** (-2 * k) * phi ** 2 * psiy ** 2 * sp.exp(-2 * Cz * z) * (
        -chis ** 2 * chie ** 2 * Q + chie ** 2 * sp.diff(chis ** 2, z) + chis ** 2 * sp.diff(chie ** 2, z))

res = []
def chk(name, cond):
    res.append((name, bool(cond))); print(('PASS' if cond else 'FAIL'), name)

# Work with D(abar^2)/abar^2 = D(log abar^2), which is exact and avoids power simplification.
L2 = sp.expand_log(sp.log(abar ** 2), force=True)
dlog = sp.simplify(D(L2))
def bracket_over(Fv, sgn=1):
    Q = 2 * Cz + 2 * keps * R + sgn * 2 * Fv * sp.log(rho)
    return -Q + sp.diff(chis ** 2, z) / chis ** 2 + sp.diff(chie ** 2, z) / chie ** 2
# consistency: bracket(F) / abar^2 equals bracket_over(F) exactly (the prefactor is abar^2)
pref = rho ** (-2 * k) * phi ** 2 * psiy ** 2 * sp.exp(-2 * Cz * z) * chis ** 2 * chie ** 2
chk('A0 prefactor of the bracket is abar^2', sp.simplify(sp.powsimp(pref / abar ** 2, force=True)) == 1)
chk('A1 D(abar^2) equals the printed bracket (eq. after the commutant)', sp.simplify(dlog - bracket_over(F)) == 0)
chk('A2 control: flipped log sign does not match', sp.simplify(dlog - bracket_over(F, -1)) != 0)

lhat = rho ** m * ell
mu = rho ** (1 - m)
Fsplit = f + g * lhat
ups = 2 * g * rho * sp.log(1 / rho)
# mu*D(abar^2) - mu*[bracket with f] - abar^2*ups*ell, divided by abar^2:
expr = mu * dlog.subs(F, Fsplit) - mu * bracket_over(f) - ups * ell
chk('B1 mu*H_f(abar^2) = [bracket with f] + abar^2*ups*ell, ups = 2 g rho log(1/rho)',
    sp.simplify(sp.expand_log(sp.expand(expr), force=True)) == 0)
s = sp.symbols('s', real=True)
kk = s - (m - 1) / 2
chk('B2 order of q_eps: 2k - 1 = 2s - m', sp.simplify((2 * kk - 1) - (2 * s - m)) == 0)
chk('B3 order of q_eps*ell: 2s - m + m = 2s', sp.simplify((2 * s - m) + m - 2 * s) == 0)
ups_bad = 2 * g * rho ** m * sp.log(1 / rho)
e_bad = sp.simplify(sp.expand_log(sp.expand(mu * dlog.subs(F, Fsplit) - mu * bracket_over(f) - ups_bad * ell), force=True))
chk('B4 control: ups with rho^m (order 2k - m + delta) fails for generic m', e_bad != 0)
chk('B5 control: ... and agrees only at m = 1', sp.simplify(e_bad.subs(m, 1)) == 0)
e_nomu = sp.simplify(sp.expand_log(sp.expand(dlog.subs(F, Fsplit) - bracket_over(f) - ups * ell), force=True))
chk('B6 control: dropping mu breaks the identity for generic m', e_nomu != 0)
lam = 2 * f * sp.log(rho)
chk('B7 lambda = 2 f log rho >= 0 at f = -1/3, rho = 1/7', lam.subs({f: sp.Rational(-1, 3), rho: sp.Rational(1, 7)}) > 0)
chk('B8 control: lambda < 0 at f = +1/3, rho = 1/7 (sign of f fails)',
    lam.subs({f: sp.Rational(1, 3), rho: sp.Rational(1, 7)}) < 0)
n_fail = sum(1 for _, ok in res if not ok)
print(f'{len(res) - n_fail} PASS, {n_fail} FAIL')
raise SystemExit(1 if n_fail else 0)
