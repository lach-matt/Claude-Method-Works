# linear, scalar-type (polar) disturbances of the thick throat of dust and lines, 5D, comoving synchronous gauge
import sympy as sp, pickle
t,x,th,ph,ps=co=sp.symbols('t x theta phi psi'); l=sp.Symbol('L')  # L = l(l+2)
r=sp.Function('r')(x); c=sp.Symbol('c',positive=True); al=sp.Integer(3); q=sp.sqrt(c)
Y=sp.Function('Y')(th); F={k:sp.Function(k)(t,x) for k in ('H1','H2','HL','HT','b')}
Ypp=-2*sp.cot(th)*sp.diff(Y,th)-l*Y
def red(e):
    for _ in range(3):
        for n in (4,3,2):
            e=e.subs(sp.Derivative(Y,(th,n)),sp.diff(Ypp,th,n-2)).doit()
    return e
Yp=sp.diff(Y,th)
s1=sp.sin(th); s2=sp.sin(ph)
g0=sp.diag(-1,1,r**2,r**2*s1**2,r**2*s1**2*s2**2); gi=g0.inv()
h=sp.zeros(5,5); h[1,1]=F['H1']*Y; h[1,2]=h[2,1]=F['H2']*Yp
S22=Ypp+l/3*Y; S33=s1**2*(sp.cot(th)*Yp+l/3*Y)
h[2,2]=r**2*(2*F['HL']*Y+2*F['HT']*S22); h[3,3]=r**2*(2*F['HL']*Y*s1**2+2*F['HT']*S33); h[4,4]=h[3,3]*s2**2
R5=range(5)
G=[[[sum(gi[a,d]*(sp.diff(g0[d,b],co[e])+sp.diff(g0[d,e],co[b])-sp.diff(g0[b,e],co[d])) for d in R5)/2 for e in R5] for b in R5] for a in R5]
def D1(T): # cov deriv of 2-tensor: T_ab;c
    return [[[sp.expand(sp.diff(T[a,b],co[e])-sum(G[d][a][e]*T[d,b]+G[d][b][e]*T[a,d] for d in R5)) for e in R5] for b in R5] for a in R5]
Dh=D1(h)
dG=[[[sp.expand(gi[a,a]*(Dh[a][b][e]+Dh[a][e][b]-Dh[b][e][a])/2) for e in R5] for b in R5] for a in R5]
def dRic(b,e):
    out=0
    for a in R5:
        # nabla_a dG^a_be
        out+=sp.diff(dG[a][b][e],co[a])+sum(G[a][a][d]*dG[d][b][e]-G[d][a][b]*dG[a][d][e]-G[d][a][e]*dG[a][b][d] for d in R5)
        out-=sp.diff(dG[a][b][a],co[e])+sum(G[a][e][d]*dG[d][b][a]-G[d][e][b]*dG[a][d][a]-G[d][e][a]*dG[a][b][d] for d in R5)
    return out
# three-form: H_{th ph ps}=(q - L b Y) vol, H_{t ..}, H_{x ..}: B_jk=b eps_jk^l d_l Y ; only B_{ph ps}= b s1^2 s2 Y'
import itertools
def form(eps3):
    H={}
    for (i,j,k),v in eps3.items():
        for p in itertools.permutations((0,1,2)):
            sg=sp.LeviCivita(*p); idx=(i,j,k); H[tuple(idx[a] for a in p)]=sg*v
    return H
B=F['b']*s1**2*s2*Yp
H0=form({(2,3,4):q*s1**2*s2}); H1=form({(2,3,4):sp.diff(B,th),(0,3,4):sp.diff(B,t),(1,3,4):sp.diff(B,x)})
# H_acd H_b^cd linearised
def HH(a,b):
    o=0
    for (i,j,k),v in H0.items():
        if i==a and (b,j,k) in H1: o+=v*H1[(b,j,k)]*gi[j,j]*gi[k,k]
        if i==b and (a,j,k) in H1: o+=v*H1[(a,j,k)]*gi[j,j]*gi[k,k]
        if i==a:
            for d in R5: # variation of g^{jd}: -h^{jd}
                if (b,d,k) in H0: o+=-2*v*H0[(b,d,k)]*gi[j,j]*gi[d,d]*h[j,d]*gi[k,k]
    return o
def HH0(a,b): return sum(v*H0[(b,j,k)]*gi[j,j]*gi[k,k] for (i,j,k),v in H0.items() if i==a and (b,j,k) in H0)
H20=sum(gi[a,a]*HH0(a,a) for a in R5); H21=sum(gi[a,a]*HH(a,a) for a in R5)-sum(gi[a,a]*gi[b,b]*h[a,b]*HH0(a,b) for a in R5 for b in R5)
rho0=-6*c/r**6; tr=sum(gi[a,a]*h[a,a] for a in range(1,5)); rho1=-rho0*tr/2   # comoving dust, plus a frozen part
f=lambda e: e.subs(sp.Derivative(r,(x,2)),2*c/r**5).subs(sp.Derivative(r,x)**2,1-c/r**4)
def eq(a,b):
    src=al*(HH(a,b)-sp.Rational(2,9)*(h[a,b]*H20+g0[a,b]*H21))+(h[a,b]*rho0+g0[a,b]*rho1)/3+(rho1 if a==b==0 else 0)
    e=red(sp.expand(dRic(a,b)-src)).doit()
    return sp.expand(sp.trigsimp(sp.expand(e)))
E={}
for (a,b) in ((1,1),(1,2),(2,2),(3,3),(0,1),(0,2),(0,0)): E[(a,b)]=eq(a,b); print((a,b),'done',flush=True)
# three-form equation: d_a( sqrt(-g) H^{a ph ps} ) = 0
sq0=r**3*s1**2*s2
up1=lambda a: sum(1 for _ in ())  # placeholder
def Hup(a):  # sqrt(-g) H^{a 3 4} linear part
    v=H1.get((a,3,4),0)*gi[a,a]*gi[3,3]*gi[4,4]*sq0
    v0=0
    for d in R5:
        if (d,3,4) in H0:
            if d==a: v0+=H0[(d,3,4)]*gi[a,a]*gi[3,3]*gi[4,4]*(tr/2-h[a,a]*gi[a,a]-h[3,3]*gi[3,3]-h[4,4]*gi[4,4])
            else: v0+=-H0[(d,3,4)]*gi[a,a]*gi[d,d]*h[a,d]*gi[3,3]*gi[4,4]
    return v+v0*sq0
M=sp.expand(sp.simplify(red(sp.expand(sum(sp.diff(Hup(a),co[a]) for a in (0,1,2)))).doit()/(sq0/(r**4*s1**2*s1**2*s2**2))/(s1**2*s2)))
E['M']=M
pickle.dump({k:sp.srepr(v) for k,v in E.items()},open('polar.pkl','wb'))
for k,v in E.items(): print(k,v)
