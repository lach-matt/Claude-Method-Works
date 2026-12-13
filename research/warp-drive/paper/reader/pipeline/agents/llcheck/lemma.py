from mpmath import mp, mpf, cos, pi, factorial, diff, exp, chebyt, findroot, log
import sympy as sp
mp.dps=40
x=sp.symbols('x')
# T_n^(i)(1) formula and endpoint Lebesgue row sum on Lobatto nodes
for n in (3,5,8):
    T=sp.chebyshevt(n,x)
    nodes=[sp.cos(sp.pi*k/n) for k in range(n+1)]
    for i in range(1,n+1):
        val=sp.diff(T,x,i).subs(x,1)
        form=sp.prod([sp.Rational(n*n-j*j,2*j+1) for j in range(i)])
        # Lagrange basis derivative at 1
        s=0
        for k in range(n+1):
            lk=sp.prod([(x-nodes[j])/(nodes[k]-nodes[j]) for j in range(n+1) if j!=k])
            s+=abs(sp.N(sp.diff(lk,x,i).subs(x,1),30))
        assert sp.simplify(val-form)==0
        assert abs(s-val)<1e-15*max(1,val), (n,i,s,val)
print("T_n^(i)(1) formula and endpoint row sums OK")
# closed form vs direct minimisation for several (i,m)
def Tder1(n,i):
    r=mpf(1)
    for j in range(i): r*=mpf(n*n-j*j)/(2*j+1)
    return r
for m in (4,6,9,30):
    for i in range(1,m):
        a=2**i*Tder1(m-1,i); b=1/factorial(m-i)
        cf=(m*a/(m-i))**(1-mpf(i)/m)*(m*b/i)**(mpf(i)/m)
        k=(i*a/((m-i)*b))**(mpf(1)/m)
        dm=a*k**(-i)+b*k**(m-i)
        assert abs(cf-dm)<mpf(10)**-30*cf
        # check slightly off-optimum is larger
        assert a*(1.01*k)**(-i)+b*(1.01*k)**(m-i) > dm and a*(0.99*k)**(-i)+b*(0.99*k)**(m-i) > dm
print("closed form = minimum OK")
# C_(1,m) identity
for m in (5,17,1456):
    n=m-1
    lhs=log(m*mpf(2*n)**(1-mpf(1)/m)*mpf(m)**0)  # placeholder
    cf=log(2*m*n)*(mpf(m-1)/m)+ (log(m)-mp.loggamma(m))/m
    rhs=log(m)+(n*log(2*n)-mp.loggamma(n+1))/m
    assert abs(cf-rhs)<mpf(10)**-30
print("C_(1,m) forms agree")
# sanity: lemma inequality on f(v)=exp(-1/v) (v>0), v_s=0, with sup over (0, V]
import math
def fder(k,v): return diff(lambda t: exp(-1/t), v, k)
for (m,V) in ((6,mpf('0.6')),(6,mpf(2)),(8,mpf('0.4'))):
    grid=[V*j/400 for j in range(1,401)]
    E=max(abs(exp(-1/t)) for t in grid)
    Mm=max(abs(fder(m,t)) for t in grid)
    for i in range(1,m):
        a=2**i*Tder1(m-1,i); b=1/factorial(m-i)
        C=(m*a/(m-i))**(1-mpf(i)/m)*(m*b/i)**(mpf(i)/m)
        lhs=max(abs(fder(i,t)) for t in grid)
        rhs=C*E**(1-mpf(i)/m)*Mm**(mpf(i)/m)
        assert lhs<=rhs, (m,V,i,lhs,rhs)
    print("lemma holds on test", m, float(V), "worst ratio", max(float(max(abs(fder(i,t)) for t in grid)/((m*2**i*Tder1(m-1,i)/(m-i))**(1-i/m)*(m/(i*factorial(m-i)))**(i/m)*E**(1-mpf(i)/m)*Mm**(mpf(i)/m))) for i in range(1,m)))
