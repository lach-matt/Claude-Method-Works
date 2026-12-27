# steady_760_equations/shell.py: where the ripple equations of STEADY-760.md section 3 come from, as the helper wrote it
# (item 760). Run derive.py, first.py and shell.py in that order; derive.py writes a pickle beside itself.
# Lines are left as they were handed in, some longer than the record's 121.
import sympy as sp, pickle
ta,ch,th,ph,ep,c,M,k2,lt,a0,q,e=sp.symbols('tau chi theta phi epsilon c M k2 lt a0 q e',positive=True)
R,T,Lz=sp.symbols('R T Lz')
t,r=sp.symbols('t r')
S=sp.Function('S')
An,Bn,Cn,Dn,al,be=[sp.Function(n) for n in ('An','Bn','Cn','Dn','al','be')]
lam=lt*q
X=[t,r,ch,th,ph]
f=1-M/r**2+c/r**4
E=sp.exp(lam*t); Sx=S(ch)
g=sp.diag(-f+ep*f*An(r)*Sx*E,1/f+ep*Cn(r)*Sx*E/f,*(r**2*(1+ep*Dn(r)*Sx*E)*z for z in (1,sp.sin(ch)**2,sp.sin(ch)**2*sp.sin(th)**2)))
g[0,1]=g[1,0]=ep*Bn(r)*Sx*E
g0=g.subs(ep,0); g0i=g0.inv(); h=g.diff(ep)
gi=g0i-ep*g0i*h*g0i
Y=[ta,ch,th,ph]; Et=sp.exp(lt*ta)
xs=[ta/q+ep*T*Sx*Et,a0+ep*R*Sx*Et,ch+ep*Lz*sp.diff(Sx,ch)*Et,th,ph]
def S2(z):
    s2=-2*sp.cos(ch)/sp.sin(ch)*sp.diff(Sx,ch)-k2*Sx
    return z.subs(sp.diff(Sx,ch,3),sp.diff(s2,ch).subs(sp.diff(Sx,ch,2),s2)).subs(sp.diff(Sx,ch,2),s2)
def on(z):
    z0=z.subs(ep,0); z1=sp.diff(z,ep).subs(ep,0)
    d={t:ta/q,r:a0}
    corr=z1.subs(d).doit()+(sp.diff(z0,t).subs(d)*T*Sx*Et+sp.diff(z0,r).subs(d)*R*Sx*Et+sp.diff(z0,ch).subs(d)*Lz*sp.diff(Sx,ch)*Et)
    return z0.subs(d)+ep*corr
def lin(z):
    z=sp.expand(z); return z.coeff(ep,0)+ep*z.coeff(ep,1)
dX=[[sp.diff(x,y) for y in Y] for x in xs]
gon=sp.Matrix(5,5,lambda i,j:on(g[i,j]) if g[i,j]!=0 else 0)
hs=sp.zeros(4)
for a in range(4):
    for b in range(a,4):
        hs[a,b]=hs[b,a]=S2(lin(sum(gon[m,n]*dX[m][a]*dX[n][b] for m in range(5) for n in range(5) if gon[m,n]!=0)))
n1=[sp.Symbol('n1_%d'%i) for i in range(5)]
F0=f.subs(r,a0)
n=[ep*n1[0],1/sp.sqrt(F0)+ep*n1[1],ep*n1[2],ep*n1[3],ep*n1[4]]
eqs=[sp.expand(sum(n[m]*dX[m][a] for m in range(5))).coeff(ep,1) for a in range(4)]
sol=sp.solve(eqs,[n1[0],n1[2],n1[3],n1[4]],dict=True)[0]
gion=sp.Matrix(5,5,lambda i,j:on(gi[i,j]) if gi[i,j]!=0 else 0)
nn=sp.expand(sum(gion[i,j]*n[i]*n[j] for i in range(5) for j in range(5))).coeff(ep,1).subs(sol)
sol[n1[1]]=sp.solve(nn,n1[1])[0]
n=[sp.sympify(z).subs(sol) for z in n]
Gam={}
for a in range(5):
    for b in range(5):
        for cc in range(b,5):
            z=sum(gi[a,d]*(sp.diff(g[d,b],X[cc])+sp.diff(g[d,cc],X[b])-sp.diff(g[b,cc],X[d])) for d in range(5))/2
            if z==0: continue
            z0=sp.simplify(z.subs(ep,0)); z1=sp.diff(z,ep).subs(ep,0)
            Gam[a,b,cc]=Gam[a,cc,b]=on(z0+ep*z1)
K=sp.zeros(4)
for a in range(4):
    for b in range(a,4):
        z=0
        for m in range(5):
            s=sp.diff(xs[m],Y[a],Y[b])+sum(Gam[m,i,j]*dX[i][a]*dX[j][b] for i in range(5) for j in range(5) if (m,i,j) in Gam and dX[i][a]!=0 and dX[j][b]!=0)
            z-=n[m]*s
        K[a,b]=K[b,a]=S2(lin(z))
hi0=hs.subs(ep,0).inv(); hi=hi0-ep*hi0*hs.diff(ep).subs(ep,0)*hi0
Km=(hi*K).applyfunc(lin)
def amp(z): return sp.simplify(sp.expand(z).coeff(ep,1)/Et)
out={}
SS,SP=sp.symbols('SS SP')
def sep(z): return sp.expand(sp.simplify(z)).subs(sp.diff(Sx,ch),SP).subs(Sx,SS)
out['h_tt']=sep(amp(hs[0,0])); out['h_tc']=sep(amp(hs[0,1])); out['h_cc']=sep(amp(hs[1,1])); out['h_thth']=sep(amp(hs[2,2])/sp.sin(ch)**2)
out['K_tt']=sep(amp(Km[0,0])); out['K_tc']=sep(amp(Km[0,1])); out['K_cc']=sep(amp(Km[1,1])); out['K_thth']=sep(amp(Km[2,2]))
out['K0']=[sp.simplify(Km[i,i].subs(ep,0)) for i in range(3)]
A0=[ep*al(r)*Sx*E,ep*be(r)*Sx*E,0,0,0]
FF=sp.Matrix(5,5,lambda i,j: sp.diff(A0[j],X[i])-sp.diff(A0[i],X[j])); FF[0,1]+=e/r**3; FF[1,0]-=e/r**3
Fon=FF.applyfunc(lambda z:on(z) if z!=0 else 0)
Ftc=lin(sum(Fon[i,j]*dX[i][0]*dX[j][1] for i in range(5) for j in range(5)))
nup=[sum(gion[i,j]*n[j] for j in range(5)) for i in range(5)]
Fnt=lin(sum(Fon[i,j]*nup[i]*dX[j][0] for i in range(5) for j in range(5)))
out['F_tc']=sep(amp(Ftc))
Fnu=lin(Fnt*(1+ep*hs[0,0].diff(ep).subs(ep,0)/2))
out['F_nu']=sep(amp(Fnu)); out['F_nu0']=sp.simplify(Fnu.subs(ep,0))
pickle.dump(out,open('shell.pkl','wb'))
for k,v in out.items(): print(k,':',str(v)[:1500]); print()
