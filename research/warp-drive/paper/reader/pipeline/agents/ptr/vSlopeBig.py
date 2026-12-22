exec(open('base.py').read())
import math
e=A(E0)
HM=Fr(476,10**13)
def dev(xa,xb,ba,bb):
    R=A(Fr(1,20))
    etab=min(A(ETA0),5*A(xb),A(Fr(3,2))*A(xb)/A(ba)**2)
    hb=min(A(H0),e*etab)
    bA=A(ba);bB=A(bb)
    c0=(10+A(xb))/4+3*bB
    Rad=(10+3*A(xb))/4+bB+R
    dB=bB+abs(A(xb)-2)/4 if True else None
    dN=2*R*(R+2*bB)+R*c0+3*R*dB+3*R**2+e*Fxbar(Rad,xb,etab,hb)+hb*Febar(Rad,xb,etab,hb,E0)/A(xa)
    dD=2*R*(R+2*bB)+4*R*dB+4*bB*R+4*R**2+e*Fibar(Rad,xb,etab,hb)
    return (dN+(c0/(4*bA))*dD)/(4*bA*bA-dD)
xa,xb=Fr(1,2),Fr(1)
B=(A(Fr(3,2))*A(xb)*e/A(HM)).sqrt(); print('B',B.upper().str(8))
bs=[Fr(56),Fr(112),Fr(224),Fr(448),Fr(555)]
for ba,bb in zip(bs[:-1],bs[1:]):
    print(float(ba),float(bb),dev(xa,xb,ba,bb).upper().str(6))
print('one box',dev(Fr(1,2),Fr(1),Fr(56),Fr(555)).upper().str(6))
