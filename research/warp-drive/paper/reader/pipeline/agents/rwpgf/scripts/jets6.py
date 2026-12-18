"""R-WP-GF check 9 (Lambda_4): letters6's jets come through cells3.cell_jets_tmk_shared (letters6.py l.266), i.e. the
prodbg dispatcher and ProdBackground.cell_jets, which gffix patches.  One L00 cell, jets at N = 6 through that very
call, original against fixed blend: field value hulls and the largest radius over all jet coefficients."""
import sys, time
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpgf/scripts')
from common import *
import tmk as TK, prodbg as PB, cells3 as C3, gffix as GF
TK.set_order(3)
cid = int(sys.argv[1]); N = int(sys.argv[2]) if len(sys.argv) > 2 else 6
Z = np.load(SRUN + '/levels/L00.npz'); box = Z['box'][cid:cid + 1]; el = Z['elem'][cid]
bg = case().bg(int(el[0]), int(el[1]))
print('cell %d element %s box %s N %d' % (cid, el.tolist(), box[0].tolist(), N))
keep = {}
for mode in ('orig', 'fix'):
    GF.install('all' if mode == 'fix' else 'off')
    t0 = time.process_time()
    F, _ = C3.cell_jets_tmk_shared(bg, box, N)
    rads = {k: float(np.max(np.asarray(v.c.rad))) for k, v in F.items()}
    vals = {}
    for k, v in F.items():
        lo, hi = hull(v.c[0]); vals[k] = '[%.6g, %.6g]' % (lo, hi)
    print('[%s] %.1f CPU-s; largest radius per field %s' % (mode, time.process_time() - t0, {k: '%.3g' % r for k, r in rads.items()}))
    print('      value hulls %s' % vals)
    keep[mode] = {k: (np.array(v.c.c, copy=True), np.array(v.c.rad, copy=True)) for k, v in F.items()}
for k in keep['orig']:
    (c0, r0), (c1, r1) = keep['orig'][k], keep['fix'][k]
    print('  field %s: centres bit for bit %s; every radius fix <= orig %s; strictly smaller %d of %d; max radius %.3g -> %.3g' % (k, np.array_equal(c0, c1), bool(np.all(r1 <= r0)), int(np.sum(r1 < r0)), r0.size, float(np.max(r0)), float(np.max(r1))))
GF.install('off')
