# Numerical/symbolic observation: first-order rate of the root of P_l that tends to 2 as h -> 0
import sympy as sp
i, h = sp.symbols('iota h')
v = sp.Rational(1,2); e = sp.Rational(1,102400)
for l in [1,2,3,4,5]:
    kap = l*(l+2)
    M = sp.Matrix([
      [h*(kap - i**2 + 2*i) - 2*v*(i-2), 2*(i-2), 2*kap],
      [2*e*(i+1), h*(kap+3-i**2+2*i) + 2*e*v*(i+1) - 4*v*(i-2), -2*kap*(h+v)],
      [-2*e, -2*(e*v+h), h*(kap-1-i**2+2*i) - 2*v*(i-3)]])
    P = sp.expand(M.det())
    c = sp.simplify(-sp.diff(P,h).subs({h:0,i:2})/sp.diff(P,i).subs({h:0,i:2}))
    print(l, c, float(c))
