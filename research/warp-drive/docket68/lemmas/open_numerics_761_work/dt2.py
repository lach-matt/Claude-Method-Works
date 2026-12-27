from hole import *
p=lambda s:1e-3*np.exp(-(s-4)**2/.4)
for nv in (1000,2000,4000):
    t=time.time(); u,v,o=hole(B=p,nv=nv,V=44.,T=34.); r=o[:,0,-1]; B=o[:,2,-1]*r**1.5; T=fartime(r,1.); print('nv',nv,'rows',len(u),'end r',r[-1],'T',T[-1],'peak',np.abs(B).max(),'at',T[np.abs(B).argmax()],'rings',[np.round(ring(T,B,a,a+6),4) for a in (18,20,22)],'late',np.abs(B[-50:]).max(),'%.1fs'%(time.time()-t))
