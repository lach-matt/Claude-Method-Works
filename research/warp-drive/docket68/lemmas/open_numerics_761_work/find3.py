from evans import *
from polar6 import mat
for l in (3,2):
    s=np.concatenate([np.geomspace(.05,6,60)]); e,o=dets(s+0j,l,40.,4000); print(l,'even sign changes at',[ (round(s[i],3),round(s[i+1],3)) for i in range(len(s)-1) if (e[i]/e[i+1]).real<0],'odd',[ (round(s[i],3),round(s[i+1],3)) for i in range(len(s)-1) if (o[i]/o[i+1]).real<0])
# locate by moments on a contour for l=3 even
def moments(l,c,par=0,X=30.,n=3000):
    v=dets(c,l,X,n)[par]; d=np.diff(np.unwrap(np.angle(v)))*1j+np.log(np.abs(v[1:]/v[:-1])); m=(c[1:]+c[:-1])/2
    n0=d.sum()/(2j*np.pi); return n0
def box(x0,x1,y0,y1,n=80):
    a=np.linspace(0,1,n); return np.concatenate([x0+(x1-x0)*a+1j*y0, x1+1j*(y0+(y1-y0)*a)[1:], (x1-(x1-x0)*a)[1:]+1j*y1, x0+1j*(y1-(y1-y0)*a)[1:]])
b=[(.1,6,-6,6)]
for it in range(16):
    nb=[]
    for q in b:
        x0,x1,y0,y1=q
        for r in (((x0,(x0+x1)/2,y0,y1),((x0+x1)/2,x1,y0,y1)) if x1-x0>y1-y0 else ((x0,x1,y0,y0+.4871*(y1-y0)),(x0,x1,y0+.4871*(y1-y0),y1))):
            v=dets(box(*r),3,30.,1500)[0]; k=wind(v)[0]
            if abs(k)>.5: nb.append(r)
    b=nb; 
    if it in (5,10,15): print(it,b)
