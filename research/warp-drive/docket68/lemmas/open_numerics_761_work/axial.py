# axial (vector-type) ripples: V_phi=g(theta) sin^2 chi, curl eigenvalue j=l+1; lines as an electric field E=e/r^3 A dx^dt
import sympy as sp
t,x,th,ch,ph=co=sp.symbols('t x theta chi phi'); j=sp.Symbol('j',positive=True); s=sp.Symbol('s'); c=sp.Symbol('c',positive=True)
r=sp.Function('r')(x); A=sp.Function('A')(x); rho=sp.Function('rho')(x); g=sp.Function('g')(th); St,Sx,a=[sp.Function(n)(x) for n in ('St','Sx','a')]; ex=sp.exp(s*t)
R5=range(5); s1,s2=sp.sin(th),sp.sin(ch); g0=sp.diag(-A**2,1,r**2,r**2*s1**2,r**2*s1**2*s2**2); gi=g0.inv()
h=sp.zeros(5,5); h[0,4]=h[4,0]=St*g*s2**2*ex; h[1,4]=h[4,1]=Sx*g*s2**2*ex
gpp=2*g/s1**2-j**2*g
def red(e):
    for _ in range(3):
        for n in (4,3,2): e=e.subs(sp.Derivative(g,(th,n)),sp.diff(gpp,th,n-2)).doit()
    return e
G=[[[sum(gi[a_,d]*(sp.diff(g0[d,b],co[e])+sp.diff(g0[d,e],co[b])-sp.diff(g0[b,e],co[d])) for d in R5)/2 for e in R5] for b in R5] for a_ in R5]
Dh=[[[sp.expand(sp.diff(h[p,b],co[e])-sum(G[d][p][e]*h[d,b]+G[d][b][e]*h[p,d] for d in R5)) for e in R5] for b in R5] for p in R5]
dG=[[[sp.expand(gi[p,p]*(Dh[p][b][e]+Dh[p][e][b]-Dh[b][e][p])/2) for e in R5] for b in R5] for p in R5]
def dRic(b,e):
    o=0
    for p in R5:
        o+=sp.diff(dG[p][b][e],co[p])+sum(G[p][p][d]*dG[d][b][e]-G[d][p][b]*dG[p][d][e]-G[d][p][e]*dG[p][b][d] for d in R5)
        o-=sp.diff(dG[p][b][p],co[e])+sum(G[p][e][d]*dG[d][b][p]-G[d][e][b]*dG[p][d][p]-G[d][e][p]*dG[p][b][d] for d in R5)
    return o
# Maxwell: F_xt = E ; energy density k(E^2)/... : kappa T = 6 (F_ac F_b^c - g F^2/4)*k ; choose so that rho=3c/r^6 : T_tt/A^2 = K E^2/(2A^2)... K E0^2/2=3c/r^6
K=2; E0=sp.sqrt(3*c)/r**3      # K E0^2/2 = 3c/r^6
F0=sp.zeros(5,5); F0[1,0]=E0*A; F0[0,1]=-E0*A
Av=a*g*s2**2*ex; F1=sp.zeros(5,5)
for k in (0,1,2,3): F1[k,4]=sp.diff(Av,co[k]); F1[4,k]=-F1[k,4]
hu=lambda p,q_: gi[p,p]*gi[q_,q_]*h[p,q_]
FF0=sum(F0[p,q_]**2*gi[p,p]*gi[q_,q_] for p in R5 for q_ in R5)
# R_ab = K(F_ac F_b^c - g F^2/6) + dust  (five dimensions: trace of T is -K F^2/4)
def src(p,q_):
    o=sum(gi[d,d]*(F0[p,d]*F1[q_,d]+F1[p,d]*F0[q_,d]) for d in R5)-sum(hu(d,e)*F0[p,d]*F0[q_,e] for d in R5 for e in R5)
    return K*(o-h[p,q_]*FF0/6)+h[p,q_]*rho/3
cl=lambda e: sp.simplify(sp.expand(red(sp.expand(e)).doit())/ex/s2**2)
e_t=cl(dRic(0,4)-src(0,4)+0)       # the dust's own turning does not grow: u_phi = 0
e_x=cl(dRic(1,4)-src(1,4)); e_th=cl(dRic(2,4)-src(2,4))
sq=A*r**3*s1**2*s2
def Fup(p,q_):  # sqrt(-g) F^{p q_}, linear
    o=gi[p,p]*gi[q_,q_]*F1[p,q_]
    o+=-sum(gi[p,p]*hu(q_,d)*F0[p,d]+hu(p,d)*gi[q_,q_]*F0[d,q_] for d in R5); return sq*o
m=cl(sum(sp.diff(Fup(p,4),co[p]) for p in range(4))/(sq*gi[4,4]))
# background check: R_tt etc hold for these K, E0 ?
print('th',e_th); print('x',e_x); print('t',e_t); print('M',m)
