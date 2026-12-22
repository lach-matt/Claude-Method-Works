"""RR63: exact checks of sec:tab-a-sextic, sec:tab-a-split, sec:tab-a-expansions (96-tables.md lines 18-114).

The determinant is taken from the matrix of eq:s14-nl (33-s14-constraint-damping.md:173-176) as printed there.
Every printed polynomial is parsed from the table text by parse.py.
"""
import sys
sys.path.insert(0, '/tmp/claude-0/s/973586964190/scratchpad/fullread/RR63/checks')
import sympy as sp
from parse import to_expr, lines, i, k, z, e as E0, x, s, S, T, h

L = lines()
ok = True


def rep(name, cond):
    global ok
    print(('OK   ' if cond else 'FAIL ') + name)
    ok = ok and bool(cond)


def rhs(lineno, sep='='):
    t = L[lineno - 1]
    return t.split(sep, 1)[1].strip().rstrip(',').rstrip('.')


# --- the matrix of eq:s14-nl, symbolic in (v, e, h, kappa)
v, e, hh, K = sp.symbols('v e_ hh K')
N = sp.Matrix([
    [hh * (K - i**2 + 2 * i) - 2 * v * (i - 2), 2 * (i - 2), 2 * K],
    [2 * e * (i + 1), hh * (K + 3 - i**2 + 2 * i) + 2 * e * v * (i + 1) - 4 * v * (i - 2), -2 * K * (hh + v)],
    [-2 * e, -2 * (e * v + hh), hh * (K - 1 - i**2 + 2 * i) - 2 * v * (i - 3)],
])
Pdet = sp.expand(N.det())

# --- sec:tab-a-sextic: pi_k
pis = {}
t22 = L[21].split(',')
pis[6] = to_expr(t22[0].split('=')[1]); pis[5] = to_expr(t22[1].split('=')[1]); pis[4] = to_expr(t22[2].split('=')[1])
pis[3] = to_expr(rhs(23)); pis[2] = to_expr(rhs(24)); pis[1] = to_expr(rhs(25)); pis[0] = to_expr(rhs(26))
Ppoint = sp.expand(64 * 10**18 * Pdet.subs({v: sp.Rational(1, 2), e: sp.Rational(1, 102400), hh: sp.Rational(1, 10**6)}))
Ptab = sp.expand(sum(pis[j].subs(k, K) * i**j for j in range(7)))
rep('sextic pi_k = 64e18 det(hN_l) at the point', sp.expand(Ppoint - Ptab) == 0)

# --- sec:tab-a-split: R1, R2, R3
R1 = to_expr(rhs(35) + ' ' + L[35].strip().rstrip(','))
R2 = to_expr(rhs(37) + ' ' + L[37].strip().rstrip(','))
R3 = to_expr(rhs(39))
Q = 2 * i**2 - (3 * x + 10) * i + x**2 + (5 + 3 * E0) * x + 12
U = (2 + x - i) * Q
# P_l with e = eps0*h, kappa = x/h, as identity in (i, x, h, eps0)
Pgen = sp.expand(Pdet.subs({v: sp.Rational(1, 2)}).subs({e: E0 * h, K: x / h, hh: h}))
Psplit = sp.expand(U + h * R1 + h**2 * R2 + h**3 * R3)
rep('P_l = U + hR1 + h^2R2 + h^3R3 identically in (iota, x, h, eps0)', sp.simplify(Pgen - Psplit) == 0)
rep('R1, R2, R3 degree <= 1 in eps0', all(sp.degree(sp.expand(R), E0) <= 1 for R in (R1, R2, R3)))
# consistency of the sextic with the split at eps0 = 625/64
e0 = sp.Rational(625, 64)
Pk = sp.expand(64 * 10**18 * Psplit.subs({E0: e0, h: sp.Rational(1, 10**6)}).subs(x, sp.Rational(1, 10**6) * K))
rep('64e18 (U+hR1+...) at x=h kappa equals the pi_k', sp.expand(Pk - Ptab) == 0)

# re-expansions
R1p = sp.expand(R1.subs(E0, e0))
RB = to_expr(L[42].split('=', 1)[1] + ' ' + L[43].strip().rstrip(','))
Ra = to_expr(L[44].split('=', 1)[1] + ' ' + L[45].strip() + ' ' + L[46].strip().rstrip('.'))
a_x = (3 * x + 10) / 4
rep('R1(2+x+s,x) re-expansion', sp.expand(R1p.subs(i, 2 + x + s) - RB) == 0)
rep('R1(a(x)+s,x) re-expansion', sp.expand(R1p.subs(i, a_x + s) - Ra) == 0)


def majorant(poly, v1, v2):
    P = sp.Poly(sp.expand(poly), v1, v2)
    return sp.expand(sum(abs(c) * S**m[0] * T**m[1] for m, c in P.terms()))


R2p = sp.expand(R2.subs(E0, e0)); R3p = sp.expand(R3.subs(E0, e0))
Rb1 = to_expr(L[51].split('=', 1)[1] + ' ' + L[52].strip().rstrip(','))
Rb2 = to_expr(L[53].split('=', 1)[1] + ' ' + L[54].strip().rstrip(','))
Rb3 = to_expr(rhs(56))
Rb2d = to_expr(rhs(57))
Rb3d = to_expr(rhs(58))
rep('Rbar1', sp.expand(majorant(R1p, i, x) - Rb1) == 0)
rep('Rbar2', sp.expand(majorant(R2p, i, x) - Rb2) == 0)
rep('Rbar3', sp.expand(majorant(R3p, i, x) - Rb3) == 0)
d2 = majorant(sp.diff(R2p, i), i, x)
d3 = majorant(sp.diff(R3p, i), i, x)
rep('Rbar2prime = majorant of d_iota R2', sp.expand(d2 - Rb2d) == 0)
rep('Rbar3prime = majorant of d_iota R3', sp.expand(d3 - Rb3d) == 0)
if sp.expand(d2 - Rb2d) != 0:
    print('   majorant(dR2)=', d2, '\n   printed=', Rb2d, '\n   diff=', sp.expand(Rb2d - d2))
if sp.expand(d3 - Rb3d) != 0:
    print('   majorant(dR3)=', d3, '\n   printed=', Rb3d, '\n   diff=', sp.expand(Rb3d - d3))
# also: derivative of the majorant (an alternative reading) dominates
rep('Rbar2prime <= d/dS Rbar2 coefficientwise (info)', all(c >= 0 for c in sp.Poly(sp.expand(sp.diff(Rb2, S) - Rb2d), S, T).coeffs()))

# W quotient
W = sp.expand(R1p + h * R2p + h**2 * R3p)
Up = sp.expand(U.subs(E0, e0))
W0 = to_expr(rhs(65)); W1 = to_expr(rhs(66))
W2 = to_expr(L[66].split('=', 1)[1] + ' ' + L[67].strip().rstrip(':'))
Wq = W0 + h * W1 + h**2 * W2
q, r = sp.div(sp.Poly(W, i), sp.Poly(Up, i))
rep('quotient of W by U in iota', sp.expand(q.as_expr() - Wq) == 0)
rem = sp.expand(W - sp.expand(Wq * Up))
rep('W - WU has degree <= 2 in iota', sp.degree(rem, i) <= 2)
Lam0 = sp.Rational(17, 8) * x**2 - sp.Rational(5851, 128) * x - sp.Rational(9055, 128)
Lam1 = sp.Rational(47, 8) * x**3 - sp.Rational(2587, 16) * x**2 - sp.Rational(1079831, 8192) * x - sp.Rational(43031, 128)
Lam2 = (sp.Rational(129, 32) * x**4 - sp.Rational(36419, 512) * x**3 - sp.Rational(157055, 32768) * x**2
        + sp.Rational(1864635, 16384) * x - sp.Rational(12933, 64))
c2coef = sp.Poly(rem, i).coeff_monomial(i**2)
rep('coefficient of iota^2 is -2 Lambda (Lambda of lem:s14-sextic-split (v))',
    sp.expand(c2coef + 2 * (Lam0 + h * Lam1 + h**2 * Lam2)) == 0)

# expansions near 2 and 3
xi = z
Pe = sp.expand(Psplit.subs(E0, e0))
G = {}
G[0] = to_expr(rhs(83)); G[1] = to_expr(rhs(84)); G[2] = to_expr(rhs(85)); G[3] = to_expr(rhs(86))
t87 = L[86].split(','); G[4] = to_expr(t87[0].split('=')[1]); G[5] = to_expr(t87[1].split('=')[1])
t88 = L[87].split(','); G[6] = to_expr(t88[0].split('=')[1]); G[7] = to_expr(t88[1].split('=')[1])
Lk = {}
Lk[0] = to_expr(rhs(90)); Lk[1] = to_expr(rhs(91)); Lk[2] = to_expr(rhs(92)); Lk[3] = to_expr(rhs(93)); Lk[4] = to_expr(rhs(94))
t95 = L[94].split(','); Lk[5] = to_expr(t95[0].split('=')[1]); Lk[6] = to_expr(t95[1].split('=')[1])
t96 = L[95].split(','); Lk[7] = to_expr(t96[0].split('=')[1]); Lk[8] = to_expr(t96[1].split('=')[1])
P2 = sp.expand(Pe.subs({i: 2 + h * xi, x: h * k}))
P3 = sp.expand(Pe.subs({i: 3 + h * xi, x: h * k}))
rep('P_l(2+h xi) = h^2 sum h^k G_k', sp.expand(P2 - h**2 * sum(h**j * G[j] for j in range(8))) == 0)
rep('P_l(3+h xi) = h sum h^k L_k', sp.expand(P3 - h * sum(h**j * Lk[j] for j in range(9))) == 0)
Qe = Q.subs(E0, e0)
rep('Q(2+h xi, h k)', sp.expand(Qe.subs({i: 2 + h * xi, x: h * k}) - (h * (sp.Rational(1811, 64) * k - 2 * xi) + h**2 * (k - xi) * (k - 2 * xi))) == 0)
rep('Q(3+h xi, h k)', sp.expand(Qe.subs({i: 3 + h * xi, x: h * k}) - (h * (sp.Rational(1619, 64) * k + 2 * xi) + h**2 * (k - xi) * (k - 2 * xi))) == 0)
rep('R1(3,0) = -8', R1p.subs({i: 3, x: 0}) == -8)
rep('R1(2,0)=R2(2,0)=R3(2)=0', R1p.subs({i: 2, x: 0}) == 0 and R2p.subs({i: 2, x: 0}) == 0 and R3p.subs(i, 2) == 0)

# bounds at |xi| = 3, h = 1e-6
H = sp.Rational(1, 10**6)


def kmaj(poly):
    P = sp.Poly(sp.expand(poly), z, k)
    return sp.expand(sum(abs(c) * 3**m[0] * k**m[1] for m, c in P.terms()))


SG = sp.expand(sum(H**(j - 1) * kmaj(G[j]) for j in range(1, 8)))
SL = sp.expand(sum(H**(j - 1) * kmaj(Lk[j]) for j in range(1, 9)))
print('   G sum / h =', [float(c) for c in sp.Poly(SG, k).all_coeffs()])
print('   L sum / h =', [float(c) for c in sp.Poly(SL, k).all_coeffs()])
bG = k**3 + 20 * k**2 + 690 * k + 1251
bL = H * k**3 + sp.Rational(243, 10) * k**2 + 414 * k + 1290
rep('G bound coefficientwise', all(c >= 0 for c in sp.Poly(sp.expand(bG - SG), k).all_coeffs()))
rep('L bound coefficientwise', all(c >= 0 for c in sp.Poly(sp.expand(bL - SL), k).all_coeffs()))
print('ALL OK' if ok else 'SOME FAIL')
