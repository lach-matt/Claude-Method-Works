"""TMK product and segsum at the shapes of a BJet product of order N on 256 cells (K = 3): CODEDIR's tmk."""
import sys, os, time, numpy as np
CODE = os.path.abspath(sys.argv[1]); HERE = os.path.dirname(os.path.abspath(__file__))
sys.path = [p for p in sys.path if os.path.abspath(p or '.') not in (HERE, os.getcwd())]; sys.path.insert(0, CODE)
import tmk as TK
TK.set_order(3); KC = TK.kc(); rng = np.random.default_rng(0)
def bench(fn, T=1.0):
    fn(); best = 1e9
    for _ in range(5):
        c0 = time.process_time(); n = 0
        while time.process_time() - c0 < T / 5: fn(); n += 1
        best = min(best, (time.process_time() - c0) / n)
    return 1e3 * best
for npair in (84, 210, 462):
    sh = (npair, 256)
    a = TK.TMK(rng.standard_normal((KC,) + sh), np.abs(rng.standard_normal(sh)) * 1e-9)
    b = TK.TMK(rng.standard_normal((KC,) + sh), np.abs(rng.standard_normal(sh)) * 1e-9)
    p = a * b
    st = np.arange(0, npair, 6); cn = np.diff(np.append(st, npair))
    print('%s npair %d: mul %.2f ms, segsum %.2f ms' % (os.path.basename(CODE), npair, bench(lambda: a * b), bench(lambda: p.segsum(st, cn))), flush=True)
