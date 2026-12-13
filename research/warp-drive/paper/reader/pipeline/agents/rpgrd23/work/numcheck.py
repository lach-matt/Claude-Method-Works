# Numerical check of lem:tl5-hftheta-quasi (a): 2|dtau(b)| <= theta |H| P, from the definition of b directly
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(7)
def ratio(lp, lm, V, H):
    t = np.array([lp+lm, lm-lp, 0, 0, 0.])
    G = V @ V.T                     # Gram matrix <V_M, V_N>
    H = (H + H.T)/2
    dtb = np.sum(H * (t[:,None]*G[:,0][None,:])) - 0.5*(lp+lm)*np.sum(H*G)   # sum H^MN t_M <V_N,V0> - (1/2) dtau(T) H^MN G_MN
    P = lp*np.sum((V[0]+V[1])**2) + lm*np.sum((V[0]-V[1])**2) + (lp+lm)*np.sum(V[2:]**2)
    return 2*abs(dtb)/(np.linalg.norm(H)*P)
worst = 0
for trial in range(4000):
    lp, lm = np.exp(rng.uniform(-6, 2, 2))
    th = (lp**2+lm**2)/(2*lp*lm)
    d = rng.integers(1, 16)
    V = rng.normal(size=(5, d)); H = rng.normal(size=(5,5))
    r = ratio(lp, lm, V, H)/th
    worst = max(worst, r)
print('random worst ratio/theta:', worst)
# local maximisation of the ratio
best = 0
for trial in range(60):
    lp, lm = np.exp(rng.uniform(-4, 2, 2)); th = (lp**2+lm**2)/(2*lp*lm); d = 3
    f = lambda x: -ratio(lp, lm, x[:5*d].reshape(5,d), x[5*d:].reshape(5,5))/th
    x0 = rng.normal(size=5*d+25)
    res = minimize(f, x0, method='BFGS', options={'maxiter':3000})
    best = max(best, -res.fun)
print('optimised max ratio/theta:', best)
# old factor comparison: theta vs (sqrt2+1/2)(l+ + l-)/min
mx = 0
for trial in range(100000):
    lp, lm = np.exp(rng.uniform(-8, 8, 2))
    th = (lp**2+lm**2)/(2*lp*lm); old = (np.sqrt(2)+0.5)*(lp+lm)/min(lp,lm)
    mx = max(mx, (2*np.sqrt(2)+1)*th/old)
print('max (2sqrt2+1) theta/old:', mx)
