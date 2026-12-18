import sympy as sp, pickle, itertools
u,v,x,p1,p2=sp.symbols('u v x phi1 phi2')
g,gi,Ric=pickle.load(open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/cas/ric.pkl','rb'))
names=['R','P','Q','W','beta']
F={n:sp.Function(n)(u,v,x) for n in names}
b=F['beta']
# jet symbols
def key(d):
    return tuple(sorted([str(s) for s,k in d.variable_count for _ in range(k)]))
def tosym(e):
    reps={}
    for d in e.atoms(sp.Derivative):
        nm=str(d.expr.func)+'_'+''.join(key(d))
        reps[d]=sp.Symbol(nm)
    e=e.xreplace(reps)
    for n in names:
        e=e.xreplace({F[n]:sp.Symbol(n)})
    return e
pickle.dump(tosym,open('/dev/null','wb')) if False else None
comps={'uu':Ric[0,0],'uv':Ric[0,1],'ux':Ric[0,2],'vv':Ric[1,1],'vx':Ric[1,2],'xx':Ric[2,2],'11':Ric[3,3],'22':Ric[4,4]}
S={k:sp.expand(tosym(e)) for k,e in comps.items()}
B=sp.Symbol('beta')
S['UU']=sp.expand(S['uu']+2*B*S['ux']+B**2*S['xx'])
S['Ux']=sp.expand(S['ux']+B*S['xx'])
S['Uv']=sp.expand(S['uv']+B*S['vx'])
pickle.dump(S,open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/cas/S.pkl','wb'))
def deps(e):
    syms=sorted([s for s in e.free_symbols if '_' in str(s)],key=str)
    out=[]
    for s in syms:
        c=sp.simplify(sp.diff(e,s))
        if c!=0: out.append(str(s))
    return out
for k in ['UU','Ux','Uv','vv','vx','xx','11','22','uv']:
    print(k,deps(S[k]))
