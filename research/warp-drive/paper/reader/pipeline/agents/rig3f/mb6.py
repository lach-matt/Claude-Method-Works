import time, numpy as np, tmk as TK
def bench(fn, T=0.6):
    fn(); best = 1e9
    for _ in range(5):
        c0 = time.process_time(); n = 0
        while time.process_time() - c0 < T / 5: fn(); n += 1
        best = min(best, (time.process_time() - c0) / n)
    return 1e3 * best
def madd(ac, bc, f):
    out = np.empty(ac.shape); tmp = np.empty(ac.shape[1:])
    np.multiply(ac[0], bc[0], out=out[0])
    for q in range(1, f.KC):
        I, J = f.PI[q], f.PJ[q]
        o = out[q]
        np.multiply(ac[I[0]], bc[J[0]], out=o)
        for t in range(1, len(I)):
            np.multiply(ac[I[t]], bc[J[t]], out=tmp); o += tmp
    return out
for K in (3, 4):
    TK.set_order(K); f = TK._ft(K)
    rng = np.random.default_rng(0)
    for n in (1024, 2048, 8192, 53760, 118272):
        ac = rng.standard_normal((f.KC, n)); bc = rng.standard_normal((f.KC, n))
        t1 = bench(lambda: TK._cmul(ac, bc, f)); t2 = bench(lambda: madd(ac, bc, f))
        print('K %d n %6d: einsum loop %.3f ms, multiply-add %.3f ms, diff %.1e' % (K, n, t1, t2, np.abs(TK._cmul(ac, bc, f) - madd(ac, bc, f)).max()), flush=True)
