import sys, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import prodbg as PB
from prodbg import TK, BJ
D = PB.HERE + '/tB2'
t0 = time.process_time()
case = PB.Case(D + '/case.txt', PB.HERE + '/tB2.cfg', '1A', digests=D + '/digests.txt')
print('parsed, digests agree', case.case_sha[:16], 'cpu', time.process_time() - t0)
print('param digest', case.cfg['digest'])
for k, E in sorted(case.el.items()):
    print(k, {q: str(v) for q, v in E.items()})
TK.set_order(3)
for (i, j) in [(1, 1), (2, 2), (1, 2), (2, 1)]:
    bg = case.bg(i, j)
    (ta, tb), (sa, sb) = bg.use_box_chart()
    print('element', (i, j), 'use box in chart t', ta, tb, 's', sa, sb)
    g = 2.0 ** -24
    # three cells: one interior, one on the xi-strip, one on the v-strip
    tc = [ta + 0.3 * (tb - ta), tb - 0.02, ta + 0.5 * (tb - ta)]
    sc = [sa + 0.3 * (sb - sa), sa + 0.4 * (sb - sa), sb - 0.02 if j == 1 else sa + 0.01]
    cells = []
    for q in range(3):
        t_ = round(tc[q] / g) * g; s_ = round(sc[q] / g) * g
        cells.append([[t_ - 2 ** -6, t_ + 2 ** -6], [s_ - 2 ** -5, s_ + 2 ** -5], [-0.25, -0.125]])
    cells = np.array(cells)
    t1 = time.process_time()
    F, (Ut, Vt, X) = bg.cell_jets(cells, 3)
    print('  cell_jets cpu %.2f s' % (time.process_time() - t1), bg.diag)
    for k in PB.FIELDS:
        b = F[k].c[0].to_ball()
        print('  %s: val mid %s rad %s' % (k, np.array2string(b.mid, precision=6), np.array2string(b.rad, precision=2)))
