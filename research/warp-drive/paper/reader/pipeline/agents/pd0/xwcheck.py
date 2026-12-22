import re, os
R = 'repo'
P = open('P-D0.md', encoding='utf-8').read().split('\n')
# collect the nine bullet rows (joined continuation lines)
i = P.index('## 7. Crosswalk')
rows, cur = [], None
for ln in P[i:]:
    if ln.startswith('Notes to append'): break
    if ln.startswith('- '):
        if cur: rows.append(cur)
        cur = ln[2:]
    elif cur is not None and ln.startswith('  '):
        cur += ' ' + ln[2:]
if cur: rows.append(cur)
tsv = []
for r in rows:
    f = [x.strip() for x in r.split(' | ')]
    assert len(f) == 4, f
    tsv.append('\t'.join(f))
print(len(tsv), 'rows')
xf = os.path.join(R, 'crosswalk', '71-explicit-constants.tsv')
X = open(xf, encoding='utf-8').read().split('\n')
k = [j for j, l in enumerate(X) if l.startswith('thm:is-d0\t')]
assert len(k) == 1
X2 = X[:k[0]+1] + tsv + X[k[0]+1:]
open(xf, 'w', encoding='utf-8').write('\n'.join(X2))
ch = open(os.path.join(R, 'chapters', '71-explicit-constants.md'), encoding='utf-8').read()
labs = re.findall(r'\{#([^}\s]+)\}', ch)
xl = [l.split('\t')[0] for l in X2 if l.strip() and not l.startswith('#')]
hdr = [l for l in X2 if l.strip()][0]
print('header:', hdr[:60])
body = [l for l in X2 if l.strip()][1:] if not hdr.split('\t')[0] in labs else [l for l in X2 if l.strip()]
xl = [l.split('\t')[0] for l in body]
print('labels', len(labs), 'rows', len(xl), 'dupe labels in chapter', len(labs) - len(set(labs)))
print('missing rows', [l for l in labs if l not in xl][:10])
print('extra rows', [l for l in xl if l not in labs][:10])
print('order equal', xl == labs)
print('fields not 4', [l[:40] for l in body if len(l.split('\t')) != 4][:5])
