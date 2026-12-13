"""SCOPE-P: F's per-query-cell W on the store hybrid, split by whether the cell's leaves are served (written) or hot.
usage: fbq.py OUTDIR STORE"""
import sys, os, json
sys.dont_write_bytecode = True
W = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scopep/w'
sys.path.insert(0, W + '/prov'); sys.path.append(W + '/cons/wpf/g0')
import numpy as np
import storeprov as SP
import sources as S0
z = np.load(os.path.join(sys.argv[1], 'fbind_cover.npz')); run = sys.argv[2]
St = SP.Store(run, '1A'); ch = S0.Chart(-10.0, -1.1, 0.5, 3.5)
L0 = np.load(os.path.join(run, 'levels', 'L00.npz')); thr = float(json.load(open(os.path.join(run, 'config.json')))['threshold']['1A'])
written = {int(f[1:6]) for f in os.listdir(os.path.join(run, 'store', 'L00')) if f.endswith('.npz.sha256')}
qb, wq = z['qboxes'], np.log10(z['Wq'])
cls = []
for bx in qb:
    Q = St.from_chart(ch, bx[0, 0], bx[0, 1], bx[1, 0], bx[1, 1], bx[2, 0], bx[2, 1])
    ks = St._kept(Q)[1] if Q is not None else []
    cs = [int(L0['chunk'][int(St.c_idx[k])]) for k in ks]
    w = [c in written for c in cs]
    cls.append('all' if w and all(w) else ('none' if not any(w) else 'some'))
cls = np.array(cls)
out = dict(n=len(qb), W=float(wq.max()))
for c in ('all', 'some', 'none'):
    m = cls == c
    out[c] = dict(n=int(m.sum()), Wmax=float(wq[m].max()) if m.any() else None)
print(json.dumps(out))
