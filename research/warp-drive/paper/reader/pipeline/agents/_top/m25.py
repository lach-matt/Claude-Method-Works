import hashlib, sys
P = 'proofs/P-XITH.md'
CH = 'chapters/87-ten-l5.md'
XW = 'crosswalk/87-ten-l5.tsv'
commit = sys.argv[1]
src = open(P, encoding='utf-8').read()
assert hashlib.md5(src.encode()).hexdigest() == '41c48fb9a11cef43d8955a2704628236'
lines = src.split('\n')
pl = lines.index('### Placement')
ck = lines.index('### Check against the theorems with index Θ')
lem = lines[:pl]
while lem and lem[-1] == '':
    lem.pop()
assert '{#lem:tl5-hfxi-theta}' in lem[0]
place = lines[pl:ck]

def block(start):
    # the block of non-blank lines starting at index start
    out = []
    j = start
    while j < len(place) and place[j] != '':
        out.append(place[j]); j += 1
    return out, j

def item(k):
    i = [n for n, l in enumerate(place) if l.startswith('*%d. ' % k)][0]
    o = [n for n in range(i, len(place)) if place[n].endswith('Old:')][0]
    old, j = block(o + 2)
    nw = [n for n in range(j, len(place)) if place[n].startswith('New (')][0]
    # the "New (...)" note may wrap over lines; the block starts after the next blank line
    while place[nw] != '':
        nw += 1
    new, _ = block(nw + 1)
    return '\n'.join(old), '\n'.join(new)

ch = open(CH, encoding='utf-8').read()
assert hashlib.md5(ch.encode()).hexdigest().startswith('bd58f9c6')
for k, (lo, hi) in [(2, (13, 18)), (3, (1, 6)), (4, (1, 2))]:
    old, new = item(k)
    assert old.count('\n') + 1 == lo and new.count('\n') + 1 == hi, (k, old.count('\n'), new.count('\n'))
    assert ch.count(old) == 1, k
    ch = ch.replace(old, new)
anchor = 'in every interval that contains these. ∎\n\n**Remark {#rem:tl5-hfxi-what}**'
assert ch.count(anchor) == 1
ch = ch.replace(anchor, 'in every interval that contains these. ∎\n\n' + '\n'.join(lem) +
                '\n\n**Remark {#rem:tl5-hfxi-what}**')
open(CH, 'w', encoding='utf-8').write(ch)
md5 = hashlib.md5(ch.encode()).hexdigest()
assert md5.startswith('bc1425dd'), md5
# crosswalk
i = lines.index('### Crosswalk rows')
rows = [l.strip() for l in lines[i + 1:] if l.startswith('    ') and '\t' in l]
assert len(rows) == 3
rows = [r.replace('paper/reader/proofs/P-XITH.md@PENDING:', 'paper/reader/proofs/P-XITH.md@%s:' % commit) for r in rows]
assert all('@%s:' % commit in r for r in rows)
assert '{#lem:tl5-hfxi-theta}' in lines[0]
xw = open(XW, encoding='utf-8').read().rstrip('\n').split('\n')
lab = lambda r: r.split('\t')[0]
byl = {lab(r): r for r in rows}
out = []
done = set()
for r in xw:
    L = lab(r)
    if L in ('sec:tl5-hfxi', 'rem:tl5-hfxi-what'):
        assert byl[L].split('\t')[1].startswith(r.split('\t')[1] + '; ')
        out.append(byl[L]); done.add(L)
    else:
        out.append(r)
    if L == 'lem:tl5-hfxi-choices':
        out.append(byl['lem:tl5-hfxi-theta']); done.add('lem:tl5-hfxi-theta')
assert done == set(byl), done
open(XW, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('ok', md5, len(ch.split('\n')) - 1, len(out))
