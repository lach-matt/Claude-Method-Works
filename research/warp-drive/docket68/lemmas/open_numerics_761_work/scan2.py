from edge3 import *
t=time.time()
for l,z in ((3,.2536+1.8012j),(2,.0307+1.1696j)):
    old=None
    for deg in (89,80,70,60,50,40,30,25,20,15,10,7,5):
        P=Prob(np.radians(deg),l,nout=4000,nin=800); g=z if old is None else 2*z-old if deg>12 else z; q=P.newton(z)
        if q is None: print(l,deg,'lost','%.0fs'%(time.time()-t),flush=True); break
        old,z=z,q; print(l,deg,'%.4f %+.4fi  far clock %.5f'%(q.real,q.imag,q.real*P.sth),'%.0e'%P.keepC2,'%.0fs'%(time.time()-t),flush=True)
