import sympy as sp, pickle
u,v,th=sp.symbols('u v theta')
comp=pickle.load(open('comp.pkl','rb'))
L=sp.Function('L')(u,v,th); k=sp.Function('k')(u,v,th); A=sp.Function('A')(u,v,th); B=sp.Function('B')(u,v,th); b=sp.Function('b')(u,v,th)
# substitute short symbols
names={L:'L',k:'k',A:'A',B:'B',b:'b'}
def short(e):
    rep={}
    for f,n in names.items():
        for d in e.atoms(sp.Derivative):
            if d.expr==f:
                s=n+'_'+''.join({u:'u',v:'v',th:'t'}[x] for x,c in d.variable_count for _ in range(c))
                rep[d]=sp.Symbol(s)
    e=e.xreplace(rep)
    e=e.xreplace({f:sp.Symbol(n) for f,n in names.items()})
    return e
for nm in ['tt','11','22','Lv','Lt','vt','vv','LL']:
    e=comp[nm]
    if nm=='11': e=e*sp.exp(-2*A)
    if nm=='22': e=e*sp.exp(-2*B)
    e=sp.expand(sp.simplify(short(sp.expand(e))))
    print(nm,':', sp.collect(e, [sp.exp(-2*sp.Symbol('L')), sp.exp(2*sp.Symbol('k'))]))
    print()
