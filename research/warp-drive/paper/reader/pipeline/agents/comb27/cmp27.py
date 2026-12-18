"""COMB27: compare two levelV records leaf by leaf (exact equality; NaN equal to NaN).  Prints the counts of common,
differing and one-sided leaves, the differing leaves grouped by their first two keys under u*, the largest relative and
absolute difference, and every differing leaf of rule / rule_th / levels.  usage: cmp27.py REF NEW"""
import json, sys, math, collections
A, B = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
def flat(d, p=''):
    out = {}
    if isinstance(d, dict):
        for k, v in d.items(): out.update(flat(v, p + '/' + str(k)))
    elif isinstance(d, list):
        for i, v in enumerate(d): out.update(flat(v, p + '[%d]' % i))
    else: out[p] = d
    return out
fa, fb = flat(A), flat(B)
com = sorted(set(fa) & set(fb)); D = []
for k in com:
    a, b = fa[k], fb[k]
    if a == b or (isinstance(a, float) and isinstance(b, float) and math.isnan(a) and math.isnan(b)): continue
    D.append((k, a, b))
G = collections.defaultdict(list); mx = mxa = 0.0
for k, a, b in D:
    g = '/'.join(k.split('/')[2:4])
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        r = abs(a - b) / max(abs(a), abs(b), 1e-300); ab = abs(a - b); mx = max(mx, r); mxa = max(mxa, ab)
    else: r = ab = float('nan')
    G[g].append((k, r, ab))
oa = sorted(set(fa) - set(fb)); ob = sorted(set(fb) - set(fa))
print('common %d, differing %d, only REF %d, only NEW %d; max rel %.2e, max abs %.2e' % (len(com), len(D), len(oa), len(ob), mx, mxa))
for g, L in sorted(G.items()):
    print('  differ %-24s %4d leaves, max rel %.2e, max abs %.2e' % (g, len(L), max(x[1] for x in L), max(x[2] for x in L)))
for nm, L in (('only REF', oa), ('only NEW', ob)):
    c = collections.Counter('/'.join(k.split('/')[2:4]).split('[')[0] for k in L)
    if c: print('  %s by group: %s' % (nm, dict(c)))
core = [k for k, _, _ in D if k.split('/')[2].split('[')[0] in ('rule', 'rule_th', 'levels')]
corO = [k for k in oa + ob if k.split('/')[2].split('[')[0] in ('rule', 'rule_th', 'levels')]
print('differing leaves in rule / rule_th / levels: %d; one-sided there: %d' % (len(core), len(corO)))
for k in core[:12]: print('   ', k, fa[k], fb[k])
for k in corO[:12]: print('   one-sided', k)
