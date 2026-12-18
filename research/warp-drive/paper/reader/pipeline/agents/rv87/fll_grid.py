# f_ll of the printed approximants at all 16,128 points of G, float64, from the paper's definitions.
import sys, math
import numpy as np
sys.path.insert(0, sys.argv[2])
import fll_exact as fe   # parser runs at import with argv[1]
def chebmat(n, xs):
    xs = np.asarray(xs, float); T = np.zeros((len(xs), n+1)); D = np.zeros_like(T); DD = np.zeros_like(T)
    T[:, 0] = 1; T[:, 1] = xs; D[:, 1] = 1
    for j in range(2, n+1):
        T[:, j] = 2*xs*T[:, j-1] - T[:, j-2]
        D[:, j] = 2*T[:, j-1] + 2*xs*D[:, j-1] - D[:, j-2]
        DD[:, j] = 4*D[:, j-1] + 2*xs*DD[:, j-1] - DD[:, j-2]
    return T, D, DD
d = [(1 - math.cos(math.pi/32))*1.5**k for k in range(10)] + [0.25]
xl = [-1 + (d[k] + d[k+1])/2 for k in range(10)]
xm = [-0.75 + (2*r + 1)*3/32 for r in range(8)]
xr = sorted(1 - (d[k] + d[k+1])/2 for k in range(10))
X = np.array(xl + xm + xr); assert np.all(np.diff(X) > 0) and len(X) == 28
tp = np.array([(2*p - 23)/24 for p in range(24)])
Tt, _, _ = chebmat(24, tp); Ts, Ds, DDs = chebmat(30, tp); Tx, _, _ = chebmat(15, X)
def F(kind, name):
    C = np.array(fe.coeffs(kind, name), dtype=float) * 1e-18   # (25,31,16)
    a = np.einsum('ijk,pi,rk->pjr', C, Tt, Tx)
    return [np.einsum('pjr,qj->pqr', a, M) for M in (Ts, Ds, DDs)]
for kind in (1, 2):
    c = 40/21
    R, Rs, Rss = F(kind, 'R'); m, ms, mss = F(kind, 'm'); n, ns, nss = F(kind, 'n'); W, Ws, Wss = F(kind, 'W')
    x = X[None, None, :]
    Rv, Rvv, mv, mvv, nv, nvv, Wv = c*Rs, c*c*Rss, c*ms, c*c*mss, c*ns, c*c*nss, c*Ws
    Pv = (2*(1+x)*mv - (1-x)*nv)/3; Pvv = (2*(1+x)*mvv - (1-x)*nvv)/3
    Qv = (2*(1-x)*nv - (1+x)*mv)/3; Qvv = (2*(1-x)*nvv - (1+x)*mvv)/3
    lv = Rv/R; lvv = Rvv/R - lv**2
    zv, zvv = lv - (Pv + Qv), lvv - (Pvv + Qvv)
    Av, Avv, Bv, Bvv = lv + Pv, lvv + Pvv, lv + Qv, lvv + Qvv
    NLL = -zvv + 2*Wv*zv - zv**2 - (Avv - 2*Wv*Av + Av**2) - (Bvv - 2*Wv*Bv + Bv**2)
    f = NLL * R**4 / math.sqrt(72)
    a = np.abs(f); idx = np.unravel_index(np.argmax(a), a.shape)
    srt = np.sort(a.ravel())[::-1]
    print('kind', kind, 'min R', R.min(), 'max |f_ll| on G =', a.max(), 'at (p,q,r) =', idx,
          'next', srt[1], 'at', np.unravel_index(np.argsort(a.ravel())[::-1][1], a.shape))
