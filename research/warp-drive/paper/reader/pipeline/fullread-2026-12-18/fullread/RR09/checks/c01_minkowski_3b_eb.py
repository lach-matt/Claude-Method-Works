"""Check Minkowski 3b and eb Hamilton-field computations of Chapter 15 (sec ii-b-3, ii-b-7, lem ii-b-7-3),
the Tangherlini components of Remark (K1)(a), the closed-form flows of lem ii-b-3-2, ii-b-7-2, and eq ii-c-1-3."""
import sympy as sp

# canonical coordinates on T*(R_{t*} x R_r x S^1-angle) (one angle suffices for the radial algebra; angular part generic)
ts, r, w = sp.symbols('t_s r w', positive=True)
tau, xi, eta = sp.symbols('tau xi eta', real=True)
q = [ts, r, w]; p = [tau, xi, eta]
def H(f, g):
    return sum(sp.diff(f, p[i])*sp.diff(g, q[i]) - sp.diff(f, q[i])*sp.diff(g, p[i]) for i in range(3))
# angular metric: use |eta|^2 = A(w) eta^2 generic
A = sp.Function('A')(w)
etasq = A*eta**2
# Minkowski inverse metric: gbar^{-1} = -2 d_ts.d_r + d_r^2 + r^-2 g_S3^{-1}
Gbar = -2*tau*xi + xi**2 + etasq/r**2
# 3b quantities
sig3 = r*tau          # sigma_3b = -r sigma, sigma = -tau
xi3 = r*xi
eta3 = eta
G3 = r**2*Gbar
assert sp.simplify(G3 - (-2*sig3*xi3 + xi3**2 + etasq)) == 0
rhoK = r/ts; rhop = 1/r
chk = {
 'H sig3': sp.simplify(H(G3, sig3) - 2*(xi3-sig3)*sig3),
 'H xi3': sp.simplify(H(G3, xi3) - 2*sig3*xi3),
 'H rhop': sp.simplify(H(G3, rhop) - (-2*(xi3-sig3)*rhop)),
 'H rhoK': sp.simplify(H(G3, rhoK) - (2*(xi3-sig3)*rhoK + 2*xi3*rhoK**2)),
}
# rescaled
rinf = -1/sig3; xih = xi3/sig3; etah = eta3/sig3
HH = lambda f: sp.simplify(rinf*H(G3, f))
etahsq = A*etah**2
chk.update({
 'Hbar rhoK': sp.simplify(HH(rhoK) - (2*(1-xih)*rhoK - 2*xih*rhoK**2)),
 'Hbar rhop': sp.simplify(HH(rhop) - (-2*(1-xih)*rhop)),
 'Hbar rinf': sp.simplify(HH(rinf) - (-2*(1-xih)*rinf)),
 'Hbar xih': sp.simplify(HH(xih) - (-2*(2-xih)*xih)),
 'Hbar etah': sp.simplify(HH(etah) - (-2*(1-xih)*etah + sp.diff(A, w)*etah**2)),  # d_w|etah|^2 as covector comp
 'Hbar w': sp.simplify(HH(w) - (-sp.diff(etahsq, eta).subs(eta, eta)*0 - 2*A*etah)),
 'rinf^2 G3': sp.simplify(rinf**2*G3 - (xih**2 - 2*xih + etahsq)),
})
# note: Hbar etah formula: d/dw of |etah|^2 = A'(w) etah^2 ; Hamilton field gives -(-d_w)... check sign separately
print('3b:', chk)

# eb coordinates: rho+ = 1/t*, xI = sqrt(t*/r)
rp = 1/ts; xI = sp.sqrt(ts/r)
# covector components: nu = tau dts + xi dr + eta dw. eb: sigma_eb drp/rp + xi_eb dxI/xI + eta_eb dw/xI
# drp/rp = -rp dts ; dxI/xI = 1/2 rp (dts - xI^2 dr)
se, xe, ee = sp.symbols('s_e x_e e_e', real=True)
tau_e = rp*(se*(-1) + xe/2)
xi_e = -sp.Rational(1,2)*rp*xI**2*xe
eta_e = ee/xI
Geb = sp.simplify((xI**-2*rp**-2)*Gbar.subs({tau: tau_e, xi: xi_e, eta: eta_e}))
print('Geb - formula:', sp.simplify(Geb - (sp.Rational(1,2)*xe*(xe-2*se) + A*ee**2 + sp.Rational(1,4)*xI**2*xe**2)))
# express eb fibre coords in terms of canonical ones: invert
sol = sp.solve([tau - tau_e, xi - xi_e, eta - eta_e], [se, xe, ee], dict=True)[0]
sig_eb = sp.simplify(sol[se]); xi_eb = sp.simplify(sol[xe]); eta_eb = sp.simplify(sol[ee])
print('sigma_eb =', sig_eb, '| xi_eb =', xi_eb, '| eta_eb =', eta_eb)
# lem ii-b-7-3: sigma_eb = -sig3(u + xih3), xi_eb = -2 xi3, eta_eb = xI eta3
u = ts/r
print('7-3 checks:', sp.simplify(sig_eb - (-sig3*(u + xi3/sig3))), sp.simplify(xi_eb + 2*xi3), sp.simplify(eta_eb - xI*eta3))
GebC = sp.simplify(xI**-2*rp**-2*Gbar)
G0 = sp.Rational(1,2)*xi_eb*(xi_eb-2*sig_eb) + A*eta_eb**2
print('Geb(canonical) - (G0 + 1/4 xI^2 xi_eb^2):', sp.simplify(GebC - G0 - sp.Rational(1,4)*xI**2*xi_eb**2))
# H_{G0} (exact) applied to coordinates, and rescaled by 1/sigma_eb
xh = xi_eb/sig_eb; eh = eta_eb/sig_eb
HG0 = lambda f: sp.simplify(H(G0, f)/sig_eb)
print('H0 sigma_eb:', sp.simplify(H(G0, sig_eb)))
print('H0 rho+ + xh rho+:', sp.simplify(HG0(rp) + xh*rp))
print('H0 xI - (xh-1)xI:', sp.simplify(HG0(xI) - (xh-1)*xI))
print('H0 xh + 2|eh|^2:', sp.simplify(HG0(xh) + 2*A*eh**2))
print('H0 eh - ((xh-1)eh - xI d_w|eh|^2):', sp.simplify(HG0(eh) - ((xh-1)*eh - xI*sp.diff(A,w)*eh**2)))
print('H_{xI} = -xI d_xi_eb ? H(xI, xi_eb) =', sp.simplify(H(xI, xi_eb)), ' H(xI,sig_eb)=', sp.simplify(H(xI, sig_eb)), ' H(xI, eta_eb)=', sp.simplify(H(xI, eta_eb)))

# Tangherlini remark (a)
m, Tt = sp.symbols('m Ttil', real=True)
f = 1 - m/r**2
Tp = (1+Tt)/f
# g = -f dt^2 + f^-1 dr^2, dt = dts + T' dr
gtt = -f; gtr = -f*Tp; grr = -f*Tp**2 + 1/f
print('Tangherlini: d(dts^2)', sp.simplify(gtt - (-1)), ' d(2 dts dr coeff)', sp.simplify(2*gtr - (-2)), ' d(dr^2)', sp.simplify(grr - (-(2+Tt)*Tt/f)))

# closed forms
s, C, Aa = sp.symbols('s C A', positive=True)
xh3 = 2/(1+sp.exp(4*s))
print('logistic 3b:', sp.simplify(sp.diff(xh3, s) + 2*(2-xh3)*xh3))
uu = (C - sp.exp(-2*s))/sp.cosh(2*s)
print('u(iii) ODE:', sp.simplify((sp.diff(uu, s) - (-2*(1-xh3)*uu + 2*xh3)).rewrite(sp.exp)))
pp = -sp.exp(-2*s)/sp.cosh(2*s)
print("p' - 2/cosh^2:", sp.simplify((sp.diff(pp, s) - 2/sp.cosh(2*s)**2).rewrite(sp.exp)))
print('u(ii):', sp.simplify(sp.diff(Aa*sp.exp(2*s)-2, s) - (2*(Aa*sp.exp(2*s)-2) + 4)))
xhe = 2/(1+sp.exp(2*s)); rpe = Aa*(1+sp.exp(-2*s))
print('eb logistic:', sp.simplify(sp.diff(xhe, s) + xhe*(2-xhe)), ' rho+:', sp.simplify(sp.diff(rpe, s) + xhe*rpe))

# eq ii-c-1-3: box on radial functions in R^{1+4}: d_t^2 - d_r^2 - 3/r d_r ; in (t*, r), rho=1/r
F = sp.Function('F')
tt = sp.symbols('t', real=True)
# u(t, r) = F(t - r, r) with t* = t - r
a1, a2 = sp.symbols('a1 a2')
expr_tr = None
TS, R = sp.symbols('TS R', positive=True)
Fu = F(TS, R)
# derivatives: d_t = d_TS ; d_r|_t = d_R - d_TS
dt = lambda e: sp.diff(e, TS)
dr = lambda e: sp.diff(e, R) - sp.diff(e, TS)
box = dt(dt(Fu)) - dr(dr(Fu)) - 3/R*dr(Fu)
rho = sp.symbols('rho', positive=True)
# rhs: -2 d_t* rho(rho d_rho - 3/2) + rho^2(-(rho d_rho)^2 + 2 rho d_rho), with rho d_rho = -R d_R
rdr = lambda e: -R*sp.diff(e, R)
rhs = -2*dt((1/R)*(rdr(Fu) - sp.Rational(3,2)*Fu)) + R**-2*(-rdr(rdr(Fu)) + 2*rdr(Fu))
print('eq ii-c-1-3 radial:', sp.simplify(box - rhs))
