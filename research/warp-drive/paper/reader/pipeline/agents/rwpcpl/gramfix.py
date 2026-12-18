"""R-WP-CPL: gram_top with the off-diagonal deviation radius corrected, and a recorder comparing it with cpl's.
|Y_ki Y_kj - m_ki m_kj| <= |m_ki| r_kj + r_ki |m_kj| + r_ki r_kj; cpl.gram_top uses 2 |m_ki| r_kj + r_ki r_kj, which
equals the right bound on the diagonal but not off it."""
import numpy as np
import cpl, tmk as TK
from cpl import tein, tsum, upr, unscale, qtq_eps, top2, U

LOG = []


def gram_top_fixed(M, record=True):
    nK, n, nc = M.shape
    Mc = M.c[0]
    G = np.einsum('kip,kjp->pij', Mc, Mc)
    w, Q = np.linalg.eigh(G)
    Q = np.ascontiguousarray(Q[:, :, ::-1])
    Y = tein('kip,pij->kjp', M, Q)
    y1 = Y[:, 0]
    a = tsum(y1 * y1, 0).upper()
    if n == 1:
        return unscale(a, qtq_eps(Q))
    m = Y.c[0]; r = Y.spread()
    am = np.abs(m)
    Gm = np.einsum('kip,kjp->ijp', m, m)
    rnd = 2.0 * (nK + 1) * U * np.einsum('kip,kjp->ijp', am, am)
    rr = np.einsum('kip,kjp->ijp', r, r)
    Gr_old = TK.rup(2 * np.einsum('kip,kjp->ijp', am, r) + rr + rnd, nK + 6)
    Gr = TK.rup(np.einsum('kip,kjp->ijp', am, r) + np.einsum('kip,kjp->ijp', r, am) + rr + rnd, nK + 6)
    out = []
    for G_r in (Gr, Gr_old):
        Gabs = upr(np.abs(Gm) + G_r)
        beta = upr(np.sqrt(upr((Gabs[0, 1:] ** 2).sum(axis=0))))
        off = Gabs[1:, 1:].copy()
        for j in range(n - 1):
            off[j, j] = 0
        c = upr(upr(Gm[1:, 1:][range(n - 1), range(n - 1)] + G_r[1:, 1:][range(n - 1), range(n - 1)]) + upr(off.sum(axis=1)))
        c = c.max(axis=0)
        out.append(unscale(top2(a, c, beta), qtq_eps(Q)))
    if record:
        short = Gr - Gr_old                      # > 0 where the old radius falls short of the valid one
        rel = np.max(short / np.maximum(np.abs(Gm) + Gr, 1e-300))
        LOG.append(dict(shape=(nK, n, nc), max_short_rel=float(rel), n_short=int((short > 0).sum()),
                        lam_new=out[0].tolist(), lam_old=out[1].tolist()))
    return out[0]
