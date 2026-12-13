import sys
R = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
P = open(R + 'proofs/P-GRD.md', encoding='utf-8').read().split('\n')
chp = R + 'chapters/87-ten-l5.md'
text = open(chp, encoding='utf-8').read()
assert text.endswith('\n') and not text.endswith('\n\n')
C = text[:-1].split('\n')
assert len(C) == 5006, len(C)

def L(a, b):  # P-GRD lines a..b inclusive, 1-based
    return P[a-1:b]

# section: line 1 through last line of rem:tl5-hfg-powers (414)
assert P[0].startswith('### The sharpened constants {#sec:tl5-hfg}')
assert P[413].endswith('at 10 l5.') and P[414] == '' and P[415] == '### Placement'
section = L(1, 414)
old2, new2 = L(437, 439), L(443, 446)
old3, new3 = L(450, 452), L(456, 459)
assert P[435] == '' and P[439] == '' and P[440] == 'New:' and P[441] == '' and P[446] == ''
assert P[448] == '' and P[452] == '' and P[453] == 'New:' and P[454] == '' and P[459] == ''

def hits(old):
    m = len(old)
    return [k for k in range(len(C) - m + 1) if C[k:k+m] == old]

h2, h3 = hits(old2), hits(old3)
print('item2 old hits (1-based):', [k+1 for k in h2])
print('item3 old hits (1-based):', [k+1 for k in h3])
if len(h2) != 1 or len(h3) != 1:
    sys.exit('STOP: old text not unique')
# item 1 anchor: the last line of rem:tl5-hf4-level is line 5006
start = max(k for k, l in enumerate(C) if l.startswith('**Remark {#rem:tl5-hf4-level}**'))
print('rem:tl5-hf4-level starts at', start+1, '; last line', len(C), repr(C[-1]))
assert all(l != '' for l in C[start:]), 'paragraph not contiguous to EOF'
assert C[-1] == 'at 10 l5.'
# apply from bottom up so line numbers stay valid
k2, k3 = h2[0], h3[0]
assert k2 < k3
C = C + [''] + section
C = C[:k3] + new3 + C[k3+len(old3):]
C = C[:k2] + new2 + C[k2+len(old2):]
open(chp, 'w', encoding='utf-8').write('\n'.join(C) + '\n')
print('new length', len(C))
for i, l in enumerate(C):
    if l.startswith('### The sharpened constants'):
        print('section heading at', i+1)
