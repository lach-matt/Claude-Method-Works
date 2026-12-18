"""R-WP-GF check 1: one failed L00 letter cell through wpd.letters_cells (v1 wpd.py's own route, N 5, words full) with
the original blend and then with gffix.install('all'); against the stored chunk value (read only)."""
import sys, os, json, time
R = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpgf'
sys.path.insert(0, R + '/tree'); sys.path.append(R + '/tree_gf/gf')
import numpy as np
import wpd as W
import gffix as GF
cid = int(sys.argv[1]); modes = sys.argv[2:] or ['orig', 'fix']
cfg = W.cfg_load(R + '/srun')
import tmk as TK
TK.set_order(cfg['K'])
D = W.domain(cfg); assert D.digest() == cfg['background']
P = W.load_level(R + '/srun', 0); box = P['box'][cid:cid + 1]; el = P['elem'][cid]
ch = int(P['chunk'][cid])
Z = np.load(R + '/../wpdp/runs/p1A/store/L00/c%05d.npz' % ch); q = int(np.nonzero(Z['id'] == cid)[0][0])
print('cell %d element %s chunk %d pos %d box %s; stored k3 %r failed %s' % (cid, el.tolist(), ch, q, box[0].tolist(), float(Z['k3_1A'][q]), not np.isfinite(Z['L1_raw'][q])))
bg = D.bg(el)
for mode in modes:
    GF.install('all' if mode == 'fix' else 'off')
    t0 = time.process_time()
    lt, f = W.letters_cells(bg, box, cfg['N'], cfg['words'], print)
    arr = {'L%d' % (i + 1): np.asarray(lt['L'][i], float) for i in range(3)}
    arr.update({'LR%d' % i: np.asarray(lt['LR'][i], float) for i in range(4)}); arr.update({'H%d' % i: np.asarray(lt['H'][i], float) for i in range(3)})
    k3, ps, pn = W.k3_case(cfg['case'], arr)
    print('[%s] failed %d, k3 %r, %.1f CPU-s; letters %s' % (mode, f, float(k3[0]), time.process_time() - t0, {k: '%.6g' % float(v[0]) for k, v in arr.items()}))
    print('      stored raw letters %s' % {k: '%.6g' % float(Z[k + '_raw'][q]) for k in arr})
GF.install('off')
