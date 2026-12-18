"""PHI-G: the lazy block store gives the same enclosures as the in-memory case (tB2, strip and corner cells, N = 3)"""
import sys, os, shutil, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import prodbg as PB
from prodbg import TK
D = PB.HERE + '/tB2'
st = PB.HERE + '/t_lazy_store'
shutil.rmtree(st, ignore_errors=True)
c1 = PB.Case(D + '/case.txt', PB.HERE + '/tB2.cfg', '1A', digests=D + '/digests.txt')
c2 = PB.Case(D + '/case.txt', PB.HERE + '/tB2.cfg', '1A', digests=D + '/digests.txt', store=st)
assert all(b['mid'] is None for b in c2.blocks.values())
TK.set_order(3)
g = 2.0 ** -24
ok = True
for (i, j) in ((1, 1), (2, 1), (2, 2)):
    E = c1.el[(i, j)]
    L = PB.LAYOUTS['1A']; c = float(L['c'][0]); d = float(L['d'])
    t = round(((c + 0.2 * d) - float(E['m'])) / float(E['h']) / g) * g
    s = round((2.0 - float(E['mv'])) / float(E['hv']) / g) * g
    cells = np.array([[[t - 2 ** -6, t + 2 ** -6], [s - 2 ** -5, s + 2 ** -5], [x, x + 0.125]] for x in (-0.75, 0.25)])
    F1, _ = c1.bg(i, j).cell_jets(cells, 3)
    F2, _ = c2.bg(i, j).cell_jets(cells, 3)
    for f in PB.FIELDS:
        same = np.array_equal(F1[f].c.c, F2[f].c.c) and np.array_equal(F1[f].c.rad, F2[f].c.rad)
        ok &= same
    print('element (%d,%d): identical %s' % (i, j, ok), flush=True)
shutil.rmtree(st, ignore_errors=True)
print('TEST lazy store:', 'PASS' if ok else 'FAIL')
