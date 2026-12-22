# Check of Step 3 of thm. iii-f3-3-1: the static scalar-type flow eq. iii-f3-3-1 solves D Ric = 0,
# eq. iii-f3-3-2, the formula for Phi through Q_X, Q_Y, and f (f Phi')' = V_S Phi on the flow.
import sympy as sp, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tangherlini import *

kap = sp.symbols('kappa', positive=True)      # kappa = k^2 = l(l+2)
Sf = sp.Function('S')(chi)
Xf, Yf = sp.Function('X')(r), sp.Function('Y')(r)
Ftt = -f*(2*Xf - Yf)/(3*r); Frr = (2*Yf - Xf)/(3*r*f); F = -(Xf + Yf)/(6*r)
h = sym2(5, {(0, 0): Ftt*Sf, (1, 1): Frr*Sf,
             (2, 2): 2*r**2*F*Sf, (3, 3): 2*r**2*F*Sf*sp.sin(chi)**2,
             (4, 4): 2*r**2*F*Sf*sp.sin(chi)**2*sp.sin(th)**2})
comps = [(0, 0), (0, 1), (1, 1), (1, 2), (2, 2), (3, 3), (0, 2)]
R = dRic(h, comps)
Xp = (m0*(m0 - 2*r**2)*Xf + (kap*r**2*(r**2 - m0) + 4*m0*r**2 - 3*r**4)*Yf)/(m0*r*(r**2 - m0))
Yp = m0*(Xf - Yf)/(r*(r**2 - m0))
Xs, Ys = sp.symbols('Xs Ys')
def onflow(expr):
    expr = expr.doit()
    # S'' from the zonal harmonic equation on S^3
    expr = expr.subs(sp.Derivative(Sf, (chi, 2)), -kap*Sf - 2*sp.cot(chi)*sp.diff(Sf, chi))
    Xpp = sp.diff(Xp, r).subs({sp.Derivative(Xf, r): Xp, sp.Derivative(Yf, r): Yp})
    Ypp = sp.diff(Yp, r).subs({sp.Derivative(Xf, r): Xp, sp.Derivative(Yf, r): Yp})
    expr = expr.subs({sp.Derivative(Xf, (r, 2)): Xpp, sp.Derivative(Yf, (r, 2)): Ypp})
    expr = expr.subs({sp.Derivative(Xf, r): Xp, sp.Derivative(Yf, r): Yp})
    return sp.simplify(expr)
for key in comps:
    v = onflow(R[key])
    print('D Ric component', key, 'on the flow:', v)
    assert v == 0
# the traceless angular part: compare (th,th) with sin^2 chi (chi,chi) -- both vanish already
print('eq. iii-f3-3-1: all components of D Ric vanish on the flow')

# negative control: perturb the X' equation and see that D Ric no longer vanishes
Xp_bad = Xp + Yf/r
v = R[(1, 1)].doit().subs(sp.Derivative(Sf, (chi, 2)), -kap*Sf - 2*sp.cot(chi)*sp.diff(Sf, chi))
v = v.subs({sp.Derivative(Xf, (r, 2)): sp.diff(Xp_bad, r).subs({sp.Derivative(Xf, r): Xp_bad, sp.Derivative(Yf, r): Yp}),
            sp.Derivative(Yf, (r, 2)): sp.diff(Yp, r).subs({sp.Derivative(Xf, r): Xp_bad, sp.Derivative(Yf, r): Yp})})
v = sp.simplify(v.subs({sp.Derivative(Xf, r): Xp_bad, sp.Derivative(Yf, r): Yp}))
assert v != 0
print('negative control: a perturbed flow fails, as it should')

# eq. iii-f3-3-2
fp = sp.diff(f, r)
Zt = (f*r**2/kap)*(Xp - Xf/r - (fp/f - 2/r)*Yf)
lhs = sp.simplify(3*Zt - r*(Xf + Yf))
rhs = (-m0*(kap*r**2 + 9*r**2 - 6*m0)*Xf + (3*(kap - 3)*r**4 - 2*(2*kap - 9)*m0*r**2 - 12*m0**2)*Yf)/(kap*m0*r)
assert sp.simplify(lhs - rhs) == 0
print('eq. iii-f3-3-2 confirmed')
# Phi through Q_X, Q_Y
p = kap - 3; vs = m0/r**2; H = p + 6*vs
QX = 48*vs**2 + (16*p - 24)*vs - 12*p
QY = 24*vs**2 - 4*(p + 12)*vs
Phi1 = (3*Zt - r*(Xf + Yf))/(sp.sqrt(r)*H)
Phi2 = (QY*Xf - QX*Yf)/(2*kap*sp.sqrt(r)*fp*H)
assert sp.simplify(Phi1 - Phi2) == 0
assert sp.simplify(r**4*(QY*Xf - QX*Yf)/4 - sp.numer(sp.together(rhs))*1/(1)) == 0 or \
       sp.simplify(r**4*(QY*Xf - QX*Yf)/4 - rhs*kap*m0*r) == 0
print('Phi = (Q_Y X - Q_X Y)/(2 k^2 r^(1/2) f\' H) confirmed')
# the master equation on the flow
Q = 1296*vs**3 + (624*p - 144)*vs**2 + 36*p*(p - 12)*vs + 16*p**3 + 60*p**2
VS = f*Q/(16*r**2*H**2)
Phi = Phi1
d1 = sp.diff(Phi, r).subs({sp.Derivative(Xf, r): Xp, sp.Derivative(Yf, r): Yp})
d2 = sp.diff(f*d1, r).subs({sp.Derivative(Xf, r): Xp, sp.Derivative(Yf, r): Yp})
assert sp.simplify(f*d2 - VS*Phi) == 0
print('f (f Phi\')\' = V_S Phi holds on the flow')
# V_S at infinity
lim = sp.limit(VS*r**2, r, sp.oo)
assert sp.simplify(lim - (kap + sp.Rational(3, 4))) == 0
print('r^2 V_S -> kappa + 3/4 at infinity confirmed; exponents l + 3/2 and -l - 1/2')
