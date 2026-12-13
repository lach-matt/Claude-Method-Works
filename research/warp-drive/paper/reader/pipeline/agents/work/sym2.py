import sympy as sp
e=sp.symbols('e',positive=True)
def build(D):
    G=sp.diag(*([-1]+[1]*(D-1)))
    E=[sp.Matrix([1 if i==m else 0 for i in range(D)]) for m in range(D)]
    c=E[0]
    ip=lambda a,b:(a.T*G*b)[0,0]
    def ell(z): return 2*(ip(c,z)*sp.eye(D) + c*(G*z).T - e*z*(G*c).T)
    Bm = G - (1+e)/ip(c,c)*(G*c)*(G*c).T
    X=sp.Matrix(D,D,lambda m,l: sp.Symbol(f'x{m}{l}'))
    def Q(eta):
        tot=0
        for mu in range(D):
            for nu in range(D):
                T=ip(eta,E[mu])*ell(E[nu])+ip(eta,E[nu])*ell(E[mu])-G[mu,nu]*ell(eta)
                tot+=(X[mu,:]*Bm*T*X[nu,:].T)[0,0]
        return sp.expand(tot)
    return X,Q,E,Bm
for D in [3,4,5,6,7]:
    X,Q,E,Bm=build(D)
    m=D-2
    Qc=Q(E[0])/2; Qn=Q(E[1])/2
    u=[X[0,l]-X[1,l] for l in range(D)]
    A=list(range(2,D))
    S=sum(X[a,a] for a in A)
    sos=( (u[1]+e*u[0])**2 + sp.Rational(1,m)*(S-e*m*u[0])**2 + e*(2-D*e)*u[0]**2
         + sum((u[a]-e*X[a,0])**2+(X[a,1]-e*X[a,0])**2+e*(2-3*e)*X[a,0]**2 for a in A)
         + sum(X[a,b]**2 for a in A for b in A if a!=b) + sum((X[a,a]-S/m)**2 for a in A) )
    print(D, 'SOS check:', sp.simplify(sp.expand(Qc+Qn-sos))==0)
    if D==5:
        print('Qn/2 =', Qn)
        # also Q_c - Q_n (eta = c - n is also past null), just to see
