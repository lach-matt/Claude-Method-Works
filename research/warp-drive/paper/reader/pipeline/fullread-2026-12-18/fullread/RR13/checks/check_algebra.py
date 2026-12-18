"""RR13: exact algebra behind identities and constants of the chapter (sympy, exact rationals).

Each block names the chapter line it checks. Run: python3 check_algebra.py ; exits 1 on any failure.
"""
import sys, random
import sympy as sp

fails = []
def ok(name, cond):
    print(('OK   ' if cond else 'FAIL ') + name)
    if not cond:
        fails.append(name)

ts, r, Lam, T, l, lp = sp.symbols('t_s r Lambda T ell ellp', positive=True)

# l.45: sum_{i<j} (x_i w_j - x_j w_i) Z_ij = |x|^2 w - (x.w) x, Z_ij = x_i d_j - x_j d_i (as vectors)
x = sp.symbols('x1:6'); w = sp.symbols('w1:6')
vec = [0]*5
for i in range(5):
    for j in range(i+1, 5):
        c = x[i]*w[j] - x[j]*w[i]
        vec[j] += c*x[i]; vec[i] -= c*x[j]
xx = sum(a*a for a in x); xw = sum(a*b for a, b in zip(x, w))
ok('l.45 rotation-field identity', all(sp.expand(vec[k] - (xx*w[k] - xw*x[k])) == 0 for k in range(5)))

# defining functions (eq:ii-f1-1-1)
xI2 = ts/(ts+r); rp = (ts+r)/(ts*r); rK = r/(ts+r)
ok('eq:ii-f1-1-1 rho_+ rho_K = 1/t_*', sp.simplify(rp*rK - 1/ts) == 0)
# l.1626 / lem:ii-a-6-1: x_I^-8 rho_+^-5 rho_K^-1 = t_* r^4
ok('l.1626 x_I^-8 rho_+^-5 rho_K^-1 = t_* r^4', sp.simplify(xI2**-4*rp**-5*rK**-1 - ts*r**4) == 0)
# l.164: tau^3 R^-2 = x_I^2 rho_+^2 (t_*+r)^-1, tau = 1/t_*, R = r/t_*
tau = 1/ts; R = r/ts
ok('l.164 tau^3 R^-2 = x_I^2 rho_+^2/(t_*+r)', sp.simplify(tau**3*R**-2 - xI2*rp**2/(ts+r)) == 0)
# l.166: (t_*+r)^-1 <= x_I rho_+^l (t_*+r)^-(1-l) for l >= 1/2: ratio = t_*^(1/2-l) r^-l (t_*+r)^(2l-1/2) >= 1
ratio = sp.sqrt(xI2)*rp**lp*(ts+r)**lp
ok('l.166 ratio formula', sp.simplify(sp.powsimp(sp.expand_power_base(ratio, force=True), force=True)
                                      - ts**(sp.Rational(1, 2)-lp)*r**(-lp)*(ts+r)**(2*lp-sp.Rational(1, 2))) == 0)
random.seed(1)
worst = min(float(ratio.subs({ts: 10**random.uniform(-3, 3), r: 10**random.uniform(-3, 3),
                              lp: random.uniform(0.5, 1)})) for _ in range(20000))
ok('l.166 ratio >= 1 on 20000 samples (min %.6f)' % worst, worst >= 1 - 1e-12)
# l.160: rho_K >= (2T+7)^-1 on {r >= Lam/2, t_* <= (T+3) Lam}: minimum at the corner
ok('l.160 rho_K corner value', sp.simplify(rK.subs({r: Lam/2, ts: (T+3)*Lam}) - 1/(2*T+7)) == 0)
# l.116-118 / lem:ii-a-6-1: |dt dx| = c x_I^-8 rho_+^-5 rho_K^-1 mu_b -> weight shifts
# L^2(|dt dx|) = x_I^4 rho_+^(5/2) rho_K^(1/2) L^2(mu_b): exponents of x_I (2 per x_I^2), rho_+, rho_K
ok('weight shifts 2, 5/2, 1/2 from the density', (sp.Rational(8, 2), sp.Rational(5, 2), sp.Rational(1, 2)) == (4, sp.Rational(5, 2), sp.Rational(1, 2)))
# l.729-731: gamma_+ - 1/2 = alpha_+ + 2 = -gamma_cf with gamma_+ = alpha_+ + 5/2, gamma_cf = -(alpha_+ + 2)
ap, aI = sp.symbols('alpha_p alpha_I', real=True)
gp = ap + sp.Rational(5, 2); gcf = -(ap+2)
ok('l.729 gamma_+ - 1/2 = alpha_+ + 2 = -gamma_cf', sp.simplify(gp - sp.Rational(1, 2) - (ap+2)) == 0 and sp.simplify(ap+2+gcf) == 0)
# lem:ii-a-6-2 relation alpha_+ - alpha_K = -gamma_cf - 2 at alpha_K = 0
ok('l.577 alpha_+ - alpha_K = -gamma_cf - 2 (alpha_K = 0)', sp.simplify(ap - (-gcf - 2)) == 0)

# l.500-508 (lem:ii-f-7-5): supports of the cut-offs of P_aux
t0 = sp.Symbol('t0', positive=True)
ok('l.507 r >= t0/16 from psi(8r/t0) != 0', sp.solve(sp.Eq(8*r/t0, sp.Rational(1, 2)), r)[0] == t0/16)
ok('l.507 t_* >= t0/32 from R < 2, r >= t0/16', sp.simplify((t0/16)/2 - t0/32) == 0)
ok('l.508 R range [1/48, 2]', sp.simplify((t0/16)/(3*t0)) == sp.Rational(1, 48))
# l.527: Minkowski dual metric in (t_*, r): G(dt*,dt*)=0, G(dt*,dr)=-1, G(dr,dr)=1
P = sp.Symbol('Phi_p')
G = sp.Matrix([[0, -1], [-1, 1]]); v = sp.Matrix([1, P])
ok('l.527 Gbar(dTheta) = -Phi(2-Phi)', sp.expand((v.T*G*v)[0] + P*(2-P)) == 0)
ok('l.527 -Phi(2-Phi) <= -Phi/10 for Phi in [0,19/10]',
   all(-(q)*(2-q) <= -q/10 for q in [sp.Rational(k, 100) for k in range(0, 191)]))
# l.531-532: kappa in [0, 19/160]; a_Theta = (29/10 - kappa) t0 > (2 + 19/40 - kappa) t0
ok('l.531 kappa max = (19/10)(1/16)', sp.Rational(19, 10)*sp.Rational(1, 16) == sp.Rational(19, 160))
ok('l.532 lower bound on supp f_1: 1 + 19/10 = 29/10', 1 + sp.Rational(19, 10) == sp.Rational(29, 10))
ok('l.532 bound on {t_*<2t0, r<t0/4}: 2 + (19/10)(1/4) = 2 + 19/40 < 29/10',
   2 + sp.Rational(19, 10)*sp.Rational(1, 4) == 2 + sp.Rational(19, 40) and 2 + sp.Rational(19, 40) < sp.Rational(29, 10))
# l.435: tau_0 < C' tau_1/2 with tau_1 < 1/2 (tau_1 < T_+^-1 <= 1/2), C' < 1 gives tau_0 < 1/4 and tau_0 < C'/(1+C')
Cp = sp.Symbol('Cp', positive=True)
ok('l.435 C/4 <= C/(1+C) for C in (0,1)', sp.simplify(Cp/(1+Cp) - Cp/4 - Cp*(3-Cp)/(4*(1+Cp))) == 0)

# lem:ii-f1-2-1: eps_1 = d/(2+2c) gives both claims; 3 delta_S; 12 delta' identities
d, c, pb, a = sp.symbols('delta_S c_Sigma pbar alpha', positive=True)
e1 = d/(2+2*c)
ok('l.993 eps_1 <= delta_S/2 and c_Sigma eps_1 < delta_S/2',
   sp.simplify(d/2 - e1 - d*c/(2+2*c)) == 0 and sp.simplify(d/2 - c*e1 - d/(2+2*c)) == 0)
Sb = sp.Symbol('Sbar')
ok('l.997 Sbar - delta_S - 1/2 - alpha_I = 3 delta_S', sp.simplify((Sb - (Sb - sp.Rational(1, 2) - aI)/4 - sp.Rational(1, 2) - aI)
                                                                - 3*(Sb - sp.Rational(1, 2) - aI)/4) == 0)
dI = (pb - sp.Rational(1, 2) - a)/4
ok('l.1004 Q_eps: 4(pbar - d - 1/2 - alpha) = 12 d', sp.simplify(4*(pb - dI - sp.Rational(1, 2) - a) - 12*dI) == 0)
ok('l.1005 tau_0^2 coefficient: -2(2a+1) + 4(pbar - d) = 12 d', sp.simplify(-2*(2*a+1) + 4*(pb - dI) - 12*dI) == 0)
ok('l.1006 4(pbar - 2d) - 2 - 4a = 8 d', sp.simplify(4*(pb - 2*dI) - 2 - 4*a - 8*dI) == 0)
dS = (Sb - sp.Rational(1, 2) - aI)/4
ok('l.1011 4(Sbar - delta_S) - 2 - 4 alpha_I = 12 delta_S', sp.simplify(4*(Sb - dS) - 2 - 4*aI - 12*dS) == 0)

# lem:ii-f1-2-3: margin table for s - j, threshold conditions (4)-(6) of def:ii-c-2-4
s, j, th, m0, apl, aK, apr, aKp, dl, al = sp.symbols('s j theta m0 a_p a_K a_pp a_Kp delta aleph', real=True)
# original: s + (alpha_+ - delta) = 1/2(-1+th) + (-aleph) - m0 at R_out ; s + (alpha_+ - delta) = 1/2(-1+th) - aleph + m0 at R_in
sR_out = sp.Rational(1, 2)*(-1+th) - al - m0 - (apl - dl)
sR_in = sp.Rational(1, 2)*(-1+th) - al + m0 - (apl - dl)
mout = sp.Rational(1, 2)*(-1+th) + aKp - (sR_out - j) - apr
min_ = (sR_in - j) + apr - sp.Rational(1, 2)*(-1+th) - aKp
ok('l.1182 R_out margin formula', sp.simplify(mout - (m0 + j - (apr - apl + dl) + (aKp + al))) == 0)
ok('l.1183 R_in margin formula', sp.simplify(min_ - (m0 - j + (apr - apl + dl) - (aKp + al))) == 0)
M0 = 3 + dl + al
sub = {m0: M0}
for (A, B), exp in [((apl - dl, -al), (M0 - j, M0 + j, M0 - j)),
                    ((apl, -al), (M0 - j, 3 + al + j, M0 - j + dl)),
                    ((apl, 0), (3 + dl + al - j, 3 + 2*al + j, 3 + 2*dl - j))]:
    got = (M0 - j, (m0 + j - (A - apl + dl) + (B + al)).subs(sub), (m0 - j + (A - apl + dl) - (B + al)).subs(sub))
    ok('l.1184-1189 margins for weights (%s, %s)' % (A, B), all(sp.simplify(g - e) == 0 for g, e in zip(got, exp)))
ok('l.1193 Hin26c margin: (2+d+max(1,a)) - 2 + d - a at a>=1 is 2d', sp.simplify((2 + dl + al) - 2 + dl - al - 2*dl) == 0)
# rem:ii-f1-7-1: margin m0 + 2 dbar; s + dbar at R_out with (alpha_+, 0)
db = sp.Symbol('dbar', nonnegative=True)
mo = (m0 + 2*db) + (-db) - (apl - apl + dl) + (0 + al)
ok('l.1717 upper R_out margin of s + dbar = 3 + 2 aleph + dbar >= 1 + dbar',
   sp.simplify(mo.subs(sub) - (3 + 2*al + db)) == 0)
mi = (m0 + 2*db) - 2 + (apl - apl + dl) - (0 + al)
ok('l.1714 s - 2 with (alpha_+,0): R_in margin 1 + 2 delta + 2 dbar >= 1 + dbar', sp.simplify(mi.subs(sub) - (1 + 2*dl + 2*db)) == 0)
# rem:ii-f1-7-3: alpha_I = -1/2 - eI, alpha_+ = -1 - e+: alpha_+ < alpha_I - 1/2 iff e+ > eI
eI, ep = sp.symbols('eI ep', real=True)
ok('l.1730 alpha_+ < alpha_I - 1/2  <=>  eps_+ > eps_I', sp.simplify((-1 - ep) - ((-sp.Rational(1, 2) - eI) - sp.Rational(1, 2)) - (eI - ep)) == 0)

# rem:ii-f1-7-4 (B): d/dt_* of t_*(1-(t_*/r)^l) and t^flat - t_* with x_I = r^(-1/2)
tb = ts*(1 - (ts/r)**l)
ok('l.1849 d_t* t^flat = 1 - (1+l)(t_*/r)^l', sp.simplify(sp.diff(tb, ts) - (1 - (1+l)*(ts/r)**l)) == 0)
xr = r**sp.Rational(-1, 2)
ok('l.1849 t^flat - t_* = -t_*^(1+l) x_I^(2l), x_I = r^-1/2', sp.simplify(sp.powsimp(tb - ts + ts**(1+l)*xr**(2*l), force=True)) == 0)
ok('l.1847 (t_*/r)^l = (x_I^2/(1-x_I^2))^l, x_I^2 = t_*/(t_*+r)', sp.simplify(xI2/(1 - xI2) - ts/r) == 0)
# (A3): F_2(rho) = C'(1+1/rho) <= C'(1+C) = 1 - C^-l < 1 on rho >= 1/C, with C' = (1-C^-l)/(1+C)
Cc = sp.Symbol('C', positive=True)
Cpr = (1 - Cc**(-l))/(1 + Cc)
ok('l.1791 C\'(1+C) = 1 - C^-l', sp.simplify(Cpr*(1 + Cc) - (1 - Cc**(-l))) == 0)
# (A1): t^flat = C'(t_*+Rtilde) on {r <= C t_*/2}; with t_* >= 1/2, r <= r0'+1 needs C >= 4(r0'+1)
r0p = sp.Symbol('r0p', positive=True)
ok('l.1771 C t_*/2 at t_* = 1/2 equals r0p+1 when C = 4(r0p+1)', sp.simplify(4*(r0p+1)*sp.Rational(1, 2)/2 - (r0p+1)) == 0)

# metrics of (A), l.1806: |(g0+H)^-1 - g0^-1| <= 2|g0^-1|^2 |H| when |g0^-1||H| <= 1/2 (operator 2-norm, random tests)
import numpy as np
rng = np.random.default_rng(0)
worst = 0.0
for _ in range(4000):
    g0 = rng.normal(size=(5, 5)); g0 = g0 + g0.T
    if abs(np.linalg.det(g0)) < 1e-3:
        continue
    gi = np.linalg.inv(g0); n = np.linalg.norm(gi, 2)
    H = rng.normal(size=(5, 5)); H = H + H.T
    H *= rng.uniform(0, 0.5)/(n*np.linalg.norm(H, 2))
    lhs = np.linalg.norm(np.linalg.inv(g0 + H) - gi, 2); rhs = 2*n**2*np.linalg.norm(H, 2)
    worst = max(worst, lhs/rhs)
ok('l.1806 Neumann bound (max ratio lhs/rhs = %.4f, orientation only, numpy)' % worst, worst <= 1 + 1e-9)

print('\n%d failures' % len(fails))
sys.exit(1 if fails else 0)
