import sympy as sp
u,v,x=sp.symbols('u v x')
W=sp.Function('W')(u,v,x); z=sp.Function('z')(u,v,x); b=sp.Function('b')(u,v,x); c=sp.Function('c')(u)
X=[u,v,x]
# g3 = -4 e^{2W} du dv + e^{2z} (dx - b du)^2
g=sp.zeros(3)
g[0,1]=g[1,0]=-2*sp.exp(2*W)
g[0,0]=sp.exp(2*z)*b**2; g[0,2]=g[2,0]=-sp.exp(2*z)*b; g[2,2]=sp.exp(2*z)
T=sp.Matrix([c, 1, c*b])  # components (u,v,x): T = d_v + c(d_u + b d_x)
def lie(Tv):
    L=sp.zeros(3)
    for i in range(3):
        for j in range(3):
            L[i,j]=sum(Tv[k]*sp.diff(g[i,j],X[k]) for k in range(3))+sum(g[k,j]*sp.diff(Tv[k],X[i]) for k in range(3))+sum(g[i,k]*sp.diff(Tv[k],X[j]) for k in range(3))
    return L
P=lie(T)
e4=sp.Matrix([0,1,0]); e3=sp.Matrix([1,0,b])
print(sp.simplify((e4.T*P*e4)[0]), sp.simplify((e3.T*P*e3)[0]))
# rotation-type field: K = k(u,v,x) d_x tangent to leaves, independent of v? general k(x) only
k=sp.Function('k')(x)
K=sp.Matrix([0,0,k])
PK=lie(K)
print(sp.simplify((e4.T*PK*e4)[0]), sp.simplify((e3.T*PK*e3)[0]), sp.simplify((e4.T*PK*sp.Matrix([0,0,1]))[0]))
