"""W-NS04 c05: the two forms of (B) on exact models (sympy), L = D_t on R_t x R_x, l = tau, m = 1, H = d_t.

E1 (the gap family): s_k = s0 + k*t*l_inf, l_inf = tau/|(tau, xi)|. H s_k = k*l_inf: zero on Char, of both signs off
   Char at every distance, so the first form fails on every neighbourhood and the second holds; the split has
   f_- = 0, g~ = k.
E2 (rescaling, R2-AF point 4 in this model): s = s0 + xihat, a = exp(x) > 0. H_l s = 0 everywhere (first form holds on
   every neighbourhood); for L' = aL, H_(a l) s = -exp(x) tau^3/|(tau, xi)|^3, positive for tau < 0 at every distance
   from Char and zero on Char: the first form is not invariant under rescaling, the second is.
Control E3 (rem:ii-a1-hypotheses): s = s(t) increasing between E and B: H s = s'(t) > 0 at points of Char on the
   segment, so the second form fails too, as it must.
"""
import sympy as sp

res = []
def chk(name, cond):
    res.append((name, bool(cond))); print(('PASS' if cond else 'FAIL'), name)

t, x, tau, xi, k, s0 = sp.symbols('t x tau xi k s0', real=True)
X = (t, x); P = (tau, xi)
def Ham(a, b):
    return sum(sp.diff(a, P[i]) * sp.diff(b, X[i]) - sp.diff(a, X[i]) * sp.diff(b, P[i]) for i in range(2))
nrm = sp.sqrt(tau ** 2 + xi ** 2)
l = tau
linf = tau / nrm
# E1
sk = s0 + k * t * linf
Hs = sp.simplify(Ham(l, sk))
chk('E1a H s_k = k * l_inf', sp.simplify(Hs - k * linf) == 0)
chk('E1b zero on Char (tau = 0)', sp.simplify(Hs.subs(tau, 0)) == 0)
vals = [Hs.subs({k: 1, xi: 1, tau: sgn * sp.Rational(1, 10 ** j)}) for j in (3, 6, 12) for sgn in (1, -1)]
chk('E1c both signs at distances 1e-3, 1e-6, 1e-12 from Char: first form fails on every neighbourhood',
    all((v > 0) if i % 2 == 0 else (v < 0) for i, v in enumerate(vals)))
f_minus = Hs.subs(tau, 0); g_t = sp.simplify((Hs - f_minus) / linf)
chk('E1d split: f_- = 0 and g~ = k (bounded)', f_minus == 0 and sp.simplify(g_t - k) == 0)
# E2
s_e2 = s0 + xi / nrm
a = sp.exp(x)
chk('E2a H_l s = 0 everywhere (first form holds for L)', sp.simplify(Ham(l, s_e2)) == 0)
Hp = sp.simplify(Ham(a * l, s_e2))
chk('E2b H_(a l) s = -exp(x) tau^3/|(tau, xi)|^3', sp.simplify(Hp + sp.exp(x) * tau ** 3 / nrm ** 3) == 0)
chk('E2c zero on Char: the second form survives rescaling', sp.simplify(Hp.subs(tau, 0)) == 0)
vals2 = [Hp.subs({x: 0, xi: 1, tau: -sp.Rational(1, 10 ** j)}) for j in (3, 6, 12)]
chk('E2d positive for tau < 0 at distances 1e-3, 1e-6, 1e-12: the first form fails for L\' = aL', all(v > 0 for v in vals2))
# E3 control
sfun = sp.Function('s')(t)
Hs3 = Ham(l, sfun)
chk('E3 control: H s = s\'(t) on Char; with s\' > 0 on the segment the second form fails (rem example)',
    sp.simplify(Hs3.subs(tau, 0) - sp.diff(sfun, t)) == 0)
n_fail = sum(1 for _, ok in res if not ok)
print(f'{len(res) - n_fail} PASS, {n_fail} FAIL')
raise SystemExit(1 if n_fail else 0)
