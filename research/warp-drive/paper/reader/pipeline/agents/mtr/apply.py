import json, sys
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/mtr/'
items = json.load(open(S + 'items.json', encoding='utf-8'))
dry = '--dry' in sys.argv
where = {'2': ('71-explicit-constants', 30), '3': ('71-explicit-constants', 85), '4': ('71-explicit-constants', 1820),
         '5': ('03-theorems', 364), '6': ('90-scope', 81), '7': ('33-s14-constraint-damping', 4535),
         '8': ('71-explicit-constants', 5491)}
files = {}
def get(f):
    if f not in files:
        t = open('chapters/%s.md' % f, encoding='utf-8').read()
        assert t.endswith('\n')
        files[f] = t[:-1].split('\n')
    return files[f]
def find(lines, block):
    k = len(block)
    return [i for i in range(len(lines) - k + 1) if lines[i:i+k] == block]
# verify against original line numbers first
for n, (f, ln) in where.items():
    old, new = items[n]
    hits = find(get(f), old)
    print('item', n, f, 'occurrences', len(hits), 'at line', [h + 1 for h in hits], 'expected', ln)
    assert len(hits) == 1 and hits[0] + 1 == ln
# item 1
P = open('proofs/P-TR.md', encoding='utf-8').read().split('\n')
end = P.index('### Placement')
sec = P[:end]
while sec[-1] == '': sec.pop()
assert sec[0] == '### The bounds at other values of h {#sec:tr}'
head = '### The first constants of the linear theory {#sec:ec-linear}'
L = get('71-explicit-constants')
h = [i for i, l in enumerate(L) if l == head]
print('item 1 heading occurrences', len(h), 'at line', [x + 1 for x in h])
assert len(h) == 1 and h[0] + 1 == 5499 and L[h[0] - 1] == ''
print('section lines', len(sec))
if dry: sys.exit()
# apply text items (search again in current state)
for n in ['2', '3', '4', '8', '5', '6', '7']:
    f = where[n][0]
    old, new = items[n]
    lines = get(f)
    hits = find(lines, old)
    assert len(hits) == 1
    i = hits[0]
    lines[i:i+len(old)] = new
    print('applied item', n, 'in', f, 'at line', i + 1)
L = get('71-explicit-constants')
h = [i for i, l in enumerate(L) if l == head]
assert len(h) == 1 and L[h[0] - 1] == ''
i = h[0]
L[i:i] = sec + ['']
print('applied item 1: section at lines', i + 1, '-', i + len(sec), '; sec:ec-linear heading now at', i + len(sec) + 2)
for f, lines in files.items():
    open('chapters/%s.md' % f, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
