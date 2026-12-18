import re, sys, hashlib
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
S='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpub3/'
def parse(path, hdr_re, default_file=None):
    L=open(path).read().split('\n')
    texts=[]; cur=None; i=0
    while i<len(L):
        m=re.match(hdr_re,L[i])
        if m:
            cur={'name':m.group(1),'file':(m.group(2) if m.lastindex and m.lastindex>=2 and m.group(2) else default_file),'old':None,'new':None,'line':i+1}
            texts.append(cur)
        elif L[i] in ('```old','```new') and cur is not None:
            kind=L[i][3:]; j=i+1; buf=[]
            while L[j]!='```': buf.append(L[j]); j+=1
            cur[kind]=buf; cur[kind+'_line']=i+2; i=j
        i+=1
    return texts
def apply(texts, chapters, label):
    # check each old occurs exactly once as whole lines
    for t in texts:
        f=t['file']; C=chapters[f]
        old=t['old']; n=len(old)
        occ=[k for k in range(len(C)-n+1) if C[k:k+n]==old]
        if len(occ)!=1:
            print(label,t['name'],'occurrences',len(occ)); sys.exit(1)
        t['pos']=occ[0]
    # overlap check per file
    for f in set(t['file'] for t in texts):
        iv=sorted((t['pos'],t['pos']+len(t['old']),t['name']) for t in texts if t['file']==f)
        for a,b in zip(iv,iv[1:]):
            if a[1]>b[0]: print('OVERLAP',f,a,b); sys.exit(1)
    for f in set(t['file'] for t in texts):
        for t in sorted([t for t in texts if t['file']==f], key=lambda t:-t['pos']):
            C=chapters[f]; chapters[f]=C[:t['pos']]+t['new']+C[t['pos']+len(t['old']):]
if __name__=='__main__':
    tree=sys.argv[1]
    files=['71-explicit-constants.md','00-front.md','01-introduction.md','03-theorems.md','90-scope.md']
    ch={f:open(tree+'/chapters/'+f).read().split('\n') for f in files}
    pd0=parse(R+'proofs/P-D0.md', r'^### (T\d+)\. ', '71-explicit-constants.md')
    print('P-D0 texts',len(pd0),[t['name'] for t in pd0])
    assert all(t['old'] is not None and t['new'] is not None for t in pd0)
    apply(pd0,ch,'P-D0')
    print('71 after P-D0 md5',hashlib.md5('\n'.join(ch['71-explicit-constants.md']).encode()).hexdigest())
    if len(sys.argv)>2 and sys.argv[2]=='pd0only':
        pass
    else:
        ub=parse(R+'proofs/P-UB3.md', r'^#### (U\d+[a-z]?)\. (\S+\.md),', None)
        print('P-UB3 texts',len(ub))
        assert all(t['old'] is not None and t['new'] is not None for t in ub), [t['name'] for t in ub if t['old'] is None or t['new'] is None]
        apply(ub,ch,'P-UB3')
    for f in files:
        open(tree+'/chapters/'+f,'w').write('\n'.join(ch[f]))
    print('done')
