import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
from scipy.integrate import solve_ivp
def low(deg,l,X=14.,n=6000,flip=1.):
    th=np.radians(deg); j=l+1; cth,sth=np.cos(th),np.sin(th); rb=cth**-.5; M=2*cth; f=lambda R:1-M/R**2+1/R**4
    ph=np.linspace(0,th,200001); g=.5*np.cos(ph)**-1.5; l_=np.concatenate([[0],np.cumsum((g[1:]+g[:-1])/2*np.diff(ph))]); xb=l_[-1]
    xs=(np.arange(-n,n+1))*X/n; h=X/n; u=np.abs(xs); R=np.interp(u,l_,np.cos(ph)**-.5)
    out=u>xb
    if out.any(): sol=solve_ivp(lambda t,r:f(r)/sth,(xb,X),[rb],rtol=1e-10,atol=1e-12,dense_output=True).sol; R[out]=sol(u[out])[0]      # dR/dx* = A W, A=sqrt f/sin
    v1=(j*j-.25)/R**2-6.75/R**6; v2=(j*j-.25)/R**2+13.25/R**6; v3=-flip*2*np.sqrt(3*(j*j-4))/R**4
    o=R[out]; F=f(o); v1[out]=(j*j*F/o**2+(-o**8-26*M*o**6+38*o**4+27*M*M*o**4-66*M*o**2+39)/(4*o**10))/sth**2; v2[out]=(j*j*F/o**2+(-o**8+6*M*o**6+38*o**4-5*M*M*o**4-34*M*o**2+39)/(4*o**10))/sth**2; v3[out]=-flip*2*np.sqrt(3*(j*j-4))*F/o**4/sth**2
    m=len(xs)-2; K=sp.diags([-np.ones(m-1),2*np.ones(m),-np.ones(m-1)],[-1,0,1])/h**2; i=slice(1,-1)
    H=sp.bmat([[K+sp.diags(v1[i]),sp.diags(v3[i])],[sp.diags(v3[i]),K+sp.diags(v2[i])]],format='csc')
    e=sl.eigsh(H,k=2,sigma=-3.,which='LM',return_eigenvectors=False); pm=np.linalg.eigvalsh(np.array([[v1,v3],[v3,v2]]).transpose(2,0,1))[:,0].min()
    return e.min(),pm
if __name__=='__main__':
    for deg in (89.,60.,30.,10.,3.,1.): print(deg,['l=%d: %.4f (least of the hill %.2f)'%((l,)+low(deg,l,n=3000)) for l in (2,3,4)])
    print('finer',low(89.,2,n=8000)[0],low(10.,2,n=8000)[0])
