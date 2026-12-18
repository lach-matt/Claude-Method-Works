import json, sys
R = sys.argv[1] + '/chapters/'
src = open(sys.argv[2], encoding='utf-8').read().split('\n')
iA = src.index('### Block A. Addition to the planar shear at an axis')
iB = src.index('### Block B. The new section of chapter 83')
iP = src.index('### Placement')
blockA = src[iA+1:iB]
while blockA and not blockA[0].startswith('**Lemma'): blockA.pop(0)
while blockA and not blockA[-1].strip(): blockA.pop()
blockB = src[iB+1:iP]
while blockB and not blockB[0].startswith('### Developments'): blockB.pop(0)
while blockB and not blockB[-1].strip(): blockB.pop()
def rd(f): return open(R + f, encoding='utf-8').read().split('\n')
def wr(f, L): open(R + f, 'w', encoding='utf-8').write('\n'.join(L))
def rep(f, old, new):
    L = rd(f); n = len(old)
    hits = [i for i in range(len(L) - n + 1) if L[i:i+n] == old]
    assert len(hits) == 1, (f, old[0], len(hits))
    i = hits[0]; wr(f, L[:i] + new + L[i+n:]); return i + 1
# Block A
L = rd('81-class-system.md')
i = L.index('0.146 and 2.91. No proof uses these observations.'); assert L[i+1] == '' and L[i+2].startswith('### Cauchy stability')
wr('81-class-system.md', L[:i+1] + [''] + blockA + L[i+1:])
L = rd('83-localised-data.md')
j = L.index('### Null shells along the leaves {#sec:loc-shells}'); assert L[j-1] == ''
wr('83-localised-data.md', L[:j] + blockB + [''] + L[j:])
# items from placement section of the proof file
P = src[iP:]
k = 0; cnt = 0
fmap = {'ch:localised-data': '83-localised-data.md', 'ch:scope': '90-scope.md', 'ch:theorems': '03-theorems.md',
        'rem:loc-cone-local-scope': '83-localised-data.md', 'rem:civp-large-domain': '83-localised-data.md',
        'sec:loc-shells': '83-localised-data.md', 'rem:loc-axis-scope': '83-localised-data.md'}
while k < len(P):
    if P[k].endswith('Old:') and k + 2 < len(P):
        # find header start
        h = k
        while h > 0 and P[h-1].strip(): h -= 1
        head = ' '.join(P[h:k+1])
        f = None
        for key, val in fmap.items():
            if head.split('*')[1].find('[[' + key + ']]') >= 0: f = val; break
        o0 = k + 2; o1 = o0
        while P[o1].strip(): o1 += 1
        assert P[o1+1] == 'New:'
        n0 = o1 + 3; n1 = n0
        while n1 < len(P) and P[n1].strip(): n1 += 1
        at = rep(f, P[o0:o1], P[n0:n1]); cnt += 1
        print('applied', head[:40], f, at)
        k = n1
    k += 1
print('items', cnt)
