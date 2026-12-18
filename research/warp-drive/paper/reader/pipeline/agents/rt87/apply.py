import sys, re
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
F=open(sys.argv[1],encoding='utf-8').read().split('\n')
blocks=[];inb=False
for i,l in enumerate(F,1):
    if l.startswith('```'):
        if inb: blocks.append(cur); inb=False
        else: inb=True; cur=[]
        continue
    if inb: cur.append(l)
# order in file: E1a old,new; E1b old,new; E2 old,new; E3 old,new; E4 new; E5 old,new
e1ao,e1an,e1bo,e1bn,e2o,e2n,e3o,e3n,e4,e5o,e5n=blocks
C=open(R+'chapters/87-ten-l5.md',encoding='utf-8').read().split('\n')
A=open(R+'proofs/P-APPC2.md',encoding='utf-8').read().split('\n')
def sub(X,a,old,new):
    assert X[a-1:a-1+len(old)]==old,(a)
    X[a-1:a-1+len(old)]=new
sub(C,11974,e2o,e2n); sub(C,10145,e1bo,e1bn); sub(C,10087,e1ao,e1an)
assert A[1255-1].endswith('B^(ab)_(ij,α).') and A[1256-1]==''
A[1255:1255]=['']+e4
sub(A,1244,e5o,e5n); sub(A,1231,e3o,e3n)
open('ch87.applied.md','w',encoding='utf-8').write('\n'.join(C))
open('appc.applied.md','w',encoding='utf-8').write('\n'.join(A))
print('ch87 lines',len(C)-12078+1,'delta; appc delta',len(A)-1538+1)
for lab in ['thm:tl5-hfaleph4','lem:tl5-hfxi-rates','def:tl5-hfaleph-constants']:
    print(lab,[i+1 for i,l in enumerate(C) if '{#'+lab+'}' in l])
for lab in ['sec:appc-spot','eq:appc-split','eq:appc-budgets','lem:appc-closing','sec:appc-outcomes']:
    print(lab,[i+1 for i,l in enumerate(A) if '{#'+lab+'}' in l])
i=[k for k,l in enumerate(A) if '{#sec:appc-spot}' in l][0]
print(repr(A[i-3][:60]),repr(A[i-2]),repr(A[i-1][:40]))
