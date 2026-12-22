exec(open('base.py').read())
import math
e=A(E0)
HM=Fr(476,10**13)
al0=[majfun(sp.expand(c.subs(eta,0)),(x,)) for c in alpha]
al1=[majfun(sp.expand(sp.diff(c,eta)),(x,)) for c in alpha]
def up(v,d=4):
    f=float(v.upper())
    if f==0: return 0
    p=math.floor(math.log10(abs(f)))-d+1
    return math.ceil(f/10**p)*10**p
def dn(v,d=4):
    f=float(v.lower()); p=math.floor(math.log10(abs(f)))-d+1
    return math.floor(f/10**p)*10**p
def Bmax(xb):  # b^2 <= 3y/2 = 3x/(2 varpi) <= 3 x e/(2 h_m)
    return (A(Fr(3,2))*A(xb)*e/A(HM)).sqrt()
def box(xa,xb,ba,bb):
    rho=Fr(1,20) if xb<=20 else Fr(1,5)
    R=A(rho)
    etab=min(A(ETA0),5*A(xb),A(Fr(3,2))*A(xb)/A(ba)**2)
    hb=min(A(H0),e*etab)
    B=A(bb)+R
    S=sum((al0[j](xb)+etab*al1[j](xb))*B**j for j in range(5))
    Rad=(10+3*A(xb))/4+B
    N=e*(S+hb*E2bar(Rad,xb,etab)+hb**2*E3bar(Rad,etab))
    D=2*R*(A(ba)-R)*(2*A(ba)-R)
    return rho,etab,hb,N,D
xs=[(Fr(0),Fr(2048,100000)),(Fr(2048,100000),Fr(1,2)),(Fr(1,2),Fr(5)),(Fr(5),Fr(20)),(Fr(20),Fr(45)),(Fr(45),Fr(70))]
import sys
FAC=Fr(sys.argv[1]) if len(sys.argv)>1 else Fr(2)
rows=[];worst=0
for xa,xb in xs:
    Bm=Bmax(xb); bmaxq=Fr(math.ceil(float(Bm.upper())),1)
    b=Fr(56)
    while b<bmaxq:
        bb=min(bmaxq,b*FAC)
        rho,etab,hb,N,D=box(xa,xb,b,bb)
        r=float((N/D).upper()); worst=max(worst,r)
        rows.append((float(xa),float(xb),float(b),float(bb),float(rho),up(etab,3),up(N),dn(D),r))
        b=bb
for r in rows: print(r)
print('rows',len(rows),'worst N/D',worst)
for xa,xb in xs: print(float(xb),Bmax(xb).upper().str(8))
