exec(open('base.py').read())
import math
e=A(E0)
def blo(x_):
    xa=A(x_); y=max(A(Fr(1,5)),xa/A(ETA0)); return ((24*y-(2+xa)**2-16*xa)/16).sqrt()
# F1: iota_B'/kappa >= (q-A)/(q+B)
print('F1')
pieces=[Fr(98,100),Fr(2),Fr(5),Fr(10),Fr(20),Fr(35),Fr(4902,100)]
for xa,xb in zip(pieces[:-1],pieces[1:]):
    r=A(Fr(1,100))
    R=2+A(xb)+r
    q=A(Fr(26296875,10**6))*A(xa)-r*A(max(abs(xa-2),abs(xb-2)))-2*r*r
    Aa=r*(1+A(xb)+3*r)+e*Fxbar(R,xb,ETA0,H0)+A(H0)*Febar(R,xb,ETA0,H0,E0)/A(xa)
    Bb=r*(A(max(abs(xa-2),abs(xb-2)))+4*r)+e*Fibar(R,xb,ETA0,H0)
    lb=(q-Aa)/(q+Bb)
    print(float(xa),float(xb),'q>=',q.mid().str(5),'A<=',Aa.mid().str(5),'B<=',Bb.mid().str(5),'ratio>=',lb.lower().str(5))
print('F2')
# boxes in (x,b): x from 59/100 to 6494/100, b from blo to 50.2
xs=[Fr(59,100),Fr(2),Fr(5),Fr(10),Fr(20),Fr(35),Fr(50),Fr(6494,100)]
worst=None
for xa,xb in zip(xs[:-1],xs[1:]):
    rho=A(Fr(1,20)) if xb<=20 else A(Fr(1,5))
    b=blo(xa).lower(); b=A(Fr(math.floor(float(b)*1000),1000))
    while b< A(Fr(502,10)):
        bb=min(b*2,A(Fr(502,10)))
        R=(10+3*A(xb))/4+bb+rho
        d=b  # d>=b
        c0=(10+A(xb))/4+3*bb
        dN=2*rho*(rho+2*bb)+rho*c0+3*rho*(bb+abs(A(xb)-2)/4)+3*rho**2+e*Fxbar(R,xb,ETA0,H0)+A(H0)*Febar(R,xb,ETA0,H0,E0)/A(xa)
        dD=2*rho*(rho+2*bb)+4*rho*(bb+abs(A(xb)-2)/4)+4*bb*rho+4*rho**2+e*Fibar(R,xb,ETA0,H0)
        c0over=((10+A(xb))/4+3*bb)/(4*b)
        dev=(dN+c0over*dD)/(4*b*d-dD)
        print(float(xa),float(xb),b.mid().str(4),bb.mid().str(4),'dev<=',dev.upper().str(4))
        b=bb
