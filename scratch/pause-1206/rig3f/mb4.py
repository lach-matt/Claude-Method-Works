import time, numpy as np, tmk as TK
def bench(fn, T=0.4):
    fn(); best = 1e9
    for _ in range(5):
        c0 = time.process_time(); n = 0
        while time.process_time() - c0 < T / 5: fn(); n += 1
        best = min(best, (time.process_time() - c0) / n)
    return 1e6 * best
for K in (3, 4, 5):
    TK.set_order(K); f = TK._ft(K)
    PIa = np.concatenate(f.PI); PJa = np.concatenate(f.PJ)
    q_of = np.concatenate([[q] * len(p) for q, p in enumerate(f.PI)])
    Sm = np.zeros((f.KC, len(PIa))); Sm[q_of, np.arange(len(PIa))] = 1.0
    def mm(ac, bc):
        sh = ac.shape
        p = ac.reshape(sh[0], -1)[PIa] * bc.reshape(sh[0], -1)[PJa]
        return (Sm @ p).reshape(sh)
    rng = np.random.default_rng(0)
    for S in ((24,), (192,), (384,), (640,)):
        ac = rng.standard_normal((f.KC,) + S); bc = rng.standard_normal((f.KC,) + S)
        t1 = bench(lambda: TK._cmul(ac, bc, f)); t2 = bench(lambda: mm(ac, bc))
        print('K %d S %-12s loop %8.1f us   gather+matmul %8.1f us   diff %.1e' % (K, S, t1, t2, np.abs(TK._cmul(ac, bc, f) - mm(ac, bc)).max()))
