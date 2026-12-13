import re,sys
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
S=sys.argv[1]
L=open(R+'proofs/P-LB.md').read().split('\n')
files={2:'71-explicit-constants',3:'71-explicit-constants',4:'71-explicit-constants',5:'71-explicit-constants',6:'71-explicit-constants',
7:'00-front',8:'01-introduction',9:'03-theorems',10:'90-scope'}
# explicit line ranges (1-based, inclusive) in P-LB for old and new
rng={2:((273,282),(286,298)),3:((305,313),(317,333)),4:((338,340),(344,348)),5:((352,352),(356,357)),
     6:((361,363),(367,372)),7:((376,381),(385,391)),8:((395,399),(403,409)),9:((413,419),(423,430)),10:((434,435),(439,444))}
for n,((a,b),(c,d)) in rng.items():
    old='\n'.join(L[a-1:b]); new='\n'.join(L[c-1:d])
    p=S+'/chapters/'+files[n]+'.md'
    t=open(p).read()
    assert t.count(old)==1,(n,t.count(old))
    t=t.replace(old,new); open(p,'w').write(t)
# insert section: P-LB lines 1..253
sec='\n'.join(L[0:253])
p=S+'/chapters/71-explicit-constants.md'
t=open(p).read()
anchor='[[rem:ec-not-evaluated]] says where those\nstop.\n\n### An upper bound for the accounted loss {#sec:ec-upper}'
assert t.count(anchor)==1
t=t.replace(anchor,'[[rem:ec-not-evaluated]] says where those\nstop.\n\n'+sec+'\n\n### An upper bound for the accounted loss {#sec:ec-upper}')
open(p,'w').write(t)
print('merged')
