"""Chapter 9 (construction from past null infinity): exact checks of the identities and the arithmetic.
sympy, exact; each block prints ok/MISMATCH, and negative controls must fail. Usage: python3 ch9_checks.py"""
import sympy as sp

ok_all = True


def check(name, expr, want_zero=True):
    global ok_all
    e = sp.simplify(sp.powsimp(sp.expand(expr), force=True))
    good = (e == 0) if want_zero else (e != 0)
    ok_all &= bool(good)
    print(('ok      ' if good else 'MISMATCH') + '  ' + name + ('' if good else '   residual: ' + str(e)))


tau, rho, v, r, t, lam, c = sp.symbols('tau rho v r t lam c', real=True)
r = sp.Symbol('r', positive=True)  # r > 0 on the domain; lets sympy combine powers of r
mu = sp.Function('mu')

# ---- lem:past-domain (b): g0^{-1}(dPhi_B, dPhi_B), with Phi_B = v + h(tau), in the (tau, r) block of g0^{-1}
kap, tau0 = sp.symbols('kappa tau0', positive=True)
tt = 1 + tau0 - tau
h = kap * tt**sp.Rational(-1, 4)
hp = sp.diff(h, tau)
check('h_P\' = (kappa/4) t^(-5/4)', hp - kap / 4 * tt**sp.Rational(-5, 4))
check('h_P\'\' = (5/4) h_P\'/t', sp.diff(hp, tau) - sp.Rational(5, 4) * hp / tt)
M = sp.symbols('M', positive=True)  # mu/r^2 placeholder
ginv = sp.Matrix([[-1 - M, M], [M, 1 - M]])          # rows/cols (dtau, dr): lem:domain (a)-(c)
dv = sp.Matrix([1, 1])
check('g0^{-1}(dv,dv) = 0', (dv.T * ginv * dv)[0])
check('g0^{-1}(dv,dtau) = -1', (dv.T * ginv * sp.Matrix([1, 0]))[0] + 1)
H = sp.symbols('H', positive=True)
dPhi = sp.Matrix([1 + H, 1])
check('g0^{-1}(dPhi_B,dPhi_B) = -2h\' - h\'^2 (1 + mu/r^2)', (dPhi.T * ginv * dPhi)[0] - (-2 * H - H**2 * (1 + M)))

# ---- the operator in three charts (eq:wave-operator-vr and the (tau, v) form of lem:past-commutator)
a = sp.symbols('a0:10')
# 2-jets: a quadratic with free coefficients realises every 2-jet at a point
U = lambda V, R: a[0] + a[1] * V + a[2] * R + a[3] * V**2 + a[4] * V * R + a[5] * R**2
# flat + (-mu/rho^2) L0 L0 in (tau, rho) at fixed angles, L0 = d_tau - d_rho; angular eigenvalue -c
f = U(tau + rho, rho)
box_cart = (-sp.diff(f, tau, 2) + sp.diff(f, rho, 2) + 3 / rho * sp.diff(f, rho) - c / rho**2 * f
            - mu(tau + rho) / rho**2 * (sp.diff(f, tau, 2) - 2 * sp.diff(f, tau, rho) + sp.diff(f, rho, 2)))
# (v, r) chart: d_v at fixed r, ell = d_r at fixed v
g = U(v, r)
box_vr = (2 * sp.diff(g, v, r) + 3 / r * sp.diff(g, v) + (1 - mu(v) / r**2) * sp.diff(g, r, 2)
          + 3 / r * sp.diff(g, r) - c / r**2 * g)
check('eq:wave-operator-vr agrees with the Cartesian operator', box_cart - box_vr.subs({v: tau + rho, r: rho}))
# (tau, v) chart: L0 = d_tau at fixed v, d_r := d_v at fixed tau, r = v - tau
Vf = lambda T, W: U(W, W - T)  # same function, written in (tau, v)
gv = Vf(tau, v)
rr = v - tau
box_tv = (-(1 + mu(v) / rr**2) * sp.diff(gv, tau, 2) - 2 * sp.diff(gv, v, tau) + 3 / rr * sp.diff(gv, v)
          - c / rr**2 * gv)
check('(tau,v) form of the operator (lem:past-commutator) agrees', box_tv - box_vr.subs(r, v - tau))
bad = box_tv + 2 * sp.diff(gv, v, tau)  # control: drop -2 d_r L0
check('control: dropping -2 d_r L0 is detected', bad - box_vr.subs(r, v - tau), want_zero=False)

# ---- eq:ue-psi / eq:psi-prime-transport: L0 Psi - (2/r) Psi = -1/2 box sigma - (1/r)(d_tau + d_r) sigma - 3 r^-2 d_r phi
# with sigma := -2 L0 phi and Psi := box phi; d_tau (fixed x) = L0 + d_r.  3-jets: a cubic in (tau, v).
b = sp.symbols('b0:10')
mons = [1, tau, v, tau**2, tau * v, v**2, tau**3, tau**2 * v, tau * v**2, v**3]
phi = sum(bi * m for bi, m in zip(b, mons))


def box(F):
    return (-(1 + mu(v) / rr**2) * sp.diff(F, tau, 2) - 2 * sp.diff(F, v, tau) + 3 / rr * sp.diff(F, v)
            - c / rr**2 * F)


Psi = box(phi)
L0 = lambda F: sp.diff(F, tau)
dr = lambda F: sp.diff(F, v)
sigma = -2 * L0(phi)
lhs = L0(Psi) - 2 / rr * Psi
rhs = -sp.Rational(1, 2) * box(sigma) - 1 / rr * (L0(sigma) + 2 * dr(sigma)) - 3 / rr**2 * dr(phi)
check('Psi transport (c0 = 2) identity', lhs - rhs)
check('control: sign of the 3 r^-2 d_r phi term', lhs - (rhs + 6 / rr**2 * dr(phi)), want_zero=False)
# Psi' := Psi - 1/2 X with [box, P] s = -L0 X + R: the L0 X terms cancel, leaving + X/r - R/2
X, R, Ps, Pbs = sp.symbols('X R Ps Pbs')  # placeholders: X_s, R_s, P(box s); box P s = Pbs - L0 X + R
L0X = sp.symbols('L0X')
lhs_prime = (-sp.Rational(1, 2) * (Pbs - L0X + R)) - sp.Rational(1, 2) * L0X + X / sp.Symbol('r')
rhs_prime = -sp.Rational(1, 2) * Pbs - sp.Rational(1, 2) * R + X / sp.Symbol('r')
check('eq:psi-prime-transport bookkeeping (L0 X absorbed)', lhs_prime - rhs_prime)

# ---- lem:decay-calculus (c), (d) and the leading terms of the stages
p, q = sp.symbols('p q', real=True)
F = sp.Function('F')
ell = lambda G: sp.diff(G, r)
box_vr_op = lambda G: (2 * sp.diff(G, v, r) + 3 / r * sp.diff(G, v) + (1 - mu(v) / r**2) * sp.diff(G, r, 2)
                       + 3 / r * sp.diff(G, r) - c / r**2 * G)
lead = r**(-p) * F(v)
check('(c): box(r^-p F) = (3-2p) r^(-p-1) F\' + r^(-p-2)[(1-mu/r^2)p(p+1) - 3p - c]F',
      box_vr_op(lead) - ((3 - 2 * p) * r**(-p - 1) * sp.diff(F(v), v)
                         + r**(-p - 2) * ((1 - mu(v) / r**2) * p * (p + 1) - 3 * p - c) * F(v)))
check('(c): r^(3/2) F is annihilated by ell + 3/(2r)', ell(r**sp.Rational(-3, 2) * F(v))
      + sp.Rational(3, 2) / r * r**sp.Rational(-3, 2) * F(v))
A = sp.Function('A')
check('(d): (ell + 3/(2r))(r^(1-q) A) = (5/2 - q) r^(-q) A',
      ell(r**(1 - q) * A(v)) + sp.Rational(3, 2) / r * r**(1 - q) * A(v) - (sp.Rational(5, 2) - q) * r**(-q) * A(v))
check('(d): logarithm at q = 5/2', ell(r**sp.Rational(-3, 2) * sp.log(r)) + sp.Rational(3, 2) / r
      * r**sp.Rational(-3, 2) * sp.log(r) - r**sp.Rational(-5, 2))
qq = sp.Symbol('qq', positive=True)  # q = 5/2 + qq
rp = sp.Symbol('rp', positive=True)
Zint = -r**sp.Rational(-3, 2) * sp.integrate(rp**(-1 - qq), (rp, r, sp.oo), conds='none')  # r'^(3/2) r'^(-q), q = 5/2 + qq
check('(d): integral formula gives -r^(1-q)/(q - 5/2) for f = r^-q', Zint - (-r**(1 - (sp.Rational(5, 2) + qq)) / qq))
check('stage 0: (ell + 3/(2r))(r^-2 a) = -1/2 r^-3 a', ell(r**-2 * A(v)) + sp.Rational(3, 2) / r * r**-2 * A(v)
      + r**-3 * A(v) / 2)
Mf, K3 = sp.Function('M'), sp.Function('K')
check('stage m: -1/2 box(r^-2 M) = r^-3 M\'/2 + r^-4 (bounded) M, so r^-3 S_(m,3) + E_4 when M\' = 2 S_(m,3)',
      (-sp.Rational(1, 2) * box_vr_op(r**-2 * Mf(v)) - r**-3 * sp.diff(Mf(v), v) / 2) * r**4
      - (-sp.Rational(1, 2) * ((1 - mu(v) / r**2) * 6 - 6 - c) * Mf(v)))
check('stage m: ell(-1/2 r^-1 M) = 1/2 r^-2 M', ell(-r**-1 * Mf(v) / 2) - r**-2 * Mf(v) / 2)
check('stage m: (ell + 3/(2r))(-2 r^-2 K) = r^-3 K', ell(-2 * r**-2 * K3(v)) + sp.Rational(3, 2) / r
      * (-2 * r**-2 * K3(v)) - r**-3 * K3(v))
check('classes: r^(-3/2) int_r^oo r\'^(3/2) r\'^(-7/2) = r^(-5/2)',
      r**sp.Rational(-3, 2) * sp.integrate(rp**sp.Rational(3, 2) * rp**sp.Rational(-7, 2), (rp, r, sp.oo))
      - r**sp.Rational(-5, 2))

# ---- the far and near regions: the integrals and the exponents
tp = sp.Symbol('tp', positive=True)
tpos, al, be = sp.symbols('t alpha beta', positive=True)
check('int_t^oo t\'^(-3/2) = 2 t^(-1/2)', sp.integrate(tp**sp.Rational(-3, 2), (tp, tpos, sp.oo)) - 2 / sp.sqrt(tpos))
check('int_t^oo t\'^(-5/2) = (2/3) t^(-3/2)', sp.integrate(tp**sp.Rational(-5, 2), (tp, tpos, sp.oo))
      - sp.Rational(2, 3) * tpos**sp.Rational(-3, 2))
lam_p = sp.Symbol('lam', positive=True)
check('far region: lambda^-1 * 2 T^(-1/2) = 2 at T = lambda^-2', lam_p**-1 * 2 * (lam_p**-2)**sp.Rational(-1, 2) - 2)
s_ab = sp.Symbol('s_ab', positive=True)  # s_ab = alpha_exp + beta > 0
check('near region: int_t^oo t\'^(-1-s) = t^(-s)/s', sp.integrate(tp**(-1 - s_ab), (tp, tpos, sp.oo)) - tpos**(-s_ab) / s_ab)
check('near region: nonlinear exponent lambda^-5 (lambda^(-2b-1))^2 = lambda^(-7-4b)',
      sp.powsimp(lam_p**-5 * (lam_p**(-2 * be - 1))**2) - lam_p**(-7 - 4 * be))
bad_exp = []
for K in range(6, 15):
    for b4 in range(8, 120):          # beta0 = b4/4 ranges over [2, 30)
        b0 = sp.Rational(b4, 4)
        Kp = K + 3 + sp.ceiling(4 * b0)
        if not (Kp - 8 - 4 * b0 >= 1 and Kp - 2 * b0 - 1 >= K + 2 and Kp - 2 * b0 >= K + 3 and 2 * Kp - 5 > Kp):
            bad_exp.append((K, b0))
print(('ok      ' if not bad_exp else 'MISMATCH') + '  exponents: K\'-8-4b0 >= 1, K\'-2b0-1 >= K+2, K\'-2b0 >= K+3, 2K\'-5 > K\'')
ok_all &= not bad_exp
x = sp.Symbol('x', positive=True)
bsym = sp.Symbol('b', positive=True)
dfun = x**bsym / bsym - sp.log(x)
# d/dx = x^(b-1) - 1/x = (x^b - 1)/x >= 0 on x >= 1, and the difference is 1/b > 0 at x = 1
check('near region: d/dx (x^b/b - log x) = (x^b - 1)/x', sp.diff(dfun, x) - (x**bsym - 1) / x)
check('near region: x^b/b - log x = 1/b at x = 1', dfun.subs(x, 1) - 1 / bsym)

# ---- mollifier numbers (lem:past-mollifier)
check('radial eigenvalue lower bound 1 - 2*7/20 = 3/10', 1 - sp.Rational(2 * 7, 20) - sp.Rational(3, 10))
check('angular |2 lambda sigma / r| <= 2/10 = 1/5', sp.Rational(2, 10) - sp.Rational(1, 5))

# ---- stage estimates, the difference of two solutions: what the f-line gives when e is only O(t_n^-1)
tn, A0, f0, C0 = sp.symbols('t_n A_e f_n C', positive=True)
# (t+a)^(-3/2) f(t) <= t_n^(-3/2) f_n + C int_t^{t_n} t'^(-3/2) (A_e / t_n) dt'   (a := 0 for the bookkeeping)
bound = tpos**sp.Rational(3, 2) * (tn**sp.Rational(-3, 2) * f0 + C0 * sp.integrate(tp**sp.Rational(-3, 2) * A0 / tn,
                                                                                    (tp, tpos, tn)))
lin = sp.simplify(bound - f0 * (tpos / tn)**sp.Rational(3, 2))
check('f-line: data part is (t/t_n)^(3/2) f_n, forcing part 2 C A_e (t/t_n)(1 - (t/t_n)^(1/2))',
      lin - 2 * C0 * A0 * (tpos / tn) * (1 - sp.sqrt(tpos / tn)))
ratio = sp.limit((2 * C0 * A0 * (tpos / tn) * (1 - sp.sqrt(tpos / tn))) / (tpos / tn)**sp.Rational(3, 2), tn, sp.oo)
good = ratio == sp.oo
ok_all &= good
print(('ok      ' if good else 'MISMATCH') + '  the forcing part is not O((t/t_n)^(3/2)) as t_n -> oo: ratio -> ' + str(ratio))
# an explicit transport with forcing of L^2 size eps on the annulus: L0 psi = eps r^(-3/2) at fixed v, psi(tau_n) = 0
eps, vv, rn = sp.symbols('epsilon v_fixed r_n', positive=True)
# along a generator r = v - tau decreases from r_n to r: psi = eps * int_r^{r_n} r'^(-3/2) dr'
psi_val = eps * sp.integrate(rp**sp.Rational(-3, 2), (rp, r, rn))
# ||forcing||^2 on an annulus of thickness d at radius ~ r:  eps^2 r^-3 * r^3 d = eps^2 d (size eps, independent of r)
d = sp.Symbol('d', positive=True)
L2_forcing_sq = sp.simplify(eps**2 * r**-3 * r**3 * d)
L2_psi_sq_lead = sp.limit(psi_val**2 * r**3 * d / (eps**2 * r**2 * d), rn, sp.oo)  # psi^2 r^3 d ~ 4 eps^2 r^2 d
good = (L2_forcing_sq == eps**2 * d) and (L2_psi_sq_lead == 4)
ok_all &= good
print(('ok      ' if good else 'MISMATCH') + '  example: forcing of L2 size eps gives ||psi|| ~ 2 eps r sqrt(d), i.e. ~ t/t_n '
      'for eps = 1/t_n (not (t/t_n)^(3/2))')

# ---- lem:flux-density
cth, sth, Dc, Ds, Aamp, hh = sp.symbols('c s D_c D_s A h', positive=True)
aa = 2 * cth**2 * Dc - sth**2 * Ds
bb = 2 * sth**2 * Ds - cth**2 * Dc
check('(a): a^2 + ab + b^2 = 3(c^4 Dc^2 + s^4 Ds^2 - c^2 s^2 Dc Ds)',
      aa**2 + aa * bb + bb**2 - 3 * (cth**4 * Dc**2 + sth**4 * Ds**2 - cth**2 * sth**2 * Dc * Ds))
check('(a): (4/3)(A h/3)^2 (a^2+ab+b^2) = (4/9) A^2 h^2 (...)',
      sp.Rational(4, 3) * (Aamp * hh / 3)**2 * (aa**2 + aa * bb + bb**2)
      - sp.Rational(4, 9) * Aamp**2 * hh**2 * (cth**4 * Dc**2 + sth**4 * Ds**2 - cth**2 * sth**2 * Dc * Ds))
z, th = sp.symbols('z vartheta', real=True)
h2 = 2 / (1 + z**2)
c2, s2 = (1 + z) / 2, (1 - z) / 2
check('h^2 (c^4 + s^4) = 1', h2 * (c2**2 + s2**2) - 1)
mean = lambda e: sp.Rational(1, 2) * sp.integrate(e, (z, -1, 1))
check('<h^2 c^4> = 1/2', mean(h2 * c2**2) - sp.Rational(1, 2))
check('<h^2 s^4> = 1/2', mean(h2 * s2**2) - sp.Rational(1, 2))
check('<h^2 c^2 s^2> = pi/4 - 1/2', mean(h2 * c2 * s2) - (sp.pi / 4 - sp.Rational(1, 2)))
# the S^3 mean in the Hopf angle directly (measure cos sin dtheta, total 1/2): 40-digit quadrature, Dc = 3/7, Ds = -5/11
import mpmath as mp
mp.mp.dps = 40
Dc0, Ds0, A0v = mp.mpf(3) / 7, mp.mpf(-5) / 11, mp.mpf(1)
dens = lambda th: (mp.mpf(4) / 9 * A0v**2 * 2 / (1 + mp.cos(2 * th)**2)
                   * (mp.cos(th)**4 * Dc0**2 + mp.sin(th)**4 * Ds0**2 - mp.cos(th)**2 * mp.sin(th)**2 * Dc0 * Ds0))
smean = 2 * mp.quad(lambda th: dens(th) * mp.cos(th) * mp.sin(th), [0, mp.pi / 4, mp.pi / 2])
want = mp.mpf(2) / 9 * A0v**2 * (Dc0**2 + Ds0**2 + (1 - mp.pi / 2) * Dc0 * Ds0)
good = abs(smean - want) < mp.mpf(10)**-35
ok_all &= good
print(('ok      ' if good else 'MISMATCH') + '  (b): S^3 mean by quadrature in the Hopf angle = (2/9) A^2 (Dc^2 + Ds^2 + '
      '(1 - pi/2) Dc Ds), |diff| = ' + mp.nstr(abs(smean - want), 3))
env = sp.Function('env')
vv_ = sp.Symbol('v', real=True)
lam_ = sp.Symbol('lam', positive=True)
a_s, a_c = lam_ * env(vv_) * sp.sin(vv_ / lam_), lam_ * env(vv_) * sp.cos(vv_ / lam_)
Dsv, Dcv = sp.diff(a_s, vv_), sp.diff(a_c, vv_)
E, Ep = env(vv_), sp.diff(env(vv_), vv_)
check('(b): Dc^2 + Ds^2 = env^2 + lam^2 env\'^2', Dcv**2 + Dsv**2 - (E**2 + lam_**2 * Ep**2))
check('(b): Dc Ds = 1/2 (lam^2 env\'^2 - env^2) sin(2v/lam) + lam env env\' cos(2v/lam)',
      sp.expand(sp.expand_trig(Dcv * Dsv - (sp.Rational(1, 2) * (lam_**2 * Ep**2 - E**2) * sp.sin(2 * vv_ / lam_)
                                            + lam_ * E * Ep * sp.cos(2 * vv_ / lam_)))))
osc = -sp.Rational(1, 2) * (E**2 - lam_**2 * Ep**2) * sp.sin(2 * vv_ / lam_) + lam_ * E * Ep * sp.cos(2 * vv_ / lam_)
bnd = lam_ / 4 * E**2 * sp.cos(2 * vv_ / lam_) + lam_**2 / 4 * E * Ep * sp.sin(2 * vv_ / lam_)
Epp = sp.diff(env(vv_), vv_, 2)
check('(c): d/dv(boundary terms) + (lam^2/4)(env\'^2 - env env\'\') sin(2v/lam) = oscillating bracket',
      sp.diff(bnd, vv_) + lam_**2 / 4 * (Ep**2 - E * Epp) * sp.sin(2 * vv_ / lam_) - osc)
check('control: (c) with env\'^2 + env env\'\' in the last term fails',
      sp.diff(bnd, vv_) + lam_**2 / 4 * (Ep**2 + E * Epp) * sp.sin(2 * vv_ / lam_) - osc, want_zero=False)
# the last term is O(lam^3): exact for a C^3 polynomial envelope on [-1, 1]
envp = (1 - vv_**2)**4
Fl = sp.diff(envp, vv_)**2 - envp * sp.diff(envp, vv_, 2)
vals = []
for L in (sp.Rational(1, 50), sp.Rational(1, 100), sp.Rational(1, 200)):
    I = sp.integrate(sp.expand(Fl) * sp.sin(2 * vv_ / L), (vv_, -1, sp.Rational(1, 3)))
    vals.append(float(L**2 / 4 * I / L**3))
good = max(abs(x) for x in vals) < 50
ok_all &= good
print(('ok      ' if good else 'MISMATCH') + '  (c): (lam^2/4) int (env\'^2 - env env\'\') sin(2v/lam) / lam^3 bounded: '
      + ', '.join('%.4g' % x for x in vals))
check('amplitude (2/9)(lam/4) = lam/18', sp.Rational(2, 9) / 4 - sp.Rational(1, 18))

print('PASS' if ok_all else 'FAIL')
