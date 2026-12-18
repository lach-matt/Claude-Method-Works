"""RR12 check 08: bounded frequencies -- lem:ii-f-5-4 (the Bessel reduction, weights, adjoint) and lem:ii-f-5-8
(the conjugation eq:ii-f-5-11, the Fourier substitution eq:ii-f-5-12, the reduction eq:ii-f-5-13, the exponents
eq:ii-f-5-14). sympy exact; mpmath for the Bessel asymptotics."""
import sympy as sp, mpmath as mp
ok = True
def check(name, cond):
    global ok
    good = bool(cond)
    ok &= good
    print(("PASS " if good else "FAIL ") + name)

t, s_ = sp.symbols('t s', positive=True)
sig, mu, kap, nu = sp.symbols('sigma mu kappa nu')
w = sp.Function('w')(t)
tdt = lambda g: t*sp.diff(g, t)
p = sp.I*sig + mu
lhs = sp.expand((tdt(tdt(t**p*w) - 2*mu*t**p*w) - 2*sp.I*sig*(tdt(t**p*w) - 2*mu*t**p*w))/t**p)
nuv = mu - sp.I*sig
rhs = sp.expand(tdt(tdt(w)) - nuv**2*w)
check("(t d_t - 2i sigma)(t d_t - 2 mu) t^p = t^p (t d_t + nu)(t d_t - nu), p = i sigma + mu, nu = mu - i sigma",
      sp.simplify(lhs - rhs) == 0)
# -1/2(...) w + kappa^2 t^2 w = 0  <=>  ((t d_t)^2 - nu^2 - 2 kappa^2 t^2) w = 0 ; s = sqrt2 kappa t
W = sp.Function('W')
expr = (tdt(tdt(W(sp.sqrt(2)*kap*t))) - nu**2*W(sp.sqrt(2)*kap*t) - 2*kap**2*t**2*W(sp.sqrt(2)*kap*t))
ss = sp.symbols('ss', positive=True)
bes = (ss**2*sp.diff(W(ss), ss, 2) + ss*sp.diff(W(ss), ss) - (ss**2 + nu**2)*W(ss))
check("modified Bessel equation in s = sqrt2 kappa t",
      sp.simplify(expr.subs(t, ss/(sp.sqrt(2)*kap)).doit() - bes) == 0 if True else False)
mp.mp.dps = 30
for fn, nm in [(mp.besselk, "K_nu"), (mp.besseli, "I_nu")]:
    res = 0
    for nv in [mp.mpc(0.7, 0.3), mp.mpc(2.2, -1.1)]:
        for sv in [mp.mpf('0.4'), mp.mpf('2.5')]:
            F_ = lambda q: fn(nv, q)
            r_ = sv**2*mp.diff(F_, sv, 2) + sv*mp.diff(F_, sv) - (sv**2 + nv**2)*F_(sv)
            res = max(res, abs(r_)/max(1, abs(F_(sv))))
    check(f"{nm} solves it (mpmath residual {mp.nstr(res, 3)})", res < 1e-15)
# weights: u = t^p w, u in t^alpha L^2 <=> w in t^(alpha - Re p) L^2, Re p = -Im sigma + Re mu
al, ims, rem = sp.symbols('alpha Im_sigma Re_mu', real=True)
a = al + ims - rem
check("a < Re nu <=> alpha < 2 Re mu", sp.simplify((rem + ims - a) - (2*rem - al)) == 0)
check("a > -Re nu <=> alpha > -2 Im sigma", sp.simplify((a + (rem + ims)) - (al + 2*ims)) == 0)
# asymptotics (mpmath): K_nu(s) ~ 1/2 Gamma(nu)(s/2)^-nu at 0, Re nu > 0; growth of I_nu
mp.mp.dps = 30
for nv in [mp.mpc(0.7, 0.3), mp.mpc(2.2, -1.1)]:
    sv = mp.mpf('1e-12')
    r_ = mp.besselk(nv, sv)/(mp.gamma(nv)/2*(sv/2)**(-nv))
    check(f"K_nu small-s asymptotic, nu = {nv}", abs(r_ - 1) < 1e-6)
    sv = mp.mpf(60)
    check(f"I_nu ~ e^s/sqrt(2 pi s) at s = 60, nu = {nv}", abs(mp.besseli(nv, sv)*mp.sqrt(2*mp.pi*sv)*mp.e**(-sv) - 1) < 0.05)
    check(f"K_nu ~ sqrt(pi/2s) e^-s at s = 60, nu = {nv}", abs(mp.besselk(nv, sv)/(mp.sqrt(mp.pi/(2*sv))*mp.e**(-sv)) - 1) < 0.05)
    # Wronskian W{K, I} = I K' - I' K ... DLMF 10.28.2: W{K_nu, I_nu} = 1/s
    sv = mp.mpf('1.3')
    Wr = mp.besselk(nv, sv)*mp.diff(lambda q: mp.besseli(nv, q), sv) - mp.diff(lambda q: mp.besselk(nv, q), sv)*mp.besseli(nv, sv)
    check(f"Wronskian W{{K,I}} = 1/s, nu = {nv}", abs(Wr*sv - 1) < 1e-15)
# adjoint: v = t^p w, p = i conj(sigma) - conj(mu): (t d_t + 2 conj mu)(t d_t - 2 i conj sigma) -> order conj(nu)
sb, mb = sp.symbols('sigmabar mubar')
pp = sp.I*sb - mb
lhs2 = sp.expand((tdt(tdt(t**pp*w) - 2*sp.I*sb*t**pp*w) + 2*mb*(tdt(t**pp*w) - 2*sp.I*sb*t**pp*w))/t**pp)
rhs2 = sp.expand(tdt(tdt(w)) - (sp.I*sb + mb)**2*w)
check("adjoint: order i conj(sigma) + conj(mu) = conj(nu)", sp.simplify(lhs2 - rhs2) == 0)
sr, si = sp.symbols('s_r s_i', real=True); mr, mi = sp.symbols('m_r m_i', real=True)
check("i conj(sigma) + conj(mu) = conj(mu - i sigma)",
      sp.simplify((sp.I*(sr - sp.I*si) + (mr - sp.I*mi)) - sp.conjugate((mr + sp.I*mi) - sp.I*(sr + sp.I*si))) == 0)

# lem:ii-f-5-8: conjugation, v = 1/R
R, v = sp.symbols('R v', positive=True)
g = sp.Function('g')
check("R^(i sigma) R d_R R^(-i sigma) = R d_R - i sigma",
      sp.simplify(R**(sp.I*sig)*R*sp.diff(R**(-sp.I*sig)*g(R), R) - (R*sp.diff(g(R), R) - sp.I*sig*g(R))) == 0)
G = g(1/R)
check("R d_R = -v d_v (v = 1/R)", sp.simplify((R*sp.diff(G, R)) - (-v*sp.diff(g(v), v)).subs(v, 1/R)) == 0)
check("R^2 d_R = -d_v", sp.simplify((R**2*sp.diff(G, R)) - (-sp.diff(g(v), v)).subs(v, 1/R)) == 0)
# Fourier: F g(rhat) = int e^{i rhat v} g dv ; F(d_v g) = -i rhat F g ; F(v g) = -i d_rhat F g ; F(v d_v g) = -(rhat d + 1) F g
rh = sp.symbols('rhat', real=True)
gg = sp.exp(-v**2)                      # test function on R (extended to all v)
vv = sp.symbols('vv', real=True)
gg = sp.exp(-vv**2)
Fo = lambda q: sp.integrate(sp.exp(sp.I*rh*vv)*q, (vv, -sp.oo, sp.oo))
Fg = sp.simplify(Fo(gg))
check("F(d_v g) = -i rhat F g", sp.simplify(Fo(sp.diff(gg, vv)) + sp.I*rh*Fg) == 0)
check("F(v d_v g) = -(rhat d_rhat + 1) F g", sp.simplify(Fo(vv*sp.diff(gg, vv)) + (rh*sp.diff(Fg, rh) + Fg)) == 0)
c_, S = sp.symbols('c S')
# eq5-12 first term: -2(-i rhat)(-(rhat d + 1) + i sigma - c - S) = 2 i rhat(-rhat d + i sigma - (c+1) - S)
D = sp.symbols('D')   # stands for rhat d_rhat (commutes with constants here)
check("eq5-12 first term", sp.expand(-2*(-sp.I*rh)*(-(D + 1) + sp.I*sig - c_ - S) - 2*sp.I*rh*(-D + sp.I*sig - (c_ + 1) - S)) == 0)
# conjugation by rhat^(1 - i sigma): D -> D - 1 + i sigma
check("eq5-13: -D + i sigma - (c+1) - S -> -D - c - S", sp.expand(-(D - 1 + sp.I*sig) + sp.I*sig - (c_ + 1) - S - (-D - c_ - S)) == 0)
check("eq5-13: -D - 1 + i sigma -> -D", sp.expand(-(D - 1 + sp.I*sig) - 1 + sp.I*sig + D) == 0)
check("rhat^(1-i sigma) rhat d rhat^-(1-i sigma) = rhat d - (1 - i sigma)",
      sp.simplify(rh**(1 - sp.I*sig)*rh*sp.diff(rh**(-(1 - sp.I*sig))*g(rh), rh) - (rh*sp.diff(g(rh), rh) - (1 - sp.I*sig)*g(rh))) == 0)
# exponents eq5-14
gI, gcf, im, eps = sp.symbols('gamma_I gamma_cf Im_sigma epsilon', real=True)
a_ = gI + im; b_ = gcf - im
check("sctf exponent: (1 + a) - (1 + Im sigma) = gamma_I", sp.simplify((1 + a_) - (1 + im) - gI) == 0)
for gv, iv in [(1, 0), (sp.Rational(1, 2), sp.Rational(-1, 3)), (2, 3), (-1, 2)]:
    lhs3 = sp.Min(gv - iv - 1, 0) + 1 + iv
    check(f"ztf exponent min(b-1,0)+1+Im = min(gamma_cf, 1+Im) at (gcf,Im)=({gv},{iv})", sp.simplify(lhs3 - sp.Min(gv, 1 + iv)) == 0)
check("-min(gcf, 1+Im) = max(-gcf, -1-Im)", all(sp.simplify(-sp.Min(gv, 1 + iv) - sp.Max(-gv, -1 - iv)) == 0
      for gv, iv in [(1, 0), (sp.Rational(1, 2), sp.Rational(-1, 3)), (2, 3), (-1, 2)]))
# rho_0f^2 = v/(1+v), rho_K = 1/(1+v) with v = 1/R
check("rho_0f^2 = v/(1+v)", sp.simplify((1/(1 + 1/v)) - v/(1 + v)) == 0)
check("rho_K = 1/(1+v)", sp.simplify((1/v)/(1 + 1/v) - 1/(1 + v)) == 0)
print("ALL PASS" if ok else "SOME FAIL")
