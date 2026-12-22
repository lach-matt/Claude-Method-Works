"""k06: the one-way frame bound used for |d ell_inf| >= c_ell up to the faces, with controls. Exact (fractions/sympy).
If each chart coordinate field is a combination d_j = sum_i A_ij e_i of b-fields with |A_ij| <= A, then for any field
X = sum_j H_j d_j = sum_i h_i e_i one has h = A H, so max_j |H_j| >= max_i |h_i| / (n A)."""
from fractions import Fraction as Fr
import random, sympy as sp
res = []
def ok(name, cond): res.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name)
rnd = random.Random(20261218)
good = True; tight = Fr(0)
for trial in range(2000):
    n = rnd.randint(2, 6); Amax = Fr(rnd.randint(1, 9), rnd.randint(1, 9))
    A = [[Fr(rnd.randint(-100, 100), 100)*Amax for _ in range(n)] for _ in range(n)]
    Hv = [Fr(rnd.randint(-50, 50), rnd.randint(1, 50)) for _ in range(n)]
    h = [sum(A[i][j]*Hv[j] for j in range(n)) for i in range(n)]
    lhs = max(abs(v) for v in Hv); rhs = max(abs(v) for v in h)/(n*Amax)
    good &= lhs >= rhs
    if rhs: tight = max(tight, rhs/lhs)
ok(f'F1 max|H| >= max|h|/(n A) on 2000 exact random cases (largest ratio {float(tight):.3f} <= 1)', good and tight <= 1)
# the b-coefficients of a continuous e3b/b field nonzero at a point stay bounded below nearby: compactness, so a
# finite cover of the compact curve gives a uniform c; model at a corner x = y = 0 of [0,1)^2 with the b-frame
x, y = sp.symbols('x y', nonnegative=True)
h1 = 1 + x*sp.log(1 + y); h2 = y            # coefficients of X = h1 x d_x + h2 y d_y, continuous up to the corner
ok('F2 at the corner the b-coefficient h1 = 1, continuous: |h1| >= 1/2 on [0, 1/4]^2',
   all(h1.subs({x: sp.Rational(i, 16), y: sp.Rational(j, 16)}) >= sp.Rational(1, 2) for i in range(5) for j in range(5)))
# in log charts u = log x, v = log y the field is h1 d_u + h2 d_v: chart coefficients = b-coefficients (A = 1)
u, v = sp.symbols('u v', real=True)
ok('F3 in the log chart x d_x = d_u: the chart coefficient of X is h1, bounded below up to the face',
   sp.simplify(sp.diff(sp.exp(u), u)/sp.exp(u) - 1) == 0)
# control: in the plain chart (x, y) the coefficient of d_x is x h1 -> 0 at the face: no uniform lower bound
ok('N1 control: in the non-log chart the coefficient x*h1 of d_x tends to 0 at x = 0',
   sp.limit((x*h1).subs(y, 0), x, 0) == 0)
# control: the reverse relation alone (e_i bounded combinations of chart fields) does not give the bound
B = [[Fr(1), Fr(0)], [Fr(0), Fr(1, 10**6)]]  # e_1 = d_1, e_2 = 1e-6 d_2: bounded, but A = B^-1 is large
Hc = [Fr(0), Fr(1, 10**6)]; hb = [Fr(0), Fr(1)]  # X = 1e-6 d_2 = e_2
ok('N2 control: with only e = B d, |B| <= 1, a field with b-coefficient 1 can have chart coefficients 1e-6',
   max(abs(t) for t in Hc) < Fr(1, 1000) * max(abs(t) for t in hb))
nf = sum(1 for _, c in res if not c); print(f'{len(res) - nf} PASS, {nf} FAIL'); raise SystemExit(1 if nf else 0)
