from edgel1b import *
t=time.time()
def grab(P,par,c,f):  # zeros/poles near the least and largest |f|
    pass
for deg in (85.,60.,40.,20.,12.):
    for eps in (1e-3,1e-5):
        P=P1(np.radians(deg),1,q=.02,nin=300,far=12.); c,e,o=adapt(P,boxl(eps,2.6,.12,4.4)); print(deg,1,eps,'even',wind(e),'odd',wind(o),'pts',len(c),'%.0fs'%(time.time()-t),flush=True)
