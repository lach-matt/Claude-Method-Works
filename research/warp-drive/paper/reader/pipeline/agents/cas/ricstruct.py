import sympy as sp, pickle
u,v,x,p1,p2=sp.symbols('u v x phi1 phi2')
g,gi,Ric=pickle.load(open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/cas/ric.pkl','rb'))
names=['u','v','x','p1','p2']
def derivs(e):
    out=set()
    for d in e.atoms(sp.Derivative):
        f=d.expr.func.__name__
        vs=''.join(str(s) for s,k in d.variable_count for _ in range(k))
        out.add(f+'_'+vs)
    return sorted(out)
comps=[(0,0),(0,1),(0,2),(1,1),(1,2),(2,2),(3,3),(4,4)]
for (a,b) in comps:
    e=sp.expand(Ric[a,b])
    print(names[a],names[b],':',derivs(e))
