import sympy as sp
D=3
t,x,y=sp.symbols('t x y'); Z=[t,x,y]
e=sp.Rational(1,7)
G=sp.diag(-1,1,1)
c=sp.Matrix([2+x**2/5, y/3, t*x/7])          # covector field, components c_mu
w=sp.Function('w')(t,x,y)
bb=w**2
om=sp.Matrix([sp.Function('o%d'%i)(t,x,y) for i in range(D)])
ip=lambda a,b:(a.T*G*b)[0,0]
def Lmat(z):  # matrix of l(z) acting on covector columns
    return 2*(ip(c,z)*sp.eye(D) + c*(G*z).T - e*z*(G*c).T)
Bm = G - (1+e)/ip(c,c)*(G*c)*(G*c).T
E=[sp.Matrix([1 if i==m else 0 for i in range(D)]) for m in range(D)]
L=[Lmat(E[l]) for l in range(D)]
d=lambda f,m: sp.diff(f,Z[m])
dom=[om.diff(Z[m]) for m in range(D)]          # nabla_mu omega (flat)
up=lambda m: sum((G[m,n]*dom[n] for n in range(D)), sp.zeros(D,1))  # nabla^mu omega
lnab=sum((L[l]*dom[l] for l in range(D)), sp.zeros(D,1))
Bf=lambda a,b:(a.T*Bm*b)[0,0]
box=-sum((G[m,n]*om.diff(Z[m]).diff(Z[n]) for m in range(D) for n in range(D)), sp.zeros(D,1))
LHS=Bf(box, bb*lnab)
Jv=[sum(G[m,n]*Bf(L[lam]*dom[m],dom[n]) for m in range(D) for n in range(D)) for lam in range(D)]
Zv=[-bb*Bf(up(m),lnab)+sp.Rational(1,2)*bb*Jv[m] for m in range(D)]
div=sum(d(Zv[m],m) for m in range(D))
def Qf(eta):  # Q_(G,eta,l)(nabla omega) = 2 <dz^mu,eta> B(nabla_mu om, l<nabla om>) - eta_lam J^lam
    etaup=[sum(G[m,n]*eta[n] for n in range(D)) for m in range(D)]
    return 2*sum(etaup[m]*Bf(dom[m],lnab) for m in range(D)) - sum(eta[l]*Jv[l] for l in range(D))
# also check Q via T definition
def QfT(eta):
    tot=0
    Leta=sum((eta[l]*L[l] for l in range(D)), sp.zeros(D,D))
    for m in range(D):
        for n in range(D):
            T=ip(eta,E[m])*L[n]+ip(eta,E[n])*L[m]-G[m,n]*Leta
            tot+=Bf(T*dom[n],dom[m])
    return tot
db=sp.Matrix([d(bb,m) for m in range(D)])
dBup=lambda m: sum((G[m,n]*Bm.diff(Z[n]) for n in range(D)), sp.zeros(D,D))
R=(sum((dom[m].T*dBup(m)*lnab)[0,0] for m in range(D))
   + sum(Bf(dom[m], sum((G[m,n]*L[lam].diff(Z[n]) for n in range(D)), sp.zeros(D,D))*dom[lam]) for m in range(D) for lam in range(D))
   - sp.Rational(1,2)*sum((dom[m].T*sum(((Bm*L[lam]).diff(Z[lam]) for lam in range(D)),sp.zeros(D,D))*up(m))[0,0] for m in range(D)))
RHS=div+sp.Rational(1,2)*Qf(db)+bb*R
print('Q formula vs T definition:', sp.simplify(sp.expand(Qf(db)-QfT(db)))==0)
diff=sp.simplify(sp.expand(LHS-RHS))
print('identity holds:', diff==0)
