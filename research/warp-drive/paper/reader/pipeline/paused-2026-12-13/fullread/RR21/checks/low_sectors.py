# Check of lem. s15-low (a), (b), (c) and cor. s15-low (b) on five-dimensional Tangherlini.
import sympy as sp, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tangherlini import *

a, b, c = [sp.Function(n)(r) for n in 'abc']
E = sp.exp(-sp.I*sigma*t)
I = sp.I

# (a): h = e^{-i sigma t}(2a dt dr + b dr^2)
h = sym2(5, {(0, 1): a*E, (1, 1): b*E})
R = dRic(h, [(0, 1), (2, 2), (0, 0), (1, 1)])
tr_claim = -(3*I*sigma*f/(2*r))*b*E
ij_claim = (I*sigma*r*a + (f/(2*r**2))*(2*(m0 + 2*r**2)*b + r**3*f*sp.diff(b, r)))*E
assert sp.simplify(R[(0, 1)] - tr_claim) == 0
assert sp.simplify(R[(2, 2)] - ij_claim) == 0          # gamma_chichi = 1
print('(a) tr and ij components confirmed')

# (b): S = cos chi in S_1 (k^2 = 3), S_i = -D_i S / k, so S_chi = sin(chi)/sqrt 3
k = sp.sqrt(3)
S = sp.cos(chi); Schi = sp.sin(chi)/k
h = sym2(5, {(0, 1): a*S*E, (1, 1): b*S*E, (1, 2): r*c*Schi*E})
R = dRic(h, [(0, 1), (1, 2), (0, 2), (1, 1), (2, 2), (3, 3)])
ap, bp, cp = sp.diff(a, r), sp.diff(b, r), sp.diff(c, r)
claims = {
 (0, 1): (S/(2*r**3))*(3*r*a - I*sigma*(3*r**2*b + k*r**2*c - 3*m0*b)),
 (1, 2): -(Schi/(2*k*r**3*(r**2 - m0)))*(3*I*sigma*r**5*a + 3*(r**2 - m0)*(2*r**2 - m0)*b
                                          + k*r**2*(4*(r**2 - m0) + sigma**2*r**4)*c),
 (0, 2): -(Schi/(2*k*r**3))*(3*(m0 + r**2)*a + r*(r**2 - m0)*(3*ap + I*sigma*(3*b + k*(4*c + r*cp)))),
 (1, 1): (S/(2*r**4*(r**2 - m0)))*(2*I*sigma*m0*r**5*a/(r**2 - m0) + 2*I*sigma*r**6*ap
          + (3*r**4 + 3*m0*r**2 - 4*m0**2 - sigma**2*r**6)*b + r*(3*r**2 - 2*m0)*(r**2 - m0)*bp
          + 2*k*r**4*c + 2*k*r**3*(r**2 - m0)*cp),
 (2, 2): (S/(6*r**4))*(6*I*sigma*r**5*a + 3*(r**2 - m0)*(2*m0 + 5*r**2)*b + 2*k*r**2*(5*r**2 - 3*m0)*c
          + 3*r*(r**2 - m0)**2*bp + 2*k*r**3*(r**2 - m0)*cp),
}
for key, cl in claims.items():
    d = sp.simplify(sp.expand(R[key]/E) - sp.expand(cl))
    print('(b) component', key, 'difference:', d)
    assert d == 0
# the (th,th) component must be sin^2 chi times the (chi,chi) one (gamma_ij structure)
assert sp.simplify(R[(3, 3)] - sp.sin(chi)**2*R[(2, 2)]) == 0
print('(b) all five components confirmed')

# cor. s15-low (b): solve tr and ri for a, c
A, C, B, Bp = sp.symbols('A C B Bp')
eqs = [claims[(0, 1)].subs({a: A, c: C, b: B})/S, claims[(1, 2)].subs({a: A, c: C, b: B})/Schi]
sol = sp.solve(eqs, [A, C], dict=True)[0]
assert sp.simplify(sol[A] - (I*sigma/(4*r))*(2*r**2 - 3*m0 + sigma**2*r**4)*B) == 0
assert sp.simplify(sol[C] - (k/(4*r**2))*(m0 - 2*r**2 + sigma**2*r**4)*B) == 0
M = sp.Matrix([[3*r, -I*sigma*k*r**2], [3*I*sigma*r**5, k*r**2*(4*(r**2 - m0) + sigma**2*r**4)]])
assert sp.simplify(M.det() - 12*k*r**3*(r**2 - m0)) == 0
print('cor (b): a, c and the determinant confirmed')
# substitute a = alpha(r) b, c = gamma(r) b into the angular and ti components
bb = sp.Function('b')(r)
aa = sol[A].subs(B, bb); cc = sol[C].subs(B, bb)
ang = claims[(2, 2)].subs({a: aa, c: cc}).doit()
ti = claims[(0, 2)].subs({a: aa, c: cc}).doit()
P = r*(r**2 - m0)*(sigma**2*r**4 - m0)
Q1 = 5*m0**2 - 3*m0*r**2 + 2*m0*sigma**2*r**4 - 5*sigma**2*r**6 + sigma**4*r**8
Q2 = -4*m0**2 + 3*m0*r**2 - 4*m0*sigma**2*r**4 + 5*sigma**2*r**6
assert sp.simplify(ang - (-(S/(4*r**4))*(Q1*bb - P*sp.diff(bb, r)))) == 0
assert sp.simplify(ti - (-(k*I*sigma*Schi/(4*r**4))*(Q2*bb + P*sp.diff(bb, r)))) == 0
assert sp.expand(Q1 + Q2 - (sigma**2*r**4 - m0)**2) == 0
print('cor (b): angular and ti reductions, Q1 + Q2 confirmed')
# sigma = 0: rr and angular components
rr0 = claims[(1, 1)].subs({a: aa, c: cc}).doit().subs(sigma, 0)
an0 = ang.subs(sigma, 0)
assert sp.simplify(rr0 - (m0*S/(4*r**4*(r**2 - m0)))*((3*r**2 - 2*m0)*bb - r*(r**2 - m0)*sp.diff(bb, r))) == 0
assert sp.simplify(an0 - (m0*S/(4*r**4))*((3*r**2 - 5*m0)*bb - r*(r**2 - m0)*sp.diff(bb, r))) == 0
print('cor (b): sigma = 0 rr and angular forms confirmed; difference 3 m0 b')

# (c): Einstein tensor of -A dt^2 + B dr^2 + r^2 gamma
Af, Bf = sp.Function('A')(r), sp.Function('B')(r)
xx = x
gg = sp.diag(-Af, Bf, r**2, r**2*sp.sin(chi)**2, r**2*sp.sin(chi)**2*sp.sin(th)**2)
ggi = gg.inv()
G3 = [[[sum(ggi[p, d]*(sp.diff(gg[d, q], xx[s]) + sp.diff(gg[d, s], xx[q]) - sp.diff(gg[q, s], xx[d]))
            for d in range(5))/2 for s in range(5)] for q in range(5)] for p in range(5)]
def Ric(q, s):
    return sp.simplify(sum(sp.diff(G3[p][q][s], xx[p]) for p in range(5)) - sum(sp.diff(G3[p][p][q], xx[s]) for p in range(5))
            + sum(G3[p][p][d]*G3[d][q][s] - G3[p][s][d]*G3[d][p][q] for p in range(5) for d in range(5)))
Rc = sp.diag(*[Ric(i, i) for i in range(5)])
Rs = sp.simplify(sum(ggi[i, i]*Rc[i, i] for i in range(5)))
Gtt = sp.simplify(ggi[0, 0]*Rc[0, 0] - Rs/2); Grr = sp.simplify(ggi[1, 1]*Rc[1, 1] - Rs/2)
assert sp.simplify(Gtt - (-(sp.Rational(3, 2)/r**3)*sp.diff(r**2*(1 - 1/Bf), r))) == 0
assert sp.simplify(Grr - Gtt - (sp.Rational(3, 2)/(r*Bf))*sp.diff(sp.log(Af*Bf), r)) == 0
eps = sp.symbols('epsilon')
aS, bS = sp.Function('a')(r), sp.Function('b')(r)
sub = {Af: f - eps*aS, Bf: 1/f + eps*bS}
dGtt = sp.simplify(sp.diff(Gtt.subs(sub).doit(), eps).subs(eps, 0))
dGrr = sp.simplify(sp.diff((Grr - Gtt).subs(sub).doit(), eps).subs(eps, 0))
assert sp.simplify(dGtt - (-(sp.Rational(3, 2)/r**3)*sp.diff(r**2*f**2*bS, r))) == 0
assert sp.simplify(dGrr - (3*f/(2*r))*sp.diff(f*bS - aS/f, r)) == 0
print('(c) Einstein tensor and its linearisation confirmed')
# cor (c): solutions
c1, md = sp.symbols('c_1 mdot')
asol = c1*f + md/r**2; bsol = md/(r**2*f**2)
assert sp.simplify(dGtt.subs({aS: asol, bS: bsol}).doit()) == 0
assert sp.simplify(dGrr.subs({aS: asol, bS: bsol}).doit()) == 0
print('cor (c) confirmed')
