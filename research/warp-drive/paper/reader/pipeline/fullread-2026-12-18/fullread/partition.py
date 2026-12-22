import os, re, sys, hashlib
P='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters'
files=sorted(f for f in os.listdir(P) if f.endswith('.md'))
def printed(f):
    k=f.split('-')[0]
    order=[x.split('-')[0] for x in files]
    if k=='00': return 'front'
    if k in ('01','02','03','04','05','06','07','08','09','10'): return 'Ch %d'%int(k)
    if k=='90': return 'Ch 58'
    if k=='95': return 'App A'
    if k=='96': return 'App B'
    if k=='98': return 'Refs'
    groups=[(['20','48'],11),(['60','66'],41),(['70','71'],48),(['80','87'],50)]
    for (a,b),base in groups:
        seq=[x for x in order if a<=x[:2]<=b and x[:2]>=a]
        seq=[x for x in seq if x[:2]<=b]
        if k in seq: return 'Ch %d'%(base+seq.index(k))
    return '?'
TARGET=int(sys.argv[1]) if len(sys.argv)>1 else 160000
MAXU=int(TARGET*1.35)
units=[]
cur=[]; cursz=0
def flush():
    global cur,cursz
    if cur: units.append(cur); cur=[]; cursz=0
part=lambda f: f[:2] if f[:2] not in ('01','02','03','04','05','06','07','08','09','10','00') else 'front'
lastpart=None
for f in files:
    if f=='98-references.md': continue   # PUB-REF covers it
    path=os.path.join(P,f); lines=open(path,encoding='utf-8').read().split('\n')
    sz=sum(len(l.encode())+1 for l in lines)
    grp={'00':'A','01':'A','02':'A','03':'A','04':'A','05':'A','06':'A','07':'A','08':'A','09':'A','10':'A'}.get(f[:2],
        'B' if '20'<=f[:2]<='48' else 'C' if '60'<=f[:2]<='66' else 'D' if '70'<=f[:2]<='71' else 'E' if '80'<=f[:2]<='87' else 'F')
    if grp!=lastpart: flush(); lastpart=grp
    if sz<=MAXU:
        if cursz+sz>MAXU: flush()
        cur.append((f,1,len(lines),sz)); cursz+=sz
        if cursz>=TARGET: flush()
        continue
    flush()
    # split a large file at '## ' or '### ' headings
    cuts=[i for i,l in enumerate(lines) if re.match(r'#{2,3} ',l)]
    n=max(1,round(sz/TARGET)); goal=sz/n
    start=0; acc=0; bounds=[]
    sizes=[len(l.encode())+1 for l in lines]
    cum=[0]
    for s_ in sizes: cum.append(cum[-1]+s_)
    k=1
    while k<n:
        want=goal*k
        cand=[c for c in cuts if c>start and abs(cum[c]-want)<goal*0.45]
        if not cand: cand=[c for c in cuts if c>start]
        if not cand: break
        c=min(cand,key=lambda c: abs(cum[c]-want))
        bounds.append(c); start=c; k+=1
    edges=[0]+bounds+[len(lines)]
    for a,b in zip(edges,edges[1:]):
        units.append([(f,a+1,b,cum[b]-cum[a])])
flush()
out=[]
for i,u in enumerate(units,1):
    uid='RR%02d'%i
    desc='; '.join('%s %s L%d-%d'%(printed(f),f,a,b) for f,a,b,_ in u)
    out.append((uid,sum(x[3] for x in u),desc))
for uid,sz,desc in out: print(uid,sz,desc)
print(len(out),'units', sum(x[1] for x in out))
