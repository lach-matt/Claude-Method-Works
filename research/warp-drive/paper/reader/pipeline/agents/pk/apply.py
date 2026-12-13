import json,os,sys
S='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pk/sim'
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
items=json.load(open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pk/items.json'))
mp={2:'71-explicit-constants.md',3:'03-theorems.md',4:'46-s27-nonlinear.md',5:'46-s27-nonlinear.md',6:'63-own-data.md',7:'63-own-data.md',8:'90-scope.md',9:'90-scope.md'}
src=open(R+'/proofs/P-K.md').read().split('\n')
end=[k for k,l in enumerate(src) if l.startswith('### Placement')][0]
section=src[:end]
while section and section[-1]=='': section=section[:-1]
for it in items:
    n=it['n']
    if n not in mp: continue
    new=it['new']
    if n==6:
        # drop header continuation line
        new=[l for l in new if not l.startswith('k_P.", stay')]
        while new and new[0]=='': new=new[1:]
    p=os.path.join(S,'chapters',mp[n]); t=open(p).read()
    o='\n'.join(it['old']); nn='\n'.join(new)
    assert t.count(o)==1,(n)
    t=t.replace(o,nn); open(p,'w').write(t)
    print(n,'applied',len(new),'lines')
# insert section
p=os.path.join(S,'chapters','71-explicit-constants.md'); t=open(p).read()
anchor='under both.\n\n### The first constants of the linear theory {#sec:ec-linear}'
assert t.count(anchor)==1
t=t.replace(anchor,'under both.\n\n'+'\n'.join(section)+'\n\n### The first constants of the linear theory {#sec:ec-linear}')
open(p,'w').write(t)
print('inserted')
