"""k01: the gap is real (model), and the second form holds where the first fails. Exact (sympy).
Model: L = D_t on T*R^2, coordinates (t, x; tau, xi), m = 1, so H = H_ell = d_t. Order s = s0 + k t tauhat."""
import sympy as sp
t, x, tau, xi, s0 = sp.symbols('t x tau xi s0', real=True)
k = sp.symbols('k', positive=True)
def H(f, g):
    return (sp.diff(f, tau)*sp.diff(g, t) + sp.diff(f, xi)*sp.diff(g, x)
            - sp.diff(f, t)*sp.diff(g, tau) - sp.diff(f, x)*sp.diff(g, xi))
res = []
def ok(name, cond): res.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name)
m = 1; ell = tau; rho = 1/sp.sqrt(tau**2 + xi**2); tauhat = tau/sp.sqrt(tau**2 + xi**2)
HH = lambda g: sp.simplify(rho**(m - 1)*H(ell, g))
F = HH(s0 + k*t*tauhat)
ok('G1 H s = k tauhat', sp.simplify(F - k*tauhat) == 0)
ok('G2 second form: H s = 0 on Char = {tau = 0}', sp.simplify(F.subs(tau, 0)) == 0)
ok('G3 first form fails: H s > 0 at (tau, xi) = (1, 1), off Char',
   F.subs({tau: 1, xi: 1}) > 0)
eps = sp.symbols('eps', positive=True)
ok('G3b ... and at (tau, xi) = (eps, 1), arbitrarily near Char, H s > 0', sp.simplify(F.subs({tau: eps, xi: 1})) > 0)
lam = sp.symbols('lam', positive=True)
term = (2*F*sp.log(rho)).subs({tau: lam*eps, xi: lam})
ok('G4 the last term 2(H s) log rho of Q_eps -> -oo along each ray tauhat > 0 (C_z cannot absorb it)',
   sp.limit(term, lam, sp.oo) == -sp.oo)
ell_inf = sp.simplify(rho**m*ell)
ok('G5 ell_inf = rho^m ell = tauhat', sp.simplify(ell_inf - tauhat) == 0)
ok('G6 split F = f_- + gt ell_inf with f_- = 0, gt = k', sp.simplify(F - (0 + k*ell_inf)) == 0)
# the extra term: along the flow, H(rho^(-2kk)) with H kk = F = f_- + gt ell_inf; the g-part gives +2 a^2 gt ell_inf log(1/rho)
sig = sp.symbols('sigma'); r = sp.Function('r')(sig); kk = sp.Function('kk')(sig)
fm, gt, li, mm = sp.symbols('f_m g_t l_inf m', real=True)
d = sp.diff(r**(-2*kk), sig)
d = d.subs(sp.Derivative(kk, sig), fm + gt*li)
extra = sp.expand(sp.simplify(d/r**(-2*kk))).coeff(gt)
ok('G7 the g-part of H(rho^(-2k)) / rho^(-2k) is -2 gt ell_inf log rho = +2 gt ell_inf log(1/rho), rho > 0',
   sp.simplify(extra + 2*li*sp.log(r)) == 0)
rh, el = sp.symbols('rho ell', positive=True)
mu = rh**(-(mm - 1)); upsilon_over = 2*gt*rh*sp.log(1/rh)
ok('G8 mu * 2 gt ell_inf log(1/rho) = upsilon * ell with ell_inf = rho^m ell, upsilon = 2 gt rho log(1/rho)',
   sp.simplify(mu*2*gt*(rh**mm*el)*sp.log(1/rh) - upsilon_over*el) == 0)
# negative controls
F1 = HH(s0 - k*t)
ok('N1 control s = s0 - k t: first form holds, H s = -k <= 0 everywhere', sp.simplify(F1 + k) == 0)
F2 = HH(s0 + k*t)
ok('N2 control s = s0 + k t (the remark example): H s = k > 0 on Char, both forms fail', sp.simplify(F2.subs(tau, 0) - k) == 0)
termN = (2*F1*sp.log(rho)).subs({tau: lam*eps, xi: lam})
ok('N3 control: for s = s0 - k t the log term -> +oo (favourable), not -oo', sp.limit(termN, lam, sp.oo) == sp.oo)
ok('N4 control: the wrong sign in G7 is detected', sp.simplify(extra - 2*li*sp.log(r)) != 0)
nf = sum(1 for _, c in res if not c); print(f'{len(res) - nf} PASS, {nf} FAIL'); raise SystemExit(1 if nf else 0)
