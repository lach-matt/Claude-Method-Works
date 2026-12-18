import sys, time, numpy as np, cProfile, pstats
sys.path.insert(0, '../g0')
import cells as CL, rhat as RH
bg = CL.Background(1)
n = int(sys.argv[1]) if len(sys.argv) > 1 else 8
hw = 2.0 ** -9
# n^3 cells of half-width hw on a regular grid in the middle of D_A
tc = -0.6 + 2 * hw * np.arange(n); sc = -0.3 + 2 * hw * np.arange(n); xc = 0.2 + 2 * hw * np.arange(n)
T, S, X = np.meshgrid(tc, sc, xc, indexing='ij')
C = np.stack([T.ravel(), S.ravel(), X.ravel()], 1); C = CL.snap(C)
cells = np.stack([C - hw, C + hw], 2)
pr = cProfile.Profile(); pr.enable()
t0 = time.time()
F, (Ut, Vt, Xt) = CL.cell_jets_tm(bg, cells, 2)
t1 = time.time()
up, lw = RH.rnorm(F, Xt, Ut)
t2 = time.time()
pr.disable()
print('cells %d: jets %.2fs, rnorm %.2fs; rel width (up-lo)/up med %.3g max %.3g' % (len(cells), t1 - t0, t2 - t1, np.median((up - lw) / up), np.max((up - lw) / up)))
pstats.Stats(pr).sort_stats('cumulative').print_stats(18)
