import re,sys
W=120
BAD=re.compile(r'(\+ |- |\* |> |#|=|\||\d+\. )')
def wrap(text):
    words=text.split(' ')
    lines=[];cur=[]
    i=0
    while i<len(words):
        w=words[i]
        cand=(' '.join(cur+[w]))
        if len(cand)<=W or not cur:
            cur.append(w); i+=1
        else:
            # break before w; ensure next line doesn't start badly
            rest=' '.join(words[i:])
            k=len(cur)
            while BAD.match(' '.join(cur[k:]+words[i:i+1])+' ') and k>1 and BAD.match(rest) :
                break
            # move words back until the next line's start is ok
            j=len(cur)
            nxt=words[i:]
            while BAD.match(' '.join(nxt)) and j>1:
                j-=1
                nxt=cur[j:]+words[i:]
            lines.append(' '.join(cur[:j]))
            cur=cur[j:]
    if cur: lines.append(' '.join(cur))
    return lines
src=open(sys.argv[1]).read().split('\n')
out=[];para=[]
def flush():
    global para
    if para:
        out.extend(wrap(' '.join(para)))
        para=[]
for l in src:
    if l.strip()=='' or l.startswith('    ') or l.startswith('###'):
        flush()
        if l.startswith('    ') and len(l)>W:
            m=re.match(r'^(.*?\S)\s{2,}(\{#[^}]+\})$',l)
            if m:
                body,lab=m.groups()
                pad=max(2,W-len(body)-len(lab))
                l=body+' '*pad+lab
        out.append(l)
    else:
        para.append(l.strip())
flush()
open(sys.argv[2],'w').write('\n'.join(out))
for i,l in enumerate(out,1):
    if len(l)>W: print('LONG',i,len(l),l[:60])
    if i>1 and not l.startswith('    ') and not l.startswith('###') and BAD.match(l): print('START',i,l[:50])
