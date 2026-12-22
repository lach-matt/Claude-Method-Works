import re, subprocess, sys
dry = '--dry' in sys.argv
PIN = '183ef6fc'
src = subprocess.run(['git', 'show', PIN + ':research/warp-drive/paper/reader/proofs/P-TR.md'],
                     capture_output=True, check=True).stdout.decode('utf-8')
assert src == open('proofs/P-TR.md', encoding='utf-8').read()
SL = src.split('\n')
P = SL
a = P.index('### Crosswalk rows')
body = P[a+1:]
# group paragraphs
paras, cur = [], []
for l in body:
    if l == '':
        if cur: paras.append(' '.join(cur)); cur = []
    else:
        cur.append(l)
if cur: paras.append(' '.join(cur))
rows = []
for p in paras:
    m = re.match(r'^Row (\d+)\. (.*)$', p)
    if not m: continue
    n, t = int(m.group(1)), m.group(2)
    parts = t.split('; ', 3)
    assert len(parts) == 4, (n, parts)
    lab, loc, name, note = parts
    assert note.endswith('.'), n
    note = note[:-1]
    mm = re.match(r'^paper/reader/proofs/P-TR\.md@PENDING:(\d+)$', loc)
    assert mm, loc
    ln = int(mm.group(1))
    # verify label at that line
    line = SL[ln - 1]
    assert ('{#%s}' % lab) in line, (n, lab, ln, line[:80])
    assert name.startswith('transfer proof P-TR, '), name
    assert lab == lab.lower() and '\t' not in t
    loc = 'paper/reader/proofs/P-TR.md@%s:%d' % (PIN, ln)
    rows.append((n, [lab, loc, name, note]))
assert [r[0] for r in rows] == list(range(1, 29))
# label order in P-TR section matches rows
sec = SL[:SL.index('### Placement')]
labs = [m.group(1) for l in sec for m in re.finditer(r'\{#([a-z]+:[a-z0-9-]+)\}', l)]
assert labs == [r[1][0] for r in rows], (labs, [r[1][0] for r in rows])
for n, r in rows:
    print(n, r[0], r[1].split(':')[-1], len(r[3]))
if dry: sys.exit()
def load(f):
    t = open('crosswalk/%s.tsv' % f, encoding='utf-8').read()
    assert t.endswith('\n')
    return t[:-1].split('\n')
def save(f, L):
    open('crosswalk/%s.tsv' % f, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
def append_note(L, lab, note):
    hits = [i for i, l in enumerate(L) if l.split('\t')[0] == lab]
    assert len(hits) == 1, (lab, hits)
    f = L[hits[0]].split('\t')
    assert len(f) == 4
    f[3] = f[3] + '; ' + note if f[3] else note
    L[hits[0]] = '\t'.join(f)
    print('note appended to', lab, 'row', hits[0] + 1)
C = load('71-explicit-constants')
i = [k for k, l in enumerate(C) if l.split('\t')[0] == 'rem:uc-data-order-limits']
assert len(i) == 1 and C[i[0] + 1].split('\t')[0] == 'sec:ec-linear'
i = i[0] + 1
C[i:i] = ['\t'.join(r) for _, r in rows]
print('inserted 28 rows at lines', i + 1, '-', i + 28)
append_note(C, 'ch:explicit-constants', 'opening states the transfer (P-TR text 2)')
append_note(C, 'rem:ec-point-outside', '(P-TR text 3)')
append_note(C, 'rem:ec-lb-unbounded', '(P-TR text 4)')
append_note(C, 'rem:uc-data-order-limits', '(P-TR text 8)')
save('71-explicit-constants', C)
C = load('03-theorems'); append_note(C, 'sec:further-results', '(P-TR text 5)'); save('03-theorems', C)
C = load('90-scope'); append_note(C, 'sec:scope-constants', '(P-TR text 6)'); save('90-scope', C)
C = load('33-s14-constraint-damping'); append_note(C, 'rem:s14-eps-ind-scope', '(P-TR text 7)'); save('33-s14-constraint-damping', C)
