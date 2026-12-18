import sympy as sp, pickle
u,v,x=sp.symbols('u v x')
V=sp.Function('V')(u,v,x); rho=sp.Function('rho')(u,v,x); b=sp.Function('beta')(u,v,x)
X=[u,v,x]
h=sp.zeros(3,3)
h[0,1]=h[1,0]=-2*sp.exp(2*V)
h[2,2]=rho**2; h[0,2]=h[2,0]=-rho**2*b; h[0,0]=rho**2*b**2
hi=sp.simplify(h.inv())
n=3
Gam=[[[sp.simplify(sum(hi[a,d]*(sp.diff(h[d,bb],X[c])+sp.diff(h[d,c],X[bb])-sp.diff(h[bb,c],X[d])) for d in range(n))/2) for c in range(n)] for bb in range(n)] for a in range(n)]
names=['u','v','x']
for a in range(n):
  for bb in range(n):
    for c in range(bb,n):
      if Gam[a][bb][c]!=0: print('Gamma^%s_%s%s ='%(names[a],names[bb],names[c]), Gam[a][bb][c])
Ric=sp.zeros(n,n)
for bb in range(n):
  for c in range(bb,n):
    e=0
    for a in range(n):
      e+=sp.diff(Gam[a][bb][c],X[a])-sp.diff(Gam[a][bb][a],X[c])
      for d in range(n):
        e+=Gam[a][a][d]*Gam[d][bb][c]-Gam[a][c][d]*Gam[d][bb][a]
    Ric[bb,c]=Ric[c,bb]=sp.simplify(sp.expand(e))
Eu=sp.Matrix([1,0,b]); Ev=sp.Matrix([0,1,0]); Ex=sp.Matrix([0,0,1])
def RC(A,B): return sp.simplify((A.T*Ric*B)[0,0])
out={'vv':RC(Ev,Ev),'vx':RC(Ev,Ex),'xx':RC(Ex,Ex),'Uv':RC(Eu,Ev),'UU':RC(Eu,Eu),'Ux':RC(Eu,Ex)}
pickle.dump((h,hi,Gam,Ric,out),open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/cas/ric3.pkl','wb'))
for k,e in out.items(): print(k,':',e)
