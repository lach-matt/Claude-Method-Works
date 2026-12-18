"""Reader R-P-RES2: symbolic check of lem:tl5-hfphi-frame and the J = () closed form, from chapter 87's definitions.
Coordinates (u, v, x, phi1, phi2) at a point; g-hat = -4 Om^2 du dv + e^(2 zeta)(dx - b du)^2 + e^(2A) dphi1^2 + e^(2B) dphi2^2
(87:3672), zeta, A, B of eq:tl5-radii, b = w s, w = 1 - x^2; T = e4 + c e3, |T| = 2 sqrt(c) Om, E0 = T/|T|,
E1 = (e4 - c e3)/|T| (def:tl5-hf-frame); k = g + 2 g(E0,.) (x) g(E0,.).  rho Ric from eq:tl5-hf-residual."""
import sympy as sp
R, P, Q, W, s, c = sp.symbols('R P Q W s c', positive=True)
x = sp.symbols('x', real=True)
fll, fln, fnn, flx, fnx, fxx, f11, f22 = sp.symbols('fll fln fnn flx fnx fxx f11 f22', real=True)
S = P + Q; w = 1 - x**2; b = w*s
Om2 = sp.exp(2*W); Om = sp.exp(W)
zeta = sp.log(R) - S - sp.log(4*w)/2
A = sp.log(R) + P + sp.log((1 + x)/2)/2
B = sp.log(R) + Q + sp.log((1 - x)/2)/2
# one-forms as row vectors in (du, dv, dx, dphi1, dphi2)
du = sp.Matrix([[1, 0, 0, 0, 0]]); dv = sp.Matrix([[0, 1, 0, 0, 0]]); dx = sp.Matrix([[0, 0, 1, 0, 0]])
dp1 = sp.Matrix([[0, 0, 0, 1, 0]]); dp2 = sp.Matrix([[0, 0, 0, 0, 1]])
sym = lambda a, bb: (a.T*bb + bb.T*a)/2
sq = lambda a: a.T*a
th = dx - b*du
g = -4*Om2*sym(du, dv) + sp.exp(2*zeta)*sq(th) + sp.exp(2*A)*sq(dp1) + sp.exp(2*B)*sq(dp2)
e4 = sp.Matrix([0, 1, 0, 0, 0]); e3 = sp.Matrix([1, 0, b, 0, 0])
T = e4 + c*e3; Tn = 2*sp.sqrt(c)*Om
assert sp.simplify((T.T*g*T)[0] + Tn**2) == 0                     # |T| is the g-length of the timelike T
E0 = T/Tn; E1 = (e4 - c*e3)/Tn
gE0 = (g*E0).T
k = g + 2*gE0.T*gE0
ex = sp.Matrix([0, 0, sp.exp(-zeta), 0, 0]); e1 = sp.Matrix([0, 0, 0, sp.exp(-A), 0]); e2 = sp.Matrix([0, 0, 0, 0, sp.exp(-B)])
Ep = (E0 + E1)/sp.sqrt(2); Em = (E0 - E1)/sp.sqrt(2)
F = [Ep, Em, ex, e1, e2]
Fm = sp.Matrix.hstack(*F)
kk = sp.simplify(Fm.T*k*Fm)
print('k in F^Phi (expect identity):', kk == sp.eye(5))
gg = sp.simplify(Fm.T*g*Fm)
print('g in F^Phi:', gg.tolist())
l = e4; nh = e3/(2*Om2)
print('l - (|T|/sqrt2) E+ :', sp.simplify(l - Tn/sp.sqrt(2)*Ep).T, '  nhat - (sqrt2/|T|) E- :', sp.simplify(nh - sp.sqrt(2)/Tn*Em).T)
# rho Ric from eq:tl5-hf-residual (K12^b = ((1+x)/2) dphi1, K34^b = ((1-x)/2) dphi2 where |x| < 1)
D1 = sp.exp(2*P)*f11 - sp.exp(-2*S)*fxx; D2 = sp.exp(2*Q)*f22 - sp.exp(-2*S)*fxx
K12 = (1 + x)/2*dp1; K34 = (1 - x)/2*dp2
gam0 = sq(dx)/(4*w) + (1 + x)/2*sq(dp1) + (1 - x)/2*sq(dp2)
Wq = {'ll': sq(dv), 'ln': 4*Om2*sym(du, dv), 'nn': 4*Om2**2*sq(du), 'lx': R*sp.exp(-S)*sym(dv, th),
      'nx': 2*Om2*R*sp.exp(-S)*sym(du, th), 'xx': R**2*sp.exp(-2*S)/4*(4*gam0 - 2*s*sym(du, dx) + w*s**2*sq(du)),
      'D1': 2*R**2*sq(K12), 'D2': 2*R**2*sq(K34)}                  # rho W_q
rq = {'ll': fll, 'ln': fln, 'nn': fnn, 'lx': flx, 'nx': fnx, 'xx': fxx, 'D1': D1/(1 + x), 'D2': D2/(1 - x)}
rhoRic = sum((rq[q]*Wq[q] for q in Wq), sp.zeros(5, 5))
comp = sp.simplify(Fm.T*rhoRic*Fm)                                  # components of rho Ric in F^Phi
lhs = sp.simplify(sum(comp[i, j]**2 for i in range(5) for j in range(5)))
Tm2 = Tn**2
rhs = 4*Tm2**-2*fll**2 + 2*fln**2 + Tm2**2*fnn**2/4 + w*(4*fll*0 + 4*Tm2**-1*flx**2 + Tm2*fnx**2) + fxx**2 + f11**2 + f22**2
print('identity eq:tl5-hfphi-identity holds:', sp.simplify(sp.expand(lhs - rhs)) == 0)
# the components themselves (no cross terms): print the nonzero ones
for i in range(5):
    for j in range(i, 5):
        if comp[i, j] != 0:
            print('  comp', (i, j), sp.simplify(comp[i, j]))
# W_q in F^Phi (rho W_q components), and the J = () closed form
print('rho W_q in F^Phi:')
for q in Wq:
    C = sp.simplify(Fm.T*Wq[q]*Fm)
    print('  ', q, {(i, j): sp.simplify(C[i, j]) for i in range(5) for j in range(i, 5) if sp.simplify(C[i, j]) != 0})
# closed form of G^Phi_() * rho: the six f-tilde tensors' F^Phi components, slots 33/44 replaced by 1
Y = sp.zeros(5, 5).as_mutable()
for q in ['ll', 'ln', 'nn', 'lx', 'nx', 'xx']:
    Y = (Y + sp.simplify(Fm.T*Wq[q]*Fm).applyfunc(sp.Abs)).as_mutable()
Y[3, 3] = 1; Y[4, 4] = 1
G0sq = sp.simplify(sum(Y[i, j]**2 for i in range(5) for j in range(5)))
closed = 4*Tm2**-2 + Tm2**2/4 + w*(4/Tm2 + Tm2) + 5
print('G^Phi_() closed form holds (|x| < 1, abs taken):', sp.simplify(G0sq.subs(x, sp.Rational(1, 3)) - closed.subs(x, sp.Rational(1, 3))) == 0,
      sp.simplify(G0sq.subs(x, -sp.Rational(3, 5)) - closed.subs(x, -sp.Rational(3, 5))) == 0)
