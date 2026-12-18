"""containment of the independent float (ffloat, FLOAT) by a cpfmod2 sidecar on a provisional store: per cell, the float
at the centre and the eight corners (a corner on the axis x = +-1 taken 2^-16 inside it, where the float is reliable:
WP-CPF sec. 3) for every m the cell computed; each Q_raw must lie above every float value of its cell.
usage: floatcheck.py RUN NAME OUT.json [MAXCELLS] [SEL]   (SEL: "L01:0,4;L00:937" picks cells by level and id; the result is
written after every cell)"""
import sys, os, json, glob, itertools, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'code'))
import numpy as np
import ffloat
run, name, out = sys.argv[1:4]
maxc = int(sys.argv[4]) if len(sys.argv) > 4 else 10 ** 9
SEL = {}
if len(sys.argv) > 5:
    for part in sys.argv[5].split(';'):
        lv, ids = part.split(':'); SEL[lv] = {int(v) for v in ids.split(',')}
cfg = json.load(open(os.path.join(run, 'config.json')))
assert cfg['mode'] == 'prov'
seed = int(cfg['seed'])
res = dict(run=run, name=name, seed=seed, cells=[], checks=0, fails=0)
c0 = time.process_time()
n = 0
for f in sorted(glob.glob(os.path.join(run, 'store', 'L??', 'c?????.%s.npz' % name))):
    E = np.load(f); Z = np.load(f.replace('.%s.npz' % name, '.npz'))
    for i, cid in enumerate(E['id'].tolist()):
        if n >= maxc:
            break
        lv = f.split('/store/')[1][:3]
        if SEL and cid not in SEL.get(lv, ()):
            continue
        mh = int(E['cpf_mhere'][i])
        if mh < 0:
            continue
        b = Z['box'][i]
        P = [tuple(0.5 * (b[:, 0] + b[:, 1]))] + list(itertools.product(*[(lo, hi) for lo, hi in b]))
        P = [(t, s, min(max(x, -1 + 2.0 ** -16), 1 - 2.0 ** -16)) for t, s, x in P]
        fl = ffloat.point_F(seed, P, mh)
        r = dict(chunk=f.split('/store/')[1][:10], id=cid, mhere=mh, checks=0, fails=[], min_ratio=np.inf)
        for q in [q for q in E.files if q.endswith('_raw')]:
            nm = q[:-4]
            if nm.startswith('FY'):
                continue
            if int(nm.split('_')[1]) > mh:
                continue
            U = float(E[q][i])
            for ip in range(len(P)):
                v = fl['%d_0' % ip].get(nm)
                if v is None:
                    continue
                r['checks'] += 1
                r['min_ratio'] = min(r['min_ratio'], U / v if v > 0 else np.inf)
                if not U >= v:
                    r['fails'].append((nm, ip, U, v))
        res['checks'] += r['checks']; res['fails'] += len(r['fails'])
        res['cells'].append(r); n += 1
        res['cpu'] = time.process_time() - c0
        json.dump(res, open(out, 'w'), indent=1, default=float)
        print('%s id %d m<=%d: %d checks, %d fail, smallest U/float %.6f' % (r['chunk'], cid, mh, r['checks'], len(r['fails']), r['min_ratio']), flush=True)
res['cpu'] = time.process_time() - c0
json.dump(res, open(out, 'w'), indent=1, default=float)
print('checks %d fails %d cpu %.1f' % (res['checks'], res['fails'], res['cpu']))
