import numpy as np
exec(open('qtest.py').read().split('worst=1e9')[0])
def relmin(c,eta,e):
    Q=Qform(c,eta,e); B=Bmat(c,e)
    Ref=np.kron(np.eye(D),B)
    Lc=np.linalg.cholesky(Ref); Li=np.linalg.inv(Lc); return np.linalg.eigvalsh(Li@Q@Li.T).min()
for e in [1/102400,1e-3,1e-2,0.1,0.3]:
  worst=1e9
  for trial in range(4000):
    c=past_timelike(rng.uniform(0,3)); eta=past_timelike(rng.uniform(0,3))
    # normalise c, eta to G=-1
    c=c/np.sqrt(-(c@G@c)); eta=eta/np.sqrt(-(eta@G@eta))
    m=relmin(c,eta,e)
    if m<worst: worst=m; arg=(c,eta)
  print(e,worst, arg[0][:2], arg[1][:2], 'cosh', -(arg[0]@G@arg[1]))
