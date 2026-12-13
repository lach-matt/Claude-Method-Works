from sympy import *
from parse import D
import mpmath
mpmath.mp.dps=60
k=symbols('kappa')
Dp=Poly(sum(D[j]*k**j for j in range(10)),k)
print('signs', ''.join('+' if D[j]>0 else '-' for j in range(9,-1,-1)))
for n in [18656,214373184,2354423533873,24600231683951]:
    a=Dp.eval(n); b=Dp.eval(n+1)
    print(n, mpmath.nstr(mpmath.mpf(a),5), mpmath.nstr(mpmath.mpf(b),5), a*b<0)
rts=Dp.intervals()  # real root isolation exact
print(len(rts))
for (lo,hi),m in rts:
    print(float(lo),float(hi),m)
rr=real_roots(Dp)
for r in rr:
    print(N(r,20))
print('sqfree', gcd(Dp, Dp.diff(k)).degree()==0, 'irreducible?', Dp.is_irreducible)
