from evc import *
for l in (2,3,10):
  for eps in (.002,.05):
    y=np.linspace(0.02,3.7,1500)
    for n in (3000,6000):
        e,o=dets(eps+1j*y,l,30.,n); p=np.unwrap(np.angle(e)); d=np.abs(np.diff(p)); print(l,eps,n,'max step',d.max().round(3),'at',y[np.argsort(-d)[:4]].round(3),'phase',p[::150].round(2))
