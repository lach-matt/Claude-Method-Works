import pickle, flint, time
ctx = flint.fmpz_mpoly_ctx.get(('k','h'), 'lex')
F = ctx.from_dict(pickle.load(open('Dt_flint.pkl','rb')))
k, h = ctx.gens()
flint.ctx.prec = 2000
def uni_h(G):
    # G in ctx with no k; return fmpz_poly in h
    d = G.to_dict()
    deg = max(b for (a,b) in d)
    co = [0]*(deg+1)
    for (a,b),c in d.items():
        assert a==0
        co[b] = int(c)
    return flint.fmpz_poly(co)
def roots_in(p, lo, hi, name):
    p = p.primitive()[1] if hasattr(p,'primitive') else p
    rs = []
    for fac, m in p.factor()[1]:
        if fac.degree()==0: continue
        for r, mm in fac.complex_roots():
            if r.imag.contains(0) or abs(r.imag) < flint.arb(10)**-200:
                re = r.real
                if re.upper() >= lo and re.lower() <= hi:
                    rs.append((re.str(15), fac.degree()))
    print(name, 'deg', p.degree(), 'real roots in interval:', rs)
lo, hi = flint.arb(5)*flint.arb(10)**-11, flint.arb(10)**-6
t=time.time()
lc = uni_h(F.coefficient(9) if False else ctx.from_dict({(0,b):c for (a,b),c in F.to_dict().items() if a==9}))
roots_in(lc, lo, hi, 'lc')
F0 = ctx.from_dict({(0,b):c for (a,b),c in F.to_dict().items() if a==0})
roots_in(uni_h(F0), lo, hi, 'F(0,h)')
F3 = F.subs({'k': 3}) if False else None
print('time', time.time()-t)
