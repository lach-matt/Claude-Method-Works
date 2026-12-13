from mpmath import mp, mpf, cos, pi, factorial, exp, log, polyval
import itertools
mp.dps=50
def Tder1(n,i):
    r=mpf(1)
    for j in range(i): r*=mpf(n*n-j*j)/(2*j+1)
    return r
# polynomial helpers (coefficient lists, low->high)
def pmul(a,b):
    r=[mpf(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def pder(a,k=1):
    for _ in range(k): a=[i*a[i] for i in range(1,len(a))] or [mpf(0)]
    return a
def pev(a,x): return sum(c*x**i for i,c in enumerate(a))
def cheb(n):
    T0=[mpf(1)]; T1=[mpf(0),mpf(1)]
    if n==0: return T0
    for _ in range(n-1):
        T2=[mpf(0)]+[2*c for c in T1]
        T2=[ (T2[i] if i<len(T2) else 0) - (T0[i] if i<len(T0) else 0) for i in range(max(len(T2),len(T0)))]
        T0,T1=T1,T2
    return T1
for n in (3,5,8,12):
    nodes=[cos(pi*k/n) for k in range(n+1)]
    T=cheb(n)
    for i in range(1,n+1):
        s=mpf(0)
        for k in range(n+1):
            lk=[mpf(1)]
            for j in range(n+1):
                if j!=k: lk=pmul(lk,[ -nodes[j]/(nodes[k]-nodes[j]), 1/(nodes[k]-nodes[j]) ])
            s+=abs(pev(pder(lk,i),1))
        v=pev(pder(T,i),1)
        assert abs(v-Tder1(n,i))<mpf(10)**-30*v and abs(s-v)<mpf(10)**-25*v, (n,i,s,v)
print("T_n^(i)(1) product formula and endpoint row sums on Lobatto nodes agree, n = 3,5,8,12")
for m in (4,6,9,30,1456):
    for i in ([1,2,3,4,26] if m==1456 else range(1,m)):
        a=2**i*Tder1(m-1,i); b=1/factorial(m-i)
        cf=(m*a/(m-i))**(1-mpf(i)/m)*(m*b/i)**(mpf(i)/m)
        k=(i*a/((m-i)*b))**(mpf(1)/m)
        dm=a*k**(-i)+b*k**(m-i)
        assert abs(cf-dm)<mpf(10)**-35*cf
        assert a*(1.001*k)**(-i)+b*(1.001*k)**(m-i) > dm and a*(0.999*k)**(-i)+b*(0.999*k)**(m-i) > dm
        if m==1456: print(" log10 C_(%d,1456) ="%i, log(cf,10))
print("closed form equals the minimum")
for m in (5,17,1456):
    n=m-1
    a=(2*m*n)**(mpf(m-1)/m)*(m/factorial(m-1))**(mpf(1)/m)
    b=m*((mpf(2*m-2))**(m-1)/factorial(m-1))**(mpf(1)/m)
    assert abs(a-b)<mpf(10)**-35*a
print("C_(1,m) two forms agree")
# lemma inequality on f(v)=exp(-1/v), v>0, using exact derivative formula P_k(1/v)e^{-1/v}
def fder(k,v):
    P=[mpf(1)]  # in x=1/v
    for _ in range(k):
        dP=pder(P); diffp=[(P[i] if i<len(P) else 0)-(dP[i] if i<len(dP) else 0) for i in range(len(P))]
        P=[mpf(0),mpf(0)]+diffp
    x=1/v; return pev(P,x)*exp(-x)
worst=0
for (m,V) in ((6,mpf('0.6')),(6,mpf(2)),(8,mpf('0.4')),(10,mpf(1))):
    grid=[V*j/600 for j in range(1,601)]
    E=max(exp(-1/t) for t in grid); Mm=max(abs(fder(m,t)) for t in grid)
    for i in range(1,m):
        a=2**i*Tder1(m-1,i); b=1/factorial(m-i)
        C=(m*a/(m-i))**(1-mpf(i)/m)*(m*b/i)**(mpf(i)/m)
        r=max(abs(fder(i,t)) for t in grid)/(C*E**(1-mpf(i)/m)*Mm**(mpf(i)/m))
        worst=max(worst,r); assert r<=1,(m,float(V),i,r)
print("lemma inequality holds on exp(-1/v) tests; worst ratio", float(worst))
