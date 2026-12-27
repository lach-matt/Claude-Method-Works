from edge4 import *
eps=float(sys.argv[1]); t=time.time()
def boxl(e,x1,y0,y1):
    left=np.concatenate([np.linspace(y1,2.6,150)[:-1],np.linspace(2.6,1.2,1500)[:-1],np.linspace(1.2,y0,250)]); a=np.linspace(0,1,40)
    return np.concatenate([e+(x1-e)*a+1j*y0,x1+1j*(y0+(y1-y0)*a)[1:],(x1-(x1-e)*a)[1:]+1j*y1,(e+1j*left)[1:]])
for deg in [float(q) for q in sys.argv[2].split(',')]:
    for l in [int(q) for q in sys.argv[3].split(',')]:
        P=Prob(np.radians(deg),l,q=.025,nin=300,far=8.); c=boxl(eps,2.6,.12,4.4); e,o=P.dets(c); print(deg,l,'even',wind(e),'odd',wind(o),P.steps,'%.0fs'%(time.time()-t),flush=True)
