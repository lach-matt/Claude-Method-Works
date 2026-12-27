# polar disturbances of any still round throat -A(x)^2dt^2+dx^2+r(x)^2dOm3 with lines c and dust rho_d (A'=0 where there is dust); gauge without shear
import sympy as sp, pickle, itertools
t,x,th,ph,ps=co=sp.symbols('t x theta phi psi'); L=sp.Symbol('L'); s=sp.Symbol('s'); c=sp.Symbol('c',positive=True); q=sp.sqrt(c)
r=sp.Function('r')(x); A=sp.Function('A')(x); rho=sp.Function('rho')(x)
Y=sp.Function('Y')(th); ex=sp.exp(s*t); N,S,F,b=[sp.Function(n)(x) for n in ('N','S','F','b')]; P=-N-F
Yp=sp.diff(Y,th); Ypp=-2*sp.cot(th)*Yp-L*Y
def red(e):
    for _ in range(3):
        for n in (4,3,2): e=e.subs(sp.Derivative(Y,(th,n)),sp.diff(Ypp,th,n-2)).doit()
    return e
s1,s2=sp.sin(th),sp.sin(ph); g0=sp.diag(-A**2,1,r**2,r**2*s1**2,r**2*s1**2*s2**2); gi=g0.inv(); R5=range(5)
h=sp.zeros(5,5); h[0,0]=-2*A**2*N*Y*ex; h[0,1]=h[1,0]=S*Y*ex; h[1,1]=2*P*Y*ex
for k in (2,3,4): h[k,k]=2*F*Y*ex*g0[k,k]
G=[[[sum(gi[a,d]*(sp.diff(g0[d,b_],co[e])+sp.diff(g0[d,e],co[b_])-sp.diff(g0[b_,e],co[d])) for d in R5)/2 for e in R5] for b_ in R5] for a in R5]
Dh=[[[sp.expand(sp.diff(h[a,b_],co[e])-sum(G[d][a][e]*h[d,b_]+G[d][b_][e]*h[a,d] for d in R5)) for e in R5] for b_ in R5] for a in R5]
dG=[[[sp.expand(gi[a,a]*(Dh[a][b_][e]+Dh[a][e][b_]-Dh[b_][e][a])/2) for e in R5] for b_ in R5] for a in R5]
def dRic(b_,e):
    o=0
    for a in R5:
        o+=sp.diff(dG[a][b_][e],co[a])+sum(G[a][a][d]*dG[d][b_][e]-G[d][a][b_]*dG[a][d][e]-G[d][a][e]*dG[a][b_][d] for d in R5)
        o-=sp.diff(dG[a][b_][a],co[e])+sum(G[a][e][d]*dG[d][b_][a]-G[d][e][b_]*dG[a][d][a]-G[d][e][a]*dG[a][b_][d] for d in R5)
    return o
def Ric0(b_,e): return sum(sp.diff(G[a][b_][e],co[a])-sp.diff(G[a][b_][a],co[e])+sum(G[a][a][d]*G[d][b_][e]-G[a][e][d]*G[d][b_][a] for d in R5) for a in R5)
def form(e3):
    H={}
    for (i,j,k),v in e3.items():
        for p in itertools.permutations((0,1,2)): H[tuple((i,j,k)[a] for a in p)]=sp.LeviCivita(*p)*v
    return H
B=b*ex*s1**2*s2*Yp; H0=form({(2,3,4):q*s1**2*s2}); H1=form({(2,3,4):sp.diff(B,th),(0,3,4):sp.diff(B,t),(1,3,4):sp.diff(B,x)})
def HH(a,b_):
    o=0
    for (i,j,k),v in H0.items():
        if i==a and (b_,j,k) in H1:o+=v*H1[(b_,j,k)]*gi[j,j]*gi[k,k]
        if i==b_ and (a,j,k) in H1:o+=v*H1[(a,j,k)]*gi[j,j]*gi[k,k]
        if i==a:
            for d in R5:
                if (b_,d,k) in H0:o+=-2*v*H0[(b_,d,k)]*gi[j,j]*gi[d,d]*h[j,d]*gi[k,k]
    return o
HH0=lambda a,b_:sum(v*H0[(b_,j,k)]*gi[j,j]*gi[k,k] for (i,j,k),v in H0.items() if i==a and (b_,j,k) in H0)
H20=6*c/r**6; H21=sum(gi[a,a]*HH(a,a) for a in R5)-sum(gi[a,a]*gi[b_,b_]*h[a,b_]*HH0(a,b_) for a in R5 for b_ in R5)
# Einstein form: G_ab = 3(HH - g H2/6) + dust ; trace-reversed needs delta rho, so G_xx is built from the geometry
def cl(e): return sp.expand(sp.simplify(red(sp.expand(e)).doit()/ex))
psi=-A*N/s     # the dust's flow is a slope: u_i=d_i(psi Y)
eq={}
T3=lambda a,b_:3*(HH(a,b_)-(h[a,b_]*H20+g0[a,b_]*H21)/6)
Rtr0=3*H20*(1-sp.Rational(5,6))  # T of lines
# off-diagonal: R_ab - 3(HH_ab - (2/9)(h H20 + g H21)) - rho(u u + g/3)
def off(a,b_,dust): return dRic(a,b_)-3*(HH(a,b_)-sp.Rational(2,9)*(h[a,b_]*H20+g0[a,b_]*H21))-dust
eq['tth']=cl(off(0,2,rho*(-A)*psi*Yp*ex)); eq['xth']=cl(off(1,2,0)); eq['tx']=cl(off(0,1,rho*((-A)*sp.diff(psi,x)*Y*ex+h[0,1]/3)))
print('off-diagonal done',flush=True)
R0=[sp.simplify(Ric0(a,a)) for a in range(3)]; Rs0=gi[0,0]*R0[0]+R0[1]+3*gi[2,2]*R0[2]
dR=sum(gi[a,a]*dRic(a,a) for a in R5)-sum(gi[a,a]**2*h[a,a]*(R0[a] if a<3 else R0[2]*g0[a,a]/g0[2,2]) for a in R5)
eq['xx']=cl(dRic(1,1)-(h[1,1]*Rs0+dR)/2-T3(1,1))
sq=A*r**3*s1**2*s2; tr=sum(gi[a,a]*h[a,a] for a in R5)
def Hup(a):
    v=H1.get((a,3,4),0)*gi[a,a]*gi[3,3]*gi[4,4]*sq
    if a==2: v+=sq*H0[(2,3,4)]*gi[2,2]*gi[3,3]*gi[4,4]*(tr/2-h[2,2]*gi[2,2]-h[3,3]*gi[3,3]-h[4,4]*gi[4,4])
    return v
eq['M']=cl(sum(sp.diff(Hup(a),co[a]) for a in (0,1,2))/(sq*gi[3,3]*gi[4,4]*s1**2*s2))
u=sp.Symbol('u'); out={}
for k,v in eq.items(): e=v.subs(Yp,u*Y) ; out[k]=sp.simplify(sp.expand(e/Y)/(u if k in('tth','xth','M') else 1)); print(k,out[k])
pickle.dump({k:sp.srepr(v) for k,v in out.items()},open('edge.pkl','wb'))
