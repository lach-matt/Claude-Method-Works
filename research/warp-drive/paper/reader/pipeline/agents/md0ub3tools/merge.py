#!/usr/bin/env python3
"""Apply P-D0 (T1-T16), P-UB3 (U1-U53) and R-P-UB3's nits n1, n2 to a scratch tree.

usage: merge.py READER_DIR TREE_DIR
Reads the proof files from READER_DIR (md5-checked), applies to TREE_DIR/chapters.
Every old text must occur exactly once as whole lines when it is applied.
"""
import hashlib, json, re, sys, os

reader, tree = sys.argv[1], sys.argv[2]

def md5(p):
    return hashlib.md5(open(p, 'rb').read()).hexdigest()

def blocks(path, head_re):
    lines = open(path, encoding='utf-8').read().split('\n')
    out = []
    cur = None
    i = 0
    while i < len(lines):
        L = lines[i]
        m = re.match(head_re, L)
        if m:
            cur = {'name': m.group(1), 'head': L, 'line': i + 1, 'old': None, 'new': None,
                   'oldn': None, 'newn': None}
            out.append(cur)
        elif cur is not None and re.match(r'^(Old|New) \((\d+) lines?\):', L):
            mm = re.match(r'^(Old|New) \((\d+) lines?\):', L)
            cur[mm.group(1).lower() + 'n'] = int(mm.group(2))
        elif cur is not None and L in ('```old', '```new'):
            kind = L[3:]
            j = i + 1
            body = []
            while lines[j] != '```':
                body.append(lines[j]); j += 1
            assert cur[kind] is None, (cur['name'], kind)
            cur[kind] = body
            cur[kind + 'start'] = i + 2  # first body line, 1-based
            i = j
        i += 1
    return out

pd0 = os.path.join(reader, 'proofs/P-D0.md')
pub3 = os.path.join(reader, 'proofs/P-UB3.md')
rev = os.path.join(reader, 'notes/reviews/R-P-UB3.md')
assert md5(pd0) == '1265f3bd480c2df7bf0300e8a43d4c4f', md5(pd0)
assert md5(pub3) == '00c0b5a11bc2db904135d473bc60b6fb', md5(pub3)

T = blocks(pd0, r'^### (T\d+)\. ')
U = blocks(pub3, r'^#### (U\d+[a-z]?)\. ')
assert len(T) == 16 and len(U) == 60, (len(T), len(U))
for b in T + U:
    assert b['old'] is not None and b['new'] is not None, b['name']
    assert b['oldn'] == len(b['old']) and b['newn'] == len(b['new']), (b['name'], b['oldn'], len(b['old']), b['newn'], len(b['new']))
order = [b['name'] for b in T]
assert order == ['T1', 'T2', 'T14', 'T15', 'T3', 'T4', 'T5', 'T13', 'T6', 'T7', 'T8', 'T9', 'T10', 'T11', 'T12', 'T16'], order
for b in T:
    b['file'] = '71-explicit-constants.md'
for b in U:
    m = re.match(r'^#### U\d+[a-z]?\. (\S+\.md),', b['head'])
    b['file'] = m.group(1)

# nits: the two old/new pairs at the end of the review
revlines = open(rev, encoding='utf-8').read().split('\n')
nits = []
i = 0
while i < len(revlines):
    if revlines[i] in ('```old', '```new'):
        kind = revlines[i][3:]
        j = i + 1; body = []
        while revlines[j] != '```':
            body.append(revlines[j]); j += 1
        if kind == 'old':
            nits.append({'old': body})
        else:
            nits[-1]['new'] = body
        i = j
    i += 1
assert len(nits) == 2
nits[0].update(name='n1', file='71-explicit-constants.md')
nits[1].update(name='n2', file='71-explicit-constants.md')

files = {}
def get(f):
    if f not in files:
        files[f] = open(os.path.join(tree, 'chapters', f), encoding='utf-8').read().split('\n')
    return files[f]

log = []
mode = sys.argv[3] if len(sys.argv) > 3 else "all"
seq = {"pd0": T, "nonits": T + U, "all": T + U + nits}[mode]
for b in seq:
    L = get(b['file'])
    old, new = b['old'], b['new']
    n = len(old)
    hits = [k for k in range(len(L) - n + 1) if L[k:k + n] == old]
    if len(hits) != 1:
        print('STOP:', b['name'], b['file'], 'occurrences', len(hits), hits)
        sys.exit(2)
    k = hits[0]
    L[k:k + n] = new
    log.append({'name': b['name'], 'file': b['file'], 'at': k + 1, 'old': n, 'new': len(new)})

for f, L in files.items():
    open(os.path.join(tree, 'chapters', f), 'w', encoding='utf-8').write('\n'.join(L))
json.dump(log, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'applied.json'), 'w'), indent=0)
for e in log:
    print('%-5s %-26s line %5d  old %3d -> new %3d' % (e['name'], e['file'], e['at'], e['old'], e['new']))
