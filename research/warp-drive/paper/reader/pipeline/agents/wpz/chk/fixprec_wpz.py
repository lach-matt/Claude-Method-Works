"""WP-Z copy of R-WP-CPL fixprec.py (cpl from S/wpz/run/code, the fixed (u, v)-weight cpl.py; logs read from S/rwpcpl): the 408-row containment of WP-CPL s3.4 for the couplings, with the corrected gram_top: the enclosures recomputed
by code_fix's cpl.py on the same boxes, against the mexact maxima already in WP-CPL's precv logs (copied)"""
import sys, os, json, glob, numpy as np
R = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpcpl'; WZ = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpz/run'
sys.path.insert(0, os.path.join(WZ, 'code')); sys.path.insert(0, os.path.join(WZ, 'code', 'eng'))
import cpl, cells as CL, tmk as TK
TK.set_order(3)
worst = (1e9, None); n = 0; rows = []
for fn in sorted(glob.glob(os.path.join(R, 'logs', 'wpcpl_copy', 'precv_*.log'))):
    d = json.loads([l for l in open(fn) if l.startswith('{')][0])
    c = np.array(d['centre']); bg = CL.Background(d['seed'])
    bx = np.array([[[ci - 2.0 ** -k, ci + 2.0 ** -k] for ci in c] for k in d['ks']])
    r = cpl.cell_quantities(bg, bx, [d['case']], N=4, mmax=3, want=('M',), batch=8)
    for i, k in enumerate(d['ks']):
        for q, (e_old, f) in d['rows'][str(k)]['q'].items():
            if q.startswith(('M_', 'H_')):
                e = float(r[q][i]); n += 1
                m = (e - f) / f
                rows.append((d['case'], k, q, e_old, e, f, m))
                if m < worst[0]: worst = (m, (d['case'], k, q))
    print(d['case'], 'done', flush=True)
for row in rows:
    if row[2] in ('M_0', 'M_0_par', 'M_3', 'M_1_p') :
        print('%s k=%d %-8s old %.9g fixed %.9g max27 %.9g  over (old %.4f %%, fixed %.4f %%)' % (row[0], row[1], row[2], row[3], row[4], row[5], 100 * (row[3] / row[5] - 1), 100 * row[6]))
print('coupling rows %d, all contain: %s, smallest margin %.3e at %s' % (n, all(x[6] >= 0 for x in rows), worst[0], worst[1]))
# the k(0.199 %) need with the fixed couplings, worst over the four cells (log-linear in k as precneed.py)
import math, re
D = {}
for case, k, q, eo, e, f, m in rows:
    D.setdefault(q, {}).setdefault(case, {})[k] = max(m, 1e-9)
def need(ov, b):
    ks = sorted(ov)
    if ov[ks[0]] <= b: return ks[0]
    for a, c in zip(ks, ks[1:]):
        if ov[c] <= b:
            return a + (c - a) * (math.log(ov[a]) - math.log(b)) / (math.log(ov[a]) - math.log(ov[c]))
    return float('inf')
print('k(0.199%) fixed: ' + ', '.join('%s %.2f' % (q, max(need(ov, 0.00199) for ov in D[q].values())) for q in D))
print('exceed 0.199%% at k=10 (fixed): %s' % [q for q in D if max(D[q][c][10] for c in D[q]) > 0.00199])
