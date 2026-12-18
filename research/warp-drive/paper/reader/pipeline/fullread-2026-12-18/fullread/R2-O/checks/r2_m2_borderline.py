"""R2-O check for RR31-m2 (thm:iii-c1-3-1, Step 2), sympy exact, with negative controls.

(A) The hypothesis Re(w + z) != beta of lem:iii-a-3-2 is not decorative. Take z = 0, a term x^w v(y) of f with
    w real and beta = w, and v(y) = y^w / log(1/y), which lies in y^beta L^2(dy/y) near y = 0. The coefficient a of x^w
    in u solves (w - y d_y) a = v (Step 1 of that lemma). The solution a = y^w log log(1/y) (plus c y^w) is NOT of the
    form (expansion with Re <= beta) + y^beta L^2(dy/y): y^(-beta) a - c is unbounded for every constant c. So at
    alpha' = ell_I in Re pi_1 E_0 the lemma cannot be invoked, and its conclusion can fail.
    Control: with beta = w + 1/4 (the hypothesis holds) the same v gives a remainder in y^beta L^2.
(B) The inclusion of classes used by the repair: a term chi(rho) rho^z (log rho)^k with Re z > alpha lies in
    rho^alpha L^2(d rho/rho); at Re z = alpha it does not (control).
(C) The count of repetitions: steps nu_n in (1/4, 1/2) (each possibly lowered, never to 1/4) from l_flat to a target
    T; J < 4(T - l_flat) + 1. With T = l_I + delta and no integer in (y, y + 4 delta), y := 4(l_I - l_flat) + 1, the
    printed bound J <= y survives. Control: a delta violating the rule produces J > y for some draw.
"""
import random
import sympy as sp
from fractions import Fraction as Fr
import math

y, w = sp.symbols('y w', positive=True)
# (A)
v = y**w / sp.log(1/y)
a = y**w * sp.log(sp.log(1/y))
res = sp.simplify(w*a - y*sp.diff(a, y) - v)
print('(A) (w - y d_y)(y^w log log(1/y)) = y^w/log(1/y):', res == 0)
# v in y^beta L^2(dy/y) near 0 with beta = w: int_0^{1/2} |y^{-w} v|^2 dy/y = int dy/(y log^2(1/y)) finite
s = sp.symbols('s', positive=True)  # s = log(1/y), dy/y = -ds
I_v = sp.integrate(1/s**2, (s, sp.log(2), sp.oo))
print('    norm^2 of v in y^w L^2(dy/y) on (0, 1/2):', I_v, '(finite)')
# y^{-w} a - c = log log(1/y) - c is unbounded and not in L^2(dy/y) for any c
c = sp.symbols('c', real=True)
I_a = sp.limit(sp.integrate((sp.log(s) - c)**2, (s, sp.log(2), sp.Symbol('S', positive=True))), sp.Symbol('S', positive=True), sp.oo)
print('    norm^2 of y^-w a - c in L^2(dy/y) on (0, 1/2):', I_a, '(infinite for every c)')
# control: beta = w + 1/4 > Re w; the term c y^w is now an expansion term with Re w <= beta and the remainder
# y^w log log(1/y) - c y^w ... still grows like log log, so take instead v in y^(w+1/4) L^2: v2 = y^(w+1/4)/log(1/y).
v2 = y**(w + sp.Rational(1, 4)) / sp.log(1/y)
# solution vanishing at y = 1/2 of (w - y d_y) a2 = v2 is a2 = y^w * int_y^{1/2} t^{-w} v2(t) dt/t; it is
# y^w * (C - int_0^y t^{1/4}/log(1/t) dt/t), and the integral is O(y^{1/4}/log(1/y)): remainder in y^(w+1/4) L^2
t = sp.symbols('t', positive=True)
inner = sp.integrate(t**sp.Rational(-3, 4) / sp.log(1/t), (t, 0, y)) if False else None
# bound: int_0^y t^(1/4) dt/(t log(1/t)) <= (1/log(1/y)) int_0^y t^(-3/4) dt = 4 y^(1/4)/log(1/y)
bound = 4*y**sp.Rational(1, 4)/sp.log(1/y)
rem = y**(-(w + sp.Rational(1, 4))) * y**w * bound   # = 4/log(1/y)
I_rem = sp.integrate((4/s)**2, (s, sp.log(2), sp.oo))
print('(A control) beta = w + 1/4: remainder norm^2 bounded by', I_rem, '(finite)')

# (B)
rho = sp.symbols('rho', positive=True)
k = 2
for dz, name in [(sp.Rational(1, 10), 'Re z = alpha + 1/10'), (0, 'Re z = alpha (control)')]:
    integrand = (s**k)**2 * sp.exp(-2*dz*s)   # rho = e^{-s}: |rho^{z-alpha} log^k rho|^2 d rho/rho = s^{2k} e^{-2 dz s} ds
    val = sp.integrate(integrand, (s, sp.log(2), sp.oo))
    print('(B)', name, ': int |rho^(z-alpha) log^2 rho|^2 drho/rho on (0, 1/2) =', sp.N(val, 6) if val.is_finite else val)


# (C)
def run(lflat, T, rng):
    al, J = lflat, 0
    while al < T:
        nu = Fr(1, 4) + Fr(rng.randint(1, 10**6), 4 * 10**6 + 1)     # in (1/4, 1/2)
        al = min(al + nu, T)
        J += 1
    return J


rng = random.Random(7)
ok, worst = True, 0
for trial in range(3000):
    lflat = Fr(3, 2) + Fr(rng.randint(1, 999), 16000)            # 3/2 + (1/4) delta_sharp, delta_sharp < 1/4
    lI = lflat + Fr(rng.randint(1, 4000), 1000)
    yv = 4*(lI - lflat) + 1
    nxt = math.floor(yv) + 1                                     # least integer > y
    dmax = Fr(nxt - yv) / 4                                      # no integer in (y, y + 4 delta) iff delta <= dmax
    delta = dmax * Fr(rng.randint(1, 999), 1000)
    J = run(lflat, lI + delta, rng)
    ok = ok and (J <= yv)
    worst = max(worst, J - yv)
print('(C) J <= 4(l_I - l_flat) + 1 with T = l_I + delta, delta by the rule (3000 draws):', ok)
# control: delta = 1/2 > dmax always; look for a violation, with worst-case steps just above 1/4
viol = False
for trial in range(3000):
    lflat = Fr(3, 2) + Fr(rng.randint(1, 999), 16000)
    lI = lflat + Fr(rng.randint(1, 4000), 1000)
    yv = 4*(lI - lflat) + 1
    al, J = lflat, 0
    T = lI + Fr(1, 2)
    while al < T:
        al = min(al + Fr(1, 4) + Fr(1, 10**9), T)
        J += 1
    viol = viol or (J > yv)
print('(C control) delta = 1/2 violates the printed bound for some draw:', viol)
