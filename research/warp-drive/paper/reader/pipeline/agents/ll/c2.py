from mpmath import mp
mp.dps = 50
def Tder1(n,i):
    v = mp.mpf(1)
    for j in range(i): v *= mp.mpf(n*n-j*j)/(2*j+1)
    return v
# row sums at endpoint for Chebyshev-Lobatto nodes, small n, via exact differentiation of Lagrange basis
def rowsum(n,i):
    x=[mp.cos(k*mp.pi/n) for k in range(n+1)]
    tot=0
    for k in range(n+1):
        # l_k(s) = prod_{j!=k}(s-x_j)/(x_k-x_j); i-th derivative at 1 via mp.diff
        f=lambda s: mp.fprod([(s-x[j])/(x[k]-x[j]) for j in range(n+1) if j!=k])
        tot+=abs(mp.diff(f,1,i))
    return tot
for n in (5,8):
    for i in (1,2,3):
        print(n,i, mp.nstr(rowsum(n,i),15), mp.nstr(Tder1(n,i),15))
# closed form C_(i,m)
def Cim(i,m):
    a = 2**i*Tder1(m-1,i); b = 1/mp.factorial(m-i)
    return (m*a/(m-i))**(1-mp.mpf(i)/m)*(m*b/i)**(mp.mpf(i)/m)
def Cim_min(i,m):
    a = 2**i*Tder1(m-1,i); b = 1/mp.factorial(m-i)
    f=lambda k: a*k**(-i)+b*k**(m-i)
    k0=(i*a/((m-i)*b))**(mp.mpf(1)/m)
    return f(k0), min(f(k0*mp.mpf(1+d/1000.)) for d in range(-50,51))
for (i,m) in ((1,6),(3,6),(2,8),(1,1456),(4,1456)):
    print("C",i,m, mp.nstr(Cim(i,m),12), [mp.nstr(z,12) for z in Cim_min(i,m)])
# test lemma on f = exp(-1/x) (x>0), v_s=0, sup over v'<=v ; check ratio <= 1
import itertools
for (i,m) in ((1,6),(2,6),(3,6),(5,6),(1,8),(4,8)):
    C = Cim(i,m); worst=0
    grid=[mp.mpf(k)/200 for k in range(2,161)]
    Mm=0; si=0
    for x in grid:
        Mm=max(Mm,abs(mp.diff(lambda y: mp.e**(-1/y), x, m)))
        si=max(si,abs(mp.diff(lambda y: mp.e**(-1/y), x, i)))
        E=mp.e**(-1/x)
        worst=max(worst, si/(C*E**(1-mp.mpf(i)/m)*Mm**(mp.mpf(i)/m)))
    print("lemma test",i,m,"worst ratio",mp.nstr(worst,6))
