import re,sys,os,glob
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
src=open(R+'/proofs/P-K.md').read().split('\n')
# find placement items 2..9
items=[]
i=0
start=[k for k,l in enumerate(src) if l.startswith('### Placement')][0]
end=[k for k,l in enumerate(src) if l.startswith('### Crosswalk rows')][0]
lines=src[start:end]
cur=None
k=0
while k<len(lines):
    l=lines[k]
    m=re.match(r'^\*(\d+)\. (.*)',l)
    if m:
        cur={'n':int(m.group(1)),'head':l,'old':[],'new':[],'mode':None}
        items.append(cur)
    if cur is not None:
        if l.rstrip().endswith('Old:') :
            cur['mode']='old'; k+=1
            if k<len(lines) and lines[k]=='' : pass
            k+=0
        elif re.search(r'New(\s*\(.*\))?:\s*$',l) or l.startswith('New'):
            cur['mode']='new'
        elif cur['mode'] in('old','new'):
            cur[cur['mode']].append(l)
    k+=1
chapters={os.path.basename(p):open(p).read() for p in glob.glob(R+'/chapters/*.md')}
mp={2:'71-explicit-constants.md',3:'03-theorems.md',4:'46-s27-nonlinear.md',5:'46-s27-nonlinear.md',6:'63-own-data.md',7:'63-own-data.md',8:'90-scope.md',9:'90-scope.md'}
for it in items:
    if it['n'] not in mp: continue
    def strip(b):
        while b and b[0]=='': b=b[1:]
        while b and b[-1]=='': b=b[:-1]
        return b
    old=strip(it['old']); new=strip(it['new'])
    it['old']=old; it['new']=new
    t=chapters[mp[it['n']]]
    o='\n'.join(old)
    cnt=t.count(o)
    # line number
    pos=t.find(o)
    ln=t[:pos].count('\n')+1 if pos>=0 else None
    print(it['n'], mp[it['n']], 'count=',cnt,'line=',ln, 'oldlines=',len(old),'newlines=',len(new))
import json
json.dump([{k:v for k,v in it.items()} for it in items],open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pk/items.json','w'),ensure_ascii=False,indent=1)
