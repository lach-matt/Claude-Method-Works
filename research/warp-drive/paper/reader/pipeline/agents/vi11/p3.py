import sympy as sp
I, h, e, w = sp.symbols('iota h e w')
v = sp.Rational(1,2)
def P(l):
    K = l*(l+2)
    M = sp.Matrix([
      [h*(K - I**2 + 2*I) - 2*v*(I-2), 2*(I-2), 2*K],
      [2*e*(I+1), h*(K+3-I**2+2*I) + 2*e*v*(I+1) - 4*v*(I-2), -2*K*(h+v)],
      [-2*e, -2*(e*v+h), h*(K-1-I**2+2*I) - 2*v*(I-3)]])
    return sp.expand(M.det())
P3 = P(3)
a = sp.expand(P3.subs(I, 2))
b = sp.expand(P3.subs(I, 2 + 10*h))
print("P3(2) =", sp.factor(a))
print("P3(2+10h) =", sp.collect(b, h))
ev = sp.Rational(1,102400)
bb = sp.Poly(sp.expand(b.subs(e, ev)), h)
print("coeffs in h:", [sp.N(c, 6) for c in bb.all_coeffs()])
# check sign on (0,1e-6]: b/h is a polynomial; evaluate its max
q = sp.Poly(sp.cancel(bb.as_expr()/h), h)
print("b/h at 0:", sp.N(q.eval(0)), " at 1e-6:", sp.N(q.eval(sp.Rational(1,10**6))))
print("real roots of b/h:", [sp.N(r) for r in sp.Poly(q, h).real_roots()])
# also P1 check via f-expansion
