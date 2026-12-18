import sympy as sp, pickle
i, k, h, e, v = sp.symbols('iota kappa h e v')
P, Pv = pickle.load(open('P.pkl','rb'))
K, s = sp.symbols('K s')
for sign in [1,-1]:
    Q = sp.expand(Pv.subs(i, sign*K + s).subs(k, K**2))
    poly = sp.Poly(Q, K)
    print("sign", sign)
    for (deg,), c in sorted(poly.terms(), reverse=True)[:5]:
        print(deg, sp.factor(c))
