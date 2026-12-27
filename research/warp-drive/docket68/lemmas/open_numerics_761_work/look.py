from evans import *
for l,eps in ((2,.1),(2,.03),(4,.03)):
    y=np.linspace(0.02,3.7,1500); e,o=dets(eps+1j*y,l,30.,3000); p=np.unwrap(np.angle(e)); d=np.diff(p); 
    print(l,eps,'max step',np.abs(d).max(),'at',y[np.argsort(-np.abs(d))[:12]].round(3))
    print(' phase',p[::100].round(2)); 
    e2,o2=dets(eps+1j*y,l,30.,12000); print(' n=12000: max step',np.abs(np.diff(np.unwrap(np.angle(e2)))).max(),' phase end',np.unwrap(np.angle(e2))[-1])
