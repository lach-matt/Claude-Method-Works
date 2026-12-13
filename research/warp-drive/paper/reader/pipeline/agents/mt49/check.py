import os
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
P=open(R+'proofs/P-T49.md',encoding='utf-8').read().split('\n')
def L(a,b): return P[a-1:b]
items={
 3:('33-s14-constraint-damping.md',(519,521),(525,528)),
 4:('33-s14-constraint-damping.md',(532,534),(538,541)),
 5:('34-s15-linearised.md',(545,545),(549,551)),
 6:('71-explicit-constants.md',(555,558),(562,566)),
 7:('71-explicit-constants.md',(572,574),(578,582)),
 9:('71-explicit-constants.md',(595,595),(599,599)),
 10:('71-explicit-constants.md',(603,609),(613,617)),
}
allch={f:open(R+'chapters/'+f,encoding='utf-8').read() for f in os.listdir(R+'chapters') if f.endswith('.md')}
for n,(f,o,nw) in items.items():
    old='\n'.join(L(*o)); new='\n'.join(L(*nw))
    txt=allch[f]
    lines=txt.split('\n')
    # whole-line occurrence
    cnt=sum(1 for i in range(len(lines)) if '\n'.join(lines[i:i+o[1]-o[0]+1])==old)
    at=[i+1 for i in range(len(lines)) if '\n'.join(lines[i:i+o[1]-o[0]+1])==old]
    tot=sum(t.count(old) for t in allch.values())
    newc=sum(t.count(new) for t in allch.values())
    print(n,f,'whole-line occ',cnt,at,'substring across chapters',tot,'new already present',newc, 'oldlines',o[1]-o[0]+1,'newlines',nw[1]-nw[0]+1)
