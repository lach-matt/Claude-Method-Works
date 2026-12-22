import sys,re
S='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/ptr'
exec(open(S+'/items.py').read())
form=sys.argv[1]; D=S+'/merge/'+form+'/chapters/'
P=open('/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-TR.md').read()
sec=P[:P.index('### Placement')].rstrip('\n')
if form=='B':
    pl=P[P.index('*1b. The section, form B only.*'):P.index('*2. ')]
    blocks=re.findall(r'(?:Old|New):\n\n(.*?)\n\n',pl,re.S)
    assert len(blocks)==4
    for o,n in [(blocks[0],blocks[1]),(blocks[2],blocks[3])]:
        assert ('\n'+sec+'\n').count('\n'+o+'\n')==1; sec=sec.replace(o,n)
for k,(c,oa,na,ob,nb) in I.items():
    f=D+CH[c]+'.md'; t=open(f).read()
    o,n=(oa,na) if (form=='A' or ob is None) else (ob,nb)
    assert ('\n'+t+'\n').count('\n'+o+'\n')==1,(form,k)
    t=('\n'+t).replace('\n'+o+'\n','\n'+n+'\n',1)[1:]
    open(f,'w').write(t)
f=D+'71-explicit-constants.md'; t=open(f).read()
H='### The first constants of the linear theory {#sec:ec-linear}'
assert t.count('\n\n'+H+'\n')==1
t=t.replace('\n\n'+H+'\n','\n\n'+sec+'\n\n'+H+'\n')
open(f,'w').write(t)
# resolved line lengths
sys.path.insert(0,S+'/merge/'+form)
import importlib.util
spec=importlib.util.spec_from_file_location('asm',S+'/merge/'+form+'/assemble.py'); asm=importlib.util.module_from_spec(spec); spec.loader.exec_module(asm)
numbered,labels,p1=asm.number(asm.load()); final,cnum,order,p2=asm.resolve(numbered,labels)
print(form,'labels',{k:labels[k] for k in ['sec:tr','thm:tr-transfer','eq:tr-split','prop:tr-fail']})
# map changed regions: report long lines among lines containing tr- refs or new text fragments
frag=[x for k,(c,oa,na,ob,nb) in I.items() for x in ((na if (form=='A' or ob is None) else nb).split('\n'))]+sec.split('\n')
fragset=set(frag)
raw=[]
for fn,lines in asm.load():
    raw+=lines
# lengths of resolved lines that correspond to raw lines in our fragments
long=[(len(fl),fl[:60]) for rl,fl in zip(raw,final) if rl in fragset and len(fl)>121]
print(form,'resolved lines of new text >121:',long[:5],'count',len(long))
print(form,'max resolved len of new text',max(len(fl) for rl,fl in zip(raw,final) if rl in fragset))
print(form,'problems',[p for p in p1+p2 if 'tr-' in p or 'undefined' in p][:20])
