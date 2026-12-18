"""C-W12 check 1: the symbol identities behind the repaired propagation step (exact, sympy).

(a) G_(iota,z) = -z sigma(Q_1)/(...) + sigma(A) in both charts (F_K: cone covectors, F_I: 0-covectors).
(b) z = 1 + iy: Re z^-1 - 1 = -y l, Im z^-1 = -l with l = y/(1+y^2); Re(z^-1 G_z) = G_1 - y l sigma(A);
    Re(z * z^-1 G_z) = G_1 (lambda_z = z).
(c) Defining function: the normalised symbol (G near F_K, x_I^-2 G near F_I) has fibre differential zero
    only at its minimum, where it is negative.  NEGATIVE CONTROL: G itself at x_I = 0 vanishes identically
    in the fibre, so the sentence "G is a nonzero linear form plus a positive definite form" fails there.
(d) The field of G_1 near F_K (eq. ii-f-1-16 without the factor h-hat, eta radial) annihilates G_1, so
    it is tangent to Sigma_1; the example b_k = b_0 + k R p-hat has H b_k - H b_0 = g p-hat with
    g = 2kR(1 + (1+2R) xi), positive off Sigma_1 near o_sf (old hypothesis fails, new one holds).
(e) s01: g_sigma0 = 2 sigma0 xi + xi^2 + |eta|^2 has fibre differential zero only at xi = -sigma0,
    eta = 0, where g = -sigma0^2.  NEGATIVE CONTROL: sigma0 = 0 makes that point characteristic.
    (e2) the same for the constraint-damping chapter's G_sigma = (xi - sigma)^2 + |eta|^2 - 1, sigma = +-1.
"""
import sympy as sp

ok = True
def check(name, cond):
    global ok
    ok &= bool(cond)
    print(('PASS ' if cond else 'FAIL ') + name)

R, xi, y, x = sp.symbols('R xi y x_I', real=True)
e1, e2, e3 = sp.symbols('eta1 eta2 eta3', real=True)
eta2 = e1**2 + e2**2 + e3**2
zr, zi = sp.symbols('zr zi', real=True)
z = zr + sp.I*zi

# (a) F_K chart
GK = 2*(z + R*xi)*xi + xi**2 + eta2
sQ1K = -2*xi
sAK = (1 + 2*R)*xi**2 + eta2
check('(a) F_K: G_z = -z sigma(Q_1) + sigma(A)', sp.expand(GK - (-z*sQ1K + sAK)) == 0)
# F_I chart
GI = x**2*(sp.Rational(1, 2)*(xi - 2*z)*xi + eta2 + sp.Rational(1, 4)*x**2*xi**2)
sQ1I = x**2*xi
sAI = x**2*(sp.Rational(1, 2)*xi**2 + eta2 + sp.Rational(1, 4)*x**2*xi**2)
check('(a) F_I: G_z = -z sigma(Q_1) + sigma(A)', sp.expand(GI - (-z*sQ1I + sAI)) == 0)
# consistency of the two charts: xi_c = -1/2 x^2 xi, R = x^-2, eta_c = x eta (|eta_c|^2 = x^2|eta|^2)
xic = -sp.Rational(1, 2)*x**2*xi
GKsub = (2*(z + R*xic)*xic + xic**2 + x**2*eta2).subs(R, 1/x**2)
check('(a) charts agree on the overlap', sp.simplify(GKsub - GI) == 0)

# (b) z = 1 + iy
zz = 1 + sp.I*y
l = y/(1 + y**2)
check('(b) Re z^-1 - 1 = -y l', sp.simplify(sp.re(1/zz) - 1 + y*l) == 0)
check('(b) Im z^-1 = -l', sp.simplify(sp.im(1/zz) + l) == 0)
for nm, G, sA in (('F_K', GK, sAK), ('F_I', GI, sAI)):
    Gz = G.subs({zr: 1, zi: y})
    G1 = G.subs({zr: 1, zi: 0})
    lhs = sp.re(sp.expand(Gz/zz))
    check(f'(b) {nm}: Re(z^-1 G_z) = G_1 - y l sigma(A)', sp.simplify(lhs - (G1 - y*l*sA)) == 0)
    check(f'(b) {nm}: Re(z (z^-1 G_z)) = G_1', sp.simplify(sp.re(sp.expand(zz*(Gz/zz))) - G1) == 0)
    # Im z^-1 G_z = -l sigma(A): the absorbing part of Im P-tilde, coefficient Im z/|z|^2 = l
    check(f'(b) {nm}: Im(z^-1 G_z) = -l sigma(A)', sp.simplify(sp.im(sp.expand(Gz/zz)) + l*sA) == 0)

# (c) defining function
def crit(f, vars_):
    sol = sp.solve([sp.diff(f, v) for v in vars_], vars_, dict=True)
    return sol
fK = (2*xi + (1 + 2*R)*xi**2 + eta2)
s = crit(fK, [xi, e1, e2, e3])
val = sp.simplify(fK.subs(s[0]))
check('(c) F_K: one fibre critical point', len(s) == 1)
check('(c) F_K: value there = -1/(1+2R) < 0 for R >= 0', sp.simplify(val + 1/(1 + 2*R)) == 0)
fI = sp.expand(GI.subs({zr: 1, zi: 0})/x**2)
s = crit(fI, [xi, e1, e2, e3])
val = sp.simplify(fI.subs(s[0]))
check('(c) F_I: x^-2 G has one fibre critical point', len(s) == 1)
check('(c) F_I: value there = -1/(2+x^2) < 0', sp.simplify(val + 1/(2 + x**2)) == 0)
check('(c) F_I: x^-2 sigma(A) positive definite (Hessian)',
      all(ev > 0 for ev in sp.hessian(sp.expand(sAI/x**2), [xi, e1, e2, e3]).subs(x, 0).eigenvals()))
G1I0 = GI.subs({zr: 1, zi: 0, x: 0})
check('(c) NEGATIVE CONTROL: G_(iota,1) itself vanishes identically in the fibre at x_I = 0', G1I0 == 0)
# negative control 2: an indefinite quadratic plus a linear form has a critical point on its zero set
fbad = sp.expand(xi**2 + 2*xi - e1**2 + 1)
s = crit(fbad, [xi, e1])
check('(c) NEGATIVE CONTROL: indefinite form, critical point lies on its zero set',
      any(sp.simplify(fbad.subs(t)) == 0 for t in s))

# (d) the field near F_K, eta radial (s := |eta|^2, eta.d_eta acts as 2s d_s), omega-independent orders
s_ = sp.symbols('s', nonnegative=True)
def HK(f):
    return ((2*(1 + 2*R)*xi + 2)*(R*sp.diff(f, R) - 2*s_*sp.diff(f, s_))
            + 2*(s_ - R*xi**2)*sp.diff(f, xi))
p = 2*xi + (1 + 2*R)*xi**2 + s_
check('(d) the field annihilates G_1 (tangent to Sigma_1)', sp.expand(HK(p)) == 0)
k = sp.symbols('k', positive=True)
b0 = sp.Function('b0')(R, xi, s_)
bk = b0 + k*R*p
g = 2*k*R*(1 + (1 + 2*R)*xi)
check('(d) H b_k = H b_0 + g p-hat', sp.simplify(HK(bk) - HK(b0) - g*p) == 0)
pt = {R: 1, xi: sp.Rational(1, 1000), s_: 0}
gp = (g*p).subs(pt)
check('(d) at R=1, xi=1e-3, eta=0 (off Sigma_1, near o_sf): g p-hat > 0, so H b_k > 0 when b_0 is constant',
      gp > 0)
print('    value of H b_k there for b_0 constant, k = 1:', sp.nsimplify(gp.subs(k, 1)), '=', sp.N(gp.subs(k, 1)))

# (e) s01: g_sigma0
s0 = sp.symbols('sigma0', real=True)
gs = 2*s0*xi + xi**2 + eta2
sol = sp.solve([sp.diff(gs, v) for v in (xi, e1, e2, e3)], [xi, e1, e2, e3], dict=True)
check('(e) one fibre critical point, at xi = -sigma0, eta = 0', sol == [{xi: -s0, e1: 0, e2: 0, e3: 0}])
check('(e) value there = -sigma0^2', sp.simplify(gs.subs(sol[0]) + s0**2) == 0)
check('(e) NEGATIVE CONTROL: at sigma0 = 0 the critical point is characteristic (g = 0 there)',
      gs.subs(sol[0]).subs(s0, 0) == 0)
# (e2) the constraint-damping chapter's boundary symbol at sigma = +-1: G = (xi - sigma)^2 + |eta|^2 - 1
for sg in (1, -1):
    Gs = (xi - sg)**2 + eta2 - 1
    sol = sp.solve([sp.diff(Gs, v) for v in (xi, e1, e2, e3)], [xi, e1, e2, e3], dict=True)
    check(f'(e2) sigma = {sg}: one fibre critical point, at xi = sigma, where G = -1',
          sol == [{xi: sg, e1: 0, e2: 0, e3: 0}] and Gs.subs(sol[0]) == -1)
    check(f'(e2) sigma = {sg}: G = g_sigma with xi -> -xi', sp.expand(Gs - gs.subs({s0: sg, xi: -xi})) == 0)
print('RESULT', 'OK' if ok else 'PROBLEM')
