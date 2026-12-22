"""RR18 check 1: Lemma s14-box-c and Proposition np-10-12 (ii)-(iii).

Computes the constraint propagation operator Box^C = 2 delta G (delta* + E^C) on 4+1 Minkowski space directly from
the definitions (Cartesian coordinates, flat, so covariant derivatives are partial derivatives), with
c = r^-1 (dt - v dr) and trace weight m_tr = 2/3, on stationary 1-forms r^-iota (A S dt + B S dr + C r dS) and
r^-iota r V, and compares the result with the matrix hN_l(iota) of eq:s14-nl and with p_(v).
Then checks P_0 = -(iota-2) C, P_1(2) = 0, P_l|h=0 = 8v(iota-2)Q_5, and the top-weight parts.
Exact arithmetic (sympy), evaluation at rational points with rational r.
"""
import sympy as sp

t = sp.Symbol('t')
X = sp.symbols('x1:5')
coords = (t,) + X
iota, v, e, h, A, B, C = sp.symbols('iota v e h A B C')
eta = sp.diag(-1, 1, 1, 1, 1)
etainv = eta.inv()
r = sp.sqrt(sum(x**2 for x in X))
mtr = sp.Rational(2, 3)
D = 5

c = [1/r] + [-v*x/r**2 for x in X]           # c = r^-1(dt - v dr), dr = x_i/r dx^i


IOTAS = [sp.Rational(1, 3), sp.Rational(7, 5), sp.Integer(-2), sp.Rational(5, 2), sp.Rational(-11, 7)]


def iszero(expr):
    """expr is, for fixed point, a polynomial in iota times powers r^(-iota); test at rational iota values."""
    for q in IOTAS:
        val = sp.nsimplify(sp.simplify(expr.subs(iota, q)))
        if sp.simplify(val) != 0:
            return False
    return True


def boxC(om):
    """om: list of 5 components (covector). Returns Box^C om, components."""
    # delta* om
    ds = sp.zeros(D, D)
    for a in range(D):
        for b in range(D):
            ds[a, b] = sp.Rational(1, 2)*(sp.diff(om[b], coords[a]) + sp.diff(om[a], coords[b]))
    cw = sum(etainv[a, a]*c[a]*om[a] for a in range(D))
    EC = sp.zeros(D, D)
    for a in range(D):
        for b in range(D):
            EC[a, b] = (c[a]*om[b] + c[b]*om[a] - mtr*(1 - e)*eta[a, b]*cw)/h
    k = ds + EC
    trk = sum(etainv[a, a]*k[a, a] for a in range(D))
    Gk = k - sp.Rational(1, 2)*eta*trk
    # (delta k)_a = - g^{bc} d_c k_{ab}
    out = []
    for a in range(D):
        out.append(2*(-sum(etainv[b, b]*sp.diff(Gk[a, b], coords[b]) for b in range(D))))
    return out


pts = [(1, 2, 2, 4), (2, 3, 6, 0), (1, 1, 1, 1), (2, 4, 5, 6)]


def matrix_claim(kap):
    ii = iota
    return sp.Matrix([
        [h*(kap - ii**2 + 2*ii) - 2*v*(ii - 2), 2*(ii - 2), 2*kap],
        [2*e*(ii + 1), h*(kap + 3 - ii**2 + 2*ii) + 2*e*v*(ii + 1) - 4*v*(ii - 2), -2*kap*(h + v)],
        [-2*e, -2*(e*v + h), h*(kap - 1 - ii**2 + 2*ii) - 2*v*(ii - 3)]])


def scalar_check(Hpoly, l):
    S = Hpoly/r**l
    kap = l*(l + 2)
    n = [x/r for x in X]
    dS = [sp.diff(S, x) for x in X]
    om = [A*r**(-iota)*S] + [r**(-iota)*(B*S*n[i] + C*r*dS[i]) for i in range(4)]
    res = boxC(om)
    ok = True
    Mc = matrix_claim(kap)
    for p in pts:
        sub = dict(zip(X, p))
        rv = sp.sqrt(sum(q**2 for q in p))
        Sv = S.subs(sub)
        if Sv == 0:
            continue
        resv = [sp.simplify(q.subs(sub)) for q in res]
        nv = [sp.Rational(q)/rv for q in p]
        dSv = [q.subs(sub) for q in dS]
        fac = rv**(-iota - 2)
        Ap = sp.simplify(resv[0]/(fac*Sv))
        rad = sum(resv[1 + i]*nv[i] for i in range(4))
        Bp = sp.simplify(rad/(fac*Sv))
        tang = [resv[1 + i] - rad*nv[i] for i in range(4)]
        nd2 = sum((rv*q)**2 for q in dSv)
        if nd2 == 0:
            Cp = 0
            resid = [sp.simplify(q) for q in tang]
        else:
            Cp = sp.simplify(sum(tang[i]*rv*dSv[i] for i in range(4))/(nd2*fac))
            resid = [sp.simplify(tang[i] - Cp*fac*rv*dSv[i]) for i in range(4)]
        vec = sp.Matrix([A, B, C]) if l >= 1 else sp.Matrix([A, B, 0])
        claim = (Mc*vec)/h
        if l == 0:
            claim = sp.Matrix(Mc[:2, :2]*sp.Matrix([A, B])/h).col_join(sp.Matrix([0]))
        diff = [sp.simplify(sp.expand(Ap - claim[0])), sp.simplify(sp.expand(Bp - claim[1]))]
        if l >= 1:
            diff.append(sp.simplify(sp.expand(Cp - claim[2])))
        if not all(iszero(d) for d in diff) or not all(iszero(q) for q in resid):
            ok = False
            print('MISMATCH l=%d at %s:' % (l, p), diff, resid)
    print('scalar type l=%d (%s): %s' % (l, Hpoly, 'OK' if ok else 'FAIL'))
    return ok


def vector_check(comps, l):
    # r V has Cartesian components r^-l * comps (harmonic polynomials of degree l)
    kap = l*(l + 2)
    om = [0] + [r**(-iota - l)*q for q in comps]
    res = boxC(om)
    pv = -h*iota**2 + (2*h - 2*v)*iota + h*kap + 6*v
    ok = True
    for p in pts:
        sub = dict(zip(X, p))
        rv = sp.sqrt(sum(q**2 for q in p))
        for i in range(5):
            lhs = sp.simplify(res[i].subs(sub))
            rhs = sp.simplify((pv/h)*(rv**(-2)*om[i]).subs(sub))
            if not iszero(lhs - rhs):
                ok = False
                print('vector MISMATCH', l, p, i, sp.simplify(lhs - rhs))
    print('vector type l=%d: %s' % (l, 'OK' if ok else 'FAIL'))
    return ok


x1, x2, x3, x4 = X
allok = True
allok &= scalar_check(sp.Integer(1), 0)
allok &= scalar_check(x1, 1)
allok &= scalar_check(x1*x2, 2)
allok &= scalar_check(x1**2 - x3**2, 2)
allok &= scalar_check(x1*x2*x3, 3)
allok &= vector_check([-x2, x1, 0, 0], 1)
allok &= vector_check([-x2*x3, x1*x3, 0, 0], 2)
allok &= vector_check([-x2*x3*x4, x1*x3*x4, 0, 0], 3)

# (iii): polynomials
kap = sp.Symbol('kappa')
Mk = matrix_claim(kap)
Pl = sp.expand(Mk.det())
P0 = sp.expand(Mk[:2, :2].det().subs(kap, 0))
Cpoly = (-h**2*iota**3 + h*(2*h + 2*e*v - 6*v)*iota**2
         + (3*h**2 + 2*e*h*v + 12*h*v + 4*e*(1 + v**2) - 8*v**2)*iota + 6*h*v + 4*e*(1 + v**2) + 16*v**2)
print('P_0 = -(iota-2)C:', sp.expand(P0 + (iota - 2)*Cpoly) == 0)
print('P_1(2) = 0:', sp.expand(Pl.subs({kap: 3, iota: 2})) == 0)
Q5 = e*((v**2 - 1)*kap + (1 + v**2)*(iota - 3)*(iota + 1)) - 2*v**2*(iota - 2)*(iota - 3)
print('P_l|h=0 = 8v(iota-2)Q5:', sp.expand(Pl.subs(h, 0) - 8*v*(iota - 2)*Q5) == 0)
print('Q5 at e=0 times 8v(iota-2) = -16v^3(iota-3)(iota-2)^2:',
      sp.expand((8*v*(iota - 2)*Q5).subs(e, 0) + 16*v**3*(iota - 3)*(iota - 2)**2) == 0)
print('leading coeff of P_l in iota is -h^3:', sp.Poly(Pl, iota).LC() == -h**3, sp.Poly(Pl, iota).degree())
# top weight: iota weight 1, kappa weight 2
lam = sp.Symbol('lam')
Pw = sp.expand(Pl.subs({iota: lam*iota, kap: lam**2*kap}))
top = sp.Poly(Pw, lam)
print('weighted degree of P_l:', top.degree(), ' top part = h^3(kappa-iota^2)^3:',
      sp.expand(top.coeff_monomial(lam**6) - h**3*(kap - iota**2)**3) == 0)
pv = -h*iota**2 + (2*h - 2*v)*iota + h*kap + 6*v
pw = sp.Poly(sp.expand(pv.subs({iota: lam*iota, kap: lam**2*kap})), lam)
print('top of p_(v) = h(kappa - iota^2):', sp.expand(pw.coeff_monomial(lam**2) - h*(kap - iota**2)) == 0)
# entries: terms h^a iota^b with b <= a+1
ok = True
for ent in Mk:
    for term in sp.Poly(sp.expand(ent), h, iota).terms():
        (a, b), _ = term
        if b > a + 1:
            ok = False
print('every entry has b <= a+1:', ok)
print('ALL entry checks OK' if allok else 'SOME CHECK FAILED')
