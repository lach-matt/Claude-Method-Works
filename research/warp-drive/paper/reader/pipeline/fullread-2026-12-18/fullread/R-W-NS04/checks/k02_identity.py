"""k02: the identity of the second form, H = rho^(-1) H_(ell_inf) - m ell_inf rho^(-2) H_rho, with H := rho^(m-1) H_ell and
ell_inf := rho^m ell. Exact (sympy), on T*R^2 with x-dependent symbols, for m = 1, 2, 3, applied to a generic g."""
import sympy as sp
t, x, tau, xi = sp.symbols('t x tau xi', real=True)
g = sp.Function('g')(t, x, tau, xi)
def H(f, u):
    return (sp.diff(f, tau)*sp.diff(u, t) + sp.diff(f, xi)*sp.diff(u, x)
            - sp.diff(f, t)*sp.diff(u, tau) - sp.diff(f, x)*sp.diff(u, xi))
res = []
def ok(name, cond): res.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name)
rho = (tau**2 + (1 + x**2)*xi**2 + x*tau*xi/3)**sp.Rational(-1, 2)     # positive elliptic, degree -1, x-dependent
ells = {1: (1 + x**2)*tau + sp.sin(t)*xi,
        2: xi**2 - (1 + x**2)*tau**2 + x*t*tau*xi,
        3: tau**3 - (2 + sp.cos(x))*tau*xi**2 + t*xi**3}
for m, ell in ells.items():
    ell_inf = rho**m*ell
    lhs = rho**(m - 1)*H(ell, g)
    rhs = rho**(-1)*H(ell_inf, g) - m*ell_inf*rho**(-2)*H(rho, g)
    ok(f'I{m} identity at m = {m}', sp.simplify(sp.expand(lhs - rhs)) == 0)
    bad1 = rho**(-1)*H(ell_inf, g) + m*ell_inf*rho**(-2)*H(rho, g)
    ok(f'N{m}a control at m = {m}: the opposite sign fails', sp.simplify(sp.expand(lhs - bad1)) != 0)
    bad2 = rho**(-1)*H(ell_inf, g) - m*ell_inf*rho**(-1)*H(rho, g)
    ok(f'N{m}b control at m = {m}: rho^(-1) in place of rho^(-2) fails', sp.simplify(sp.expand(lhs - bad2)) != 0)
# Char(L) = {ell_inf = 0} and on it H = rho^(-1) H_(ell_inf): the chart coefficients of H are linear in d ell_inf there
m = 2; ell = ells[2]; ell_inf = rho**m*ell
pt = {t: 0, x: 0, tau: 1, xi: 1}       # ell = 1 - 1 + 0 = 0: a characteristic point
ok('C1 the test point is characteristic', sp.simplify(ell.subs(pt)) == 0)
vec = [sp.diff(ell_inf, tau), sp.diff(ell_inf, xi), -sp.diff(ell_inf, t), -sp.diff(ell_inf, x)]
Hc = [sp.simplify((rho**(m - 1)*c).subs(pt)) for c in
      [sp.diff(ell, tau), sp.diff(ell, xi), -sp.diff(ell, t), -sp.diff(ell, x)]]
Vc = [sp.simplify((c/rho).subs(pt)) for c in vec]
ok('C2 at a characteristic point the coefficients of H are those of rho^(-1) H_(ell_inf)',
   all(sp.simplify(a - b) == 0 for a, b in zip(Hc, Vc)))
nf = sum(1 for _, c in res if not c); print(f'{len(res) - nf} PASS, {nf} FAIL'); raise SystemExit(1 if nf else 0)
