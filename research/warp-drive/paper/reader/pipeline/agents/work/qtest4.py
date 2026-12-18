import numpy as np
exec(open('qtest3.py').read().split('for e in')[0])
for e in [1/102400,1e-2,0.1,0.3,0.5,0.7,0.9]:
  row=[]
  for beta in [0,0.5,1,2,3,5,8]:
    c=np.array([1.0,0,0,0,0]); eta=np.array([np.cosh(beta),np.sinh(beta),0,0,0])
    row.append(relmin(c,eta,e))
  print(e,[f"{x:.3g}" for x in row])
