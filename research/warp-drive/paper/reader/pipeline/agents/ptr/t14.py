exec(open('maj.py').read())
import math
fF=sp.lambdify((R,X,ETA,H),Fbar)
e0=float(E0); eta0f=0.1024
def etaof(xv,bv): return 24*xv/(16*bv*bv+(2+xv)**2+16*xv)
def blo(xv):
    return math.sqrt(max((24*xv/eta0f-4-20*xv-xv*xv)/16,(8*(3-2*eta0f)*0.2-(2+xv)**2)/16))
def rho_of(xb): return 0.05 if xb<=20 else 0.2
def boxratio(xa,xb,ba,bb):
    rho=rho_of(xb)
    a=(10+3*xb)/4
    et=min(eta0f,etaof(xb,ba), 5*xb)   # y>=1/5 => eta<=5x
    num=e0*fF(a+bb+rho,xb,et,e0*et)
    da=math.sqrt(ba*ba+((xa-2)**2 if xb<2 else 0)/16)  # d>=b
    den=2*rho*(ba-rho)*(2*ba-rho)
    if ba<=rho: return 1e9
    return num/den
xs=[0,0.03,0.5,2,5,10,20,35,50,60,70]
total=0
for j in range(len(xs)-1):
    xa,xb=xs[j],xs[j+1]
    b=blo(max(xa,1e-12)) if xa>0 else 0.15
    b=max(b, blo(1e-6))
    rows=[]
    while b<56:
        bb=min(56,b*2)
        r=boxratio(xa,xb,b,bb)
        # refine if needed
        if r>=0.95:
            bb=min(56,b*1.4); r=boxratio(xa,xb,b,bb)
        rows.append((round(b,3),round(bb,3),round(r,3)))
        b=bb
    total+=len(rows)
    print((xa,xb),rows)
print('boxes',total)
