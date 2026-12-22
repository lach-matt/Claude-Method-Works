"""RR04 check 4 (sympy, exact): the symbol identities of the radial and propagation estimates of ch. 11.

The rescaled Hamilton field is a derivation; we realise it as d/dt along a curve on which the base quantities are
functions of t whose t-derivatives are prescribed by the formulas the chapter uses.

1. Prop. 4-2 (horizon), direct and adjoint: H(a^2) + 2 a^2 p1 = -rho (b^2 + b_R^2) and the adjoint bracket Q^flat.
2. Prop. 4-6 (R_in): H g = 0, H q = 4 s0 |eta|^2, the identity
   eps0 rho^(2r')[rho H(a^2) + 2 rho a^2 p^] = -phi^2 psiS^2 [psiR^2 Q - 8|s0| c_R |eta|^2 psiR psiR'] at rho = 0,
   Q at R_in, the adjoint bracket; the cut-off inequalities (exact algebra + random rational sampling).
3. Prop. 4-9 (R_out): the same with H~, Q at R_out, the adjoint bracket, the cut-off inequality.
4. Prop. 5-2: H_f(a^2) with a variable order and the decomposition -b^2 - b_e^2 + e^2; Q_0 >= C_z.
5. Lemma 4-1: H y = 2 beta0 y, H q~ formula, the two quadratic-form inequalities.
6. Matrix identities with a Hermitian fibre metric H (exact, random rational 3x3): Im_h(sigma T), Im_h(cA),
   Im_h(-2 i rho S) = -rho (S + S^(*h)), the conjugation Theta, W^(*h) W - W^dag W.
7. Thm 7-2 (6): the resolvent-difference identities (exact matrices).
Run: python3 c04_commutant_symbols.py
"""
import random
import sympy as sp

random.seed(4)
t = sp.symbols('t', real=True)
I = sp.I


DPSI = sp.Function('dpsi')          # psi'
_R, _Qq, _Xi, _E, _Z, _K, _G = sp.symbols('R_ Qq_ Xi_ E_ Z_ K_ G_', positive=True)


def normal(expr):
    """Replace psi'-Subs by dpsi, and the curve functions by positive symbols, then simplify."""
    expr = expr.replace(lambda e: isinstance(e, sp.Subs), lambda e: DPSI(e.point[0]))
    fs = {sp.Function('rho')(t): _R, sp.Function('q')(t): _Qq, sp.Function('xi')(t): _Xi,
          sp.Function('eta2')(t): _E, sp.Function('z')(t): _Z, sp.Function('k')(t): _K,
          sp.Function('G0')(t): _G, sp.Function('qext')(t): sp.Symbol('qext_')}
    expr = expr.subs(fs)
    return sp.simplify(sp.powsimp(sp.expand(sp.powsimp(sp.expand(expr), force=True)), force=True))


def check(expr, msg):
    e = normal(expr)
    assert e == 0, (msg, e)


# ---------------- 1. horizon ----------------
b0, p1, s1, kap, eps, cR, Hq, c = sp.symbols('beta0 p1 s1 kappa epsilon c_R Hq c', real=True)
rho = sp.Function('rho')(t)
qt = sp.Function('q')(t)
psi = sp.Function('psi')
phi2 = (1 + eps/rho)**(-2*kap)
theta = (eps/rho)/(1 + eps/rho)
deriv = {sp.Derivative(rho, t): b0*rho, sp.Derivative(qt, t): Hq}
for sgn_adj, sname in ((1, 'direct'), (-1, 'adjoint')):
    a2 = rho**(-2*s1 + 1)*phi2*psi(cR*qt)**2        # chi_infty = 1 (its derivative terms are r_eps)
    lhs = sp.diff(a2, t).subs(deriv) + sgn_adj*2*a2*p1
    s1e = s1 - kap*theta
    x = cR*qt
    psiR, dpsiR = psi(x), DPSI(x)
    if sgn_adj == 1:
        Q = b0*(2*s1e - 1) - 2*p1
        b2 = rho**(-2*s1)*phi2*psiR**2*Q
        bR2 = rho**(-2*s1)*phi2*(2*Hq/qt)*(-x*psiR*dpsiR)
        check(lhs - (-rho*(b2 + bR2)), 'horizon direct')
        # lower bound Q >= 2 b0 (s1e - 1/2 - vartheta + beta Im sigma) when p1 <= b0 (vartheta - beta Im sigma)
        vt, bIm = sp.symbols('vartheta betaIm', real=True)
        check(Q - 2*b0*(s1e - sp.Rational(1, 2) - vt + bIm) - 2*(b0*(vt - bIm) - p1), 'horizon Q bound')
    else:
        Qf = b0*(1 - 2*s1e) - 2*p1
        rhs = rho**(-2*s1 + 1)*phi2*(psiR**2*Qf + 2*cR*psiR*dpsiR*Hq)
        check(lhs - rhs, 'horizon adjoint')
        # with s1e <= 1 - s', Q^flat - [b0 (2 s' - 1) - 2 p1] = 2 b0 ((1 - s') - s1e) >= 0
        sp_ = sp.symbols('sprime', real=True)
        check(Qf - (b0*(2*sp_ - 1) - 2*p1) - 2*b0*((1 - sp_) - s1e), 'horizon adjoint bound')
print('OK 1: horizon symbol identity (direct and adjoint) and the bounds on Q, Q^flat')

# z_eps b_eps = a_eps
Qt = sp.symbols('Qtilde', positive=True)
r_, s1p = sp.symbols('rho_ s1p', positive=True)
check(r_**sp.Rational(1, 2)*Qt**sp.Rational(-1, 2)*r_**(-s1p)*Qt**sp.Rational(1, 2) - r_**(-s1p + sp.Rational(1, 2)),
      'z b = a')
print('OK 1b: z_eps b_eps = a_eps at the horizon')

# ---------------- 2. R_in ----------------
s0 = sp.symbols('sigma0', real=True, nonzero=True)
xi = sp.Function('xi')(t)
e2 = sp.Function('eta2')(t)          # |eta|^2
r1, phat, cS = sp.symbols('r1 phat c_Sigma', real=True)
# eq. 4-5: rho^-1 H rho = -2(s0 + xi); H xi = 2|eta|^2; H |eta|^2 = -2(s0 + xi) * 2|eta|^2 (eta.d_eta |eta|^2 = 2|eta|^2)
dR = {sp.Derivative(rho, t): -2*(s0 + xi)*rho, sp.Derivative(xi, t): 2*e2,
      sp.Derivative(e2, t): -4*(s0 + xi)*e2}
g = 2*s0*xi + xi**2 + e2
q = (xi + 2*s0)**2 + e2
check(sp.diff(g, t).subs(dR), 'H g = 0')
check(sp.diff(q, t).subs(dR) - 4*s0*e2, 'H q = 4 s0 |eta|^2')
X = sp.Symbol('X')
dpsi = DPSI
for e0 in (1, -1):
    s0v = e0*sp.Symbol('s', positive=True)
    dRv = {k: v.subs(s0, s0v) for k, v in dR.items()}
    gv, qv = g.subs(s0, s0v), q.subs(s0, s0v)
    a2 = rho**(-2*r1 - 1)*phi2*psi(cS*gv**2)**2*psi(cR*qv)**2
    lhs = e0*rho**(2*r1)*(rho*sp.diff(a2, t).subs(dRv) + 2*rho*a2*phat)
    r1e = r1 - kap*theta
    Q = e0*((2*r1e + 1)*(-2*(s0v + xi)) - 2*phat)
    rhs = -phi2*psi(cS*gv**2)**2*(psi(cR*qv)**2*Q - 8*abs(s0v)*cR*e2*psi(cR*qv)*dpsi(cR*qv))
    check(lhs - rhs, 'R_in identity eps0=%d' % e0)
    # Q at R_in: xi = -2 s0, phat = s0 (p_in - S - S*) =: s0 * m
    m = sp.symbols('m', real=True)
    Qin = Q.subs(xi, -2*s0v).subs(phat, s0v*m)
    check(Qin - 2*abs(s0v)*((2*r1e + 1) - m), 'Q at R_in')
    # adjoint: imaginary part -P_I, target order rt: bracket -(2 rt_e + 1) - m at R_in, times 2|s0|
    rt = sp.symbols('rtilde', real=True)
    a2b = rho**(-2*rt - 1)*phi2*psi(cS*gv**2)**2*psi(cR*qv)**2
    lhsb = e0*rho**(2*rt)*(rho*sp.diff(a2b, t).subs(dRv) - 2*rho*a2b*phat)
    rte = rt - kap*theta
    lhsb_in = lhsb.subs(xi, -2*s0v).subs(e2, 0).subs(phat, s0v*m)
    rhsb_in = (2*abs(s0v)*phi2*psi(cS*gv**2)**2*psi(cR*qv)**2*(-(2*rte + 1) - m)).subs(xi, -2*s0v).subs(e2, 0)
    check(lhsb_in - rhsb_in, 'R_in adjoint bracket')
print('OK 2: R_in: H g = 0, H q = 4 s0|eta|^2, the commutant identity for both signs, Q and the adjoint bracket')

# K's symbol at R_in, and the cut-off inequalities
xs, ys, es = sp.symbols('xi y eta2', real=True)
check((-2*sp.sign(s0)*xs).subs(xs, -2*s0) - 4*abs(s0), 'K symbol at R_in')
check((2*s0*xs + xs**2 + es).subs(xs, -2*s0 + ys) - (ys*(ys - 2*s0) + es), 'g in y')
fails = 0
for _ in range(20000):
    s0n = sp.Rational(random.choice([-1, 1])*random.randint(1, 40), random.randint(1, 20))
    cRn = 2/s0n**2*sp.Rational(random.randint(10, 40), 10)       # c_R >= 2 / s0^2
    qn = sp.Rational(random.randint(1, 1000), 1000)/cRn            # q <= 1 / c_R
    if qn < 1/(2*cRn):
        continue
    gam = sp.Rational(random.randint(0, 1000), 1000)/(2*cRn)       # gamma <= 1/(2 c_R) <= q
    # choose y with |y(y - 2 s0) + |eta|^2| <= gamma and y^2 + |eta|^2 = q: g = q - 2 s0 y
    # => y = (q - g)/(2 s0) for g in [-gamma, gamma]; |eta|^2 = q - y^2 must be >= 0
    gn = gam*sp.Rational(random.randint(-1000, 1000), 1000)
    yn = (qn - gn)/(2*s0n)
    en = qn - yn**2
    if en < 0:
        fails += 1
        continue
    assert 2*abs(s0n)*abs(yn) <= gam + qn
    assert yn**2 <= qn/2 and en >= qn/2
assert fails == 0, fails
print('OK 2b: on supp psi_Sigma psi_R\': 2|s0||y| <= gamma + q, y^2 <= q/2, |eta|^2 >= q/2 (20000 exact samples)')

# ---------------- 3. R_out ----------------
k = sp.symbols('kappa_sigma', real=True)
dO = {sp.Derivative(rho, t): -2*(1 + k*xi)*rho, sp.Derivative(xi, t): 2*k*e2,
      sp.Derivative(e2, t): -4*(1 + k*xi)*e2}
gt = 2*xi + k*(xi**2 + e2)
qo = xi**2 + e2
check(sp.diff(gt, t).subs(dO), 'H~ g~ = 0')
check(sp.diff(qo, t).subs(dO) + 4*e2, 'H~ q = -4|eta|^2')
pt = sp.symbols('ptilde', real=True)
a2 = rho**(-2*r1 - 1)*phi2*psi(cS*gt**2)**2*psi(cR*qo)**2
lhs = rho**(2*r1)*(rho*sp.diff(a2, t).subs(dO) + 2*rho*a2*pt)
r1e = r1 - kap*theta
Q = (2*r1e + 1)*(-2*(1 + k*xi)) - 2*pt
rhs = -phi2*psi(cS*gt**2)**2*(psi(cR*qo)**2*Q - 8*cR*e2*(-psi(cR*qo)*dpsi(cR*qo)))
check(lhs - rhs, 'R_out identity')
Sn = sp.symbols('Splus', real=True)        # an eigenvalue of S + S^(*h)
check(Q.subs(xi, 0).subs(pt, -Sn) - (-2*(2*r1e + 1) + 2*Sn), 'Q at R_out')
rt = sp.symbols('rtilde', real=True)
a2b = rho**(-2*rt - 1)*phi2*psi(cS*gt**2)**2*psi(cR*qo)**2
lhsb = rho**(2*rt)*(rho*sp.diff(a2b, t).subs(dO) - 2*rho*a2b*pt)
rte = rt - kap*theta
lhsb0 = lhsb.subs(xi, 0).subs(e2, 0).subs(pt, -Sn)
check(lhsb0 - (phi2*psi(0)**4*(2*(2*rte + 1) + 2*Sn)), 'R_out adjoint bracket')
# threshold equivalences: 2(2 rt + 1) + 2 Sn > 0 <=> rt > -1/2 - Sn/2; and -r0 - 1 > -1/2 - Sn/2 <=> r0 < -1/2 + Sn/2
r0 = sp.symbols('r0', real=True)
check((-r0 - 1) - (-sp.Rational(1, 2) - Sn/2) - ((-sp.Rational(1, 2) + Sn/2) - r0), 'R_out adjoint threshold')
print('OK 3: R_out: H~ g~ = 0, H~ q = -4|eta|^2, the commutant identity, Q at R_out, the adjoint bracket')
for _ in range(20000):
    kn = sp.Rational(random.randint(-300, 300), 100)
    cRn = (1 + abs(kn))**2*sp.Rational(random.randint(10, 40), 10)
    qn = sp.Rational(random.randint(500, 1000), 1000)/cRn
    gam = sp.Rational(random.randint(0, 1000), 1000)/(2*cRn)
    gn = gam*sp.Rational(random.randint(-1000, 1000), 1000)
    xn = (gn - kn*qn)/2
    en = qn - xn**2
    if en < 0:
        raise AssertionError('empty support assumption failed')
    assert abs(xn) <= (gam + abs(kn)*qn)/2 <= (1 + abs(kn))*qn/2
    assert xn**2 <= qn/2 and en >= qn/2
print('OK 3b: on supp psi_Sigma psi_R\' at R_out: |xi| <= (1 + |kappa|) q / 2, xi^2 <= q/2 (20000 exact samples)')

# ---------------- 4. propagation ----------------
z = sp.Function('z')(t)
kk = sp.Function('k')(t)        # the variable order k_F along the curve
Cz, mu, pp, Hk, cv = sp.symbols('C_z mu pprime Hk cvarrho', real=True)
chs, che, psy = sp.Function('chi_s'), sp.Function('chi_e'), sp.symbols('psi_y', positive=True)
dP = {sp.Derivative(rho, t): cv*rho, sp.Derivative(z, t): 1, sp.Derivative(kk, t): Hk}
a2 = sp.exp(-2*kk*sp.log(rho))*phi2*sp.exp(-2*Cz*z)*chs(z)**2*che(z)**2*psy**2
Ha2 = sp.diff(a2, t).subs(dP).doit()
kke = kk - kap*theta
claimed = (rho**(-2*kk)*phi2*psy**2*sp.exp(-2*Cz*z)
           * (chs(z)**2*che(z)**2*(-2*Cz - 2*kke*cv - 2*Hk*sp.log(rho))
              + che(z)**2*sp.diff(chs(z)**2, z) + chs(z)**2*sp.diff(che(z)**2, z)))
check(sp.powsimp(Ha2 - claimed, force=True).rewrite(sp.exp), 'H_f(a^2)')
Qe = (2*Cz + 2*kke*cv) - 2*pp + 2*Hk*sp.log(rho)
W = mu*rho**(-2*kk)*phi2*psy**2*sp.exp(-2*Cz*z)
b2 = W*chs(z)**2*che(z)**2*Qe
be2 = W*chs(z)**2*(-sp.diff(che(z)**2, z))
ee2 = W*che(z)**2*sp.diff(chs(z)**2, z)
check(sp.powsimp(mu*(Ha2 + 2*a2*pp) - (-b2 - be2 + ee2), force=True).rewrite(sp.exp), 'propagation decomposition')
# Q_0 >= C_z when C_z >= 1 + 2|k_e c| + 2|p'|: 2C_z + 2 k_e c - 2p' - C_z = C_z + 2k_e c - 2p' >= 1
print('OK 4: propagation: H_f(a^2) with a variable order, mu[H_f(a^2) + 2 a^2 p\'] = -b^2 - b_e^2 + e^2')
for _ in range(2000):
    kc = sp.Rational(random.randint(-500, 500), 37)
    pn = sp.Rational(random.randint(-500, 500), 41)
    C = 1 + 2*abs(kc) + 2*abs(pn) + sp.Rational(random.randint(0, 100), 7)
    assert 2*C + 2*kc - 2*pn >= C
print('OK 4b: Q_0 = 2 C_z + 2 k_e c - 2 p\' >= C_z under the stated choice of C_z')

# ---------------- 5. Lemma 4-1 ----------------
G0 = sp.Function('G0')(t)
qe = sp.Function('qext')(t)
Cy, cc = sp.symbols('C_y c', positive=True)
dL = {sp.Derivative(rho, t): b0*rho, sp.Derivative(G0, t): 0}
y = rho**2*G0
check(sp.diff(y, t).subs(dL) - 2*b0*y, 'H y = 2 beta0 y')
Zs = sp.Symbol('Hqext')
Hqt = (Zs + sp.diff(Cy*y**2, t).subs(dL))
Zdef = Zs - (cc/2)*qe
check(Hqt - (Zdef + (cc/2)*qe + 4*Cy*b0*y**2), 'H q~ = Z + (c/2) q_ext + 4 C_y beta0 y^2')
c1, CC, Y, Zv, bb0 = sp.symbols('c1 C Y Zv b0', positive=True)
Cp = CC + CC**2/(2*c1)
# C|y||z| <= (c1/2)|z|^2 + (C^2/(2 c1)) y^2, so c1|z|^2 - C|y||z| - C y^2 >= (c1/2)|z|^2 - C' y^2
expr = (c1*Zv**2 - CC*Y*Zv - CC*Y**2) - ((c1/2)*Zv**2 - Cp*Y**2)
assert sp.factor(expr) == sp.factor((sp.sqrt(c1/2)*Zv - CC*Y/sp.sqrt(2*c1))**2) or \
    sp.simplify(expr - (sp.sqrt(c1/2)*Zv - CC*Y/sp.sqrt(2*c1))**2) == 0
print('OK 5: Lemma 4-1: H y = 2 beta0 y, the formula for H q~, and the absorption C|y||z| <= (c1/2)|z|^2 + C\'y^2')

# ---------------- 6. matrix identities with a fibre inner product ----------------
def rmat(n=3, herm=False, pos=False):
    A = sp.Matrix(n, n, lambda i, j: sp.Rational(random.randint(-9, 9), random.randint(1, 5))
                  + I*sp.Rational(random.randint(-9, 9), random.randint(1, 5)))
    if pos:
        return A*A.H + sp.eye(n)
    if herm:
        return A + A.H
    return A
Hm = rmat(pos=True)
Hinv = Hm.inv()
adj_h = lambda A: Hinv*A.H*Hm
Re_h = lambda A: (A + adj_h(A))/2
Im_h = lambda A: (A - adj_h(A))/(2*I)
T = rmat()
sig = sp.Rational(3, 7) + I*sp.Rational(5, 11)
assert sp.simplify(Im_h(sig*T) - (sp.re(sig)*Im_h(T) + sp.im(sig)*Re_h(T))) == sp.zeros(3, 3)
S = rmat()
rr = sp.Rational(2, 9)
assert sp.simplify(Im_h(-2*I*rr*S) - (-rr*(S + adj_h(S)))) == sp.zeros(3, 3)
Hp = rmat(pos=True)
Th = Hinv*Hp
P = rmat()
assert sp.simplify(Hp.inv()*P.H*Hp - Th.inv()*adj_h(P)*Th) == sp.zeros(3, 3)
Wm = rmat()
assert sp.simplify(adj_h(Wm)*Wm - (Wm.H*Wm + Hinv*(Wm.H*Hm - Hm*Wm.H)*Wm)) == sp.zeros(3, 3)
# Im_h(sigma^-1 sigma^2 g00) = sigma_1 g00 (g00 real scalar)
check(sp.im(sig**-1*sig**2) - sp.im(sig), 'Im(sigma^-1 sigma^2) = sigma_1')
print('OK 6: Im_h(sigma T), Im_h(-2 i rho S) = -rho(S + S^(*h)), P^(*h\') = Theta^-1 P^(*h) Theta, '
      'W^(*h)W = W^dag W + H^-1[W^dag, H]W')

# ---------------- 7. Thm 7-2 (6) algebra ----------------
A0, A1, A2 = rmat(), rmat(), rmat()
Pf = lambda s: A0 + s*A1 + s**2*A2
ss, sst, ssp = sp.Rational(1, 3) + I/5, sp.Rational(2, 7) + I/9, sp.Rational(1, 2) + I/4
Pi = lambda s: Pf(s).inv()
lhs = (Pi(ss) - Pi(sst))/(ss - sst)
rhs = -Pi(ss)*(A1 + (ss + sst)*A2)*Pi(sst)
assert sp.simplify(lhs - rhs) == sp.zeros(3, 3)
D = lambda s: -Pi(s)*(A1 + (s + sst)*A2)*Pi(sst)
lhs = D(ss) - D(ssp)
rhs = -(Pi(ss) - Pi(ssp))*(A1 + (ss + sst)*A2)*Pi(sst) - (ss - ssp)*Pi(ssp)*A2*Pi(sst)
assert sp.simplify(lhs - rhs) == sp.zeros(3, 3)
print('OK 7: difference quotient of P^-1 and D(sigma) - D(sigma\') as printed in the proof of Thm 7-2 (6)')
