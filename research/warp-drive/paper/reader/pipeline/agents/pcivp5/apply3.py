import re,sys
M=sys.argv[1]; F=sys.argv[2]
P=open(F).read()
def between(a,b):
    i=P.index(a); j=P.index(b,i); return P[i:j].rstrip('\n')
A1=between('**Lemma {#lem:class-leaf-tame}**','### Block A2')
A2=between("Kato's iteration also solves",'### Block B.')
B=between('### Further dust families at the axes {#sec:loc-t5}','### Placement')
def cnt(s,a): return s.count(a)
def ins_before(s,anchor,text):
    assert s.count(anchor)==1,anchor; i=s.index(anchor); return s[:i]+text+'\n\n'+s[i:]
def ins_after(s,anchor,text):
    assert s.count(anchor)==1,anchor; i=s.index(anchor)+len(anchor); return s[:i]+'\n\n'+text+s[i:]
def repl(s,old,new):
    assert s.count(old)==1,(old[:60],s.count(old)); return s.replace(old,new)
pl=P[P.index('### Placement'):P.index('### Crosswalk rows')]
def oldnew(item):
    k=pl.index('*%d. '%item); seg=pl[k:]
    nxt=re.search(r'\n\*%d\. '%(item+1),seg); seg=seg[:nxt.start()] if nxt else seg
    o=seg.index('Old:\n\n')+6; n=seg.index('\n\nNew:\n\n'); old=seg[o:n]
    new=seg[n+len('\n\nNew:\n\n'):].strip('\n'); return old,new
c81=open(M+'chapters/81-class-system.md').read(); c83=open(M+'chapters/83-localised-data.md').read()
for it,ch in ((4,'83'),(5,'83'),(6,'81')):
    o,n=oldnew(it)
    if ch=='83': print('item',it,'count',c83.count(o+'\n')); c83=repl(c83,o+'\n',n+'\n')
    else: print('item',it,'count',c81.count(o+'\n')); c81=repl(c81,o+'\n',n+'\n')
c81=ins_before(c81,'### Cauchy stability with the dusts at the axes {#sec:class-axes-stability}',A1)
c81=ins_after(c81,'\nproof uses these observations.',A2)
c83=ins_after(c83,'are only bounded, or measures, are not covered ([[rem:loc-cone-scope]] (iii)).',B)
open(M+'chapters/81-class-system.md','w').write(c81); open(M+'chapters/83-localised-data.md','w').write(c83)
cw=P[P.index('### Crosswalk rows'):]
rows=[l for l in cw.split('\n') if '\t' in l]
def pick(labels): return [r for r in rows if r.split('\t')[0] in labels]
def ins_rows(path,after,new):
    L=open(path).read().split('\n')
    i=[k for k,l in enumerate(L) if l.split('\t')[0]==after]; assert len(i)==1,after
    L[i[0]+1:i[0]+1]=new; open(path,'w').write('\n'.join(L))
ins_rows(M+'crosswalk/81-class-system.tsv','rem:class-kato-model',pick({'eq:class-trace','lem:class-mixed-product','lem:class-kato-history','thm:class-kato-memory','rem:class-kato-memory'}))
ins_rows(M+'crosswalk/81-class-system.tsv','lem:class-leaf-reference',pick({'lem:class-leaf-tame','eq:class-leaf-tame'}))
ins_rows(M+'crosswalk/83-localised-data.tsv','rem:loc-axis-scope',[r for r in rows if 'loc-t5' in r.split('\t')[0]])
print('applied',len(rows))
