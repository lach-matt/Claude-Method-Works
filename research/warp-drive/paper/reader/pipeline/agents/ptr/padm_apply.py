import re,sys
S='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/ptr'
P=open('/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-ADM.md').read().split('\n')
# locate items
idx={}
for i,l in enumerate(P):
    m=re.match(r'^\*(\d+)\. ',l)
    if m and int(m.group(1)) not in idx and i>290: idx[int(m.group(1))]=i
def block(k):
    i=idx[k]; j=idx[k+1]
    seg=P[i:j]
    # find Old line and New line
    oi=[n for n,l in enumerate(seg) if l.rstrip().endswith(':') and 'Old' in ' '.join(seg[:n+1])][0]
    ni=[n for n,l in enumerate(seg) if re.match(r'^New',l)][0]
    old='\n'.join(seg[oi+1:ni]).strip('\n')
    new='\n'.join(seg[ni+1:]).strip('\n')
    return old,new,seg[ni]
def partC():
    a=[i for i,l in enumerate(P) if l.startswith('**Remark {#rem:ec-point-outside}**')][0]
    b=a
    while P[b].strip(): b+=1
    return '\n'.join(P[a:b])
files={'71':S+'/h_71-explicit-constants.md','03':S+'/h_03-theorems.md','90':S+'/h_90-scope.md'}
out={k:open(v).read() for k,v in files.items()}
plan=[(k,'71') for k in range(31,45)]+[(49,'03'),(50,'03'),(51,'90'),(52,'90'),(53,'90')]
for k,c in plan:
    old,new,hdr=block(k)
    if k==33: new=partC()
    n=out[c].count(old)
    print(k,c,'old occurs',n,'| new header:',hdr[:40])
    if n==1: out[c]=out[c].replace(old,new)
for k,v in files.items():
    open(v.replace('/h_','/b_'),'w').write(out[k])
