import sys, time, numpy as np, cProfile, pstats
import cells as CL, che as CH
bg = CL.Background(1)
xg = np.array([-0.9, -0.5, -0.2])
N = int(sys.argv[1]) if len(sys.argv) > 1 else 5
t0 = time.time()
Fj, (Ug, Vg, Xg) = CL.cell_jets(bg, [(-0.5, -0.5)], [(0.1, 0.1)], [(x, x) for x in xg], N, point=True)
Fl = {k: CH.BJet(v.c.reshape((v.c.shape[0], -1)), N) for k, v in Fj.items()}
print('jets %.2fs' % (time.time() - t0)); t0 = time.time()
C = CH.Chart(Fl, Ug.reshape(-1), Xg.reshape(-1), N, side='A', check=True)
print('chart %.2fs' % (time.time() - t0)); t0 = time.time()
G = C.christoffel(); print('christoffel %.2fs, %d comps' % (time.time() - t0, len(G.c))); t0 = time.time()
T = C.T; Z = C.field_Z(1, 1)
pT = C.lie(T, C.g); print('pi_T %.2fs %d' % (time.time() - t0, len(pT.c))); t0 = time.time()
pZ = C.lie(Z, C.g); print('pi_Z %.2fs %d' % (time.time() - t0, len(pZ.c))); t0 = time.time()
g1 = C.gprime(pT); print('G1 %.2fs %d' % (time.time() - t0, len(g1.c))); t0 = time.time()
pr = cProfile.Profile(); pr.enable()
g2 = C.cov(g1); print('G2 %.2fs %d' % (time.time() - t0, len(g2.c))); t0 = time.time()
pr.disable()
l1 = C.lie(Z, g2); print('L_Z G2 %.2fs %d' % (time.time() - t0, len(l1.c))); t0 = time.time()
R = C.riemann(); print('R %.2fs %d' % (time.time() - t0, len(R.c))); t0 = time.time()
n = C.norm2(g2); print('norm2 G2 %.2fs' % (time.time() - t0), np.sqrt(n.c[0].mid))
pstats.Stats(pr).sort_stats('cumulative').print_stats(15)
