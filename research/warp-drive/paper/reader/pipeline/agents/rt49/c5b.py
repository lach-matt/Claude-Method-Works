from sympy import *
from parse import D
k=symbols('kappa')
Dp=Poly(sum(D[j]*k**j for j in range(10)),k)
for n in [18656,214373184,2354423533873,24600231683951]:
    for m in (n,n+1):
        v=Dp.eval(m); sv=str(abs(v)); print(m, '-' if v<0 else '+', sv[0]+'.'+sv[1:9], 'e', len(sv)-1)
