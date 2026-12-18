import sympy as sp, pickle
u,v,th=sp.symbols('u v theta')
comp=pickle.load(open('comp.pkl','rb'))
L=sp.Function('L')(u,v,th); k=sp.Function('k')(u,v,th); A=sp.Function('A')(u,v,th); B=sp.Function('B')(u,v,th); b=sp.Function('b')(u,v,th)
Lb=lambda f: sp.diff(f,u)+b*sp.diff(f,th)
D=sp.diff
chi=[D(k,v),D(A,v),D(B,v)]
chib=[Lb(k)+D(b,th),Lb(A),Lb(B)]
Om2=sp.exp(2*L)
ka=[k,A,B]
rb = (D(L,th)+D(A,th)+D(B,th))*chib[0] + (chib[1]+chib[2])*D(L,th) - D(Lb(L),th) - sum(D(ka[i],th)*chib[i]+D(chib[i],th) for i in (1,2))
rest=sp.expand(sp.simplify(comp['Lt']-rb))
print('Lt rest:', rest)
r = (D(L,th)+D(A,th)+D(B,th))*chi[0] + (chi[1]+chi[2])*D(L,th) - D(L,v,th) - sum(D(ka[i],th)*chi[i]+D(chi[i],v*0+th) for i in (1,2))
r = (D(L,th)+D(A,th)+D(B,th))*chi[0] + (chi[1]+chi[2])*D(L,th) - D(D(L,v),th) - sum(D(ka[i],th)*chi[i]+D(chi[i],th) for i in (1,2))
vt_guess = sp.exp(2*k)/(4*Om2)*(D(b,v,2)+D(3*k+A+B-2*L,v)*D(b,v)) + r
print('vt check', sp.simplify(sp.expand(comp['vt']-vt_guess)))
