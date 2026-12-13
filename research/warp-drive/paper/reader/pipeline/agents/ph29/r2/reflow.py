import re,sys
LAB=re.compile(r'\[\[(thm|lem|prop|cor|def|rem|sec|ch|app):[a-z0-9\-]+\]\]')
BAD=re.compile(r'^(\+ |- |\* |> |#|=|\|)')
def elen(t):
    r=re.sub(r'\[\[eq:[a-z0-9\-]+\]\]','(87.123)',t); r=LAB.sub('Proposition 87.123',r)
    return max(len(t),len(r))
def reflow(s,start,W=119):
    i=s.index(start); j=s.find("\n\n",i)
    if j<0: j=len(s)
    words=[w for w in ' '.join(x.strip() for x in s[i:j].split('\n')).split(' ') if w]
    o=[];cur=[]
    for w in words:
        if cur and elen(' '.join(cur+[w]))>W:
            nxt=[w]
            while (BAD.match(' '.join(nxt)) or nxt[0] in ('+','=','|','−','∘',':=','≤','<','×')) and len(cur)>1: nxt=[cur.pop()]+nxt
            o.append(' '.join(cur)); cur=nxt
        else: cur.append(w)
    o.append(' '.join(cur))
    return s[:i]+'\n'.join(o)+s[j:]
def check(s):
    return [(n,elen(l)) for n,l in enumerate(s.split('\n'),1) if '\t' not in l and (elen(l)>121 or (BAD.match(l) and not l.startswith('#') and not l.startswith('- ')) or '\\' in l)]

def para_bounds(s,anchor):
    k=s.index(anchor)
    i=s.rfind("\n\n",0,k); i=0 if i<0 else i+2
    j=s.find("\n\n",k); j=len(s) if j<0 else j
    return i,j
def reflow_at(s,anchor,W=119):
    i,j=para_bounds(s,anchor)
    blk=s[i:j]
    assert not any(l.startswith('    ') for l in blk.split('\n')), 'display in paragraph: '+anchor[:40]
    return reflow(s,blk.split('\n')[0] if s.count(blk.split('\n')[0])==1 else anchor,W) if s.count(blk.split('\n')[0])==1 else reflow_span(s,i,j,W)
def reflow_span(s,i,j,W=119):
    words=[w for w in ' '.join(x.strip() for x in s[i:j].split('\n')).split(' ') if w]
    o=[];cur=[]
    for w in words:
        if cur and elen(' '.join(cur+[w]))>W:
            nxt=[w]
            while (BAD.match(' '.join(nxt)) or nxt[0] in ('+','=','|','−','∘',':=','≤','<','×')) and len(cur)>1: nxt=[cur.pop()]+nxt
            o.append(' '.join(cur)); cur=nxt
        else: cur.append(w)
    o.append(' '.join(cur))
    return s[:i]+'\n'.join(o)+s[j:]
def reflow_lines(s,first,last,W=119):
    # reflow the span from the line containing `first` through the line containing `last` (single paragraph portion)
    a=s.index(first); a=s.rfind('\n',0,a)+1
    b=s.index(last,a); b=s.find('\n',b); b=len(s) if b<0 else b
    return reflow_span(s,a,b,W)
class Ed:
    def __init__(self,p): self.p=p; self.s=open(p).read()
    def rep(self,old,new):
        c=self.s.count(old); assert c==1,(c,old[:70]); self.s=self.s.replace(old,new)
    def save(self): open(self.p,'w').write(self.s); return check(self.s)
