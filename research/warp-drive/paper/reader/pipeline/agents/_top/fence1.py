import sys
def blocks(t):
    out=[];cur=None
    for l in t.split('\n'):
        if l.lstrip().startswith('```'):
            if cur is None: cur=[]
            else: out.append(cur); cur=None
            continue
        if cur is not None: cur.append(l.rstrip())
    return out
a=open(sys.argv[1],encoding='utf-8').read(); b=open(sys.argv[2],encoding='utf-8').read()
ba,bb=blocks(a),blocks(b)
print('fences', len(ba), 'equal' if ba==bb else 'DIFFER')
long=[(i,len(l)) for i,l in enumerate(b.split('\n'),1) if len(l)>121]
print('long lines >121:', long)
