import re,sys
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
L=open(R+'proofs/P-LB.md').read().split('\n')
files={2:'71-explicit-constants',3:'71-explicit-constants',4:'71-explicit-constants',5:'71-explicit-constants',6:'71-explicit-constants',
7:'00-front',8:'01-introduction',9:'03-theorems',10:'90-scope'}
# find blocks
blocks={}
i=0
cur=None
while i<len(L):
    m=re.match(r'^\*(\d+)\. ',L[i])
    if m: cur=int(m.group(1))
    if cur and re.search(r'Old, the|Old, the line',L[i]):
        j=i+2; old=[]
        while L[j]!='': old.append(L[j]); j+=1
        # find New
        k=j
        while not L[k].startswith('New,'): k+=1
        k+=2; new=[]
        while k<len(L) and L[k]!='': new.append(L[k]); k+=1
        blocks[cur]=(old,new,i+3,k-len(new)+1)
        i=k
    i+=1
for n,(old,new,lo,ln) in sorted(blocks.items()):
    txt=open(R+'chapters/'+files[n]+'.md').read()
    o='\n'.join(old)
    c=txt.count(o)
    # line number
    pos=txt.find(o); line=txt[:pos].count('\n')+1 if pos>=0 else None
    print(n, files[n], 'old lines',len(old),'occ',c,'at line',line,'| new lines',len(new), 'P-LB old starts',lo)
    # also check each old line individually occurs
    for x in old:
        if txt.count(x)!=1: print('   line occ',txt.count(x),repr(x[:60]))
