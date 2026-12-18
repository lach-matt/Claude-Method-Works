import numpy as np
from scipy.optimize import minimize
from theta import Bmat
rng=np.random.default_rng(1)
def r2(v,p,q,m):
    V=v.reshape(5,m); return -np.linalg.norm(Bmat(V,p,q))/np.sum(V**2)
for s in [0.5,0.3,0.1,0.01,0.001]:
    p=s;q=1-s;best=0
    for t in range(40):
        r=minimize(r2,rng.standard_normal(25),args=(p,q,5),method='BFGS',options={'gtol':1e-12})
        best=max(best,-r.fun)
    print(s, best/((p+q)/2))
