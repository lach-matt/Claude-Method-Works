import sys,importlib.util,os
spec=importlib.util.spec_from_file_location('asm','/home/user/Claude-Method-Works/research/warp-drive/paper/reader/assemble.py')
a=importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
a.HERE=os.path.abspath('merged')
numbered,labels,p1=a.number(a.load())
final,cnum,order,p2=a.resolve(numbered,labels)
print('problems',p1+p2)
for k in ['sec:s14-exceptional','thm:t49-uniform','prop:t49-vector','thm:t49-point','cor:t49-right','sec:tab-t49','sec:tab-t49-res','prop:t49-six','eq:t49-shift']:
    print(k,labels[k])
long=[(n,len(l),l[:90]) for n,l in enumerate(final,1) if len(l)>121]
print('long lines after resolution:',len(long))
for x in long: print(x)
open('merged/PAPER.md','w').write('\n'.join(final))
