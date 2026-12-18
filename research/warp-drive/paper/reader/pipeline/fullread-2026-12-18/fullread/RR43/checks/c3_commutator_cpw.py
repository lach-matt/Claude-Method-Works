"""(1) lem:two-dust-commutator (80-two-dusts.md 492-513): second-order part of [box, L_in] f
    equals a_in box f + M_in(L_in f), modulo first-order terms.
(2) eq:two-dust-cpw (lines 1266-1273): Ric_AB of h_ab(x) dx^a dx^b + gamma_AB(x) dy^A dy^B and its trace
    -alpha^{-1} box_h alpha, tested on a 2+2 metric with general h(u,v) block and general symmetric gamma(u,v).
"""
import sympy as sp
import itertools

u, v, th, p1, p2 = sp.symbols('u v vartheta phi1 phi2')
X = [u, v, th, p1, p2]
s = sp.Function('sigma')(u, v)
R = sp.Function('R')(u, v)
f = sp.Function('f')(*X)
sq = sp.exp(2*s)*R**3*sp.cos(th)*sp.sin(th)
gi = sp.zeros(5, 5)
gi[0, 1] = gi[1, 0] = -sp.exp(-2*s)
gi[2, 2] = 1/R**2
gi[3, 3] = 1/(R**2*sp.cos(th)**2)
gi[4, 4] = 1/(R**2*sp.sin(th)**2)


def box(F):
    return sum(sp.diff(sq*gi[a, b]*sp.diff(F, X[b]), X[a]) for a in range(5) for b in range(5))/sq


rho = -sp.exp(-2*s)
Lin = lambda F: rho*sp.diff(F, u)
comm = sp.expand(box(Lin(f)) - Lin(box(f)))
a_in = 2*Lin(R)/R


def M_in(xi):
    return 4*sp.exp(-4*s)*sp.diff(s, v)*sp.diff(sp.exp(2*s)*xi, u) + 4*sp.exp(-4*s)*(sp.diff(R, u)/R)*sp.diff(sp.exp(2*s)*xi, v)


diff = sp.expand(comm - a_in*box(f) - M_in(Lin(f)))
# keep only the terms with derivatives of f of order >= 2
derivs = [d for d in diff.atoms(sp.Derivative) if d.expr == f]
high = [d for d in derivs if sum(c for _, c in d.variable_count) >= 2]
coeffs = {d: sp.simplify(diff.coeff(d)) for d in high}
print('second- and higher-order residual coefficients:', {k: c for k, c in coeffs.items() if c != 0})
# printed form of box
printed_box = -sp.exp(-2*s)*(2*sp.diff(f, u, v) + 3/R*(sp.diff(R, u)*sp.diff(f, v) + sp.diff(R, v)*sp.diff(f, u)))
lap = (sp.diff(sp.cos(th)*sp.sin(th)*sp.diff(f, th), th)/(sp.cos(th)*sp.sin(th))
       + sp.diff(f, p1, 2)/sp.cos(th)**2 + sp.diff(f, p2, 2)/sp.sin(th)**2)
print('box formula:', sp.simplify(box(f) - printed_box - lap/R**2) == 0)

# (2) 2+2 metric, block diagonal, components functions of (u,v)
x = [u, v]
y1, y2 = sp.symbols('y1 y2')
Xs = [u, v, y1, y2]
h = sp.Matrix(2, 2, lambda i, j: sp.Function('h%d%d' % (min(i, j), max(i, j)))(u, v))
gm = sp.Matrix(2, 2, lambda i, j: sp.Function('g%d%d' % (min(i, j), max(i, j)))(u, v))
G = sp.zeros(4, 4)
G[:2, :2] = h
G[2:, 2:] = gm
Gi = sp.zeros(4, 4)
hi = h.inv()
gmi = gm.inv()
Gi[:2, :2] = hi
Gi[2:, 2:] = gmi
n = 4
Gam = [[[sum(Gi[a, d]*(sp.diff(G[d, b], Xs[c]) + sp.diff(G[d, c], Xs[b]) - sp.diff(G[b, c], Xs[d])) for d in range(n))/2
         for c in range(n)] for b in range(n)] for a in range(n)]


def ric(b, d):
    return sum(sp.diff(Gam[a][d][b], Xs[a]) - sp.diff(Gam[a][a][b], Xs[d])
               + sum(Gam[a][a][e]*Gam[e][d][b] - Gam[a][d][e]*Gam[e][a][b] for e in range(n)) for a in range(n))


sqh = sp.sqrt(-h.det())


def boxh(F):
    return sum(sp.diff(sqh*hi[a, b]*sp.diff(F, x[b]), x[a]) for a in range(2) for b in range(2))/sqh


lndet = sp.log(gm.det())
ok = True
for A_, B_ in [(0, 0), (0, 1), (1, 1)]:
    lhs = ric(2+A_, 2+B_)
    rhs = (-boxh(gm[A_, B_])/2
           - sp.Rational(1, 4)*sum(hi[a, b]*sp.diff(lndet, x[a])*sp.diff(gm[A_, B_], x[b]) for a in range(2) for b in range(2))
           + sp.Rational(1, 2)*sum(hi[a, b]*gmi[C, D]*sp.diff(gm[A_, C], x[a])*sp.diff(gm[B_, D], x[b])
                                   for a in range(2) for b in range(2) for C in range(2) for D in range(2)))
    # numeric spot test at random jets (exact simplify is slow)
    import random
    random.seed(1)
    vals = {}
    for F in list(h) + list(gm):
        pass
    fn = list({ff for ff in (lhs - rhs).atoms(sp.Function) if ff.args == (u, v)})
    # build a polynomial test substitution: each function -> random quadratic polynomial in (u,v)
    subs = {}
    for ff in fn:
        c = [sp.Rational(random.randint(-5, 5), random.randint(1, 4)) for _ in range(6)]
        subs[ff] = c[0] + c[1]*u + c[2]*v + c[3]*u**2 + c[4]*u*v + c[5]*v**2
    # make h Lorentzian and gamma positive near (0,0): add constants
    subs[sp.Function('h00')(u, v)] = subs[sp.Function('h00')(u, v)] - 10
    subs[sp.Function('h11')(u, v)] = subs[sp.Function('h11')(u, v)] + 10
    subs[sp.Function('g00')(u, v)] = subs[sp.Function('g00')(u, v)] + 10
    subs[sp.Function('g11')(u, v)] = subs[sp.Function('g11')(u, v)] + 10
    e = (lhs - rhs).subs(subs).doit()
    pts = [(sp.Rational(1, 10), sp.Rational(-1, 7)), (sp.Rational(1, 5), sp.Rational(1, 3))]
    vals = [sp.nsimplify(sp.N(e.subs({u: a, v: b}), 30), rational=False) for a, b in pts]
    print('cpw Ric_AB', (A_, B_), [sp.N(val, 15) for val in vals])
# trace identity
tr = sum(gmi[A_, B_]*ric(2+A_, 2+B_) for A_ in range(2) for B_ in range(2))
alpha = sp.sqrt(gm.det())
e = (tr + boxh(alpha)/alpha)
random.seed(3)
fn = list({ff for ff in e.atoms(sp.Function) if ff.args == (u, v)})
subs = {}
for ff in fn:
    c = [sp.Rational(random.randint(-5, 5), random.randint(1, 4)) for _ in range(6)]
    subs[ff] = c[0] + c[1]*u + c[2]*v + c[3]*u**2 + c[4]*u*v + c[5]*v**2
subs[sp.Function('h00')(u, v)] -= 10
subs[sp.Function('h11')(u, v)] += 10
subs[sp.Function('g00')(u, v)] += 10
subs[sp.Function('g11')(u, v)] += 10
e2 = e.subs(subs).doit()
print('trace identity gamma^AB Ric_AB + alpha^-1 box alpha:',
      [sp.N(e2.subs({u: a, v: b}), 15) for a, b in [(sp.Rational(1, 10), sp.Rational(-1, 7)), (sp.Rational(1, 5), sp.Rational(1, 3))]])
