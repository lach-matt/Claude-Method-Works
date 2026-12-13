"""R-WP-GF check 4 / 7 / 11: one G^Phi batch of element (I, J) recomputed exactly as prodbg.gphi_element_prod does it
(PH.gphi_cells(bg, cells[sel], h_down, hv_down, mu 1.0, kmax 3, 0, K 3, 'tm', nb 4)), under MODE orig or fix
(gffix.install('all')), against the batch's record in the live checkpoint (read only).  Writes out/rerun_g_I_J_B_MODE.json."""
import sys, time, json
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpgf/scripts')
from common import *
import tmk as TK, prodbg as PB, phic as PH, gffix as GF
i, j, b, mode = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
st = json.load(open(LIVE + '/gphi/el_%d_%d.json' % (i, j)))
bg, grid, cells, batches = gcover(i, j)
import hashlib
assert hashlib.md5(np.ascontiguousarray(cells, dtype=float).tobytes()).hexdigest() == st['cells_md5'], 'cover differs from the checkpoint'
assert (st['mu'], st['kmax'], st['K'], st['nb'], st['method'], st['batch']) == (1.0, 3, 3, 4, 'tm', 8)
sel = np.asarray(batches[b])
if mode == 'fix':
    GF.install('all')
t0 = time.process_time()
out, tm = PH.gphi_cells(bg, cells[sel], bg.h_down, bg.hv_down, 1.0, 3, 0, K=3, method='tm', nb=4)
cpu = time.process_time() - t0
rec = {str(k): dict(GJ=out[k]['GJ'].max(axis=1).tolist(), Gw=float(out[k]['Gw'].max()), Gmax_cells=out[k]['Gmax'].tolist()) for k in out}
rec['cells'] = [int(c) for c in sel]; rec['cpu'] = cpu
print('element (%d,%d) batch %d cells %s mode %s: %.1f CPU-s' % (i, j, b, rec['cells'], mode, cpu))
old = st['done'].get(str(b))
for k in range(4):
    r = rec[str(k)]
    line = '  k%d Gw %.6g  max GJ %.6g  Gmax_cells %s' % (k, r['Gw'], max(r['GJ']), ['%.4g' % x for x in r['Gmax_cells']])
    if old:
        o = old[str(k)]
        same = (o['GJ'] == r['GJ'], o['Gw'] == r['Gw'], o['Gmax_cells'] == r['Gmax_cells'])
        ratio = max(r['Gmax_cells']) / max(o['Gmax_cells'])
        line += '\n      stored Gw %.6g max GJ %.6g; bit-identical GJ/Gw/Gmax_cells %s; max-cell ratio new/stored %.6g; every word new<=stored %s' % (
            o['Gw'], max(o['GJ']), same, ratio, all(a <= c for a, c in zip(r['GJ'], o['GJ'])))
    print(line)
json.dump(rec, open(R + '/out/rerun_g_%d_%d_%d_%s.json' % (i, j, b, mode), 'w'))
