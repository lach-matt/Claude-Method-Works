import re,sys
M='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pcivp5/merge2/'
P=open('/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-CIVP5.md').read()
def between(a,b):
    i=P.index(a); j=P.index(b,i); return P[i:j].rstrip('\n')
A1=between('In the coordinates (z, y) of [[lem:class-leaf]] near a point p','### Block A2')
A2=between("Kato's iteration also solves",'### Block B.')
B=between('### Further dust families at the axes {#sec:loc-t5}','### Placement')
def ins_after(s,anchor,text):
    assert s.count(anchor)==1,anchor; i=s.index(anchor)+len(anchor); return s[:i]+'\n\n'+text+s[i:]
def repl(s,old,new):
    assert s.count(old)==1,old[:60]; return s.replace(old,new)
c81=open(M+'chapters/81-class-system.md').read()
c81=ins_after(c81,'0.146 and 2.91. No proof uses these observations.',A1)
c81=ins_after(c81,'\nproof uses these observations.',A2)
# item 6
pl=P[P.index('### Placement'):P.index('### Crosswalk rows')]
def oldnew(item):
    k=pl.index('*%d. '%item); seg=pl[k:]
    nxt=re.search(r'\n\*%d\. '%(item+1),seg); seg=seg[:nxt.start()] if nxt else seg
    o=seg.index('Old:\n\n')+6; n=seg.index('\n\nNew:\n\n'); old=seg[o:n]
    new=seg[n+len('\n\nNew:\n\n'):].strip('\n')
    return old,new
o6,n6=oldnew(6); c81=repl(c81,o6+'\n',n6+'\n')
open(M+'chapters/81-class-system.md','w').write(c81)
c83=open(M+'chapters/83-localised-data.md').read()
o4,n4=oldnew(4); c83=repl(c83,o4+'\n',n4+'\n')
o5,n5=oldnew(5); c83=repl(c83,o5+'\n',n5+'\n')
c83=ins_after(c83,'are only bounded, or measures, are not covered ([[rem:loc-cone-scope]] (iii)).',B)
open(M+'chapters/83-localised-data.md','w').write(c83)
# crosswalk
cw=P[P.index('### Crosswalk rows'):]
rows=[l for l in cw.split('\n') if '\t' in l]
r81a=[r for r in rows if r.split('\t')[0] in ('eq:class-trace','lem:class-mixed-product','lem:class-kato-history','thm:class-kato-memory','rem:class-kato-memory')]
r81b=[r for r in rows if r.split('\t')[0] in ('lem:class-leaf-arc','eq:class-leaf-arc','lem:class-leaf-tame','eq:class-leaf-tame')]
r83=[r for r in rows if 'loc-t5' in r.split('\t')[0]]
def ins_rows(path,after_label,new):
    L=open(path).read().split('\n')
    i=[k for k,l in enumerate(L) if l.split('\t')[0]==after_label]; assert len(i)==1,after_label
    L[i[0]+1:i[0]+1]=new; open(path,'w').write('\n'.join(L))
ins_rows(M+'crosswalk/81-class-system.tsv','rem:class-kato-model',r81a)
ins_rows(M+'crosswalk/81-class-system.tsv','rem:class-leaf-numerics',r81b)
ins_rows(M+'crosswalk/83-localised-data.tsv','rem:loc-axis-scope',r83)
print('applied',len(r81a),len(r81b),len(r83))
