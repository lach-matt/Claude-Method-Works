import numpy as np, sys
from scipy.optimize import minimize
rng=np.random.default_rng(0)
def Bmat(V,p,q):
    a0=p+q; a1=q-p
    G=V@V.T  # Gram of V0..V4 (rows)
    n=V.shape[0]; d=np.zeros(n); d[0]=a0; d[1]=a1
    B=0.5*(np.outer(d,G[:,0])+np.outer(G[:,0],d))-0.5*a0*G
    return B
def Pform(V,p,q):
    x=V[0]+V[1]; y=V[0]-V[1]
    return p*x@x+q*y@y+(p+q)*np.sum(V[2:]**2)
def ratio(v,p,q,m):
    V=v.reshape(5,m)
    return -2*np.linalg.norm(Bmat(V,p,q))/Pform(V,p,q)
def sup(p,q,m=5,tries=60):
    best=0;bv=None
    for t in range(tries):
        v0=rng.standard_normal(5*m)
        r=minimize(ratio,v0,args=(p,q,m),method='BFGS',options={'gtol':1e-12,'maxiter':5000})
        if -r.fun>best: best=-r.fun; bv=r.x
    return best,bv
if __name__=="__main__":
 for s in [0.5,0.3,0.1,0.03,0.01,3.8e-3,1e-3,8.6e-4,1e-4]:
     p=s;q=1-s
     b,_=sup(p,q)
     cur=(2**0.5+0.5)/min(p,q)
     print("s=%g sup*min/(p+q)=%.6f  cur=%.4f  factor=%.4f"%(s,b*min(p,q)/(p+q),(2**0.5+0.5),cur/b))
