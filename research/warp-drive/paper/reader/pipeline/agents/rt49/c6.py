from sympy import *
import pickle,re
from parse import S,L
k,kk=symbols('kappa k')
Sp=pickle.load(open('S.pkl','rb'))
# parse table rows 482-530
rows={}
for ln in L[481:530]:
    c=[x.strip() for x in ln.strip().strip('|').split('|')]
    rows[int(c[0])]=c
bad=0
import mpmath
mpmath.mp.dps=40
for K in range(3,52):
    cub=Poly(expand(Sp.subs(kk,K)),k)
    co=[cub.coeff_monomial(k**j) for j in (3,2,1,0)]
    sig=''.join('+' if c>0 else '−' for c in co)
    disc=discriminant(cub)
    dsig='+' if disc>0 else '−'
    rr=real_roots(cub)
    pos=[r for r in rr if r>0]
    assert len(pos)==1,(K,rr)
    r=pos[0]
    rf=N(r,15)
    # l_k: largest l with l(l+2) < r
    import math
    lk=None
    l=int(math.isqrt(int(floor(r))+1))-1
    while (l+1)*(l+3)<r: l+=1
    while l*(l+2)>r: l-=1
    lk=l
    a=cub.eval(lk*(lk+2)); b=cub.eval((lk+1)*(lk+3))
    row=rows[K]
    exp=[str(K),sig,str(lk),'+' if a>0 else '−','+' if b>0 else '−',dsig]
    ok = row[:6]==exp
    # root to ten digits
    rs=mpmath.mpf(str(N(r,30)))
    printed=row[6]
    nd=len(printed.replace('.',''))
    ok2 = (mpmath.nstr(rs,10,strip_zeros=False)==printed) 
    # also truncation check
    if not ok or not ok2:
        bad+=1; print('MISMATCH',K,row,exp,mpmath.nstr(rs,14))
    if K in (3,4,51): print(K,exp,mpmath.nstr(rs,14),len(rr), [N(x,8) for x in rr])
print('bad',bad)
