import sys, math, numpy as np
sys.path.insert(0, '.')
import phic as PH
tot = {}
for lay in ('A', 'S1', 'S2'):
    for i in range(len(PH.LAY[lay]['use'])):
        for j in range(2):
            g = PH.element_grid(lay, i, j); c = PH.element_cells(lay, i, j, *g)
            xa, xb = PH.LAY[lay]['use'][i]; va, vb = PH.VUSE[j]
            ta, tb = PH.xi_to_t(xa), PH.xi_to_t(xb); sa, sb = PH.v_to_s(va), PH.v_to_s(vb)
            hw = 0.5 * (c[:, :, 1] - c[:, :, 0])
            # contiguity
            tg = np.unique(c[:, 0, :]); sg = np.unique(c[:, 1, :]); xg = np.unique(c[:, 2, :])
            cont = all(np.all(np.unique(c[:, d, 0])[1:] == np.unique(c[:, d, 1])[:-1]) for d in range(3))
            print(lay, i, j, 'grid', g, 'cells', len(c), 'cover t', c[:, 0, 0].min() <= ta, c[:, 0, 1].max() >= tb,
                  's', c[:, 1, 0].min() <= sa, c[:, 1, 1].max() >= sb, 'x', c[:, 2, 0].min(), c[:, 2, 1].max(), 'contig', cont,
                  'max hw', hw.max(axis=0).tolist(), 'margins t %.2e %.2e s %.2e %.2e' % (ta - c[:, 0, 0].min(), c[:, 0, 1].max() - tb, sa - c[:, 1, 0].min(), c[:, 1, 1].max() - sb),
                  'use xi', (round(xa, 5), round(xb, 5)), 'v', (round(va, 4), round(vb, 4)))
            tot[lay] = tot.get(lay, 0) + len(c)
print(tot, 'seed1', tot['A'] + tot['S1'], 'seed2', tot['A'] + tot['S2'])
