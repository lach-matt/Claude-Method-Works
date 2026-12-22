#!/usr/bin/env python3
"""R-WP-DN1: convergence over ALL stored rows and keys (WP-DN1 compared the last row only)."""
import pickle, sys
from flint import arb, ctx
ctx.prec = 256
O = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpdn1/out/'
def load(n): return pickle.load(open(O + n, 'rb'))
for a, b in [('t2_conv_40.pkl', 't2_conv_56.pkl'), ('t_conv_40_0.05.pkl', 't_conv_56_0.05.pkl'), ('t_conv_40_0.05.pkl', 't_conv_40_0.025.pkl'),
             ('t_conv_24_0.025.pkl', 't_conv_40_0.025.pkl'), ('t_conv_32_0.025.pkl', 't_conv_40_0.025.pkl')]:
    A, B = load(a), load(b)
    ra, rb = A['rows'], B['rows']
    va = [r.get('v') for r in ra]; vb = [r.get('v') for r in rb]
    common = [v for v in va if v in vb]
    keys = sorted(set(ra[0].keys()) & set(rb[0].keys()) - {'v', 'x'})
    worst = {}
    for v in common:
        x = ra[va.index(v)]; y = rb[vb.index(v)]
        for k in keys:
            try:
                d = max(float(abs(arb(p) - arb(q)).mid()) for p, q in zip(x[k], y[k]))
            except Exception as e:
                continue
            if d > worst.get(k, (0, None))[0]: worst[k] = (d, v)
    print(a, 'vs', b, 'rows', len(ra), len(rb), 'common', len(common))
    print('   ', ' '.join('%s %.1e@%s' % (k, worst[k][0], str(worst[k][1])[:5]) for k in sorted(worst)))
