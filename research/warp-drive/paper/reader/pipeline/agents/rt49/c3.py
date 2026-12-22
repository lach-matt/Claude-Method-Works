from sympy import *
from parse import D,S
import pickle,time
k,i,s,w,kk=symbols('kappa iota s w k')
pi={6:-64+0*k,5:-255998991+0*k,4:192*k-319994650002515,3:511997982*k-127994763015010999375,
2:-192*k**2+319992327003268*k+895982956005094002579,1:-255998991*k**2-3218988513000625*k-2047993994985531001634,
0:64*k**3+2322999247*k**2+5157998188999183*k+1536019389993366000000}
PP=sum(pi[j]*i**j for j in range(7))
t=time.time()
dis=discriminant(Poly(PP,i))   # sympy convention
dis=Poly(expand(dis.as_expr()),k)
print('disc time',time.time()-t, dis.degree())
Dp=Poly(sum(D[j]*k**j for j in range(10)),k)
q=div(dis,Dp)
print('quotient',q[0],'rem zero',q[1].is_zero)
pickle.dump((dis.as_expr(),),open('disc.pkl','wb'))
