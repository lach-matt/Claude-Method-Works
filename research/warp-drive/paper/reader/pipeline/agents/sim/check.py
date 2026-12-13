import sys, os, re
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
sys.path.insert(0,R)
import lint, assemble
sim=open('71-explicit-constants.md',encoding='utf-8').read()
hits=lint.scan_text('sim71', sim, assembled=False)
print("lint hits on simulated chapter 71:", len(hits))
for h in hits[:30]: print(h)
pf=open(R+'/proofs/P-U71-small.md',encoding='utf-8').read()
hits=lint.scan_text('proof', pf, assembled=False)
print("lint hits on proof text:", len(hits))
for h in hits[:30]: print(h)
# assemble numbering with modified 71
chs=assemble.load()
chs=[(f,(sim.split('\n') if f.startswith('71-') else L)) for f,L in chs]
numbered, labels, problems = assemble.number(chs)
final, cnum, order, prob2 = assemble.resolve(numbered, labels)
print("problems:", problems[:5], prob2[:10], len(prob2))
# resolved line lengths of chapter 71 part
idx=[i for i,(f,L) in enumerate(numbered) if f.startswith('71-')][0]
# rebuild resolved lines for 71 only
def ref(mm):
    k=mm.group(1)+':'+mm.group(2)
    return labels.get(k,'[['+k+']]')
over=0
for i,ln in enumerate(numbered[idx][1],1):
    r=assemble.REF_RX.sub(ref, ln)
    if len(r)>121:
        over+=1; print("resolved long", i, len(r), r[:80])
print("resolved over-121 lines in 71:", over)
# labels referenced in proof file all defined?
refs=set(re.findall(r'\[\[([a-z]+):([a-z0-9][a-z0-9_\-]*)\]\]', pf))
undef=[k for k in refs if (k[0]+':'+k[1]) not in labels]
print("undefined refs in proof file:", undef)
# resolved lengths of the proof file lines (as if in chapter 71)
over=0
for i,ln in enumerate(pf.split('\n'),1):
    r=assemble.REF_RX.sub(ref, ln)
    if len(r)>121: over+=1; print("proof resolved long", i, len(r))
print("proof resolved over:", over)
for k in ['lem:cs-sharp','lem:uc-small-orders','prop:uc-d-small','rem:uc-small-reading','sec:cs-small','eq:cs-sharp','eq:uc-d-small']:
    print(k, labels.get(k))
