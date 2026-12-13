import sympy as sp, pickle, time
i, k, h = sp.symbols('iota kappa h')
coeffs = pickle.load(open('coeffs.pkl','rb'))
H = sp.Rational(1, 10**6)
cs = [sp.expand(c.subs(h, H)) for c in coeffs]
P = sum(c*i**(6-j) for j,c in enumerate(cs))
t=time.time()
D = sp.discriminant(sp.Poly(P, i))
D = sp.Poly(sp.expand(D.as_expr()), k)
print('time', time.time()-t, 'deg', D.degree())
pickle.dump(D, open('D_point.pkl','wb'))
