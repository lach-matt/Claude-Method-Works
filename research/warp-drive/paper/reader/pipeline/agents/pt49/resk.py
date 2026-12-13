import sympy as sp, pickle, flint, time
i, k, h, w, s = sp.symbols('iota kappa h w s')
coeffs = pickle.load(open('coeffs.pkl','rb'))
P = sum(c*i**(6-j) for j,c in enumerate(coeffs))
ctx = flint.fmpz_mpoly_ctx.get(('k','h'), 'lex')
out = {}
for kk in range(3, 52):
    Q = sp.Poly(sp.expand(P.subs(i, kk + w)), w)
    f = [Q.coeff_monomial(w**j) for j in range(7)]
    A = f[0] - f[2]*s + f[4]*s**2 - f[6]*s**3
    B = f[1] - f[3]*s + f[5]*s**2
    R = sp.resultant(sp.Poly(A, s), sp.Poly(B, s))
    R = sp.Poly(sp.expand(R.as_expr() if hasattr(R,'as_expr') else R), k, h)
    den = sp.ilcm(*[sp.fraction(sp.Rational(c))[1] for c in R.coeffs()])
    G = ctx.from_dict({m: int(sp.Rational(c)*den) for m, c in R.terms()})
    G = G.primitive()[1]
    out[kk] = G.to_dict()
    fac = G.factor()
    print(kk, G.degrees(), [(ff.degrees(), m) for ff, m in fac[1]], flush=True)
pickle.dump(out, open('Rk.pkl','wb'))
