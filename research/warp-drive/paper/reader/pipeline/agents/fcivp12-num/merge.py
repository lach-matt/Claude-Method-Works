import sys,re,os
S=sys.argv[1]
def rd(p): return open(os.path.join(S,p),encoding='utf-8').read()
def wr(p,s): open(os.path.join(S,p),'w',encoding='utf-8').write(s)
T1=rd('proofs/P-CIVP.md').split('\n'); T2=rd('proofs/P-CIVP2.md').split('\n')
def items(L):
    """return dict: item number -> list of (old_lines,new_lines) pairs from Placement"""
    i=L.index('### Placement'); end=len(L)
    for k in range(i+1,len(L)):
        if L[k].startswith('### Crosswalk rows'): end=k;break
    res={}; cur=None; k=i
    while k<end:
        m=re.match(r'^\*(\d+)\. ',L[k])
        if m: cur=int(m.group(1))
        if cur is not None and L[k].rstrip().endswith('Old:'):
            j=k+1
            while L[j]=='': j+=1
            old=[]
            while L[j]!='': old.append(L[j]); j+=1
            while not (L[j].rstrip().endswith('New:') or L[j].rstrip().endswith('New (after Block A):')): j+=1
            j+=1
            while L[j]=='': j+=1
            new=[]
            while j<end and L[j]!='': new.append(L[j]); j+=1
            res.setdefault(cur,[]).append((old,new)); k=j
        k+=1
    return res
I1=items(T1); I2=items(T2)
# Block A text
a=[i for i,l in enumerate(T1) if l.startswith('**Lemma {#lem:loc-cone-in}**')][0]
b=[i for i,l in enumerate(T1) if l.startswith('### Block B.')][0]
blockA=T1[a:b]
while blockA and blockA[-1]=='': blockA.pop()
# Block B text: heading through end of proof of thm:loc-cone-development (before ### Placement)
c=[i for i,l in enumerate(T1) if l=='### Placement'][0]
blockB=T1[b:c]
blockB[0]=blockB[0].replace('### Block B. ','### ')
while blockB and blockB[-1]=='': blockB.pop()
# Tier 2 section
d=[i for i,l in enumerate(T2) if l=='### Placement'][0]
sec2=T2[:d]
while sec2 and sec2[-1]=='': sec2.pop()
def apply(path,old,new):
    L=rd(path).split('\n'); n=len(old); hits=[x for x in range(len(L)-n+1) if L[x:x+n]==old]
    assert len(hits)==1,(path,old[:1],hits)
    x=hits[0]; L[x:x+n]=new; wr(path,'\n'.join(L))
ch83='chapters/83-localised-data.md'
L=rd(ch83).split('\n')
# anchors
x591=[i for i,l in enumerate(L) if l=="background's by uniqueness. ∎"]; assert len(x591)==1
x602=[i for i,l in enumerate(L) if l.startswith('### The static Killing field and the charge {#sec:loc-kid}')]; assert len(x602)==1
# item 4 (Tier 1) replace old paragraph
old4,new4=I1[4][0]
n=len(old4); h=[x for x in range(len(L)-n+1) if L[x:x+n]==old4]; assert len(h)==1
x4=h[0]
# build new chapter: up to 591 line, blank, blockA, blank, ... then from after 591 to x4: keep, replace old4 by new4, then up to 602: insert blockB, blank, sec2, blank
i591=x591[0]; i602=x602[0]
assert i591<x4<i602
new=L[:i591+1]+['']+blockA+L[i591+1:x4]+new4+L[x4+n:i602]+blockB+['']+sec2+['']+L[i602:]
wr(ch83,'\n'.join(new))
# Tier 1 item 3 (ch83), 5 (ch01), 6 (ch03), 7 (ch90)
apply(ch83,*I1[3][0])
apply('chapters/01-introduction.md',*I1[5][0])
apply('chapters/03-theorems.md',*I1[6][0])
apply('chapters/90-scope.md',*I1[7][0])
# Tier 2 item 4 first pair (ch90 opening)
apply('chapters/90-scope.md',*I2[4][0])
# Tier 2 item 8 (refs)
apply('chapters/98-references.md',*I2[8][0])
# Tier 1 item 10: [Ren90] after [Rac16]
R=rd('chapters/98-references.md').split('\n')
k=[i for i,l in enumerate(R) if l.startswith('- [Rac16]')][0]
j=k+1
while R[j].startswith('  '): j+=1
t1=T1; z=[i for i,l in enumerate(t1) if l.startswith('- [Ren90]')][0]
ren=[t1[z]]; q=z+1
while t1[q].startswith('  '): ren.append(t1[q]); q+=1
R[j:j]=ren
wr('chapters/98-references.md','\n'.join(R))
# Tier 2 item 7: insert theorems before thm:std-ctg-neighbourhood
A=rd('chapters/95-standard-results.md').split('\n')
k=[i for i,l in enumerate(A) if l.startswith('**Theorem {#thm:std-ctg-neighbourhood}**')][0]
z=[i for i,l in enumerate(T2) if l.startswith('**Theorem {#thm:std-cctw-existence}**')][0]
e=[i for i,l in enumerate(T2) if l.startswith('*8. The references')][0]
ins=T2[z:e]
while ins and ins[-1]=='': ins.pop()
A[k:k]=ins+['']
wr('chapters/95-standard-results.md','\n'.join(A))
print('merged')
