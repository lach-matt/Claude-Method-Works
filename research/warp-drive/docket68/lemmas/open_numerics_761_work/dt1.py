from dn5 import *; from scipy.interpolate import CubicSpline as CS; import time
from scipy.integrate import solve_ivp
def rn(M,c,r0,S):
    """r(v) on u=0 (S>0) or r(u) on v=0 in the hole's own times: r_v=f/2, r_u=-f/2"""
    f=lambda r:1-M/r**2+c/r**4
    up=solve_ivp(lambda t,r:f(r)/2,(0,S),[r0],rtol=1e-12,atol=1e-13,dense_output=True); dn=solve_ivp(lambda t,r:-f(r)/2,(0,S),[r0],rtol=1e-12,atol=1e-13,dense_output=True)
    ext=lambda sol,s0: (lambda s:np.log(f(np.where(s>=0,sol(np.clip(s,0,S))[0],r0-(s0*f(r0)/2)*(-s)))))
    return f,ext(up.sol,1),ext(dn.sol,-1),up.sol,dn.sol
z=lambda s:0*s
def hole(N,Sp=60.,Bv=z,Pv=z,r0=8.,M=1.,c=0.,ks=None,js=None):
    f,av,au,rv,ru=rn(M,c,r0,Sp+.01); u=np.linspace(0,Sp,N+1); v=np.linspace(0,Sp,N+1); g=(lambda s:Bv(s))
    ks=ks or max(1,N//600); return u[::ks],v[::ks],evolve(u,v,c,dict(a=au,B=z,P=z,G=z),dict(a=av,B=Bv,P=Pv,G=z),r0,-f(r0)/2,f(r0)/2,ks,ks),f
if __name__=='__main__':
    for N in (600,1200,2400):
        t=time.time(); u,v,o,f=hole(N,30.,ks=N//600); 
        # exact: r(u,v) with r*=(v-u)/2+const
        rs=lambda r:r+.5*np.log((r-1)/(r+1)); r=o[:,0]; U,V=np.meshgrid(u,v,indexing='ij'); err=np.abs(rs(r)-rs(8.)-(V-U)/2)
        print('Tangherlini',N,'largest error in r*:',np.nanmax(err[r>1.0001]),'%.1fs'%(time.time()-t))
    p=lambda s:1e-3*np.exp(-(s-6)**2/.5)
    for N in (3000,6000):
        t=time.time(); u,v,o,f=hole(N,60.,Bv=p); B=o[:,2,-1]*o[:,0,-1]**1.5; 
        k=(u>34)&(u<46); x=B[k]; dt=u[1]-u[0]
        # Prony with two terms
        A=np.array([x[2:-2],x[:-4]]).T[::1]; co=np.linalg.lstsq(np.array([x[2:-2],x[:-4]]).T,x[4:],rcond=None)[0]; zr=np.roots([1,-co[0],-co[1]]); w=np.log(zr.astype(complex))/(2*dt)
        print('squash on a stable hole',N,'ring',w,'(known: -0.3575 +- 1.5106i)','%.1fs'%(time.time()-t))
