# exact check: 5D Einstein tensor of -dt^2+X(t,R)^2dR^2+r(t,R)^2 dOmega3
import sympy as sp
t,R,a1,a2,a3=sp.symbols('t R a1 a2 a3'); X=sp.Function('X')(t,R); r=sp.Function('r')(t,R)
g=sp.diag(-1,X**2,r**2,r**2*sp.sin(a1)**2,r**2*sp.sin(a1)**2*sp.sin(a2)**2); co=[t,R,a1,a2,a3]; gi=g.inv()
G=[[[sum(gi[a,d]*(sp.diff(g[d,b],co[c])+sp.diff(g[d,c],co[b])-sp.diff(g[b,c],co[d])) for d in range(5))/2 for c in range(5)] for b in range(5)] for a in range(5)]
def ric(b,c): return sum(sp.diff(G[a][b][c],co[a])-sp.diff(G[a][b][a],co[c])+sum(G[a][a][d]*G[d][b][c]-G[a][c][d]*G[d][b][a] for d in range(5)) for a in range(5))
Ri=sp.zeros(5,5)
for i in range(3):
    for j in range(i,3): Ri[i,j]=Ri[j,i]=sp.simplify(ric(i,j))
Rs=sp.simplify(-Ri[0,0]+Ri[1,1]/X**2+3*Ri[2,2]/r**2)
E=lambda i,j: sp.simplify(Ri[i,j]-g[i,j]*Rs/2)
U=sp.diff(r,t); W=sp.diff(r,R)/X; K=sp.diff(X,t)/X
print('tt',sp.simplify(E(0,0)-3*((1+U**2-W**2)/r**2+K*U/r-sp.diff(W,R)/(r*X))))
print('nn',sp.simplify(E(1,1)/X**2+3*sp.diff(U,t)/r+3*(1+U**2-W**2)/r**2))
print('tn',sp.simplify(E(0,1)/X+3/r*sp.diff(W,t)))
print('thth',sp.simplify(E(2,2)/r**2-(-(sp.diff(K,t)+K**2)-2*sp.diff(U,t)/r-2*K*U/r-(1+U**2-W**2)/r**2+2*sp.diff(W,R)/(r*X))))
