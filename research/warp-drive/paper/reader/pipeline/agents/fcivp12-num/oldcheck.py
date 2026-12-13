import sys,glob,os
root=sys.argv[1] if len(sys.argv)>1 else '.'
chap={f:open(f,encoding='utf-8').read().split('\n') for f in sorted(glob.glob(os.path.join(root,'chapters/*.md')))}
for pf in sys.argv[2:]:
    L=open(pf,encoding='utf-8').read().split('\n')
    i=L.index('### Placement')
    k=i
    while k<len(L):
        if L[k].rstrip().endswith('Old:'):
            j=k+1
            while L[j]=='' : j+=1
            blk=[]
            while j<len(L) and L[j]!='':
                blk.append(L[j]); j+=1
            hits=[]
            for f,cl in chap.items():
                n=len(blk)
                for a in range(len(cl)-n+1):
                    if cl[a:a+n]==blk: hits.append((os.path.basename(f),a+1))
            print(os.path.basename(pf),'line',k+1,'block',len(blk),'lines ->',hits)
            k=j
        k+=1
