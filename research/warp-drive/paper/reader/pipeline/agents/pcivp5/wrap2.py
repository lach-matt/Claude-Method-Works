import re,sys
p=sys.argv[1]
L=open(p).read().split('\n')
REF=re.compile(r'\[\[(?!pending:)[a-z]+:[a-z0-9\-]+\]\]')
def eff(s): return len(REF.sub('X'*18,s))
START=re.compile(r'^(\((?:[a-z]|[ivx]+|F-[a-c]|N\d|M\d|M1′)\) |\*\*|\*[A-Z0-9(]|Row |- |For crosswalk|Rows )')
BAD=re.compile(r'^(\+ |\* |> |#|=|\||- )')
out=[];buf=[]
def flush():
    global buf
    if not buf: return
    words=' '.join(x.strip() for x in buf).split(' ')
    words=[w for w in words if w!='']
    lines=[];cur=''
    for w in words:
        cand=(cur+' '+w) if cur else w
        if cur and (eff(cand)>120 or len(cand)>120):
            if BAD.match(w+' ') and ' ' in cur:
                a,b=cur.rsplit(' ',1); lines.append(a); cur=b+' '+w
            else:
                lines.append(cur);cur=w
        else: cur=cand
    if cur: lines.append(cur)
    # fix bad starts
    for i in range(1,len(lines)):
        while BAD.match(lines[i]):
            a=lines[i-1].rsplit(' ',1)
            if len(a)<2: break
            lines[i-1]=a[0]; lines[i]=a[1]+' '+lines[i]
    out.extend(lines); buf=[]
for l in L:
    if not l.strip() or l.startswith('    ') or l.startswith('#'):
        flush(); out.append(l); continue
    if START.match(l) and (not buf or re.search(r'[.:;]\s*$|∎\s*$', buf[-1])): flush()
    buf.append(l)
flush()
open(p,'w').write('\n'.join(out))
bad=[(i+1,eff(x),len(x)) for i,x in enumerate(out) if eff(x)>121 or len(x)>121]
print('over:',bad[:20])
