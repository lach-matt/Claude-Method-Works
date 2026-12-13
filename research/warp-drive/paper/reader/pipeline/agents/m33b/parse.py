import re,sys
P='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-G24b.md'
L=open(P,encoding='utf-8').read().split('\n')
# section 5 range
start=next(i for i,l in enumerate(L) if l.startswith('## 5. Placement'))
end=next(i for i,l in enumerate(L) if l.startswith('## 6. '))
secs=[]
cur=None
i=start
while i<end:
    l=L[i]
    m=re.match(r'^### (T\d+)\. (.*)$',l)
    if m:
        cur={'id':m.group(1),'head':l,'line':i+1,'fences':[],'pre':[]}
        secs.append(cur); i+=1; continue
    if cur is not None and l.startswith('```'):
        # fence
        lab=[x for x in L[max(cur['line'],i-3):i] if x.strip()]
        j=i+1
        body=[]
        while not L[j].startswith('```'):
            body.append(L[j]); j+=1
        cur['fences'].append({'open':l,'start':i+2,'body':body,'label':lab[-1] if lab else ''})
        i=j+1; continue
    i+=1
for s in secs:
    print(s['id'],s['line'],len(s['fences']),[ (f['open'],f['label'][:40],len(f['body'])) for f in s['fences']])
