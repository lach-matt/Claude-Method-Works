"""R2-O check for RR31-m1 and RR31-n1, sympy exact.

(D) Why the absorption threshold of prop:iv-3-1 at k = 0 depends on alpha_I. In a = log rho0, b = log rhoI
    (X0 = d_a, X_I = d_b, Y0 = X0 - X_I, x_I = e^(b/2)), the coercive form of eq:iv-3-3 has the coefficient
    4|alpha_I| on |w Y0 u|^2. Add to L0 a model error L1 := x_I Y0^2 of the class x_I Diff^2_(e,b) that L - L0 lies in
    ([[eq:iv-2-2]]). Its contribution Q1 := [L1, W] - (div W) L1, W = w^2 V, has a second-order part whose Y0^2
    coefficient is x_I w^2 times an affine function of (alpha0, alpha_I, kappa) that does not vanish at alpha_I = 0.
    So absorbing c * (that coefficient) into 4|alpha_I| needs c below a bound that tends to 0 as alpha_I -> 0-:
    no single c < c_sharp serves every alpha_I < min(alpha0, 0), which is what the statement asserts.
    Control: with L1 replaced by 0 the error vanishes identically.
(E) RR31-n1: L~_g has coefficients x_I a_i, a_i smooth, which are O(c) and no better on {x_I < c}; the range
    gamma' < min(2 min Re F - 2, 2 l_I - 2) exceeds 1 for F = (2, 0), l_I > 3/2 (both admitted in sec:iv1-0).
"""
import sympy as sp

a, b = sp.symbols('a b', real=True)
al0, alI, k = sp.symbols('alpha0 alphaI kappa', real=True)
u = sp.Function('u')(a, b)
w2 = sp.exp(-2*al0*a - 2*alI*b)
xI = sp.exp(b/2)
X0 = lambda f: sp.diff(f, a)
XI = lambda f: sp.diff(f, b)
Y0 = lambda f: X0(f) - XI(f)
V = lambda f: Y0(f) - k*XI(f)
W = lambda f: w2*V(f)
divW = V(w2)


def Q(L):
    return sp.expand(L(W(u)) - W(L(u)) - divW*L(u))


L1 = lambda f: xI*Y0(Y0(f))
Q1 = Q(L1)
# coefficient of u_aa (only Y0^2 contains u_aa in the basis Y0^2, Y0 X_I, X_I^2); third-order terms must cancel
third = [Q1.coeff(sp.Derivative(u, (a, 3))), Q1.coeff(sp.Derivative(u, (a, 2), b))]
print('(D) third-order terms cancel:', all(sp.simplify(t) == 0 for t in third))
caa = sp.simplify(Q1.coeff(sp.Derivative(u, (a, 2))) / (xI*w2))
print('    u_aa coefficient of Q1 / (x_I w^2):', sp.factor(caa))
at0 = sp.simplify(caa.subs(alI, 0))
print('    at alpha_I = 0:', at0, '; zero only on the line alpha0 = (1 + kappa)/4:',
      sp.solve(at0, al0) == [(1 + k)/4])
print('    coercive coefficient of |w Y0 u|^2 in eq:iv-3-3: 4|alpha_I| -> 0 as alpha_I -> 0-')
print('    => absorption needs c * |%s| < 4|alpha_I| near alpha_I = 0' % at0)
Q0 = Q(lambda f: 0*f)
print('    control (no error term): Q1 identically 0:', sp.simplify(Q0) == 0)

# (E)
for F, lI in [(sp.Rational(3, 2), sp.Rational(7, 4)), (2, sp.Rational(7, 4)), (2, sp.Rational(5, 2))]:
    printed = min(2*F - 2, 2*lI - 2)
    print('(E) min Re F = %s, l_I = %s: printed range gamma\' < %s; x_I C^inf part is O(c^1): printed range too wide: %s'
          % (F, lI, printed, printed > 1))
