import edge5; from edge5 import *
t=time.time()
for o in (0,1,2,3):
    edge5.ORD=o
    for far in (30.,100.,300.):
        for d,z in ((80.,.0307+1.1685j),(20.,.0018+1.791j),(10.,3.8e-6+1.936113j)):
            P=Prob(np.radians(d),2,q=.01,nin=600,far=far); q=P.newton(z,mx=.02); print('order',o,far,d,'%.5e %+.7fi'%(q.real,q.imag) if q is not None else None,P.steps,'%.0fs'%(time.time()-t),flush=True)
