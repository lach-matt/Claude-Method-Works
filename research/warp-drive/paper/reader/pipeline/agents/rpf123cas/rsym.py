import sympy as sp
r, x, lam, t = sp.symbols('r x lambda t')
S = sp.Function('S')(r); th = sp.Function('theta')(r)
phi = lam/2*r**sp.Rational(-3,2)*S**4
A = sp.diff(phi*sp.cos(th), r); B = sp.diff(phi*sp.sin(th), r)
H = (1+x)**2*A**2 - (1-x**2)*A*B + (1-x)**2*B**2
q = sp.simplify(sp.expand(H/S**6))
print('H/S^6 polynomial in S (no S in denominator):', sp.denom(sp.together(q)).has(S))
# order of contact: w = c t^6 + ..., R'' = -w R, R(0)=r0, R'(0)=1  =>  R - r0 - t = -(c r0/56) t^8 + O(t^9)
c, r0 = sp.symbols('c r0')
Rs = r0 + t + sum(sp.Symbol('a%d'%k)*t**k for k in range(2,10))
eq = sp.expand(sp.diff(Rs,t,2) + c*t**6*Rs)
sol = sp.solve([eq.coeff(t,k) for k in range(0,8)], [sp.Symbol('a%d'%k) for k in range(2,10)], dict=True)[0]
print({k: v for k, v in sol.items()})
