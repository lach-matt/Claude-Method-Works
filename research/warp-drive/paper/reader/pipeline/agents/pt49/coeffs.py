import sympy as sp, pickle
i, k, h, e, v = sp.symbols('iota kappa h e v')
P, Pv = pickle.load(open('P.pkl','rb'))
Pe = sp.expand(Pv.subs(e, sp.Rational(1,102400)))
poly = sp.Poly(Pe, i)
coeffs = [sp.expand(c) for c in poly.all_coeffs()]  # degree 6 down to 0
pickle.dump(coeffs, open('coeffs.pkl','wb'))
for c in coeffs: print(c)
