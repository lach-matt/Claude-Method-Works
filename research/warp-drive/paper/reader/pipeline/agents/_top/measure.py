import sys, re
sys.path.insert(0,'/home/user/Claude-Method-Works/research/warp-drive/paper/reader')
import assemble as A
chs=A.load()
numbered,labels,p1=A.number(chs)
final,cnum,order,p2=A.resolve(numbered,labels)
# map per file
idx=0; per={}
for fname,lines in numbered:
    per[fname]=final[idx:idx+len(lines)]; idx+=len(lines)
src={f:l for f,l in chs}
ranges={'90-scope.md':[(63,67)],'71-explicit-constants.md':[(383,390),(1439,1444),(1474,1478)],'43-s24-tame.md':[(181,190),(192,196)]}
bad=('+ ','- ','* ','> ','#','=','|')
for f,rs in ranges.items():
    for a,b in rs:
        for i in range(a,b+1):
            s=src[f][i-1]; r=per[f][i-1]
            flag=''
            if len(s)>121 or len(r)>121: flag+=' LONG'
            if s.lstrip(' ').startswith(bad) and not s.startswith('    '): flag+=' PREFIX'
            if '\\' in s: flag+=' BACKSLASH'
            print(f"{f}:{i} src={len(s)} res={len(r)}{flag} | {r[:70]}")
print('labels',[labels[k] for k in ['ch:s23','def:iii-i12-1-1','def:iii-g2-table-1-1','lem:iii-j2-2-1','thm:loss-d','thm:fwd-loss','cor:fwd-near-b0','lem:cs-elem','thm:iii-i14-3-1','prop:iii-i15-2-5']])
print('--- full scan of touched files')
for f in ['90-scope.md','71-explicit-constants.md','43-s24-tame.md']:
    n=0
    for i,(s,r) in enumerate(zip(src[f],per[f]),1):
        if len(s)>121 or len(r)>121: print('LONG',f,i,len(s),len(r)); n+=1
        if '\\' in s: print('BS',f,i); n+=1
    print(f,'issues',n)
