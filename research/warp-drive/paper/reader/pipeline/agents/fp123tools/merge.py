# Scratch merge of proofs/P-F123.md into a copy of the reader tree. Writes only under the scratch directory.
import os, re, shutil, sys, subprocess
REPO = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
D = sys.argv[1]
if os.path.exists(D): shutil.rmtree(D)
os.makedirs(D)
for n in ['chapters', 'crosswalk']:
    shutil.copytree(REPO + n, D + '/' + n)
for n in ['assemble.py', 'lint.py', 'OUTLINE.md', 'STYLE.md']:
    shutil.copy(REPO + n, D + '/' + n)
if os.path.isdir(REPO + 'computations'): shutil.copytree(REPO + 'computations', D + '/computations')
P = open(REPO + 'proofs/P-F123.md', encoding='utf-8').read()
sec = P[:P.index('### Placement')].rstrip('\n')
pl = P[P.index('### Placement'):P.index('### Crosswalk rows')]
cw = P[P.index('### Crosswalk rows'):]
CH = {'2': '87-ten-l5.md', '3': '87-ten-l5.md', '4': '87-ten-l5.md', '5': '87-ten-l5.md', '6': '87-ten-l5.md',
      '7': '87-ten-l5.md', '8': '87-ten-l5.md', '9': '87-ten-l5.md', '10': '87-ten-l5.md', '11': '87-ten-l5.md',
      '12': '90-scope.md', '13': '01-introduction.md', '14': '03-theorems.md', '15': '00-front.md',
      '16': '95-standard-results.md', '17': '98-references.md'}
ms = list(re.finditer(r'(?m)^\*(\d+)\. ', pl))
ok = True
for k, m in enumerate(ms):
    n = m.group(1); e = ms[k + 1].start() if k + 1 < len(ms) else len(pl)
    t = pl[m.start():e]
    if n not in CH: continue
    t2 = re.sub(r'Old\n\(lines', 'Old (lines', t)
    pairs = re.findall(r'[Oo]ld(?: \(lines[^)]*\))?:\n\n(.*?)\n\nNew(?: \([^)]*\))?:\n\n(.*?)(?=\n\n(?:Old|\(ii\)|\*\d+\.)|\n*$)', t2, re.S)
    f = D + '/chapters/' + CH[n]
    src = open(f, encoding='utf-8').read()
    for old, new in pairs:
        c = src.count(old)
        i = src.find(old)
        whole = c == 1 and (i == 0 or src[i - 1] == '\n') and src[i + len(old)] == '\n'
        print('item %-3s %-24s count=%d whole-lines=%s line=%d' % (n, CH[n], c, whole, src[:i].count('\n') + 1 if c else -1))
        if not whole: ok = False; continue
        src = src.replace(old, new)
    open(f, 'w', encoding='utf-8').write(src)
# item 1: insert the section
f = D + '/chapters/87-ten-l5.md'; t = open(f, encoding='utf-8').read().split('\n')
anchor = 'one these rules give; [[sec:tab-d-tables]] says where they differ.'
idx = [i for i, l in enumerate(t) if l == anchor]; assert len(idx) == 1
i = idx[0]; assert t[i + 1] == '' and t[i + 2].startswith('### Continuation beyond the seed {#sec:tl5-beyond}')
t = t[:i + 1] + [''] + sec.split('\n') + [''] + t[i + 2:]
open(f, 'w', encoding='utf-8').write('\n'.join(t))
# item 16 (ii) and (iii)
it16 = pl[pl.index('*16. '):pl.index('*17. ')]
add = it16.split('continuing its paragraph (the numbers [2] and […] are the sources\' own):\n\n')[1].split('\n\n(iii)')[0]
ent = it16.split('with one blank line before:\n\n')[1].split('\n\nNo other entry changes.')[0]
f = D + '/chapters/95-standard-results.md'; t = open(f, encoding='utf-8').read().split('\n')
idx = [i for i, l in enumerate(t) if l == 'suitable Sobolev spaces" (p. 3).']; assert len(idx) == 1
i = idx[0]; assert t[i + 1] == ''
t = t[:i + 1] + add.split('\n') + [''] + ent.split('\n') + t[i + 1:]
open(f, 'w', encoding='utf-8').write('\n'.join(t))
# crosswalk rows
rows87 = [l.strip() for l in cw.split('Row for the crosswalk of [[app:standard-results]]')[0].split('\n') if l.startswith('    ') and '\t' in l]
rowsA = [l.strip() for l in cw.split('Row for the crosswalk of [[app:standard-results]]')[1].split('\n') if l.startswith('    ') and '\t' in l]
for fn, rows in [('87-ten-l5.tsv', rows87), ('95-standard-results.tsv', rowsA)]:
    p = D + '/crosswalk/' + fn; x = open(p, encoding='utf-8').read().rstrip('\n')
    have = {l.split('\t')[0] for l in x.split('\n')}
    for r in rows:
        assert r.split('\t')[0] not in have, r
        assert len(r.split('\t')) == 4, r
    open(p, 'w', encoding='utf-8').write(x + '\n' + '\n'.join(rows) + '\n')
print('rows', len(rows87), len(rowsA), 'all old texts whole and unique:', ok)
