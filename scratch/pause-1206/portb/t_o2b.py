import time, cProfile, pstats, numpy as np, cells as CL, tmk as TK, order2 as O2, face as FC
TK.set_order(3)
bg = CL.Background(1); dom = FC.Domain('A')
t0, t1 = dom.t_range(); bx = FC.grid_boxes(t0, t1, 8, 8, 4); may, _ = dom.flags(bx); bx = bx[may]
print(len(bx))
t = time.time()
pr = cProfile.Profile(); pr.enable()
B = O2.cell_bounds2(bg, bx)
pr.disable()
print('time %.1fs' % (time.time() - t))
pstats.Stats(pr).sort_stats('cumulative').print_stats(18)
