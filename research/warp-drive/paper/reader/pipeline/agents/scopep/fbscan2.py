"""SCOPE-P: the cover cells that bind F's s_u scans at s_u = 2 (the stub's choice) on the store hybrid, mapped to the
store's level-0 leaves; and where the W-binding cover cells sit.  usage: fbscan2.py OUTDIR STORE"""
import sys, os, json
sys.dont_write_bytecode = True
W = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scopep/w'
sys.path.insert(0, W + '/prov'); sys.path.append(W + '/cons/wpf/g0')
import numpy as np
import storeprov as SP
import sources as S0
d = json.load(open(os.path.join(sys.argv[1], 'fbind.json'))); z = np.load(os.path.join(sys.argv[1], 'fbind_cover.npz'))
run = sys.argv[2]; St = SP.Store(run, '1A'); ch = S0.Chart(-10.0, -1.1, 0.5, 3.5)
L0 = np.load(os.path.join(run, 'levels', 'L00.npz')); thr = float(json.load(open(os.path.join(run, 'config.json')))['threshold']['1A'])
written = {int(f[1:6]) for f in os.listdir(os.path.join(run, 'store', 'L00')) if f.endswith('.npz.sha256')}
cov = z['cover']; inP = z['inP']
out = {}
for nm in ('kdir', 'kdirL'):
    r = d['scans'][nm]['2.0']; rows = []
    for i in r['near']:
        bx = cov[i]; Q = St.from_chart(ch, bx[0, 0], bx[0, 1], bx[1, 0], bx[1, 1], bx[2, 0], bx[2, 1]); lv = []
        if Q is not None:
            for k in St._kept(Q)[1]:
                lev, idx = int(St.c_lev[k]), int(St.c_idx[k]); c = int(L0['chunk'][idx]); k3 = None
                if c in written:
                    try: k3 = St.value_at(lev, idx, 'let:k3_1A')[0]
                    except Exception: pass
                lv.append(('L%d/%d' % (lev, idx), [int(e) for e in St.c_elem[k]], c in written, k3, k3 is not None and k3 >= thr))
        rows.append(dict(cover=int(i), box=bx.tolist(), inP=bool(inP[i]), leaves=lv))
    allv = {l[0]: l for r_ in rows for l in r_['leaves']}
    out[nm] = dict(n=len(rows), argmax=r['argmax'], max=r['max'], unique_leaves=len(allv),
                   written=sum(1 for l in allv.values() if l[2]), hot=sum(1 for l in allv.values() if l[4]),
                   cells_with_hot=sum(1 for r_ in rows if any(l[4] for l in r_['leaves'])),
                   cells_all_unwritten=sum(1 for r_ in rows if not any(l[2] for l in r_['leaves'])),
                   inP_false=sum(1 for r_ in rows if not r_['inP']), rows=rows[:8],
                   hot_names=sorted(k for k, l in allv.items() if l[4]))
# inP false cells: where are they (written or not)?
bad = np.nonzero(~inP)[0]
cnt = dict(n_inP_false=int(len(bad)))
samp = bad[np.linspace(0, len(bad) - 1, min(200, len(bad))).astype(int)]
wr = 0; hot = 0; unw = 0
for i in samp:
    bx = cov[i]; Q = St.from_chart(ch, bx[0, 0], bx[0, 1], bx[1, 0], bx[1, 1], bx[2, 0], bx[2, 1])
    ks = St._kept(Q)[1] if Q is not None else []
    cs = [int(L0['chunk'][int(St.c_idx[k])]) for k in ks]
    if cs and all(c in written for c in cs): wr += 1
    elif not any(c in written for c in cs): unw += 1
cnt.update(sample=len(samp), all_written=wr, all_unwritten=unw)
out['inP_false'] = cnt
print(json.dumps(out, default=str))
