import numpy as np,ctypes as ct,os
lib=ct.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'libthick.so')); dp=ct.POINTER(ct.c_double)
p_=lambda a:a.ctypes.data_as(dp)
class T5:
    def __init__(s,a=1.,m1=.5,m2=1.5,N=401):
        s.a=a; s.c=a**4; th1,th2=np.arccos(m1/2/a**2),np.arccos(m2/2/a**2); s.R=ph=np.linspace(-th1,th2,N); s.h=ph[1]-ph[0]; s.N=N
        r=a*np.cos(ph)**-.5; z=np.zeros(N); s.D=z-3*a*a; s.y=np.array([r,z,np.sin(ph),(a/2)*np.cos(ph)**-1.5,z,z,z]); s.t=ct.c_double(0.); s.L=np.array([0,1.,0,0,1.,0]); s.ok=True
    def M(s): r,U,W=s.y[:3]; return r**2*(1-W**2+U**2)+s.c/r**2
    def to(s,T,cfl=.5,xmin=1e-3):
        s.y=np.ascontiguousarray(s.y); st=lib.run(s.N,ct.c_double(s.h),ct.c_double(s.c),p_(s.D),p_(s.y),ct.byref(s.t),ct.c_double(T),ct.c_double(cfl),p_(s.L),ct.c_double(xmin)); s.ok=st==0; return s.ok
    def ham(s):
        r,U,W,X,K,pp,pm=s.y; v=1/(X*r**3); d=(W[:-4]-8*W[1:-3]+8*W[3:-1]-W[4:])/(12*s.h); i=slice(2,-2)
        return (3*((1+U*U-W*W)/r**2+K*U/r)-(s.D+pp+pm)*v-3*s.c/r**6)[i]-3*d/(r*X)[i]
def go(T,E=1.,E2=0.,extra=20.,N=401,a=1.,m1=.5,m2=1.5,cfl=.5,n=20,pr=True):
    s=T5(a,m1,m2,N); s.L[:]=[E,T,0,E2,T,0]; out=[]
    for t in np.linspace(0,T+extra,n+1)[1:]:
        ok=s.to(t,cfl); r,U,W,X,K,pp,pm=s.y; M=s.M()
        out.append((s.t.value,r.min(),M[0],M[-1],X.min(),np.abs(U).max(),np.abs(s.ham()).max(),(1-M/r**2+s.c/r**4).min()))
        if not ok: break
    if pr:
        for l in out[::max(1,n//10)]+[out[-1]]: print(' '.join('%.5f'%x if abs(x)>1e-3 else '%.1e'%x for x in l))
    return s,np.array(out)
if __name__=='__main__':
    import time,sys
    for T in [float(q) for q in sys.argv[2:]]:
        t0=time.time(); print('T',T); s,o=go(T,N=int(sys.argv[1])); print('ok',s.ok,'sec %.1f'%(time.time()-t0))
