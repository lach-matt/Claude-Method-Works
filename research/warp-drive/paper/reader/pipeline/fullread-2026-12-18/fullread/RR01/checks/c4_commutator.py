"""Check prop:vaidya (c)-(f) of Chapter 2 in Cartesian coordinates (tau, x1..x4):
det g0 = -1, the inverse, the commutator identity eq:commutator, and H0 = g0^{ab} Gamma[g0]^rho_ab.
Also lem:eigen's restricted forms and the contractions of (d)."""
import sympy as sp

tau, x1, x2, x3, x4 = sp.symbols('tau x1 x2 x3 x4', real=True)
X = [tau, x1, x2, x3, x4]
xs = [x1, x2, x3, x4]
r = sp.sqrt(x1**2 + x2**2 + x3**2 + x4**2)
v = tau + r
mu = sp.Function('mu')
m = mu(v)/r**2
eta = sp.diag(-1, 1, 1, 1, 1)
U = sp.Matrix([1] + [xi/r for xi in xs])        # array of dv
L0 = sp.Matrix([1] + [-xi/r for xi in xs])      # components of L0
g0 = eta + m*U*U.T
g0i = eta - m*L0*L0.T
ok = True
print('g0 g0inv = I:', sp.simplify(g0*g0i - sp.eye(5)) == sp.zeros(5, 5))
ok &= sp.simplify(g0*g0i - sp.eye(5)) == sp.zeros(5, 5)
print('det g0 =', sp.simplify(g0.det()))
ok &= sp.simplify(g0.det() + 1) == 0
u = sp.Function('u')(*X)


def D(f, a):
    return sp.diff(f, X[a])


def boxt(f):
    return sum(g0i[a, b]*D(D(f, a), b) for a in range(5) for b in range(5))


def L0op(f):
    return sum(L0[a]*D(f, a) for a in range(5))


def dr(f):
    return sum(xi/r*sp.diff(f, xi) for xi in xs)


lhs = L0op(boxt(u)) - boxt(L0op(u))
rhs = (2/r)*(boxt(u) + (D(L0op(u), 0) + dr(L0op(u)))) - 3/r**2*dr(u)
# evaluate the difference at a few rational points to avoid heavy simplification, keeping u and mu generic
dd = sp.expand(lhs - rhs)
pts = [(sp.Rational(1, 3), 1, 2, sp.Rational(1, 2), 3), (2, sp.Rational(-1, 2), sp.Rational(3, 4), 1, -1)]
for p in pts:
    val = dd.subs(dict(zip(X, p)))
    val = sp.simplify(val.doit())
    print('commutator difference at', p, ':', val)
    ok &= val == 0
# H0: g0^{ab} Gamma^rho_ab
Gam = [[[sum(g0i[rho, d]*(D(g0[d, a], b) + D(g0[d, b], a) - D(g0[a, b], d)) for d in range(5))/2
         for b in range(5)] for a in range(5)] for rho in range(5)]
H0 = [sum(g0i[a, b]*Gam[rho][a][b] for a in range(5) for b in range(5)) for rho in range(5)]
claim = [-mu(v)/r**3] + [mu(v)*xi/r**4 for xi in xs]
for p in pts:
    for rho in range(5):
        val = sp.simplify((H0[rho] - claim[rho]).subs(dict(zip(X, p))).doit())
        ok &= val == 0
    print('H0 checked at', p)
# (d) contractions
dtau = sp.Matrix([1, 0, 0, 0, 0]); drr = sp.Matrix([0] + [xi/r for xi in xs])
q = lambda A, B: sp.simplify((A.T*g0i*B)[0])
print('g0inv(dtau,dtau)=', q(dtau, dtau), ' g0inv(dr,dr)=', q(drr, drr), ' g0inv(dr,dtau)=', q(drr, dtau),
      ' g0inv(d(v+tau),.)=', q(U + dtau, U + dtau), ' g0inv(dv,dtau)=', q(U, dtau))
ok &= sp.simplify(q(dtau, dtau) + 1 + m) == 0 and sp.simplify(q(drr, drr) - 1 + m) == 0
ok &= sp.simplify(q(drr, dtau) - m) == 0 and sp.simplify(q(U + dtau, U + dtau) + 3 + m) == 0
ok &= sp.simplify(q(U, dtau) + 1) == 0
# lem:eigen: on ker d(v+tau) with Y = (-s/2, Yperp + s xhat): g0 = |Yperp|^2 + s^2 (3+m)/4
s_, mm = sp.symbols('s m', real=True)
blk = sp.Matrix([[-1 + mm, mm], [mm, 1 + mm]])   # (tau, xhat) block
Y = sp.Matrix([-s_/2, s_])
print('g0 on s-direction:', sp.factor((Y.T*blk*Y)[0]), ' Euclidean norm^2:', (Y.T*Y)[0])
ok &= sp.simplify((Y.T*blk*Y)[0] - s_**2*(3 + mm)/4) == 0
nu = sp.Matrix([1, -2])/sp.sqrt(5)
print('nu^T g0^-1 nu =', sp.simplify((nu.T*blk.inv()*nu)[0]))
ok &= sp.simplify((nu.T*blk.inv()*nu)[0] - (3 - 9*mm)/5) == 0
ev = blk.eigenvals()
print('eigenvalues of the block:', ev)
print('ALL OK' if ok else 'FAILURE')
