"""RR31 check 2: the operator identity eq:iv-3-3 (prop:iv-3-1), exact, sympy.

In a = log rho0, b = log rhoI: X0 = d_a, X_I = d_b, the b-density is da db dg (angular part commutes and is replaced by
the eigenvalue lam of Delta + 3/4). w^2 = exp(-2 al0 a - 2 alI b), rhoI = e^b, Y0 = X0 - X_I, V = Y0 - k X_I.
L0 = -2 X_I Y0 + rhoI lam, W = w^2 V, div W = V(w^2) (V has constant coefficients).
Claim: [L0, W] - (div W) L0 = 4|alI| Y0* w^2 Y0 + 4 k (al0 - alI) X_I* w^2 X_I + c_A rhoI w^2 lam,
with X* = -X and c_A = 1 + 2(al0 - alI) + k(1 - 2 alI). Also checks the intermediate line of the proof:
[-2 X_I Y0, w^2 V] - 2(2 al0 - 2(1+k) alI) w^2 X_I Y0 = w^2(4 alI Y0^2 - 4 k (al0 - alI) X_I^2) - 8 alI (al0 - alI) w^2 V,
and that the 'w^2 in front' form misses exactly -8 alI (al0 - alI) w^2 V.
"""
import sympy as sp

a, b = sp.symbols('a b', real=True)
al0, alI, k, lam = sp.symbols('alpha0 alphaI kappa lam', real=True)
u = sp.Function('u')(a, b)
w2 = sp.exp(-2*al0*a - 2*alI*b)
rhoI = sp.exp(b)

X0 = lambda f: sp.diff(f, a)
XI = lambda f: sp.diff(f, b)
Y0 = lambda f: X0(f) - XI(f)
V = lambda f: Y0(f) - k*XI(f)
L0 = lambda f: -2*XI(Y0(f)) + rhoI*lam*f
W = lambda f: w2*V(f)
divW = V(w2)

Qbar = L0(W(u)) - W(L0(u)) - divW*L0(u)

absalI = -alI  # alpha_I < 0
cA = 1 + 2*(al0 - alI) + k*(1 - 2*alI)
rhs = 4*absalI*(-Y0(w2*Y0(u))) + 4*k*(al0 - alI)*(-XI(w2*XI(u))) + cA*rhoI*w2*lam*u
print('eq:iv-3-3 exact:', sp.simplify(sp.expand(Qbar - rhs)) == 0)
print('-div W = w^2 (2 al0 - 2(1+k) alI):', sp.simplify(-divW - w2*(2*al0 - 2*(1 + k)*alI)) == 0)

# intermediate line (second-order part without the angular term)
L2 = lambda f: -2*XI(Y0(f))
comm = L2(W(u)) - W(L2(u))
lhs_mid = comm - 2*(2*al0 - 2*(1 + k)*alI)*w2*XI(Y0(u))
rhs_mid = w2*(4*alI*Y0(Y0(u)) - 4*k*(al0 - alI)*XI(XI(u))) - 8*alI*(al0 - alI)*w2*V(u)
print('intermediate line:', sp.simplify(sp.expand(lhs_mid - rhs_mid)) == 0)
# the first expanded line
rhs_mid1 = (-8*alI*(al0 - alI)*w2*V(u) + 4*(al0 - alI)*w2*XI(V(u)) + 4*alI*w2*Y0(V(u))
            - 4*(al0 - (1 + k)*alI)*w2*XI(Y0(u)))
print('first expanded line:', sp.simplify(sp.expand(lhs_mid - rhs_mid1)) == 0)
# angular part
ang = rhoI*lam*W(u) - W(rhoI*lam*u) - divW*rhoI*lam*u
print('angular part = cA rhoI w^2 lam u:', sp.simplify(sp.expand(ang - cA*rhoI*w2*lam*u)) == 0)
# the w^2-in-front form differs by the first-order term
front = w2*(4*alI*Y0(Y0(u)) - 4*k*(al0 - alI)*XI(XI(u)) + cA*rhoI*lam*u)
print('Qbar - front = -8 alI (al0 - alI) w^2 V u:',
      sp.simplify(sp.expand(Qbar - front + 8*alI*(al0 - alI)*w2*V(u))) == 0)

# positivity of the per-slot form 4(d - alI)|Y|^2 - 4 k d Re(Y Zbar) + 4 k (al0 - alI)|Z|^2 (prop:iv1-2-2)
d = sp.symbols('d', nonnegative=True)
M = sp.Matrix([[4*(d - alI), -2*k*d], [-2*k*d, 4*k*(al0 - alI)]])
print('det of per-slot form / 4k =', sp.factor(M.det()/(4*k)), ' (> 0 iff 4(d - alI)(al0 - alI) > k d^2)')

# Poincare constant: int e^{2 alI s}|u|^2 <= alI^-2 int e^{2 alI s}|u'|^2, kernel e^{alI (s - s')} has L1 norm |alI|^-1
s_ = sp.symbols('s_', positive=True)
print('L1 norm of e^{alI s}, s>0, alI<0:', sp.integrate(sp.exp(-sp.Symbol('m', positive=True)*s_), (s_, 0, sp.oo)))
