"""lit_sums_839.py -- item 839, helper C: what two printed laws give for M's question, worked from their own equations.
Computed here (sympy, exact): F, lines on a closed sphere of q hidden directions (0904.3106 eqs 63, 64 for q = 2; the
same law for any q, 2105.06434 for q = 4); H, lines on the hedgehog with n open and round hidden directions
(hep-th/0006251 eqs 52, 53, 15); R, the record's own formula with one bulk constant (CELLS-702, LAW-729 section 5).
G is gravity over the flat universe's, b the field over the flat universe's, x the number of lines over the flat one's.
Read: the equations.  Assumed: the bulk's constant and its gravity kept (M, 839).  Run: python3.11 -I lit_sums_839.py"""
import sympy as sp
P = sp.Rational
c, yr = 299792458.0, 3.15576e7
LS = (0.667e-9, 10.607e-6)                       # the pair for ell, metres
out = []
def ok(name, cond, note=''):
    out.append(bool(cond)); print(('ok   ' if cond else 'FAIL ') + name + ('  ' + str(note) if note != '' else ''))

# F1: q = 2 straight from eqs (63), (64): 3H^2 + 1/R^2 = u + L ; 6H^2 = L - u  (units of the bulk's gravity = 1)
g, L, u, b = sp.symbols('g L u b', positive=True)
R2 = 1/(u + L - (L - u)/2)                       # R^2 from the two equations
R02 = R2.subs(u, L)                              # flat: u = L
G2 = sp.simplify(R02/R2.subs(u, b**2*L))         # G goes as 1/R^2 (eq 70)
ok('F1 G = (1 + 3 b^2)/4 on a two-sphere', sp.simplify(G2 - (1 + 3*b**2)/4) == 0, G2)
H2 = sp.simplify(((L - b**2*L)/6)*R02)           # H^2 in units of 1/R0^2
ok('F2 H^2 = (1 - G)/(9 R0^2)', sp.simplify(H2 - (1 - G2)/9) == 0, H2)
# general q from the trace-reversed law, R_mu = 3H^2, R_i = (q-1)/R^2
q = sp.symbols('q', integer=True, positive=True)
T = (q - 4)*u - (q + 4)*L
Rmu = sp.simplify(-u - L - T/(q + 2)); Ri = sp.simplify(u - L - T/(q + 2))
ok('F3 the general law gives (63), (64) at q = 2',
   sp.simplify(Rmu.subs(q, 2) - (L - u)/2) == 0 and sp.simplify(Ri.subs(q, 2) - 1/R2) == 0)
u0 = L/(q - 1)
rat = sp.simplify(Ri.subs(u, b**2*u0)/Ri.subs(u, u0))   # (R0/R)^2
ok('F4 (R0/R)^2 = (q - 1 + 3 b^2)/(q + 2)', sp.simplify(rat - (q - 1 + 3*b**2)/(q + 2)) == 0)
H2q = sp.simplify(Rmu.subs(u, b**2*u0)/3*(q - 1)/Ri.subs(u, u0))
ok('F5 q = 4: G = ((1 + b^2)/2)^2, H^2 = (1 - b^2)/(2 R0^2) = (1 - sqrt G)/R0^2',
   sp.simplify(rat.subs(q, 4)**2 - ((1 + b**2)/2)**2) == 0 and sp.simplify(H2q.subs(q, 4) - (1 - b**2)/2) == 0)
def closed(qv, G):                                # b, lines over the flat one's, crunch time in R0/c
    bb = sp.sqrt(((qv + 2)*sp.Rational(G)**P(2, qv) - (qv - 1))/3)
    h2 = H2q.subs({q: qv, b: bb})
    return float(bb), float(bb/sp.Rational(G)), float(sp.pi/sp.sqrt(-h2)) if h2 < 0 else float('inf')
for qv in (2, 4):
    for G in (P(11, 10), 2, 10):
        bb, x, t = closed(qv, G)
        print(f'     q={qv} G={float(G):5.2f}: field {bb:.3f}, lines {x:.3f}, falls in after {t:.2f} R0/c = '
              + ', '.join(f'{t*l/c:.1e} s' for l in LS))
# steady only while G >= 1/2 on the two-sphere (R^2 < 2 R0^2, their eq 65)
x2 = sp.simplify(b**2/G2**2)                      # lines^2 over flat^2, lines go as field x R^2
xm = sp.solve(sp.diff(x2, b), b)
ok('F6 most lines 2/sqrt 3 of the flat number, at G = 1/2 (their eq 78)',
   any(sp.simplify(x2.subs(b, s) - P(4, 3)) == 0 and sp.simplify(G2.subs(b, s) - P(1, 2)) == 0 for s in xm))
t0 = 13.8e9*yr
for l in LS:
    print(f'     to last our sky\'s age G may be over 1 by {(3*3.14159265*l/(c*t0))**2:.0e} (R0 = {l} m)')
# one line fewer: G rises by 3/n0 (their eq 137)
s = sp.symbols('s', positive=True)
xs = sp.sqrt((4*s - 1)/3)/s                       # lines as a function of G
ok('F7 dG/G = -3 dn/n0 at the flat one (their eq 137)', sp.simplify(1/sp.diff(xs, s).subs(s, 1) + 3) == 0
   and sp.nsimplify(sp.diff(xs, s).subs(s, 1)) == -P(1, 3), 'dx/dG = ' + str(sp.diff(xs, s).subs(s, 1)))

# H: the hedgehog, n = 4 open-and-round hidden directions. (52): 6 Q^2/y^3 - 6/y + l = 0 ; (53): C^2 = 1/y - l/2
def ricci(n):                                     # check (52), (53) from the shape itself, with their T of (49), (50)
    r, C, y = sp.symbols('r C y', positive=True)
    m = n - 1
    X = sp.symbols('x0:%d' % (5 + m))
    ang = [sp.Integer(1)]
    for i in range(1, m): ang.append(ang[-1]*sp.sin(X[5 + i - 1])**2)
    gd = [-sp.exp(-C*r)] + [sp.exp(-C*r)]*3 + [1] + [y*a for a in ang]
    X = list(X); X[4] = r; D = len(gd)
    gm = lambda a, i, j: (sp.S(0) if len({a, i, j}) == 3 else
        (sp.diff(gd[a], X[j]) if a == i else 0)/(2*gd[a]) + (sp.diff(gd[a], X[i]) if a == j else 0)/(2*gd[a])
        - (sp.diff(gd[i], X[a]) if i == j else 0)/(2*gd[a]))
    Ga = [[[gm(a, i, j) for j in range(D)] for i in range(D)] for a in range(D)]
    def Rc(i):
        return sum(sp.diff(Ga[a][i][i], X[a]) - sp.diff(Ga[a][i][a], X[i])
                   + sum(Ga[a][a][d]*Ga[d][i][i] - Ga[a][i][d]*Ga[d][i][a] for d in range(D)) for a in range(D))
    return [sp.simplify(Rc(i)/gd[i]) for i in (0, 4, 5)], C, y, m
(Rm, Rr, Rt), C, y, m = ricci(4)
U, l = sp.symbols('U l', real=True)
Tr = 5*(-U - l) + m*(U - l)
eq1 = sp.simplify(Rm - (-U - l - Tr/(m + 3))); eq2 = sp.simplify(Rr - (-U - l - Tr/(m + 3)))
eq3 = sp.simplify(Rt - (U - l - Tr/(m + 3)))
sol = sp.solve([eq1, eq3], [U, C**2], dict=True)[0]
ok('H1 the shape solves the law with (53): C^2 = 1/y - l/2', sp.simplify(sol[C**2] - (1/y - l/2)) == 0
   and sp.simplify(eq1 - eq2) == 0)
ok('H2 field energy U = (3/2)/y - l/4, their (52) with 6 Q^2/y^3 = 4 U', sp.simplify(4*sol[U] - (6/y - l)) == 0)
Q2 = lambda yy, ll: (6*yy**2 - ll*yy**3)/6
Gh = lambda yy, ll: sp.sqrt(1/yy - ll/2)*yy**P(-3, 2)   # (15): 1/G goes as y^(3/2)/C
ok('H3 no bulk constant: G goes as 1/Q^2', sp.simplify(Gh(y, 0)*Q2(y, 0)) == 1)
import math
def half(ll):                                     # lines asked for twice the gravity, start y = 1
    G0 = float(Gh(1, ll)); a, d = 1e-6, 1.0
    f = lambda yy: math.sqrt(1/yy - ll/2)*yy**-1.5
    for _ in range(200):
        mid = (a + d)/2
        a, d = (mid, d) if f(mid) > 2*G0 else (a, mid)
    return math.sqrt((6*a**2 - ll*a**3)/(6 - ll))
v = [half(z) for z in (0, -1, -10, -1e4, -1e8)]
ok('H4 twice our gravity asks 0.71 to 0.50 of our lines, flat sky at each', abs(v[0] - 2**-.5) < 1e-6
   and abs(v[-1] - .5) < 1e-3 and all(p > w for p, w in zip(v, v[1:])), [round(z, 3) for z in v])

# R: the record's formula, one bulk constant K = 1/l^2 + 3/a^2, G = 15 G8/(2 l a^3)
for lv, av in ((LS[0], (9e-27, 3e-26)), (LS[1], (2e-25, 8e-25))):
    for a in av:
        most = 9/16*lv/a                          # all four reaches alike: (K/4)^2 over (1/l)(K/3)^(3/2)
        print(f'     l={lv:.3e} a={a:.0e}: twice our G asks each wall\'s push less by {0.5*(a/lv)**2:.0e}; '
              f'the most G with one constant {most:.0e}')
k = sp.symbols('k', positive=True)
ok('R1 the most is 9/16 of l/a', sp.simplify((k/4)**2/((k/3)**P(3, 2)*sp.sqrt(1/k)) / 1 - 3*sp.sqrt(3)/16*k) == 0
   and abs(3*3**.5/16*3**.5 - 9/16) < 1e-12)
# R2: one constant, two planes, us on the slope: the depth factor is the largest of two straight slopes, A between the
# stronger plane and us, B beyond us, |slope|^2 = K in both; with -Ricci = 7 K g for any straight slope in eight
# dimensions (LAW-729, L8) each cell solves the bulk's law, and every sheet pushes outward since the largest of straight
# slopes is convex.  Our plane then leans a little where it crosses a wall.
lA, lB, aA, w, z0 = sp.symbols('lA lB aA w z0', positive=True)
K = 1/lA**2 + 3/aA**2
aB = sp.sqrt(3/(K - 1/lB**2))
lean = (1/aA - 1/aB)/(1/lB - 1/lA)                # tangent of the lean: where the two slopes meet
lim = sp.limit(lean.subs(aA, w)/w, w, 0)           # for walls that reach far less than l
ok('R2 one constant: our plane leans by a (1/lA + 1/lB)/6', sp.simplify(lim - (1/lA + 1/lB)/6) == 0, lim)
D8 = 8; xx = sp.symbols('v0:8'); kk = sp.symbols('k0:8'); Om = 1 + sum(p*r for p, r in zip(kk[1:], xx[1:]))
eta = [-1] + [1]*7                                 # Ricci of eta/Om^2: (D-2) dd Om/Om + eta (box Om/Om - (D-1)(d Om)^2/Om^2)
grad2 = sum(e*sp.diff(Om, r)**2 for e, r in zip(eta, xx)); box = sum(e*sp.diff(Om, r, 2) for e, r in zip(eta, xx))
Ric = [(D8 - 2)*sp.diff(Om, r, 2)/Om + e*(box/Om - (D8 - 1)*grad2/Om**2) for e, r in zip(eta, xx)]
ok('R3 a straight slope is a bulk of one constant, -7 |slope|^2', all(sp.simplify(Ri_ + 7*grad2*e/Om**2) == 0
   for Ri_, e in zip(Ric, eta)))
for lv, av in ((LS[0], (9e-27, 3e-26)), (LS[1], (2e-25, 8e-25))):
    print('     lean, our l beyond us and 2 l between:', ', '.join(f'{a*1.5/lv/6:.0e}' for a in av))
print('ALL OK' if all(out) else 'SOMETHING FAILS')
