import re,sys
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
d=open(sys.argv[1]).read().split('\n')
# find "### 2.N. path, lines a–b" then "Old (lines a–b" then ```text block
i=0; res=[]
while i<len(d):
    m=re.match(r'### 2\.\d+\. (\S+), lines (\d+)–(\d+)',d[i])
    if m:
        f,a,b=m.group(1),int(m.group(2)),int(m.group(3))
        # find first ```text after Old
        j=i
        while not d[j].startswith('Old'): j+=1
        while d[j]!='```text': j+=1
        k=j+1
        while d[k]!='```': k+=1
        old=d[j+1:k]
        fl=open(R+f).read().split('\n')
        ok= fl[a-1:b]==old
        print(f,a,b,'MATCH' if ok else 'DIFF', len(old))
        if not ok:
            for x,y in zip(fl[a-1:b],old):
                if x!=y: print(' F:',repr(x)); print(' D:',repr(y))
        i=k
    i+=1
