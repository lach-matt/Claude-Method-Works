"""RR38 check c03: the scalar-type block at zero energy (lem:rb-roots-point, lem:rb-indicial-explicit,
prop:rb-quasimode-point, the l <= 19,991 arithmetic). Exact rationals (sympy) for the quasimode quotients;
mpmath at 60 digits for the roots of det N^y_l built from the explicit indicial family."""
import sympy as sp
from mpmath import mp, mpf, findroot, sqrt
mp.dps = 60
R = sp.Rational
iota = sp.Symbol('iota')

def ok(c, m):
    print(('OK   ' if c else 'FAIL ') + m)

gC, gU, eU = R(10**6), R(1, 100), R(1, 100)
vC, eC = R(1, 2), R(1, 102400)

def Nmat(l, it):
    kap = l*(l + 2)
    w = kap + 2*it - it**2
    def W(y):
        return [w*y[0], (w + 3)*y[1] - 2*kap*y[3], (w + 6)*y[2] - 4*kap*y[4] - 6*y[5], -2*y[1] + (w - 1)*y[3],
                -2*y[2] + (w + 4)*y[4] + 2*y[5] - R(4, 3)*(kap - 3)*y[6], -2*y[2] + R(4, 3)*kap*y[4] + (w + 2)*y[5],
                -4*y[4] + (w - 4)*y[6]]
    def G(y):
        return [R(1, 2)*(y[0] + y[2]) + R(3, 2)*y[5], y[1], R(1, 2)*(y[0] + y[2]) - R(3, 2)*y[5], y[3], y[4],
                R(1, 2)*(y[0] - y[2] - y[5]), y[6]]
    def D(i, y):
        return [(i - 3)*y[1] + kap*y[3], (i - 3)*y[2] + kap*y[4] + 3*y[5], (i - 4)*y[4] - y[5] + R(2, 3)*(kap - 3)*y[6]]
    def S(i, o):
        return [0, -R(1, 2)*i*o[0], -i*o[1], R(1, 2)*o[0], R(1, 2)*(o[1] - (i + 1)*o[2]), o[1] - R(kap, 3)*o[2], o[2]]
    def EC(o):
        return [gC*x for x in [R(2, 3)*((2 + eC)*o[0] - (1 - eC)*vC*o[1]), o[1] - vC*o[0],
                               R(2, 3)*((1 - eC)*o[0] - (2 + eC)*vC*o[1]), o[2], -vC*o[2], R(2, 3)*(1 - eC)*(o[0] + vC*o[1]), 0]]
    def EU(y):
        return [gU*x for x in [(2 - eU)*y[0] + eU*(y[2] + 3*y[5]), 2*y[1], 2*y[3]]]
    drop = [3, 4, 6] if l == 0 else ([6] if l == 1 else [])
    keep = [j for j in range(7) if j not in drop]
    def cut_o(o):
        return [o[0], o[1], 0] if l == 0 else o
    def cut_y(y):
        return [0 if j in drop else y[j] for j in range(7)]
    def N(y):
        y = cut_y(y)
        a = W(y)
        b = EC(cut_o(D(it, G(y))))
        o = cut_o(EU(y))
        c1 = S(it + 1, o); c2 = EC(o)
        out = [R(1, 2)*a[j] + b[j] + c1[j] + c2[j] for j in range(7)]
        return cut_y(out)
    M = sp.zeros(len(keep), len(keep))
    for jj, j in enumerate(keep):
        e = [0]*7; e[j] = 1
        col = N(e)
        for ii, i in enumerate(keep):
            M[ii, jj] = sp.expand(col[i])
    return M, keep, kap

def nu2(kap):
    return [1, 2, 1, 2*kap, 2*kap, 3, R(2, 3)*kap*(kap - 3)]

# ---- roots of det N^y_l near 1 (lem:rb-roots-point) from the explicit family
for l, lo, hi in [(0, '1.00007474375', '1.00007474385'), (2, '1.00000293235', '1.00000293245'),
                  (4, '1.00001692235', '1.00001692245')]:
    M, keep, kap = Nmat(l, iota)
    d = sp.Poly(sp.expand(M.det()), iota)
    # remove the double root 1 at l = 0 (D = (iota - 1)^2 removes it in N^n; here count it)
    f = lambda x: mpf(sp.N(d.eval(sp.Rational(x)), 80)) if False else None
    coeffs = [sp.Rational(c) for c in d.all_coeffs()]
    def ev(x):
        x = mpf(x); s = mpf(0)
        for c in coeffs:
            s = s*x + mpf(c.p)/mpf(c.q)
        return s
    a, b = ev(lo), ev(hi)
    ok(a*b < 0, f"det N^y_{l} changes sign on ({lo}, {hi}): {mp.nstr(a, 8)}, {mp.nstr(b, 8)}")
    r = findroot(ev, (mpf(lo), mpf(hi)), solver='bisect' if False else 'anderson')
    print(f"   root at l={l}: {mp.nstr(r, 15)}  degree {d.degree()}")
    # roots of the full polynomial with real part in (1, r]: count by numerical roots
    allr = sp.Poly(d, iota).nroots(n=30, maxsteps=200)
    inside = [z for z in allr if 1 + sp.Float('1e-12') < sp.re(z) <= r + sp.Float('1e-20')]
    print(f"   roots with Re in (1, root]: {inside}")
    near1 = [z for z in allr if abs(z - 1) < sp.Float('1e-6')]
    print(f"   roots within 1e-6 of 1: {near1}")

# ---- the c_k sums (orientation: the text's own sums)
mp.dps = 50
data = {'C': (['1.4948443959375e-4', '-1.999957171827171875', '-2.999994234375e-6', '-1e-12'], '7.474375e-5', '7.474385e-5',
              ('1.4071e-10', '-5.9280e-11')),
        'P2': (['1.131875750625e-9', '-3.9186117873477253125e-4', '2.000144656033436956015625', '-1.999958171536796769234375'],
               '2.93235e-6', '2.93245e-6', ('1.6962e-16', '-3.7843e-14')),
        'P4': (['1.4261642521875e-8', '-8.7661649198425078125e-4', '2.000224654883184362015625', '-1.999958171408796889734375'],
               '1.692235e-5', '1.692245e-5', ('1.7929e-14', '-6.2962e-14'))}
for k, (cs, em, ep, (pm, pp)) in data.items():
    c = [mpf(x) for x in cs]
    s = lambda e: c[0] + c[1]*e + c[2]*e**2 + c[3]*e**3
    sm, sp_ = s(mpf(em)), s(mpf(ep))
    def trunc_ok(v, printed):  # the text prints the leading digits followed by an ellipsis: truncation, not rounding
        mant, ex = printed.split('e'); m = mpf(mant); e = int(ex); step = mpf(10)**(e - (len(mant.split('.')[1])))
        x = v/mpf(10)**e*mpf(10)**e
        return (m*mpf(10)**e <= v < m*mpf(10)**e + step) if v > 0 else (m*mpf(10)**e - step < v <= m*mpf(10)**e)
    ok(sm > 0 and sp_ < 0 and trunc_ok(sm, pm) and trunc_ok(sp_, pp),
       f"l.1787-1790 {k}: sums {mp.nstr(sm, 6)}, {mp.nstr(sp_, 6)} (printed {pm}..., {pp}...)")
    # tail bound
    ok(mpf('5e-6')*mpf('2e-5')**4 + mpf('4e-12')*mpf('2e-5')**5 + mpf('1e-18')*mpf('2e-5')**6 < mpf('1e-24'), f"   tail bound {k}")
    ok(abs(sp_) > mpf('1e-24') and abs(sm) > mpf('1e-24'), f"   sums dominate the tail {k}")

# ---- quasimode quotients (prop:rb-quasimode-point), exact
cases = [(0, 1, [100000000000000, 1007162254783, 57142808753792, 61891238140479], '6.99009e8', '1.57349e14'),
         (2, 1, [782915609357549, -995884630547290, 1000000000000000, -250929960117404, 273234393610333, -38274812163262,
                 220595097238448], '2.20608e9', '2.66468e15'),
         (4, 1, [-886797550484807, 1000000000000000, -870236443529540, 84073284652201, -69161735576493, -61546428884644,
                 -13333857961543], '1.55977e10', '2.04541e15'),
         (0, R(1, 2), [10000000000, 80667681, 6427240362, 6743687111], '3.80090e8', '1.66659e10'),
         (2, R(1, 2), [10000000000, -6663265206, 8414267379, -2107384764, 1619495356, 3474019763, 1429871770],
          '9.71275e8', '2.15254e10'),
         (4, R(1, 2), [10000000000, -6522392505, 6893152374, -687784430, 356595656, 3568156727, 73656247],
          '1.05160e9', '1.73616e10')]
quot_pr = ['3.14128e-6', '2.61805e-7', '1.49554e-6', '0.0203988', '0.0148362', '0.0120540']
bound_pr = ['3.1413e-6', '2.6181e-7', '1.4956e-6', '0.0204', '0.0149', '0.0121']
mp.dps = 40
for (l, beta, w, Npr, wpr), qpr, bpr in zip(cases, quot_pr, bound_pr):
    M, keep, kap = Nmat(l, beta)
    wv = sp.Matrix([sp.Integer(x) for x in w])
    Nw = M*wv
    n2 = nu2(kap)
    Nn2 = sum(n2[j]*Nw[i]**2 for i, j in enumerate(keep))
    wn2 = sum(n2[j]*wv[i]**2 for i, j in enumerate(keep))
    Nn = sqrt(mpf(Nn2.p)/Nn2.q); wn = sqrt(mpf(wn2.p)/wn2.q)
    fac = sqrt(1 + mpf(beta.p if hasattr(beta, 'p') else beta)**2/(mpf(beta.q) if hasattr(beta, 'q') else 1)**2 + kap) \
        if False else sqrt(mpf(1) + (mpf(sp.Rational(beta).p)/sp.Rational(beta).q)**2 + kap)
    q = Nn/(fac*wn)
    ok(Nn < mpf(Npr) and wn > mpf(wpr) and q < mpf(qpr) and q < mpf(bpr),
       f"l.2025-2045 l={l}, beta={beta}: |Nw|={mp.nstr(Nn, 8)} (<{Npr}), |w|={mp.nstr(wn, 8)} (>{wpr}), quotient={mp.nstr(q, 8)} (<{qpr})")
    # the printed quotient bound from the printed norms
    facpr = {(0, 1): '1.41421', (2, 1): '3.16227', (4, 1): '5.09901', (0, R(1, 2)): '1.11803', (2, R(1, 2)): '3.04138',
             (4, R(1, 2)): '5.02493'}[(l, beta)]
    qq = mpf(Npr)/(mpf(facpr)*mpf(wpr))
    ok(qq < mpf(qpr) and fac > mpf(facpr), f"   printed norms give {mp.nstr(qq, 8)} < {qpr}; factor {mp.nstr(fac, 8)} > {facpr}")
ok(1/mpf('2.6181e-7') > mpf('3.8195e6') and mpf('3.8195e6') > mpf('3.81e6'), f"l.2047 1/2.6181e-7 = {1/mpf('2.6181e-7')}")

# ---- scalar model: least singular value of (1/2)(iota(2 - iota) + kappa) at beta = 1, divided by (1 + 1 + kappa)^(1/2)
for l in [0, 1, 2, 5, 100]:
    kap = l*(l + 2)
    ok(sp.Rational(1, 2)*(1*(2 - 1) + kap) == sp.Rational(kap + 1, 2), f"l.1927 scalar model value at l={l}")

# ---- lem:rb-m33 and the threshold l <= 19,991
r = sp.Symbol('r', positive=True)
a = R(1, 200)
M33 = -(gC*a*r - 1)/r**3
ok(sp.simplify(M33 - (-(5000*r - 1)/r**3)) == 0 and M33.subs(r, R(1, 2)) == -19992, f"l.2066/2104 M_33(1/2) = {M33.subs(r, R(1, 2))}")
print("done")
