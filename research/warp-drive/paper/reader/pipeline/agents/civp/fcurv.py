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
def nabla(Xv,Yv):
    return [sp.expand(sum(Xv[m]*D(Yv[a],X[m]) for m in range(n)) + sum(Gam[a][m][c]*Xv[m]*Yv[c] for m in range(n) for c in range(n))) for a in range(n)]
def br(Xv,Yv):
    return [sp.expand(sum(Xv[m]*D(Yv[a],X[m])-Yv[m]*D(Xv[a],X[m]) for m in range(n))) for a in range(n)]
def Riem(Xv,Yv,Zv):
    t1=nabla(Xv,nabla(Yv,Zv)); t2=nabla(Yv,nabla(Xv,Zv)); t3=nabla(br(Xv,Yv),Zv)
    return [t1[a]-t2[a]-t3[a] for a in range(n)]
def gg(Xv,Yv): return sp.expand(sum(g[a,c]*Xv[a]*Yv[c] for a in range(n) for c in range(n)))
E={'Lb':[1,0,b,0,0],'V':[0,1,0,0,0],'T':[0,0,1,0,0],'K1':[0,0,0,1,0],'K2':[0,0,0,0,1]}
chi=[D(k,v),D(A,v),D(B,v)]
Lb=lambda f: D(f,u)+b*D(f,th)
chib=[Lb(k)+D(b,th),Lb(A),Lb(B)]
eta=D(L,th); zeta=gam/(4*Om2)*D(b,v)
# Ric(T,T) pieces
P1=sp.simplify(gg(Riem(E['Lb'],E['T'],E['T']),E['V'])+gg(Riem(E['V'],E['T'],E['T']),E['Lb']))
P2=[sp.simplify(gg(Riem(E['K%d'%i],E['T'],E['T']),E['K%d'%i])*sp.exp(-2*[A,B][i-1])) for i in (1,2)]
# guesses
ka=[k,A,B]
g2=[ -(D(ka[i],th,2)+D(ka[i],th)**2-D(k,th)*D(ka[i],th)) + gam/(2*Om2)*(chi[0]*chib[i]+chib[0]*chi[i]) for i in (1,2)]
for i in (0,1):
    print('K%d piece check'%(i+1), sp.simplify(sp.expand(P2[i]-g2[i])))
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
# P1 guess: g(R(Lb,T)T,V)+g(R(V,T)T,Lb)
guessP1 = -gam*(2*D(chib[0],v)) # placeholder
print('P1 =', sp.factor(sp.expand(short(sp.expand(P1)))))
pickle.dump((P1,),open('p1.pkl','wb'))
