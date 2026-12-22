import sympy as sp, pickle, time
i, k, h, w, s, c, e = sp.symbols('iota kappa h w s c e')
P0, Pv = pickle.load(open('P.pkl','rb'))
P = Pv  # symbolic e
t = time.time()
Q = sp.Poly(sp.expand(P.subs(i, c + w)), w)
f = [Q.coeff_monomial(w**j) for j in range(7)]
A = f[0] - f[2]*s + f[4]*s**2 - f[6]*s**3
B = f[1] - f[3]*s + f[5]*s**2
R = sp.resultant(sp.Poly(A, s), sp.Poly(B, s))
R = sp.factor(R.as_expr() if hasattr(R,'as_expr') else R)
print(time.time()-t)
pickle.dump(R, open('Rc.pkl','wb'))
fl = sp.factor_list(R)
for a, m in fl[1]:
    pa = sp.Poly(a, c, k, h, e)
    print(m, pa.degree(c), pa.degree(k), pa.degree(h), pa.degree(e), len(pa.terms()))
