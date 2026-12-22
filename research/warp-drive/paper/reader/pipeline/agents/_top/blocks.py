import re
r=open('notes/reviews/R-43-q.md').read()
fs=r[r.index('## Findings'):r.index('## Checked and found to hold')]
secs=re.split(r'\n### ',fs)[1:]
files={'m1':'90-scope.md','n1':'71-explicit-constants.md','n2':'71-explicit-constants.md','n3':'71-explicit-constants.md','n4':'43-s24-tame.md','n5':'43-s24-tame.md'}
for s in secs:
    key=s.split()[0]
    lines=s.split('\n')
    blocks=[];cur=None
    for l in lines:
        if l.startswith('    '):
            if cur is None: cur=[]
            cur.append(l[4:])
        else:
            if cur is not None: blocks.append(cur);cur=None
    if cur: blocks.append(cur)
    old,new=blocks[-2],blocks[-1]
    txt=open('chapters/'+files[key]).read()
    newt='\n'.join(new)
    oldt='\n'.join(old)
    print(key,'new present:',newt in txt,'old present:',oldt in txt, 'count new:',txt.count(newt))
