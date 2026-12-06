import sys, time, numpy as np
sys.path.insert(0, '../g0')
import cells as CL, rhat as RH
bg = CL.Background(1)
n = int(sys.argv[1]) if len(sys.argv) > 1 else 8
hw = 2.0 ** -9
tc = -0.6 + 2 * hw * np.arange(n); sc = -0.3 + 2 * hw * np.arange(n); xc = 0.2 + 2 * hw * np.arange(n)
tc, sc, xc = CL.snap(tc), CL.snap(sc), CL.snap(xc)
I = lambda c: [(float(a - hw), float(a + hw)) for a in c]
t0 = time.time()
F, (Ut, Vt, Xt) = CL.cell_jets_tm_tp(bg, I(tc), I(sc), I(xc), 2)
t1 = time.time()
up, lw = RH.rnorm(F, Xt, Ut)
t2 = time.time()
print('TP cells %d: jets %.2fs (%.2f ms/cell), rnorm %.2fs; rel width med %.3g max %.3g' % (n ** 3, t1 - t0, 1e3 * (t1 - t0) / n ** 3, t2 - t1, np.median((up - lw) / up), np.max((up - lw) / up)))
T, S, X = np.meshgrid(tc, sc, xc, indexing='ij')
C = np.stack([T.ravel(), S.ravel(), X.ravel()], 1)
cells = np.stack([C - hw, C + hw], 2)
F2, (U2, V2, X2) = CL.cell_jets_tm(bg, cells[:64], 2)
up2, lw2 = RH.rnorm(F2, X2, U2)
print('same cells via cell lists: max |up - up_tp| / up = %.2e' % np.max(np.abs(up2 - up.ravel()[:64]) / up2))
