import re,sys
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
P=open(R+'proofs/P-T49.md').read().split('\n')
def L(a,b): return '\n'.join(P[a-1:b])
olds={3:(L(559,561),'33-s14-constraint-damping.md'),4:(L(572,573),'33-s14-constraint-damping.md'),
5:(L(583,583),'34-s15-linearised.md'),6:(L(593,596),'71-explicit-constants.md'),7:(L(609,610),'71-explicit-constants.md')}
import glob
for k,(t,f) in olds.items():
    allc=0
    for g in sorted(glob.glob(R+'chapters/*.md')):
        s=open(g).read()
        c=s.count(t)
        if c: print(k, g.split('/')[-1], c, 'line', s[:s.find(t)].count('\n')+1)
        allc+=c
    print('text',k,'total',allc)
# text 1 anchor, text 2 anchors
s=open(R+'chapters/96-tables.md').read()
for a in ['*Used in* [[lem:s14-vector-distance]].','The trace and determinant numerators on Tangherlini space']:
    print(repr(a), s.count(a), [i+1 for i,l in enumerate(s.split('\n')) if a in l])
s=open(R+'chapters/33-s14-constraint-damping.md').read()
print(s.endswith('defined.\n'))
