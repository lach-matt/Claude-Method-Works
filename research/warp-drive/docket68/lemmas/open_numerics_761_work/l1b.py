from edge4 import *
t=time.time()
def find(P,par,ys,xs=(.003,.05,.2,.5)):
    out=[]
    g=np.array([x+1j*y for x in xs for y in ys]); v=P.dets(g)[par]
    w=P.dets(g+1e-5)[par]; u=P.dets(np.concatenate([g-1e-5]))[par]; st=v/((w-u)/2e-5); 
    for k in np.argsort(np.abs(st))[:6]:
        z=P.newton(g[k],par,mx=.05)
        if z is not None and z.real>1e-6 and not any(abs(z-q)<1e-5 for q in out): out.append(z)
    return out
for deg in (80.,40.,20.,12.):
    P=Prob(np.radians(deg),1,q=.025,nin=400,far=10.); print(deg,[ [np.round(z,5) for z in find(P,p,np.linspace(.15,3,60))] for p in (0,1)],'%.0fs'%(time.time()-t),flush=True)
