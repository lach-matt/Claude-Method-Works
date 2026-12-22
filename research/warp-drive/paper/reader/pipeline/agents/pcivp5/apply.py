import re,sys,os
S=os.path.dirname(os.path.abspath(__file__))
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
civ=open(R+'/proofs/P-CIVP.md').read().split('\n')
me=open(R+'/proofs/P-CIVP5.md').read().split('\n')
def between(lines,start_pred,end_pred):
    i=next(k for k,l in enumerate(lines) if start_pred(l))
    j=next(k for k in range(i+1,len(lines)) if end_pred(lines[k]))
    return lines[i:j]
# Tier 1 blocks
civA=between(civ,lambda l:l.startswith('**Lemma {#lem:loc-cone-in}**'),lambda l:l.startswith('### Block B'))
civB=between(civ,lambda l:l.startswith('### Block B'),lambda l:l.startswith('### Placement'))
civB[0]=civB[0].replace('### Block B. ','### ')
# my blocks
A1=between(me,lambda l:l.startswith('In the coordinates (z, y) of [[lem:class-leaf]] near a point p'),lambda l:l.startswith('### Block A2'))
A2=between(me,lambda l:l.startswith('The text of this block goes into [[sec:class-kato]]'),lambda l:l.startswith('### Block B'))
A2[0]=A2[0].replace('The text of this block goes into [[sec:class-kato]] after [[rem:class-kato-model]]. ','')
B=between(me,lambda l:l.startswith('### Further dust families at the axes {#sec:loc-t5}'),lambda l:l.startswith('### Placement'))
def strip(b):
    while b and not b[-1].strip(): b.pop()
    return b
for b in (civA,civB,A1,A2,B): strip(b)
c83=open(S+'/chapters/83-localised-data.md').read().split('\n')
k=next(i for i,l in enumerate(c83) if l.endswith("background's by uniqueness. ∎"))
c83=c83[:k+1]+['']+civA+c83[k+1:]
# Tier 1 item 4 paragraph replacement
txt='\n'.join(c83)
i=txt.index('When these cone data carry no dust, their vacuum development')
j=txt.index('development.',i)+len('development.')
new4=open(S+'/item4.txt').read().strip()
txt=txt[:i]+new4+txt[j:]
c83=txt.split('\n')
k=next(i for i,l in enumerate(c83) if l.startswith('### The static Killing field'))
c83=c83[:k]+civB+['']+B+['']+c83[k:]
open(S+'/chapters/83-localised-data.md','w').write('\n'.join(c83))
c81=open(S+'/chapters/81-class-system.md').read().split('\n')
k=next(i for i,l in enumerate(c81) if l.startswith('### Cauchy stability with the dusts at the axes'))
c81=c81[:k]+A1+['']+c81[k:]
k=next(i for i,l in enumerate(c81) if l.startswith('### Cauchy stability off the axes'))
c81=c81[:k]+A2+['']+c81[k:]
t='\n'.join(c81)
old="polarisation of the waves for a non-radial family, and the limits that carry massless Vlasov matter are taken up in\n[[ch:vlasov]]."
new=old+" For the characteristic problem the same alternative at an axis, gradient a multiple of dv or of du,\ndecides whether a further family crosses a cone at its axis generator or is tangent to it ([[lem:loc-t5-dichotomy]])."
assert old in t; t=t.replace(old,new)
open(S+'/chapters/81-class-system.md','w').write(t)
print('applied')
