"""R-WP-GF checks 1, 6, 10: the written L00 chunks of p1A (read only) against my residue census."""
import glob, json, os
import numpy as np
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
RUN = S + '/wpdp/runs/p1A'
C = np.load(S + '/rwpgf/out/census.npz'); res_all = C['l_res'] > 0
thr = json.load(open(RUN + '/config.json'))['threshold']['1A']
P = np.load(S + '/rwpgf/srun/levels/L00.npz')
rows = []; allc = []
for f in sorted(glob.glob(RUN + '/store/L00/c?????.npz')):
    ch = int(os.path.basename(f)[1:6]); Z = np.load(f)
    ids = Z['id']; res = res_all[ids]
    raw = np.stack([Z[q + '_raw'] for q in ['L1','L2','L3','LR0','LR1','LR2','LR3','H0','H1','H2']])
    failed = ~np.isfinite(raw).all(axis=0)
    k3 = Z['k3_1A']; may = Z['may_1A']
    hot = may & (k3 >= thr)
    m = json.loads(str(Z['meta']))
    rows.append((ch, len(ids), int(res.sum()), int(failed.sum()), int(m['failed']), int((hot & res).sum()), int((hot & ~res).sum()), int((res & (failed | hot)).sum())))
    for q in range(len(ids)):
        allc.append((ch, q, int(ids[q]), bool(res[q]), bool(failed[q]), bool(may[q]), float(k3[q]), bool(hot[q]), tuple(Z['elem'][q])))
print('chunk ncells residue failed(raw) failed(meta) hot&res hot&nonres res&(failed|hot)')
for r in rows: print(' %3d %3d %3d %3d %3d %3d %3d %3d' % r)
sup = [r[0] for r in rows if r[7] > 0]
print('qualifying (residue cell failed or hot):', sup, len(sup))
print('residue-bearing written chunks not qualifying:', [(r[0], r[2]) for r in rows if r[2] > 0 and r[7] == 0])
A = allc
nh = sum(1 for a in A if a[7]); nhr = sum(1 for a in A if a[7] and a[3]); nhn = nh - nhr
print('written cells %d, hot %d = residue %d + non-residue %d; failed %d (all residue: %s)' % (len(A), nh, nhr, nhn, sum(a[4] for a in A), all(a[3] for a in A if a[4])))
print('hot residue k3 min %.3g' % min(a[6] for a in A if a[7] and a[3]))
hn = [a for a in A if a[7] and not a[3]]
print('hot non-residue k3 range %.4g - %.4g; elements %s; chunks %s' % (min(a[6] for a in hn), max(a[6] for a in hn), sorted(set(a[8] for a in hn)), sorted(set(a[0] for a in hn))))
# residue cells that stand (in chunks not superseded), cold
stand = [a for a in A if a[3] and a[0] not in sup]
print('standing residue cells (chunks not superseded): %d, of which may %d; max k3 over may %.6g' % (len(stand), sum(a[5] for a in stand), max([a[6] for a in stand if a[5]] or [float('nan')])))
cold_nonres = [a[6] for a in A if not a[3] and a[5] and not a[7]]
print('cold non-residue cells (may): %d, max k3 %.6g; cold residue cells overall (may) max k3 %.6g' % (len(cold_nonres), max(cold_nonres), max(a[6] for a in A if a[3] and a[5] and not a[7])))
# per element max k3 of may & cold cells
for e in sorted(set(a[8] for a in A)):
    ce = [a for a in A if a[8] == e and a[5] and not a[7]]
    print('  element %s cold may cells %d max k3 %.6g (residue %d, max %.6g)' % (e, len(ce), max(a[6] for a in ce), sum(a[3] for a in ce), max([a[6] for a in ce if a[3]] or [float('nan')])))
# layout check for (1,2): block k = 9t + s at chunk 24 + k//4, position 8 (k mod 4)
el, ch_, box = P['elem'], P['chunk'], P['box']
ok = True
for side, base in (('A', 24), ('B', 36)):
    sel = np.nonzero((el[:, 0] == 1) & (el[:, 1] == 2) & ((box[:, 2, 1] <= 0) if side == 'A' else (box[:, 2, 0] >= 0)))[0]
    ts = sorted(set(box[sel, 0, 0])); ss = sorted(set(box[sel, 1, 0]))
    for q in sel:
        t = ts.index(box[q, 0, 0]); s = ss.index(box[q, 1, 0]); k = 9 * t + s
        c = int(ch_[q]); pos = int(np.nonzero(np.nonzero(ch_ == c)[0] == q)[0][0])
        if c != base + k // 4 or pos // 8 != k % 4: ok = False
    print('(1,2) side %s: %d cells, %d t x %d s, layout k=9t+s -> chunk %d+k//4, pos 8(k mod 4): %s' % (side, len(sel), len(ts), len(ss), base, ok))
fl = [a for a in A if a[4]]
print('failed cells by chunk:', {c: sum(1 for a in fl if a[0] == c) for c in sorted(set(a[0] for a in fl))})
import random; random.seed(1)
smp = random.sample(hn, 8)
print('sample of 8 hot non-residue cells (chunk, pos, id, k3, elem):', [(a[0], a[1], a[2], '%.4g' % a[6], a[8]) for a in smp])
json.dump([a[2] for a in smp], open(S + '/rwpgf/out/hot_sample_ids.json', 'w'))
