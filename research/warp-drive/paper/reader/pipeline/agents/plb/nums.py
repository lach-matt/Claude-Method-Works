from fractions import Fraction as F
import mpmath as mp
mp.mp.dps=200
print("2uA, 4u^2A^3 (u=8,A=15):", 2*8*15, 4*64*15**3)
print("2uA, 4u^2A^3 (u=9,A=19):", 2*9*19, 4*81*19**3)
print("6561*21600 =",6561*21600," 64*2222316 =",64*2222316)
print("(81/8)^2 =",F(81,8)**2)
print("5/171-7/240 =",F(5,171)-F(7,240))
c=F(1,1368)+F(1,960)+F(49,864000); print("c =",c, float(c), " 30031*544=",30031*544, " c<1/544:", c<F(1,544))
print("1/(2*13680)=",F(1,2*13680)," 1/(2*544)=",F(1,2*544))
print("6561/142228224 =", float(F(6561,142228224)), " 1/21600=",1/21600)
# exact d1,d2
def dd(l,z):
    z=mp.mpf(z); u=l+1
    w=mp.sqrt(u**2+z+z**2/4)-u
    d1=(mp.sqrt((2*u+1)**2+2*z+4*w)-(2*u+1))/2
    d2=(mp.sqrt((2*u-1)**2+2*z-4*w)-(2*u-1))/2
    return d1,d2,w
z=mp.mpf('4e-6')
d1,_,_=dd(8,z); _,d2,_=dd(7,z)
print("z=4e-6: d1(8)-d2(7) =", mp.nstr(d1-d2,12), " lower",mp.nstr(z/13680-z**2/21600,12)," upper",mp.nstr(z/13680+z**2/544,12))
g=lambda z: z/27360+z**2/1088
print("g(4e-6)=",mp.nstr(g(z),12))
# grid check of (b),(c), w bounds on (0,1/2]
bad=0
import random
zs=[mp.mpf(10)**(-k) for k in range(1,30)]+[mp.mpf(i)/4000 for i in range(1,2001)]
for zz in zs:
    for l in (7,8):
        u=l+1; d1,d2,w=dd(l,zz)
        if not (zz/(2*u)<=w<=zz*(1+zz/4)/(2*u)): bad+=1; print('w',l,zz)
    d1,_,_=dd(8,zz); _,d2,_=dd(7,zz)
    if not (7*zz/240-zz**2/960-49*zz**2/864000<=d2<=7*zz/240): bad+=1; print('d2',zz)
    if not (5*zz/171-zz**2/21600<d1<=5*zz/171+zz**2/1368): bad+=1; print('d1',zz)
    D=d1-d2
    if not (zz/13680-zz**2/21600<D<=zz/13680+zz**2/544): bad+=1; print('D',zz)
print("grid failures:",bad)
# margins at z = 1/2
zz=mp.mpf(1)/2; d1,_,_=dd(8,zz); _,d2,_=dd(7,zz)
print("z=1/2: D=",mp.nstr(d1-d2,10)," up=",mp.nstr(zz/13680+zz**2/544,10)," exactc*z^2+z/13680=",mp.nstr(zz/13680+mp.mpf(30031)/16416000*zz**2,10))
