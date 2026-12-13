import sys, re
proof, base = sys.argv[1], sys.argv[2]
P = open(proof).read().split('\n')
def find(pred, start=0):
    for i in range(start, len(P)):
        if pred(P[i]): return i
    raise SystemExit('not found')
# Block A1
a1s = find(lambda l: l.startswith('In the coordinates (z, y) of [[lem:class-leaf]] near a point p of axis 2 on a slice'))
a2h = find(lambda l: l.startswith('### Block A2'))
A1 = P[a1s:a2h]
while A1 and A1[-1] == '': A1.pop()
a2s = find(lambda l: l.startswith("Kato's iteration also solves"))
bh = find(lambda l: l.startswith('### Block B'))
A2 = P[a2s:bh]
while A2 and A2[-1] == '': A2.pop()
bs = find(lambda l: l.startswith('### Further dust families at the axes {#sec:loc-t5}'))
pl = find(lambda l: l.startswith('### Placement'))
B = P[bs:pl]
while B and B[-1] == '': B.pop()
# old/new pairs
def pairs():
    out = []
    i = pl
    while i < len(P):
        if P[i].rstrip().endswith('Old:'):
            j = i + 2; old = []
            while P[j] != '': old.append(P[j]); j += 1
            k = j
            while not P[k].rstrip().endswith('New:'): k += 1
            k += 2; new = []
            while k < len(P) and P[k] != '': new.append(P[k]); k += 1
            out.append((old, new)); i = k
        else: i += 1
    return out
PR = pairs()
print('pairs', len(PR), [len(o) for o, n in PR])
# crosswalk rows
cw = {}
cur = None
for l in P[find(lambda l: l.startswith('### Crosswalk rows')):]:
    if l.startswith('For crosswalk/'):
        cur = l; cw[cur] = []
    elif cur and '\t' in l:
        cw[cur].append(l)
def rd(p): return open(p).read().split('\n')
def wr(p, L): open(p, 'w').write('\n'.join(L))
c81 = base + '/chapters/81-class-system.md'
c83 = base + '/chapters/83-localised-data.md'
L81 = rd(c81); L83 = rd(c83)
def apply_pair(L, old, new, name):
    n = len(old); hits = [i for i in range(len(L) - n + 1) if L[i:i+n] == old]
    print(name, 'occurrences', len(hits), 'at', [h+1 for h in hits])
    if len(hits) != 1: return L, False
    h = hits[0]; return L[:h] + new + L[h+n:], True
ok = True
# items 4,5 in 83, item 6 in 81 (apply before insertions; order irrelevant as anchors differ)
L83, o4 = apply_pair(L83, *PR[0], 'item4'); ok &= o4
L83, o5 = apply_pair(L83, *PR[1], 'item5'); ok &= o5
L81, o6 = apply_pair(L81, *PR[2], 'item6'); ok &= o6
# A2 before sec:class-off-axes
def insert_before(L, heading_prefix, block, name):
    idx = [i for i, l in enumerate(L) if l.startswith(heading_prefix)]
    print(name, 'anchor hits', len(idx))
    i = idx[0]
    assert L[i-1] == ''
    return L[:i] + block + [''] + L[i:]
L81 = insert_before(L81, '### Cauchy stability off the axes {#sec:class-off-axes}', A2, 'A2')
L81 = insert_before(L81, '### Cauchy stability with the dusts at the axes {#sec:class-axes-stability}', A1, 'A1')
if any(l.startswith('### Developments of data of any size through the axes {#sec:civp-axes}') for l in L83):
    L83 = insert_before(L83, '### Developments of data of any size through the axes {#sec:civp-axes}', B, 'B(T4)')
else:
    L83 = insert_before(L83, '### Null shells along the leaves {#sec:loc-shells}', B, 'B(noT4)')
wr(c81, L81); wr(c83, L83)
# crosswalk
x81 = base + '/crosswalk/81-class-system.tsv'; x83 = base + '/crosswalk/83-localised-data.tsv'
X81 = rd(x81); X83 = rd(x83)
keys = list(cw)
print([ (k[:60], len(cw[k])) for k in keys])
def ins_after(X, label, rows, skip_prefixes=()):
    i = [j for j, l in enumerate(X) if l.split('\t')[0] == label][0]
    j = i + 1
    while j < len(X) and any(X[j].split('\t')[0].startswith(p) for p in skip_prefixes): j += 1
    return X[:j] + rows + X[j:]
X81 = ins_after(X81, 'rem:class-kato-model', cw[keys[0]])
X81 = ins_after(X81, 'rem:class-leaf-numerics', cw[keys[1]], ('lem:class-leaf-reference', 'eq:class-leaf-lipschitz', 'eq:class-leaf-wise'))
X83 = ins_after(X83, 'rem:loc-axis-scope', cw[keys[2]])
wr(x81, X81); wr(x83, X83)
print('ok', ok)
