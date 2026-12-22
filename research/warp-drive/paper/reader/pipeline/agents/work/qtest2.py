import numpy as np
exec(open('qtest.py').read().split('worst=1e9')[0])
e=1/102400
for v in [0.0,0.25,0.5]:
  c=np.array([1.0,-v,0,0,0])  # dt - v dr  (dr = dz1)
  for eta,name in [(np.array([1.0,0,0,0,0]),'dt'),(np.array([1.0,-0.5,0,0,0]),'dt-0.5dr'),(np.array([1.0,0.5,0,0,0]),'dt+0.5dr'),(c,'c')]:
    Q=Qform(c,eta,e)
    print(v,name,np.linalg.eigvalsh(Q).min())
