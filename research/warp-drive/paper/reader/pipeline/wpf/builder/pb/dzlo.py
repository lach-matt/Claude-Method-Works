"""RIG-S3-A2: a proved LOWER bound of max_(Z in Gamma) |D Z| on cells (tier2g.py gives only the upper; its lower is 0).
max_Z |DZ| >= max(|DT|, |D K12|, |D K34|, max over the 16 orbit points of the mixed rotations of |D K|), and at an orbit point
|D K|^2 = (1/16) sum_ij c_ij <D Z_i, D Z_j> with c_ij in {0, +-1} exact (tier2g.ORBIT; K = sum_s w_s Z_s, |w_s| = 1/4), each
entry of the Gram matrix H0 enclosed (tier2g.gram0), the sum outward rounded as tier2g does for zfrK_lo."""
import numpy as np
import cells3 as C3, che as CH, tier2 as T2, tier2g as TG
from ball import U, ETA


def side_lower(C):
    lo = T2._n(C, C.cov(C.T), True)[1]
    K12 = CH.Ten('u', (0, 0), {(2,): CH.const_like(C.c_, -1.0, C.N), (3,): CH.const_like(C.c_, 1.0, C.N)}, C.N)
    K34 = CH.Ten('u', (0, 0), {(4,): CH.const_like(C.c_, 1.0, C.N)}, C.N)
    for K in (K12, K34):
        lo = np.maximum(lo, T2._n(C, C.cov(K), True)[1])
    DZs = [C.cov(C.field_Z(s1, s2)) for (s1, s2) in TG.SGN]
    H = TG.gram0(C, DZs)
    n = np.size(lo)
    Hlo = np.zeros((n, 4, 4)); Hhi = np.zeros((n, 4, 4))
    for (i, j), Fh in H.items():
        Hlo[:, i, j], Hhi[:, i, j] = TG._rng(Fh)
    iu = np.triu_indices(4, 1)
    for X in (Hlo, Hhi):
        X[:, iu[1], iu[0]] = X[:, iu[0], iu[1]]
    kl = np.full(n, -np.inf)
    for c in TG.ORBIT:
        v = np.zeros(n)
        for i in range(4):
            for j in range(4):
                if c[i, j] > 0: v = v + Hlo[:, i, j]
                elif c[i, j] < 0: v = v - Hhi[:, i, j]
        v = v / 16.0 - (16 * U) * np.sum(np.maximum(np.abs(Hlo), np.abs(Hhi)), axis=(1, 2)) / 16.0 - ETA
        kl = np.maximum(kl, v)
    dK = np.sqrt(np.maximum(kl, 0.0) * (1 - 4 * U)) * (1 - 2 * U)
    return np.maximum(lo, dK)


def lower(bg, boxes, N=1):
    F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, boxes, N)
    n = len(boxes); out = np.zeros(n)
    sideA = boxes[:, 2, 1] <= 0; sideB = boxes[:, 2, 0] >= 0
    for side, msk in (('A', sideA), ('B', sideB & ~sideA)):
        sel = np.nonzero(msk)[0]
        if len(sel) == 0: continue
        Fs = {k: CH.BJet(v.c[:, sel], N) for k, v in F.items()}
        C = CH.Chart(Fs, Ut[sel], Xt[sel], N, side=side)
        out[sel] = np.ravel(side_lower(C))
    return out
