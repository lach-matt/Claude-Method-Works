"""Independent check: frame components of Ric of the class metric from the 5D metric directly (sympy, exact),
against the regular scheme, at a test point with random jets (computed)."""
import sympy as sp, random
from regform import regular_components
u, v, X, p1, p2 = sp.symbols('u v x p1 p2', real=True)
C = [u, v, X, p1, p2]
random.seed(3)
def rnd(): return sp.Rational(random.randint(-900, 900), 1000)
# test fields: quadratic polynomials in (u, v, x) about (u0, v0, x0) with random coefficients
u0, v0 = sp.Rational(-3), sp.Rational(2)
def field(c0):
    e = c0
    mons = [u - u0, v - v0, X, (u - u0)**2, (u - u0)*(v - v0), (v - v0)**2, (u - u0)*X, (v - v0)*X, X**2]
    for mm in mons:
        e += rnd() * mm
    return e
Fs = {'R': field(3), 'm': field(0), 'n': field(0), 'W': field(-sp.Rational(1, 2)), 's': field(0)}
R, m, n, W, s = (Fs[k] for k in ('R', 'm', 'n', 'W', 's'))
P = (2*(1+X)*m - (1-X)*n)/3; Q = (2*(1-X)*n - (1+X)*m)/3
Gx = R**2*sp.exp(-2*(P+Q))/(4*(1-X**2)); beta = (1-X**2)*s
g = sp.zeros(5)
g[0, 1] = g[1, 0] = -2*sp.exp(2*W); g[2, 2] = Gx; g[0, 2] = g[2, 0] = -Gx*beta; g[0, 0] = Gx*beta**2
g[3, 3] = R**2*(1+X)/2*sp.exp(2*P); g[4, 4] = R**2*(1-X)/2*sp.exp(2*Q)
def ricci_at(g, pt):
    gi = g.inv()
    Gam = [[[sum(gi[a, d]*(sp.diff(g[d, b], C[c]) + sp.diff(g[d, c], C[b]) - sp.diff(g[b, c], C[d])) for d in range(5))/2
             for c in range(5)] for b in range(5)] for a in range(5)]
    Ric = sp.zeros(5)
    for b in range(5):
        for c in range(b, 5):
            e = 0
            for a in range(5):
                e += sp.diff(Gam[a][b][c], C[a]) - sp.diff(Gam[a][b][a], C[c])
                for d in range(5):
                    e += Gam[a][a][d]*Gam[d][b][c] - Gam[a][c][d]*Gam[d][b][a]
            Ric[b, c] = Ric[c, b] = e.subs(pt)
    return Ric
for x0 in (sp.Rational(3, 10), sp.Rational(-97, 100), sp.Rational(999, 1000)):
    pt = {u: u0, v: v0, X: x0, p1: 0, p2: 0}
    Ric = ricci_at(g, pt)
    Ric = Ric.applyfunc(lambda e: sp.N(e, 40))
    gv = g.subs(pt).applyfunc(lambda e: sp.N(e, 40))
    O2 = gv[0, 1] / -2
    bval = beta.subs(pt)
    l = sp.Matrix([0, 1, 0, 0, 0]); nh = sp.Matrix([1, 0, bval, 0, 0]) / (2*O2)
    ex = sp.Matrix([0, 0, 1, 0, 0]) / sp.sqrt(gv[2, 2]); e1 = sp.Matrix([0, 0, 0, 1, 0]) / sp.sqrt(gv[3, 3])
    e2 = sp.Matrix([0, 0, 0, 0, 1]) / sp.sqrt(gv[4, 4])
    E = {'l': l, 'n': nh, 'x': ex, '1': e1, '2': e2}
    direct = {ab: (E[ab[0]].T * Ric * E[ab[1]])[0, 0] for ab in ('ll', 'ln', 'nn', 'lx', 'nx', 'xx', '11', '22')}
    # jets at the point
    J = {}
    for k, F in Fs.items():
        J[k] = {}
        for d in ('', 'u', 'v', 'x', 'uu', 'uv', 'vv', 'ux', 'vx', 'xx'):
            e = F
            for ch in d:
                e = sp.diff(e, {'u': u, 'v': v, 'x': X}[ch])
            J[k][d] = sp.N(e.subs(pt), 40)
    Sval = ((1+x0)*J['m'][''] + (1-x0)*J['n'][''])/3
    f = regular_components(sp.N(x0, 40), J, sp.exp(Sval), sp.exp(2*J['W']['']), one=sp.Float(1, 40))
    qv = sp.sqrt(1 - x0**2)
    worst = max(abs(direct[ab] - f[ab]*(qv if ab in ('lx', 'nx') else 1)) for ab in direct)
    print('x0 =', x0, ' max |Ric(e_a,e_b) direct - regular scheme| =', sp.N(worst, 5),
          ' sizes:', [sp.N(direct[ab], 4) for ab in direct])
