"""PHI-G: fraction of the cells of each 1A element (PHI-C's global widths) whose xi- or v-range meets a transition strip
(float estimate, for the cost model; tB2 has the 1A layout)."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import prodbg as PB
HERE = PB.HERE
case = PB.Case(HERE + '/tB2/case.txt', HERE + '/tB2.cfg', '1A', digests=HERE + '/tB2/digests.txt')
L = PB.LAYOUTS['1A']; V = PB.VLAY
for (i, j) in ((1, 1), (1, 2), (2, 1), (2, 2)):
    bg = case.bg(i, j); E = bg.E
    nt, ns, nxh = PB.elem_grid(bg, chart='global')
    cells = PB.elem_cells(bg, nt, ns, nxh)
    m, h, mv, hv = float(E['m']), float(E['h']), float(E['mv']), float(E['hv'])
    xlo, xhi = m + h * cells[:, 0, 0], m + h * cells[:, 0, 1]
    vlo, vhi = mv + hv * cells[:, 1, 0], mv + hv * cells[:, 1, 1]
    onx = np.zeros(len(cells), bool); onv = np.zeros(len(cells), bool)
    for c in L['c']:
        c, d = float(c), float(L['d']); onx |= (xhi > c - d) & (xlo < c + d)
    for c in V['c']:
        c, d = float(c), float(V['d']); onv |= (vhi > c - d) & (vlo < c + d)
    on = onx | onv
    print('element (%d,%d): grid %d x %d x %d, %d cells; on a xi-strip %d, on a v-strip %d, on either %d = %.1f %%' % (
        i, j, nt, ns, 2 * nxh, len(cells), onx.sum(), onv.sum(), on.sum(), 100.0 * on.sum() / len(cells)))
