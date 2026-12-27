from evans import *
import time
# contour near the axis only where dust and waves can meet: box eps<Re<1.5, |Im|<4 (upper half only: conjugate symmetric)
def box(x0,x1,y0,y1,n=80,m=500):
    a=np.linspace(0,1,n); b=np.linspace(0,1,m); return np.concatenate([x0+(x1-x0)*a+1j*y0, x1+1j*(y0+(y1-y0)*a)[1:], (x1-(x1-x0)*a)[1:]+1j*y1, x0+1j*(y1-(y1-y0)*b)[1:]])
t=time.time()
for l in (2,3,4,5,6,7,8,10,13,17,23,30):
    n=int(3000*max(1,l/8)); out=[]
    for eps in (.03,):
        e,o=dets(box(eps,2.5,1e-3,3.7),l,30.,n); out.append((eps,)+wind(e)+wind(o))
    print(l,[tuple(round(float(q),3) for q in z) for z in out],'%.0fs'%(time.time()-t),flush=True)
