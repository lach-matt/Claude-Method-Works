import re, math
import numpy as np
from numpy.polynomial import chebyshev as C
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/96-tables.md'
L = open(P, encoding='utf-8').read().split('\n')
s0 = next(i for i,l in enumerate(L) if l.startswith('#### The coefficients'))
s1 = next(i for i,l in enumerate(L) if l.startswith('#### The values at the points of G'))
kinds=[]; cur=None; blk=None
for l in L[s0:s1]:
    if l.startswith('*First table.*') or l.startswith('*Second table.*'):
        cur={}; kinds.append(cur); blk=None; continue
    if cur is None: continue
    m = re.match(r'^([RmnWs]), i = (\d+):$', l)
    if m: blk=[]; cur[(m.group(1), int(m.group(2)))]=blk; continue
    if blk is not None and l.strip():
        toks=l.replace('−','-').split()
        if all(re.fullmatch(r'-?\d+',t) for t in toks): blk.extend(int(t) for t in toks)
        else: blk=None
def arr(kind,F):
    A = np.zeros((25,31,16))
    for i in range(25): A[i] = np.array(kind[(F,i)], dtype=float).reshape(31,16)*1e-18
    return A
d = [(1-math.cos(math.pi/32))*1.5**k for k in range(10)] + [0.25]
xs = [-1+(d[k]+d[k+1])/2 for k in range(10)] + [-0.75+(2*r+1)*3/32 for r in range(8)] + [1-(d[k]+d[k+1])/2 for k in range(9,-1,-1)]
xs = np.array(xs); ts = np.array([(2*p-23)/24 for p in range(24)])
assert np.all(np.diff(xs)>0) and len(xs)==28
def basis(n, x, der):
    out = np.zeros((len(x), n+1))
    for j in range(n+1):
        c = np.zeros(n+1); c[j]=1
        cc = C.chebder(c, der) if der else c
        out[:,j] = C.chebval(x, cc)
    return out
Tt = basis(24, ts, 0); Ts = [basis(30, ts, a) for a in (0,1,2)]; Tx = basis(15, xs, 0)
def ev(A, a):  # A[i,j,k] -> values on (p,q,r), with a sigma-derivatives
    return np.einsum('ijk,pi,qj,rk->pqr', A, Tt, Ts[a], Tx)
res = []
for kn,k in enumerate(kinds):
    c = 40/21
    R=ev(arr(k,'R'),0); Rv=c*ev(arr(k,'R'),1); Rvv=c*c*ev(arr(k,'R'),2)
    Wv=c*ev(arr(k,'W'),1); mv=c*ev(arr(k,'m'),1); nv=c*ev(arr(k,'n'),1)
    x = xs[None,None,:]
    Pv=(2*(1+x)*mv-(1-x)*nv)/3; Qv=(2*(1-x)*nv-(1+x)*mv)/3
    f = R**4/math.sqrt(72)*(-3/R*(Rvv-2*Wv*Rv)-(Pv**2+Qv**2+(Pv+Qv)**2))
    a = np.abs(f); idx = np.dstack(np.unravel_index(np.argsort(a, axis=None)[::-1][:3], a.shape))[0]
    print('kind', kn+1, 'min R', R.min(), 'top |f_ll| on G:', [(tuple(int(v) for v in i), float(a[tuple(i)])) for i in idx])
