# R-K3-DEC census of p1A level 0 from my own sha256-checked copies (S/rk3dec/copy).  Independent of K3-DEC's tools.
# k3 recomputed from the stored (parent-intersected) letters exactly as wpd.k3_case does (k3b.k3 at k3b.case_consts('1','A'),
# non-finite -> inf), using copies of k3b.py/ball.py (md5 e1793a79 / 379625b6, the engine md5s in config.json).
# 'hot' as wpd.is_hot under 'thr' (k3 >= threshold) and cmd_refine (leaf & may_1A).  Strip: the cell's v range meets
# prodbg's VLAY blend strip [c - d, c + d] = [1.9625, 2.0375]; v = mv + hv*sigma with mv, hv the mid and half width of
# the element's VLAY box (prodbg l.339).  Writes cen.json and cen.npz.
import sys, os, json, glob, hashlib
sys.dont_write_bytecode = True
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
C = S + '/rk3dec/copy'
sys.path.insert(0, S + '/rk3dec/eng')
import numpy as np
from fractions import Fraction as Fr
import k3b as KB
QN = ['L1', 'L2', 'L3', 'LR0', 'LR1', 'LR2', 'LR3', 'H0', 'H1', 'H2']
cfg = json.load(open(C + '/config.json'))
L = cfg['lref']['1A']; THR = cfg['threshold']['1A']
SB, NU = KB.case_consts('1', 'A')
def k3of(Z):
    a = (Z['L1'], Z['L2'], Z['L3'], [Z['LR%d' % i] for i in range(4)], [Z['H%d' % i] for i in range(3)])
    with np.errstate(invalid='ignore', over='ignore'):
        up = np.array(KB.k3(*a, SB, NU)[0], float)
    up[~np.isfinite(up)] = np.inf
    return up
def sha_ok(f):
    return hashlib.sha256(open(f, 'rb').read()).hexdigest() == open(f + '.sha256').read().split()[0]
VBOX = {1: (Fr(1, 2), Fr(21231, 10000)), 2: (Fr(18769, 10000), Fr(7171, 2000))}
c_, d_ = Fr(2), Fr(3, 80)
P = np.load(C + '/levels/L00.npz')
rows = dict(chunk=[], id=[], e=[], box=[], k3=[], k3r=[], may=[], cpu=[], gf=[], wpd=[])
nchunks = 0
for f in sorted(glob.glob(C + '/store/L00/c?????.npz')):
    assert sha_ok(f), f
    Z = np.load(f); meta = json.loads(str(Z['meta'])); ids = Z['id']
    assert np.array_equal(Z['box'], P['box'][ids]) and np.array_equal(Z['elem'], P['elem'][ids])
    assert np.array_equal(Z['may_1A'], P['may_1A'][ids])
    k3r = k3of({q: Z[q] for q in QN})
    for i in range(len(ids)):
        rows['chunk'].append(meta['chunk']); rows['id'].append(int(ids[i])); rows['e'].append(tuple(int(q) for q in Z['elem'][i]))
        rows['box'].append(Z['box'][i]); rows['k3'].append(float(Z['k3_1A'][i])); rows['k3r'].append(float(k3r[i]))
        rows['may'].append(bool(Z['may_1A'][i])); rows['cpu'].append(meta['cpu_s'] / meta['ncells'])
        rows['gf'].append(str(meta.get('gf_md5'))[:8]); rows['wpd'].append(str(meta.get('wpd_md5'))[:8])
    nchunks += 1
N = len(rows['id'])
k3 = np.array(rows['k3']); k3r = np.array(rows['k3r']); may = np.array(rows['may']); E = np.array(rows['e'])
box = np.array(rows['box']); cpu = np.array(rows['cpu']); ch = np.array(rows['chunk']); ids = np.array(rows['id'])
same = (k3 == k3r)
# grid indices per element (from the full level-0 plan, so rows are fixed whatever is read)
trow = np.zeros(N, int); srow = np.zeros(N, int); xcol = np.zeros(N, int); vlo = np.zeros(N); vhi = np.zeros(N)
for e in sorted(set(map(tuple, P['elem'].tolist()))):
    m = np.all(P['elem'] == e, axis=1)
    tl = np.unique(P['box'][m, 0, 0]); sl = np.unique(P['box'][m, 1, 0]); xl = np.unique(P['box'][m, 2, 0])
    me = np.all(E == e, axis=1)
    trow[me] = np.searchsorted(tl, box[me, 0, 0]); srow[me] = np.searchsorted(sl, box[me, 1, 0]); xcol[me] = np.searchsorted(xl, box[me, 2, 0])
    lo, hi = VBOX[e[1]]; mv, hv = (lo + hi) / 2, (hi - lo) / 2
    vlo[me] = [float(mv + hv * Fr(s)) for s in box[me, 1, 0]]; vhi[me] = [float(mv + hv * Fr(s)) for s in box[me, 1, 1]]
strip = (vhi > float(c_ - d_)) & (vlo < float(c_ + d_))
side = (box[:, 2, 1] > 0).astype(int)
leaf = np.ones(N, bool)            # level 0 only: every cell is a leaf until L01 exists
hot = leaf & may & (k3 >= THR)
out = dict(nchunks=nchunks, cells=N, recomputed_equal=int(same.sum()), all_may=bool(may.all()), L=L, thr=THR,
           wpd_md5=sorted(set(rows['wpd'])), gf_md5=sorted(set(rows['gf'])), elements={})
TOLS = [0.0, 0.05, 0.08, 0.25, 0.5, 0.8, 1.0]
for e in [(1, 1), (1, 2), (2, 1), (2, 2)]:
    me = np.all(E == e, axis=1)
    nh = me & may & ~hot
    i = np.argmax(np.where(nh, k3, -1))
    d = dict(cells=int(me.sum()), chunks=sorted(set(ch[me].tolist())), hot=int((me & hot).sum()),
             hot_eq_strip=bool(np.array_equal(hot[me], strip[me] & may[me])), strip=int((me & strip).sum()),
             hot_srows=sorted(set(srow[me & hot].tolist())), strip_srows=sorted(set(srow[me & strip].tolist())),
             hot_min=float(k3[me & hot].min()) if (me & hot).any() else None, hot_max=float(k3[me & hot].max()) if (me & hot).any() else None,
             nonhot_max=float(k3[i]), argmax=dict(id=int(ids[i]), chunk=int(ch[i]), side=int(side[i]), trow=int(trow[i]), srow=int(srow[i]),
                                                xcol=int(xcol[i]), v=(vlo[i], vhi[i]), box=box[i].tolist()),
             nonhot_quant=[float(q) for q in np.percentile(k3[nh], [0, 50, 90, 99, 100])],
             trows=sorted(set(trow[me].tolist())))
    for t in TOLS:
        a = nh & (k3 > (1 + t) * L)
        d['gt_%.2f' % t] = dict(n=int(a.sum()), cpu=round(float(cpu[a].sum()), 1),
                                where=sorted(set((int(side[j]), int(trow[j]), int(srow[j])) for j in np.nonzero(a)[0])))
    out['elements'][str(e)] = d
out['totals'] = {('gt_%.2f' % t): int((may & ~hot & (k3 > (1 + t) * L)).sum()) for t in TOLS}
out['totals']['gt_1.80'] = int((may & ~hot & (k3 > 1.8 * L)).sum())
out['hot_total'] = int(hot.sum()); out['strip_total'] = int(strip.sum()); out['hot_eq_strip_all'] = bool(np.array_equal(hot, strip & may))
# R-SCOPE-P's 34: (2,1), chunks 48-59 (its copy c00000-c00059), non-hot leaves, k3 > 1.08 L at the run's constants
m21 = np.all(E == (2, 1), axis=1) & (ch >= 48) & (ch <= 59) & may & ~hot
v = np.sort(k3[m21])[::-1]
out['rscopep'] = dict(n=int(m21.sum()), gt_case=int((v > 2749.65).sum()), gt_L=int((v > L).sum()), gt_108L=int((v > 1.08 * L).sum()),
                      gt_4094=int((v > 4094).sum()), gt_5000=int((v > 5000).sum()), top40=[round(float(x), 2) for x in v[:40]],
                      thresholds_for_34=[round(float(v[34]), 2), round(float(v[33]), 2)])
json.dump(out, open(S + '/rk3dec/cen.json', 'w'), indent=1, default=str)
np.savez(S + '/rk3dec/cen.npz', k3=k3, k3r=k3r, may=may, E=E, box=box, cpu=cpu, ch=ch, ids=ids, trow=trow, srow=srow, xcol=xcol,
         vlo=vlo, vhi=vhi, strip=strip, hot=hot, side=side)
print(json.dumps({k: out[k] for k in ('nchunks', 'cells', 'recomputed_equal', 'all_may', 'wpd_md5', 'gf_md5', 'totals', 'hot_total',
                                      'strip_total', 'hot_eq_strip_all', 'rscopep')}, indent=0, default=str))
for e, d in out['elements'].items():
    print(e, json.dumps(d, default=str))
