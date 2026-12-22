from polys import *
from fractions import Fraction as Fr
E = Fr(1, 102400)
F = F1 + h*F2 + h**2*F3
Fi = sp.diff(F, i); Fx = sp.diff(F, x)
Fw = sp.diff(F1, w) + e*F2 + h*sp.diff(F2, w) + 2*e*h*F3 + h**2*sp.diff(F3, w)
r = Fr(1, 20)
def dev(ba, bb, xa=Fr(1,2), xb=Fr(1)):
    wb = Fr(3)*xb/(2*ba*ba); hb = E*wb
    ab = (3*xb + 10)/4
    R = ab + bb + r
    sub = {i: R, x: xb, w: wb, h: hb, e: E}
    FX = maj(Fx, sub); FI = maj(Fi, sub); FW = maj(Fw, sub)
    dmax = bb + abs(xa - 2)/4
    c0 = (10 + xb)/4 + 3*bb
    dN = 2*r*(r + 2*bb) + 3*dmax*r + r*c0 + 3*r*r + E*FX + hb*FW/xa
    dD = 2*r*(r + 2*bb) + 4*dmax*r + 4*bb*r + 4*r*r + E*FI
    c0over4b = (10 + xb)/(16*ba) + Fr(3,4)
    return (dN + c0over4b*dD)/(4*ba*ba - dD)
for ba, bb in [(56,112),(112,224),(224,448),(448,555)]:
    print(ba, bb, float(dev(Fr(ba), Fr(bb))))
# variant: 10^-6 kept as h in F^w/x term (as in the b<=56 boxes) but h-bar elsewhere
