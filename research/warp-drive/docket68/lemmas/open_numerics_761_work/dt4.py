from hole import *
p=lambda s:1e-3*np.exp(-(s-4)**2/.4)

for A in (.005,.01,.02,.04,.08):
    q=lambda s:A*np.exp(-(s-4)**2/.4); u,v,o=hole(B=q,nv=3000,V=60.,T=40.,js=30); r=o[:,0,-1]; B=o[:,2,-1]; j=-1
    # mass seen far: 1-M/r^2=4 r_u r_v/e^a -> from last two columns is rough; use r at the final ray: horizon ~ min over u of r at late v
    ru=np.gradient(r,u); a_=o[:,1,:]; rv=np.gradient(o[:,0,:],v,axis=1); ruu=np.gradient(o[:,0,:],u,axis=0); M=(1+4*ruu*rv/np.exp(a_))*o[:,0,:]**2
    k=len(u)-1; rr=o[k,0]; print('knock',A,'end r',r[-1].round(3),'M(first ray,far) %.4f'%M[5,-5],'last ray: M %.4f r_min-ish %.4f sqrt %.4f'%(M[k-3,len(v)//2],rr[len(v)//2],np.sqrt(M[k-3,len(v)//2])),'squash left on last ray %.1e'%np.nanmax(np.abs(o[k,2,len(v)//2:])))
