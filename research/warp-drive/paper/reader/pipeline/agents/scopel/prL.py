"""SCOPE-L: figures of records against a base. usage: prL.py BASE_SUF SUF [SUF ...]  (every case found)"""
import json, sys, glob, os, math
def rec(f):
    d = json.load(open(f)); k = list(d)[0]; r = d[k].get('rule', {}).get('1|-')
    return r
base, sufs = sys.argv[1], sys.argv[2:]
cases = [('1', '4', '-2.0'), ('2', '4', '-2.0'), ('1', '4', '-1.1'), ('2', '4', '-1.1'), ('1', '6', '-2.0'), ('2', '6', '-2.0'), ('1', '6', '-1.1'), ('2', '6', '-1.1')]
def find(s, n, u, suf):
    for d_ in ('.', 'k'):
        f = '%s/levelV_s%s_%s_%s_vq_dDK%s.json' % (d_, s, n, u, suf)
        if os.path.exists(f): return f
for s, n, u in cases:
    fb = find(s, n, u, base)
    if fb is None: continue
    rb = rec(fb)
    out = 'L%s s%s %s  base%s %.4f [12] %+.4f x %.3g' % (n, s, 'D_A' if u == '-2.0' else 'D*', base, rb[0], rb[12], rb[22])
    for suf in sufs:
        f = find(s, n, u, suf)
        if f is None: continue
        r = rec(f)
        out += ' | %s %.4f (%+.4f) [12] %+.4f x %.3g' % (suf, r[0], r[0] - rb[0], r[12], r[22])
    print(out)
