import sympy as sp, pickle
u,v,x,p1,p2=sp.symbols('u v x phi1 phi2')
g,gi,Ric=pickle.load(open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/cas/ric.pkl','rb'))
F={n:sp.Function(n)(u,v,x) for n in ['R','P','Q','W','beta']}
b=F['beta']
names=['u','v','x','p1','p2']
comps={'uv':(0,1),'xx':(2,2),'11':(3,3),'22':(4,4),'vx':(1,2),'vv':(1,1),'uu':(0,0),'ux':(0,2)}
# frame components: E_u = d_u + beta d_x
def comp(a,c): return Ric[a,c]
Ruu_f = sp.expand(Ric[0,0]+2*b*Ric[0,2]+b**2*Ric[2,2])
Rux_f = sp.expand(Ric[0,2]+b*Ric[2,2])
Ruv_f = sp.expand(Ric[0,1]+b*Ric[1,2])
eqs={'Uv(frame)':Ruv_f,'xx':sp.expand(Ric[2,2]),'11':sp.expand(Ric[3,3]),'22':sp.expand(Ric[4,4]),'vx':sp.expand(Ric[1,2]),'vv':sp.expand(Ric[1,1]),'UU(frame)':Ruu_f,'Ux(frame)':Rux_f}
for k,e in eqs.items():
    print('==',k)
    for n,f in F.items():
        cuv=e.coeff(sp.Derivative(f,u,v)); cvx=e.coeff(sp.Derivative(f,v,x)); cvv=e.coeff(sp.Derivative(f,(v,2)))
        cuu=e.coeff(sp.Derivative(f,(u,2))); cux=e.coeff(sp.Derivative(f,u,x)); cxx=e.coeff(sp.Derivative(f,(x,2)))
        d=sp.simplify(cvx-b*cuv)
        print(n,' uv:',sp.simplify(cuv)!=0,' vx-b*uv==0:',d==0,' vv:',sp.simplify(cvv)!=0,' uu:',sp.simplify(cuu)!=0,' ux:',sp.simplify(cux)!=0)
