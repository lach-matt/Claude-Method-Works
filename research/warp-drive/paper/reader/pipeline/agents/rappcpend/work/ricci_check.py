# Independent check of (a) and (b) of lem:tl5-hf-residual: exact Ricci of the class metric with concrete fields.
import sympy as sp, random, sys
u,v,x,p1,p2=sp.symbols('u v x p1 p2',real=True)
X=[u,v,x,p1,p2]
# concrete smooth fields (polynomials in u,v,x), P,Q from m,n as in the appendix (axis conditions hold)
R=3+sp.Rational(1,5)*u-sp.Rational(1,7)*v+sp.Rational(1,9)*x*v+sp.Rational(1,11)*x**2
W=sp.Rational(1,10)*u*v+sp.Rational(1,13)*x-sp.Rational(1,17)*x**2*u
m=sp.Rational(1,6)*v+sp.Rational(1,8)*u*x+sp.Rational(1,12)*x**3
n=sp.Rational(1,5)*u-sp.Rational(1,9)*v*x+sp.Rational(1,7)*x**2
s=sp.Rational(1,4)+sp.Rational(1,6)*u*v+sp.Rational(1,10)*x
P=(2*(1+x)*m-(1-x)*n)/3
Q=(2*(1-x)*n-(1+x)*m)/3
S=P+Q
w=1-x**2
b=w*s
Om2=sp.exp(2*W)
G=sp.zeros(5,5)
Gx=R**2*sp.exp(-2*S)/(4*w)
# g = -4 e^{2W} du dv + Gx (dx - b du)^2 + (1/2)R^2(1+x)e^{2P}dp1^2 + (1/2)R^2(1-x)e^{2Q}dp2^2
G[0,1]=G[1,0]=-2*Om2
G[0,0]=Gx*b**2
G[0,2]=G[2,0]=-Gx*b
G[2,2]=Gx
G[3,3]=R**2*(1+x)*sp.exp(2*P)/2
G[4,4]=R**2*(1-x)*sp.exp(2*Q)/2
Gi=G.inv()
Gi=Gi.applyfunc(sp.simplify)
print('inverse done',flush=True)
def d(f,i): return sp.diff(f,X[i])
Gam=[[[0]*5 for _ in range(5)] for _ in range(5)]
for a in range(5):
  for b_ in range(5):
    for c in range(5):
      Gam[a][b_][c]=sum(Gi[a,e]*(d(G[e,b_],c)+d(G[e,c],b_)-d(G[b_,c],e)) for e in range(5))/2
print('christoffel done',flush=True)
Ric=sp.zeros(5,5)
for b_ in range(5):
  for c in range(b_,5):
    t=0
    for a in range(5):
      t+=d(Gam[a][b_][c],a)-d(Gam[a][b_][a],c)
      for e in range(5):
        t+=Gam[a][a][e]*Gam[e][b_][c]-Gam[a][c][e]*Gam[e][b_][a]
    Ric[b_,c]=Ric[c,b_]=t
print('ricci built',flush=True)
rho=R**4/sp.sqrt(72)
# frame
zeta=sp.log(R)-S-sp.log(4*w)/2
A=sp.log(R)+P+sp.log((1+x)/2)/2
B=sp.log(R)+Q+sp.log((1-x)/2)/2
l=sp.Matrix([0,1,0,0,0]); nh=sp.Matrix([1,0,b,0,0])/(2*Om2)
ex=sp.Matrix([0,0,sp.exp(-zeta),0,0]); e1=sp.Matrix([0,0,0,sp.exp(-A),0]); e2=sp.Matrix([0,0,0,0,sp.exp(-B)])
fr={'l':l,'n':nh,'x':ex,'1':e1,'2':e2}
fl=sp.lambdify([u,v,x],[Ric,G,rho,R,S,P,Q,W,s,w,b,Om2],'mpmath')
import mpmath as mp
mp.mp.dps=40
def comp(M,a,c): return (a.T*M*c)[0,0]
worst=0; worst_other=0
random.seed(7)
pts=[(mp.mpf(-3)+random.random(),mp.mpf(1)+random.random(),mp.mpf(2*random.random()-1)) for _ in range(5)]
for (uu,vv,xx) in pts:
  Ricn,Gn,rhon,Rn,Sn,Pn,Qn,Wn,sn,wn,bn,Om2n=fl(uu,vv,xx)
  Ricn=sp.Matrix(Ricn); 
  sub={u:uu,v:vv,x:xx}
  frn={k:sp.Matrix([sp.N(e.subs(sub),40) for e in vec]) for k,vec in fr.items()}
  f={}
  for k in ['ll','ln','nn','lx','nx','xx','11','22']:
    f[k]=rhon*comp(Ricn,frn[k[0]],frn[k[1]])
  others=[('l','1'),('l','2'),('n','1'),('n','2'),('x','1'),('x','2'),('1','2')]
  for a_,c_ in others:
    worst_other=max(worst_other,abs(rhon*comp(Ricn,frn[a_],frn[c_])))
  ft=dict(f); ft['lx']=f['lx']/mp.sqrt(wn); ft['nx']=f['nx']/mp.sqrt(wn)
  D1=mp.e**(2*Pn)*ft['11']-mp.e**(-2*Sn)*ft['xx']
  D2=mp.e**(2*Qn)*ft['22']-mp.e**(-2*Sn)*ft['xx']
  # RHS of eq:tl5-hf-residual in coordinates (u,v,x,p1,p2); symmetric product ab=(a⊗b+b⊗a)/2
  du=sp.Matrix([1,0,0,0,0]); dv=sp.Matrix([0,1,0,0,0]); dx=sp.Matrix([0,0,1,0,0])
  dp1=sp.Matrix([0,0,0,1,0]); dp2=sp.Matrix([0,0,0,0,1])
  def sym(a,c): return (a*c.T+c*a.T)/2
  K12=(1+xx)/2*dp1; K34=(1-xx)/2*dp2
  g0=sym(dx,dx)/(4*wn)+(1+xx)/2*sym(dp1,dp1)+(1-xx)/2*sym(dp2,dp2)
  rhs=(ft['ll']*sym(dv,dv)+4*Om2n*ft['ln']*sym(du,dv)+4*Om2n**2*ft['nn']*sym(du,du)
       +Rn*mp.e**(-Sn)*sym(ft['lx']*dv+2*Om2n*ft['nx']*du,dx-bn*du)
       +(Rn**2*mp.e**(-2*Sn)/4)*ft['xx']*(4*g0-2*sn*sym(du,dx)+wn*sn**2*sym(du,du))
       +2*Rn**2*(sym(K12,K12)*D1/(1+xx)+sym(K34,K34)*D2/(1-xx)))
  diff=(rhon*Ricn-rhs)
  err=max(abs(diff[i,j]) for i in range(5) for j in range(5))
  scale=max(abs(rhon*Ricn[i,j]) for i in range(5) for j in range(5))
  worst=max(worst,err/scale)
  print('pt',[float(t) for t in (uu,vv,xx)],'rel err',mp.nstr(err/scale,5),'fs',{k:mp.nstr(val,4) for k,val in ft.items()},flush=True)
print('worst rel err (b):',mp.nstr(worst,5),' worst other frame comps:',mp.nstr(worst_other,5))
# (a): Delta1 -> 0 at x=-1, Delta2 -> 0 at x=1
for xx0,sg in [(-1,1),(1,-1)]:
  for eps in [mp.mpf('1e-4'),mp.mpf('1e-6'),mp.mpf('1e-8')]:
    xx=xx0+sg*eps; uu=mp.mpf('-2.6'); vv=mp.mpf('1.3')
    Ricn,Gn,rhon,Rn,Sn,Pn,Qn,Wn,sn,wn,bn,Om2n=fl(uu,vv,xx); Ricn=sp.Matrix(Ricn)
    sub={u:uu,v:vv,x:xx}
    frn={k:sp.Matrix([sp.N(e.subs(sub),40) for e in vec]) for k,vec in fr.items()}
    f11=rhon*comp(Ricn,frn['1'],frn['1']); f22=rhon*comp(Ricn,frn['2'],frn['2']); fxx=rhon*comp(Ricn,frn['x'],frn['x'])
    D1=mp.e**(2*Pn)*f11-mp.e**(-2*Sn)*fxx; D2=mp.e**(2*Qn)*f22-mp.e**(-2*Sn)*fxx
    print('x=',mp.nstr(xx,12),'D1',mp.nstr(D1,6),'D1/(1+x)',mp.nstr(D1/(1+xx),8),'D2',mp.nstr(D2,6),'D2/(1-x)',mp.nstr(D2/(1-xx),8),flush=True)
