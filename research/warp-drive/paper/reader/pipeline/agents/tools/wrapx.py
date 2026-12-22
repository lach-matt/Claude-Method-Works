import re
BAD=re.compile(r'^(\+ |- |\* |> |#|=|\||\[[0-9])')
def wrap(text,W=119,indent='',first=None):
    words=[w for w in text.split() if w]
    out=[];cur=[]
    pre=first if first is not None else indent
    def L(c,first_line): return len((pre if first_line else indent)+' '.join(c))
    for w in words:
        if cur and L(cur+[w],not out)>W:
            nxt=[w]
            while BAD.match(' '.join(nxt)+' ') and len(cur)>1:
                nxt=[cur.pop()]+nxt
            out.append(cur);cur=nxt
        else: cur.append(w)
    if cur: out.append(cur)
    res=[]
    for i,c in enumerate(out):
        res.append((pre if i==0 else indent)+' '.join(c))
    return '\n'.join(res)
