"""Broad-wall (q = sigma R -> 0) expansion of the Alcubierre slice integral J(q) = I(q)/R, checked independently of the
collaboration's Wolfram sweep (PR #9 at 39fcb70, `verify_alcubierre_profile_parameter_sweep.wl`).

  f(r) = [tanh(sigma(r+R)) - tanh(sigma(r-R))]/(2 tanh(sigma R)),  I = int_0^oo r^2 f'(r)^2 dr,  w = q r/R:
  J(q) = (1/q) int_0^oo w^2 F_q'(w)^2 dw,  F_q(w) = [tanh(w+q) - tanh(w-q)]/(2 tanh q).

F_q is even in w, so it is a polynomial in s = sech^2 w at each order in q; with s'^2 = 4 s^2 (1 - s) the integrand is
w^2 times a polynomial in s, and J is a sum of moments M_m = int_0^oo w^2 sech^m w dw. The moment formula
M_m = 2^(m-3) Gamma(m/2)^2/Gamma(m) psi_1(m/2) is itself checked by quadrature. Exact coefficients through q^5, then
50-digit quadrature at the twelve q of the note's table.
python3 broadwall.py   (sympy, mpmath; exits 1 on any mismatch)"""
import sys
import sympy as sp
import mpmath as mp

ok = True
q, w, s, T = sp.symbols("q w s T", positive=True)

# ---- moment formula, by quadrature --------------------------------------------------------------------------------
mp.mp.dps = 40
def M_formula(m):
    return sp.Integer(2)**(m - 3)*sp.gamma(sp.Rational(m, 2))**2/sp.gamma(m)*sp.polygamma(1, sp.Rational(m, 2))
for m in (2, 4, 6, 8, 10, 12):
    quad = mp.quad(lambda u: u**2*mp.sech(u)**m, [0, 2, 8, 40, mp.inf])
    rel = abs(quad/sp.N(M_formula(m), 40) - 1)
    print(f"M_{m}: formula {sp.nsimplify(sp.simplify(M_formula(m)))}  quadrature rel. residual {mp.nstr(rel, 3)}")
    ok &= rel < mp.mpf(10)**-30

# ---- F_q(w) as a series in q, as polynomials in s --------------------------------------------------------------------
NQ = 6                                      # through q^5 in J
tw = sp.tanh(w)
num = sp.series(sp.tanh(w + q) - sp.tanh(w - q), q, 0, NQ + 2).removeO()
den = sp.series(2*sp.tanh(q), q, 0, NQ + 2).removeO()
Fq = sp.expand(sp.series(num/den, q, 0, NQ + 1).removeO())
Fq = sp.expand(Fq.rewrite(sp.tanh))
# every w-derivative of tanh is a polynomial in tanh; replace tanh(w) -> T, then T^2 -> 1 - s
derivs_ = {}
expr = Fq
for k in range(NQ + 3, 0, -1):
    dk = sp.diff(tw, w, k)
    expr = expr.subs(sp.Derivative(tw, (w, k)), dk)
expr = sp.expand(expr.subs(tw, T))
assert not expr.has(w), expr
polyF = sp.expand(sp.Poly(expr, T).as_expr())
assert all(e % 2 == 0 for (e,) in sp.Poly(polyF, T).monoms()), "F_q not even in tanh"
Fs = sp.expand(polyF.subs(T, sp.sqrt(1 - s)))
coeffs = [sp.factor(Fs.coeff(q, 2*k)) for k in range(NQ//2 + 1)]
print("F_q(w) = " + " + ".join(f"q^{2*k} [{c}]" for k, c in enumerate(coeffs)) + " + ...   (s = sech^2 w)")
ok &= sp.simplify(coeffs[0] - s) == 0 and sp.simplify(coeffs[1] - (s - s**2)) == 0

# ---- J(q) = (1/q) sum_k q^{2k} c_k, c_k from moments ---------------------------------------------------------------
dFds = sp.diff(Fs, s)
integrand = sp.expand(4*s**2*(1 - s)*dFds**2)          # w^2 times this, F' = (dF/ds) s'
c = []
for k in range(NQ//2):
    pk = sp.Poly(sp.expand(integrand.coeff(q, 2*k)), s)
    ck = sum(coef*M_formula(2*e) for (e,), coef in zip(pk.monoms(), pk.coeffs()))
    c.append(sp.nsimplify(sp.simplify(sp.expand_func(ck)), [sp.pi]))
for k, ck in enumerate(c):
    print(f"c_{k} (coefficient of q^{2*k - 1}) = {ck} = {sp.N(ck, 25)}")
claimed0, claimed1 = 2*sp.pi**2/45, sp.Rational(16, 45) - 4*sp.pi**2/315
print("c_0 equals 2 pi^2/45:", sp.simplify(c[0] - claimed0) == 0,
      "  c_1 equals 16/45 - 4 pi^2/315:", sp.simplify(c[1] - claimed1) == 0)
ok &= sp.simplify(c[0] - claimed0) == 0 and sp.simplify(c[1] - claimed1) == 0

# ---- 50-digit quadrature at the note's twelve q ---------------------------------------------------------------------
mp.mp.dps = 50
table = {"0.01": "43.8672107392570976964636", "0.025": "17.5517193344985921202102",
         "0.05": "8.7844952408343940184228", "0.1": "4.4095310649230427794441",
         "0.25": "1.8124249748428143130220", "0.5": "0.9945427665960074330889", "1": "0.6845905951325523662933",
         "2": "0.7724282599296170622751", "4": "1.3620283501297229509218", "8": "2.6801039994811196935687",
         "16": "5.3400513965299395345596", "32": "10.6700256982648345126900"}


def J(qq):
    qq = mp.mpf(qq)
    g = lambda u: u**2*((mp.sech(u + qq)**2 - mp.sech(u - qq)**2)/(2*mp.tanh(qq)))**2/qq
    return mp.quad(g, [0, qq, qq + 10, qq + 40, mp.inf])


cn = [mp.mpf(sp.N(ck, 60)) for ck in c]
print(" q       J(q) 50-digit quadrature        |J - table|   rel. res. 2-term   rel. res. 3-term")
for qs, tv in table.items():
    Jq = J(qs)
    qq = mp.mpf(qs)
    two = cn[0]/qq + cn[1]*qq
    three = two + cn[2]*qq**3
    d = abs(Jq - mp.mpf(tv))
    print(f" {qs:6s}  {mp.nstr(Jq, 28):30s}  {mp.nstr(d, 3):10s}  {mp.nstr((Jq - two)/Jq, 6):16s}  "
          f"{mp.nstr((Jq - three)/Jq, 6)}")
    ok &= d < mp.mpf(10)**-21
    if qq <= mp.mpf("0.1"):
        ok &= abs((Jq - two)/Jq) < mp.mpf("5e-6") and abs(Jq - two) < abs(Jq - cn[0]/qq)

# ---- the minimum the note places near q = 1.2 ------------------------------------------------------------------------
mp.mp.dps = 30
qmin = mp.findroot(lambda qq: mp.diff(J, qq), 1.2)
print(f"minimum of J: q = {mp.nstr(qmin, 12)}, J = {mp.nstr(J(qmin), 15)}")
print("PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
