import sys,subprocess,os
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
sys.path.insert(0,R); os.chdir(R)
import assemble as a
n,l,p1=a.number(a.load()); f,c,o,p2=a.resolve(n,l)
over=[(i+1,len(x)) for i,x in enumerate(f) if len(x)>121]
print('assembled lines',len(f),'over 121:',over[:10],len(over))
P=open(R+'proofs/P-T49.md',encoding='utf-8').read().split('\n')
blocks={'sec':(1,332),'tab':(334,494),'t3':(525,528),'t4':(538,541),'t5':(549,551),'t6':(562,566),'t7':(578,582),'t9':(599,599),'t10':(613,617)}
bad=[]
for k,(s,e) in blocks.items():
    for i in range(s,e+1):
        x=P[i-1]
        if len(x)>121: bad.append(('raw',k,i,len(x)))
        prev=P[i-2] if i>s else ''
        if prev.strip() and not prev.startswith('    ') and not prev.startswith('|') and not x.startswith('    '):
            for m in ('+ ','- ','* ','> ','#','=','|'):
                if x.startswith(m): bad.append(('marker',k,i,x[:30]))
print('raw problems',bad)
# raw chapter files
for fn in ['33-s14-constraint-damping.md','34-s15-linearised.md','71-explicit-constants.md','96-tables.md']:
    L=open(R+'chapters/'+fn,encoding='utf-8').read().split('\n')
    print(fn,'raw over 121:',[i+1 for i,x in enumerate(L) if len(x)>121])
