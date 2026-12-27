import edge5
from edge5 import *
edge5.ORD=1
def adapt(P,c,tol=.8,rounds=6):
    e,o=P.dets(c)
    for _ in range(rounds):
        bad=np.where((np.abs(np.angle(e[1:]/e[:-1]))>tol)|(np.abs(np.angle(o[1:]/o[:-1]))>tol))[0]
        if len(bad)==0: break
        if len(bad)>1500: break
        mid=np.concatenate([c[bad]+(c[bad+1]-c[bad])*q for q in (.25,.5,.75)]); smin=np.abs(c).min(); smax=np.abs(c).max()
        E,O=P.dets(np.concatenate([mid,[c[np.abs(c).argmin()],c[np.abs(c).argmax()]]])); k=len(bad)     # same far start for all: the ends of the range are kept in
        idx=np.concatenate([bad+.25,bad+.5,bad+.75]); allc=np.concatenate([c,mid]); alli=np.concatenate([np.arange(len(c)),idx]); so=np.argsort(alli,kind='stable'); c=allc[so]; e=np.concatenate([e,E[:3*k]])[so]; o=np.concatenate([o,O[:3*k]])[so]
    return c,e,o
def boxl(eps,x1,y0,y1,m=500):
    a=np.linspace(0,1,40); left=np.concatenate([np.linspace(y1,2.6,60)[:-1],np.linspace(2.6,1.2,m)[:-1],np.linspace(1.2,y0,100)])
    return np.concatenate([eps+(x1-eps)*a+1j*y0,x1+1j*(y0+(y1-y0)*a)[1:],(x1-(x1-eps)*a)[1:]+1j*y1,(eps+1j*left)[1:]])
if __name__=='__main__':
    eps=float(sys.argv[1]); t=time.time()
    for deg in [float(q) for q in sys.argv[2].split(',')]:
        for l in [int(q) for q in sys.argv[3].split(',')]:
            P=Prob(np.radians(deg),l,q=.025,nin=400,far=20.,dl=float(sys.argv[4]) if len(sys.argv)>4 else .25); c,e,o=adapt(P,boxl(eps,2.6,.12,4.4)); print(deg,l,'even',wind(e),'odd',wind(o),'pts',len(c),'%.0fs'%(time.time()-t),flush=True)
