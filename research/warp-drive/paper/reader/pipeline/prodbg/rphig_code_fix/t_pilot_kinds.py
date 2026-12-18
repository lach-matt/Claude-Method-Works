"""R-PHI-G: which cells the recipe's pilot (--batches 2, --batch 12, chart global) reaches, per tB2 element (layout 1A).
Batches are formed as gphi_element_prod forms them (prodbg.py 901-902): side A's cells in index order, then side B's."""
import numpy as np
import prodbg as PB
HERE = PB.HERE
case = PB.Case(HERE + '/tB2/case.txt', HERE + '/tB2.cfg', '1A', digests=HERE + '/tB2/digests.txt')
c1, d = -8.01, 11 / 200; cv, dv = 2.0, 3 / 80
B = 12
for (i, j), E in sorted(case.el.items()):
    bg = case.bg(i, j)
    grid = PB.elem_grid(bg, chart='global')
    cells = PB.elem_cells(bg, *grid)
    m, h, mv, hv = (float(E[k]) for k in ('m', 'h', 'mv', 'hv'))
    xl = m + h * cells[:, 0, 0]; xh = m + h * cells[:, 0, 1]; vl = mv + hv * cells[:, 1, 0]; vh = mv + hv * cells[:, 1, 1]
    ons = (xh > c1 - d) & (xl < c1 + d); onv = (vh > cv - dv) & (vl < cv + dv)
    sides = PB.PH.side_of(cells)
    batches = [ids[b0:b0 + B] for sd in ('A', 'B') for ids in [np.nonzero(sides == sd)[0]] for b0 in range(0, len(ids), B)]
    def kinds(sel):
        return dict(corner=int(np.sum(ons[sel] & onv[sel])), xi=int(np.sum(ons[sel] & ~onv[sel])),
                    v=int(np.sum(~ons[sel] & onv[sel])), interior=int(np.sum(~ons[sel] & ~onv[sel])))
    tot = kinds(np.arange(len(cells)))
    firstc = [n for n, s in enumerate(batches) if np.any(ons[s] & onv[s])]
    print('element (%d,%d): %d cells, %d batches; all %s; pilot batch 0 %s, batch 1 %s; batches meeting the corner %s'
          % (i, j, len(cells), len(batches), tot, kinds(batches[0]), kinds(batches[1]), firstc), flush=True)
