"""RR22 checks: symbolic identities of the iota-plus chapter (sympy, exact).
Run: python3 symbols.py   (prints OK lines; asserts on failure)."""
import sympy as sp

v, xi, T, sig, kap, s, R, L, w, t, y, z = sp.symbols('v xi T sigma kappa s R L w t y z')
eta2 = sp.symbols('eta2', nonnegative=True)   # |eta|^2
def ok(msg): print('OK ', msg)

# ---- Lemma g-1-2 (g): metric g_hat in (T, v) and its inverse; symbol
G = sp.Matrix([[-v*(v+2), -(v+1)], [-(v+1), -1]])
assert sp.simplify(G.det()) == -1
Gi = sp.simplify(G.inv())
# covector -sigma dT + xi dv
cov = sp.Matrix([-sig, xi])
sym = sp.expand((cov.T*Gi*cov)[0])
assert sp.simplify(sym - (sig**2 + 2*(v+1)*sig*xi + v*(v+2)*xi**2)) == 0
assert sp.simplify(Gi[0, 0] - 1) == 0 and sp.simplify(Gi[1, 1] - v*(v+2)) == 0
ok('g-1-2 (g): det -1, inverse, symbol sigma^2+2(v+1)sigma xi+v(v+2)xi^2 (+|eta|^2)')
# g_hat from dt = e^T((v+1)dT+dv), dr = e^T dT, r=e^T: r^-2(-dt^2+dr^2)
dT, dv = sp.symbols('dT dv')
q = -((v+1)*dT + dv)**2 + dT**2
assert sp.expand(q - (-v*(v+2)*dT**2 - 2*(v+1)*dT*dv - dv**2)) == 0
ok('g-1-2 (g): r^-2(-dt^2+dr^2) = -v(v+2)dT^2-2(v+1)dTdv-dv^2')

# ---- Remark (scalar wave): rho^(-2-k) Box rho^k = N_sf(k) on functions of v (with Delta -> lam)
lam = sp.symbols('lam')
ts, r = sp.symbols('t_s r', positive=True)
f = sp.Function('f')
# u(t_*, r) = rho^k F(v), rho = 1/r, v = rho t_* = t_*/r
u = r**(-kap) * f(ts/r)
box = (2*sp.diff(u, ts, r) + 3/r*sp.diff(u, ts) - sp.diff(u, r, 2) - 3/r*sp.diff(u, r) + lam/r**2*u)
lhs = sp.simplify(box * r**(2+kap))  # rho^(-2-k) Box rho^k  (rho^-1 = r)
# N_sf(k) F = -2 d_v (v F' + (k-3/2)F) + Lt(v d_v + k) F, Lt(x) = -x^2+2x+lam
F = f(v)
vd = lambda g: v*sp.diff(g, v)
def Lt(g):  # (-x^2+2x+lam) with x = v d_v + kappa
    x1 = vd(g) + kap*g
    x2 = vd(x1) + kap*x1
    return -x2 + 2*x1 + lam*g
N = -2*sp.diff(vd(F) + (kap - sp.Rational(3, 2))*F, v) + Lt(F)
lhs_v = sp.simplify(lhs.subs(ts, v*r))
assert sp.simplify(sp.expand(lhs_v - N)) == 0
ok('Remark: rho^(-2-k) Box rho^k = N_sf(k) with Lt(0)(x) = -x^2+2x+Delta, S=0')

# ---- Lemma g-2-1 (b): H_{p2}, sH quantities, sH q~ formula
om = sp.symbols('om')   # placeholder; |eta|^2 Poisson-commutes, handled by eta2 scaling
p2 = v*(v+2)*xi**2 + eta2
Hv = sp.diff(p2, xi)                  # = 2v(v+2)xi
Hxi = -sp.diff(p2, v)                 # = -2(v+1)xi^2
for sgn in (1, -1):
    rho = sgn/xi                      # rho_inf = |xi|^-1 with sgn xi = sgn
    # sH = sgn * rho * H_{p2}; H acts on functions of (v, xi); |eta|^2 constant along H
    sH = lambda g: sp.simplify(sgn*rho*(Hv*sp.diff(g, v) + Hxi*sp.diff(g, xi)))
    assert sp.simplify(sH(v) - 2*v*(v+2)) == 0
    assert sp.simplify(sH(rho) - 2*(v+1)*rho) == 0
    eh2 = rho**2*eta2
    assert sp.simplify(sH(eh2) - 4*(v+1)*eh2) == 0
    qt = v**2 + eh2
    assert sp.simplify(sH(qt) - (4*(v+2)*v**2 + 4*(1+v)*eh2)) == 0
ok('g-2-1 (b): sH v = 2v(v+2), sH rho = 2(1+v)rho, sH|eta^|^2 = 4(1+v)|eta^|^2, sH q~ formula')
# sH q~ >= 2 q~ on |v| <= 1/2: 4(v+2)v^2 - 2v^2 >= 0 and 4(1+v)-2 >= 0
vv = sp.symbols('vv', real=True)
assert sp.solve_univariate_inequality(4*(vv+2)*vv**2 - 2*vv**2 >= 0, vv, relational=False).contains(sp.Rational(-1, 2))
assert all((4*(vv+2) - 2).subs(vv, c) >= 0 and (4*(1+vv) - 2).subs(vv, c) >= 0 for c in (sp.Rational(-1, 2), sp.Rational(1, 2)))
ok('g-2-1 (b): sH q~ >= 2 q~ on |v| <= 1/2 (linear coefficients checked at endpoints)')
# (c): sH v = 2v(v+2) tends to 0 as v -> -2: no uniform negative bound on {v <= v0} near v = -2  [finding n1]
assert sp.limit(2*v*(v+2), v, -2) == 0
ok('g-2-1 (c): 2v(v+2) -> 0 as v -> -2 (bound -c(v0) fails near v = -2; n1)')

# ---- subprincipal: adjoint first-order coefficient for m|dv|, m = 1/(2+v)
q2 = -v*(v+2); q1 = -(v+2); m = 1/(2+v)
coef = sp.simplify(2*sp.diff(q2, v) + 2*q2*sp.diff(m, v)/m - q1)
assert sp.simplify(coef - q1) == 0
ok('g-2-2: first-order coefficient of the m|dv|-adjoint of the (v,d_v)-part of D equals q_1 = -(v+2)')
# direct check: formal adjoint of Q = q2 d^2 + q1 d w.r.t. m dv
g_ = sp.Function('g')(v)
adj = sp.expand(sp.diff(sp.diff(q2*m*g_, v), v) - sp.diff(q1*m*g_, v))/m
adj = sp.simplify(sp.expand(adj))
c2 = sp.simplify(adj.coeff(sp.Derivative(g_, (v, 2))))
c1 = sp.simplify(sp.expand(adj).coeff(sp.Derivative(g_, v)))
assert sp.simplify(c2 - q2) == 0 and sp.simplify(c1 - q1) == 0
ok('g-2-2: direct m|dv| adjoint of the (v,d_v)-part: same second- and first-order coefficients')
# threshold arithmetic: beta0^-1 p1 at v=0
ReS, Rek, dl = sp.symbols('ReS Rek delta')
p1 = 3 + 2*ReS - 2*Rek
assert sp.simplify(p1/2 - (sp.Rational(3, 2) + ReS - Rek)) == 0
theta = Rek - sp.Rational(3, 2) + dl
assert sp.simplify((sp.Rational(1, 2) - theta) - (2 - dl - Rek)) == 0
assert sp.simplify((sp.Rational(1, 2) + theta) - (dl - 1 + Rek)) == 0
ok('g-2-2: thresholds s < 2 - delta - Re k and s0 > delta - 1 + Re k')

# ---- Lemma g-4-1 (a)
zz = sp.symbols('zz')
pz = sp.expand(-2*(sp.I*xi)*(sp.I*v*xi + sp.I*zz) - (sp.I*v*xi + sp.I*zz)**2 + eta2)
assert sp.expand(pz - ((v*xi + zz)*((v+2)*xi + zz) + eta2)) == 0
for pm in (1, -1):
    pzz = sp.expand(((v*xi + pm + sp.I*y)*((v+2)*xi + pm + sp.I*y) + eta2))
    yr = sp.symbols('yr', real=True)
    pzz = pzz.subs(y, yr)
    p_pm = sp.expand((v*xi + pm)*((v+2)*xi + pm) + eta2)
    vr, xr = sp.symbols('vr xr', real=True)
    e = pzz.subs({v: vr, xi: xr})
    assert sp.simplify(sp.re(e) - (p_pm.subs({v: vr, xi: xr}) - yr**2)) == 0
    assert sp.simplify(sp.im(e) - 2*yr*((vr+1)*xr + pm)) == 0
ok('g-4-1 (a): p_z formula, Re p_z = p_{+-1} - y^2, Im p_z = 2y((v+1)xi +- 1)')

# (b)
p = sp.expand((v*xi + 1)*((v+2)*xi + 1) + eta2)
xt = -(v+2)*(v*xi + 1)
Hp = lambda g: sp.diff(p, xi)*sp.diff(g, v) - sp.diff(p, v)*sp.diff(g, xi)
assert sp.simplify(Hp(xt) - 2*(v+1)*(eta2 - p)) == 0
ok('g-4-1 (b): H_p xi~ = 2(v+1)(|eta|^2 - p)')
# identity used for the finding m1: xi~ + 2 = -v b, b = (v+2)xi+1
b = (v+2)*xi + 1
assert sp.expand(xt + 2 + v*b) == 0
ok('identity xi~ + 2 = -v((v+2)xi+1)')

# (c) Sigma_- root formula and limits
tt = (-w + sp.sqrt(1 + L**2*(1 - w**2)))/(1 - w**2)
quad = (1 - w**2)*t**2 + 2*w*t - (1 + L**2)
assert sp.simplify(quad.subs(t, tt)) == 0
assert sp.simplify(sp.limit(tt, w, 1) - (1 + L**2)/2) == 0
# p on Sigma_- (xi = -t) in terms of w: p - L^2 = (w^2-1)xi^2 + 2 w xi + 1
pe = sp.expand(((w-1)*xi + 1)*((w+1)*xi + 1))
assert sp.expand(pe - ((w**2 - 1)*xi**2 + 2*w*xi + 1)) == 0
assert sp.expand(-(pe.subs(xi, -t) + L**2) - quad) == 0
ok('g-4-1 (c): Sigma_- equation, root t, limit (1+L^2)/2 at v = 0')
# H_p v = d_xi p = 2(v(v+2)xi + v + 1); on Sigma_- (xi=-t): 2(w + (1-w^2)t)
Hpv = sp.diff(p, xi)
assert sp.expand(Hpv.subs({xi: -t, v: w - 1}) - 2*(w + (1 - w**2)*t)) == 0
ok('g-4-1 (c): H_p v on Sigma_- = 2(w + (1-w^2)t)')
# Sigma_- near v = -2 (w -> -1+): t -> infinity while xi~ -> -2   [finding m1: C not compact over sf]
ep = sp.symbols('ep', positive=True)
t_near = tt.subs(w, -1 + ep)
assert sp.limit(t_near, ep, 0, '+') == sp.oo
xt_minus = (-(v+2)*(v*xi + 1)).subs({xi: -t_near, v: -2 + ep})
lim = sp.limit(xt_minus, ep, 0, '+')
assert sp.simplify(lim + 2) == 0
ok('m1: on Sigma_- with fixed L, as v -> -2+, t -> oo and xi~ -> -2 (so f_1(xi~) = 1): C unbounded')
# the incoming ray eta = 0, xi = -1/(v+2) lies in Sigma with xi~ = -2 for all v != -2, incl. v < -2 where xi > 0 (Sigma_+)
ray = {xi: -1/(v+2), eta2: 0}
assert sp.simplify(p.subs(ray)) == 0 and sp.simplify(xt.subs(ray) + 2) == 0
assert (-1/(v+2)).subs(v, -3) > 0
ok('m1: ray {eta=0, xi=-1/(v+2)} in Sigma, xi~ = -2; over v < -2 it is in Sigma_+ (xi > 0): f_1 != 0 on Sigma_+ there')
# H_p xi~ = 2(v+1)|eta|^2 < 0 on Sigma over v < -1 with eta != 0
ok('m1: on Sigma over {v < -1}, H_p xi~ = 2(v+1)|eta|^2 < 0 (by (b)); the monotonicity used needs v > -1')

# (d) turning point
Hpxi = -sp.diff(p, v)
H2v = sp.diff(Hpv, v)*Hpv + sp.diff(Hpv, xi)*Hpxi
crit = sp.solve(sp.Eq(Hpv, 0), xi)[0]
val = sp.simplify(H2v.subs(xi, crit))
assert sp.simplify(val + 4*(v+1)/(v*(v+2))) == 0
assert sp.simplify(Hpxi.subs(xi, crit).subs(v, w - 1) + 2*w/(w**2 - 1)**2) == 0
ok('g-4-1 (d): at a critical point of v, H_p^2 v = -4(v+1)/(v(v+2)), H_p xi = -2w/(w^2-1)^2')
for rayxi, val_ in ((-1/(v+2), 2), (-1/v, -2)):
    assert sp.simplify(Hpv.subs({xi: rayxi}) - val_) == 0
ok('g-4-1 (d): H_p v = 2 on the incoming ray, -2 on the outgoing ray')

# (e)
a = v*xi + 1
xc = -v*a
Gi1 = 2*(1 + (1/v)*xc)*xc + xc**2 + v**2*eta2   # R = 1/v, |eta_c|^2 = v^2|eta|^2
assert sp.simplify(Gi1 - v**2*p) == 0
assert sp.simplify(xt - (1 + 2/v)*xc) == 0
ok('g-4-1 (e): G_(i,1) = v^2 p, xi~ = (1+2R) xi_c')
X, E2 = sp.symbols('X E2')   # xi_c, |eta_c|^2
# field H of eq:ii-f-3-12 at h^=0, z=1 acting on xi~ = (1+2R)X: components R d_R -> 2(1+2R)X+2 times R d_R, d_xi -> 2(|eta|^2 - R X^2)
Hxt = (2*(1 + 2*R)*X + 2)*(R*2*X) + 2*(E2 - R*X**2)*(1 + 2*R)
Hxt_on = sp.expand(Hxt.subs(E2, -2*X - (1 + 2*R)*X**2))
assert sp.expand(Hxt_on - (-2*(1 + R)*X*((1 + 2*R)*X + 2))) == 0
ok('g-4-1 (e): H xi~ = -2(1+R) xi_c (xi~ + 2) on {G = 0}')

# ---- Lemma g-4-3 threshold T
sR, ReS, Rek = sp.symbols('s ReS Rek')
Tt = 2*(sR - sp.Rational(1, 2))*(-2*(1 + 0)) + 2*(3 + 2*ReS - 2*Rek)
assert sp.expand(Tt - 4*(2 + ReS - Rek - sR)) == 0
Tt2 = 2*(sp.Rational(1, 2) - sR)*(2*(1 + 0)) - 2*(1)*(-1)*(3 + 2*ReS - 2*Rek)  # P^*: varsigma = sgn xi, eps = -1, mu^-1 p1 = sgn xi(...)
assert sp.expand(Tt2 - 4*(2 + ReS - Rek - sR)) == 0
ok('g-4-3: threshold T = 4(2 + Re S - Re k - s) for P and for P^*')
# -2 i z (h d_v) symbol: h d_v -> i xi ; z = pm1 + i y
pm = 1
sy = sp.expand(-2*sp.I*(pm + sp.I*y)*(sp.I*xi))
assert sp.expand(sp.im(sy.subs({y: sp.Symbol('yr', real=True), xi: sp.Symbol('xr', real=True)}))
                 ) == 2*sp.Symbol('yr', real=True)*sp.Symbol('xr', real=True)
ok('g-4-3: -2iz(h d_v) has imaginary symbol 2 y xi = -2 h Re(k) xi')

# ---- towers: L(sum k!/(k-i)! t^(k-i) h^i) expansion, for a model operator with stationary coefficients
x_ = sp.symbols('x_')
al, be, ga, de = [sp.Function(n)(x_) for n in ('al', 'be', 'ga', 'de')]
tt_ = sp.symbols('tt_')
def Lop(u):
    return al*sp.diff(u, tt_, 2) + be*sp.diff(u, tt_, x_) + ga*sp.diff(u, tt_) + sp.diff(u, x_, 2) + de*u
hs = [sp.Function('h%d' % i)(x_) for i in range(6)]
def Lhat0(g): return sp.diff(g, x_, 2) + de*g
def LT(g): return 2*al*0 + be*sp.diff(g, x_) + ga*g   # [L,t] on stationary g (the 2 al d_t term vanishes)
def LTT(g): return 2*al*g                              # [[L,t],t]
for k in range(5):
    U = sum(sp.factorial(k)/sp.factorial(k - i)*tt_**(k - i)*hs[i] for i in range(k + 1))
    lhs = sp.expand(Lop(U))
    rhs = 0
    for mm in range(k + 1):
        term = Lhat0(hs[mm]) + (LT(hs[mm - 1]) if mm >= 1 else 0) + (sp.Rational(1, 2)*LTT(hs[mm - 2]) if mm >= 2 else 0)
        rhs += sp.factorial(k)/sp.factorial(k - mm)*tt_**(k - mm)*term
    assert sp.expand(lhs - rhs) == 0
ok('g2-2-1: L(sum k!/(k-i)! t^(k-i) h^i) = sum k!/(k-m)! t^(k-m) [Lhat h^m + [L,t]h^(m-1) + 1/2[[L,t],t]h^(m-2)]')
aa = sp.Function('a')(tt_)
for k in range(4):
    U = sum(sp.diff(aa, tt_, j)*hs[j] for j in range(k + 1))
    lhs = sp.expand(Lop(U))
    rhs = 0
    for mm in range(k + 1):
        term = Lhat0(hs[mm]) + (LT(hs[mm - 1]) if mm >= 1 else 0) + (sp.Rational(1, 2)*LTT(hs[mm - 2]) if mm >= 2 else 0)
        rhs += sp.diff(aa, tt_, mm)*term
    rhs += sp.diff(aa, tt_, k + 1)*(LT(hs[k]) + (sp.Rational(1, 2)*LTT(hs[k - 1]) if k >= 1 else 0))
    rhs += sp.Rational(1, 2)*sp.diff(aa, tt_, k + 2)*LTT(hs[k])
    assert sp.expand(lhs - rhs) == 0
ok('g2-2-1 (b): eq:iii-g2-2-2 for a general a(t_*)')

# ---- g2-2-4 (b): t^k a^(j) h^j with a = t^(-k+mu), h^j = rho^(mu-j) -> R^(-mu+j), R = 1/(rho t)
mu, j_, rh, tp = sp.symbols('mu j rho tp', positive=True)
expr = tp**kap * tp**(-kap + mu - j_) * rh**(mu - j_)
Rv = 1/(rh*tp)
assert sp.simplify(sp.powsimp(expr/(Rv**(-mu + j_)), force=True)) == 1
# eq:iii-g2-2-6 exponent: t^(k+2) * t^(-k+mu-k-1) rho^(1+mu-k) = R^(k-1-mu)
kk = sp.symbols('kk', positive=True)
e2 = tp**(kap + 2)*tp**(-kap + mu - kk - 1)*rh**(1 + mu - kk)
assert sp.simplify(sp.powsimp(e2/Rv**(kk - 1 - mu), force=True)) == 1
ok('g2-2-4 (b): exponents R^(-mu+j) and R^(k-1-mu)')
# s1: a^(k-1) = c t^(-k-k)... with a = t^(-kap-1): a^(k-1) ~ t^(-kap-k); h^k_s1 has rho^(1-k); [L,t] adds rho
e3 = tp**(kap + 2)*tp**(-kap - 1 - kk)*rh**(1 + 1 - kk)   # a^(k) for the (k+1)-st derivative? check both indexings
# by (a): L h_s1^(<=k)(a) = a^(k-1)[L,t]h^k_s1, a = t^(-kap-1): a^(k-1) ~ t^(-kap-k)
e3 = tp**(kap + 2)*tp**(-kap - kk)*rh**(1 + 1 - kk)
assert sp.simplify(sp.powsimp(e3/Rv**(kk - 2), force=True)) == 1
# v1: a^(k) ~ t^(-kap-1-k), h^k_v1 ~ rho^(-k)
e4 = tp**(kap + 2)*tp**(-kap - 1 - kk)*rh**(1 - kk)
assert sp.simplify(sp.powsimp(e4/Rv**(kk - 1), force=True)) == 1
ok('g2-2-4 (b): s1 gives R^(k-2), v1 gives R^(k-1)')
# a_s1'' = t^(-k-1), a_v1' = t^(-k-1)
a_s1 = tp**(-kap + 1)/(kap*(kap - 1)); a_v1 = -tp**(-kap)/kap
assert sp.simplify(sp.diff(a_s1, tp, 2) - tp**(-kap - 1)) == 0
assert sp.simplify(sp.diff(a_v1, tp) - tp**(-kap - 1)) == 0
assert sp.simplify(sp.diff(-sp.log(tp), tp, 2) - tp**(-2)) == 0
ok("g2-4-2: a_s1'' = t^(-k-1) (also at k = 1 with -log t), a_v1' = t^(-k-1)")

# ---- lem g1-4-3: v delta^(i) = -i delta^(i-1) (pair with test monomials)
phi = sp.Function('phi')
for i in range(1, 5):
    # <v delta^(i), phi> = (-1)^i (v phi)^(i)(0);  <-i delta^(i-1), phi> = -i (-1)^(i-1) phi^(i-1)(0)
    vv_ = sp.symbols('vv_')
    lhs = (-1)**i*sp.diff(vv_*phi(vv_), vv_, i).subs(vv_, 0)
    rhs = -i*(-1)**(i - 1)*sp.diff(phi(vv_), vv_, i - 1).subs(vv_, 0)
    assert sp.simplify(sp.expand(lhs - rhs).doit()) == 0
ok('g1-4-3: v delta^(i) = -i delta^(i-1), so v d_v delta^(i) = -(i+1) delta^(i)')

# ---- Mellin: M(chi v^z) with chi = 1_[0,1]: = -(zeta - z)^-1 for Re zeta < Re z
zeta = sp.symbols('zeta')
vv2 = sp.symbols('vv2', positive=True)
Mz = sp.integrate(vv2**(-sp.Rational(1, 3))*vv2**(2)/vv2, (vv2, 0, 1))  # zeta = 1/3, z = 2
assert sp.simplify(Mz - (-1/(sp.Rational(1, 3) - 2))) == 0
ok('Mellin: M(1_[0,1] v^z)(zeta) = -(zeta - z)^-1 (spot check zeta=1/3, z=2)')

# ---- iota-plus normal operator: Lemma g-1-2 (c) conjugation N_i+ = R^(-2-k) N_sf R^k  (scalar, functions of v)
Fv = sp.Function('F')(v)
Nsf = lambda g: -2*sp.diff(vd(g) + (kap - sp.Rational(3, 2) - s)*g, v) + Lt(g)
print('done')
