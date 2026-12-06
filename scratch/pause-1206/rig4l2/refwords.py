"""RIG-LIE: lie5c's complex word values (the val_che.py reference) as a function of the background jets, so that the
float conditioning of the reference can be measured by perturbing its input (pert_ref.py)."""
import numpy as np
import lie5 as L5, lie5c as LC


def ref_words(F, Uf, Xf, N):
    B = LC.Background(F, Uf, Xf, N); P = B.P
    cf = B.cfields(); GC = B.ten(B.G)
    ref = {}
    def hn(T_): return B.hnorm(T_)
    pis = [LC.lie(Y, GC) for Y in cf]
    WORDS1 = [(z, ()) for z in range(5)] + [(z, (y,)) for z in range(5) for y in range(5)]
    WORDS2 = [(z, (y1, y2)) for z in (0, 1, 3) for y1 in range(5) for y2 in range(5)]
    for z in range(5):
        p = pis[z]; g1 = B.gprime(p); g2 = B.cov(g1)
        ref[('P', z, ())] = hn(p); ref[('G1', z, ())] = hn(g1); ref[('G2', z, ())] = hn(g2)
        for y in range(5):
            lp = LC.lie(cf[y], p); lg1 = LC.lie(cf[y], g1)
            ref[('P', z, (y,))] = hn(lp); ref[('G1', z, (y,))] = hn(lg1); ref[('G2', z, (y,))] = hn(LC.lie(cf[y], g2))
            ref[('G3', z, (y,))] = hn(B.cov(lg1))
            if z in (0, 1, 3):
                for y1 in range(5):
                    ref[('P', z, (y1, y))] = hn(LC.lie(cf[y1], lp))
                    if N >= 5:
                        l2 = LC.lie(cf[y1], lg1)
                        ref[('G1', z, (y1, y))] = hn(l2); ref[('G3', z, (y1, y))] = hn(B.cov(l2))
    Rr = B.riemann_c(); ref[('R', 0, ())] = hn(Rr)
    for y in range(5):
        l1 = LC.lie(cf[y], Rr); ref[('R', 0, (y,))] = hn(l1)
        for y1 in range(5):
            l2 = LC.lie(cf[y1], l1); ref[('R', 0, (y1, y))] = hn(l2)
            if N >= 5 and y1 in (0, 1):
                for y0 in range(5):
                    ref[('R', 0, (y0, y1, y))] = hn(LC.lie(cf[y0], l2))
    # H': |(L^w pi^{##})^{11}| in the k-orthonormal frame
    Gi = B.Gi.a
    def raise2(T_):
        n = T_.n; K = L5.KN(n); a = T_.a
        t1 = np.zeros_like(a)
        for c_ in range(5):
            for r_ in range(5):
                if np.any(Gi[:, r_, c_]):
                    t1[:, r_] += LC.jmul(Gi[:K, r_, c_], list(range(K)), a[:, c_:c_ + 1], n)[:, 0]
        t2 = np.zeros_like(a)
        for c_ in range(5):
            for r_ in range(5):
                if np.any(Gi[:, r_, c_]):
                    t2[:, :, r_] += LC.jmul(Gi[:K, r_, c_], list(range(K)), t1[:, :, c_:c_ + 1], n)[:, :, 0]
        return LC.Ten(t2, n, 'uu', T_.m)
    for z in range(5):
        pu = raise2(pis[z]); ref[('H', z, ())] = np.abs(B.frame_vals(pu)[1, 1])
        for y in range(5):
            l1 = LC.lie(cf[y], pu); ref[('H', z, (y,))] = np.abs(B.frame_vals(l1)[1, 1])
            if z in (0, 1):
                for y1 in range(5):
                    ref[('H', z, (y1, y))] = np.abs(B.frame_vals(LC.lie(cf[y1], l1))[1, 1])
    return ref
