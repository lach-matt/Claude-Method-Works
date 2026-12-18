"""per element: which cells of the G^Phi cover and of the L00 letters cells carry a neighbour whose weight is
identically zero on the cell but whose Taylor model is not exactly zero (gffix.residue_cells; partition only)."""
import sys, time
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpgf/diag')
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpgf/fix/gf')
from setup import *
import tmk as TK
TK.set_order(3)
import gffix as GF
Z = np.load(RUN + '/levels/L00.npz')
out = {}
for (i, j) in [(1, 1), (1, 2), (2, 1), (2, 2)]:
    t0 = time.process_time()
    bg, grid, cells, batches = gcells(i, j)
    r = np.zeros(len(cells), int); g = np.zeros(len(cells), int)
    for p in range(0, len(cells), 216):
        a, b, _ = GF.residue_cells(bg, cells[p:p + 216]); r[p:p + 216] = a; g[p:p + 216] = b
    bres = [int((r[np.asarray(bt)] > 0).any()) for bt in batches]
    print('element (%d,%d) G^Phi cover: %d cells, %d with a residue neighbour, %d with a genuine one; batches with residue %d of %d'
          % (i, j, len(cells), int((r > 0).sum()), int((g > 0).sum()), sum(bres), len(batches)), flush=True)
    print('   batches with residue:', [k for k, q in enumerate(bres) if q])
    sel = np.nonzero((Z['elem'][:, 0] == i) & (Z['elem'][:, 1] == j))[0]
    bx = Z['box'][sel]
    rl = np.zeros(len(sel), int); gl = np.zeros(len(sel), int)
    for p in range(0, len(sel), 240):
        a, b, _ = GF.residue_cells(bg, bx[p:p + 240]); rl[p:p + 240] = a; gl[p:p + 240] = b
    ch = Z['chunk'][sel]
    cres = sorted(set(int(c) for c in ch[rl > 0]))
    print('   L00: %d cells, %d with residue, %d with genuine; chunks with residue (%d): %s' % (len(sel), int((rl > 0).sum()),
          int((gl > 0).sum()), len(cres), cres))
    print('   %.1f CPU-s' % (time.process_time() - t0), flush=True)
    out['g_%d%d' % (i, j)] = r; out['gg_%d%d' % (i, j)] = g; out['l_%d%d' % (i, j)] = rl; out['lg_%d%d' % (i, j)] = gl
    out['lid_%d%d' % (i, j)] = sel; out['bres_%d%d' % (i, j)] = np.array(bres)
np.savez('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpgf/diag/d5_residue.npz', **out)
