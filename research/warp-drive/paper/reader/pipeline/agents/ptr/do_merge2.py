import sys,os,shutil,importlib.util
S='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/ptr'
exec(open(S+'/items2.py').read())
M=S+'/mergeT'
if os.path.exists(M): shutil.rmtree(M)
shutil.copytree(S+'/ub',M)
P=open('/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-TR.md').read()
sec=P[:P.index('### Placement')].rstrip('\n')
for k,(c,base,o,n) in I.items():
    f=M+'/chapters/'+CH[c]+'.md'; t=open(f).read()
    assert ('\n'+t+'\n').count('\n'+o+'\n')==1,k
    t=('\n'+t).replace('\n'+o+'\n','\n'+n+'\n',1)[1:]; open(f,'w').write(t)
f=M+'/chapters/71-explicit-constants.md'; t=open(f).read()
H='### The first constants of the linear theory {#sec:ec-linear}'
assert t.count('\n\n'+H+'\n')==1
t=t.replace('\n\n'+H+'\n','\n\n'+sec+'\n\n'+H+'\n'); open(f,'w').write(t)
spec=importlib.util.spec_from_file_location('asm',M+'/assemble.py'); asm=importlib.util.module_from_spec(spec); spec.loader.exec_module(asm)
numbered,labels,p1=asm.number(asm.load()); final,cnum,order,p2=asm.resolve(numbered,labels)
frag=set([x for k,(c,b,o,n) in I.items() for x in n.split('\n')]+sec.split('\n'))
raw=[]
for fn,lines in asm.load(): raw+=lines
L=[(len(fl),fl[:70]) for rl,fl in zip(raw,final) if rl in frag and len(fl)>121]
print('labels',{k:labels.get(k) for k in ['sec:tr','thm:tr-transfer','prop:tr-mu-small','eq:tr-split']})
print('long resolved',L[:5],len(L),'max',max(len(fl) for rl,fl in zip(raw,final) if rl in frag))
print('problems',(p1+p2)[:10])
