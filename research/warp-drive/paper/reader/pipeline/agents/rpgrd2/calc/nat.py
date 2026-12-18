from mpmath import mp, mpf, sqrt, binomial, factorial
mp.dps=40
g0=sqrt(5)+mpf(1)/4
def comps(n,m):
    if m==1:
        yield (n,); return
    for a in range(n+1):
        for rest in comps(n-a,m-1): yield (a,)+rest
def compositions(k):  # positive parts
    if k==0:
        yield (); return
    for a in range(1,k+1):
        for rest in compositions(k-a): yield (a,)+rest
def Sig(n,m,f):
    s=mpf(0)
    for k in comps(n,m):
        c=factorial(n)
        for ki in k: c/=factorial(ki)
        s+=c*f(k)
    return s
def model(Lam, LamR, sflat, nu=1):
    L=lambda a: (mpf(nu)**(mpf(a)/2))*Lam(a) if a>0 else mpf(0)
    LR=lambda a: (mpf(nu)**(mpf(a)/2))*LamR(a)
    g1=1+2*mpf(sflat)
    def lamn(k):
        if k==0: return mpf(1)
        s=mpf(0)
        for a in compositions(k):
            c=factorial(k)
            p=mpf(1)
            for ai in a: c/=factorial(ai); p*=L(ai)
            s+=c*p
        return s
    def bg(k):
        if k==0: return g0
        s=mpf(0)
        for a in compositions(k):
            c=factorial(k); p=g1**(len(a)+1)
            for ai in a: c/=factorial(ai); p*=(L(ai)+1)
            s+=c*p
        return s
    lamh=lambda k: sqrt(5) if k==0 else lamn(k)
    b1=lambda k: 1+2*sum(binomial(k,j)*L(j) for j in range(1,k+1))
    b2=lambda k: 1+sum(binomial(l-1,j-1)*L(j)*(7+10*sum(binomial(l-j,i)*L(i) for i in range(1,l-j+1))) for l in range(1,k+1) for j in range(1,l+1))
    c2=lambda n: Sig(n,4,lambda k: lamn(k[0])*lamn(k[2])*b2(k[3]))-1+5*Sig(n,5,lambda k: lamn(k[0])*lamn(k[2])*LR(k[3]))+16*Sig(n,4,lambda k: lamh(k[0])*lamh(k[1])*b1(k[2])*b1(k[3]))
    c3=lambda n: Sig(n,6,lambda k: bg(k[0])*lamn(k[2])*lamn(k[4])*b2(k[5]))-g0+5*Sig(n,7,lambda k: bg(k[0])*lamn(k[2])*lamn(k[4])*LR(k[5]))+16*Sig(n,6,lambda k: bg(k[0])*lamn(k[2])*(bg(k[3])+lamh(k[3]))*b1(k[4])*b1(k[5]))
    return c2,c3,lamn,bg,b1,b2
one=lambda a: mpf(1)
c2,c3,lamn,bg,b1,b2=model(one,one,mpf(1)/8)
print('lam_nat at 1', [mp.nstr(lamn(k),6) for k in range(7)])
print('c2nat at 1', [mp.nstr(c2(n),6) for n in range(7)])
print('c3nat at 1 (sflat=1/8)', [mp.nstr(c3(n),6) for n in range(7)])
print('b1',[mp.nstr(b1(k),6) for k in range(5)],'b2',[mp.nstr(b2(k),6) for k in range(5)])
big=lambda a: mpf(10)**(a+1)
c2b,c3b,*_=model(big,big,mpf(1)/8)
c2m,c3m,*_=model(big,big,mpf(1)/8,nu=mpf(10)**-5)
print('illustration c2nat_6', mp.nstr(c2b(6),6), ' c2nat_6(mu=1e-5)', mp.nstr(c2m(6),6))
# pr check
print('p3', 1+12*9+144*81)
