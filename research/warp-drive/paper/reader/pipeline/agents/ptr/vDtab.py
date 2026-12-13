exec(open('base.py').read())
import math
e=A(E0)
al0=[majfun(sp.expand(c.subs(eta,0)),(x,)) for c in alpha]
al1=[majfun(sp.expand(sp.diff(c,eta)),(x,)) for c in alpha]
def up(v,d=4):  # round up to d significant
    f=float(v.upper()); 
    if f==0: return 0
    p=math.floor(math.log10(abs(f)))-d+1
    return math.ceil(f/10**p)*10**p
def dn(v,d=4):
    f=float(v.lower()); p=math.floor(math.log10(abs(f)))-d+1
    return math.floor(f/10**p)*10**p
def row(xa,xb,ba,bb):
    rho=Fr(1,20) if xb<=20 else Fr(1,5)
    R=A(rho)
    etab=min(A(ETA0),5*A(xb),A(Fr(3,2))*A(xb)/A(ba)**2)
    B=A(bb)+R
    S=sum((al0[j](xb)+etab*al1[j](xb))*B**j for j in range(5))
    Rad=(10+3*A(xb))/4+B
    N=e*(S+A(H0)*E2bar(Rad,xb,ETA0)+A(H0)**2*E3bar(Rad,ETA0))
    D=2*R*(A(ba)-R)*(2*A(ba)-R)
    dev=None
    if xa>=Fr(1,2):
        bA=A(ba);bB=A(bb)
        c0=(10+A(xb))/4+3*bB
        Rr=Rad
        dN=2*R*(R+2*bB)+R*c0+3*R*(bB+abs(A(xb)-2)/4)+3*R**2+e*Fxbar(Rr,xb,ETA0,H0)+A(H0)*Febar(Rr,xb,ETA0,H0,E0)/A(xa)
        dD=2*R*(R+2*bB)+4*R*(bB+abs(A(xb)-2)/4)+4*bB*R+4*R**2+e*Fibar(Rr,xb,ETA0,H0)
        dev=(dN+(c0/(4*bA))*dD)/(4*bA*bA-dD)
    return rho,etab,N,D,dev
cuts={ (Fr(0),Fr(2048,100000)):[Fr(156,1000),Fr(6,10),Fr(25,10),Fr(10),Fr(40),Fr(56)],
       (Fr(2048,100000),Fr(1,2)):[Fr(156,1000),Fr(6,10),Fr(25,10),Fr(10),Fr(40),Fr(56)],
       (Fr(1,2),Fr(5)):[Fr(253,100),Fr(32,10),Fr(5),Fr(10),Fr(20),Fr(40),Fr(56)],
       (Fr(5),Fr(20)):[Fr(807,100),Fr(16),Fr(32),Fr(56)],
       (Fr(20),Fr(45)):[Fr(1557,100),Fr(31),Fr(56)],
       (Fr(45),Fr(70)):[Fr(2181,100),Fr(43),Fr(56)]}
n=0
for (xa,xb),bs in cuts.items():
    for ba,bb in zip(bs[:-1],bs[1:]):
        rho,etab,N,D,dev=row(xa,xb,ba,bb); n+=1
        ok=N<D
        print('%s|%s|%s|%s|%s|eta<=%s|N<=%s|D>=%s|%s|dev<=%s'%(float(xa),float(xb),float(ba),float(bb),float(rho),up(etab,3),up(N),dn(D),'ok' if ok else 'FAIL', up(dev) if dev is not None else '-'))
print(n)
# check b_lo values
def blo(xv):
    xv=A(xv); y=max(A(Fr(1,5)),xv/A(ETA0)); return ((24*y-(2+xv)**2-16*xv)/16).sqrt()
for xv in [Fr(2048,100000),Fr(1,2),Fr(5),Fr(20),Fr(45)]: print('b_lo',float(xv),blo(xv).lower().str(8))
