import numpy as np
"""thick throat: negative dust in layers + lines c + two streams of light; 5D, exact equations, comoving time.
units: length = r_h(E); M in E. state r,U,W,X,K,pp,pm  ; D=kappa rho X r^3 const"""
def static(a,th1,th2,N,stretch=True):
    """grid uniform in s; phi from -th1 (ours, side 1) to th2 (theirs). returns R, state"""
    # choose grid uniform in proper length
    f=np.linspace(-th1,th2,400001); dl=(a/2)*np.cos(f)**-1.5
    l=np.concatenate([[0],np.cumsum((dl[1:]+dl[:-1])/2*np.diff(f))])
    R=np.linspace(l[0],l[-1],N); ph=np.interp(R,l,f)
    for _ in range(3): pass
    return R-np.interp(0,ph,R),ph
class Thick:
    def __init__(s,a=1.,th1=np.radians(89),th2=np.radians(60),N=801):
        s.a=a; s.c=a**4; s.R=ph=np.linspace(-th1,th2,N); s.h=s.R[1]-s.R[0]; s.N=N   # label = angle at the start
        r=a*np.cos(ph)**-.5; z=np.zeros(N); s.D=z-3*a*a
        s.y=np.array([r,z,np.sin(ph),(a/2)*np.cos(ph)**-1.5,z,z,z]); s.t=0.; s.inp=lambda t:0.; s.inm=lambda t:0.   # p at the edges: pp enters at left (side1), pm enters at right
    def M(s,y=None):
        r,U,W=(s.y if y is None else y)[:3]; return r**2*(1-W**2+U**2)+s.c/r**2
    def adv(s,q,left):
        """dq/dR upwind-biased 4th/3rd order; info from left if left"""
        h=s.h; d=np.empty_like(q)
        if not left: return -s.adv(q[::-1],True)[::-1]
        d[3:-1]=(3*q[4:]+10*q[3:-1]-18*q[2:-2]+6*q[1:-3]-q[:-4])/(12*h)
        d[1]=(-3*q[0]-10*q[1]+18*q[2]-6*q[3]+q[4])/(12*h)
        d[2]=(q[0]-8*q[1]+8*q[3]-q[4])/(12*h)
        d[-1]=(25*q[-1]-48*q[-2]+36*q[-3]-16*q[-4]+3*q[-5])/(12*h)
        d[0]=0
        return d
    def rhs(s,t,y):
        r,U,W,X,K,pp,pm=y; c=s.c; v=1/(X*r**3); Lp,Lm=pp*v,pm*v; P=Lp+Lm; q=Lp-Lm; rd=s.D*v
        g=(1+U*U-W*W)/r**2; Ud=-(g*r)+c/r**5-r*P/3
        o=np.empty_like(y); o[0]=U; o[1]=Ud; o[2]=r*q/3; o[3]=K*X
        o[4]=-K*K-2*Ud/r+g-(2/3)*(rd+P)-5*c/r**6
        o[5]=-s.adv(pp/X,True)-K*pp; o[6]=s.adv(pm/X,False)-K*pm
        return o
    def bc(s,t,y): y[5,0]=s.inp(t); y[6,-1]=s.inm(t); return y
    def step(s,dt):
        f=s.rhs; t=s.t; y=s.y
        k1=f(t,y); y2=s.bc(t+dt/2,y+dt/2*k1); k2=f(t+dt/2,y2); y3=s.bc(t+dt/2,y+dt/2*k2); k3=f(t+dt/2,y3); y4=s.bc(t+dt,y+dt*k3); k4=f(t+dt,y4)
        s.y=s.bc(t+dt,y+dt/6*(k1+2*k2+2*k3+k4)); s.t=t+dt
    def run(s,T,cfl=.5,every=None,cb=None):
        nx=s.t if every else None
        while s.t<T-1e-12:
            dt=min(cfl*s.h*s.y[3].min(),T-s.t)
            if every and s.t>=nx-1e-12: cb(s); nx+=every
            s.step(dt)
            if not np.isfinite(s.y).all() or s.y[3].min()<=0.005: return False
        if cb: cb(s)
        return True
    def ham(s):
        r,U,W,X,K,pp,pm=s.y; v=1/(X*r**3)
        Wr=np.gradient(W,s.h,edge_order=2)
        d=np.empty_like(W); d[2:-2]=(W[:-4]-8*W[1:-3]+8*W[3:-1]-W[4:])/(12*s.h); d[:2]=Wr[:2]; d[-2:]=Wr[-2:]
        return 3*((1+U*U-W*W)/r**2+K*U/r-d/(r*X))-((s.D+pp+pm)*v+3*s.c/r**6)
