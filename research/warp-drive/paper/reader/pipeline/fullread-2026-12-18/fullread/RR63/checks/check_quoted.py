"""RR63: numbers that other chapters compute from the polynomials of sec:tab-a and the cubic of eq:is-c-int.

33-s14-constraint-damping.md: lem:s14-sextic-count (a), (b); lem:s14-sextic-small (beta); lem:s14-sextic-large (b).
71-explicit-constants.md: eq:is-c-int (102400e12 C at the point), the bound on |P''| in lem:is-z3.
"""
import sys
sys.path.insert(0, '/tmp/claude-0/s/973586964190/scratchpad/fullread/RR63/checks')
import sympy as sp
from parse import to_expr, lines, s, x, S, T, i

L = lines()
H = sp.Rational(1, 10**6)
ok = True


def rep(name, cond, extra=''):
    global ok
    print(('OK   ' if cond else 'FAIL ') + name + ('  ' + extra if extra else ''))
    ok = ok and bool(cond)


Rb1 = to_expr(L[51].split('=', 1)[1] + ' ' + L[52].strip().rstrip(','))
Rb2 = to_expr(L[53].split('=', 1)[1] + ' ' + L[54].strip().rstrip(','))
Rb3 = to_expr(L[55].split('=', 1)[1].strip().rstrip(','))
Ra = to_expr(L[44].split('=', 1)[1] + ' ' + L[45].strip() + ' ' + L[46].strip().rstrip('.'))


def maj(poly):
    P = sp.Poly(sp.expand(poly), s, x)
    return sp.expand(sum(abs(c) * S**m[0] * T**m[1] for m, c in P.terms()))


Ma = maj(Ra)
ev = lambda e_, a, b: e_.subs({S: sp.nsimplify(a), T: sp.nsimplify(b)})
r1 = ev(Rb1, 1000, 70); r2 = ev(Rb2, 1000, 70); r3 = Rb3.subs(S, 1000)
rep('count (a): Rbar1(1000,70) < 5.67e12', r1 < sp.Rational(567, 100) * 10**12, f'{float(r1):.5g}')
rep('count (a): h Rbar2(1000,70) < 4.3e9', H * r2 < 43 * 10**8, f'{float(H*r2):.5g}')
rep('count (a): h^2 Rbar3(1000) < 1.02e6', H**2 * r3 < 102 * 10**4, f'{float(H**2*r3):.5g}')
# (b): h (Rbar1 + h Rbar2 + h^2 Rbar3)(51, x) <= 0.00862x^2 + 1.3823x + 45.381
tot = sp.expand(H * (Rb1 + H * Rb2 + H**2 * Rb3).subs(S, 51))
pc = sp.Poly(tot, T).all_coeffs()
rep('count (b): coefficientwise bound', sp.Poly(tot, T).degree() == 2 and pc[0] <= sp.Rational(862, 100000)
    and pc[1] <= sp.Rational(13823, 10000) and pc[2] <= sp.Rational(45381, 1000), str([float(c) for c in pc]))
# small (beta): Mbar_a(0, 0.018) + h Nbar(2.52, 0.018) < 49; |s-free part| <= 47.6 there
v = ev(Ma, 0, sp.Rational(18, 1000)) + H * (ev(Rb2, sp.Rational(252, 100), sp.Rational(18, 1000)) + H * Rb3.subs(S, sp.Rational(252, 100)))
rep('small (beta): bound < 49', v < 49, f'{float(v):.6g}')
sfree = sp.Poly(sp.expand(Ra), s).coeff_monomial(1)
mx = max(abs(sfree.subs(x, t)) for t in [0, sp.Rational(9, 1000), sp.Rational(18, 1000)])
rep('small (beta): s-free part at most 47.6 (monotone in x on [0,0.018])', mx <= sp.Rational(476, 10), f'{float(mx):.6g}')
# large (b): Mbar_a(0.45, 0.03) + h Nbar(2.98, 0.03) < 94
v = ev(Ma, sp.Rational(45, 100), sp.Rational(3, 100)) + H * (ev(Rb2, sp.Rational(298, 100), sp.Rational(3, 100)) + H * Rb3.subs(S, sp.Rational(298, 100)))
rep('large (b): bound < 94', v < 94, f'{float(v):.6g}')
# eq:is-c-int
v_, e_, h_ = sp.Rational(1, 2), sp.Rational(1, 102400), H
Cc = (-h_**2 * i**3 + h_ * (2 * h_ + 2 * e_ * v_ - 6 * v_) * i**2
      + (3 * h_**2 + 2 * e_ * h_ * v_ + 12 * h_ * v_ + 4 * e_ * (1 + v_**2) - 8 * v_**2) * i
      + 6 * h_ * v_ + 4 * e_ * (1 + v_**2) + 16 * v_**2)
P0 = -102400 * i**3 - 307198795200 * i**2 - 204794385598692800 * i + 409605307200000000
rep('eq:is-c-int = 102400e12 C', sp.expand(102400 * 10**12 * Cc - P0) == 0)
# lem:is-z3: |P''| on |iota| <= 6 for l <= 815
k = 815 * 817
pi2 = abs(-192 * k**2 + 319992327003268 * k + 895982956005094002579)
rep('|pi2(kappa)| < 1.10914e21 at l=815 (and increasing in kappa)', 192 * k**2 + 319992327003268 * k + 895982956005094002579 < sp.Rational(110914, 10**5) * 10**21)
tot = 2 * (192 * k**2 + 319992327003268 * k + 895982956005094002579) + 36 * 127994763015010999375 + 432 * 319994650002515 + 4320 * 255998991 + 38880 * 64
rep('|P_l\'\'| < 7e21 on |iota| <= 6', tot < 7 * 10**21, f'{float(tot):.6g}')
print('ALL OK' if ok else 'SOME FAIL')
