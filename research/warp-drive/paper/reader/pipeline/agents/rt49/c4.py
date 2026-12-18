from sympy import *
from parse import D,S
import pickle,time
k,i,s,w,kk=symbols('kappa iota s w k')
pi={6:-64+0*k,5:-255998991+0*k,4:192*k-319994650002515,3:511997982*k-127994763015010999375,
2:-192*k**2+319992327003268*k+895982956005094002579,1:-255998991*k**2-3218988513000625*k-2047993994985531001634,
0:64*k**3+2322999247*k**2+5157998188999183*k+1536019389993366000000}
PP=sum(pi[j]*i**j for j in range(7))
Pw=Poly(expand(PP.subs(i,kk+w)),w)
phi={j:Pw.coeff_monomial(w**j) for j in range(7)}
print('phi6',phi[6],'phi5',expand(phi[5]))
A=phi[0]-phi[2]*s+phi[4]*s**2-phi[6]*s**3
B=phi[1]-phi[3]*s+phi[5]*s**2
t=time.time()
r=resultant(Poly(A,s),Poly(B,s))
r=expand(r.as_expr() if hasattr(r,'as_expr') else r)
print('time',time.time()-t)
Sp=sum(c*kk**a*k**b for (a,b),c in S.items())
print('diff', expand(r-4*Sp)==0)
q=Poly(r,kk,k)
print('degrees', Poly(r,kk).degree(), Poly(r,k).degree())
# check all nonzero coefficients are printed, and their count
terms=Poly(expand(r/4),kk,k).terms()
print(len(terms), all(((m[0],m[1]) in S) for m,c in terms))
pickle.dump(Sp,open('S.pkl','wb'))
# check P(k+iy) = A(y^2)+ i y B(y^2)
y=symbols('y',real=True)
chk=expand(PP.subs(i,kk+I*y)-(A.subs(s,y**2)+I*y*B.subs(s,y**2)))
print('A/B identity',chk==0)
