import sys, re
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
S='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pcivp3/'
def lines(p): return open(p,encoding='utf-8').read().split('\n')
t1=lines(R+'proofs/P-CIVP.md'); t2=lines(R+'proofs/P-CIVP2.md'); t3=lines(R+'proofs/P-CIVP3.md')
def idx(L,pred):
    for i,l in enumerate(L):
        if pred(l): return i
    raise SystemExit('not found')
a0=idx(t1,lambda l:l.startswith('**Lemma {#lem:loc-cone-in}**'))
b0=idx(t1,lambda l:l.startswith('### Block B.'))
p1=idx(t1,lambda l:l.startswith('### Placement'))
blockA=t1[a0:b0]
blockB=['### '+t1[b0][len('### Block B. '):]]+t1[b0+1:p1]
p2=idx(t2,lambda l:l.startswith('### Placement'))
tier2=t2[:p2]
p3=idx(t3,lambda l:l.startswith('### Placement')) if any(l.startswith('### Placement') for l in t3) else len(t3)
tier3=t3[:p3]
def strip(L):
    while L and not L[-1].strip(): L=L[:-1]
    while L and not L[0].strip(): L=L[1:]
    return L
ch=R+'chapters/83-localised-data.md'
c=lines(S+'chapters/83-localised-data.md')
i=idx(c,lambda l:l.rstrip().endswith("background's by uniqueness. ∎"))
c=c[:i+1]+['']+strip(blockA)+c[i+1:]
k=idx(c,lambda l:l.startswith('### The static Killing field and the charge {#sec:loc-kid}'))
ins=strip(blockB)+['']+strip(tier2)+['']+strip(tier3)+['']
c=c[:k]+ins+c[k:]
open(S+'chapters/83-localised-data.md','w',encoding='utf-8').write('\n'.join(c))
print('ok', len(c))
# Tier 2 appendix entries
a=idx(t2,lambda l:l.startswith('**Theorem {#thm:std-cctw-existence}**'))
b=idx(t2,lambda l:l.startswith('*8. The references'))
app=strip(t2[a:b])
c95=lines(S+'chapters/95-standard-results.md')
j=idx(c95,lambda l:l.startswith('**Theorem {#thm:std-ctg-neighbourhood}**'))
c95=c95[:j]+app+['']+c95[j:]
open(S+'chapters/95-standard-results.md','w',encoding='utf-8').write('\n'.join(c95))
print('app ok')
# Tier 3 placement edits
import json
cj=json.load(open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/compose.json'))
def rep(fn,pairs):
    p=S+'chapters/'+fn
    t=open(p,encoding='utf-8').read()
    for o,n in pairs:
        cnt=t.count(o)
        assert cnt==1,(fn,cnt,o[:60])
        t=t.replace(o,n)
    open(p,'w',encoding='utf-8').write(t)
rep('83-localised-data.md',[(cj['o2'][1],cj['n2']),(cj['o3'][1],cj['n3']),(cj['o4'][1],cj['n4']),(cj['o4b'][1],cj['n4b']),
    (cj['o5'][1],cj['n5']),
    ('\nbounded or measure-valued.\n','\nbounded or measure-valued. Cone data near the background\'s that differ from it at the axes are developed on the\nwhole rectangle by [[thm:loc-axis]].\n')])
rep('81-class-system.md',[(cj['o7'][1],cj['n7'])])
rep('03-theorems.md',[(cj['o8'][1],cj['n8'])])
rep('90-scope.md',[(cj['o9'][1],cj['n9'])])
print('placement ok')
