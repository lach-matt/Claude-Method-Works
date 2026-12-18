"""SCOPE-P: the store leaves under G's lead cells on the store hybrid (gconc_1A.json 'hyb' lead slabs), with each leaf's
chunk, whether written, and k3 at s_b against the run's threshold.  Read only; prints JSON.
usage: glead.py GCONC.json STORE NLEAD"""
import sys, os, json
sys.dont_write_bytecode = True
W = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scopep/w'
sys.path.insert(0, W + '/prov')
import numpy as np
import storeprov as SP

G = json.load(open(sys.argv[1])); run = sys.argv[2]; n = int(sys.argv[3])
St = SP.Store(run, '1A')
L0 = np.load(os.path.join(run, 'levels', 'L00.npz'))
cfg = json.load(open(os.path.join(run, 'config.json')))
thr = float(cfg['threshold']['1A']) if isinstance(cfg.get('threshold'), dict) else 21332.03333
written = {int(f[1:6]) for f in os.listdir(os.path.join(run, 'store', 'L00')) if f.endswith('.npz.sha256')}
out = {}
for part in ('hyb', 'ref'):
    for face in ('o', 'i'):
        rows = []
        for L in G[part][face]['lead'][:n]:
            u0, u1, v0, v1 = L['box']
            Q = St.from_uv(u0, u1, v0, v1, -1.0, 1.0)
            lv = []
            if Q is not None:
                _, kept = St._kept(Q)
                for k in kept:
                    lev, idx = int(St.c_lev[k]), int(St.c_idx[k]); c = int(L0['chunk'][idx]) if lev == 0 else None
                    try:
                        k3 = St.value_at(lev, idx, 'let:k3_1A')[0]
                    except Exception as e:
                        k3 = 'n/a'
                    lv.append(dict(leaf='L%d/%d' % (lev, idx), elem=[int(z) for z in St.c_elem[k]], chunk=c,
                                   written=c in written, k3=k3, hot=isinstance(k3, float) and k3 >= thr,
                                   box=np.asarray(St.c_box[k]).tolist()))
            rows.append(dict(slab=L['slab'], share=L['share'], log10_Mk=L['log10_Mk'], cell_box=L['box'], depth=L['depth'],
                             leaves=lv))
        out[part + '_' + face] = rows
print(json.dumps(out, default=str))
