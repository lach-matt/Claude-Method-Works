import sympy as sp, pickle
u,v,th,p1,p2=sp.symbols('u v theta phi1 phi2')
X=[u,v,th,p1,p2]
R,gi=pickle.load(open('ric.pkl','rb'))
L=sp.Function('L')(u,v,th); k=sp.Function('k')(u,v,th); A=sp.Function('A')(u,v,th); B=sp.Function('B')(u,v,th); b=sp.Function('b')(u,v,th)
D=sp.diff
Om2=sp.exp(2*L); gam=sp.exp(2*k)
g=sp.zeros(5,5)
g[0,1]=g[1,0]=-2*Om2; g[2,2]=gam; g[0,0]=gam*b**2; g[0,2]=g[2,0]=-gam*b
g[3,3]=sp.exp(2*A); g[4,4]=sp.exp(2*B)
n=5
Gam=[[[sp.simplify(sum(gi[a,d]*(D(g[d,bb],X[c])+D(g[d,c],X[bb])-D(g[bb,c],X[d])) for d in range(n))/2) for c in range(n)] for bb in range(n)] for a in range(n)]
# frame vectors as coordinate component arrays
E={'Lb':[1,0,b,0,0],'V':[0,1,0,0,0],'T':[0,0,1,0,0],'K1':[0,0,0,1,0],'K2':[0,0,0,0,1]}
def nabla(Xv,Yv):
    res=[]
    for a in range(n):
        r=sum(Xv[m]*D(Yv[a],X[m]) for m in range(n))
        r+=sum(Gam[a][m][c]*Xv[m]*Yv[c] for m in range(n) for c in range(n))
        res.append(sp.simplify(r))
    return res
# express coordinate vector w in frame: w = a Lb + c V + d T + e K1 + f K2 -> a=w_u, c=w_v, d=w_t - b w_u
def toframe(w):
    return {'Lb':sp.simplify(w[0]),'V':sp.simplify(w[1]),'T':sp.simplify(w[2]-b*w[0]),'K1':sp.simplify(w[3]),'K2':sp.simplify(w[4])}
names={L:'L',k:'k',A:'A',B:'B',b:'b'}
def short(e):
    rep={}
    for f,nn in names.items():
        for d in e.atoms(sp.Derivative):
            if d.expr==f:
                s=nn+'_'+''.join({u:'u',v:'v',th:'t'}[x] for x,c in d.variable_count for _ in range(c))
                rep[d]=sp.Symbol(s)
    e=e.xreplace(rep)
    e=e.xreplace({f:sp.Symbol(nn) for f,nn in names.items()})
    return e
for a in E:
  for c in E:
    fr=toframe(nabla(E[a],E[c]))
    s={kk:sp.factor(sp.expand(short(vv))) for kk,vv in fr.items() if vv!=0}
    if s: print('nabla_%s %s ='%(a,c), s)
