import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(7)
def ratio(V,H,c,kap,kapp,fam,T=1.7):
    # frame components: dtau(E0), dtau(E1) from du(E0)=-du(E1)=c/|T|, dv(E0)=dv(E1)=1/|T|
    du=np.array([c,-c,0,0,0])/T; dv=np.array([1,1,0,0,0])/T
    if fam==1: dt=du+kapp*dv; dT=c+kapp; p,q=c,kapp
    else: dt=dv+kap*du; dT=1+kap*c; p,q=kap*c,1.0
    DT=T*V[0]
    val=np.einsum('mn,m,ni,i->',H,dt,V,DT)-0.5*dT*np.einsum('mn,mi,ni->',H,V,V)
    wp=V[0]+V[1]; wm=V[0]-V[1]; nab=np.sum(V[2:]**2)
    P=p*wp@wp+q*wm@wm+(p+q)*nab      # (density)/Omega^2 lower bound
    th=(p*p+q*q)/(2*p*q)
    return 2*abs(val)/(np.linalg.norm(H)*P), th
for (c,kap,kapp) in [(0.38,0.01,0.01),(0.086,0.01,0.01),(0.3,0.2,0.05),(0.45,0.25,0.25)]:
  for fam in (1,2):
    worst=0
    for t in range(2000):
        V=rng.standard_normal((5,15))*rng.random((5,1))**3; H=rng.standard_normal((5,5)); H=H+H.T
        r,th=ratio(V,H,c,kap,kapp,fam); worst=max(worst,r/th)
    # optimize over rank-one V and H=B
    def f(x):
        V=np.outer(x[:5],np.r_[1,np.zeros(14)]); H=x[5:30].reshape(5,5); H=H+H.T
        return -ratio(V,H,c,kap,kapp,fam)[0]
    best=0
    for t in range(30):
        r=minimize(f,rng.standard_normal(30),method='BFGS'); best=max(best,-r.fun)
    th=ratio(np.ones((5,15)),np.eye(5),c,kap,kapp,fam)[1]
    oldf=(2**0.5+0.5)*((c+kapp)/min(c,kapp) if fam==1 else (1+kap*c)/(kap*c))
    print(c,kap,kapp,fam,'random worst/th',round(worst,4),'opt/th',round(best/th,6),'old/th',round(oldf/th,4))
