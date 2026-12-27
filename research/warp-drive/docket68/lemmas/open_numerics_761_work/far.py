from edge4 import *
import edgel1b as e1
t=time.time()
for l,d,z in ((2,80.,.0307+1.1685j),(2,20.,.0016+1.791j),(2,10.,3.6e-6+1.936j)):
    for far in (30.,100.,300.,900.):
        P=Prob(np.radians(d),l,q=.01,nin=600,far=far); q=P.newton(z,mx=.02); print(l,d,far,'%.5e %+.6fi'%(q.real,q.imag) if q is not None else None,P.steps,'%.0fs'%(time.time()-t),flush=True)
for d,par,z in ((60.,1,3.6e-3+.348j),(20.,1,5.67e-5+1.0078j),(10.,1,6.7e-7+1.345j)):
    for far in (30.,100.,300.,900.):
        P=e1.P1(np.radians(d),1,q=.01,nin=600,far=far); q=P.newton(z,par,mx=.02); print('l=1',d,far,'%.5e %+.6fi'%(q.real,q.imag) if q is not None else None,'%.0fs'%(time.time()-t),flush=True)
