import sympy as sp, pickle
u,v,th=sp.symbols('u v theta')
R,gi=pickle.load(open('ric.pkl','rb'))
L=sp.Function('L')(u,v,th); k=sp.Function('k')(u,v,th); A=sp.Function('A')(u,v,th); B=sp.Function('B')(u,v,th); b=sp.Function('b')(u,v,th)
F=[L,k,A,B,b]
# frame components: Lbar = d_u + b d_th
Ruu,Ruv,Rvv,Rut,Rvt,Rtt=R['uu'],R['uv'],R['vv'],R['ut'],R['vt'],R['tt']
RLL=sp.simplify(Ruu+2*b*Rut+b**2*Rtt)
RLv=sp.simplify(Ruv+b*Rvt)
RLt=sp.simplify(Rut+b*Rtt)
comp={'LL':RLL,'Lv':RLv,'vv':Rvv,'Lt':RLt,'vt':Rvt,'tt':Rtt,'11':R['11'],'22':R['22']}
pickle.dump(comp,open('comp.pkl','wb'))
vars_=[u,v,th]
for nm,e in comp.items():
    s=set()
    for f in F:
        for d in e.atoms(sp.Derivative):
            if d.expr==f:
                s.add(str(d))
    print(nm, sorted(s, key=len))
