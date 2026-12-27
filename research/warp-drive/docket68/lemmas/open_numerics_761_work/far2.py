import edge5; from edge5 import *
t=time.time()
for far in (100.,300.):
    for st in (.25,.12,.06):
        edge5.STEP=st
        for d,z in ((20.,.0018+1.791j),(10.,3.8e-6+1.936113j)):
            P=Prob(np.radians(d),2,q=.01,nin=600,far=far); q=P.newton(z,mx=.02); print(far,st,d,'%.5e %+.7fi'%(q.real,q.imag) if q is not None else None,P.steps,'%.0fs'%(time.time()-t),flush=True)
