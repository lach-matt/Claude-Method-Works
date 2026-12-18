import re,sys
M=sys.argv[1]
P=open('/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-CLD.md').read()
block=P[P.index('Let Σ be a slice {τ = const}'):P.index('### Placement')]
block=block[:block.index('the second. ∎')+len('the second. ∎')]
pl=P[P.index('### Placement'):P.index('### Crosswalk rows')]
items=re.split(r'\n(?=\*\d+\. )',pl)[1:]
c81=open(M+'chapters/81-class-system.md').read(); c83=open(M+'chapters/83-localised-data.md').read()
def doit(text,old,new):
    assert text.count(old)==1,(old[:80],text.count(old)); return text.replace(old,new)
for it in items:
    n=int(re.match(r'\*(\d+)\.',it).group(1))
    pairs=re.findall(r'(?:Old|First old|Second old):\n\n(.*?)\n\n(?:New|First new|Second new)(?:[^\n]*?):\n\n(.*?)(?=\n\n(?:Second old|First old|\*\d+\.|$)|\Z)',it,re.S)
    if n==1:
        old=re.search(r'Old:\n\n(.*?)\n\nNew: the text',it,re.S).group(1)
        c81=doit(c81,old,block)
        continue
    for old,new in pairs:
        old=old.strip('\n'); new=new.strip('\n')
        if n in (7,13,14):
            c83=doit(c83,old,new)
        else:
            c81=doit(c81,old,new)
open(M+'chapters/81-class-system.md','w').write(c81); open(M+'chapters/83-localised-data.md','w').write(c83)
# crosswalk rows
cw=P[P.index('### Crosswalk rows'):P.index('Changed rows:')]
rows=re.findall(r'Row (\d+)\. (.*?)(?=\nRow \d+\.|\nRows for|\Z)',cw,re.S)
recs={}
for num,body in rows:
    body=' '.join(body.split())
    f=body.split('; ',3)
    if len(f)<4: f+=['']*(4-len(f))
    recs[int(num)]='\t'.join(f).rstrip('.')
def ins(path,after,new):
    L=open(path).read().split('\n')
    i=[k for k,l in enumerate(L) if l.split('\t')[0]==after]; assert len(i)==1,after
    L[i[0]+1:i[0]+1]=new; open(path,'w').write('\n'.join(L))
ins(M+'crosswalk/81-class-system.tsv','lem:class-planar-shear',[recs[i] for i in range(1,9)])
ins(M+'crosswalk/81-class-system.tsv','lem:class-leaf-differences',[recs[i] for i in range(9,17)])
print('P-CLD applied', len(items), len(recs))
