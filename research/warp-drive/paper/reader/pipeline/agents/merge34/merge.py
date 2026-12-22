import re, sys, hashlib

ROOT = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
PROOF = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/merge34/P-HF34-ffc.md'
CH = ROOT + '/chapters/87-ten-l5.md'
CW = ROOT + '/crosswalk/87-ten-l5.tsv'
SRC = 'paper/reader/proofs/P-HF34.md@ffc41671'

raw = open(PROOF, 'rb').read()
assert hashlib.md5(raw).hexdigest() == 'ce589011cdd08942310d634581291119'
P = raw.decode('utf-8').split('\n')
assert P[-1] == ''
P = P[:-1]

# Chapter text: line 1 through the line before "### Placement" (stripping trailing blank lines)
pl = [i for i, l in enumerate(P) if l == '### Placement']
assert len(pl) == 1
body = P[:pl[0]]
while body and body[-1] == '':
    body.pop()
print('section lines 1..%d' % len(body))
assert body[0].startswith('### The a priori estimate at level four {#sec:tl5-hf4}')
assert body[-1] == 'at 10 l5.'

# Item 2 old/new texts, extracted from the Placement section by its markers
def block_after(marker_idx):
    # first non-empty run after marker_idx
    i = marker_idx + 1
    while P[i] == '':
        i += 1
    j = i
    while P[j] != '':
        j += 1
    return P[i:j], j

i2 = [i for i, l in enumerate(P) if l.startswith('*2. The last sentence of [[rem:tl5-hf-level]]')]
assert len(i2) == 1
old, j = block_after(i2[0])
inew = [i for i in range(j, len(P)) if P[i] == 'New:'][0]
new, _ = block_after(inew)
print('old', len(old), 'new', len(new))
for l in old: print('  OLD|' + l)
for l in new: print('  NEW|' + l)
assert new[:len(old)][0] == old[0]

C = open(CH, encoding='utf-8').read().split('\n')
assert C[-1] == ''
C = C[:-1]
hits = [k for k in range(len(C) - len(old) + 1) if C[k:k + len(old)] == old]
print('old text occurrences (whole lines):', [h + 1 for h in hits])
if len(hits) != 1:
    sys.exit('STOP: old text of item 2 does not occur exactly once')
k = hits[0]
assert k + len(old) == len(C), 'old text is not at the end of the chapter'
# rem:tl5-hf-level must be the remark containing these lines
rl = [n for n, l in enumerate(C) if '{#rem:tl5-hf-level}' in l]
assert len(rl) == 1 and rl[0] < k
C = C[:k] + new + C[k + len(old):]
# Item 1: insert the section after the last line of rem:tl5-hf-level, one blank line before
C = C + [''] + body
open(CH, 'w', encoding='utf-8').write('\n'.join(C) + '\n')

# Crosswalk rows from the proof file, with N recomputed as the line of the label in the file at ffc41671
lab = re.compile(r'\{#([a-z]+:[a-z0-9-]+)\}')
labels = []
for n, l in enumerate(body, 1):
    for m in lab.finditer(l):
        labels.append((m.group(1), n))
print('labels in section:', len(labels))
ci = [i for i, l in enumerate(P) if l == '### Crosswalk rows'][0]
rows = []
for l in P[ci:]:
    if l.startswith('    ') and '\t' in l:
        f = l[4:].split('\t')
        assert len(f) == 4, f
        rows.append(f)
assert len(rows) == 22 == len(labels)
out = []
for (key, n), f in zip(labels, rows):
    assert f[0] == key, (f[0], key)
    assert f[1].startswith('paper/reader/proofs/P-HF34.md@PENDING:')
    oldn = int(f[1].rsplit(':', 1)[1])
    print('%-26s file %4d  (row said %4d)' % (key, n, oldn))
    out.append('\t'.join([key, '%s:%d' % (SRC, n), f[2], f[3]]))

W = open(CW, encoding='utf-8').read().split('\n')
assert W[-1] == ''
W = W[:-1]
ri = [i for i, l in enumerate(W) if l.split('\t')[0] == 'rem:tl5-hf-level']
assert len(ri) == 1
r = ri[0]
f = W[r].split('\t')
assert len(f) == 4
f[3] = f[3] + '; points to sec:tl5-hf4, the level-4 version (P-HF34 item 2)'
W[r] = '\t'.join(f)
W = W[:r + 1] + out + W[r + 1:]
open(CW, 'w', encoding='utf-8').write('\n'.join(W) + '\n')
print('done')
