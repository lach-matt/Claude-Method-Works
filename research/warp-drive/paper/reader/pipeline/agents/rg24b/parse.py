import re,sys,json
src=open('/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-G24b.md').read()
ch=open('/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/33-s14-constraint-damping.md').read()
# split into T sections
secs=re.split(r'\n### (T\d+)\. ',src)
pairs=[]
for i in range(1,len(secs),2):
    name=secs[i]; body=secs[i+1]
    body=body.split('\n## ')[0]
    blocks=re.findall(r'```text\n(.*?)```',body,re.S)
    head=body.split('\n')[0]
    pairs.append((name,head,blocks))
out=[]
for name,head,blocks in pairs:
    print(name,len(blocks),head[:100])
    old,new=blocks[0],blocks[1]
    n=ch.count(old)
    pos=ch.find(old)
    ln=ch[:pos].count('\n')+1
    print('  count',n,'line',ln,'oldlines',old.count('\n'),'newlines',new.count('\n'))
    out.append(dict(name=name,head=head,old=old,new=new,blocks=blocks,start=pos,end=pos+len(old)))
json.dump(out,open('pairs.json','w'))
# overlap
iv=sorted([(o['start'],o['end'],o['name']) for o in out])
for a,b in zip(iv,iv[1:]):
    if a[1]>b[0]: print('OVERLAP',a,b)
    elif a[1]==b[0]: print('ADJACENT',a[2],b[2])
