import re,sys
KW={'thm':'Theorem','lem':'Lemma','prop':'Proposition','cor':'Corollary','def':'Definition','rem':'Remark'}
def resolve(m):
    k=m.group(1)
    if k in KW: return KW[k]+' 99.999'
    if k=='eq': return '(99.999)'
    if k=='sec': return 'Section 99.99.99'
    if k=='ch': return 'Chapter 99'
    return m.group(0)
def rlen(l): return max(len(l),len(re.sub(r'\[\[([a-z]+):([a-z0-9\-]+)\]\]',resolve,l)))
BAD=re.compile(r'^(\+ |- |\* |> |#|=|\|)')
def wrap(text,W=120):
    words=text.split(' ')
    lines=[];cur=''
    i=0
    while i<len(words):
        w=words[i]
        cand=(cur+' '+w) if cur else w
        if rlen(cand)<=W or not cur:
            cur=cand; i+=1
        else:
            # can't add; start new line with w, but avoid bad start
            if BAD.match(w+' '):
                # move last word of cur to next line
                parts=cur.rsplit(' ',1)
                if len(parts)==2:
                    cur,last=parts
                    lines.append(cur); cur=last
                    continue
            lines.append(cur); cur=''
    if cur: lines.append(cur)
    return lines
def process(path,starts):
    L=open(path).read().split('\n')
    out=[];i=0
    while i<len(L):
        line=L[i]
        if any(line.startswith(s) for s in starts):
            j=i
            while j<len(L) and L[j].strip() and not L[j].startswith('    ') and not L[j].startswith('|'):
                j+=1
            para=' '.join(x.strip() for x in L[i:j])
            out.extend(wrap(para))
            i=j
        else:
            out.append(line); i+=1
    open(path,'w').write('\n'.join(out))
if __name__=='__main__':
    process(sys.argv[1],sys.argv[2:])
