import numpy as np,time,sys
from thick import *
def readme(T,N=401,a=1.,m1=.5,m2=1.5,E=1.,extra=20.,ret=False,back=0.,cfl=.5):
    th1=np.arccos(m1/2/a**2); th2=np.arccos(m2/2/a**2)
    s=Thick(a,th1,th2,N); W0=-s.y[2][0]
    prof=lambda t: (1-np.cos(2*np.pi*t/T))/T if 0<t<T else 0.
    s.inp=lambda t: E*prof(t)*1.5*1/ -s.y[2][0]      # side 1 = left = ours; light goes to the right (+)
    if back: s.inm=lambda t: back*prof(t)*1.5/s.y[2][-1]
    log=[]
    def cb(s):
        y=s.y; M=s.M(); r=y[0]; log.append((s.t,r.min(),M[0],M[-1],y[3].min(),y[3].max(),np.abs(s.ham())[3:-3].max(),(1-M/r**2+s.c/r**4).min(),np.abs(y[1]).max()))
    ok=s.run(T+extra,every=(T+extra)/40,cb=cb,cfl=cfl)
    return ok,s,np.array(log)
if __name__=='__main__':
    for T in [float(q) for q in sys.argv[2:]]:
        t=time.time(); ok,s,L=readme(T,N=int(sys.argv[1])); 
        print('T',T,'ok',ok,'t',s.t,'sec %.1f'%(time.time()-t)); np.save('L%g.npy'%T,L)
        for l in L[::4]: print(' '.join('%.4f'%x if abs(x)>1e-3 else '%.1e'%x for x in l))
