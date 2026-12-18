import sys, os, time, cProfile, pstats, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cpf, cpl, tmk as TK, cells as CL, che as CH, letters as LT
TK.set_order(3)
c = np.array([-0.0625, -0.3125, -0.9375]); bx = np.array([[[ci - 2.0 ** -10, ci + 2.0 ** -10] for ci in c]] * int(sys.argv[1]))
bg = CL.Background(1)
N = 5
F, Ut, Vt, Xt, rho = cpl.jets_rho(bg, bx, 'A', N)
C = CH.Chart(F, Ut, Xt, N, side='A'); V0 = cpl.P0(C, rho); Fm, cof, g, nX2 = cpl.frame(C, V0)
Wd = LT.Words(C)
t0 = time.process_time(); O = cpf.Ops(C, Wd); print('init', time.process_time() - t0)
t0 = time.process_time(); op = O.level0(0); print('level0', time.process_time() - t0)
t0 = time.process_time(); v = cpf.compact_vals(V0, op, Fm, cof); print('vals0', time.process_time() - t0)
pr = cProfile.Profile(); pr.enable()
t0 = time.process_time(); op1 = O.step(op, 1); print('step', time.process_time() - t0)
pr.disable()
t0 = time.process_time(); v = cpf.compact_vals(V0, op1, Fm, cof); print('vals1', time.process_time() - t0)
print({k: len(t.c) for k, t in zip('PaBcG', op1)}, {k: t.N for k, t in zip('PaBcG', op1)})
pstats.Stats(pr).sort_stats('cumulative').print_stats(18)
