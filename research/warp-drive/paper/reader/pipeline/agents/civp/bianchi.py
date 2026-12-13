import sympy as sp, pickle
u,v,th,p1,p2=sp.symbols('u v theta phi1 phi2')
X=[u,v,th,p1,p2]
comp=pickle.load(open('comp.pkl','rb'))
R,gi=pickle.load(open('ric.pkl','rb'))
L=sp.Function('L')(u,v,th); k=sp.Function('k')(u,v,th); A=sp.Function('A')(u,v,th); B=sp.Function('B')(u,v,th); b=sp.Function('b')(u,v,th)
Lb=lambda f: sp.diff(f,u)+b*sp.diff(f,th)
D=sp.diff
# check LL
chib=[Lb(k)+D(b,th),Lb(A),Lb(B)]
LLg=sum(-Lb(chib[i])-chib[i]**2+2*Lb(L)*chib[i] for i in range(3))
print('LL check', sp.simplify(sp.expand(comp['LL']-LLg)))
# metric
Om2=sp.exp(2*L); gam=sp.exp(2*k)
g=sp.zeros(5,5)
g[0,1]=g[1,0]=-2*Om2; g[2,2]=gam; g[0,0]=gam*b**2; g[0,2]=g[2,0]=-gam*b
g[3,3]=sp.exp(2*A); g[4,4]=sp.exp(2*B)
n=5
Gam=[[[sp.simplify(sum(gi[a,d]*(D(g[d,bb],X[c])+D(g[d,c],X[bb])-D(g[bb,c],X[d])) for d in range(n))/2) for c in range(n)] for bb in range(n)] for a in range(n)]
a_=sp.Function('a')(u,v,th); be=sp.Function('beta')(u,v,th); c_=sp.Function('c')(u,v,th)
E=sp.zeros(5,5)
E[1,1]=a_; E[1,2]=E[2,1]=be; E[0,0]=c_; E[0,1]=E[1,0]=-b*be
# div E_mu = g^{al be} nabla_al E_{be mu}
def nablaE(al,bb,mu):
    r=D(E[bb,mu],X[al])
    for rho in range(n):
        r-= Gam[rho][al][bb]*E[rho,mu] + Gam[rho][al][mu]*E[bb,rho]
    return r
div=[sp.simplify(sp.expand(sum(gi[al,bb]*nablaE(al,bb,mu) for al in range(n) for bb in range(n)))) for mu in range(3)]
trE=sp.simplify(sum(gi[al,bb]*E[al,bb] for al in range(n) for bb in range(n)))
print('trE', trE)
names=['u','v','th']
for mu in range(3):
    print('div_'+names[mu], sp.collect(sp.expand(div[mu]),[a_,be,c_,D(a_,u),D(a_,th),D(be,u),D(be,th),D(be,v),D(c_,v)]))
    print()
pickle.dump(div,open('div.pkl','wb'))
