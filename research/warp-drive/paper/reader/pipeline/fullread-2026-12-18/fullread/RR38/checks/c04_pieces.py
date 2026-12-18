"""RR38 check c04: rows T1 and T3 of the master potentials (l.1113-1140): Bernstein coefficients of Pi, exact, on the
stated intervals and pieces; the eta values and the products w_I >= 0.0455 and 0.0413. Exact rationals (sympy)."""
import sympy as sp
from sympy import Rational as R
y, t = sp.symbols('y t')

def ok(c, m):
    print(('OK   ' if c else 'FAIL ') + m)

def bern(poly, a, b):
    """Bernstein coefficients of poly(y) on [a, b], exact."""
    p = sp.Poly(sp.expand(poly.subs(y, a + (b - a)*t)), t)
    n = p.degree()
    c = [p.coeff_monomial(t**k) for k in range(n + 1)]
    return [sum(sp.binomial(j, k)/sp.binomial(n, k)*c[k] for k in range(j + 1)) for j in range(n + 1)]

eta = lambda v: (1 - v)*v**R(3, 2)
PiT1 = R(15, 2) - 61*y + 188*y**2 - R(728, 3)*y**3 + R(665, 6)*y**4
PiT3 = (8750 - 52800*y - 52305*y**2 + 661453*y**3 + 1153253*y**4 - 668761*y**5 - 2258994*y**6 - 1768052*y**7
        - 1623176*y**8 + 831312*y**9 + 3571104*y**10 + 2896704*y**11 + 777600*y**12)
DT3 = 4*(1 + 2*y)**4*(5 + 6*y)**3

for (a, b), pr in zip([(0, R(1, 4)), (R(1, 4), R(1, 2)), (R(1, 2), R(3, 4)), (R(3, 4), 1)], [0.641, 0.292, 0.193, 0.101]):
    m = min(bern(PiT1, a, b))
    ok(m >= sp.Float(pr), f"l.1115 T1 Bernstein min on [{a},{b}] = {float(m):.6f} >= {pr}")
for (a, b), pr in zip([(0, R(1, 2)), (R(1, 2), R(3, 4)), (R(3, 4), 1)], [228, 27800, 34900]):
    m = min(bern(PiT3, a, b))
    ok(m >= pr, f"l.1131 T3 Bernstein min on [{a},{b}] = {float(m):.3f} >= {pr}")

def pieces(rs, Pi, D, prs, wI, name):
    allok = True
    for (r1, r2), (e_pr, g_pr, w_pr) in zip(zip(rs[:-1], rs[1:]), prs):
        ya, yb = 1/r1**2, 1/r2**2
        emin = min(eta(ya), eta(yb))
        bmin = min(bern(Pi, ya, yb))
        gmin = bmin/(D.subs(y, yb) if D != 1 else 1)
        good = (sp.N(emin, 30) >= sp.Float(e_pr, 30) and sp.N(gmin, 30) >= sp.Float(g_pr, 30)
                and sp.Float(e_pr)*sp.Float(g_pr) >= sp.Float(w_pr) and sp.Float(w_pr) >= sp.Float(wI))
        allok &= bool(good)
        ok(good, f"{name} piece r {r1}-{r2}: eta_min={float(sp.N(emin)):.5f} ({e_pr}), G lower={float(sp.N(gmin)):.5f} ({g_pr}),"
                 f" product {float(sp.Float(e_pr)*sp.Float(g_pr)):.5f} >= {w_pr}")
    # D increasing in y (so D at the right end in y bounds it above on the piece)
    return allok

rT1 = [4, R(16, 5), R(13, 5), R(11, 5), 2, R(19, 10), R(17, 10), R(13, 10), R(6, 5)]
pT1 = [('0.01464', '3.119', '0.0456'), ('0.02753', '1.857', '0.0511'), ('0.04847', '0.9837', '0.0476'),
       ('0.07451', '0.6412', '0.0477'), ('0.09375', '0.5229', '0.049'), ('0.1054', '0.432', '0.0455'),
       ('0.1331', '0.4373', '0.0582'), ('0.1768', '0.3101', '0.0548')]
pieces(rT1, PiT1, 1, pT1, '0.0455', 'l.1116-1118 T1')
rT3 = [4, R(33, 10), R(29, 10), R(27, 10), R(13, 5), R(5, 2), R(12, 5), R(23, 10), R(11, 5), 2, R(17, 10), R(13, 10), R(6, 5)]
pT3 = [('0.01464', '3.014', '0.0441'), ('0.02527', '1.742', '0.044'), ('0.03612', '1.243', '0.0448'),
       ('0.04383', '1.048', '0.0459'), ('0.04847', '0.9003', '0.0436'), ('0.05376', '0.793', '0.0426'),
       ('0.05977', '0.7024', '0.0419'), ('0.06665', '0.6601', '0.0439'), ('0.07451', '0.5544', '0.0413'),
       ('0.09375', '0.4985', '0.0467'), ('0.1331', '0.3475', '0.0462'), ('0.1768', '0.3621', '0.064')]
pieces(rT3, PiT3, DT3, pT3, '0.0413', 'l.1131-1134 T3')
ok(sp.diff(DT3, y).subs(y, 0) > 0 and all(c >= 0 for c in sp.Poly(sp.expand(sp.diff(DT3, y)), y).all_coeffs()),
   "T3: D increasing in y on [0, 1]")
# the pieces cover I = [6/5, 4] in r
ok(rT1[0] == 4 and rT1[-1] == R(6, 5) and rT3[0] == 4 and rT3[-1] == R(6, 5), "pieces cover I")
print("done")
