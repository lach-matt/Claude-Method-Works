"""SCOPE-P: leaves under F's query cells within D decades of W (store hybrid), for D = 0.01, 0.05, 0.1, 0.3.
usage: fbq2.py OUTDIR STORE"""
import sys, os, json
sys.dont_write_bytecode = True
W = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scopep/w'
sys.path.insert(0, W + '/prov'); sys.path.append(W + '/cons/wpf/g0')
import numpy as np
import storeprov as SP
import sources as S0
z = np.load(os.path.join(sys.argv[1], 'fbind_cover.npz')); run = sys.argv[2]
St = SP.Store(run, '1A'); ch = S0.Chart(-10.0, -1.1, 0.5, 3.5)
L0 = np.load(os.path.join(run, 'levels', 'L00.npz'))
written = {int(f[1:6]) for f in os.listdir(os.path.join(run, 'store', 'L00')) if f.endswith('.npz.sha256')}
qb, wq = z['qboxes'], np.log10(z['Wq']); out = {}
for D in (0.01, 0.05, 0.1, 0.3):
    L = set(); E = set()
    for i in np.nonzero(wq > wq.max() - D)[0]:
        bx = qb[i]; Q = St.from_chart(ch, bx[0, 0], bx[0, 1], bx[1, 0], bx[1, 1], bx[2, 0], bx[2, 1])
        for k in (St._kept(Q)[1] if Q is not None else []):
            L.add(int(St.c_idx[k])); E.add(tuple(int(e) for e in St.c_elem[k]))
    out[str(D)] = dict(cells=int((wq > wq.max() - D).sum()), leaves=len(L), written=sum(int(L0['chunk'][l]) in written for l in L),
                       elems=sorted(map(str, E)))
print(json.dumps(out))
