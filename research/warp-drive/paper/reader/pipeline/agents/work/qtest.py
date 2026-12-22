import numpy as np, itertools
rng=np.random.default_rng(1)
D=5
G=np.diag([-1.0]+[1.0]*(D-1))  # g^{-1} on covectors, dz0 past timelike
def ell(c,z,e):
    # matrix of l(z) acting on omega (covector), l(z)w = 2(<c,z>w + <z,w>c - e<w,c>z)
    cz=c@G@z
    M=2*(cz*np.eye(D) + np.outer(c, G@z) - e*np.outer(z, G@c))
    return M
def Bmat(c,e):
    Gc=c@G@c
    cs=G@c
    return G - (1+e)/Gc*np.outer(cs,cs)
def Qform(c,eta,e):
    # Q(xi)=sum_{mu,nu} B(T^{mu nu} xi_nu, xi_mu), T(z,z')=<eta,z>l(z')+<eta,z'>l(z)-G(z,z')l(eta)
    B=Bmat(c,e)
    E=[np.eye(D)[m] for m in range(D)]
    L=[ell(c,E[m],e) for m in range(D)]
    Le=ell(c,eta,e)
    N=D*D
    Q=np.zeros((N,N))
    for mu in range(D):
        for nu in range(D):
            T=(eta@G@E[mu])*L[nu]+(eta@G@E[nu])*L[mu]-G[mu,nu]*Le
            # B(T x_nu, x_mu) = x_mu^T B T x_nu  with B as inner product on covectors: B(a,b)=a^T B b
            Q[mu*D:(mu+1)*D, nu*D:(nu+1)*D]=B@T
    Q=(Q+Q.T)/2
    return Q
def past_timelike(scale=1.0):
    v=rng.normal(size=D-1)*scale
    t=np.linalg.norm(v)+abs(rng.normal())*0.5+0.01
    return np.concatenate([[t],v])
worst=1e9
for trial in range(20000):
    c=past_timelike(rng.uniform(0,1.5))
    eta=past_timelike(rng.uniform(0,1.5))
    e=rng.uniform(1e-5,0.9)
    Q=Qform(c,eta,e)
    B=Bmat(c,e)
    m=np.linalg.eigvalsh(Q).min()
    # normalise
    if m<worst:
        worst=m; arg=(c,eta,e)
print("min eig of full Q over samples:",worst)
print(arg)
