import sys, json, numpy as np
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpgf/diag')
from setup import *
import prodbg as PB, hashlib
for (i, j) in ((1,1),(1,2),(2,1),(2,2)):
    bg, grid, cells, batches = gcells(i, j)
    md5 = hashlib.md5(np.ascontiguousarray(cells, dtype=float).tobytes()).hexdigest()
    st = json.load(open(RUN + '/gphi/el_%d_%d.json' % (i, j)))
    E = bg.E
    print('element', (i, j), 'grid', grid, 'ncells', len(cells), 'md5 ok', md5 == st['cells_md5'], 'nbatch', len(batches),
          'm h mv hv', E['m'], E['h'], E['mv'], E['hv'])
    print('   use box (t, s):', bg.use_box_chart())
    print('   t edges', np.unique(cells[:, 0, 0]).round(5), 'top', cells[:, 0, 1].max())
    print('   s edges', np.unique(cells[:, 1, 0]).round(5), 'top', cells[:, 1, 1].max())
    # per-cell max over k of Gmax in done batches; where are the big ones
    G = np.full(len(cells), np.nan)
    for b, r in st['done'].items():
        g = np.max([r[str(k)]['Gmax_cells'] for k in range(4)], axis=0)
        G[r['cells']] = g
    done = np.isfinite(G)
    print('   done cells', done.sum(), 'max G', np.nanmax(G))
    # aggregate by (t index, s index)
    ti = np.searchsorted(np.unique(cells[:, 0, 0]), cells[:, 0, 0]); si = np.searchsorted(np.unique(cells[:, 1, 0]), cells[:, 1, 0])
    xi = np.searchsorted(np.unique(cells[:, 2, 0]), cells[:, 2, 0])
    tab = {}
    for c in np.nonzero(done)[0]:
        tab.setdefault((ti[c], si[c]), []).append(G[c])
    for k in sorted(tab):
        v = tab[k]; print('     t%d s%d: n %d  G max %.4g min %.4g' % (k[0], k[1], len(v), max(v), min(v)))
    nb = {'1_2': 8, '2_1': 62, '2_2': 4}.get('%d_%d' % (i, j))
    if nb is not None:
        sel = batches[nb]
        print('   failing batch', nb, 'cells', sel.tolist())
        for c in sel: print('     cell', c, 't%d s%d x%d' % (ti[c], si[c], xi[c]), cells[c].tolist())
