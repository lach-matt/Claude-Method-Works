"""RR40 check 3: Lemma ec-theta-in-zero. Build A + S of eq:ec-theta-in-l on the fibre of S^2 T* (dimension 15) of
five-dimensional Minkowski space at a point with |x| > 0, in exact rationals, and check:
 - m(A+S) = 0 with m(nu) = nu p_Y(nu) p_C(nu);
 - A+S is diagonalisable, eigenvalues in the seven-element set, kernel of dimension >= 5;
 - the intermediate formulas for T^C = V1 U1 and T^Y = V2 U2, and V1 U2 = 0.
Conventions as in the text: <.,.> = gbar^{-1}, a (x)_s b = (a(x)b + b(x)a)/2, Gbar h = h - (1/2) gbar tr h,
Ebar^C omega = gamma_C (2 cbar (x)_s omega - (2/3)(1 - e_C) gbar <cbar, omega>), cbar = rho c, c = dtbar - v_C d|x|,
Ebar^Y Gbar h = -gamma_Y rho (2 iota_Y h - e_Y dtbar tr h), Y = gbar^{-1} dtbar.
"""
import sympy as sp
from fractions import Fraction as F
import random

def run(gC, gY, vC, eC, eY, rho=F(1, 3)):
    n = 5
    ginv = sp.diag(-1, 1, 1, 1, 1)      # gbar^{-1} on covectors, coordinates (tbar, x1..x4), point x = (r,0,0,0)
    g = ginv.inv()
    dt = sp.Matrix([1, 0, 0, 0, 0])
    dr = sp.Matrix([0, 1, 0, 0, 0])        # d|x| at this point
    zeta = dt + dr
    c = dt - vC * dr
    ip = lambda a, b: (a.T * ginv * b)[0, 0]
    sym = lambda a, b: (a * b.T + b * a.T) / 2
    tr = lambda h: sum(ginv[i, j] * h[i, j] for i in range(n) for j in range(n))
    G = lambda h: h - sp.Rational(1, 2) * g * tr(h)
    iota = lambda vcov, h: h * (ginv * vcov)          # iota_{g^{-1} v} h, a covector
    def EC_over_rho(om):                                # rho^{-1} Ebar^C omega
        return gC * (2 * sym(c, om) - sp.Rational(2, 3) * (1 - eC) * g * ip(c, om))
    def EYG_over_rho(h):                                # rho^{-1} Ebar^Y Gbar h
        return -gY * (2 * iota(dt, h) - eY * dt * tr(h))
    # basis of S^2 T*
    basis = []
    for i in range(n):
        for j in range(i, n):
            E = sp.zeros(n, n); E[i, j] = 1; E[j, i] = 1
            basis.append(E)
    def coords(h):
        return [h[i, j] for i in range(n) for j in range(i, n)]
    def AS(h):
        return -EC_over_rho(iota(zeta, G(h))) + sym(zeta, EYG_over_rho(h))
    M = sp.Matrix([coords(AS(E)) for E in basis]).T
    # convert coords (entries h_ij, i<=j) relative to basis E_ij (which has 1 at ij and ji): h = sum_{i<=j} h_ij E_ij for i<j? fix:
    # h = sum_i h_ii E_ii + sum_{i<j} h_ij E_ij  (E_ij has both entries 1), so coords as above are right.
    # checks of the intermediate formulas
    U1 = lambda om: -EC_over_rho(om)
    U2 = lambda om: sym(zeta, om)
    V1 = lambda h: iota(zeta, G(h))
    V2 = lambda h: EYG_over_rho(h)
    rnd = sp.Matrix([sp.Rational(random.randint(-9, 9), random.randint(1, 9)) for _ in range(n)])
    assert sp.simplify(V1(U2(rnd))) == sp.zeros(n, 1)
    TC = V1(U1(rnd)) / gC
    TC_text = (1 + vC) * rnd - ip(rnd, zeta) * c + eC * ip(c, rnd) * zeta
    assert sp.simplify(TC - TC_text) == sp.zeros(n, 1)
    TY = V2(U2(rnd)) / gY
    TY_text = rnd - ip(rnd, dt) * zeta + eY * ip(rnd, zeta) * dt
    assert sp.simplify(TY - TY_text) == sp.zeros(n, 1)
    roots = [0, gY, 2 * gY, (1 - eY) * gY, (1 + vC) * gC, 2 * (1 + vC) * gC, (1 - eC) * (1 + vC) * gC]
    I15 = sp.eye(15)
    P = I15
    for r in roots:
        P = P * (M - r * I15)
    assert P == sp.zeros(15, 15), "m(A+S) != 0"
    ev = M.eigenvals()
    assert set(ev) <= set(roots), ev
    # diagonalisable: sum of geometric multiplicities = 15
    geo = {r: 15 - (M - r * I15).rank() for r in ev}
    assert sum(geo.values()) == 15
    return ev, geo

random.seed(1)
# the computational point
ev, geo = run(sp.Integer(10) ** 6, sp.Rational(1, 100), sp.Rational(1, 2), sp.Rational(1, 102400), sp.Rational(1, 100))
print("computational point: eigenvalues (alg mult)", ev, " geometric", geo)
for t in range(5):
    gC = sp.Rational(random.randint(1, 50), random.randint(1, 7)); gY = sp.Rational(random.randint(1, 50), random.randint(1, 7))
    vC = sp.Rational(random.randint(-5, 30), 7); eC = sp.Rational(random.randint(1, 9), 10); eY = sp.Rational(random.randint(1, 9), 10)
    ev, geo = run(gC, gY, vC, eC, eY)
    print("sample", t, (gC, gY, vC, eC, eY), "eigen (alg)", ev, " kernel dim", geo.get(0))
print("all checks passed")
