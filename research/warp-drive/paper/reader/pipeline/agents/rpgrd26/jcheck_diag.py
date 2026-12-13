import numpy as np
rng=np.random.default_rng(26)
worst=dict(attain=0, gram=0, ratio=0, qvals=0)
for trial in range(4000):
    c=10**rng.uniform(-1.5,1.5); kp=10**rng.uniform(-2,1); Om=10**rng.uniform(-1,1); bh=rng.normal()*10**rng.uniform(-1,1); ze=rng.normal()
    R=10**rng.uniform(-0.5,0.5); P=rng.normal(); Q=rng.normal()
    eig=np.array([R**2*np.exp(-2*(P+Q)), R**2*np.exp(2*P), R**2*np.exp(2*Q)])
    O,_=np.linalg.qr(rng.normal(size=(3,3))); M=O@np.diag(eig)@O.T; ex=O[:,0]   # ex: the dx direction, eigenvalue eig[0]
    W,_=np.linalg.qr(rng.normal(size=(6,3))); A=W@(O@np.diag(np.sqrt(eig))@O.T)  # 6x3, A^T A = M
    Minv=np.linalg.inv(M); C=Minv@A.T                                            # 3x6, c^ab_j
    lamM=eig.min()
    # vectors as (X+, X-, f2, f3, f4) in e4, e3, f_j
    kpar=1/((c+kp)*Om**2)
    dpar=kp*bh*np.exp(ze)*ex
    dg=np.r_[1,-kp,dpar]; dgt=np.r_[1,kp,0,0,0]
    E1=np.r_[1/(2*np.sqrt(c)*Om), -np.sqrt(c)/(2*Om),0,0,0]
    f=[np.r_[0,0,np.eye(3)[j]] for j in range(3)]
    g1=Om*(c+kp)/np.sqrt(c); Tn=2*np.sqrt(c)*Om
    # check E1 component of dg: dg = a E0 + g1 E1 + dpar; E0 = (e4/(sqrt c Om)+ sqrt c e3/Om)/2
    E0=np.r_[1/(2*np.sqrt(c)*Om), np.sqrt(c)/(2*Om),0,0,0]
    assert np.allclose(dg, (np.sqrt(c)*Om-kp*Om/np.sqrt(c))*E0+g1*E1+np.r_[0,0,dpar])
    coef=lambda X: np.r_[X[0], X[1]/np.sqrt(c*kp), np.sqrt(kpar)*X[2:]]          # coefficients of y+, y-, y_j
    q=lambda X,Y: coef(X)@coef(Y)
    v=[sum(C[j,ab]*(dpar[j]*E1-g1*f[j]) for j in range(3)) for ab in range(6)]
    # rows: 0, 1, j=2..4 ; columns: Z in (T, K_0..K_5) x 5 components
    L=np.zeros((5,7*5))
    L[0,0:5]=coef(dg/Tn); L[1,0:5]=coef(dgt/Tn)
    for ab in range(6):
        s=slice(5*(ab+1),5*(ab+2))
        L[1,s]=coef(v[ab])
        for j in range(3): L[2+j,s]=coef(C[j,ab]*dg)
    G=L@L.T; lamG=np.linalg.eigvalsh(G).max()
    kg=1+kp/c+kp**2*bh**2*np.exp(2*ze)/((c+kp)*Om**2); kgt=1+kp/c; kE1=(1/c+1/kp)/(4*Om**2)
    worst['qvals']=max(worst['qvals'],abs(q(dg,dg)/kg-1),abs(q(dgt,dgt)/kgt-1),abs(q(dg,dgt)-(1-kp/c)),abs(q(E1,E1)/kE1-1))
    klL=R**-2*np.exp(2*(P+Q))*np.sum(dpar**2)*kE1+kgt*np.trace(Minv)
    B=np.array([[kg/Tn**2,(1-kp/c)/Tn**2],[(1-kp/c)/Tn**2,kgt/Tn**2+klL]]); lamL=np.linalg.eigvalsh(B).max()
    kdL=max(lamL,kg/lamM)
    g4=[abs(lamG/kdL-1), np.abs(G[0,2:]).max()/kdL, np.abs(G[1,2:]).max()/kdL, np.abs(G[2:,2:]-kg*Minv).max()/kdL]; worst['gram']=max(worst['gram'],*g4); worst.setdefault('g4',[0]*4); worst['g4']=[max(u,v) for u,v in zip(worst['g4'],g4)]; worst.setdefault('cond',0); worst['cond']=max(worst['cond'], (np.linalg.cond(G) if abs(lamG/kdL-1)>1e-10 else 0))
    # attainment: y = L^T e s gives |X|^2 = lamG * sum|y|^2
    w,V=np.linalg.eigh(G); e=V[:,-1]; y=L.T@e; worst['attain']=max(worst['attain'],abs(np.sum((L@y)**2)/(lamG*np.sum(y**2))-1))
    kl=np.sum(dpar**2)*kE1/lamM+kgt*np.trace(Minv); kT=(kg+kgt)/Tn**2; kR=kg/lamM+kl
    kdir=(kT+kR+np.sqrt((kT-kR)**2+4*kgt*kl/Tn**2))/2
    worst['ratio']=max(worst['ratio'],kdL/kdir)
print(worst)
