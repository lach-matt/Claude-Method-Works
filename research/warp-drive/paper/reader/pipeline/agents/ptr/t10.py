exec(open('maj.py').read())
import math, numpy as np
fF=sp.lambdify((R,X,ETA,H),Fbar)
e0=float(E0)
def etaof(xv,bv): return 24*xv/(16*bv*bv+(2+xv)**2+16*xv)
def ratio(xv,bv,rho):
    a=(10+3*xv)/4; et=etaof(xv,bv); hv=e0*et
    d=math.sqrt(bv*bv+(xv-2)**2/16)
    Z=math.sqrt(a*a+bv*bv)
    return e0*fF(Z+rho,xv,et,hv)/(2*rho*(d-rho)*(2*bv-rho))
def blo(xv):
    return math.sqrt(max((24*xv/0.1024-4-20*xv-xv*xv)/16,(8*(3-2*0.1024)*0.2-(2+xv)**2)/16))
for rho in [0.02,0.05,0.1,0.2]:
    worst=0;arg=None
    for xv in np.concatenate([np.linspace(0.0001,0.03,30),np.linspace(0.03,70,400)]):
        b0=blo(xv)
        for bv in np.geomspace(max(b0,1e-9),2000,200):
            if 2*bv<=rho*1.01: continue
            r=ratio(xv,bv,rho)
            if r>worst: worst=r;arg=(xv,bv)
    print(rho,worst,arg)
