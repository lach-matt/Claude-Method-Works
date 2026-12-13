"""DZ-FIX2: compare two levelV records leaf by leaf; print every differing leaf grouped by its first two keys under u*,
the largest relative difference, and whether any leaf of 'rule', 'rule_th' or 'levels' differs.  usage: cmpall.py A B"""
import json, sys, math, collections
A, B = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))


def flat(d, p=''):
    out = {}
    if isinstance(d, dict):
        for k, v in d.items(): out.update(flat(v, p + '/' + str(k)))
    elif isinstance(d, list):
        for i, v in enumerate(d): out.update(flat(v, p + '[%d]' % i))
    else:
        out[p] = d
    return out


fa, fb = flat(A), flat(B)
com = sorted(set(fa) & set(fb))
D = []
for k in com:
    a, b = fa[k], fb[k]
    if a == b or (isinstance(a, float) and isinstance(b, float) and math.isnan(a) and math.isnan(b)): continue
    D.append((k, a, b))
G = collections.defaultdict(list)
mx = 0.0
for k, a, b in D:
    g = '/'.join(k.split('/')[2:4])
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        r = abs(a - b) / max(abs(a), abs(b), 1e-300); ab = abs(a - b); mx = max(mx, r)
    else:
        r = ab = float('nan')
    G[g].append((k, r, ab))
print('common %d, differing %d, only A %d, only B %d; max rel %.2e' % (len(com), len(D), len(set(fa) - set(fb)), len(set(fb) - set(fa)), mx))
for g, L in sorted(G.items()):
    print('  %-20s %3d leaves, max rel %.2e, max abs %.2e' % (g, len(L), max(x[1] for x in L), max(x[2] for x in L)))
core = [k for k, _, _ in D if k.split('/')[2] in ('rule', 'rule_th', 'levels')]
print('differing leaves in rule / rule_th / levels: %d' % len(core))
for k in core[:10]: print('   ', k, fa[k], fb[k])
