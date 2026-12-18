"""L6a provisional approximant on D* = [-10, -1.1] x [1/2, 7/2] (computed): Chebyshev least-squares fit in (t, sigma) of a
run (or a Richardson combination of two nested runs) at each of the run's angular nodes, then Chebyshev interpolation in x
at those nodes (degree M - 1).  t = (xi - xi_a)/h - 1, xi = arsinh((u+1)/a), a = 0.002; sigma = (2v - 4)/3."""
import sys, numpy as np
from numpy.polynomial import chebyshev as Ch
import sources as S
NAMES = ('R', 'm', 'n', 'W', 's')

def load(path):
    Z = np.load(path); return {k: Z[k] for k in Z.files}

def richardson(fine, coarse):
    out = dict(coarse)
    for k in NAMES:
        out[k] = (4 * fine[k][::2, ::2] - coarse[k]) / 3
    return out

def fit(Z, Dt, Ds, ua=-10.0, ub=-1.1, va=0.5, vb=3.5):
    ch = S.Chart(ua, ub, va, vb)
    u, v, x = Z['u'], Z['v'], Z['x']
    iu = np.nonzero((u >= ua - 1e-12) & (u <= ub + 1e-12))[0]; jv = np.nonzero((v >= va - 1e-12) & (v <= vb + 1e-12))[0]
    t = (np.arcsinh((u[iu] + 1) / ch.a) - ch.xa) / ch.h - 1; s = (2 * v[jv] - va - vb) / (vb - va)
    T, Sg = np.meshgrid(t, s, indexing='ij')
    Vm = Ch.chebvander2d(T.ravel(), Sg.ravel(), [Dt, Ds])
    M = len(x)
    # x: values at the Gauss nodes -> Chebyshev coefficients
    Tx = np.cos(np.outer(np.arange(M), np.arccos(x)))      # Tx[k, j] = T_k(x_j)
    Txi = np.linalg.inv(Tx.T)
    C = {}; err = {}
    rhs = np.stack([Z[k][np.ix_(iu, jv)].reshape(-1, M) for k in NAMES], 0)     # (5, npts, M)
    coef, *_ = np.linalg.lstsq(Vm, rhs.transpose(1, 0, 2).reshape(len(Vm), -1), rcond=None)
    coef = coef.reshape(Vm.shape[1], 5, M)
    fitv = (Vm @ coef.reshape(Vm.shape[1], -1)).reshape(len(Vm), 5, M)
    for q, k in enumerate(NAMES):
        cxy = coef[:, q, :] @ Txi.T                          # (Dt+1)(Ds+1) x M  in x-Chebyshev coefficients
        C[k] = cxy.reshape(Dt + 1, Ds + 1, M)
        err[k] = np.abs(fitv[:, q, :] - rhs[q]).max()
    return C, err, ch

if __name__ == '__main__':
    f264, f528 = load('runs/d1_M16_264.npz'), load('runs/d1_M16_528.npz')
    f132 = load('runs/d1_M16_132.npz')
    ZR = richardson(f528, f264)
    ZR2 = richardson(f264, f132)
    for tag, Z in (('R(528,264)', ZR), ('R(264,132)', ZR2), ('528', f528), ('264', f264)):
        for (Dt, Ds) in ((24, 30), (32, 40)):
            C, err, ch = fit(Z, Dt, Ds)
            print(tag, Dt, Ds, 'fit err', {k: '%.1e' % e for k, e in err.items()}, flush=True)
            np.savez('appD_%s_%d_%d.npz' % (tag.replace('(', '').replace(')', '').replace(',', '_'), Dt, Ds), **C)
    # run-to-run differences (pointwise), on D*
    u, v = f264['u'], f264['v']
    iu = (u <= -1.1 + 1e-12); jv = (v >= 0.5) & (v <= 3.5)
    for k in NAMES:
        d1 = np.abs(f528[k][::2, ::2] - f264[k])[np.ix_(iu, jv)].max()
        d2 = np.abs(ZR[k] - ZR2[k][..., :])[np.ix_(iu, jv)].max() if ZR2[k].shape == ZR[k].shape else np.nan
        print(k, 'max|F528 - F264| on D* %.2e' % d1, ' max|F264 - F132| %.2e' % np.abs(f264[k][::2, ::2] - f132[k])[np.ix_(iu[::2], jv[::2])].max(), flush=True)
