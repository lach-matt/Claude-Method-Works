"""SCOPE-P: the store leaves under F's W-deciding chart cells.  For F's store-hybrid cells (wpfrun_s1_A_cells.npz, entry
K = entry_txtPi1L2) within D decades of the top, map each chart box to the store's coordinates (storeprov.from_chart with
PORT-B's chart, the provider's own route) and list the kept level-0 leaves meeting it: (level, idx, element, chunk), whether
its chunk is written in the copy, and its k3 at s_b (hot if >= the run's threshold).  Read only; prints JSON.
usage: fleaves.py CELLS.npz STORE D"""
import sys, os, json
sys.dont_write_bytecode = True
W = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scopep/w'
sys.path.insert(0, W + '/prov'); sys.path.append(W + '/cons/wpf/g0')
import numpy as np
import storeprov as SP
import sources as S0

K = 'entry_txtPi1L2'
b = np.load(sys.argv[1]); run = sys.argv[2]; D = float(sys.argv[3])
St = SP.Store(run, '1A')
ch = S0.Chart(-10.0, -1.1, 0.5, 3.5)
L0 = np.load(os.path.join(run, 'levels', 'L00.npz'))
cfg = json.load(open(os.path.join(run, 'config.json')))
thr = float(cfg['threshold']['1A']) if isinstance(cfg.get('threshold'), dict) else 21332.03333
written = {int(f[1:6]) for f in os.listdir(os.path.join(run, 'store', 'L00')) if f.endswith('.npz.sha256')}
y = np.asarray(b[K], float); ly = np.log10(y); top = ly.max()
sel = np.nonzero(ly > top - D)[0]; sel = sel[np.argsort(-ly[sel])]
rows = []; leaves = {}
for i in sel:
    bx = b['boxes'][i]
    Q = St.from_chart(ch, bx[0, 0], bx[0, 1], bx[1, 0], bx[1, 1], bx[2, 0], bx[2, 1])
    if Q is None:
        rows.append(dict(cell=int(i), dec=float(top - ly[i]), leaves=[])); continue
    cand, kept = St._kept(Q)
    names = []
    for k in kept:
        lev, idx = int(St.c_lev[k]), int(St.c_idx[k])
        c = int(L0['chunk'][idx]) if lev == 0 else None
        key = (lev, idx)
        names.append(key)
        if key not in leaves:
            k3 = None
            if c in written:
                try:
                    v = St.value_at(lev, idx, 'let:k3_1A')[0]
                    k3 = float(v)
                except Exception as e:
                    k3 = 'n/a: %s' % type(e).__name__
            leaves[key] = dict(level=lev, idx=idx, elem=[int(z) for z in St.c_elem[k]], chunk=c, written=c in written,
                               box=St.c_box[k].tolist(), k3=k3, n_cells=0)
        leaves[key]['n_cells'] += 1
    rows.append(dict(cell=int(i), dec=float(top - ly[i]), chart_box=bx.tolist(), leaves=['L%d/%d' % kk for kk in names]))
summ = dict(D=D, cells=len(sel), unique_leaves=len(leaves), written=sum(1 for v in leaves.values() if v['written']),
            hot=sum(1 for v in leaves.values() if isinstance(v['k3'], float) and v['k3'] >= thr),
            chunks=sorted({v['chunk'] for v in leaves.values() if v['chunk'] is not None}),
            elems=sorted({tuple(v['elem']) for v in leaves.values()}))
print(json.dumps(dict(summary=summ, cells=rows, leaves={'L%d/%d' % k: v for k, v in sorted(leaves.items())}), default=str))
