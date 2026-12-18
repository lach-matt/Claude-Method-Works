import sympy as sp
e=sp.symbols('e',positive=True)
exec(open('sym2.py').read().split('for D in')[0])
ok=True
for D in [3,4,5,6,7]:
    X,Q,E,Bm=build(D)
    G=sp.diag(*([-1]+[1]*(D-1)))
    x=lambda m,l: X[m,l]
    J=range(1,D); A=range(2,D)
    y=sum(x(a,a) for a in A)
    Qc=sp.expand(Q(E[0])/2); Qn=sp.expand(Q(E[1])/2)
    Qc_disp=(e*(2-e)*x(0,0)**2 - 2*e*x(0,0)*(x(1,1)+y) + sum(x(0,j)**2 for j in J) + e*(2-e)*sum(x(j,0)**2 for j in J)
             - 2*e*sum(x(0,j)*x(j,0) for j in J) + sum(x(j,k)**2 for j in J for k in J))
    Qn_disp=(-2*sum(x(0,j)*x(1,j) for j in J) + 2*e*x(0,0)*x(0,1) - 2*e*(2-e)*x(0,0)*x(1,0) + 2*e*x(1,0)*(x(1,1)+y)
             + 2*e*sum(x(1,a)*x(a,0) for a in A) - 2*e*sum(x(a,0)*x(a,1) for a in A))
    ok &= sp.expand(Qc-Qc_disp)==0 and sp.expand(Qn-Qn_disp)==0
    # beta formula and the polarised identity, for eta=c and eta=n
    eps=[-1]+[1]*(D-1)
    c=E[0]
    ip=lambda a,b:(a.T*G*b)[0,0]
    def bfun(z,w1,w2):  # B(1/2 l(z) w1, w2) by the printed formula, G(c)=-1
        return ip(z,c)*ip(w1,w2) - e*ip(z,w1)*ip(c,w2) - e*ip(c,w1)*ip(z,w2) + (1-e**2)*ip(z,c)*ip(w1,c)*ip(w2,c)
    # check printed b against B and ell
    def ell(z): return 2*(ip(c,z)*sp.eye(D) + c*(G*z).T - e*z*(G*c).T)
    w1=sp.Matrix(sp.symbols('p0:%d'%D)); w2=sp.Matrix(sp.symbols('q0:%d'%D)); z=sp.Matrix(sp.symbols('z0:%d'%D))
    ok &= sp.expand((w2.T*Bm*(ell(z)/2)*w1)[0,0] - bfun(z,w1,w2))==0
    xi=[X[m,:].T for m in range(D)]
    trx=sum(eps[n]*x(n,n) for n in range(D))
    def beta_def(w): return sum(bfun(E[n],xi[n],w) for n in range(D))
    def beta_disp(w): return -ip(xi[0],w) + e*trx*w[0] + e*sum(eps[n]*x(n,0)*w[n] for n in range(D)) - (1-e**2)*x(0,0)*w[0]
    ok &= sp.expand(beta_def(w1)-beta_disp(w1))==0
    for eta,QQ in [(E[0],Qc),(E[1],Qn)]:
        pol=2*sum(ip(eta,E[m])*beta_disp(xi[m]) for m in range(D)) - sum(eps[m]*bfun(eta,xi[m],xi[m]) for m in range(D))
        ok &= sp.expand(pol-QQ)==0
    ok &= sp.expand(bfun(E[0],w1,w1) - (-ip(w1,w1)-(1+2*e-e**2)*w1[0]**2))==0
    ok &= sp.expand(bfun(E[1],w1,w1) - 2*e*w1[0]*w1[1])==0
    print(D, ok)
