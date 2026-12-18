import sympy as sp, pickle
i, k, h, e, v = sp.symbols('iota kappa h e v')
P, Pv = pickle.load(open('P.pkl','rb'))
xi, mu = sp.symbols('xi mu')
Q = sp.expand(Pv.subs({i: xi/h, k: mu**2/h**2})*h**3)
poly = sp.Poly(Q, h)
for (deg,), c in sorted(poly.terms()):
    print(deg, sp.factor(c))
