import re,sys
rep=open('/home/user/Claude-Method-Works/research/warp-drive/paper/reader/notes/reports/APPC-PEND.md').read().split('\n')
app=open('/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-APPC2.md').read()
# find blocks: after a line containing "Old:" or "New:" (ending), take indented block
blocks=[]
i=0
cur=None
while i<len(rep):
    l=rep[i]
    m=re.match(r'^\*\*(E\d|P\d)\.',l)
    if m: cur=m.group(1)
    if l.rstrip().endswith('Old:') or l.rstrip().endswith('New:') or l.startswith('Old (line') or l.strip()=='New:':
        kind='old' if 'Old' in l else 'new'
        j=i+1
        while j<len(rep) and rep[j].strip()=='': j+=1
        b=[]
        while j<len(rep) and (rep[j].startswith('    ') or rep[j].strip()==''):
            b.append(rep[j]); j+=1
        while b and b[-1].strip()=='': b.pop()
        blocks.append((cur,kind,i+1,'\n'.join(x[4:] if x.startswith('    ') else x for x in b)))
        i=j; continue
    i+=1
import json
json.dump(blocks,open('blocks.json','w'),ensure_ascii=False,indent=1)
for c,k,ln,t in blocks:
    print(c,k,ln,'occ in P-APPC2:',app.count(t), 'lines',t.count('\n')+1)
