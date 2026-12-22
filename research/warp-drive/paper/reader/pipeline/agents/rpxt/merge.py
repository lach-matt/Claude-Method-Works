import sys, re
R = sys.argv[1]  # reader dir in scratch tree
src = open(R + '/proofs/P-XT.md').read().split('\n')
# subsection: from line 1 through the remark (before "### Placement")
end = src.index('### Placement')
sub = src[:end]
while sub and sub[-1] == '': sub.pop()
ch = open(R + '/chapters/87-ten-l5.md').read().split('\n')
def replace_once(lines, old, new):
    n = len(old); hits = [i for i in range(len(lines) - n + 1) if lines[i:i+n] == old]
    assert len(hits) == 1, (old[0][:60], hits)
    i = hits[0]
    return lines[:i] + new + lines[i+n:], i
def block(tag):
    # quoted 4-space-indented block following "Old:" / "New:" within the placement item
    pass
pl = src[end:]
def quoted_after(marker, start):
    i = start
    while not pl[i].rstrip().endswith(marker): i += 1
    i += 1
    while pl[i] == '': i += 1
    out = []
    while i < len(pl) and pl[i].startswith('    '):
        out.append(pl[i][4:]); i += 1
    return out, i
i2 = next(i for i, l in enumerate(pl) if l.startswith('*2.'))
old2, j = quoted_after('Old:', i2); new2, j = quoted_after('New:', j)
i3 = next(i for i, l in enumerate(pl) if l.startswith('*3.'))
old3, j = quoted_after('Old:', i3); new3, j = quoted_after('New:', j)
print('old2', len(old2), 'new2', len(new2), 'old3', len(old3), 'new3', len(new3))
# insertion point
anchor = '[[thm:tl5-wg-data]] the rest. ∎'
head = '### Double-null coordinates for a metric close to the background {#sec:tl5-dn}'
ia = [i for i, l in enumerate(ch) if l == anchor]; ih = [i for i, l in enumerate(ch) if l == head]
assert len(ia) == 1 and len(ih) == 1 and ih[0] == ia[0] + 2 and ch[ia[0]+1] == '', (ia, ih)
print('anchor line', ia[0] + 1, 'heading line', ih[0] + 1)
ch2 = ch[:ia[0]+1] + [''] + sub + [''] + ch[ia[0]+2:]
ch2, k2 = replace_once(ch2, old2, new2); print('edit2 at', k2 + 1)
ch2, k3 = replace_once(ch2, old3, new3); print('edit3 at', k3 + 1)
open(R + '/chapters/87-ten-l5.md', 'w').write('\n'.join(ch2))
# crosswalk
ib = next(i for i, l in enumerate(pl) if l.startswith('### Crosswalk rows'))
rows = [l[4:] for l in pl[ib:] if l.startswith('    ')]
assert len(rows) == 21, len(rows)
rows = [r.replace('@PENDING:', '@9d133b0c:') for r in rows]
cw = open(R + '/crosswalk/87-ten-l5.tsv').read().split('\n')
ic = [i for i, l in enumerate(cw) if l.startswith('cor:tl5-wg-data-first-stage\t')]
assert len(ic) == 1
cw2 = cw[:ic[0]+1] + rows + cw[ic[0]+1:]
open(R + '/crosswalk/87-ten-l5.tsv', 'w').write('\n'.join(cw2))
# label order check: labels of the subsection in chapter order vs rows
labs = re.findall(r'\{#([a-z]+:[a-z0-9-]+)\}', '\n'.join(sub))
print('labels', len(labs), 'rows match order:', labs == [r.split('\t')[0] for r in rows])
for r in rows: assert len(r.split('\t')) == 4, r
