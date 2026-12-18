"""WP-GF test: identity of the fixed blend on the NON-residue cells of a mixed L00 batch (a chunk whose 32 cells are computed
together and only some carry a residue weight), at the jets order the letters use (cfg N).  Cells with residue: centres
bit for bit and radii no larger.  usage: mixed_test.py CHUNK"""
import sys, os, time
TREE = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpgf/fix'
sys.path[:0] = [TREE, TREE + '/gf']
import wpd as W
import numpy as np
import gffix as GF
RUN = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpdp/runs/p1A'
cfg = W.cfg_load(RUN)
import tmk as TK
TK.set_order(cfg['K'])
D = W.domain(cfg)
assert D.digest() == cfg['background']
P = W.load_level(RUN, 0)
ch = int(sys.argv[1])
ids = np.where(P['chunk'] == ch)[0]; el = P['elem'][ids]; assert (el == el[0]).all()
bg = D.bg(el[0]); boxes = P['box'][ids]; nc = len(ids)
res = GF.residue_cells(bg, boxes)[0]
print('chunk %d: %d cells, element %s, residue per cell %s' % (ch, nc, el[0].tolist(), res.tolist()), flush=True)
def jets(fixed):
    GF.install('all' if fixed else 'off')
    try:
        c0 = time.process_time(); F, _ = bg.cell_jets(boxes, cfg['N']); return F, time.process_time() - c0
    finally:
        GF.install('off')
a, ta = jets(False); b, tb = jets(True)
def percell(arr):
    arr = np.asarray(arr)
    ax = [i for i, n in enumerate(arr.shape) if n == nc]
    assert ax, arr.shape
    a0 = 1 if arr.ndim > 1 and arr.shape[1] == nc else ax[0]
    return np.moveaxis(arr, a0, 0).reshape(nc, -1)
eq = np.ones(nc, bool); ceq = np.ones(nc, bool); rle = np.ones(nc, bool)
print('field shapes', {k: (np.shape(a[k].c.c), np.shape(a[k].c.rad)) for k in list(a)[:2]})
for k in a:
    ca, cb = percell(a[k].c.c), percell(b[k].c.c); ra, rb = percell(a[k].c.rad), percell(b[k].c.rad)
    ceq &= np.all((ca == cb) | (np.isnan(ca) & np.isnan(cb)), axis=1)
    rle &= np.all(rb <= ra, axis=1)
    eq &= np.all((ra == rb), axis=1)
eq &= ceq
nr = res == 0
print('non-residue cells %d: fixed == original bit for bit on %d' % (nr.sum(), (eq & nr).sum()))
print('residue cells %d: centres bit for bit on %d, every radius <= original on %d, radii differ on %d' % (
    (~nr).sum(), (ceq & ~nr).sum(), (rle & ~nr).sum(), (~eq & ~nr).sum()))
print('RESULT %s; jets N=%d: %.1f CPU-s original, %.1f fixed; VmHWM %d MB' % (
    'PASS' if (eq | ~nr).all() and (ceq & rle).all() and (~eq & ~nr).sum() > 0 else 'FAIL', cfg['N'], ta, tb, W.vmhwm()))
