exec(open('base.py').read())
import math
e=A(E0)
al0=[majfun(sp.expand(c.subs(eta,0)),(x,)) for c in alpha]
al1=[majfun(sp.expand(sp.diff(c,eta)),(x,)) for c in alpha]
def blo2(x_):  # lower bound of b^2 at x (Fraction), as arb
    xa=A(x_)
    y=max(A(Fr(1,5)),xa/A(ETA0))
    return (24*y-(2+xa)**2-16*xa)/16
def box(xa,xb,ba,bb):
    rho=Fr(1,20) if xb<=20 else Fr(1,5)
    R=A(rho)
    etab=min(A(ETA0),5*A(xb),A(Fr(3,2))*A(xb)/A(ba)**2)
    B=A(bb)+R
    num=sum((al0[j](xb)+etab*al1[j](xb))*B**j for j in range(len(alpha)))
    Rad=(10+3*A(xb))/4+B
    num=e*(num+A(H0)*E2bar(Rad,xb,ETA0)+A(H0)**2*E3bar(Rad,ETA0))
    den=2*R*(A(ba)-R)*(2*A(ba)-R)
    return num,den
def cover(xa,xb,bstart,bend,fac):
    rows=[];b=bstart
    while b<bend:
        bb=min(bend,b*fac)
        n,d=box(xa,xb,b,bb)
        rows.append((xa,xb,b,bb,n,d))
        b=bb
    return rows
xs=[Fr(0),Fr(2048,100000),Fr(1,2),Fr(5),Fr(20),Fr(45),Fr(70)]
allrows=[]
for xa,xb in zip(xs[:-1],xs[1:]):
    b0=blo2(xb) if xb<=Fr(2048,100000) else blo2(xa)
    if xa==0: b0=blo2(Fr(2048,100000))
    b0=b0.sqrt()
    # rational lower bound for b0
    bq=Fr(math.floor(float(b0.lower())*1000),1000)
    rows=cover(xa,xb,bq,Fr(56),Fr(4) if xb<=5 else Fr(2))
    for r in rows:
        ok=r[4]<r[5]
        print(float(r[0]),float(r[1]),float(r[2]),float(r[3]),r[4].mid().str(5),r[5].mid().str(5),'ok' if ok else 'FAIL')
    allrows+=rows
print(len(allrows))
