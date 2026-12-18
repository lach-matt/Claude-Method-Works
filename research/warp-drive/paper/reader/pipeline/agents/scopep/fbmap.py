"""SCOPE-P: map what decides F's W (fbind.json, fbind_cover.npz from scopep_bind.py) to the store's level-0 leaves.
Categories: Q = the query cells within 0.05 decades of W (their own leaves); T = the cover cells attaining the face-table
entries those cells read (FT7L2, FT1L2, FTh3), and T3 = all cover cells within 0.3 decades of each such entry; S = the
cover cells within 0.3 decades of the max of each s_u scan at the chosen s_u.  For each: unique leaves, written, hot
(k3 >= threshold), elements, chunks.  Read only; prints JSON.   usage: fbmap.py OUTDIR STORE"""
import sys, os, json
sys.dont_write_bytecode = True
W = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scopep/w'
sys.path.insert(0, W + '/prov'); sys.path.append(W + '/cons/wpf/g0')
import numpy as np
import storeprov as SP
import sources as S0

d = json.load(open(os.path.join(sys.argv[1], 'fbind.json'))); z = np.load(os.path.join(sys.argv[1], 'fbind_cover.npz'))
run = sys.argv[2]; St = SP.Store(run, '1A'); ch = S0.Chart(-10.0, -1.1, 0.5, 3.5)
L0 = np.load(os.path.join(run, 'levels', 'L00.npz')); cfg = json.load(open(os.path.join(run, 'config.json')))
thr = float(cfg['threshold']['1A'])
written = {int(f[1:6]) for f in os.listdir(os.path.join(run, 'store', 'L00')) if f.endswith('.npz.sha256')}
cache = {}
def leaves_of(bx):
    key = tuple(np.round(np.asarray(bx).ravel(), 15))
    if key in cache: return cache[key]
    Q = St.from_chart(ch, bx[0, 0], bx[0, 1], bx[1, 0], bx[1, 1], bx[2, 0], bx[2, 1])
    out = []
    if Q is not None:
        for k in St._kept(Q)[1]:
            out.append((int(St.c_lev[k]), int(St.c_idx[k]), tuple(int(e) for e in St.c_elem[k])))
    cache[key] = out; return out
info = {}
def leafinfo(l):
    if l in info: return info[l]
    lev, idx, el = l; c = int(L0['chunk'][idx]) if lev == 0 else None; k3 = None
    if c in written:
        try: k3 = St.value_at(lev, idx, 'let:k3_1A')[0]
        except Exception: k3 = None
    info[l] = dict(elem=el, chunk=c, written=c in written, k3=k3, hot=(k3 is not None and k3 >= thr)); return info[l]
def summ(boxes):
    L = set()
    for b in boxes: L.update(leaves_of(np.asarray(b)))
    I = [leafinfo(l) for l in L]
    return dict(n_boxes=len(boxes), leaves=len(L), written=sum(i['written'] for i in I), hot=sum(i['hot'] for i in I),
                elems=sorted({str(i['elem']) for i in I}), chunks=sorted({i['chunk'] for i in I if i['chunk'] is not None}),
                names=sorted('L%d/%d' % (l[0], l[1]) for l in L)[:400])
cov = z['cover']; res = dict(Wtop=d['Wtop'], su=d['su'], su2=d['su2'], inP=d['inP'], inL=d['inL'], errors={k: v[-300:] for k, v in d.items() if k.endswith('_error')})
if 'cells' in d:
    qb = [np.asarray(c['box']) for c in d['cells']]
    res['Q'] = summ(qb); res['Q']['log10W'] = [c['log10W'] for c in d['cells']]
    arg = {}; near = {}
    for c in d['cells']:
        for p in c['pieces']:
            for nm in ('FT7L2', 'FT1L2', 'FTh3'):
                if nm in p:
                    arg.setdefault(nm, set()).add(p[nm]['argmax']); near.setdefault(nm, set()).update(p[nm]['near'])
    res['T_check'] = [(p.get('FT7L2', {}).get('table'), p.get('FT7L2', {}).get('recomputed')) for p in d['cells'][0]['pieces']]
    for nm in arg:
        res['T_' + nm] = summ([cov[i] for i in sorted(arg[nm])]); res['T_' + nm]['cover_idx'] = sorted(arg[nm])[:50]
        res['T3_' + nm] = summ([cov[i] for i in sorted(near[nm])])
        res['T_' + nm]['boxes'] = [cov[i].tolist() for i in sorted(arg[nm])][:10]
if 'scans' in d:
    for nm, r in d['scans'].items():
        b = r['best']; s = r[repr(b)]
        res['S_' + nm] = summ([cov[i] for i in s['near']]); res['S_' + nm].update(best=b, n_near=s['n_near'], max=s['max'],
                                                                                  max_by_su=r['max_by_su'])
        if repr(2.0) in r: res['S_' + nm]['at_su2'] = dict(max=r[repr(2.0)]['max'], n_near=r[repr(2.0)]['n_near'])
print(json.dumps(res, default=str))
