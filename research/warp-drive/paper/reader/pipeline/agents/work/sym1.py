import sympy as sp
D=5
e=sp.symbols('e',positive=True)
G=sp.diag(*([-1]+[1]*(D-1)))
def vec(*a): return sp.Matrix(a)
E=[sp.Matrix([1 if i==m else 0 for i in range(D)]) for m in range(D)]
c=E[0]
def ip(a,b): return (a.T*G*b)[0,0]
def ell(z):
    return 2*(ip(c,z)*sp.eye(D) + c*(G*z).T - e*z*(G*c).T)
Bm = G - (1+e)/ip(c,c)*(G*c)*(G*c).T
X=sp.Matrix(D,D,lambda m,l: sp.Symbol(f'x{m}{l}'))  # xi_{mu lambda}: row mu = derivative index
def Q(eta):
    tot=0
    for mu in range(D):
        for nu in range(D):
            T=ip(eta,E[mu])*ell(E[nu])+ip(eta,E[nu])*ell(E[mu])-G[mu,nu]*ell(eta)
            xm=X[mu,:].T; xn=X[nu,:].T
            tot+= (xm.T*Bm*T*xn)[0,0]
    return sp.expand(tot)
Qc=Q(c); Qn=Q(E[1])
print('Qc/2 =', sp.factor_terms(sp.expand(Qc/2)))
Qnull=sp.expand((Qc+Qn)/2)
print('Qnull/2 =', Qnull)
import pickle; pickle.dump((Qc,Qn),open('q.pkl','wb'))
