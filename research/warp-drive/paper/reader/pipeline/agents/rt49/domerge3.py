import re
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
M='merged/chapters/'
P=open(R+'proofs/P-T49.md').read().split('\n')
def L(a,b): return '\n'.join(P[a-1:b])
def blocks(start,end):
    # return the list of paragraphs (blank-line separated) between line start and end (exclusive)
    seg=P[start-1:end-1]; out=[]; cur=[]
    for ln in seg:
        if ln.strip()=='' :
            if cur: out.append('\n'.join(cur)); cur=[]
        else: cur.append(ln)
    if cur: out.append('\n'.join(cur))
    return out
def oldnew(hdr_line,next_hdr):
    b=blocks(hdr_line+1,next_hdr)
    # b[0]=old text, b[1]='New, ...', b[2]=new text
    assert b[1].startswith('New,'),b[1]
    return b[0],b[2]
texts={3:(517,530),4:(530,543),5:(543,553),6:(553,570),7:(570,588),9:(593,601),10:(601,621)}
files={3:'33-s14-constraint-damping.md',4:'33-s14-constraint-damping.md',5:'34-s15-linearised.md',6:'71-explicit-constants.md',7:'71-explicit-constants.md',9:'71-explicit-constants.md',10:'71-explicit-constants.md'}
import glob
pairs={}
for t,(a,b) in texts.items():
    o,n=oldnew(a,b); pairs[t]=(o,n)
    tot=sum(open(g).read().count(o) for g in glob.glob(R+'chapters/*.md'))
    s=open(R+'chapters/'+files[t]).read()
    print('text',t,'occurrences in all chapters',tot,'line',s[:s.find(o)].count('\n')+1, 'old lines',o.count('\n')+1,'new lines',n.count('\n')+1)
def rep(f,old,new):
    s=open(M+f).read(); c=s.count(old); assert c==1,(f,old[:60],c); s=s.replace(old,new); open(M+f,'w').write(s)
for t in [3,4,5,6,7,9,10]: rep(files[t],*pairs[t])
sec=L(1,332)
assert P[331].startswith('for h ∈ 𝖧.') and P[332]=='' , (P[331],P[332])
s=open(M+'33-s14-constraint-damping.md').read(); assert s.endswith('([[thm:t49-point]]).\n'); s+='\n'+sec+'\n'
open(M+'33-s14-constraint-damping.md','w').write(s)
tab=L(334,494); assert P[493].startswith('*Used in* [[prop:t49-pairs]]')
rep('96-tables.md',"*Used in* [[lem:s14-vector-distance]].\n\n### The trace and determinant numerators on Tangherlini space",
    "*Used in* [[lem:s14-vector-distance]].\n\n"+tab+"\n\n### The trace and determinant numerators on Tangherlini space")
print('merged ok')
