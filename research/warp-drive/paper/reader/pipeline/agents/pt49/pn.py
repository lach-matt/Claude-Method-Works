import sympy as sp, pickle, flint
i, k, h = sp.symbols('iota kappa h')
coeffs = pickle.load(open('coeffs.pkl','rb'))
P = sum(c*i**(6-j) for j,c in enumerate(coeffs))
ctx = flint.fmpz_mpoly_ctx.get(('k','h'), 'lex')
flint.ctx.prec = 800
Pn = {}
H1 = flint.fmpq(1, 10**6); H0 = flint.fmpq(1, 2*10**10)
from count import at_h, posroots
for n in range(3, 52):
    q = sp.Poly(sp.expand(P.subs(i, n)), k, h)
    den = sp.ilcm(*[sp.fraction(sp.Rational(c))[1] for c in q.coeffs()])
    G = ctx.from_dict({m: int(sp.Rational(c)*den) for m, c in q.terms()})
    Pn[n] = G.to_dict()
    fac = [(f.degrees(), m) for f,m in G.factor()[1]]
    a = posroots(at_h(Pn[n], H1)); b = posroots(at_h(Pn[n], H0))
    print(n, fac, [x.str(10) for x in a], [x.str(10) for x in b])
pickle.dump(Pn, open('Pn.pkl','wb'))
