"""L6a, second construction (computed): sample a run (or Richardson combination) at Chebyshev-Lobatto nodes of
(t, sigma) by local 8-point Lagrange interpolation on the run's (xi, v) grid, then exact Chebyshev interpolation;
x: interpolation at the run's Gauss nodes.  Stable up to the edges of D*."""
import sys, numpy as np
import fitD as FD, sources as S
NAMES = FD.NAMES

def lagrange_resample(xg, data, xq, axis, k=8):
    """data sampled at increasing xg along axis -> values at xq (local k-point Lagrange)"""
    data = np.moveaxis(data, axis, 0)
    out = np.zeros((len(xq),) + data.shape[1:])
    for q, x in enumerate(xq):
        i = np.searchsorted(xg, x)
        i0 = int(np.clip(i - k // 2, 0, len(xg) - k))
        idx = np.arange(i0, i0 + k); xs = xg[idx]
        w = np.ones(k)
        for a in range(k):
            for b in range(k):
                if a != b:
                    w[a] *= (x - xs[b]) / (xs[a] - xs[b])
        out[q] = np.tensordot(w, data[idx], axes=(0, 0))
    return np.moveaxis(out, 0, axis)

def cheb_coeffs_lobatto(vals, axis):
    """values at Lobatto nodes x_j = cos(pi j/n) (j = 0..n, i.e. descending) -> Chebyshev coefficients"""
    vals = np.moveaxis(vals, axis, 0)
    n = vals.shape[0] - 1
    j = np.arange(n + 1)
    T = np.cos(np.outer(np.arange(n + 1), np.pi * j / n))       # T_k(x_j)
    w = np.ones(n + 1); w[0] = w[-1] = 0.5
    c = (2.0 / n) * np.tensordot(T * w[None, :], vals, axes=(1, 0))
    c[0] *= 0.5; c[-1] *= 0.5
    return np.moveaxis(c, 0, axis)

def fit2(Z, Dt, Ds, ua=-10.0, ub=-1.1, va=0.5, vb=3.5):
    ch = S.Chart(ua, ub, va, vb)
    u, v, x = Z['u'], Z['v'], Z['x']
    xi = np.arcsinh((u + 1) / ch.a)
    tq = np.cos(np.pi * np.arange(Dt + 1) / Dt); sq = np.cos(np.pi * np.arange(Ds + 1) / Ds)
    xiq = ch.xa + (tq + 1) * ch.h; vq = (sq * (vb - va) + va + vb) / 2
    M = len(x)
    Tx = np.cos(np.outer(np.arange(M), np.arccos(x))); Txi = np.linalg.inv(Tx.T)
    C = {}
    for k in NAMES:
        A = lagrange_resample(xi, Z[k], xiq, 0)
        A = lagrange_resample(v, A, vq, 1)
        c = cheb_coeffs_lobatto(cheb_coeffs_lobatto(A, 0), 1)
        C[k] = c @ Txi.T
    return C, ch

if __name__ == '__main__':
    f264, f528 = FD.load('runs/d1_M16_264.npz'), FD.load('runs/d1_M16_528.npz')
    f132 = FD.load('runs/d1_M16_132.npz'); f24 = FD.load('runs/d1_M24_264.npz')
    sets = {'R528_264': FD.richardson(f528, f264), 'F528': f528, 'R264_132': FD.richardson(f264, f132), 'F264M24': f24}
    for tag, Z in sets.items():
        for (Dt, Ds) in ((40, 48),):
            C, ch = fit2(Z, Dt, Ds)
            np.savez('appC_%s_%d_%d.npz' % (tag, Dt, Ds), **C)
            print('written', tag, Dt, Ds, 'tail |c| (t, s):', '%.1e %.1e' % (np.abs(C['W'][-3:]).max(), np.abs(C['W'][:, -3:]).max()), flush=True)
