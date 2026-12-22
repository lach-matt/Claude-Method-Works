import sympy as sp, pickle
u,v,x,p1,p2=sp.symbols('u v x phi1 phi2')
R=sp.Function('R')(u,v,x); P=sp.Function('P')(u,v,x); Q=sp.Function('Q')(u,v,x)
W=sp.Function('W')(u,v,x); b=sp.Function('beta')(u,v,x)
X=[u,v,x,p1,p2]
Gx=R**2*sp.exp(-2*(P+Q))/(4*(1-x**2))
g=sp.zeros(5,5)
g[0,1]=g[1,0]=-2*sp.exp(2*W)
# G_x (dx - b du)^2
g[2,2]=Gx; g[0,2]=g[2,0]=-Gx*b; g[0,0]=Gx*b**2
g[3,3]=R**2*(1+x)/2*sp.exp(2*P); g[4,4]=R**2*(1-x)/2*sp.exp(2*Q)
gi=sp.simplify(g.inv())
n=5
Gam=[[[0]*n for _ in range(n)] for _ in range(n)]
for a in range(n):
  for bb in range(n):
    for c in range(n):
      Gam[a][bb][c]=sp.simplify(sum(gi[a,d]*(sp.diff(g[d,bb],X[c])+sp.diff(g[d,c],X[bb])-sp.diff(g[bb,c],X[d])) for d in range(n))/2)
Ric=sp.zeros(n,n)
for bb in range(n):
  for c in range(bb,n):
    e=0
    for a in range(n):
      e+=sp.diff(Gam[a][bb][c],X[a])-sp.diff(Gam[a][bb][a],X[c])
      for d in range(n):
        e+=Gam[a][a][d]*Gam[d][bb][c]-Gam[a][c][d]*Gam[d][bb][a]
    Ric[bb,c]=Ric[c,bb]=sp.simplify(sp.expand(e))
pickle.dump((g,gi,Ric),open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/cas/ric.pkl','wb'))
names=['u','v','x','p1','p2']
for bb in range(n):
  for c in range(bb,n):
    if Ric[bb,c]!=0:
      print(names[bb],names[c], 'nonzero')
    else:
      print(names[bb],names[c],'ZERO')
