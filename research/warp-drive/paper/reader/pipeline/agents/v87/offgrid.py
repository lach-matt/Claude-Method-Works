"""|f_ll| of the printed approximants on a fine grid of the whole region Pi = [-1,1]^2 x [-x1, x1], x1 = cos(pi/32),
by the closed form (float64), to see whether the bound over G would also bound the residual off G."""
import sys, pickle
import numpy as np
C = pickle.load(open(sys.argv[1], "rb"))

def chebmat(n, pts):
    m = len(pts); T = np.zeros((m, n + 1)); D = np.zeros((m, n + 1)); DD = np.zeros((m, n + 1))
    T[:, 0] = 1; T[:, 1] = pts; D[:, 1] = 1
    for k in range(1, n):
        T[:, k + 1] = 2 * pts * T[:, k] - T[:, k - 1]
        D[:, k + 1] = 2 * T[:, k] + 2 * pts * D[:, k] - D[:, k - 1]
        DD[:, k + 1] = 4 * D[:, k] + 2 * pts * DD[:, k] - DD[:, k - 1]
    return [T, D, DD]

def fll(kind, tt, ss, xx):
    Bt = chebmat(24, tt); Bs = chebmat(30, ss); Bx = chebmat(15, xx)
    def ev(F, b):
        co = np.array(C[kind][F], dtype=np.float64) * 1e-18
        return np.einsum('ijk,pi,qj,rk->pqr', co, Bt[0], Bs[b], Bx[0], optimize=True)
    R, Rs, Rss = ev("R", 0), ev("R", 1), ev("R", 2)
    Ws, ms, ns = ev("W", 1), ev("m", 1), ev("n", 1)
    k = 40 / 21; x = xx[None, None, :]
    Rv, Rvv, Wv, mv, nv = k * Rs, k * k * Rss, k * Ws, k * ms, k * ns
    Pv = (2 * (1 + x) * mv - (1 - x) * nv) / 3; Qv = (2 * (1 - x) * nv - (1 + x) * mv) / 3
    return R ** 4 / np.sqrt(72) * (-(3 / R) * (Rvv - 2 * Wv * Rv) - (Pv ** 2 + Qv ** 2 + (Pv + Qv) ** 2))

x1 = np.cos(np.pi / 32)
for kind in ("first", "second"):
    tt = np.linspace(-1, 1, 241); ss = np.linspace(-1, 1, 241); xx = np.linspace(-x1, x1, 481)
    f = fll(kind, tt, ss, xx)
    i = np.unravel_index(np.argmax(np.abs(f)), f.shape)
    print("%s kind: max |f_ll| on the fine grid of Pi = %.6e at t=%.4f s=%.4f x=%.4f" % (kind, abs(f[i]), tt[i[0]], ss[i[1]], xx[i[2]]))
    # restricted to the hull of G in (t, s): [-23/24, 23/24]^2
    mt = np.abs(tt) <= 23 / 24 + 1e-12; ms_ = np.abs(ss) <= 23 / 24 + 1e-12
    g = np.abs(f[np.ix_(mt, ms_, np.ones(len(xx), bool))])
    j = np.unravel_index(np.argmax(g), g.shape)
    print("   on [-23/24,23/24]^2 x [-x1,x1]: max |f_ll| = %.6e at t=%.4f s=%.4f x=%.4f" %
          (g[j], tt[mt][j[0]], ss[ms_][j[1]], xx[j[2]]))
    # along the line through the worst grid point: t = -23/24, s = 23/24, x free
    fl = fll(kind, np.array([-23 / 24]), np.array([23 / 24]), np.linspace(-x1, x1, 4001))[0, 0]
    jj = np.argmax(np.abs(fl))
    print("   on the segment t=-23/24, s=23/24: max |f_ll| = %.6e at x=%.5f" % (abs(fl[jj]), np.linspace(-x1, x1, 4001)[jj]))
