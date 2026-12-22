# Merge P-APPCPEND blocks into chapter 87, Appendix C (with edits) as 97-approximant.md, refs into 98.
import sys, importlib.util, hashlib
tree=sys.argv[1]; pend=sys.argv[2]; edits_py=sys.argv[3]
ch=open(tree+'/chapters/87-ten-l5.md',encoding='utf-8').read().split('\n')
P=open(pend,encoding='utf-8').read().split('\n')
def block(start_pat, end_test):
    i=[k for k,l in enumerate(P) if l.startswith(start_pat)]; assert len(i)==1, start_pat; i=i[0]
    j=i
    while not end_test(j): j+=1
    return P[i:j+1]
b1=block('**Lemma {#lem:tl5-cip-fields}**', lambda j: P[j].rstrip().endswith('∎'))
# block 2: lemma through paragraph beginning "So the quantities"
k=[k for k,l in enumerate(P) if l.startswith('So the quantities |ℒ^J(2R̂ic)|')]; assert len(k)==1
k=k[0]; e=k
while P[e+1].strip(): e+=1
i2=[i for i,l in enumerate(P) if l.startswith('**Lemma {#lem:tl5-hf-residual}**')][0]
b2=P[i2:e+1]
print('block1 lines',len(b1),'block2 lines',len(b2))
# placement 1
L1=ch[1265]; assert L1=='exchanged and 2P + Q = 0. Other charts differ from these by diffeomorphisms of S³. ∎', L1
assert ch[1266]=='' and ch[1267].startswith('**Lemma {#lem:tl5-cip-causal}**')
L2=ch[3970]; assert L2.endswith('multiple of π(ê₄, f_j).'), L2
assert ch[3971]=='' and ch[3972].startswith('**Lemma {#lem:tl5-hf-commutator}**')
new=ch[:1266]+['']+b1+ch[1266:3971]+['']+b2+ch[3971:]
open(tree+'/chapters/87-ten-l5.md','w',encoding='utf-8').write('\n'.join(new))
print('chapter 87 now',len(new),'lines')
# appendix
spec=importlib.util.spec_from_file_location('ed',edits_py); ed=importlib.util.module_from_spec(spec); spec.loader.exec_module(ed)
app=open(tree+'/proofs/P-APPC2.md',encoding='utf-8').read()
for o,nw in ed.EDITS:
    c=app.count(o); assert c==1,(c,o[:60]); app=app.replace(o,nw)
A=app.split('\n')
end=[i for i,l in enumerate(A) if l=='### Placement'][0]
body=A[:end]
while body[-1]=='': body.pop()
open(tree+'/chapters/97-approximant.md','w',encoding='utf-8').write('\n'.join(body)+'\n')
open(tree+'/P-APPC2.edited.md','w',encoding='utf-8').write(app)
print('appendix lines',len(body))
# references
R=open(tree+'/chapters/98-references.md',encoding='utf-8').read()
for old,ins in ed.REFS:
    assert R.count(old)==1, old
    R=R.replace(old, ins+'\n'+old)
open(tree+'/chapters/98-references.md','w',encoding='utf-8').write(R)
