import math, numpy as np
from numpy.polynomial import chebyshev as C
exec(open('grid.py').read().split('res = []')[0])
p,q,r = 0,23,10
eps=5e-19
St = np.abs(Tt[p]).sum(); Sx = np.abs(Tx[r]).sum(); Ss=[np.abs(Ts[a][q]).sum() for a in (0,1,2)]
rad = [eps*St*Ss[a]*Sx for a in (0,1,2)]
k = kinds[0]; c=40/21; x=xs[r]
vals = dict(R=ev(arr(k,'R'),0)[p,q,r], Rs=ev(arr(k,'R'),1)[p,q,r], Rss=ev(arr(k,'R'),2)[p,q,r],
            Ws=ev(arr(k,'W'),1)[p,q,r], ms=ev(arr(k,'m'),1)[p,q,r], ns=ev(arr(k,'n'),1)[p,q,r])
radii = dict(R=rad[0], Rs=rad[1], Rss=rad[2], Ws=rad[1], ms=rad[1], ns=rad[1])
def f(v):
    R=v['R']; Rv=c*v['Rs']; Rvv=c*c*v['Rss']; Wv=c*v['Ws']; mv=c*v['ms']; nv=c*v['ns']
    Pv=(2*(1+x)*mv-(1-x)*nv)/3; Qv=(2*(1-x)*nv-(1+x)*mv)/3
    return R**4/math.sqrt(72)*(-3/R*(Rvv-2*Wv*Rv)-(Pv**2+Qv**2+(Pv+Qv)**2))
f0=f(vals); tot=0
for key in vals:
    h=1e-6*max(abs(vals[key]),1e-3); vp=dict(vals); vm=dict(vals); vp[key]+=h; vm[key]-=h
    tot += abs((f(vp)-f(vm))/(2*h))*radii[key]
print('jet radii (F, F_s, F_ss):', rad)
print('f_ll printed', f0, 'first-order half-spread over all first-kind approximants', tot)
