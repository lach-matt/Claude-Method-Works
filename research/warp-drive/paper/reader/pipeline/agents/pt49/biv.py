import sympy as sp, pickle, flint, time
k, h = sp.symbols('kappa h')
f = pickle.load(open('D_biv_factors.pkl','rb'))
Dt = [a for a,m in f[1] if sp.Poly(a,k,h).degree(k)==9][0]
Pd = sp.Poly(Dt, k, h)
# clear denominators
den = sp.ilcm(*[sp.fraction(sp.Rational(c))[1] for c in Pd.coeffs()])
ctx = flint.fmpz_mpoly_ctx.get(('k','h'), 'lex')
terms = {}
for (a,b), c in Pd.terms():
    terms[(a,b)] = int(sp.Rational(c)*den)
F = ctx.from_dict(terms)
F = F.primitive()[1]
print('F degrees', F.degrees(), 'nterms', len(F.to_dict()))
pickle.dump(F.to_dict(), open('Dt_flint.pkl','wb'))
