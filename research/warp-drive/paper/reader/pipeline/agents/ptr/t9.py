exec(open('maj.py').read())
import math
fF=sp.lambdify((R,X,ETA,H),Fbar)
def ratio(xv,bv,rho,etav=None):
    a=(10+3*xv)/4
    if etav is None: etav=float(eta0)
    Z=math.sqrt(a*a+bv*bv)
    num=float(E0)*fF(Z+rho,xv,etav,1e-6)
    den=2*rho*(bv-rho)*(2*bv-rho)
    return num/den
for xv in [0.0205,0.1,0.5,1,2,5,10,20,40,64.7,70]:
    # b lower bound
    bl2=max((24*xv/float(eta0)-4-20*xv-xv*xv)/16,(8*(3-2*float(eta0))*0.2-(2+xv)**2)/16)
    bl=math.sqrt(bl2)
    row=[]
    for rho in [0.01,0.05,0.1]:
        worst=0
        for bv in [bl,bl*1.5,bl*3,10,30,51]:
            if bv<=rho*2 or bv<bl: continue
            worst=max(worst,ratio(xv,bv,rho))
        row.append(round(worst,4))
    print(xv,'b_lo=%.3f'%bl,row)
