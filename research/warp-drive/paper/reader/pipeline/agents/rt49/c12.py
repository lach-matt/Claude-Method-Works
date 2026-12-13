from fractions import Fraction as F
from math import isqrt
best=None
for n in range(4,51):
    T=(n-3)*10**6+n*n-2*n   # need kappa > T
    # least l with l(l+2) > T
    l=isqrt(T+1)-1
    while l*(l+2)<=T: l+=1
    while (l-1)*(l+1)>T: l-=1
    kap=l*(l+2)
    hv=F(n-3,kap-n*n+2*n)
    assert hv<F(1,10**6)
    # exact equality check
    if (n-3)*10**6==kap-n*n+2*n: print('EQUAL',n,l)
    if best is None or hv>best[0]: best=(hv,n,l,kap)
print(best, float(best[0]))
print(F(32,32000493)>F(999984,10**12), float(F(32,32000493)))
print(1/F(1001992), float(1/F(1001992)), 1/F(1001992) > F(10**6-2*10**3,10**12))
l=1000; print(F(2*l+3,(l+4)*(l-2)*(l+5)*(l-1))<F(2,10**9), float(F(2*l+3,(l+4)*(l-2)*(l+5)*(l-1))))
print((999+4)*(999-2))
