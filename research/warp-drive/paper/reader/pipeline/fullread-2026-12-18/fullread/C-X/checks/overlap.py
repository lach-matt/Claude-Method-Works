# Check that the RR45 (or C-X, which replaces it), RR48 and R2-V patch sets touch disjoint text and apply together in any order.
import json, itertools, os
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters'
B = '/tmp/claude-0/s/973586964190/scratchpad/fullread/'
sets = {}
for name, f in [('RR45', 'RR45/patches.final.json'), ('RR48', 'RR48/patches.final.json'),
                ('R2V', 'R2-V/xunit.json')] + ([('CX', 'C-X/patches.final.json')] if os.path.exists(B + 'C-X/patches.final.json') else []):
    sets[name] = json.load(open(B + f))
# C-X's set replaces RR45's (it carries RR45's six entries with M1 revised, plus M1-s6), so the two are never joint.
if 'CX' in sets:
    del sets['RR45']
allp = [(n, p) for n, ps in sets.items() for p in ps]
texts = {}
def src(f):
    if f not in texts:
        texts[f] = open(os.path.join(P, f), encoding='utf-8').read()
    return texts[f]
# spans in the original text
spans = []
for n, p in allp:
    t = src(p['file'])
    c = t.count(p['old'])
    i = t.find(p['old'])
    spans.append((p['file'], i, i + len(p['old']), n, p['id'], c))
    if c != 1:
        print('NOT UNIQUE in original', n, p['id'], c)
bad = 0
for a, b in itertools.combinations(spans, 2):
    if a[0] == b[0] and a[1] < b[2] and b[1] < a[2]:
        print('OVERLAP', a[3], a[4], b[3], b[4]); bad += 1
# apply all sequentially; each old must be unique at its turn
for order in [list(sets), list(reversed(list(sets)))]:
    cur = dict(texts)
    ok = True
    for n in order:
        for p in sets[n]:
            t = cur[p['file']]
            if t.count(p['old']) != 1:
                print('order', order, 'fails at', n, p['id'], t.count(p['old'])); ok = False
            cur[p['file']] = t.replace(p['old'], p['new'], 1)
    print('order', order, 'OK' if ok else 'FAIL')
    if ok:
        res = cur
# no new string creates a second copy of another old
for n, p in allp:
    for m, q in allp:
        if p is q or p['file'] != q['file']:
            continue
        if q['old'] in p['new']:
            print('new of', p['id'], 'contains old of', q['id'])
for n, p in allp:
    print(n, p['id'], p['file'], 'line', src(p['file'])[:spans[allp.index((n, p))][1]].count('\n') + 1)
print('overlaps:', bad)
