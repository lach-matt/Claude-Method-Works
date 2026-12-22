import json,sys,os
W=sys.argv[1]   # scratch reader dir
mode=sys.argv[2] if len(sys.argv)>2 else 'alone'
S='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/'
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
c=json.load(open(S+'compose3.json'))
t3=open(R+'proofs/P-CIVP3.md',encoding='utf-8').read().split('\n### Placement')[0].rstrip('\n')
def rd(f): return open(os.path.join(W,'chapters',f),encoding='utf-8').read()
def wr(f,t): open(os.path.join(W,'chapters',f),'w',encoding='utf-8').write(t)
def rep(t,o,n,f):
    lines=t.split('\n'); ol=o.split('\n'); k=len(ol)
    hits=[i for i in range(len(lines)-k+1) if lines[i:i+k]==ol]
    assert len(hits)==1,(f,len(hits),o[:60])
    i=hits[0]; return '\n'.join(lines[:i]+n.split('\n')+lines[i+k:])
f='83-localised-data.md'; t=rd(f)
key='### Null shells along the leaves {#sec:loc-shells}'
assert t.count('\n'+key+'\n')==1
t=t.replace('\n'+key+'\n','\n'+t3+'\n\n'+key+'\n')
sfx='_shell' if mode=='shell' else ''
for o,n in [('o2','n2'),('o3a','n3a'),('o3b','n3b'),('o4','n4'),('o5','n5'),('o6','n6'),('o7','n7')]:
    t=rep(t,c[o][1],c[n],f)
wr(f,t)
for f,o,n in [('81-class-system.md','o8','n8'),('03-theorems.md','o9','n9'),('90-scope.md','o10','n10')]:
    wr(f,rep(rd(f),c[o][1],c[n],f))
print('merged',mode)
rw=json.load(open(S+'rewrap.json'))
f='83-localised-data.md'; wr(f,rep(rd(f),rw['old'],rw['new'],f)); print('rewrap ok')
