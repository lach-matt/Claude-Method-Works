import sys, re
W=int(sys.argv[2]) if len(sys.argv)>2 else 119
p=sys.argv[1]
text=open(p,encoding='utf-8').read()
head,sep,tail=text.partition('\n### Placement')
blocks=head.split('\n\n')
BAD=re.compile(r'^(\+ |- |\* |> |#|=|\|)')
def wrap(words):
    out=[];cur=[]
    for w in words:
        if cur and len(' '.join(cur+[w]))>W:
            nxt=[w]
            while BAD.match(' '.join(nxt)+' ') and len(cur)>1:
                nxt=[cur.pop()]+nxt
            out.append(cur);cur=nxt
        else: cur.append(w)
    if cur: out.append(cur)
    return [' '.join(l) for l in out]
res=[]
for b in blocks:
    ls=b.split('\n')
    if any(l.startswith('    ') for l in ls) or any(l.startswith('#') for l in ls) or not b.strip():
        res.append(b); continue
    words=' '.join(l.strip() for l in ls).split(' ')
    words=[w for w in words if w!='']
    res.append('\n'.join(wrap(words)))
out='\n\n'.join(res)+(sep+tail if sep else '')
open(p,'w',encoding='utf-8').write(out)
bad=[(i+1,len(l)) for i,l in enumerate(out.split('\n')) if len(l)>121]
print('long lines:',bad[:40])
