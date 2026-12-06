# R-PREFLIGHT: RC7cr (text's faces, restricted to theta .625/.6875/.75, theta2 .03, s_b 3e-4, split .99/.9/.8, list maxima set)
# against C7p in (1, D_A). Rows matched by their data; each run's rule, same-floor and front rows over the same restricted set.
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from myfront import load, best, fl2
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
A = S + '/pflt/run/levelV_s1_4_-2.0_vq_dDK_C7p.json'
C = S + '/rpflt/run/levelV_s1_4_-2.0_vq_dDK_RC7cr.json'
F21, B3 = 2.187, -23.92
m = lambda v: v.replace('-', '−')
inset = lambda p: p[2] in (0.625, 0.6875, 0.75) and abs(p[3] - 0.03) < 1e-12 and abs(p[4] - 3e-4) < 1e-12 and p[5] in (0.99, 0.9, 0.8)
key = lambda p: tuple(round(v, 9) for v in p[2:7])
ea, ra, pa, _ = load(A); ec, rc, pc, _ = load(C)
pa_r = [p for p in pa if inset(p)]
print('C7p front %d pts, %d in the restricted set; RC7cr front %d pts (all in set: %s)' % (len(pa), len(pa_r), len(pc), all(inset(p) for p in pc)))
ruleA = (ra[1] - 1, ra[2] - 1, ra[5], ra[7], ra[9], ra[11], ra[22]); ruleC = (rc[1] - 1, rc[2] - 1, rc[5], rc[7], rc[9], rc[11], rc[22])
print('rule C7p', ruleA, ' rule RC7cr', ruleC, ' C7p rule in set:', inset(ruleA))
# matched rows
dc = {key(p): p for p in pc}
mt = [(p, dc[key(p)]) for p in pa_r if key(p) in dc]
print('matched rows (C7p front rows in set that are also on RC7cr front): %d' % len(mt))
for p, q in mt:
    print('  θ %g sp %g x %g: f %.5f -> %.5f (%+.5f)  ϱ %.5f -> %.5f (%+.5f)' % (p[2], p[5], p[6], p[0], q[0], q[0] - p[0], p[1], q[1], q[1] - p[1]))
fmt = lambda p: m('%.5f / %.5f [%.2f / %.2f]' % (p[0], p[1], fl2(p[0]), fl2(p[1])))
dat = lambda p: 'θ %g, split %g, x %g' % (p[2], p[5], p[6])
mg = lambda p: m('%.2f' % (fl2(p[1]) - F21 - B3))
def rowset(rule, pts):
    F = fl2(rule[0]); o = {'rule': rule}
    for k, lab in ((0, 'same-floor'), (1, 'next-floor'), (5, 'floor − 0.05'), (10, 'floor − 0.10')):
        o[lab] = best(pts, F - k / 100)
    return o
ra_ = rowset(ruleA, pa); rc_ = rowset(ruleC, pc)
L = ['| row | C7p, full rule (the report) | RC7cr, the text\'s faces | (2,1) margin, C7p → RC7cr |', '|---|---|---|---|']
for k in ('rule', 'same-floor', 'next-floor', 'floor − 0.05', 'floor − 0.10'):
    p, q = ra_[k], rc_[k]
    L.append('| %s | %s (%s) | %s (%s) | %s → %s |' % (k, fmt(p), dat(p), fmt(q), dat(q), mg(p), mg(q)))
tab = '\n'.join(L); print(tab)
# same rows: the M1 shift at C7p's rule and same-floor rows (matched by data, if on RC7cr's front)
def at(p):
    q = dc.get(key(p)); return q
for lab in ('rule', 'same-floor', 'floor − 0.05', 'floor − 0.10'):
    p = ra_[lab]; q = at(p)
    print('at C7p %s row (%s): %s' % (lab, dat(p), ('f %+.5f ϱ %+.5f' % (q[0] - p[0], q[1] - p[1])) if q else 'not on RC7cr front'))
json.dump({'rows_C7p': {k: v for k, v in ra_.items()}, 'rows_RC7cr': {k: v for k, v in rc_.items()}, 'table': tab,
           'matched': [(p, q) for p, q in mt]}, open(S + '/rpflt/anaCr.json', 'w'), ensure_ascii=False, indent=1, default=list)
