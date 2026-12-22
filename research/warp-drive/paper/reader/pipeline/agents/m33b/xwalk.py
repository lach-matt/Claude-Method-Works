import re, json, sys
R = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
CW33 = R + 'crosswalk/33-s14-constraint-damping.tsv'; CW34 = R + 'crosswalk/34-s15-linearised.tsv'
DRY = '--dry' in sys.argv
notes = json.load(open('notes.json')); rows = json.load(open('rows.json')); after = json.load(open('after.json'))
# P-RI notes
L = open(R + 'proofs/P-RI.md', encoding='utf-8').read().split('\n')
s = next(i for i, l in enumerate(L) if l.startswith('## 6. Crosswalk'))
fences = []
i = s
while i < len(L) and not L[i].startswith('## 7.'):
    if L[i].startswith('```text'):
        j = i + 1; b = []
        while not L[j].startswith('```'): b.append(L[j]); j += 1
        fences.append(b); i = j + 1; continue
    i += 1
assert len(fences) == 2 and all(len(f) == 1 for f in fences)
ri33, ri34 = fences[0][0], fences[1][0]
assert ri33.startswith('; P-RI: ') and ri34.startswith('P-RI: ')

def tag(note, only=None):
    def rep(m):
        ts = m.group(1)
        if only: ts = only
        pl = (',' in ts or '–' in ts)
        return '(P-G24b text%s %s%s)' % ('s' if pl else '', ts, m.group(2) or '')
    new, n = re.subn(r'\((T\d+(?:(?:–|, )T\d+)*)(;[^)]*)?\)', rep, note)
    assert n >= 1, note
    return new

def load(p):
    t = open(p, encoding='utf-8').read(); assert t.endswith('\n'); return t[:-1].split('\n')
def save(p, ls):
    if not DRY: open(p, 'w', encoding='utf-8').write('\n'.join(ls) + '\n')

c = load(CW33)
keys = lambda: [r.split('\t')[0] for r in c]
# 1. rows
byk = {r.split('\t')[0]: r for r in rows}
assert [a for a, b in after] == [r.split('\t')[0] for r in rows]
added = []
for a, b in after:
    k = keys(); assert k.count(b) == 1 and a not in k, (a, b)
    row = byk[a]; assert row.count('@PENDING:') == 1
    row = row.replace('@PENDING:', '@4add0685:')
    c.insert(k.index(b) + 1, row); added.append(row)
# 2. notes
changes = []
def append(key, note):
    k = keys(); assert k.count(key) == 1, key
    i = k.index(key); f = c[i].split('\t'); assert len(f) == 4
    before = f[3]
    f[3] = (f[3] + '; ' + note) if f[3] else note
    c[i] = '\t'.join(f); changes.append((key, before == '', note))
for ks, note in notes:
    if len(ks) == 1:
        append(ks[0], 'P-G24b: ' + tag(note))
    else:
        # prop:iv5-5-2, prop:iv5-5-3: one note, each row tagged with its own text
        assert ks == ['prop:iv5-5-2', 'prop:iv5-5-3'] and note.endswith('(T15, T16)')
        append(ks[0], 'P-G24b: ' + tag(note, 'T15'))
        append(ks[1], 'P-G24b: ' + tag(note, 'T16'))
# P-RI on prop:iv6-1-1 (after P-G24b)
append('prop:iv6-1-1', ri33[2:] + ' (P-RI text 2)')
save(CW33, c)
d = load(CW34)
k = [r.split('\t')[0] for r in d]; i = k.index('lem:iii-f1-3-1'); f = d[i].split('\t'); assert len(f) == 4
was_empty = f[3] == ''
f[3] = (f[3] + '; ' if f[3] else '') + ri34 + ' (P-RI text 3)'
d[i] = '\t'.join(f); save(CW34, d)
for r in added: print('ADD', r[:140])
for key, empty, note in changes: print('NOTE', key, 'empty' if empty else 'append', '|', note)
print('NOTE34 lem:iii-f1-3-1', 'empty' if was_empty else 'append', '|', ri34 + ' (P-RI text 3)')
