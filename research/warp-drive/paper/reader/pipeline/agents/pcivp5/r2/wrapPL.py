import re,sys
REF=re.compile(r'\[\[[a-z]+:[a-z0-9\-]+\]\]')
BAD=re.compile(r'^(\+ |\* |> |#|=|\||- )')
def eff(s): return len(REF.sub('X'*18,s))
def wrap(text):
    words=text.split()
    lines=[];cur=''
    for w in words:
        cand=(cur+' '+w) if cur else w
        if cur and (eff(cand)>120 or len(cand)>120):
            lines.append(cur);cur=w
        else: cur=cand
    if cur: lines.append(cur)
    for i in range(1,len(lines)):
        while BAD.match(lines[i]):
            a=lines[i-1].rsplit(' ',1); lines[i-1]=a[0]; lines[i]=a[1]+' '+lines[i]
    return lines
p=sys.argv[1]
paras=open(p).read().split('\n\n')
out=[];prev=''
for para in paras:
    if prev.rstrip().endswith('Old:') or para.startswith('#') or para.startswith('label\t') or '\t' in para:
        out.append(para)
    else:
        out.append('\n'.join(wrap(para)))
    prev=para
open(p,'w').write('\n\n'.join(out))
