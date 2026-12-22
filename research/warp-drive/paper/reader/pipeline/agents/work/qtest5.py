import numpy as np
exec(open('qtest3.py').read().split('for e in')[0])
c=np.array([1.0,0,0,0,0])
for e in [1/102400,0.1,0.3,0.39,0.41]:
    eta=np.array([1.0,1.0,0,0,0])
    Q=Qform(c,eta,e); B=Bmat(c,e); Ref=np.kron(np.eye(D),B)
    Lc=np.linalg.cholesky(Ref); Li=np.linalg.inv(Lc); ev=np.linalg.eigvalsh(Li@Q@Li.T)
    print(e, ev.min(), np.sum(ev<1e-12), ev[:8])
    print('  eta=c', relmin(c,c,e))
