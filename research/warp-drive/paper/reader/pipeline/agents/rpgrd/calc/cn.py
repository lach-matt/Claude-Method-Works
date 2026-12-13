from mpmath import mp, mpf, sqrt, binomial, factorial
from itertools import product
mp.dps=40
g0=sqrt(5)+mpf(1)/4
def stir2(k,r):
    # Stirling numbers of the second kind
    if k==0 and r==0: return 1
    if k==0 or r==0: return 0
    return r*stir2(k-1,r)+stir2(k-1,r-1)
def F(k): return sum(factorial(r)*stir2(k,r) for r in range(0,k+1))
print('F', [int(F(k)) for k in range(7)])
def comps(n,m):
    if m==1:
        yield (n,); return
    for a in range(n+1):
        for rest in comps(n-a,m-1): yield (a,)+rest
def Sig(n,m,f):
    s=mpf(0)
    for k in comps(n,m):
        c=factorial(n)
        for ki in k: c/=factorial(ki)
        s+=c*f(k)
    return s
def model(Lam, LamR, lam):
    # Lam(k), LamR(k), lam(k) functions; lam(0)=1
    Lb=lambda k: max(Lam(k),Lam(k)**2)
    b1=lambda k: 1 if k==0 else 1+(2**(k+1)-2)*Lam(k)
    b2=lambda k: 1 if k==0 else 1+mpf(7)/3*(4**k-1)*Lb(k)
    bg=lambda k: g0 if k==0 else F(k)*g0**(k+1)*(Lam(k)+1)**k
    bH=lambda k: 1 if k==0 else (2*k+1)*bg(k)
    lamv=lambda k: 1 if k==0 else lam(k)
    lamh=lambda k: sqrt(5) if k==0 else lam(k)
    cg=lambda n: Sig(n,2,lambda k: bH(k[0])*b2(k[1]))-1+5*Sig(n,3,lambda k: bH(k[0])*LamR(k[1]))+16*Sig(n,4,lambda k: bg(k[0])*bg(k[1])*b1(k[2])*b1(k[3]))
    cQ=lambda n: Sig(n,4,lambda k: lamv(k[0])*lamv(k[2])*b2(k[3]))-1+5*Sig(n,5,lambda k: lamv(k[0])*lamv(k[2])*LamR(k[3]))+16*Sig(n,4,lambda k: lamh(k[0])*lamh(k[1])*b1(k[2])*b1(k[3]))
    c3=lambda n: Sig(n,6,lambda k: bg(k[0])*lamv(k[2])*lamv(k[4])*b2(k[5]))-g0+5*Sig(n,7,lambda k: bg(k[0])*lamv(k[2])*lamv(k[4])*LamR(k[5]))+16*Sig(n,6,lambda k: bg(k[0])*lamv(k[2])*(bg(k[3])+lamh(k[3]))*b1(k[4])*b1(k[5]))
    return cg,cQ,c3
def cn_merged(n,L):
    b1=lambda k: 1+(2**(k+1)-2)*L
    b2=lambda k: 1+mpf(7)/3*(4**k-1)*L**2
    bg=lambda k: g0 if k==0 else F(k)*g0**(k+1)*(L+1)**k
    bH=lambda k: 1 if k==0 else (2*k+1)*F(k)*g0**(k+1)*(L+1)**k
    s=b2(n)-1+sum(binomial(n,k)*bH(k)*b2(n-k) for k in range(1,n+1))+5*L*sum(binomial(n,k)*2**(n-k)*bH(k) for k in range(n+1))
    s+=16*Sig(n,4,lambda k: bg(k[0])*bg(k[1])*b1(k[2])*b1(k[3]))
    return s
one=lambda k: mpf(1)
cg,cQ,c3=model(one,one,one)
for n in range(7):
    print(n, mp.nstr(cn_merged(n,1),6), mp.nstr(cg(n),6), mp.nstr(cQ(n),6), mp.nstr(c3(n),6))
zero=lambda k: mpf(0)
for R in (1,2):
    cg0,cQ0,c30=model(zero, lambda k: mpf(R) if k==0 else mpf(0), zero)
    print('seed R=',R,[mp.nstr(cQ0(n),8) for n in range(7)], [(81+5*R)*2**n-1 for n in range(7)])
# lambda_k formula with Lambda_k=1
lamf=lambda k: sum(factorial(r)*stir2(k,r)*mpf(5)**((r+1)/mpf(2)) for r in range(1,k+1))
print('lam_k(Lam=1)', [mp.nstr(lamf(k),6) for k in range(1,7)])
cg2,cQ2,c32=model(one,one,lamf)
print('cQ with admissible lambda at Lam=1', [mp.nstr(cQ2(n),6) for n in range(7)])
print('c3 with admissible lambda at Lam=1', [mp.nstr(c32(n),6) for n in range(7)])
print(sqrt(114), sqrt(800), (1+7+49), 1+7, 1+7+49+343)
lamF=lambda k: mpf(F(k))
cg3,cQ3,c33=model(one,one,lamF)
print('cQ with lambda_k=F_k (Lam=1)', [mp.nstr(cQ3(n),6) for n in range(7)])
print('c3 with lambda_k=F_k (Lam=1)', [mp.nstr(c33(n),6) for n in range(7)])
import math
print('decades cQ6 vs c6 (lam=1, lam=F, lam=adm):', [float(mp.log10(cn_merged(6,1)/x)) for x in (cQ(6),cQ3(6),cQ2(6))])
