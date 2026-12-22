from fractions import Fraction as Fr
import math
def Lmin(K):  # least l>=1 with l(l+2) > K
    l=max(1,int(math.isqrt(int(K)))-2)
    while l*(l+2)<=K: l+=1
    return l
epsU=Fr(14619,10**14)
SB=sum(Fr(1,Lmin(Fr(n*10**4-20101,10**4)*10**6)) for n in range(3,52))
xn=lambda n: Fr(4*n-10,3)
SP=sum(Fr(1,Lmin((xn(n)-Fr(2668,10**4))*10**6)) for n in range(3,52))
# vector: iota_v=n crossing needs (l+1)^2 >= (n-3)*1e6+(n-1)^2 - margin; take l+1>=ceil(sqrt((n-3)*1e6)) ; i.e. l >= that-1
def Lv(n):
    m=math.isqrt((n-3)*10**6)
    if m*m<(n-3)*10**6: m+=1
    return m-1
SV=sum(Fr(1,Lv(n)) for n in range(4,52))
print('SB=',float(SB),'SP=',float(SP),'SV=',float(SV))
tot=2*epsU/Fr(98,100)*SB+5*epsU*SP+2*epsU/Fr(99,100)*SV
print('total measure bound',float(tot))
print([Lmin(Fr(n*10**4-20101,10**4)*10**6) for n in (3,4,51)],[Lmin((xn(n)-Fr(2668,10**4))*10**6) for n in (3,4,51)],[Lv(n) for n in (4,5,51)])
