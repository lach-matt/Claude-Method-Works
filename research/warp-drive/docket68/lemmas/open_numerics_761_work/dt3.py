from hole import *
p=lambda s:1e-3*np.exp(-(s-4)**2/.4)
H=Hole(nv=1500,V=44.,B=p); H.horizon(); U,u=H.ugrid(1500,30.); o=H.go(u,60,1500); r=o[:,0,-1]; print(np.array([U[::60],u[::60]-H.uH,r,o[:,1,-1],o[:,2,-1]*r**1.5]).T.round(9))
o2=H.go(u,1500,50); 
