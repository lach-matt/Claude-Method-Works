import sympy as sp, pickle, numpy as np
i, k, h, e, v = sp.symbols('iota kappa h e v')
P, Pv = pickle.load(open('P.pkl','rb'))
K, s = sp.symbols('K s')
E = sp.Rational(1,102400)
Q = sp.Poly(sp.expand(Pv.subs(i, K + s).subs(k, K**2).subs(e, E)), K)
cs = {d[0]: sp.expand(c) for d, c in Q.terms()}
S = np.linspace(1.4, 4.3, 29001)
for d in [3,2,1,0]:
    f = sp.lambdify((s, h), cs[d], 'numpy')
    vals = [np.abs(f(S, hh)) for hh in [0.0, 1e-6, 5e-7]]
    print(d, 'max|c|', max(v.max() for v in vals), 'min|c|', min(v.min() for v in vals))
# small-l majorant of P - P|_{h=0}
coeffs = pickle.load(open('coeffs.pkl','rb'))
tot = 0
for j, c in enumerate(coeffs):
    deg = 6 - j
    ph = sp.Poly(sp.expand(c - c.subs(h, 0)), k, h)
    maj = sum(abs(co) * 48**a * sp.Rational(1,10**6)**b for (a,b), co in ph.terms())
    tot += maj * sp.Rational(113,10)**deg
print('small-l h-part majorant at kappa=48,y=11.3:', float(tot))
# min of |P0| on [3.7,11.3], kappa in {3,...,48}
y = np.linspace(3.7, 11.3, 20001)
P0 = lambda y, kap: (y-2)*((5*float(E)-2)*y**2 + (10-10*float(E))*y - 12 - 15*float(E) - 3*float(E)*kap)
print('min |P0|', min(np.abs(P0(y, kap)).min() for kap in [3,8,15,24,35,48]))
