from edge3 import *
import sys, edge3
t=time.time(); edge3.NR=[int(q) for q in sys.argv[4]]; eps=float(sys.argv[1]); 
for deg in [float(q) for q in sys.argv[2].split(',')]:
    for l in [int(q) for q in sys.argv[3].split(',')]:
        P=Prob(np.radians(deg),l,nout=2000,nin=500); c=box(eps,2.6,.03,4.2,n=40,m=700); e,o=P.dets(c); print(deg,l,'even',wind(e),'odd',wind(o),'%.0e'%P.keepC2,'%.0fs'%(time.time()-t),flush=True)
