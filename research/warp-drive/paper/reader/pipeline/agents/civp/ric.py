import sympy as sp
u,v,th,p1,p2=sp.symbols('u v theta phi1 phi2')
X=[u,v,th,p1,p2]
L=sp.Function('L')(u,v,th)   # ln Omega
k=sp.Function('k')(u,v,th)   # half ln gamma
A=sp.Function('A')(u,v,th)
B=sp.Function('B')(u,v,th)
b=sp.Function('b')(u,v,th)
Om2=sp.exp(2*L); gam=sp.exp(2*k)
g=sp.zeros(5,5)
# -2 Om^2 (du dv + dv du) + gam (dth - b du)^2 + e^{2A} dp1^2 + e^{2B} dp2^2
g[0,1]=g[1,0]=-2*Om2
g[2,2]=gam
g[0,0]=gam*b**2
g[0,2]=g[2,0]=-gam*b
g[3,3]=sp.exp(2*A); g[4,4]=sp.exp(2*B)
gi=sp.simplify(g.inv())
n=5
Gam=[[[sp.simplify(sum(gi[a,d]*(sp.diff(g[d,bb],X[c])+sp.diff(g[d,c],X[bb])-sp.diff(g[bb,c],X[d])) for d in range(n))/2) for c in range(n)] for bb in range(n)] for a in range(n)]
def Ric(bb,d):
    r=0
    for m in range(n):
        r+=sp.diff(Gam[m][bb][d],X[m])-sp.diff(Gam[m][bb][m],X[d])
        for nu in range(n):
            r+=Gam[m][m][nu]*Gam[nu][bb][d]-Gam[m][d][nu]*Gam[nu][bb][m]
    return sp.simplify(sp.expand(r))
import pickle
names={'uu':(0,0),'uv':(0,1),'vv':(1,1),'ut':(0,2),'vt':(1,2),'tt':(2,2),'11':(3,3),'22':(4,4)}
R={}
for nm,(i,j) in names.items():
    R[nm]=Ric(i,j)
    print(nm, sp.count_ops(R[nm]))
pickle.dump((R,gi),open('ric.pkl','wb'))
