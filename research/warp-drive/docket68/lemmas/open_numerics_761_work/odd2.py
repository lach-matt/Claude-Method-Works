import edge5; from edge5 import *
edge5.ORD=2; t=time.time()
def hunt(P,par,ys,xs):
    g=np.array([x+1j*y for x in xs for y in ys]); v=P.dets(g)[par]; w=P.dets(g+1e-6)[par]; u=P.dets(g-1e-6)[par]; st=np.abs(v/((w-u)/2e-6)); out=[]
    for k in np.argsort(st)[:8]:
        z=P.newton(g[k],par,mx=.02)
        if z is not None and z.real>1e-8 and not any(abs(z-q)<1e-7 for q in out): out.append(z)
    return out
for d in (20.,14.,10.):
    P=Prob(np.radians(d),2,q=.015,nin=500,far=30.); be=2*np.cos(np.radians(d))**1.5
    print(d,'band edge %.4f'%be,[['%.3e%+.5fi'%(z.real,z.imag) for z in hunt(P,p,np.linspace(be-.25,2.02,60),(2e-4,1e-5))] for p in (0,1)],'%.0fs'%(time.time()-t),flush=True)
