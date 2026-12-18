import sympy as sp, pickle
u,v,th=sp.symbols('u v theta')
comp=pickle.load(open('comp.pkl','rb'))
L=sp.Function('L')(u,v,th); k=sp.Function('k')(u,v,th); A=sp.Function('A')(u,v,th); B=sp.Function('B')(u,v,th); b=sp.Function('b')(u,v,th)
Lb=lambda f: sp.diff(f,u)+b*sp.diff(f,th)
D=sp.diff
chi=[D(k,v),D(A,v),D(B,v)]
chib=[Lb(k)+D(b,th),Lb(A),Lb(B)]
trchi=sum(chi); trchib=sum(chib)
Om2=sp.exp(2*L)
rest = comp['Lv'] - ( -2*D(Lb(L),v) - D(trchib,v) - sum(chi[i]*chib[i] for i in range(3)) )
rest=sp.expand(sp.simplify(rest))
print('Lv rest:', rest)
