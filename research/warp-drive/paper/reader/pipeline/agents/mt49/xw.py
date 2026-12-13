import re,subprocess
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
P=open(R+'proofs/P-T49.md',encoding='utf-8').read().split('\n')
pinned=subprocess.run(['git','-C',R,'show','6ab0a0d0:./proofs/P-T49.md'],capture_output=True).stdout.decode('utf-8').split('\n')
assert pinned==P
def rows(a,b):
    out=[]
    for ln in P[a-1:b]:
        assert ln.startswith('    '), ln
        r=ln[4:]
        f=r.split('\t'); assert len(f)==4, f
        assert '@PENDING:' in f[1]
        f[1]=f[1].replace('paper/reader/proofs/P-T49.md@PENDING:','paper/reader/proofs/P-T49.md@6ab0a0d0:')
        # check line pin matches label
        lab=f[0]; rng=f[1].split(':')[-1]; first=int(rng.split('-')[0])
        assert '{#'+lab+'}' in P[first-1], (lab, first)
        out.append('\t'.join(f))
    return out
r33=rows(627,645); r96=rows(649,651)
print(len(r33),len(r96))
def rd(f): return open(R+'crosswalk/'+f,encoding='utf-8').read()
def wr(f,t): open(R+'crosswalk/'+f,'w',encoding='utf-8').write(t)
def note(f,label,text):
    t=rd(f); L=t.split('\n')
    idx=[i for i,l in enumerate(L) if l.split('\t')[0]==label]
    assert len(idx)==1,(f,label,idx)
    i=idx[0]; fl=L[i].split('\t'); assert len(fl)==4
    fl[3]=(fl[3]+'; '+text) if fl[3] else text
    L[i]='\t'.join(fl); wr(f,'\n'.join(L)); print(f,label,'line',i+1)
# ch33: append rows at end (after rem:s14-eps-ind-scope, the last row)
f='33-s14-constraint-damping.tsv'; t=rd(f)
assert t.endswith('\n'); last=t.rstrip('\n').split('\n')[-1]
assert last.startswith('rem:s14-eps-ind-scope\t')
n0=len(t.rstrip('\n').split('\n'))
wr(f,t+'\n'.join(r33)+'\n'); print(f,'rows',n0+1,'-',n0+len(r33))
# ch96: insert after sec:tab-a-vector
f='96-tables.tsv'; t=rd(f); L=t.split('\n')
i=[k for k,l in enumerate(L) if l.startswith('sec:tab-a-vector\t')]; assert len(i)==1; i=i[0]
assert L[i+1].startswith('sec:tab-s14-numerators\t')
L[i+1:i+1]=r96; wr(f,'\n'.join(L)); print(f,'rows',i+2,'-',i+1+len(r96))
note('33-s14-constraint-damping.tsv','eq:iv4-0-1','names sec:s14-exceptional: 𝖹₂ empty, 10⁻⁶ ∉ 𝖹, 𝖹 meets [5·10⁻¹¹, 10⁻⁶] (P-T49 text 3)')
note('33-s14-constraint-damping.tsv','rem:s14-eps-ind-scope','last sentence extended by prop:t49-vector and thm:t49-point (P-T49 text 4)')
note('34-s15-linearised.tsv','prop:iii-f1-2-3','proof of (e): Z_exc empty at the constants (P-T49 text 5)')
note('71-explicit-constants.tsv','prop:is-mult','open parentheticals replaced by cor:t49-right and thm:t49-point (P-T49 text 6)')
note('71-explicit-constants.tsv','rem:ec-point-outside','one sentence: 10⁻⁶ ∉ 𝖹, 𝖹_exc = ∅ (P-T49 text 7)')
note('71-explicit-constants.tsv','rem:is-summary','multiplicities below −101 are 1 (P-T49 text 9)')
note('71-explicit-constants.tsv','rem:sp-scope','x > 70 and multiplicities by cor:t49-right and thm:t49-point (P-T49 text 10)')
