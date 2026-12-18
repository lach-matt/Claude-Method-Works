# R-PREFLIGHT: RC7c (text's faces) against C7p in (1, D_A): rows, (2,1) margins, the markdown table and fixvals.json.
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from myfront import load, best, fl2
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
A = S + '/pflt/run/levelV_s1_4_-2.0_vq_dDK_C7p.json'
C = S + '/rpflt/run/levelV_s1_4_-2.0_vq_dDK_RC7c.json'
F21, B3 = 2.187, -23.92            # P-RES2's (2,1) factor (log10), log10 1.2e-24
def rows(fn):
    e, r, pts, _ = load(fn)
    rule = (r[1] - 1, r[2] - 1, r[5], r[7], r[9], r[11], r[22])
    F = fl2(rule[0]); out = {'rule': rule}
    for k, lab in ((0, 'same-floor'), (1, 'next-floor'), (5, 'f -0.05'), (10, 'f -0.10')):
        b = best(pts, F - k / 100); out[lab] = (b[0], b[1]) + tuple(b[2:]) if b else None
    return out, F
a, Fa = rows(A); c, Fc = rows(C)
fmt = lambda p: ('%.5f / %.5f [%.2f / %.2f]' % (p[0], p[1], fl2(p[0]), fl2(p[1]))).replace('-', '−')
dat = lambda p: 'θ %g, ϑ₂ %g, s_b %g, split %g, x %g' % (p[2], p[3], p[4], p[5], p[6])
mg = lambda p: ('%.2f' % (fl2(p[1]) - F21 - B3)).replace('-', '−')
L = ['| row | C7p (report) | RC7c (text\'s faces) | Δ f / Δ ϱ (unrounded) | (2,1) margin, C7p → RC7c |', '|---|---|---|---|---|']
for k in ('rule', 'same-floor', 'next-floor', 'f -0.05', 'f -0.10'):
    p, q = a[k], c[k]
    L.append(('| %s | %s | %s (%s) | %+.5f / %+.5f | %s → %s |' % ({'f -0.05': 'floor − 0.05', 'f -0.10': 'floor − 0.10'}.get(k, k), fmt(p), fmt(q), dat(q), q[0] - p[0], q[1] - p[1], mg(p), mg(q))).replace('+-', '−').replace(' -', ' −'))
tab = '\n'.join(L); print(tab)
d = c['rule'][0] - a['rule'][0]
V = {'C_RULE': ('%.2f / %.2f' % (fl2(c['rule'][0]), fl2(c['rule'][1]))).replace('-', '−'),
     'C_SF': ('%.2f / %.2f' % (fl2(c['same-floor'][0]), fl2(c['same-floor'][1]))).replace('-', '−'),
     'C_RULE_FULL': fmt(c['rule']), 'C_SF_FULL': fmt(c['same-floor']),
     'M1_DF': ('%+.3f' % d).replace('-', '−'), 'D1A': ('%+.3f' % (0.005 + d)).replace('-', '−'), 'D1A_F': ('%+.3f' % (0.005 + d)).replace('-', '−'),
     'M1_MARGIN': mg(c['rule']), 'RC7C_TABLE': tab}
json.dump(V, open(S + '/rpflt/fixvals.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in V.items() if k != 'RC7C_TABLE'}, ensure_ascii=False))
