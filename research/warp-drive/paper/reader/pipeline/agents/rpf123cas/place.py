
# Apply the placement of P-F123 to a scratch copy and report each old text's occurrence count and line.
import sys, os
PF = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-F123.md'
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpf123/chapters/'
L = open(PF).read().split('\n')
def blk(a, b):  # 1-based inclusive
    return '\n'.join(L[a - 1:b])
items = [
    ('2', '87-ten-l5.md', (718, 726), (730, 742)),
    ('3', '87-ten-l5.md', (746, 747), (751, 752)),
    ('4', '87-ten-l5.md', (756, 762), (766, 773)),
    ('5a', '87-ten-l5.md', (778, 781), (785, 790)),
    ('5b', '87-ten-l5.md', (794, 795), (799, 801)),
    ('6', '87-ten-l5.md', (805, 808), (812, 818)),
    ('7', '87-ten-l5.md', (822, 823), (827, 829)),
    ('8', '87-ten-l5.md', (833, 858), (862, 878)),
    ('9', '87-ten-l5.md', (882, 897), (901, 912)),
    ('10a', '87-ten-l5.md', (917, 918), (922, 923)),
    ('10b', '87-ten-l5.md', (927, 930), (934, 937)),
    ('10c', '87-ten-l5.md', (941, 942), (946, 948)),
    ('11', '87-ten-l5.md', (952, 961), (965, 975)),
    ('12', '90-scope.md', (979, 990), (994, 1009)),
    ('13', '01-introduction.md', (1013, 1015), (1019, 1021)),
    ('14', '03-theorems.md', (1025, 1026), (1030, 1032)),
    ('15', '00-front.md', (1036, 1037), (1041, 1042)),
    ('16i', '95-standard-results.md', (1047, 1051), (1055, 1063)),
]
for name, f, o, n in items:
    old, new = blk(*o), blk(*n)
    assert old.strip() and new.strip(), name
    assert not L[o[0] - 2].strip() and not L[o[1]].strip(), (name, 'old block not delimited by blank lines')
    assert not L[n[0] - 2].strip() and not L[n[1]].strip(), (name, 'new block not delimited by blank lines')
    t = open(S + f).read()
    c = t.count(old)
    # whole-line check
    lines = t.split('\n')
    first = old.split('\n')[0]
    pos = [i + 1 for i, l in enumerate(lines) if l == first]
    print('%-4s %-24s count=%d first-line at %s' % (name, f, c, pos))
    if c == 1:
        t = t.replace(old, new)
        open(S + f, 'w').write(t)
# item 1: insert section 1..695 after the line "one these rules give; [[sec:tab-d-tables]] says where they differ."
f = S + '87-ten-l5.md'
t = open(f).read().split('\n')
anchor = 'one these rules give; [[sec:tab-d-tables]] says where they differ.'
idx = [i for i, l in enumerate(t) if l == anchor]
print('item 1 anchor at', [i + 1 for i in idx], 'next nonblank:', repr(t[idx[0] + 2][:60]) if idx else None)
sec = L[0:695]
assert L[694].startswith('[1/2, 7/2], the data on N would be smooth') or True
print('section last line:', L[694][:80])
i = idx[0]
assert t[i + 1] == '' and t[i + 2].startswith('### Continuation beyond the seed {#sec:tl5-beyond}')
t = t[:i + 1] + [''] + sec + [''] + t[i + 2:]
open(f, 'w').write('\n'.join(t))
# item 16 (ii): insert after the line ending "(p. 3)." in thm:std-ctg-neighbourhood
f = S + '95-standard-results.md'
t = open(f).read().split('\n')
idx = [i for i, l in enumerate(t) if l.endswith('(p. 3).') and 'Sobolev' in l]
print('item 16(ii) anchor at', [i + 1 for i in idx])
i = idx[0]
print('line after anchor:', repr(t[i + 1]), repr(t[i + 2][:50]))
new = L[1067:1077]
print('new entry first/last:', new[0][:60], '|', new[-1][-60:])
t = t[:i + 1] + [''] + new + t[i + 1:]
open(f, 'w').write('\n'.join(t))
